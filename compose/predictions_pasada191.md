# Sobre sellado — pasada 191 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada191.md` = vacío.
> **Serie de ruido #455.**

Regla de sellado heredada (nominación 9 de la 190): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **auditar todo extremo antes del titular** (`184-D3`),
**comprobar con `ls` toda ruta declarada** (`184-D1`), **declarar la métrica y comprobar que no esté
jubilada** (`185-D3`), **comprobar que la columna significa lo mismo** (`185-D1`), **leer toda cifra de
control corriendo el instrumento viejo** (`185-D2`), **re-correr todo instrumento que cite
`fichero:linea`** (`186-D3`), **una cota nombra un NÚMERO que puede salir del lado malo** (`187-D7`),
**toda sonda de red que alimente un recuento se REPITE** (`187-D3`), **para cambiar una variable se
EDITA el instrumento** (`187-D1`), **todo recuento sobre el propio repositorio se publica CON EL COMMIT
sobre el que se midió** (`Patrón 474`), **probar qué devuelve el canal cuando FALLA antes de contar**
(`188-D4`), **toda comprobación de pertenencia al censo con `-i`** (`188-D5`), **la PRIMERA PIERNA es el
DENOMINADOR** (`Patrón 482`), **todo control negativo va con un POSITIVO en la MISMA corrida**
(`189-D1`), **toda sonda de familia por PROSA lleva `-w`** (`Patrón 480`), **y las cinco cláusulas que
compró la 190:**
- **`190-P1`:** cuando una cota cuenta **DISPAROS DE UN INSTRUMENTO**, se puntúa sobre los disparos
  **ADJUDICADOS A MANO**, no sobre el crudo (crudo 17 / mano 6 — lados opuestos de la cota).
- **`190-D5`:** una **ventana de negación que CRUZA cláusulas** lee la negación de otra proposición.
- **`Patrón 488`:** un **control positivo se VERIFICA antes de usarlo** (`bminor/glibc` no sirve `COPYING`).
- **`190-D1`:** un patrón de número de pasada **sin frontera derecha lee la FECHA** (`pasada 2026-…`).
- **`190-D2`:** **`[oó]` en corchetes es una clase de BYTES, no de caracteres** — `Patrón` no casa.
- **Y por el CUARTO borde consecutivo** (`190-P2` salió en `15` con intervalo `[3,15]`): **los
  intervalos de esta pasada se MUEVEN respecto de los nominados**, y se dice de dónde sale el
  desplazamiento.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO, con el comando al lado** (`183-D6`). El
   `last_status` de `rotation.json` lo sigue escribiendo **`retail`**, en **inglés**, con unidad
   `pass NN`, ids `NN-Fn`/`NN-Rn` y patrones `P{NN}-{n}` **que no existen aquí**. Medido en esta copia,
   commit **`fc3e173d5c0c`**:
   - Unidad **`pasada NNN`**, máxima **190** ⇒ ésta es la **191**. Con frontera derecha (`190-D1`):
     `ls compose/predictions_pasada*.md | grep -oE 'pasada[0-9]+' | grep -oE '[0-9]+' | sort -n | tail -1`
   - Patrones: **secuencia GLOBAL**, máxima **488** ⇒ los nuevos son **489+**. Sin clase de bytes
     (`190-D2`): `grep -rhoE 'Patr(o|ó)n [0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1`
   - Ids: **`191-Pn`** (cotas), **`191-Dn`** (defectos), **`191-Gn`** (huecos). **`-M` no se emite.**
   - **Seis ficheros de contenido APENDAN AL FINAL**; los **dos `trending.md` PREPENDEN** una sección
     `## YYYY-MM-DD — pasada NNN: ...` **sobre el `##` más reciente** (línea **17** en
     `agents/trending.md`, **16** en `repos/trending.md`): `grep -nE '^## 20' agents/trending.md | head -1`
   - `intel/market.md`: **cuatro `###`** (North America, EMEA, APAC, LATAM) bajo un solo
     `## Oportunidades por región`, y **`grep -c '^### Global' intel/market.md` = 0**.
   - `intel/trends.md` apenda `## Añadido YYYY-MM-DD (pasada NNN) — titular` con `###` numerados, y
     **`## Nominaciones para la pasada NNN+1` al final del todo**.
   - Instrumentos en **`compose/code/p191-<slug>/`**; sobre en `compose/predictions_pasada191.md`;
     cuaderno en `compose/predictions_pasada191_scored.md`, **commit aparte y posterior**.
   - 🔴 **`travel-kb` NO tiene `Makefile`** (`ls Makefile` = *No such file*) **ni fichero de licencia**
     (`ls LICENSE* LICENCE* COPYING*` = *No such file*): `make gate`, `make accuse` y `make coverage180`
     son **controles FABRICADOS** aquí, igual que en `retail`.
