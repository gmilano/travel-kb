# Sobre sellado — pasada 183 (`travel`) — 2027-01-01

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada183.md` = vacío.
> **Serie de ruido #391.**

Regla de sellado heredada (nominación 10 de la 182): **mínimo 3 perdibles, ≥ 1 comparativa,
población medida antes de sellar** (`Patrón 443`), **y la cláusula nueva que compró `182-D2`:
toda cota sobre un clasificador o un extractor se puntúa contra un PATRÓN DE ORO ADJUDICADO A
MANO, nunca contra el estado publicado anteriormente**, porque un recuento de diferencias mete
mejora y regresión en el mismo saco.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada.** El `last_status` de
   `rotation.json` lo escribió `retail` y viene **en inglés, con unidad `pass NN`, ids
   `NN-Gn/NN-Dn/NN-Pn` e instrumentos en `compose/code/pNN-slug/`**. **No se hereda ninguna.**
   Medido aquí:
   - Idioma **español**. Unidad **`pasada NN`**: el sobre más alto es **182** y su `_scored`
     existe ⇒ ésta es la **183**.
   - Los dos `trending.md` **ANTEPONEN** (medido `grep -n '^## 20' | head -1`: **línea 15** en
     `agents/trending.md`, **línea 14** en `repos/trending.md`; la 182 midió 17 y 16 y las
     secciones que añadió movieron el punto de inserción). Los otros **seis APILAN AL FINAL**
     (medido sobre las cabeceras de hunk de `7c2b198`: `@@ -12384,3`, `@@ -12997,3`,
     `@@ -7905,3`, `@@ -36010,3`, `@@ -34976,3`, `@@ -24236,3`).
   - `compose/patterns.md`: `## Patrón NNN` es **GLOBAL**, cerrada en **449** (422 encabezados,
     de 16 a 449) ⇒ los nuevos arrancan en **450**. `## Receta P183-n` es **por pasada**.
   - `intel/market.md`: `## Oportunidades por región — pasada 183 (fecha): …` con **cuatro `###`
     regionales (North America, EMEA, APAC, LATAM) y SIN `### Global`** (medido:
     `grep -cE '^### Global'` = **0**), precedido de `## Tamaño de mercado — pasada 183
     addendum: …` y seguido de `### 🔧 Higiene de esta pasada`.
   - `intel/trends.md` cierra con `## Nominaciones para la pasada 184`.
   - 🔴 **`travel` NO tiene `Makefile`** (medido: no existe) ⇒ cualquier `make gate` / `make accuse`
     aquí sería un **control fabricado**. Son de `media`.

2. **LA SERIE DE RUIDO: la cabeza viva es `#390`** (medido sobre los ocho ficheros de contenido:
   **430 apariciones** de `Serie de ruido #NNN`, máximo **390**, y los ocho ids `#383`–`#390`
   repartidos uno por fichero ⇒ la 182 consumió esa tanda). Esta pasada consume **`#391`–`#398`**,
   uno por fichero en orden de fichero.
   🔴 **Regla de `travel` (`176-D2`), que NO es la de `retail`:**
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria.** Lee **515**,
   escrito por `retail` el 2026-12-28. **Aplicar la regla de `retail` aquí habría publicado
   `#516`–`#523` y abierto un hueco de 125 ids en la serie propia.** El campo `travel` lee **23**,
   **367 ids por debajo** de la cabeza viva ⇒ leerlo solo habría re-emitido 367 ids ya en uso.
   **Octava industria-pasada que encuentra la trampa.**

