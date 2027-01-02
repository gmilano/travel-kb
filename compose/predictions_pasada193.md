# Sobre sellado — pasada 193 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada193.md` = vacío.
> **Serie de ruido #471.**

Regla de sellado heredada (nominación 9 de la 192): **mínimo 3 perdibles, ≥ 1 comparativa, población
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
(`191-D5`), **un no-dato NO entra en un vocabulario de valores** (`191-P1`), **y las cinco cláusulas que
compró la 192:**
- **`192-D3`:** **una cota nombra UN SOLO número medible.** Si la operación produce varias salidas, **el
  sello dice cuál puntúa** — o la cota no se puntúa.
- **`192-D6`:** **el clasificador de la medida final es el MISMO que el de la línea base.**
- **`192-D2`:** **una AUSENCIA (`-`, vacío, `NOASSERTION`) no se clasifica como un VALOR.**
- **`192-D5`:** **una sustitución masiva no toca la fila cuyo SUJETO es lo sustituido**, y **todo patrón
  de slug lleva frontera derecha** (`flyai` ≠ `flyai-skill`).
- **`192-D1`:** **el vocabulario del instrumento se comprueba contra lo que el corpus ALMACENA.**
- **Y por el borde cómodo de `192-P1`** (21 en `[18,25]`): **el intervalo no se mueve por costumbre; se
  mueve sólo cuando una pierna está DEMOSTRADAMENTE muerta, y se dice por qué.** Esta pasada mueve
  **dos** y lo justifica en cada una.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

Commit medido: **`675e9bd`** (`ls-remote origin refs/heads/main` == HEAD local, verificado).

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO.** El `last_status` de `rotation.json` lo sigue
   escribiendo **`retail`**, en inglés, con unidad `pass NN`, ids `NN-Fn`/`NN-Rn` y patrones
   `P{NN}-{n}` **que no existen aquí**. Medido:
   - Unidad **`pasada NNN`**, máxima **192** ⇒ ésta es la **193**.
     `ls compose/predictions_pasada*.md | grep -oE '[0-9]+' | sort -n | tail -1` → `192`
   - Patrones: **secuencia GLOBAL**, máxima **501** ⇒ los nuevos son **502+**.
     `grep -rhoE '^#+ *Patrón [0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1` → `501`
   - Ids: **`193-Pn`** (cotas), **`193-Dn`** (defectos), **`193-Gn`** (huecos).
   - **Seis ficheros de contenido APENDAN AL FINAL**; los **dos `trending.md` PREPENDEN** sobre el `##`
     más reciente: línea **17** en `agents/trending.md`, **16** en `repos/trending.md`.
   - **`intel/market.md`: CUATRO `###` de región, sin `### Global`** (`grep -c '^### Global'` → `0`,
     y **sale con código 1 al contar 0**, `89-D1`). Cada región: **64** apariciones.
   - **Serie de ruido: ancla a la ETIQUETA `Serie de ruido #N`, no a la marca tipográfica**
     (`144-D6`). Máximo por etiqueta **#470**; el campo `travel` de `rotation.json` dice **23**.
     ⇒ esta pasada publica **#471–#478**, uno por fichero de contenido.

2. 🔴 **`193-D1`, medido ANTES de tocar un dato: `curl -sI` ya no falla — tiene ÉXITO EN FALSO.**
   La 192 lo dejó escrito como **HTTP 400** (`192-D4`) y esta KB llevaba 16 pasadas escribiendo 403.
   Hoy devuelve **`HTTP/1.1 200 Connection Established`** — que es la respuesta del **proxy CONNECT**,
   no la del recurso. Verificado contra una URL **404 conocida**:
   ```
   curl -sI .../NO_SUCH_FILE_xyz.md | head -2   →  HTTP/1.1 200 Connection Established
   curl -s -o /dev/null -w '%{http_code}' (misma URL)  →  404
   ```
   🔑 **Quien lea la primera línea de `curl -sI` lee 200 sobre un 404.** El estado real está en la
   **segunda** línea `HTTP`. Canal declarado: **`curl -s -o /dev/null -w '%{http_code}'`**.