2. **Serie de ruido, y la contradicción que la 190 dejó escrita, RESUELTA EN EL MISMO SENTIDO.** El campo
   `travel` de `rotation.json` lee **23**; el máximo **leído en los ficheros** es **#454**
   (`grep -rhoiE 'serie de ruido[:]?[[:space:]]*(\*\*|`)*#[0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1`).
   El campo está **431 ids POR DEBAJO**. **Sexta industria que cae en la trampa** (gaming −322,
   enterprise +30, media −568, retail −281, travel −431). La regla REDACTADA daría **#516**
   (`noise_series_next` = 515, escrito por `retail` con SU serie); **las cinco ejecuciones reales usan
   `max(campo_de_la_industria, máximo local)+1`**. Se sigue **la ejecución**, como la 190.
   Se publica **#455–#462**, uno por fichero de contenido en orden de fichero.
   🔴 **Defecto de medición propio, cazado aquí y publicado como `191-D1`:** la primera sonda de la
   serie, `grep -ohE 'Serie de ruido #[0-9]+'`, devolvió **#454** por suerte y **302 ids distintos**,
   pero **se le escapan 83 apariciones** escritas `Serie de ruido \`#N\``, `**#N`, `: \`#N\`` y en
   minúscula. **La grafía del propio marcador de esta KB no es única**, y una sonda de una sola grafía
   sobre un marcador de cinco **parece exhaustiva y no lo es**.
3. **Controles de canal, positivo y negativo EN LA MISMA CORRIDA** (`189-D1`), con el error del canal
   distinguido de la señal **antes de contar** (`188-D4`):
   - `raw.githubusercontent.com`: **200** en `graphhopper/graphhopper/HEAD/LICENSE.txt` y en
     `Qloapps/QloApps/HEAD/LICENSE.md`; **404** en `nonexistent-owner-zzz/nonexistent-repo-zzz`.
   - `gh api search/repositories`: devuelve `license.spdx_id`, `pushed_at`, `stargazers_count`
     (positivo: `graphhopper` ⇒ `Apache-2.0`, `2027-01-02T03:29:42Z`, 6.883★); en un slug inexistente
     devuelve **HTTP 422**, **NO `total_count: 0`** ⇒ quien cuente ceros aquí mide su propio error.
   - `gh api repos/{slug}`: **HTTP 403** (*«not enabled for this session»*), **18.ª pasada**.
   - 🔴🔴🔴 **`curl -sI` HA CAMBIADO DE COMPORTAMIENTO Y EL CAMBIO ES EN LA DIRECCIÓN PERMISIVA.**
     Durante 17 pasadas esta KB registró `curl -sI` como **403**: fallaba a gritos. **Hoy devuelve
     `HTTP/1.1 200 Connection Established`** — la respuesta `CONNECT` del proxy — **como PRIMERA LÍNEA,
     idéntica para un 200 y para un 404**. Medido en la misma corrida:
     `curl -sI .../graphhopper/HEAD/LICENSE.txt | head -1` ⇒ `HTTP/1.1 200 Connection Established`;
     `curl -sI .../nonexistent-owner-zzz/... | head -1` ⇒ **la misma línea exacta**. El estado real está
     en la **SEGUNDA** línea de estado (`HTTP/2 200` vs `HTTP/2 404`).
     🔑 **El prompt de la rutina manda literalmente «Verify every URL before writing it (`curl -sI`)».
     Ese comando, en este entorno, hoy aprueba CUALQUIER URL, incluidas las 404.** Un canal que fallaba
     de forma visible ahora **tiene éxito de forma falsa**, que es la clase de error que esta KB
     colecciona. Se publica como `191-D2`. **Forma correcta, re-medida hoy:**
     `curl -s -o /dev/null -w '%{http_code}'` ⇒ **200** / **404**.
   - 🔴 **`github.com/<slug>` por `curl` devuelve `403 Forbidden` del proxy**, no el estado real ⇒ la
     página HTML de GitHub **no es un canal de existencia** en este entorno. Sólo lo son
     `raw.githubusercontent.com`, `gh api search/repositories` y `git ls-remote`.
