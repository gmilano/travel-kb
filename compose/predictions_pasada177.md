# Sobre sellado — pasada 177 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo` y el
`git clone --depth 50` de este repositorio; y sobre `gmilano/globant-kb` (ya en el entorno)
`git fetch origin main`, `git show origin/main:rotation.json`, `git rev-parse HEAD|origin/main`,
`git rev-list --count HEAD..origin/main`, `git log origin/main -- rotation.json` y un
`git ls-remote --heads origin`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repos de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail`
   (cuyo `last_status` las describe en inglés, unidad `pass NN`, recetas `P{NN}-{n}`
   *pass-scoped* y patrones sin secuencia global). Medido aquí: idioma **español**; unidad
   **`pasada NN`**, cerrada en **176** (`ls compose/ | grep -cE '^predictions_pasada[0-9]+\.md$'`
   = 125 sobres, el más alto 176, con su `_scored` presente) ⇒ ésta es la **177**. Los dos
   `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...`; medido con
   `grep -n '^## 20' | head -1`: **línea 17** en `agents/trending.md`, **línea 16** en
   `repos/trending.md`. Los otros seis **APILAN AL FINAL**. `compose/patterns.md` lleva **DOS
   secuencias**: `## Patrón NNN` **GLOBAL**, cerrada en **417** (medido) ⇒ los nuevos arrancan en
   **418**, y `## Receta P177-n` **por pasada**. `intel/market.md` con
   `## Tamaño de mercado — pasada 177 addendum: ...` y
   `## Oportunidades por región — pasada 177 (fecha): ...` con **cuatro `###` regionales
   (North America, EMEA, APAC, LATAM) y SIN `### Global`** (medido: `grep -c '^### Global'` = **0**),
   seguido de `### 🔧 Higiene de esta pasada`. `intel/trends.md` **cierra con**
   `## Nominaciones para la pasada 178`.
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza de la línea VIVA es `#342`** y esta pasada consume
   **`#343`–`#350`**, uno por fichero de contenido en orden de fichero. Se aplica la regla que
   **corrigió la 176** (`176-D2`): `max(entrada propia de la industria, máximo local LEÍDO EN LOS
   FICHEROS) + 1`, y **`noise_series_next` NO entra en el `max` cuando lo escribió otra
   industria** — lee **515** y lo escribió `retail`. El campo `travel` lee **23**, *319 ids por
   debajo* de la cabeza viva. Se publica desde `max(23, 342) + 1 = #343`.

3. 🔴🔴🔴 **`176-G1` / LA ROTACIÓN: YA NO ES UNA SOSPECHA, ES UNA MEDIDA, Y ES PEOR DE LO QUE 21
   PASADAS SUPUSIERON.** Declarado aquí porque se midió **antes** de sellar, así que **no se
   puntúa** — pero es el hallazgo más caro que esta pasada va a publicar.
   - `origin/main` de `gmilano/globant-kb` tiene `rotation.json` con **`next: 6`**,
     `last_industry: retail`, `last_updated: **2026-12-28**`.
   - El último commit que tocó `rotation.json` **en `main`** es `9e0ee1d`, *«rotation: processed
     retail (pass 89), next is travel»*, del **2026-12-28**. **En `main` no ha avanzado nada en
     cuatro días.**
   - La 176 registró que la rutina tenía asignada la rama `claude/ecstatic-mccarthy-o7mnrp`.
     **Esta sesión tiene asignada `claude/ecstatic-mccarthy-6rvrdi`.** ⇒ **la rama NO es fija:
     es NUEVA EN CADA SESIÓN.**
   - `git ls-remote --heads origin` sobre `gmilano/globant-kb` devuelve **3.436 cabezas, de las
     cuales 3.434 son `refs/heads/claude/ecstatic-mccarthy-*`**.
   - ⇒ **Consecuencia deducida y falsable:** cada ejecución lee `next: 6` de `main`, procesa
     `travel`, escribe el avance en **una rama huérfana nueva**, y la siguiente ejecución vuelve
     a leer `next: 6`. **La rotación no está «rota»: está en un BUCLE CERRADO sobre `travel`.**
   - **Corroboración independiente, medida en este clon:** `travel-kb` tiene **42 commits con
     fecha 2027-01-01** y **18 commits `ingest: travel` sólo en la ventana de 50**, con las
     pasadas **172, 173, 174, 175 y 176 todas fechadas el mismo 2027-01-01**. Las otras once
     industrias **no se han tocado desde el 2026-12-28**.
   - 🔑 **El coste real no es «rotation.json no avanza». Es que once industrias llevan cuatro
     días sin una sola pasada mientras `travel` consume todas las ejecuciones.**
   - 🔴 **Y esta pasada TAMPOCO puede arreglarlo:** el entorno asigna la rama
     `claude/ecstatic-mccarthy-6rvrdi` y prohíbe empujar a cualquier otra sin permiso explícito.
     **Empujar a `main` está fuera de mi alcance, no de mi voluntad.** Decisión del dueño.

