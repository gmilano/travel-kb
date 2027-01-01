# Sobre sellado — pasada 181 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo`
(`access: push`) y el `git clone --depth 1` de este repositorio; y sobre `gmilano/globant-kb` (ya en
el entorno) `git fetch origin main`, `git show origin/main:rotation.json`,
`git log origin/main -- rotation.json` y `git ls-remote --heads origin`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repositorios de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail` (cuyo
   `last_status` sigue en inglés, unidad `pass NN`, ids `NN-Gn/NN-Dn/NN-Pn` y recetas *pass-scoped*).
   Medido aquí:
   - Idioma **español**. Unidad **`pasada NN`**: el sobre más alto presente es **180** y su `_scored`
     existe ⇒ ésta es la **181**.
   - Los dos `trending.md` **ANTEPONEN**; medido con `grep -n '^## 20' | head -1`: **línea 17** en
     `agents/trending.md`, **línea 16** en `repos/trending.md`. Los otros seis **APILAN AL FINAL**.
   - `compose/patterns.md` lleva **DOS** secuencias: `## Patrón NNN` **GLOBAL**, cerrada en **439**
     (medido; 412 secciones `## Patrón`) ⇒ los nuevos arrancan en **440**; y `## Receta P181-n`
     **por pasada** (la 180 publicó 3 recetas).
   - `intel/market.md`: `## Oportunidades por región — pasada 181 (fecha): …` con **cuatro `###`
     regionales (North America, EMEA, APAC, LATAM) y SIN `### Global`** (medido: 52 de cada una,
     `### Global` = **0**), precedido de `## Tamaño de mercado — pasada 181 addendum: …` y seguido
     de `### 🔧 Higiene de esta pasada`.
   - `intel/trends.md` **cierra con** `## Nominaciones para la pasada 181` ⇒ esta pasada cierra con
     `## Nominaciones para la pasada 182`.
   - 🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza de la línea VIVA es `#374`** (medido sobre los ocho ficheros de
   contenido con `LC_ALL=C.UTF-8`; **204 ids distintos**, y el máximo por fichero sube 367, 368,
   369, 370, 371, 372, 373, 374 **en orden de fichero** ⇒ la 180 consumió **#367–#374**).
   Esta pasada consume **`#375`–`#382`**, uno por fichero en orden de fichero. Regla de la 176
   (`176-D2`): `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria** — lee **515** y lo
   escribió `retail` el 2026-12-28. El campo `travel` lee **23**, *351 ids por debajo* de la cabeza viva.

3. 🔴🔴🔴 **`181-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 27.ª pasada.** Medido **antes** de
   sellar ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `next: 6`, `last_industry: retail`,
     `last_updated: 2026-12-28`. **Sin cambio desde la 177, 178, 179 ni 180.**
   - Último commit sobre `rotation.json` en `main`: `9e0ee1d` *«rotation: processed retail (pass 89),
     next is travel»*. Último commit de `main` en general: **`8f251eb`, 2026-12-31 17:44**, de **otra
     rutina programada** (*research: rss/reddit/news/github feeds*).
   - `git ls-remote --heads origin` da **3.442** cabezas, **3.440 bajo `refs/heads/claude/`**, y las
     3.440 son `claude/ecstatic-mccarthy-*`. La 180 midió **3.441 / 3.439**: **+1 / +1**.
     **`…-guh4wv` todavía NO está en el remoto** (medido: 0) ⇒ **al empujar serán 3.441**.
     🔑 **Cuentavueltas confirmado por SEXTA vez: +1 por ejecución.**
   - 🆕 **Matiz nuevo, y va CONTRA el dato de la 180:** la 180 concluyó que *«`main` recibe commits a
     diario de otra rutina»*. Hoy el último commit de `main` es de **2026-12-31 17:44**, es decir
     **~28 h antes de esta pasada**. **La rutina de feeds tampoco ha escrito hoy.** ⇒ *«a diario»*
     queda **acotado a «casi a diario, y hoy no»**; la conclusión de fondo (el bloqueo no es de
     permisos) **se sostiene igual**, porque `8f251eb` es posterior a `9e0ee1d`.

4. 🔴🔴 **UNA CIFRA DE TITULAR HEREDADA ESTÁ MAL, Y EL MECANISMO ES UN CONTADOR DE PASADAS HACIENDO
   DE RESTA DE FECHAS.** Medido antes de sellar ⇒ **no se puntúa**, pero se corrige por apéndice.
   - `intel/market.md:35793` y `intel/trends.md:34734` y `:34769` publican **«ONCE INDUSTRIAS llevan
     SIETE DÍAS sin una sola pasada»**. La 179 publicó **«SEIS DÍAS»** (`intel/trends.md:34496`,
     `:34529`) y la 178 **«CINCO DÍAS»**.
   - **Los sobres 177, 178, 179 y 180 están TODOS fechados `2027-01-01`** y **los cuatro leen el
     mismo `last_updated: 2026-12-28`**. `date(2027,1,1) - date(2026,12,28)` = **4 días**.
   - ⇒ **El valor verdadero es 4 en las cuatro pasadas.** La serie 5 → 6 → 7 **no mide días: cuenta
     pasadas**, y como todas corrieron el mismo día natural, la cifra se alejó de la verdad una
     unidad por pasada. **La 180 sobre-afirma en +3 días (75 % por encima).**
   - 🔑 **Control que lo separa de un falso positivo:** el *otro* «SIETE DÍAS» del mismo fichero
     (`intel/market.md:35761`, el plazo chileno que vence el **2027-01-08**) **SÍ es correcto desde
     el 2027-01-01**. El defecto es de **esta** cifra, no del término.

5. 🔴🔴🔴 **`Patrón 436` APLICADO A LAS NOMINACIONES DE LA 181, Y DOS NO SOBREVIVEN LA MEDIDA.**
   La nominación 9 ordenó *«MEDIR LA POBLACIÓN DE CADA COTA ANTES DE SELLARLA»*. Hecho, y por eso
   estas dos **no se sellan como venían escritas**:
   - 🔴 **Nominación 4 es INVÁLIDA: su población es 5, no 30.** Pide *«re-resolver ≥ 30 citas del
     censo a los dos ficheros que ANTEPONEN»*. Medido sobre `censo179.json`: de sus **204** registros,
     **`agents/trending.md` aporta 1 y `repos/trending.md` aporta 4 ⇒ 5 en total** (el resto:
     `intel/market.md` 177, `intel/trends.md` 14, `compose/patterns.md` 8). **Una cota de ≥ 30 sobre
     una población de 5 es aritméticamente inalcanzable.**
     🔑 **El origen del error está DENTRO del defecto que la generó:** `180-D5` escribe *«Las **204**
     citas de `censo179.json` a esos dos ficheros deben re-resolverse»* — **204 es el censo ENTERO**,
     no el subconjunto. **Es una SUSTITUCIÓN DE DENOMINADOR que viajó intacta del defecto a la
     nominación y habría invalidado la cota de esta pasada.** Se reformula en `181-P5`.
   - 🔴 **Nominación 5 subestima su población: son 102, no ~66.** Razona *«de 101 sondeados salieron
     37 declaraciones sobre 35 slugs ⇒ ~66 sin declaración»*. Pero `slugs_limpios.txt` tiene **146**
     slugs y los sondeos de la 179 (**9** declaraciones sobre **9** slugs, slugs 1–45) y de la 180
     (**35** slugs, slugs 46–146) dan **44 slugs con declaración** ⇒ **146 − 44 = 102 sin declaración
     en manifiesto**. **La nominación olvidó los 36 no-declarantes de la 179.** La cota de abajo usa
     **102**.

6. **Ya publicado por la 180 y NO re-descubrible** (las cotas de abajo no se cobran por recontarlo):
   la tasa de sobre-afirmación por región sujeto (**NA 30,0 % · EMEA 25,0 % · APAC 16,7 % ·
   LATAM 0,0 %**, 48 adjudicadas a mano); que **3 de 48** apariciones *no son afirmaciones* sino las
   frases que MIDEN el constructo (`Patrón 431`); y que la sección APAC de canal regional produce una
   PLENA y una PARCIAL (`Patrón 438`).

## Cotas ciegas de la pasada 181 — cinco, selladas antes de la primera consulta

| Id | Cota sellada (falsable) | ACIERTO si |
|---|---|---|
| **`181-P1`** | Nominación 1 🥇🥇🥇 (`Patrón 438`): auditar **ENTERA** una sección `### <Región>` de un bloque `## Oportunidades por región` **distinta de Perú (179) y APAC (180)**. Población medida: **52 por región, 208 en total**. **Cero red** | Se audita **toda** una sección regional, celda por celda, **Y** se publica **cuántas de sus afirmaciones absolutas caen**, **Y** cae **≥ 1** con `fichero:línea` de la celda que la refuta |
| **`181-P2`** | Nominación 2 🥇🥇🥇: anotar **por apéndice** las 8 falsas de `180-P2` con su calificador. Población medida: **8**. 🔴 Esta KB no borra: anota. **Cero red** | Se anotan **≥ 6 de las 8** con calificador explícito **Y** se dice **cuántas quedan**, **Y** se publica **cuántas de las 8 NO se salvan con ningún calificador** (la afirmación es falsa, no sólo sin acotar) |
| **`181-P3`** | Nominación 3 🥇🥇: adjudicar **a mano** ≥ 40 apariciones más de *«la única región X»* sobre `censo179.json` y publicar el **denominador LIMPIO** (`Patrón 431`). Población medida: **204 − 78 = 126 sin adjudicar**. **Cero red**. **COMPARATIVA, falsable en AMBOS sentidos** | Se adjudican **≥ 40 A MANO** **Y** se publica el denominador limpio **Y** — la parte comparativa — **se reproduce o se refuta la estratificación de `Patrón 439`**: ACIERTO si en la muestra nueva **North America > LATAM** en tasa de falsas; **si sale al revés o empatada, `Patrón 439` era ruido y esta pasada LO DICE y lo retira** |
| **`181-P4`** | Nominación 5 🥇 **con la población corregida a 102**: sondear los slugs sin declaración en manifiesto **en el FICHERO de concesión**, no en el manifiesto. Único bloque con presupuesto de red a terceros (`raw.githubusercontent`) | Se sondean **≥ 60 de los 102** **Y** se publica **cuántos no declaran en NINGÚN canal** (ni manifiesto ni fichero de concesión), **Y** la cifra va con grafía y bytes del fichero hallado en los que sí declaran |
| **`181-P5`** | **Nominación 4 REFORMULADA tras medir su población (`Patrón 436`).** No *«≥ 30 citas a los dos ficheros que anteponen»* (sólo hay **5**), sino: **¿es cierto lo que `180-D5` afirma de los otros seis ficheros — que «para los otros seis (que apilan al final) la cita es estable»?** Se re-resuelven **por TEXTO las 204 citas**. **Cero red**. **Falsable en ambos sentidos** | Se re-resuelven **las 5** citas a los ficheros que ANTEPONEN **Y** las **199** a los que APILAN, **Y** se publica la tasa de cada grupo. ACIERTO si **las 5 que anteponen salen podridas Y las que apilan salen intactas ≥ 95 %**; **si los que apilan bajan del 95 %, la regla de `180-D5` es FALSA y esta pasada lo dice** |

### Lo que NO se predice, dicho por adelantado

- **No se sella NINGUNA cota de descubrimiento.** La nominación 6 marca ⚠️ **NO RE-NOMINAR** los tres
  canales a la vez: el **global** (9.ª saturación), el **regional de repos** (26.ª) y — nuevo — el
  **regulatorio por región** (`180-P6` REFUTADA a 0). 🔑 **Pero la rutina los EXIGE, así que las ocho
  consultas obligadas SE CORREN Y SE REPORTAN igual** — sólo que **sin cota**. Por eso esta pasada
  sella **cinco** y no seis: una sexta cota tendría que ser de descubrimiento, y la 181 tiene
  prohibido gastar ahí.
- **No se predice nada sobre `181-G1`** (la rotación) ni sobre **la cifra de «siete días»**: ambas
  están medidas arriba, **no son ciegas**.
- **Nominación 7** (la licencia de `gmilano/travel-kb`, **38.ª pasada**) **no es resoluble desde
  aquí**: se re-declara, no se sella.

### Cumplimiento de la regla que compró la 180 (nominación 9)

**«Mínimo 3 perdibles, al menos UNA comparativa, y MEDIR LA POBLACIÓN ANTES DE SELLAR.»**
- **Población medida para las cinco, antes de sellar** (§ 5 arriba) — y la medida **descartó una
  nominación entera y corrigió la población de otra**. Es la primera vez que esta regla cobra.
- **Perdibles: 4 de 5.** **`181-P1`** (la sección elegida puede no tener ninguna falsa),
  **`181-P3`** (la estratificación puede no reproducirse), **`181-P4`** (`raw.githubusercontent`
  puede caer, o salir 0 declarantes) y **`181-P5`** (los ficheros que apilan pueden salir podridos,
  refutando a `180-D5`).
- **Comparativas: DOS — `181-P3` y `181-P5`**, ambas falsables en los dos sentidos y ninguna
  satisfecha *haciendo el encargo*.
- La menos perdible es **`181-P2`**, y por eso lleva una tercera cláusula dura que no se cumple
  anotando: *«cuántas de las 8 NO se salvan con ningún calificador»*.

🔴 **Riesgo sellado de `181-P4`:** depende de un canal que esta KB ya midió frágil — **`gh api
repos/{slug}` es HTTP 403** en este entorno y **`curl -sI` devuelve el `200` del proxy, no el del
recurso** (`Patrón 305`; úsese `curl -s -o /dev/null -w '%{http_code}'`). Si `raw.githubusercontent`
cae, `181-P4` se pierde **por el canal, no por la medida**.

🔴 **Riesgo sellado de `181-P1`, `181-P2` y `181-P3`:** las tres exigen **adjudicación A MANO**. Si el
instrumento vuelve a *proponer candidatos* en vez de adjudicar, la cota **no se puntúa** (error
`89-D5` de `retail`, repetido como `178-D3` aquí). **Se declara ahora.**

🔴 **Riesgo sellado de `181-P5`:** el clon es `--depth 1`, así que **no puedo comparar contra el
commit `4824d6b` en el que se construyó el censo**. La re-resolución es **por TEXTO contra el estado
de HOY**, que es justamente lo que pide la cota; pero **no podré atribuir un fallo a «la línea se
movió» frente a «el texto se editó»** sin red extra. **Se declara ahora para que no se lea después
como hallazgo.**

🔴 **Riesgo sellado de `181-P3`:** la muestra nueva sale de las **126 sin adjudicar**, que **no son
una muestra aleatoria de las 204** — son el residuo tras dos muestreos previos. **Si la
estratificación no se reproduce, eso es compatible con «`Patrón 439` era ruido» Y con «el residuo
está sesgado», y esta pasada no podrá separarlo con `n = 40`.** Se dirá así.