4. **Poblaciones** (`Patrón 443`), medidas sobre el commit **`fc3e173d5c0c`** (`Patrón 474`), con el
   comando al lado:
   - `python3 -I compose/code/p191-vocabulario/poblacion191.py` ⇒ **156.597 líneas · 20.171 filas de
     tabla · 80.391 celdas · 2.138 slugs distintos · 5.931 menciones de slug**.
   - Censo de celdas, **ficheros de HOY**, misma regla que `censo149.py`
     (`python3 -I compose/code/p191-vocabulario/censo191_base.py`): **4.036 filas con slug y celdas ·
     1.178 slugs con celda de familia · 46 slugs con familias múltiples**. Control del instrumento viejo
     (`185-D2`): `pares149.tsv` = **1.083** slugs ⇒ reproduce y crece **+95**.
   - Slugs publicados **como SIN CONCESIÓN**: **226**, reproducido **con SU COMANDO** (`189-D2` /
     `Patrón 479`): `bash compose/code/p191-concesion/pobla191.sh | wc -l` ⇒ **226**, **idéntico al de
     la 190** (delta 0).
   - Menciones por slug, acumulado: **≥2x 1.274 · ≥3x 658 · ≥4x 404 · ≥5x 257 · ≥6x 191 · ≥8x 113 ·
     ≥10x 68**. Más mencionados: `Qloapps/QloApps` **52**, `alibaba-flyai/flyai-skill` **46**,
     `odoo/odoo` **45**, `TelivityAI/otaip` **44**, `Kamra-PMS/kamra-pms` **41**.
5. 🔴 **EL DENOMINADOR DE LA NOMINACIÓN 4 ESTABA MAL, Y SE CORRIGE ANTES DE SELLAR** (`188-D5`:
   pertenencia con `-i`). La nominación hablaba de **76 grupos de homónimos**. Medido hoy
   (`python3 -I compose/code/p191-vocabulario/homonimos191.py`): **93 grupos crudos por nombre de
   repo**, de los cuales **12 son SÓLO VARIANTE DE CAJA** — el **mismo** slug escrito dos veces
   (`Aadya2007/AI-Airport-Gate-Optimization-Simulator` vs `aadya2007/ai-airport-gate-optimization-simulator`,
   `EspoCRM/espocrm` vs `espocrm/espocrm`) — **y sólo 81 son de OWNERS REALMENTE DISTINTOS** (175 slugs).
   🔑 **Un grupo de variantes de caja no puede ser un par predecesor/sucesor: es un solo repositorio.**
   Contarlos habría inflado el denominador un **14,8 %** y habría metido 12 candidatos que no pueden
   acertar. **El denominador de `191-P4` es 81, no 76 ni 93.**
6. **`190-G2`, re-medido y CONFIRMADO independientemente:** `origin/main` de `gmilano/globant-kb` sigue
   en **`next: 6`**, `last_updated` **2026-12-28**, `last_industry` **`retail`**
   (`git show FETCH_HEAD:rotation.json | head -4`). **Undécima pasada consecutiva de `travel`
   (181–191)** y **catorce pasadas sin que la rotación avance** (desde la 177). **Causa estructural
   confirmada:** esta sesión está atada a la rama **`claude/ecstatic-mccarthy-k3egsb`** y sólo puede
   empujar ahí, nunca a `main` — hay **3.451** cabezas remotas bajo `refs/heads/claude/`
   (`git ls-remote --heads origin 'refs/heads/claude/*' | wc -l`), **+1 por pasada**, y ninguna se
   fusiona. **Contraste medido: `gmilano/travel-kb` tiene 4 cabezas remotas y rama por defecto `main`,
   y SÍ acepta el empuje de contenido** ⇒ **el bloqueo es exclusivo de `globant-kb`, no del entorno.**