3. **Canales re-probados en esta copia, con su resultado:** `git ls-remote` **OK**;
   `gh api search/repositories` **OK** (devuelve `stargazers_count`, `pushed_at`, `license.spdx_id`
   **y `archived`**); `gh api repos/{slug}` **HTTP 403** (*«sessions are bound to their configured
   repositories»*); `https://api.github.com/...` por `curl` **403**;
   `raw.githubusercontent.com` **200**. **Límite de cuota medido: `search` = 30/min**, `core` = 15.000/h
   pero inútil porque `repos/{slug}` está cerrado.

4. **`repo:A repo:B` NO agrupa** (`total_count` = 1) y **`OR` sobre cualificadores es HTTP 422**
   (*«Logical operators only apply to text, not to qualifiers»*). ⇒ **una llamada por slug**, y el
   presupuesto de toda cota sobre `.archived` es **N/30 minutos**. Medido antes de prometer N.

5. 🔴 **`193-D2`: el cuaderno de la 192 declara CINCO directorios de instrumentos y sólo existen
   CUATRO.** Declaró `compose/code/p192-{noasercion,idioma,concesion,renombrados,archivados}/`;
   **`p192-idioma` no está y no estuvo nunca**:
   `git log --all --diff-filter=A -- 'compose/code/p192-idioma*'` → **vacío**.
   🔑 **El instrumento del hallazgo de mercado de la 192 (`192-P2`, las 8 consultas en idioma local) no
   está commiteado.** La higiene se declaró sin comprobarse con `ls`, que es exactamente `184-D1`
   **escrito como cláusula de sellado en el mismo fichero que lo incumple.**

6. 🔴 **`193-G1`: la nominación 4 cita «los 1.111 slugs de `repos/foundations.md`» y hoy son 1.169.**
   `grep -ohE 'github\.com/[^ )]+' repos/foundations.md | ... | sort -u | wc -l` → **1.169**.
   **El denominador de la nominación caducó entre escribirla y ejecutarla** (`Patrón 174`, tercera vez).
   Las cotas de abajo nombran **1.169** y el subconjunto barrido, no el número heredado.

7. ⚠️ **Nominación 3 (español/portugués en la detección de familia) se RESPONDE, NO SE PUNTÚA, y se
   declara por qué.** Sonda cero-red corrida **antes de sellar** sobre los **249** cuerpos de concesión
   de `compose/code/p150-concesion/cuerpos` más los otros cuatro corpus locales:
   `grep -rliE 'PROPIETARIO|TODOS LOS DERECHOS RESERVADOS|Licencia P|Licen.a P|TODOS OS DIREITOS|direitos reservados'`
   → **0 ficheros**. **Sellar `[3,25]` sabiendo que localmente da 0 sería sellar una REFUTACIÓN**, igual
   de vacío que sellar una cota ya cumplida (`89-P1`). Se publica como **medición con alcance
   declarado** (249 de 2.485 cuerpos, **10,0 %**) y **no ocupa una cota**.

## Las seis cotas

### `193-P1` — Las cuatro regiones en idioma local, no dos (nominación 1) 🥇🥇🥇

**Operación:** EMEA en **francés**, APAC en **chino**, LATAM en **español** y **portugués**.
**Número que puntúa (UNO, `192-D3`): el recuento de hechos NOMBRADOS Y FECHADOS que ni el inglés ni la
lengua ya probada (alemán en EMEA, japonés en APAC, español en LATAM por la 191) devolvieron.**
- ✅ **ACIERTO si cae en `[4,20]`.**
- 🔴 **Perdible por abajo:** `< 4` ⇒ el alemán y el japonés agotaron el sesgo y **la línea se cierra**.
- 🔴 **Perdible por arriba:** `> 20` ⇒ **la inteligencia regional de esta KB hay que re-construirla, no
  ampliarla.**
