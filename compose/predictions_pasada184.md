# Sobre sellado — pasada 184 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada184.md` = vacío.
> **Serie de ruido #399.**

Regla de sellado heredada (nominación 10 de la 183): **mínimo 3 perdibles, ≥ 1 comparativa,
población medida antes de sellar** (`Patrón 443`), **todo clasificador se puntúa contra patrón de
oro adjudicado a mano** (`182-D2`), **y las dos cláusulas nuevas que compró la 183:**
- **`183-D6`:** toda convención que el sobre declare «RE-MEDIDA EN CÓDIGO» va **con el comando que
  la midió**, y el commit del sobre tiene que poder correrlo.
- **`183-D1`:** comparar la lista de **CAMBIOS** contra la lista de **INTENCIONES**, porque un
  marcador de «0 regresiones» no dice si el arreglo llegó a **dispararse**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada, con el comando al lado**
   (`183-D6`). El `last_status` de `rotation.json` lo escribió `retail` y viene **en inglés, con
   unidad `pass NN`, ids `NN-Gn/NN-Dn/NN-Pn`**. **No se hereda ninguna.**

   | Convención | Comando que la midió | Resultado |
   |---|---|---|
   | Unidad e idioma | `ls compose/predictions_pasada*.md \| tail -2` | sobre más alto **183** y su `_scored` existe ⇒ ésta es la **184**. Idioma **español** |
   | Los dos `trending.md` **ANTEPONEN** | `grep -n '^## 20' agents/trending.md repos/trending.md \| head -1` | **línea 17** en `agents/trending.md`, **línea 16** en `repos/trending.md` (la 183 midió 15 y 14; sus propias secciones movieron el punto) |
   | Los otros **seis APILAN AL FINAL** | `grep -n '^## ' <f> \| tail -1` sobre los seis | último encabezado de cada uno es el de la **183** ⇒ se apila detrás |
   | `## Patrón NNN` es **GLOBAL** | `grep -hoE '^## Patrón [0-9]+' compose/patterns.md \| grep -oE '[0-9]+' \| sort -n \| tail -1` | cerrada en **457** (**430** encabezados) ⇒ los nuevos arrancan en **458** |
   | `## Receta P184-n` es **por pasada** | `grep -cE '^## Receta P183-' compose/patterns.md` | **3** en la 183 ⇒ secuencia por pasada, no global |
   | `intel/market.md` **sin `### Global`** | `grep -cE '^### Global' intel/market.md` | **0** ⇒ cuatro `###` regionales y sólo cuatro |
   | `intel/trends.md` cierra con nominaciones | `grep -n '^## Nominaciones' intel/trends.md \| tail -1` | `## Nominaciones para la pasada 184` ⇒ esta pasada escribe la de la **185** |
   | 🔴 **`travel` NO tiene `Makefile`** | `ls Makefile` | `No such file or directory` ⇒ `make gate` / `make accuse` aquí sería un **control fabricado**. Son de `media` |

2. **LA SERIE DE RUIDO: la cabeza viva es `#398`** (medido con
   `grep -rIohE 'Serie de ruido #[0-9]+' <los ocho ficheros> | grep -oE '[0-9]+' | sort -n | tail -1`
   ⇒ **398**, sobre **256 ids distintos**; y los ocho ids `#391`–`#398` están repartidos **uno por
   fichero en orden de fichero**, medido fichero a fichero ⇒ la 183 consumió esa tanda).
   Esta pasada consume **`#399`–`#406`**, uno por fichero en orden de fichero.
   🔴 **Regla de `travel` (`176-D2`), que NO es la de `retail`:**
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria.** Lee **515**,
   escrito por `retail` el 2026-12-28. **Aplicar la regla de `retail` aquí habría publicado
   `#516`–`#523` y abierto un hueco de 117 ids en la serie propia.** El campo `travel` lee **23**,
   **375 ids por debajo** de la cabeza viva ⇒ leerlo solo habría re-emitido 375 ids ya en uso.
   **Novena industria-pasada que encuentra la trampa.**

