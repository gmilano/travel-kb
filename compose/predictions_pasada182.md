# Sobre sellado — pasada 182 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo`
(`access: push`) y el `git clone --depth 1` de este repositorio; y sobre `gmilano/globant-kb` (ya en
el entorno) `git fetch origin main`, `git show origin/main:rotation.json`,
`git log origin/main -- rotation.json` y `git ls-remote --heads origin`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repositorios de terceros.** Todo lo demás se midió **en local, sobre el clon**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada** (regla de la 181: no heredar las de
   `retail`, cuyo `last_status` sigue en inglés con unidad `pass NN` e ids `NN-Gn/NN-Dn/NN-Pn`):
   - Idioma **español**. Unidad **`pasada NN`**: el sobre más alto es **181** y su `_scored` existe
     ⇒ ésta es la **182**.
   - Los dos `trending.md` **ANTEPONEN** (medido `grep -n '^## 20' | head -1`: **línea 17** en
     `agents/trending.md`, **línea 16** en `repos/trending.md`). Los otros seis **APILAN AL FINAL**.
   - `compose/patterns.md`: `## Patrón NNN` **GLOBAL** cerrada en **444** ⇒ los nuevos arrancan en
     **445**; `## Receta P182-n` es **por pasada**.
   - `intel/market.md`: `## Oportunidades por región — pasada 182 (fecha): …` con **cuatro `###`
     regionales (North America, EMEA, APAC, LATAM) y SIN `### Global`**, precedido de
     `## Tamaño de mercado — pasada 182 addendum: …` y seguido de `### 🔧 Higiene de esta pasada`.
   - `intel/trends.md` cierra con `## Nominaciones para la pasada 183`.
   - 🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza viva es `#382`** (medido sobre los ocho ficheros; **242 ids
   distintos**, y el máximo por fichero sube 375, 376, 377, 378, 379, 380, 381, 382 **en orden de
   fichero** ⇒ la 181 consumió **#375–#382**). Esta pasada consume **`#383`–`#390`**, uno por fichero
   en orden de fichero. Regla de la 176 (`176-D2`):
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria** — lee **515**,
   escrito por `retail` el 2026-12-28. El campo `travel` lee **23**, *359 ids por debajo* de la cabeza.

3. 🔴🔴🔴 **`182-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 28.ª pasada.** Medido **antes** de sellar
   ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `next: 6`, `last_industry: retail`,
     `last_updated: 2026-12-28`. **Sin cambio desde la 177.**
   - Último commit sobre `rotation.json` en `main`: `9e0ee1d` *«rotation: processed retail (pass 89),
     next is travel»*. Último commit de `main` en general: **`8f251eb`, 2026-12-31 17:44**, de **otra
     rutina programada** (*research: rss/reddit/news/github feeds*) — **~29 h antes de esta pasada**.
   - `git ls-remote --heads origin` da **3.443** cabezas, **3.441** bajo `refs/heads/claude/`. La 181
     midió **3.442 / 3.440**: **+1 / +1**. **`…-7m3ypw` todavía NO está en el remoto** (medido: 0)
     ⇒ al empujar serán **3.442**. 🔑 **Cuentavueltas confirmado por SÉPTIMA vez: +1 por ejecución.**
   - **Días sin pasada de las otras once: `date(2027,1,1) − date(2026,12,28)` = 4.** Se escribe **4**,
     no 5 ni 8: la serie «cinco → seis → siete» que corrigió la 181 **contaba pasadas, no días**.

4. 🔴🔴🔴 **EL DEFECTO QUE INVALIDA LA NOMINACIÓN 3 TAL COMO VENÍA ESCRITA: `181-P4` NO CLASIFICÓ
   FICHEROS DE LICENCIA — CLASIFICÓ LOS PRIMEROS 160 CARACTERES DE CADA UNO.** Medido antes de
   sellar ⇒ **no se puntúa**, pero **reformula la cota** (`Patrón 436`).
   - `compose/code/p181-concesion/barre181.sh` guarda el cuerpo así:
     `prim=$(head -c 400 "$f" | tr '\n\t' '  ' | sed 's/  */ /g' | cut -c1-160)`.
     **`head -c 400` y luego `cut -c1-160`.**
   - Medido sobre `concesion181.tsv` (102 filas): **74 filas miden exactamente 160 caracteres**, 4
     miden 159, 4 miden 158, 2 miden 155, 1 mide 157 — **85 de 102 están en el corte**. Y
     **79 filas tienen `bytes` del fichero real > 400 con cuerpo almacenado < 400 caracteres**
     (p. ej. `Abrechen2/TravStats`: **35.323 B** de fichero, **160 caracteres** guardados).
   - ⇒ `familia181.py` lee `concesion181.tsv`, así que **los 102 veredictos de familia de la 181 se
     calcularon sobre un prefijo de 160 caracteres, no sobre la concesión.**
   - 🔑 **La nominación 3 atribuye `181-D1`, `181-D2` y `181-D6` a «el mismo fallo en tres ramas del
     mismo `if`». Eso es una hipótesis sobre el CLASIFICADOR. Hay una hipótesis rival que la
     nominación no consideró: el fallo está en la ENTRADA, y ningún arreglo del `if` lo toca.**
     **`182-P1` las enfrenta en vez de asumir la primera.**

5. **Poblaciones medidas antes de sellar** (`Patrón 443`, la regla que compró la 180):
   - **Nominación 1:** `compose/code/p181-emea/censo_emea181.txt` tiene **28 líneas**
     (`fichero:línea` + texto), de las cuales la 181 declara **9 portadoras, 2 anotadas, 7 en pie**.
   - **Nominación 2:** población **1** (`intel/market.md:2822`). **Verificada in situ**: la línea
     reza *«NORTH AMERICA · el objeto perdido en custodia: ⚠️ LA ÚNICA REGIÓN DONDE EL PLAZO NO LO
     FIJA NINGUNA NORMA…»*.
   - **Nominación 3:** **88** cuerpos con fichero hallado + **14** `SIN_FICHERO` = **102** filas.
   - **Nominación 4:** `compose/code/p179-manifiesto/slugs_limpios.txt` tiene **146** entradas;
     **`grep` de extensión encuentra 3 rutas seguras** (`agents/top.md` L46,
     `repos/foundations.md` L124, `repos/trending.md` L125) más **`digitalbazaar/jsonld.js` L59**,
     que **sí es un repositorio real**. `181-D4` afirma **6 de 146**: las otras dos **no están
     identificadas en el fichero**, así que la cota exige nombrarlas.
   - **Nominación 5:** **7** slugs, verificados como `SIN_FICHERO` en `familia181.tsv`
     (líneas 16, 28, 37, 44, 57, 71, 74).

## Cotas ciegas de la pasada 182 — cinco, selladas antes de la primera consulta

| Id | Cota sellada (falsable) | ACIERTO si |
|---|---|---|
| **`182-P1`** | **Nominación 3 REFORMULADA como COMPARATIVA tras el § 4.** No *«arreglar el `if` y contar cambios»* —eso se satisface haciendo el encargo— sino **enfrentar las dos hipótesis rivales sobre un mismo patrón de oro**: ¿manda la ENTRADA truncada o mandan las ramas del `if`? **Brazo A** = clasificador ORIGINAL sobre los cuerpos **ÍNTEGROS** re-descargados. **Brazo B** = clasificador **ARREGLADO** (cabecera primero, `Patrón 440`; por-fichero y dos-licencias antes que las familias simples) sobre los **MISMOS prefijos de 160 caracteres**. Único bloque con presupuesto de red a terceros (~88 peticiones a `raw.githubusercontent`) | Se re-descargan **≥ 70 de los 88** cuerpos íntegros **Y** se publican **los dos recuentos de cambio de veredicto contra `familia181.tsv`**. **ACIERTO si A > B** (manda la entrada). 🔴 **REFUTADA si B ≥ A**: entonces la nominación 3 tenía razón y el § 4 es una distracción, **y esta pasada lo dice con los dos números** |
| **`182-P2`** | **Nominación 1 🥇🥇🥇:** anotar **por apéndice** las **7 celdas en pie** de `censo_emea181.txt` con su calificador, **y censar un SEGUNDO constructo absoluto** distinto de *«la única región…»*. Población: **7 en pie de 9 portadoras**. 🔴 Esta KB no borra: anota. **Cero red** | Se anotan **≥ 5 de las 7** con calificador explícito y `fichero:línea` **Y** se censa un segundo constructo absoluto publicando **cuántas celdas lo portan** **Y** se dice cuántas de ésas son **afirmaciones** y cuántas son las frases que MIDEN el constructo (`Patrón 431`) |
| **`182-P3`** | **Nominación 2 🥇🥇🥇:** reescribir por apéndice `intel/market.md:2822`, la única de las 8 de `181-P2` **no salvable por calificador**, **Y** medir cuántas OTRAS absolutas son **irreparables por acotación** (comparten el atributo con un par), no sólo mal escritas. Población de la reescritura: **1**. **Cero red**. **Falsable: el censo puede dar 0** | Se publica la reescritura como apéndice **Y** se publica **cuántas otras afirmaciones absolutas del censo comparten atributo con un par**, con `fichero:línea` de **al menos una** si existe, **o se declara 0 explícitamente** si no |
| **`182-P4`** | **Nominación 4 🥇🥇 vuelta contra sí misma.** La nominación ordena auditar `compose/code/p139-recorte/enumera_poblacion.py`. **Predicción sellada: ESE NO ES EL INSTRUMENTO.** Su regex sólo emite lo que sigue a `https://github.com/`, así que **no puede emitir `agents/top.md`**. **ACIERTO si el culpable es OTRO instrumento; REFUTADA si es ése.** **Red mínima** (verificar las sospechosas contra el remoto con `git ls-remote`) | Se nombra el instrumento que **sí** admitió rutas **con fichero y línea del predicado culpable** **Y** se publica **cuántas de las 146 entradas son rutas**, nombrando las **6** de `181-D4` o corrigiendo esa cifra **Y** cada sospechosa se verifica contra el remoto (porque `digitalbazaar/jsonld.js` demuestra que la extensión no decide) |
| **`182-P5`** | **Nominación 5 🥇:** sondear **README y manifiesto** de los **7** que no declaran en ningún canal probado, buscando **badge** o campo `license`. Población: **7**. **Falsable en ambos sentidos: pueden declarar 0** | Se sondean **los 7** **Y** se publica **cuántos declaran por un canal NO probado todavía**, con la cadena literal hallada **Y** —la parte que no se cumple haciendo el encargo— se dice de cada uno si el silencio es **privativo** (hay señal de reserva de derechos) o **descuido** (no hay señal de ninguna clase) |

### Lo que NO se predice, dicho por adelantado

- **No se sella NINGUNA cota de descubrimiento.** La nominación 6 marca ⚠️ **NO RE-NOMINAR** los tres
  canales **con cifra**: el **global** (10.ª saturación, 25/25), el **regional de repos** (27.ª, 0
  slugs) y el **regulatorio por región** (2.ª, 16/16 ya en la KB). 🔑 **Pero la rutina los EXIGE, así
  que las ocho consultas obligadas SE CORREN Y SE REPORTAN igual** — sólo que **sin cota**, y un
  hallazgo nuevo que aparezca ahí **se publica sin cobrarse como acierto**.
- **No se predice nada sobre `182-G1`** (la rotación) ni sobre **el truncamiento de 160 caracteres**:
  ambos están medidos arriba y **declarados, no ciegos**.
- **Nominación 7** (la licencia de `gmilano/travel-kb`, **39.ª pasada**) **no es resoluble desde
  aquí**: se re-declara, no se sella.

### Cumplimiento de la regla de sellado que compró la 181 (nominación 9)

**«Mínimo 3 perdibles, al menos UNA comparativa, MEDIR LA POBLACIÓN ANTES DE SELLAR, y —nuevo— si el
marcador cierra perfecto, decir QUÉ COTA era menos perdible de lo que el sobre creía.»**
- **Población medida para las cinco, antes de sellar** (§ 5). Y la medida **volvió a cobrar**: la
  nominación 3 se reformula entera (§ 4) y la nominación 4 **se invierte** en `182-P4`.
- **Perdibles: 4 de 5.** **`182-P1`** (A puede salir ≤ B), **`182-P3`** (el censo puede dar 0),
  **`182-P4`** (el culpable puede ser justo el instrumento nominado) y **`182-P5`** (pueden declarar 0).
- **Comparativa: `182-P1`**, falsable en los dos sentidos y **no satisfacible haciendo el encargo**:
  arreglar el clasificador y contar cambios la dejaría sin brazo A.
- **La menos perdible es `182-P2`** (anotar es trabajo, no apuesta), y por eso lleva una tercera
  cláusula dura que no se cumple anotando: separar **afirmaciones** de **frases que miden**.

🔴 **Riesgo sellado de `182-P1`:** depende de `raw.githubusercontent`, y el entorno ya midió que
**`gh api repos/{slug}` devuelve HTTP 403** y que **`curl -sI` devuelve el 200 del proxy, no el del
recurso** (`Patrón 305`, 18.ª pasada declarándolo; úsese `curl -s -o FICHERO -w '%{http_code}'`). Si
el canal cae, `182-P1` se pierde **por el canal, no por la medida**, y se dirá así.

🔴 **Riesgo sellado de `182-P1`, segunda parte:** el brazo B exige que yo escriba el clasificador
«arreglado». **Un clasificador que yo ajuste mirando los cuerpos íntegros estaría contaminado.**
Se declara el control: **el brazo B se escribe SÓLO con la regla de `Patrón 440` y las tres ramas que
la nominación 3 nombra, ANTES de abrir ningún cuerpo íntegro**, y se commitea antes del brazo A.

🔴 **Riesgo sellado de `182-P2` y `182-P3`:** las dos exigen **adjudicación A MANO**. Si el
instrumento vuelve a *proponer candidatos* en vez de adjudicar, la cota **no se puntúa**
(`89-D5` de `retail`, repetido como `178-D3` aquí).

🔴 **Riesgo sellado de `182-P5`:** `n = 7` es una población minúscula. **Ninguna tasa que salga de
ella se extrapolará**, y si los 7 declaran o ninguno lo hace, el resultado **no dice nada sobre los
otros 139**. Se declara ahora para que no se lea después como hallazgo.