## Cotas selladas

### `191-P1` 🥇🥇🥇 — Extender el `VOCAB` y re-cosechar el censo de celdas · **CERO RED**
**Métrica:** número de slugs, de los **1.178 con celda de familia** (población del punto 4, commit
`fc3e173d5c0c`), cuyo **conjunto de familias cosechado CAMBIA** al añadir al `VOCAB` de 30 términos las
**29 familias que `vocab190.py` documenta fuera de él** (`OSL`, `AFL`, `EPL`, `UPL`, `CC-BY-SA`,
`NOASSERTION`, `CDDL`, `Zlib`, `Artistic`, `WTFPL`, `OpenLDAP`, `Ms-PL`, `BSL-1.1`, `CC-BY-NC`, `OFL`,
`Boost`, `NCSA`, `CeCILL`, `Sleepycat`, `Unicode`, `0BSD`, `BSD-4-Clause`, `APSL`, `QPL`, `PostgreSQL`,
`Camunda`, `Enterprise-Module`, `Commons-Clause`, y `Propietaria` ya presente), **con frontera de
palabra** (`Patrón 480`) y **normalizando a FAMILIA**, no a grafía.
**ACIERTO si el número cae en `[60, 450]` Y ≥ 1 slug pasa de un conjunto ENTERAMENTE PERMISIVO a uno que
contiene una familia RECÍPROCA.**
🔴 **Perdible por los dos lados:** **< 60** ⇒ las familias nuevas viven en celdas que no cosecha nadie y
el agujero era retórico; **> 450** ⇒ se mueve **más de un tercio** del censo y hay que **reconstruirlo,
no parchearlo**.
⚖️ **El intervalo SE HA MOVIDO** respecto del `[40, 400]` nominado, y se dice por qué: la nominación
derivó sus números de **recuentos de CELDA** (`NOASSERTION` 394, `OSL` 112, …) y esta cota se puntúa
sobre **SLUGS**, población que además creció **+95** desde la 149. Sellar `[40,400]` habría sido sellar
contra un denominador distinto del que se mide.

### `191-P2` 🥇🥇 — Partir la columna de concesión en dos · **CERO RED**
**Métrica:** de los **226 slugs publicados como SIN CONCESIÓN** (población del punto 4, reproducida con
su propio comando), cuántos tienen una **DECLARACIÓN nombrada en OTRO canal** (README, `package.json`,
insignia, o la API) **ya registrada en sus propias celdas publicadas**.
**ACIERTO si el número cae en `[15, 120]`.**
🔴 **Perdible por los dos lados:** **< 15** ⇒ la mezcla es anecdótica; **> 120** ⇒ *«sin concesión»* no
significa nada en esta KB y hay que **re-etiquetar la categoría entera**.
**La evidencia ya está en las celdas: cero red.**

### `191-P3` 🥇🥇 — La firma de renombrado sobre FILAS PUBLICADAS · red: ~2 peticiones/slug
**Métrica:** aplicando la firma **`raw` 200 + `search repo:` 422** (`Patrón 486`) a los **191 slugs
mencionados ≥ 6 veces** (población del punto 4) y **confirmando por identidad de HEAD con
`git ls-remote`**, cuántos resultan **RENOMBRADOS**.
**ACIERTO si el número cae en `[3, 40]` Y se corrigen TODOS los hallados en las filas publicadas.**
🔴 **Perdible por los dos lados:** **< 3** ⇒ los dos de la 190 (`All-Hands-AI/OpenHands`,
`google/transit`) eran el grueso y la firma no escala; **> 40** ⇒ es un proyecto y hay que partirlo.
⚠️ **Límite declarado al sellar:** el corte **≥ 6x** deja **fuera** a `google/transit` (2 menciones), que
la 190 ya confirmó renombrado. **La cota mide la cola cara, no el corpus entero**, y por eso **no
puede** concluir nada sobre los 1.947 slugs restantes.

