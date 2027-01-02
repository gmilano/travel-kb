# Sobre sellado — pasada 190 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada190.md` = vacío.
> **Serie de ruido #447.**

Regla de sellado heredada (nominación 8 de la 189): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **tachar las clases casi-universales** (`184-D6`), **auditar
todo extremo antes del titular** (`184-D3`), **comprobar con `ls` toda ruta declarada** (`184-D1`),
**declarar la métrica y comprobar que no esté jubilada** (`185-D3`), **comprobar que la columna
significa lo mismo** (`185-D1`), **leer toda cifra de control corriendo el instrumento viejo**
(`185-D2`), **comprobar que la cota PASA POR el componente que declara limitante** (`186-D1`),
**re-correr todo instrumento que cite `fichero:linea`** (`186-D3`), **publicar el conjunto de prueba
al ensanchar un patrón** (`186-D6`), **una cota nombra un NÚMERO que puede salir del lado malo**
(`187-D7`), **toda sonda de red que alimente un recuento se REPITE antes de contar** (`187-D3`),
**para cambiar una variable se EDITA el instrumento** (`187-D1`), **todo recuento sobre el propio
repositorio se publica CON EL COMMIT sobre el que se midió** (`Patrón 474`), **probar qué devuelve el
canal cuando FALLA antes de contar** (`188-D4`), **toda comprobación de pertenencia al censo con `-i`**
(`188-D5`), **y las cuatro cláusulas que compró la 189:**
- **`189-P2` / `Patrón 482`:** cuando una cota compara proporciones, su **PRIMERA PIERNA es el
  DENOMINADOR**; si esa pierna cae, la segunda **NO se puntúa** aunque el número salga.
- **`189-D2` / `Patrón 479`:** la población sellada se reproduce **con SU COMANDO**, no con uno que
  parece equivalente.
- **`189-D1`:** todo **control negativo va con un POSITIVO en la MISMA corrida**; una fila de ceros es
  indistinguible de un instrumento que no leyó nada.
- **`189-D6` / `Patrón 480`:** toda sonda de familia de licencia **por PROSA lleva `-w`**.
- **Y por el tercer borde consecutivo:** si una cota sale en el extremo exacto de su intervalo, **decirlo
  en el cuaderno y mover el intervalo en la siguiente**, no celebrarlo.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO, con el comando al lado** (`183-D6`). El
   `last_status` de `rotation.json` lo sigue escribiendo **`retail`**, en **inglés**, con unidad
   `pass NN` y con ids `NN-Fn`/`NN-Rn` **que no existen aquí**. Medido en esta copia:
   - Unidad **`pasada NNN`**, máxima **189** ⇒ ésta es la **190**:
     `grep -rhoE 'pasada [0-9]{1,3}([^0-9-]|$)' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1`
   - Patrones: **secuencia GLOBAL**, máximo **483** ⇒ los nuevos son **484+** (no son `P{NN}-{n}`,
     eso es `retail`): `grep -rhoE 'Patr.{1,2}n [0-9]+' --include='*.md' . | grep -oE '[0-9]+$' | sort -n | tail -1`
   - Ids: **`190-Pn`** (cotas), **`190-Dn`** (defectos), **`190-Gn`** (huecos). **`-M` existe en la
     historia (402 apariciones) pero ninguna pasada reciente lo emite**; no se emite aquí.
   - **Seis ficheros de contenido APENDAN AL FINAL**; los **dos `trending.md` PREPENDEN** una sección
     `## YYYY-MM-DD — pasada NNN: ...` **sobre el `##` más reciente** (línea 17 en `agents/trending.md`,
     16 en `repos/trending.md`).
   - `intel/market.md`: **cuatro `###`** (North America, EMEA, APAC, LATAM) bajo un solo
     `## Oportunidades por región`, y **`grep -c '^### Global' intel/market.md` = 0**.
   - Instrumentos en **`compose/code/p190-<slug>/`**; sobre en `compose/predictions_pasada190.md`;
     cuaderno en `compose/predictions_pasada190_scored.md`, **commit aparte y posterior**.
   - 🔴 **`travel-kb` NO tiene `Makefile`** (`ls Makefile` = *No such file*): `make gate`, `make accuse`
     y `make coverage180` son **controles FABRICADOS** aquí, igual que en `retail`.