3. 🔴🔴🔴 **`183-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 29.ª pasada.** Medido **antes** de
   sellar ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `next: 6`, `last_industry: retail`,
     `last_updated: 2026-12-28`. **Sin cambio desde la 177.**
   - Último commit sobre `rotation.json` en `main`: **`9e0ee1d`** *«rotation: processed retail
     (pass 89), next is travel»*. Último commit de `main` en general: **`8f251eb`,
     2026-12-31 17:44**, de **otra rutina programada** (*research: rss/reddit/news/github feeds*).
   - `git ls-remote --heads origin`: **3.444** cabezas, **3.442** bajo `refs/heads/claude/`.
     La 182 midió **3.443 / 3.441** ⇒ **+1 / +1**. **`…-u4xxcf` todavía NO está en el remoto**
     (medido: **0**) ⇒ al empujar serán **3.443** bajo `claude/`.
     🔑 **Cuentavueltas confirmado por OCTAVA vez: +1 rama huérfana por ejecución.**
   - **Días sin pasada de las otras once: `date(2027,1,1) − date(2026,12,28)` = 4.**

4. 🔴🔴🔴 **EL DEFECTO QUE CORRIGE LA NOMINACIÓN 2 ANTES DE GASTARLA: «los 88 cuerpos ya están
   descargados» ES FALSO.** Medido antes de sellar ⇒ **no se puntúa**, pero **reformula la cota**.
   - La nominación 2 de la 182 dice literalmente **«Red: cero (los 88 cuerpos ya están
     descargados)»**. **No están en el repositorio.** `compose/code/p182-entrada/` contiene
     `descarga182.log` (**slug, rama, fichero, código, bytes** — 88 líneas) pero **ningún cuerpo**.
     Las únicas coincidencias de *«Redistribution and use in source»* bajo ese directorio están en
     `brazos182.py` y `clasifica182.py` (**son regex del clasificador**) y en la columna
     `evidencia_C` de `brazos182.tsv` (**un fragmento de evidencia, no el cuerpo**).
   - El contenedor de cada pasada es **efímero**: lo que la 182 descargó a un directorio temporal
     **no sobrevivió**. Pasadas anteriores **sí** guardaron cuerpos (`compose/code/p1??-*/cuerpos*`,
     `compose/pasada1??_cuerpos`); **la 182 no.**
   - ⇒ **`183-P2` lleva presupuesto de red explícito (~88 peticiones a `raw.githubusercontent.com`)
     y la cota EXIGE volver a descargar.** 🔑 **Una nominación que promete «cero red» apoyada en
     artefactos que no están versionados es una nominación que no se puede cumplir como está
     escrita; esto se arregla GUARDANDO LOS CUERPOS ESTA VEZ.**
   - **Canal verificado antes de sellar:** `raw.githubusercontent.com` devuelve **200** en los dos
     slugs sondeados (`Abrechen2/TravStats`, `Bahmni/openmrs-module-bahmniapps`), medido con
     `curl -s -o /dev/null -w '%{http_code}'`. Y **`curl -sI` sigue sin estar roto**: su primera
     línea es `HTTP/1.1 200 Connection Established`, **del proxy** (cerrado en la 143; **no se
     re-nomina**).

5. **Poblaciones medidas antes de sellar** (`Patrón 443`):
   - **Nominación 1:** unidad = **item numerado del § «Lo que YA estaba medido» marcado con 🔴**
     (es la forma exacta que tenía `182-D1`: *«presentó como hallazgo nuevo, con 🔴🔴🔴»*).
     Censo: **178 → 1, 179 → 1, 180 → 1, 181 → 3, 182 → 2 = 8 items** sobre **24 items totales**.
     Corpus contra el que se cruzan: **422 encabezados `## Patrón`**.
   - **Nominación 2:** `objetivos182.tsv` tiene **88** slugs; `adjudica182.tsv` tiene **47 líneas
     = 46 adjudicadas + cabecera** ⇒ **faltan exactamente 42** (medido con `comm -23`).
   - **Nominación 3:** el brazo C acierta **23 de las 46** adjudicadas (medido
     `$2==$6`) ⇒ ése es el suelo de la prueba de regresión.
   - **Nominación 4:** `MULTI` son **8 de 46**, nombradas:
     `0lucamarangon-qhse/green-claims-it`, `CIA-Oceanix/GeoTrackNet`,
     `OpenTripPlanner/OpenTripPlanner`, `backmarket-oss/dac7`, `hyperknot/openfreemap`,
     `interline-io/transitland-lib`, `opentripplanner/OpenTripPlanner`, `w3c/baggage`.
     🔑 **El duplicado por caja que pide la nominación 6 está DENTRO de esta lista**
     (`OpenTripPlanner/` vs `opentripplanner/`) ⇒ se resuelve aquí, no en una cota aparte.

## Cotas ciegas de la pasada 183 — cinco, selladas antes de la primera consulta