### `191-P4` 🥇 — ¿El censo guarda predecesor y sucesor a la vez? · red: ~2 `ls-remote`/grupo
**Métrica:** de los **81 grupos de OWNERS REALMENTE DISTINTOS** (denominador **corregido** en el punto 5,
no los 76 nominados ni los 93 crudos), cuántos resultan ser **pares predecesor/sucesor por identidad de
HEAD**; el resto serán **nombres genéricos** (`Patrón 487`).
**ACIERTO si el número cae en `[2, 25]`.**
🔴 **Perdible por los dos lados:** **0–1** ⇒ `OpenHands` era anecdótico; **> 25** ⇒ el censo **duplica
por renombrado a escala** y el denominador de **toda** medición de esta KB está inflado.

### `191-P5` — Canal mandado REGIONAL, sellado como UMBRAL · red
**Métrica:** número de slugs **`github.com` NUEVOS** (no en censo, comprobado **con `-i`**, `188-D5`)
devueltos por las **4 consultas regionales mandadas** (North America, EMEA, APAC, LATAM).
**ACIERTO si ≤ 1.** Sellado **como umbral y NO como cero** (nominación 5 de la 190): si sale **0**, es la
**37.ª saturación consecutiva**.

### `191-P6` — Canal mandado GLOBAL, con la prueba de renombrado y la de nombre **EN EL NUMERADOR** · red
**Métrica:** número de repositorios **genuinamente nuevos y de la industria** devueltos por las **4
consultas globales mandadas**, **después** de descontar, *dentro del numerador* (ésta es la corrección
que pide la nominación 5, y que a la 190 le faltó): **(a)** los ya censados con `-i`; **(b)** los que la
**firma de renombrado** revela que son el **nombre VIEJO** de un miembro del censo; **(c)** los que la
**prueba de nombre** (`Patrón 487`) revela **fork homónimo divergente**; **y (d)** los que no son de
travel. De los supervivientes, **licencia LEÍDA DEL FICHERO**, nunca del badge ni de la API.
**ACIERTO si el número cae en `[1, 12]`.**
🔴 **Perdible por los dos lados:** **0** ⇒ el canal global también está agotado y la 192 debe dejar de
correrlo como fuente de filas; **> 12** ⇒ el pozo **no** se está secando y las tres pasadas que lo
declararon en declive (188: 65,9 % → 189: 54,4 % → 190: 2 de 26, los 2 caídos) midieron otra cosa.

### ⚖️ Comparativa sellada (obligatoria)
**`191-P5` frente a `191-P6`, el MISMO día, sobre el MISMO censo y con el MISMO criterio de pertenencia
(`-i`).** **PRIMERA PIERNA = DENOMINADOR** (`Patrón 482`): si el número de **candidatos** de las
regionales no se mide, `191-P5` **no se puntúa** aunque salga 0. Un 0 regional sólo significa
«saturado» **si hubo candidatos que descartar**; si no los hubo, significa **«el canal no devolvió
nada»**, que es un estado distinto y se escribe así.

## Lo que esta pasada NO va a intentar (declarado para que no se lea como cobertura)

- **Reconstruir el censo** si `191-P1` sale por encima de 450: se declara y se nomina, no se improvisa.
- **Barrer los 2.138 slugs** con la firma de renombrado: son ~4.276 peticiones. `191-P3` sella **191**.
- **La licencia de `gmilano/travel-kb`** (**50.ª pasada**): **no es resoluble desde aquí**. Decisión del
  dueño del repositorio.
- **Arreglar la rotación**: `191-G?` se limitará a **re-medirla**. No se puede fusionar `main` desde esta
  sesión, y fingir lo contrario sería el control fabricado que la 190 ya nombró.