2. **Serie de ruido.** El campo `travel` de `rotation.json` lee **23**; el máximo **leído en los
   ficheros** es **#446**. El campo está **423 ids POR DEBAJO** ⇒ leerlo solo habría re-emitido 423 ids
   ya usados. **Quinta industria que cae en la trampa** (gaming −322, enterprise +30, media −568,
   retail −281). Se publica **#447–#454**, uno por fichero de contenido en orden de fichero.
   🔑 **Contradicción declarada, no resuelta:** la regla escrita dice `max(noise_series_next, máximo
   local)+1` — eso daría **#516**, porque `noise_series_next` = 515 lo escribió `retail` con SU serie —
   pero **las cuatro ejecuciones reales usaron `max(campo_de_la_industria, máximo local)+1`**. Se sigue
   la ejecución, no la redacción, y se deja escrito para que la 191 no lo descubra por sexta vez.
3. **Controles de canal, positivo y negativo EN LA MISMA CORRIDA** (`189-D1`), con el error del canal
   distinguido de la señal **antes de contar** (`188-D4`):
   - `raw.githubusercontent.com`: **200** en `graphhopper/graphhopper/HEAD/LICENSE.txt` y en
     `Qloapps/QloApps/HEAD/LICENSE.md`; **404** en `nonexistent-owner-zzz/nonexistent-repo-zzz`.
   - `gh api search/repositories`: devuelve `license.spdx_id`; en un slug inexistente devuelve
     **HTTP 422**, **NO `total_count: 0`** ⇒ quien cuente ceros aquí mide su propio error.
   - `gh api repos/{slug}`: **HTTP 403** (*«not enabled for this session»*), 17.ª pasada.
4. **El caso QloApps, leído entero** (es la semilla de `190-P1` y por eso **no** se puntúa):
   `pares149.tsv:201` y `muestra149.tsv:51` cosechan **`MIT`** para `Qloapps/QloApps`. **Las filas
   publicadas dicen todas `OSL-3.0`** (`verticals/solutions.md:1616,2995,3089,3221,3515`). La causa
   está en `censo149.py`: **`OSL-3.0` NO está en su `VOCAB` de 30 términos**, y la celda dice
   *«**OSL-3.0** (recíproca, **ni MIT ni Apache**)»* ⇒ **el cosechador lee la NEGACIÓN de `MIT` como
   AFIRMACIÓN de `MIT`**. Lo ciego es **cuánto de esto hay en el corpus**, no el caso.
5. **Poblaciones** (`Patrón 443`), con el comando al lado:
   - Censo de celdas, **ficheros de HOY**, misma regla que `censo149.py`: **4.028 filas con slug y
     celdas · 1.177 slugs con celda de familia · 2.393 celdas que aportaron familia · 46 slugs con
     familias múltiples** (`python3 -I compose/code/p190-negacion/poblacion190.py`). Control del
     instrumento viejo (`185-D2`): `pares149.tsv` = **1.083** slugs ⇒ reproduce y crece +94.
   - Slugs publicados **como SIN CONCESIÓN**: **226**.
   - Canal B: candidatos **41 (187) · 44 (188) · 57 (189)**; numeradores **29 · 33 · 35**.
   🔴 **`185-D1` ya cobró al medir esto:** la **columna 2 de `censo_B188.tsv` es una ETIQUETA**
   (`NUEVO`/`EN-CENSO`) y la **columna 2 de `censo_B189.tsv` es un RECUENTO** (`en_censo_i`, 0 = nuevo).
   **Misma posición, semántica distinta** ⇒ `grep -cw NUEVO censo_B189.tsv` = **0** y parecería que la
   189 no halló nada. Por eso la 186 **queda FUERA de `190-P3`**: `nuevos186.json` trae numerador (10)
   **y ningún denominador**, y una cota no se puntúa contra un denominador que no existe.