3. 🔴🔴🔴 **`184-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 30.ª pasada.** Medido **antes** de
   sellar ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `next: 6`, `last_industry: retail`,
     `last_updated: 2026-12-28`. **Sin cambio desde la 177.**
   - Último commit sobre `rotation.json` en `main`: **`9e0ee1d`** *«rotation: processed retail
     (pass 89), next is travel»*. Último commit de `main` en general: **`8f251eb`,
     2026-12-31 17:44**, de **otra rutina programada** (*research: rss/reddit/news/github feeds*)
     ⇒ **esa rutina sí escribe en `main`; ésta no.**
   - `git ls-remote --heads origin`: **3.445** cabezas, **3.443** bajo `refs/heads/claude/`.
     La 183 midió **3.444 / 3.442** ⇒ **+1 / +1**. **`…-g2o0z7` todavía NO está en el remoto**
     (medido: **0**) ⇒ al empujar serán **3.444** bajo `claude/`.
     🔑 **Cuentavueltas confirmado por NOVENA vez: +1 rama huérfana por ejecución.**
   - **Días sin pasada de las otras once: `date(2027,1,2) − date(2026,12,28)` = 5.**

4. ✅ **LA NOMINACIÓN 1 SÍ ES ACCIONABLE, Y SU FALSADOR YA ESTÁ REFUTADO ANTES DE SELLAR.**
   La nominación 1 advertía: *«puede que la mayoría de esos 87 no tengan fila en ninguna de las
   tres tablas, y entonces el patrón de oro no es accionable»*. **Medido:**
   - Los 88 cuerpos **sí están versionados** (`ls compose/code/p183-oro/cuerpos/ | wc -l` = **88**;
     `du -sh` = **908 KB**) ⇒ **la 184 no paga la red que la 183 pagó. La 183 cumplió su promesa.**
   - Oro de 88 = unión de `adjudica182.tsv` (46) + `oro183.tsv` (42) = **88 slugs distintos**.
   - Slugs distintos en las tres tablas:
     `grep -ohE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' agents/top.md repos/foundations.md verticals/solutions.md | sed 's#.*github\.com/##' | sort -u | wc -l`
     = **1.979**.
   - **Cruce: `comm -12` = 84 de 88 tienen fila** (y **83** si se baja todo a minúsculas, porque
     el duplicado por caja de `OpenTripPlanner` colapsa).
   ⇒ **El falsador de la nominación 1 queda refutado aquí, y por eso `184-P1` NO lo re-apuesta:**
   apuesta sobre **la NATURALEZA de los cambios**, que es lo que el cruce no contesta.

5. ⚠️ **LO QUE MIRÉ DE LA NOMINACIÓN 2 ANTES DE SELLAR, DECLARADO PARA QUE NO CUENTE COMO CIEGO.**
   La 183 selló *para que la 184 la refutara*: *«las celdas `CC-BY-NC` sin `SA` serán MÁS que las
   `CC-BY` sin versión»*. **Antes de sellar corrí el recuento de TOKENS** (no de celdas):
   `grep -ohE 'CC-?(BY|0)[A-Za-z0-9.-]*' <los ocho> | sort | uniq -c` ⇒ **1.290 tokens, 32 formas
   distintas**, de las cuales `CC-BY-NC` **35** y `CC-BY` **202**.
   🔑 **Ese recuento apunta a REFUTADA, y por eso la puntuación de la predicción de la 183 se
   publica como HEREDADA y NO como cota ciega mía.** Lo que `184-P2` sí apuesta a ciegas es
   **otra cosa**: el desglose por elemento ausente **a nivel de CELDA**, que el recuento de tokens
   no da, porque un token en prosa no es una celda de licencia.

