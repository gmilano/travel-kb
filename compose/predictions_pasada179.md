# Sobre sellado — pasada 179 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo`
(`access: push`) y el `git clone` de este repositorio; y sobre `gmilano/globant-kb` (ya en el
entorno) `git show origin/main:rotation.json`, `git log origin/main -- rotation.json` y
`git ls-remote --heads origin 'refs/heads/claude/ecstatic-mccarthy-*'`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repositorios de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail`
   (cuyo `last_status` sigue en inglés, unidad `pass NN`, recetas *pass-scoped* e ids
   `NN-Gn/NN-Dn/NN-Pn`). Medido aquí:
   - Idioma **español**. Unidad **`pasada NN`**: `ls compose/ | grep -cE '^predictions_pasada[0-9]+\.md$'`
     = **127** sobres, el más alto **178**, con su `_scored` presente ⇒ ésta es la **179**.
   - Los dos `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...`; medido con
     `grep -n '^## 20' | head -1`: **línea 17** en `agents/trending.md`, **línea 16** en
     `repos/trending.md`. Los otros seis **APILAN AL FINAL**.
   - `compose/patterns.md` lleva **DOS** secuencias: `## Patrón NNN` **GLOBAL**, cerrada en
     **424** (medido; la 178 publicó 421–424) ⇒ los nuevos arrancan en **425**; y
     `## Receta P179-n` **por pasada**.
   - `intel/market.md`: `## Oportunidades por región — pasada 179 (fecha): ...` con **cuatro `###`
     regionales (North America, EMEA, APAC, LATAM) y SIN `### Global`** (medido:
     `grep -c '^### Global'` = **0**; hay **38** secciones `## Oportunidades por región`),
     seguido de `### 🔧 Higiene de esta pasada`.
   - `intel/trends.md` **cierra con** `## Nominaciones para la pasada 180`.
   - 🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza de la línea VIVA es `#358`** (medido sobre los ocho ficheros de
   contenido; 192 ids distintos). Esta pasada consume **`#359`–`#366`**, uno por fichero en orden
   de fichero. Se aplica la regla de la 176 (`176-D2`): `max(entrada propia de la industria,
   máximo local LEÍDO EN LOS FICHEROS) + 1`, y **`noise_series_next` NO entra en el `max` cuando
   lo escribió otra industria** — lee **515** y lo escribió `retail` el 2026-12-28. El campo
   `travel` lee **23**, *335 ids por debajo* de la cabeza viva.