6. **`189-G1`, re-medido y CONFIRMADO independientemente:** `origin/main` de `gmilano/globant-kb` sigue
   en **`next: 6`**, `last_updated` **2026-12-28**, `last_industry` **`retail`**
   (`git show FETCH_HEAD:rotation.json | head -4`). **Décima pasada consecutiva de `travel` (181–190)**
   y **trece pasadas sin que la rotación avance** (desde la 177). **Causa estructural, ahora nombrada:**
   esta sesión sólo puede empujar a **`claude/<rama>`**, nunca a `main` — por eso hay ~3.450 cabezas
   remotas bajo `refs/heads/claude/`, **+1 por pasada**, y ninguna se fusiona. **No es un fallo de la
   pasada: es que la rutina escribe la rotación en una rama que nadie fusiona.**
7. **`README.md` está CADUCO 46 pasadas:** su bloque de estado dice *«Estado al 2026-12-31 (pasada
   143)»* y su frontmatter `updated: 2026-12-31`, mientras los ocho ficheros de contenido dicen
   **2027-01-02 / pasada 189**. Es el **primer fichero que abre un ingeniero de estudio**.
8. **Dos defectos de MEDICIÓN propios, cazados antes de sellar** (se publican como `190-D1` y `190-D2`
   porque costaron una cifra falsa cada uno):
   - **`190-D1`:** `grep -oE 'pasada [0-9]{2,3}'` devolvió **«pasada 202»** once veces y casi sella la
     **202** como unidad: lo que casaba era **`pasada 2026-11-23`**, el AÑO. **Un patrón de número de
     pasada sin frontera derecha lee la fecha.**
   - **`190-D2`:** `grep -oE 'Patr[oó]n [0-9]+'` devolvió **483 como 481**. En este locale
     **`[oó]` NO es una clase de caracteres: es una clase de BYTES** (la `ó` son 2 bytes en UTF-8), así
     que `Patrón` **no casó nunca** y sólo entró el `Patron` sin tilde. **Misma familia que el
     `[^\n]` de `retail` (`89-D6`): una clase entre corchetes sobre texto acentuado es una trampa de
     bytes.** Comando correcto: `grep -rhoE 'Patr.{1,2}n [0-9]+'`.

## Cotas de la pasada 190

### `190-P1` — 🥇🥇🥇 **ORO (adjudicado a mano, `182-D2`). ¿Es la NEGACIÓN la forma dominante del error del censo de celdas?**

**Cero red.** Sobre la población declarada (**1.177 slugs · 2.393 celdas**), re-cosechar con la regla de
`censo149.py` **añadiendo un detector de negación** (la familia aparece en la celda precedida, dentro de
la misma celda, por `no es`, `ni`, `NO es`, `not`, `no` + `/`, `ninguna`, `no MIT`, `≠`) y un detector de
**familia fuera de `VOCAB`** (`OSL`, `AFL`, `ODbL` ya está, `CC-BY-SA`, `Zlib`, `Artistic`, `EPL`,
`CDDL`, `WTFPL`, `BSL-1.1`, `OpenLDAP`, `Ms-PL`, `NOASSERTION`, `SIN-FAMILIA`).

**ACIERTO si se cumplen LAS DOS piernas, y la PRIMERA es el denominador (`Patrón 482`):**
1. **(denominador)** el re-cosechado reproduce **≥ 1.100** slugs con celda de familia — si no llega, el
   instrumento no está leyendo el mismo corpus y **la pierna 2 NO se puntúa**;
2. **entre 8 y 120 slugs** tienen **≥ 1 familia cosechada de un contexto NEGATIVO**, **y ≥ 1 de ellos
   tiene su familia verdadera FUERA del `VOCAB` de `censo149.py`**.

🔴 **Perdible por los dos lados, y por los dos lados dice algo distinto:** **0–7** ⇒ QloApps es
anecdótico, la línea se cierra y la nominación 1 de la 189 estaba sobredimensionada. **> 120** ⇒ el
censo de celdas **no es utilizable como censo** y el hallazgo es mucho mayor que «auditar el censo».