6. **Poblaciones medidas antes de sellar** (`Patrón 443`):
   - **`184-P1`:** **84** slugs con fila; **1.979** slugs en las tres tablas; **430** `## Patrón`.
   - **`184-P2`:** **1.290** tokens CC en los ocho ficheros; **2.450** slugs distintos en todo el
     corpus `*.md` (la nominación decía 2.173 ⇒ **la cifra publicada de población está 277 corta**,
     declarado aquí, no puntuado).
   - **`184-P3`:** los dos cuerpos `HL7` están en `cuerpos/`
     (`HL7_davinci-pas__master__LICENSE.md`, `HL7_fhir-ips__master__LICENSE.md`) ⇒ **cero red**.
     Suelo de regresión: **71 de 88** del brazo E (`regresion183e.txt`).
   - **`184-P4`:** cinco brazos A–E; las **4 «regresiones»** que le quedan a E son **las cuatro de
     tipo refinamiento** (`regresion183e.txt`) ⇒ ése es el caso que la métrica nueva debe resolver.
   - **`184-P5`:** `slugs_limpios.txt` = **146**. **`barre179.sh` y `barre180.sh` ya barrieron los
     146** con `DESCRIPTION pyproject.toml package.json composer.json Cargo.toml setup.cfg`
     (medido leyendo los dos guiones) ⇒ **la lista blanca de la nominación 5
     (`pom.xml`, `build.gradle`, `pubspec.yaml`, `go.mod`) es un canal GENUINAMENTE NO BARRIDO.**
     `manifiesto179.tsv` = 9 filas, `manifiesto180.tsv` = 37.

## Cotas ciegas de la pasada 184 — cinco, selladas antes de la primera consulta

| Id | Qué se predice | Cota que decide |
|---|---|---|
| **`184-P1`** | **Nominación 1, con el falsador ya refutado en el § 4 ⇒ se apuesta la NATURALEZA del cambio.** Se re-escriben con `{familia, ámbito}` del brazo **E** las celdas de los **84** slugs con fila en `agents/top.md`, `repos/foundations.md` y `verticals/solutions.md`. **Predicción direccional: de las celdas que CAMBIEN, la MAYORÍA (> 50 %) serán REFINAMIENTO** (misma familia, se añade elemento o versión: `CC-BY` → `CC-BY-4.0`) **y no MEJORA** (cambio de familia: `UNKNOWN` → `CC-BY-3.0`) | **ACIERTO si se publican las tres cifras —celdas cambiadas, MEJORA, REFINAMIENTO— Y `REFINAMIENTO > MEJORA`.** 🔴 **REFUTADA si `MEJORA ≥ REFINAMIENTO`**: entonces lo publicado no estaba «impreciso» sino **mal de familia**, que es un defecto distinto y más caro. **Cero red.** **PERDIBLE** |
| **`184-P2`** | **Nominación 2, a nivel de CELDA (no de token — ver § 5).** Censo de **todas** las celdas `CC-*` del corpus entero con desglose por elemento ausente (`SA`, `NC`, `ND`, versión). **Predicción ciega: la clase de ausencia más grande será LA VERSIÓN, y las celdas `CC-*` sin versión serán ≥ 30 % de todas las celdas `CC-*`** | **ACIERTO si se publica el censo con las cuatro clases Y «sin versión» es la mayor Y ≥ 30 %.** 🔴 **REFUTADA si la mayor es un elemento (`SA`/`NC`/`ND`) o si «sin versión» < 30 %.** **Se publica además, como HEREDADA y no como cota mía, el veredicto de la predicción que la 183 selló para esta pasada.** **Cero red.** **PERDIBLE** |
| **`184-P3`** | 🥇 **LA COMPARATIVA. Nominación 3: las dos filas `HL7` que NINGÚN brazo acierta, con dos hipótesis rivales sobre el MISMO cuerpo.** **H-CC0:** la licencia FHIR de HL7 **es** una dedicación `CC0` en sustancia ⇒ **el brazo E acierta y el ORO `HL7-FHIR` es la etiqueta equivocada**. **H-NO-CC0:** es una licencia **propia** de HL7 que sólo **menciona** `CC0` para una parte ⇒ **el brazo E se equivoca y hay que arreglarlo** | **ACIERTO si se cita el texto del cuerpo que decide, se nombra la hipótesis ganadora Y, si gana H-NO-CC0, se arregla el brazo SIN bajar de 71 de 88.** 🔴 **REFUTADA si el cuerpo no permite decidir** o si el arreglo rompe aunque sea uno de los 71. **Falsable en los dos sentidos y NO satisfacible haciendo el encargo**: adjudicar no dice *de quién es el error*, del brazo o del oro. **Cero red.** **PERDIBLE** |
| **`184-P4`** | **Nominación 4: UNA métrica con jerarquía de especificidad** (`CC-BY` ⊂ `CC-BY-4.0`), re-puntuando los **cinco** brazos A–E. **Predicción: la métrica jerárquica reproducirá la MÉTRICA 2** (la que cuenta el refinamiento como acierto: C 65,9 %, D 77,3 %, E 85,2 %) **y no la métrica 1**, **y además cambiará el ORDEN de al menos un par de brazos respecto de la métrica 1** | **ACIERTO si se define la métrica, se publican las cinco cifras A–E Y reproduce la métrica 2 al decimal Y se nombra el par de brazos que cambia de orden.** 🔴 **REFUTADA si no reproduce la métrica 2, o si ningún par cambia de orden** (entonces la métrica nueva no compra nada que la 2 no diera). **Cero red.** **PERDIBLE** |
| **`184-P5`** | **Nominación 5, el único gasto de red de la pasada.** Lista blanca **no barrida** (`pom.xml`, `build.gradle`, `pubspec.yaml`, `go.mod`) sobre los **146** de `slugs_limpios.txt`. **Predicción: ≥ 3 slugs declararán licencia por un canal que `barre179.sh`/`barre180.sh` NO cubrían** | **ACIERTO si se publica cuántos de los 146 declaran por el canal nuevo Y son ≥ 3, cada uno con fichero, rama y valor leído.** 🔴 **REFUTADA si son 0, 1 ó 2** — y la nominación ya avisaba de que **pueden ser 0**. **Red: ~600–900 peticiones a `raw.githubusercontent.com`.** **PERDIBLE** |

