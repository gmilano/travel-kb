# Sobre sellado — pasada 178 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo` y el
`git clone --depth 1` de este repositorio; y sobre `gmilano/globant-kb` (ya en el entorno)
`git fetch origin main`, `git show origin/main:rotation.json`, `git log origin/main -- rotation.json`
y un `git ls-remote --heads origin 'refs/heads/claude/ecstatic-mccarthy-*'`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repositorios de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail`
   (cuyo `last_status` las describe en inglés, unidad `pass NN`, recetas `P{NN}-{n}`
   *pass-scoped*, ids `NN-Gn/NN-Dn/NN-Pn` y patrones **sin** secuencia global).
   Medido aquí: idioma **español**; unidad **`pasada NN`**, cerrada en **177**
   (`ls compose/ | grep -cE '^predictions_pasada[0-9]+\.md$'` = **126** sobres, el más alto
   **177**, con su `_scored` presente) ⇒ ésta es la **178**. Los dos `trending.md` **ANTEPONEN**
   `## YYYY-MM-DD — pasada NN: ...`; medido con `grep -n '^## 20' | head -1`: **línea 17** en
   `agents/trending.md`, **línea 16** en `repos/trending.md`. Los otros seis **APILAN AL FINAL**.
   `compose/patterns.md` lleva **DOS secuencias**: `## Patrón NNN` **GLOBAL**, cerrada en **420**
   (medido) ⇒ los nuevos arrancan en **421**, y `## Receta P178-n` **por pasada**.
   `intel/market.md` con `## Oportunidades por región — pasada 178 (fecha): ...` y **cuatro `###`
   regionales (North America, EMEA, APAC, LATAM) y SIN `### Global`** (medido:
   `grep -c '^### Global'` = **0**), seguido de `### 🔧 Higiene de esta pasada`.
   `intel/trends.md` **cierra con** `## Nominaciones para la pasada 179`.
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza de la línea VIVA es `#350`** y esta pasada consume
   **`#351`–`#358`**, uno por fichero de contenido en orden de fichero. Se aplica la regla que
   corrigió la 176 (`176-D2`): `max(entrada propia de la industria, máximo local LEÍDO EN LOS
   FICHEROS) + 1`, y **`noise_series_next` NO entra en el `max` cuando lo escribió otra
   industria** — lee **515** y lo escribió `retail` el 2026-12-28. El campo `travel` lee **23**,
   *327 ids por debajo* de la cabeza viva. Se publica desde `max(23, 350) + 1 = #351`.

3. 🔴🔴🔴 **`178-G1` / LA ROTACIÓN: EL BUCLE DE `177-G1` SIGUE CERRADO, 23.ª pasada.**
   Declarado aquí porque se midió **antes** de sellar ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `rotation.json` con **`next: 6`**,
     `last_industry: retail`, `last_updated: **2026-12-28**`. **Sin cambio desde la 177.**
   - Último commit sobre `rotation.json` **en `main`**: `9e0ee1d` *«rotation: processed retail
     (pass 89), next is travel»*, del **2026-12-28**. **Cinco días sin avanzar en `main`.**
   - La 176 tuvo asignada `claude/ecstatic-mccarthy-o7mnrp`; la 177, `…-6rvrdi`; **ésta,
     `…-q79bji`.** ⇒ **la rama es NUEVA EN CADA SESIÓN**, tercera confirmación consecutiva.
   - `git ls-remote --heads origin 'refs/heads/claude/ecstatic-mccarthy-*'` devuelve **3.435**
     cabezas — **una más que las 3.434 que midió la 177**, y esa una es la de la 177.
     🔑 **El contador de ramas huérfanas es un CUENTAVUELTAS del bucle: +1 por ejecución.**
   - ⇒ Cada ejecución lee `next: 6` de `main`, procesa `travel`, escribe el avance en una rama
     huérfana nueva, y la siguiente vuelve a leer `next: 6`.
   - 🔑 **El coste real: ONCE INDUSTRIAS llevan CINCO DÍAS sin una sola pasada mientras `travel`
     consume todas las ejecuciones.** No es que `rotation.json` no avance; es el hambre de las otras.
   - 🔴 **Esta pasada tampoco puede arreglarlo:** el entorno asigna `claude/ecstatic-mccarthy-q79bji`
     y prohíbe empujar a otra rama sin permiso explícito. **Fuera de mi alcance, no de mi voluntad.**
     Arreglo: fusionar a `main`, o dar a esta rutina un canal estable. **Decisión del dueño.**

4. **Las referencias de línea de la nominación 3 ya se leyeron y NO apuntan a lo que dice la
   nominación** (`agents/trending.md:429` es prosa sobre los controles de la 167). Se declara
   antes de sellar para que `178-P3` no se lea después como un descubrimiento ciego: la cota de
   `178-P3` **no** depende de esas tres líneas, sino de que las filas que citan el nombre muerto
   queden nombrando el destino canónico, **dondequiera que estén**.

