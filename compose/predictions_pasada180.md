# Sobre sellado — pasada 180 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo`
(`access: push`) y el `git clone` de este repositorio; y sobre `gmilano/globant-kb` (ya en el
entorno) `git show FETCH_HEAD:rotation.json`, `git log origin/main -- rotation.json` y
`git ls-remote --heads origin`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repositorios de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail`
   (cuyo `last_status` sigue en inglés, unidad `pass NN`, recetas *pass-scoped* e ids
   `NN-Gn/NN-Dn/NN-Pn`). Medido aquí:
   - Idioma **español**. Unidad **`pasada NN`**: `ls compose/ | grep -cE '^predictions_pasada[0-9]+\.md$'`
     = **128** sobres, el más alto **179**, con su `_scored` presente ⇒ ésta es la **180**.
   - Los dos `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...`; medido con
     `grep -n '^## 20' | head -1`: **línea 17** en `agents/trending.md`, **línea 16** en
     `repos/trending.md`. Los otros seis **APILAN AL FINAL**.
   - `compose/patterns.md` lleva **DOS** secuencias: `## Patrón NNN` **GLOBAL**, cerrada en
     **430** (medido; la 179 publicó 427–430) ⇒ los nuevos arrancan en **431**; y
     `## Receta P180-n` **por pasada** (la 179 publicó 3 recetas).
   - `intel/market.md`: `## Oportunidades por región — pasada 180 (fecha): ...` con **cuatro `###`
     regionales (North America, EMEA, APAC, LATAM) y SIN `### Global`** (medido:
     `grep -c '^### Global'` = **0**; hay **39** secciones `## Oportunidades por región`),
     precedido de `## Tamaño de mercado — pasada 180 addendum: ...` y seguido de
     `### 🔧 Higiene de esta pasada`.
   - `intel/trends.md` **cierra con** `## Nominaciones para la pasada 180` ⇒ esta pasada cierra
     con `## Nominaciones para la pasada 181`.
   - 🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza de la línea VIVA es `#366`** (medido sobre los ocho ficheros de
   contenido con `LC_ALL=C.UTF-8`; **196 ids distintos**, y el máximo por fichero sube 359, 360,
   361, 362, 363, 364, 365, 366 en orden de fichero ⇒ la 179 consumió **#359–#366**).
   Esta pasada consume **`#367`–`#374`**, uno por fichero en orden de fichero. Se aplica la regla
   de la 176 (`176-D2`): `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`,
   y **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria** — lee **515** y
   lo escribió `retail` el 2026-12-28. El campo `travel` lee **23**, *343 ids por debajo* de la
   cabeza viva.

3. 🔴🔴🔴 **`180-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 26.ª pasada.**
   Declarado aquí porque se midió **antes** de sellar ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `rotation.json` con **`next: 6`**,
     `last_industry: retail`, `last_updated: **2026-12-28**`. **Sin cambio desde la 177, la 178
     ni la 179.**
   - Último commit sobre `rotation.json` **en `main`**: `9e0ee1d` *«rotation: processed retail
     (pass 89), next is travel»*, del **2026-12-28**. **Siete días sin avanzar en `main`.**
   - Ramas asignadas: la 176 `…-o7mnrp`, la 177 `…-6rvrdi`, la 178 `…-q79bji`, la 179 `…-kp0vr2`,
     **ésta `…-h2dnnb`** ⇒ **rama NUEVA EN CADA SESIÓN**, quinta confirmación consecutiva. Las
     cuatro anteriores **siguen todas en el remoto** (verificado una a una por `ls-remote`).
   - `git ls-remote --heads origin` devuelve **3.441** cabezas, de las cuales **3.439** bajo
     `refs/heads/claude/` — y **las 3.439 son `claude/ecstatic-mccarthy-*`**. La 179 midió
     **3.436**: **+3 en el intervalo**. **`…-h2dnnb` todavía NO está en el remoto** (medido: 0
     cabezas) ⇒ **al empujar serán 3.440.**
     🔑 **Cuentavueltas confirmado por quinta vez: +1 por ejecución.**
   - ⇒ Cada ejecución lee `next: 6` de `main`, procesa `travel`, escribe el avance en una rama
     huérfana nueva, y la siguiente vuelve a leer `next: 6`.
   - 🔑 **El coste real: ONCE INDUSTRIAS llevan SIETE DÍAS sin una sola pasada mientras `travel`
     consume todas las ejecuciones.** No es que `rotation.json` no avance; es el hambre de las otras.
   - 🆕 **DATO NUEVO DE ESTA PASADA, y acota la causa:** `main` **NO está muerto** — su último
     commit es `8f251eb`, del **2026-12-31**, *«research: rss/reddit/news/github feeds … (scheduled)»*.
     **Otra rutina programada SÍ escribe en `main` todos los días.** ⇒ El bloqueo **no es del
     repositorio ni de los permisos del bot**: es que **esta** rutina empuja a una rama asignada
     y nadie la fusiona. 🔑 **Eso mueve el arreglo de «pedir permiso de escritura» a «fusionar
     una rama, o apuntar esta rutina a `main` como ya hace la de feeds».**
   - 🔴 **Esta pasada tampoco puede arreglarlo:** el entorno asigna `claude/ecstatic-mccarthy-h2dnnb`
     y prohíbe empujar a otra rama sin permiso explícito. **Fuera de mi alcance, no de mi voluntad.**

4. **Recursos de la 179 verificados presentes antes de sellar** (para que ninguna cota dependa de
   un fichero inexistente, `M2`):
   - `compose/code/p179-unica/censo179.json` — **204** registros con `fichero`, `linea`, `prep`,
     `sujeto`, `origen_sujeto`, `predicado`, `texto`, `claves`, `candidatos`.
   - `compose/code/p179-unica/adjudicacion179.tsv` — **30** adjudicadas (veredictos `PLENA`,
     `PARCIAL`, `EN PIE`) ⇒ **174 sin auditar**, que es exactamente lo que dice la nominación 2.
   - `compose/code/p179-huecos/` — `muestra_t4_179.json`, `adjudicacion_t4_179.md`, `t4_179.py`.
   - `compose/code/p179-manifiesto/` — `slugs_limpios.txt` con **146** slugs y
     `manifiesto179.tsv` con las declaraciones recuperadas; `barre179.sh` **corta en el slug 45**
     (`[ "$n" -gt 45 ] && break`) ⇒ **101 sin sondear**, que es exactamente lo que dice la
     nominación 4.

5. **Ya publicado por la 179 y NO re-descubrible:** que `sin concesión` pasa de **338** publicado a
   **597** real bajo `LC_ALL=C.UTF-8`; que la contradicción de `T4` vive al **8,0 %** en la
   subfamilia NORMA/LEY y al **0,0 %** en las otras; y que **2 de 9** concesiones recuperadas por
   manifiesto **prohíben facturar**. Las cotas de abajo **no se cobran por recontar eso**.

## Cotas ciegas de la pasada 180 — seis, selladas antes de la primera consulta

| Id | Cota sellada (falsable) | ACIERTO si |
|---|---|---|
| **`180-P1`** | Nominación 1 🥇🥇🥇: re-medir con `LC_ALL=C.UTF-8` los recuentos publicados que llevan acento (`Patrón 427`). **Cero red** | Se re-miden **≥ 10** cifras publicadas **Y** se dice **cuántas cambian** **Y** **≥ 3 de ellas difieren** de lo publicado **Y** cada una que cambie se corrige **por apéndice** (esta KB no borra: anota) |
| **`180-P2`** | Nominación 2 🥇🥇🥇: las 174 apariciones restantes de *«la única región X»* sobre `censo179.json`. **Cero red** | Se adjudican **≥ 40 A MANO** (no candidatos — `178-D3`) **Y** se publica la tasa **POR REGIÓN SUJETO** para las cuatro regiones **Y** salen **≥ 4 FALSAS** (`PLENA` o `PARCIAL`), cada una con `fichero:línea` y la celda que la contradice |
| **`180-P3`** | Nominación 3 🥇🥇: los `T4` de **NORMA/LEY y sólo ésos** (`Patrón 430`). **Cero red**. **COMPARATIVA, falsable en AMBOS sentidos** — cumple la regla nueva de la nominación 9 | Se adjudican **≥ 60** huecos `T4` de NORMA/LEY **A MANO** **Y** la tasa sale **≥ 4 %** (si sale **< 4 %**, la estratificación de la 179 era **ruido** y esta pasada **lo dice y la retira**) |
| **`180-P4`** | Nominación 4 🥇🥇: seguir el PUNTERO en el resto del censo (`Patrón 425`). Único bloque con presupuesto de red a terceros (`raw.githubusercontent`) | Se sondean **≥ 60** de los **101** slugs `NOASSERTION` sin sondear **Y** se publica **cuántos declaran por PUNTERO** (valor que apunta a un fichero en vez de conceder) **Y** **cuántas concesiones NO COMERCIALES** aparecen, con grafía y bytes |
| **`180-P5`** | **Cota nueva, no nominada: ¿una celda publicada por la 179 lleva un ARTEFACTO DE PARSEO?** `manifiesto179.tsv` se lee hoy con valores como `Apache-2.0"}`. **Cero red** | Se demuestra que **≥ 2** de las filas de `manifiesto179.tsv` llevan un valor que **NO es la cadena de licencia del manifiesto** **Y** se publican los **bytes correctos** de cada una |
| **`180-P6`** | El encargo regional, sin tocar el canal global ni el regional de repos (nominación 6 los marca ⚠️ NO RE-NOMINAR). **NO es cota de fuente primaria** (nominación 5 lo prohíbe mientras los seis dominios sigan bloqueados) | Las consultas por región producen **≥ 1 hito regulatorio FECHADO que esta KB no tenga ya** en `intel/market.md`, para **≥ 2 regiones distintas**, cada uno con URL **Y** marcado explícitamente como **fuente NO PRIMARIA** |

### Lo que NO se predice, dicho por adelantado

- **No se sella el canal global** (sería la **9.ª** medición) **ni el canal regional de repos**
  (**26.ª** saturación): la nominación 6 los marca **⚠️ NO RE-NOMINAR**. 🔑 **Pero la rutina los
  EXIGE, así que las consultas obligadas SE CORREN Y SE REPORTAN igual** — sólo que **sin cota**,
  y el presupuesto de descubrimiento se pone en la **consulta por región**, *la vía probada*.
- **No se predice nada sobre `180-G1`** (la rotación): está medido arriba, **no es ciego**.
- **Nominación 5** (los seis dominios) **no se sella**: es una **petición al dueño**, y la propia
  nominación prohíbe sellar cotas de fuente primaria mientras siga abierta.
- **Nominación 7** (la licencia de `gmilano/travel-kb`, **37.ª pasada**) **no es resoluble desde
  aquí**: se re-declara, no se sella.

### Cumplimiento de la regla que compró la 179 (nominación 9)

**«Mínimo 3 de 6 cotas perdibles, y al menos UNA comparativa.»** Contadas antes de empezar:
- **Perdibles: 5 de 6.** **`180-P1`** (las 10 re-medidas pueden coincidir todas ⇒ 0 difieren),
  **`180-P2`** (las 40 pueden salir todas `EN PIE`), **`180-P3`** (la tasa puede salir < 4 %),
  **`180-P4`** (`raw.githubusercontent` puede caer, o los punteros salir 0) y **`180-P5`** (el
  artefacto puede ser mío al leer y no de la 179 al escribir).
- **Comparativa: `180-P3`**, que se pierde tanto si la tasa sale demasiado baja como si la
  estratificación de la 179 no se reproduce — **no se satisface haciendo el encargo**.
- La única que se cumple en buena parte *haciendo el encargo* es **`180-P6`**, y por eso lleva
  **dos** cláusulas duras: *«que esta KB no tenga ya»* y *«≥ 2 regiones distintas»*.

🔴 **Riesgo sellado de `180-P4`:** depende de un canal que esta KB ya midió frágil —
**`gh api repos/{slug}` es HTTP 403** en este entorno y **`curl -sI` devuelve el `200` del proxy,
no el del recurso** (`Patrón 305`; úsese `curl -s -o /dev/null -w '%{http_code}'`). Si
`raw.githubusercontent` cae, `180-P4` se pierde **por el canal, no por la medida**. Se declara
ahora para que no se lea después como sorpresa.

🔴 **Riesgo sellado de `180-P2` y `180-P3`:** ambas exigen **adjudicación A MANO**. Si el
instrumento vuelve a *proponer candidatos* en vez de adjudicar, la cota **no se puntúa** (es el
error `89-D5` de `retail`: puntuar un instrumento más estrecho que su cota). **Se declara ahora.**

🔴 **Riesgo sellado de `180-P1`:** el propio `Patrón 427` advierte que el entorno no pliega
acentos en mayúscula. Si re-mido con una herramienta que arrastra el mismo defecto, mediré el
mismo número y concluiré «no cambia» por el canal y no por el dato. **Control obligatorio: un
positivo conocido (`sin concesión` 338 → 597) debe reproducirse antes de leer ningún resultado
nuevo.**