### Lo que NO se predice, dicho por adelantado

- **Nominación 7 se respeta por CUARTA pasada: ni una cota en descubrimiento.** Las tres
  saturaciones van por **canal global (12.ª)**, **regional de repos (29.ª)** y **regulatorio por
  región (4.ª)**. Las ocho consultas mandadas **se corren igual** y **el resultado se escribe,
  incluido el cero**, pero **no puntúa**: un canal saturado no es una predicción.
- **Nominación 6** (re-enumerar la población con 146 `git ls-remote`) **no se sella**: el
  presupuesto de red se va en `184-P5`. Se re-nomina con su cifra intacta.
- **Nominación 8** (la licencia de `gmilano/travel-kb`, **42.ª pasada**) **no es resoluble desde
  aquí**: es decisión del dueño. Se vuelve a dejar escrita, no sellada.
- **Nominación 9 / `184-G1`** está medida en el § 3 **antes** de sellar ⇒ no puntúa.

### Cumplimiento de la regla de sellado

- **Perdibles declaradas: 5 de 5.** Ninguna se satisface haciendo el encargo: `P1` puede salir
  `MEJORA ≥ REFINAMIENTO`, `P2` puede tener la versión en segundo lugar, `P3` puede no decidirse,
  `P4` puede no mover ningún par, `P5` puede dar 0.
- **Comparativa: 1** (`184-P3`), **falsable en los dos sentidos**, y con la propiedad que la 183
  estrenó: **decide de quién es el error, del brazo o del oro**, que no se responde adjudicando.
- **Población medida antes de sellar para las cinco** (§ 6). Y **vuelve a cobrar por cuarta pasada
  consecutiva**: el § 4 **refuta el falsador de la nominación 1 antes de gastarle una cota** y por
  eso `184-P1` apuesta la naturaleza del cambio y no su existencia; el § 5 **declara un vistazo
  previo** y por eso `184-P2` apuesta el desglose por celda y **cede la predicción de la 183 a la
  casilla de HEREDADA**.
- **Cláusula `182-D2` aplicada:** `P1`, `P3` y `P4` son cotas sobre un clasificador y **las tres se
  puntúan contra el patrón de oro adjudicado a mano** de 88 filas, ninguna contra lo publicado.
- **Cláusula `183-D1` aplicada:** `184-P1` y `184-P3` publican **lista de INTENCIONES contra lista
  de CAMBIOS**, no sólo un marcador de regresiones.
- **Si la pasada cierra perfecta**, decir qué cota era **menos perdible de lo que el sobre creía**.