### `190-P2` — **¿Cuántas familias publica esta KB que su propio cosechador no puede ver?**

**Cero red.** Contar las familias de licencia **distintas** que aparecen en **≥ 1 celda publicada** y que
**no están en el `VOCAB` de 30 términos de `censo149.py`**, con frontera de palabra (`Patrón 480`).

**ACIERTO si el número cae entre 3 y 15.** 🔴 **Perdible:** **0–2** ⇒ el `VOCAB` ya cubre el vertical y
`OSL` es el único agujero. **> 15** ⇒ el `VOCAB` no es un vocabulario y hay que derivarlo del corpus, no
escribirlo a mano. **Comparativa obligada:** contra las **449 apariciones** de `CC0`/`CC-BY`/`EUPL` que
halló `Patrón 302` **y que ya se añadieron al `VOCAB`** — si el agujero de hoy es del mismo orden, la
lección de la 143 se aplicó a tres términos y no al método.

### `190-P3` — **COMPARATIVA. La prueba de NOMBRE sobre el descuento del canal B (nominación 2).**

**Cero red** (los TSV están en `compose/code/`). Re-puntuar **187, 188 y 189** — **la 186 queda fuera
por no tener denominador, declarado arriba** — descontando además todo «nuevo» cuyo **nombre de
repositorio** (lo que sigue a `/`, en minúsculas) coincida con el de un miembro del censo **de otro
dueño**.

**ACIERTO si el rendimiento de AL MENOS DOS de las TRES baja ≥ 5 puntos porcentuales.**
🔴 **Perdible:** si las tres se mueven **< 5 puntos**, el *fork* divergente fue una rareza de la 189
(5 de 31, 16,1 %) y **la prueba de nombre no paga su coste**.

### `190-P4` — **El canal mandado GLOBAL, como UMBRAL y nunca como cero (`189-P6`).**

Las **4 consultas globales mandadas** por la rutina, corridas enteras, año **calculado**.
**ACIERTO si ≤ 1 de los candidatos con slug `github.com` resulta NUEVO** (no en censo, con `-i`).
Sería la **36.ª saturación**. 🔴 **Perdible:** ≥ 2 nuevos verificados ⇒ el canal mandado **no** está
saturado y 35 pasadas de demotación estaban equivocadas.

### `190-P5` — **El canal mandado REGIONAL (North America / EMEA / APAC / LATAM).**

**ACIERTO si las 4 consultas regionales devuelven ≤ 1 slug `github.com` en total.**
🔴 **Perdible:** ≥ 2 ⇒ el canal regional **sí** devuelve repositorios y 35 pasadas lo dieron por muerto.
**Comparativa con `190-P4`, mismo día y mismo censo.**

### `190-P6` — **`COPYING*` como grafía de primer nivel (nominación 4).**

Sobre una **muestra SISTEMÁTICA** de los **226 slugs publicados como SIN CONCESIÓN** — **uno de cada 3,
≈ 75 slugs** — sondear **`COPYING`, `COPYING.txt`, `COPYING.md`, `COPYING.LESSER` sobre `HEAD`**
(4 sondas/slug, ~300 peticiones), **con control positivo y negativo en la misma corrida** (`189-D1`) y
**repitiendo toda sonda que alimente el recuento** (`187-D3`).

**ACIERTO si entre 1 y 10 de la muestra resultan TENER concesión.**
🔴 **Perdible:** **0** ⇒ el barrido ancho ya estaba aplicado donde importaba y `89-D9` está por fin
pagado. **> 10** ⇒ la KB publica ausencias en masa que no son ausencias, y eso es un hallazgo mayor.

---

**Resumen de perdibles: `190-P1`, `190-P2`, `190-P3` y `190-P6` pueden salir del lado malo y cada lado
dice algo distinto. Comparativas: `190-P2` (contra `Patrón 302`) y `190-P4`/`190-P5` (mismo día, mismo
censo).** Oro **adjudicado a mano** a `190-P1`.