- **Adjudicación A MANO** (`190-P1`): un hecho cuenta sólo con **nombre propio y fecha**.
- **Red: 5 consultas.** ⚠️ **El portugués se corre además del español en LATAM porque la 191 ya midió
  español**: sin él la región no añade lengua nueva.

### `193-P2` — Regla de pertenencia explícita sobre «sin concesión» (nominación 2) 🥇🥇🥇

**Operación:** escribir una regla de pertenencia explícita y aplicarla a la **unión de 155** que partió
`192-P3` (98 ausencia-de-fichero / 71 ausencia-de-declaración / 155 unión).
**Número que puntúa (UNO): los slugs que SOBREVIVEN en la categoría «no concede» tras la regla.**
- ✅ **ACIERTO si cae en `[60,85]` Y ninguno de los supervivientes está ahí por ausencia de FICHERO.**
- 🔴 **Perdible por arriba:** `> 85` ⇒ la regla no expulsó a los que sólo carecen de fichero.
- 🔴 **Perdible por abajo:** `< 60` ⇒ **la categoría se vacía al verificarla y el catálogo lleva 192
  pasadas etiquetando de propietario lo que no lo es.**
- 🔴 **INTERVALO MOVIDO Y POR QUÉ** (`192-P1`): la nominación mandaba puntuar sobre
  `declaracion_ausente192.txt` **re-ejecutado**, que da **71 por construcción** — `71 ∈ [60,85]`, así
  que **ese número no podía salir del lado malo y la cota no habría medido nada**. Se puntúa sobre la
  **unión de 155 filtrada por la regla**, donde el resultado **puede caer a cualquier lado**.
- **Cero red** para el recuento.

### `193-P3` — `.archived` es un campo de PRIMERA PARTE, y la 192 gastó 1.444 sondas sin usarlo (nominación 4) 🥇🥇

**Operación:** barrer con `gh api search/repositories --jq '.items[0].archived'` un subconjunto
**declarado de 300** de los **1.169** slugs de `repos/foundations.md` (10 min a 30/min).
**Número que puntúa (UNO): repositorios con `archived == true`.**
- ✅ **ACIERTO si cae en `[1,15]`** (el intervalo de la nominación, conservado).
- 🔴 **Perdible por abajo:** `0` ⇒ el archivado **no es un canal de deprecación en esta KB** ni
  siquiera por el campo oficial, y **la línea se cierra definitivamente**.
- 🔴 **Perdible por arriba:** `> 15` ⇒ higiene de catálogo a escala.
- **COMPARATIVA (la cota comparativa obligatoria):** `192-P5` barrió **1.444 sondas** del owner-de-
  archivo y halló **0**. Esta cota mide **el mismo fenómeno por el campo oficial**. **Si `.archived`
  devuelve > 0 donde el owner-de-archivo devolvió 0, el cero de la 192 era del INSTRUMENTO, no del
  mundo.**
- **Controles en la MISMA corrida** (`189-D1`): **positivo** `ropensci-archive/citesdb` → `archived:true`
  (**ya verificado**, `Patrón 488`); **negativo** `valhalla/valhalla` → `archived:false`.
- ⚠️ **Alcance: 300 de 1.169 (25,7 %). Un 0 aquí no refuta el censo entero** (`Patrón 174`).

### `193-P4` — Los renombrados en la PROSA (nominación 5) 🥇

**Operación:** contar las menciones **en prosa** (líneas que no son fila de tabla) de `intel/*.md`,
`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` y `compose/patterns.md` que citan un
slug **muerto** del mapa de renombres ya aplicado por la 192.
**Número que puntúa (UNO): menciones en prosa que citan un slug muerto.**
- ✅ **ACIERTO si cae en `[10,120]`.**
- 🔴 **Perdible por abajo:** `< 10` ⇒ la prosa casi no cita slugs y **la línea se cierra**.
- 🔴 **Perdible por arriba:** `> 120` ⇒ **el problema de propagación es mayor en prosa que en tablas.**
- **Pierna auditada antes de sellar** (`Patrón 482`): el denominador no es cero —
  `grep -hvE '^\|' intel/market.md intel/trends.md | grep -cE 'github\.com/...'` → **458** líneas de
  prosa citan algún slug, así que **`> 120` es alcanzable** y `< 10` también.