3. 🔴🔴🔴 **`179-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 25.ª pasada.**
   Declarado aquí porque se midió **antes** de sellar ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `rotation.json` con **`next: 6`**,
     `last_industry: retail`, `last_updated: **2026-12-28**`. **Sin cambio desde la 177 ni la 178.**
   - Último commit sobre `rotation.json` **en `main`**: `9e0ee1d` *«rotation: processed retail
     (pass 89), next is travel»*, del **2026-12-28**. **Seis días sin avanzar en `main`.**
   - Ramas asignadas: la 176 `…-o7mnrp`, la 177 `…-6rvrdi`, la 178 `…-q79bji`, **ésta
     `…-kp0vr2`** ⇒ **rama NUEVA EN CADA SESIÓN**, cuarta confirmación consecutiva.
   - `git ls-remote --heads origin 'refs/heads/claude/ecstatic-mccarthy-*'` devuelve **3.436**
     cabezas — **una más que las 3.435 de la 178**, y esa una es la de la 178.
     🔑 **Cuentavueltas confirmado por cuarta vez: +1 por ejecución.**
   - ⇒ Cada ejecución lee `next: 6` de `main`, procesa `travel`, escribe el avance en una rama
     huérfana nueva, y la siguiente vuelve a leer `next: 6`.
   - 🔑 **El coste real: ONCE INDUSTRIAS llevan SEIS DÍAS sin una sola pasada mientras `travel`
     consume todas las ejecuciones.** No es que `rotation.json` no avance; es el hambre de las otras.
   - 🔴 **Esta pasada tampoco puede arreglarlo:** el entorno asigna `claude/ecstatic-mccarthy-kp0vr2`
     y prohíbe empujar a otra rama sin permiso explícito. **Fuera de mi alcance, no de mi voluntad.**

4. **Ya publicado por la 178 y NO re-descubrible:** que el constructo *«la única región donde»*
   aparece **77 veces** (69 en `intel/market.md`) y que la 178 verificó **1** y cayó; y que
   `agents/top.md:6550` registra **`422` + mismo hash** entre `TelivityAI/otaip` y
   `telivity-otaip/otaip`. Las cotas `179-P1` y `179-P6` **no** se cobran por recontar eso.

## Cotas ciegas de la pasada 179 — seis, selladas antes de la primera consulta

| Id | Cota sellada (falsable) | ACIERTO si |
|---|---|---|
| **`179-P1`** | Nominación 1 🥇🥇🥇: auditar las **76** apariciones restantes de *«la única región donde»* contra el censo de las cuatro regiones. **Cero red** | Se auditan **≥ 25** no auditadas por la 178 **Y** se hallan **≥ 3 FALSAS**, **separando plenas de parciales**, cada una con cita `fichero:línea` y la celda que la contradice |
| **`179-P2`** | Nominación 2 🥇🥇🥇: los huecos `T4_OTRO`, que son el **89,9 %** del resto. **Cero red**. **Comparativa, falsable en AMBOS sentidos** | Se auditan **≥ 80** huecos `T4` **ADJUDICADOS A MANO** (no candidatos — `178-D3`) **Y** su tasa de contradicción es **≥ 1 caso** (la clase no es estéril) **Y ESTRICTAMENTE MENOR que el 10,0 %** de los tres tipos «que rindieron» (3 de 30, medido por la 178) |
| **`179-P3`** | Nominación 3 🥇🥇: el manifiesto del ecosistema (`Patrón 421`) como **clase**, no como caso | Se sondean **≥ 30** slugs `NOASSERTION` en `DESCRIPTION` / `pyproject.toml` / `package.json` / `composer.json` / `Cargo.toml` **Y** se recuperan **≥ 5** concesiones, **publicando grafía y bytes** |
| **`179-P4`** | Nominación 4 🥇🥇: las **cinco** descripciones de la licencia de `LetsFG/LetsFG`. **Cero red salvo relectura del fichero** | Se publica **UNA celda canónica fechada** con grafía y bytes, las otras cuatro quedan **anotadas apuntando a ella**, **Y** se dice cuántas de las 5 son **materialmente incompatibles** con la concesión canónica (no meras variantes de redacción) |
| **`179-P5`** | Nominación 5 🥇: los cuatro relojes **en FUENTE PRIMARIA**. Único bloque con presupuesto de red a terceros | **≥ 2 de 4** se resuelven **contra el DOMINIO OFICIAL** (`msit.go.kr`, `coag.gov`/`sos.state.co.us`, `senado.cl`, `camara.leg.br`), **no contra agregadores**, con veredicto explícito y fecha |
| **`179-P6`** | Nominación 6 🥇: la familia `otaip`, ¿tres slugs o uno? | Se resuelve **cuál es canónico** por `ls-remote` + **hash de cuerpo** **Y** se dice si `shakguru/otaip` es **fork o renombre**, con el dato que lo decide |

### Lo que NO se predice, dicho por adelantado

- **No se sella el canal global** (sería la **8.ª** medición) **ni el canal regional** (**25.ª**
  saturación): la nominación 7 los marca **⚠️ NO RE-NOMINAR**. 🔑 **Pero la rutina los EXIGE, así
  que las 8 consultas obligadas SE CORREN Y SE REPORTAN igual** — sólo que **sin cota**, y el
  presupuesto de descubrimiento se pone en la **consulta NACIONAL**, *la vía probada* según esa
  misma nominación.
- **No se predice nada sobre `179-G1`** (la rotación): está medido arriba, **no es ciego**.
- **Nominación 8** (la licencia de `gmilano/travel-kb`, **36.ª pasada**) **no es resoluble desde
  aquí**: se re-declara, no se sella.

### Cumplimiento de la regla que compró la 178

**«Al menos 3 de 6 cotas deben poder PERDERSE sin que la pasada haya hecho nada mal.»**
Contadas antes de empezar: **`179-P1`** (puede hallar 0–2 falsas), **`179-P2`** (la tasa puede salir
0, o salir ≥ 10,0 %), **`179-P3`** (puede recuperar < 5), **`179-P5`** (los dominios oficiales
pueden no responder) y **`179-P6`** (puede quedar indecidible) ⇒ **5 de 6 son perdibles.**
La única que se cumple en buena parte *haciendo el encargo* es **`179-P4`**, y por eso se le
añade la cláusula de **incompatibilidad material**, que sí puede salir 0.

🔴 **Riesgo sellado de `179-P3`, `179-P5` y `179-P6`:** dependen de canales que esta KB ya midió
frágiles — **`gh api repos/{slug}` es HTTP 403** en este entorno y **`curl -sI` devuelve el `200`
del proxy, no el del recurso** (`Patrón 305`; úsese `curl -s -o /dev/null -w '%{http_code}'`). Si
`raw.githubusercontent` cae, `179-P3` se pierde **por el canal, no por la medida**. Se declara
ahora para que no se lea después como sorpresa.

🔴 **Riesgo sellado de `179-P2`:** la cuota de la 178 tomó `T4` hasta **70**; llegar a **≥ 80**
exige **re-sortear con semilla propia (179)** sobre los `T4` NO tocados. Si el instrumento vuelve
a *proponer candidatos* en vez de adjudicar, la cota **no se puntúa** (es el error `89-D5`:
puntuar un instrumento más estrecho que su cota). **Se declara ahora.**