## Cotas ciegas de la pasada 177 — seis, selladas antes de la primera consulta

**Semilla sellada: `177290`.** Procedimiento sellado del sorteo de `177-P1`:
`poblacion_limpio.txt` → **normalizar a minúsculas** → `sort -u` (⇒ la población
*case-normalizada* de `177-P2`) → `python3 random.Random(177290).sample(pob, 290)`.
**`n = 290` sorteados se sella para el PEOR CASO `p = 0,5`** (mínimo útil **263**, semiamplitud
5,999 pp), **no para la `p` esperada** — es exactamente la lección de `Patrón 415`, que la 175 y
la 176 perdieron por centésimas por sellar al centro. A la tasa de resolución medida (96,6 %),
290 sorteados ⇒ **~280 útiles**, con **17 de margen sobre el peor caso**.
**`p` esperada declarada: 27,5 %** (la medida de la 176). **No se usa para fijar `n`.**

| Id | Cota sellada (falsable) | ACIERTO si |
|---|---|---|
| **`177-P1`** | Nominación 1: re-sorteo de `175-P2` con `n = 290`, semilla `177290`, sobre la población **case-normalizada** | La semiamplitud de Wilson del % con `pushed_at` **> 12 meses** queda **< 6 pp** **Y** la pasada dice **si el 26,9 % entra** en el intervalo |
| **`177-P2`** | Nominación 2 / `176-D7`: normalizar la caja del censo | Se publican **las 6 colisiones** con el **nombre canónico que devuelve `ls-remote`** para cada una (6 de 6 resueltas) **Y** se publica el recuento de citas de «2.179» en los 8 ficheros de contenido **y se corrigen** |
| **`177-P3`** | Nominación 5, **la más antigua viva** (*«o se toma en la 177 o se retira»*): auditar huecos declarados de `huecos_crudos.txt` (1.060 filas) | Se auditan **≥ 50** **Y** se hallan **≥ 2 contradicciones** (la KB afirma «no existe X» en un sitio y **ella misma da X** en otro) |
| **`177-P4`** | Canal **global**: 6.ª medición consecutiva de saturación | De las **4 consultas globales obligadas** salen **0 filas publicables** (repositorio nuevo, de travel, con concesión **leída del fichero**) |
| **`177-P5`** | Canal **regional vs. nacional**: 23.ª saturación regional | Las **4 consultas regionales** devuelven **0 instrumentos legales nuevos nombrados y fechados** **Y** las consultas **nacionales** devuelven **≥ 1** no registrado aún en esta KB |
| **`177-P6`** | Nominación 3: reconstruir el extractor de flechas filtrando por **existencia de los DOS extremos** | Se publica **cuántos de los 121 candidatos crudos sobreviven** **Y** el superviviente se decide por existencia verificada de ambos extremos, **no por forma** **Y** el total es **≤ 17** |

### Lo que NO se predice, dicho por adelantado

- **No se predice nada sobre `177-G1`** (la rotación): está medido arriba, **no es ciego**.
- **No se re-nomina** el re-sondeo de grafías de concesión ni «renumerar la serie `###`»
  (cerradas por la 176).
- **Nominación 4** (las 4 citas de la regla de pertenencia) **no se sella esta pasada** y se dice
  por qué: compite por el mismo presupuesto de red que `177-P1`, y `177-P3` es más antigua.
  **Se declara no tomada, no se omite.**
- **Nominación 6** (`PL 2338/2023` en `camara.leg.br`) **vence en febrero de 2027**, no hoy.

🔴 **Riesgo sellado de `177-P1`:** si la tasa de resolución cae por debajo de **90,7 %**
(263/290), el `n` útil no alcanza el peor caso y la cota puede perderse **por el canal, no por la
medida**. Se declara ahora para que no se lea después como sorpresa.