- **Los dos `trending.md` quedan FUERA a propósito**: registro fechado append-only, y uno contiene la
  evidencia del renombrado (`192-D5`).
- **Cero red.**

### `193-P5` — Cuántos instrumentos commiteados leerían hoy un 404 como 200 (`193-D1`) 🥇🥇

**Operación:** auditar todo fichero commiteado bajo `compose/` que invoque `curl -sI` y clasificar si su
lectura del estado sobrevive al `200 Connection Established` del proxy.
**Número que puntúa (UNO): invocaciones de `curl -sI` cuya lectura del estado es HOY incorrecta.**
- ✅ **ACIERTO si cae en `[1,40]`.**
- 🔴 **Perdible por abajo:** `0` ⇒ esta KB nunca dependió de `curl -sI` para un estado y `193-D1` es
  una curiosidad del entorno, no una deuda.
- 🔴 **Perdible por arriba:** `> 40` ⇒ **hay que re-leer toda verificación de URL de la historia del
  repositorio**, no parchear instrumentos.
- **Cero red** (es `grep` sobre el árbol). **Clasificación adjudicada A MANO**, leyendo cada invocación.

### `193-P6` — ¿Son «sin concesión» los 84 que sólo carecen de FICHERO? (cierre de la nominación 2) 🥇🥇

**Operación:** barrido de grafías **ANCHO** (`89-D9` de `retail`: esta KB ya compró la lección a 12, 15,
26, 41 y 45 grafías, y la 192 volvió a usar 4) sobre la población **sólo-fichero-ausente** que sale de
`parte192.sh`, **dos ramas** (`HEAD` y `master`), con el canal declarado en `193-D1`.
**Número que puntúa (UNO): repositorios de esa población en los que SÍ aparece un fichero de concesión
legible.**
- ✅ **ACIERTO si cae en `[5,40]`.**
- 🔴 **Perdible por abajo:** `< 5` ⇒ la etiqueta era correcta y **el fichero de verdad no está**.
- 🔴 **Perdible por arriba:** `> 40` ⇒ **la mitad larga de la categoría está mal etiquetada y en la
  dirección PERMISIVA**, que es la que un estudio paga caro.
- **Cruce declarado, NO puntuable:** se compara con `license.spdx_id` de `search/repositories`, que es
  **afirmación de tercero** y salió **mal en 2 de 11 filas en `retail`, ambas hacia lo permisivo**. Se
  publica la **discrepancia**, no se usa como verdad.
- **Controles en la misma corrida:** **positivo** `valhalla/valhalla` (tiene `LICENSE.md`, ya verificado
  **200**); **negativo** una grafía inventada sobre el mismo repo (ya verificada **404**).

## Lo que esta pasada NO vuelve a medir (nominación 6 de la 192, respetada)

- **La firma de renombrado como método de DESCUBRIMIENTO** — cerrada en la 192.
- **El canal mandado global como fuente de FILAS** — 0 de 6, tres pasadas seguidas. Las consultas
  mandadas **se corren igual** porque la rutina las manda, pero **se sirven como inteligencia** y el
  cero, si sale, **se escribe sin ocupar cota**.
- **El canal mandado regional como fuente de REPOSITORIOS** — 0 en inglés y 0 en idioma local.
  **Queda establecido como canal de inteligencia.**

## Predicción cualitativa, sin cota (se declara para no contarla como acierto)

**`193-G2`:** la rotación seguirá en `next: 6` y esta sesión **sólo podrá empujar a
`claude/ecstatic-mccarthy-tzmu15`** (rama distinta de la `tm9heo` de la 192: **cada sesión recibe una
rama nueva**, lo que por sí solo explica por qué ningún `rotation.json` llega a `main`). **No se puntúa
porque es una observación del entorno, no una predicción falsable por esta pasada.**