## Cotas ciegas de la pasada 178 — seis, selladas antes de la primera consulta

| Id | Cota sellada (falsable) | ACIERTO si |
|---|---|---|
| **`178-P1`** | Nominación 1 🥇🥇🥇: la contradicción de LATAM en el titular de la 176. **Cero red** | Se publica una **nota fechada DEBAJO** del encabezado `intel/market.md:35085` que nombre **`Ley 31814`** y **El Salvador**, **Y** las **otras tres** secciones regionales de la 176 (North America, EMEA, APAC) quedan **cada una con un veredicto** (*lleva el mismo defecto de censo / no lo lleva*) **con cita `fichero:línea`**, **Y** la pasada dice **cuántas de las 4** lo llevan |
| **`178-P2`** | Nominación 2 🥇🥇🥇: auditar los 249 huecos auditables restantes. **Cero red** | Se auditan **≥ 80** huecos **no auditados por la 177** **Y** se hallan **≥ 3 contradicciones**, **separando PARCIALES de plenas** como hizo la 177 |
| **`178-P3`** | Nominación 3 🥇🥇: los 3 destinos vivos escritos en las filas que los citan por nombre muerto | Las **3 filas** nombran el destino canónico **Y** se lee la concesión **DEL FICHERO** en los dos `NOASSERTION` (`LetsFG/LetsFG`, `ipea/gtfstools`) **publicando grafía y bytes** |
| **`178-P4`** | Nominación 4 🥇🥇: re-correr el extractor de flechas sobre el **corpus entero**, no sobre los 121 de la 175 | Se publica **cuántas flechas crudas** da el corpus completo hoy **Y** cuántos **pares reales** hay **Y** el número de crudas es **> 121** |
| **`178-P5`** | Nominaciones 5 🥇 y 6 🥇: los relojes regulatorios. **Único bloque con presupuesto de red a terceros** | **≥ 2 de 4** quedan resueltos a **fuente fechada** con veredicto explícito (*venció / se prorrogó / sigue sin fecha*): (a) fin del periodo de gracia coreano (MSIT), (b) el **14 de enero** de Colorado, (c) `PL 2338/2023` en Brasil, (d) la **urgencia chilena** en la ficha del Senado |
| **`178-P6`** | Derivada de la prioridad de la nominación 2: **qué TIPO de hueco rinde**. Comparativa, falsable en ambos sentidos | Entre los ≥ 80 auditados, la **tasa de contradicción** de las *«afirmaciones absolutas sobre la PROPIA KB»* es **ESTRICTAMENTE MAYOR** que la de los *«titulares de pasada»* |

### Lo que NO se predice, dicho por adelantado

- **No se sella el canal global** (sería la 7.ª medición) **ni el canal regional** (24.ª
  saturación): la nominación 7 los marca **⚠️ NO RE-NOMINAR**. 🔑 **Pero la rutina los EXIGE, así
  que las 8 consultas obligadas SE CORREN Y SE REPORTAN igual** — sólo que **sin cota**, y el
  presupuesto de descubrimiento se pone en la **consulta NACIONAL**, que es *la vía probada*
  según esa misma nominación.
- **No se predice nada sobre `178-G1`** (la rotación): está medido arriba, **no es ciego**.
- **Nominación 8** (la licencia de `gmilano/travel-kb`, **35.ª pasada**) **no es resoluble desde
  aquí**: se re-declara, no se sella.
- **`178-P6` no tiene precedente numérico en esta KB**: la 177 no separó las tasas por tipo, así
  que no hay `p` esperada que sellar. Se sella la **dirección**, no la magnitud.

🔴 **Riesgo sellado de `178-P3` y `178-P5`:** los dos dependen de canales que esta KB ya midió
frágiles — **`gh api repos/{slug}` es HTTP 403** en este entorno y **`curl -sI` es 403** (16.ª
pasada en `retail`; úsese `curl -s -o /dev/null -w '%{http_code}'`). Si `raw.githubusercontent`
cae, `178-P3` se pierde **por el canal, no por la medida**. Se declara ahora para que no se lea
después como sorpresa.

🔴 **Riesgo sellado de `178-P2`/`178-P6`:** comparten la misma auditoría. Si el muestreo de los
≥ 80 se hace **sesgado hacia los 3 tipos que ya rindieron** (como pide la nominación 2), la tasa
de contradicción **no es extrapolable a los 249** y `178-P6` mide *esos tipos*, no la población.
**Se declara el sesgo ahora; la pasada debe publicarlo junto al resultado, no después.**