| Id | Qué se predice | Cota que decide |
|---|---|---|
| **`183-P1`** | **Nominación 1.** Los 8 items marcados con 🔴 de los sobres 178–182 se cruzan contra los 422 `## Patrón` publicados. **Predicción: ≥ 2 de los 8 son RE-DESCUBRIMIENTOS** (el patrón que ya los cubría existía **antes** de la fecha del sobre que los presentó como nuevos) | **ACIERTO si se publican los 8 con veredicto y ≥ 2 salen re-descubrimiento, cada uno con el número de `## Patrón` que ya lo cubría y la pasada en que se publicó.** 🔴 **REFUTADA si son 0 o 1**: entonces `182-D1` fue un caso aislado y no un orden de trabajo equivocado. **Cero red.** **PERDIBLE** |
| **`183-P2`** | **Nominación 2, con el presupuesto de red que el § 4 le devuelve.** Se re-descargan los 88 cuerpos **y se GUARDAN en `compose/code/p183-oro/cuerpos/`**, se adjudican a mano las **42** que faltan y se puntúan los tres brazos sobre las **88 completas**. **Predicción direccional: la exactitud de los tres brazos sobre las 88 será MAYOR que sobre el subconjunto en disputa** (A 26,1 %, B 32,6 %, C 50,0 %), **porque las 42 no disputadas son justo donde los brazos coinciden** | **ACIERTO si se descargan ≥ 80 de 88 (`200`), se adjudican las 42 Y se publican las tres exactitudes sobre 88 Y las tres suben respecto de su cifra sobre las 46.** 🔴 **REFUTADA si alguna de las tres NO sube.** **Red: ~88 peticiones.** **PERDIBLE** |
| **`183-P3`** | 🥇 **LA COMPARATIVA. Dos hipótesis rivales sobre POR QUÉ los tres brazos coinciden en 42 filas, enfrentadas sobre el mismo patrón de oro.** **H-FÁCIL:** coinciden porque esos ficheros son inequívocos ⇒ la adjudicación a mano los confirma casi todos. **H-MODO-COMÚN:** coinciden porque los tres brazos comparten ascendencia y por tanto comparten defecto ⇒ el acuerdo **no es evidencia de acierto** y los fallos estarán **concentrados en un mecanismo nombrable**, no repartidos | **ACIERTO (H-FÁCIL) si ≥ 38 de 42 filas de acuerdo se confirman contra el oro** (≥ 90,5 %). 🔴 **REFUTADA (H-MODO-COMÚN) si < 38 de 42, Y en ese caso la pasada debe NOMBRAR el mecanismo compartido** y cuántos de los fallos caen en él. **Falsable en los dos sentidos y NO satisfacible haciendo el encargo**: adjudicar las 42 es el trabajo de `183-P2`; *qué significa el acuerdo* no se responde adjudicando. **Cero red extra.** **PERDIBLE** |
| **`183-P4`** | **Nominación 3.** Las 4 regresiones del brazo C (`182-D3`, `182-D4`): **SPDX sólo si está en cabecera**; **W3C y el aviso GNU antes que la frase de cuerpo de BSD**; y una clase `PRIVATIVA` que distinga el *«All rights reserved»* del preámbulo BSD del de un EULA por la señal medida (*«End User Licence»* / *«portfolio purposes only»*) | **ACIERTO si las 4 se resuelven Y la prueba de regresión sobre las 46 adjudicadas NO baja de 23 aciertos del brazo C.** 🔴 **REFUTADA si arreglar las 4 rompe aunque sea una de las 23.** **Cero red.** **PERDIBLE** |
| **`183-P5`** | **Nominación 4 (`Patrón 449`) + el duplicado por caja de la 6.** Las 8 filas `MULTI` pasan a `{familia, ámbito}` en `agents/top.md`, `repos/foundations.md` y `verticals/solutions.md`, y se publica **POR COMPONENTE** qué parte de `OpenTripPlanner` es Apache-2.0 y cuál LGPL | **ACIERTO si las 8 filas nombradas admiten `{familia, ámbito}` Y se nombran los componentes de OTP con su familia Y se resuelve si `OpenTripPlanner/OpenTripPlanner` y `opentripplanner/OpenTripPlanner` son el mismo repositorio** (`git ls-remote` a los dos). **Red mínima.** **MENOS PERDIBLE: anotar es trabajo, no apuesta** — por eso lleva la cláusula dura de *por componente*, que sí puede fallar |

### Lo que NO se predice, dicho por adelantado

- **Nominación 7 se respeta: ni una cota en descubrimiento.** Las tres saturaciones van por
  **canal global (11.ª)**, **regional de repos (28.ª)** y **regulatorio por región (3.ª)**.
  Las ocho consultas mandadas **se corren igual** y **el resultado se escribe, incluido el cero**,
  pero **no puntúa**: un canal saturado no es una predicción, y gastar una cota en él es lo que
  la 182 evitó y por eso cerró 4–1.
- **Nominación 5** (lista blanca de manifiestos sobre los 139 slugs restantes, ~700 peticiones) y
  **nominación 6** (re-enumerar la población con 146 `git ls-remote`) **no se sellan**: el
  presupuesto de red de esta pasada se va en `183-P2`, que es la que desbloquea a las otras tres
  cotas. **Se re-nominan para la 184 con su cifra intacta.**
- **Nominación 8** (la licencia de `gmilano/travel-kb`, **41.ª pasada**) **no es resoluble desde
  aquí**: es decisión del dueño. Se vuelve a dejar escrita, no sellada.

### Cumplimiento de la regla de sellado

- **Perdibles declaradas: 4 de 5** (`P1`, `P2`, `P3`, `P4`). La menos perdible es **`P5`**, y se
  dice aquí y no en la puntuación.
- **Comparativa: 1** (`183-P3`), **falsable en los dos sentidos** y **no satisfacible haciendo el
  encargo**.
- **Población medida antes de sellar para las cinco** (§ 5). Y **volvió a cobrar por tercera
  pasada consecutiva**: el § 4 **devuelve a `183-P2` el presupuesto de red que su nominación le
  negaba**, y el § 5 **mete el duplicado por caja de la nominación 6 dentro de `183-P5`** en vez
  de gastar una cota aparte en él.
- **Cláusula `182-D2` aplicada:** `P2`, `P3` y `P4` son cotas sobre un clasificador y **las tres
  se puntúan contra el patrón de oro adjudicado a mano**, ninguna contra el estado publicado.
- **Si la pasada cierra perfecta**, decir qué cota era **menos perdible de lo que el sobre creía**.
