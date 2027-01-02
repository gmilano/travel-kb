# Sobre sellado — pasada 188 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada188.md` = vacío.
> **Serie de ruido #431.**

Regla de sellado heredada (nominación 9 de la 187): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **tachar las clases casi-universales** (`184-D6`), **auditar
todo extremo antes del titular** (`184-D3`), **comprobar con `ls` toda ruta declarada** (`184-D1`),
**declarar la métrica y comprobar que no esté jubilada** (`185-D3`), **comprobar que la columna
significa lo mismo** (`185-D1`), **leer toda cifra de control corriendo el instrumento viejo**
(`185-D2`), **comprobar que la cota PASA POR el componente que declara limitante** (`186-D1`),
**re-correr todo instrumento que cite `fichero:linea`** (`186-D3`), **publicar el conjunto de prueba al
ensanchar un patrón** (`186-D6`), **y las tres cláusulas que compró la 187:**
- **`187-D7`:** una cota debe nombrar un **NÚMERO que pueda salir del lado malo**, no un ENTREGABLE.
  *«Barrer N y publicar el recuento»* no es una cota: es una tarea. **Las seis de abajo nombran un
  intervalo o un umbral, y las seis pueden perderse.**
- **`187-D3`:** toda sonda de red que alimente un recuento **se REPITE (3 intentos) antes de contar**.
- **`187-D1`:** para cambiar una variable de un instrumento **se EDITA el instrumento**, no se
  reescribe su recorrido.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO, con el comando al lado** (`183-D6`). El
   `last_status` de `rotation.json` lo sigue escribiendo **`retail`**, en **inglés**, unidad
   **`pass NN`**, ids `NN-Gn/NN-Dn/NN-Pn`, con `make gate`/`make accuse`. **No se hereda ninguna.**

   | Convención | Comando que la midió | Resultado |
   |---|---|---|
   | Unidad e idioma | `ls compose/ \| grep -oE 'predictions_pasada[0-9]+' \| grep -oE '[0-9]+' \| sort -n \| tail -1` | sobre más alto **187** y `predictions_pasada187_scored.md` **existe** ⇒ ésta es la **188**. Idioma **español**, unidad **`pasada NN`** |
   | Los dos `trending.md` **ANTEPONEN** | `sed -n '1,22p' <f> \| cat -n` | `agents/trending.md` → la 187 arranca en la **17** ⇒ inserción en **17**; `repos/trending.md` → la 187 en la **16** ⇒ inserción en **16** |
   | Los otros **seis APILAN AL FINAL** | `git diff ec79e5f^ ec79e5f --unified=0 -- <los 8> \| grep -E '^(\+\+\+\|@@)'` | seis hunks al final del fichero (`@@ -12733,0 +12734`, `-13287,0`, `-8070,0`, `-36753,0`, `-35808,0`, `-25096,0`) y **dos al principio** (`-16,0 +17`, `-15,0 +16`) ⇒ medido en el diff, no supuesto |
   | `## Patrón NNN` es **GLOBAL** | `grep -rIohE 'Patrón[[:space:]]+[0-9]+' --include=*.md . \| grep -oE '[0-9]+$' \| sort -n \| tail -1` | cerrada en **472** ⇒ los nuevos arrancan en **473** |
   | `## Receta P188-n` es **por pasada** | `grep -cE '^## Receta P187-' compose/patterns.md` | **3** en la 187 (`P187-1..3`) ⇒ secuencia por pasada, no global |
   | `intel/market.md` **sin `### Global`** | `grep -c '^### Global' intel/market.md` | **0** ⇒ cuatro `###` regionales y sólo cuatro. 🔴 **`185-D4`: `grep -c` imprime `0` y sale con código 1; no encadenar con `&&`** |
   | `intel/trends.md` cierra con nominaciones | `grep -n '^## Nominaciones' intel/trends.md \| tail -1` | `## Nominaciones para la pasada 188` (línea **35886**) ⇒ esta pasada escribe la de la **189** |
   | 🔴 **`travel` NO tiene `Makefile`** | `ls Makefile` | `No such file or directory` ⇒ `make gate`/`make accuse` aquí sería un **control fabricado**. Son de `media` |

2. **LA SERIE DE RUIDO: la cabeza viva es `#430`** (medido con
   `grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md . | grep -oE '[0-9]+' | sort -n | tail -1`
   ⇒ **430**, sobre **475** apariciones). Esta pasada consume **`#431`–`#438`**, uno por fichero en
   orden de fichero; el sobre declara **`#431`**.
   🔴 **Regla de `travel` (`176-D2`), que NO es la de `retail`:**
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria.** Sigue leyendo
   **515**, escrito por `retail`. El campo `travel` sigue leyendo **23**, ahora **407 ids por debajo**
   de la cabeza viva ⇒ leerlo solo habría re-emitido 407 ids ya en uso. **13.ª industria-pasada que
   encuentra la trampa**, y la 8.ª consecutiva en que `rotation.json` no se puede corregir porque no
   llega a `main` (ver punto 3).

3. 🔴🔴🔴 **`188-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 34.ª pasada.** Medido **antes** de sellar
   ⇒ **no se puntúa**.
   - `git show origin/main:rotation.json`: **`next: 6`, `last_industry: retail`,
     `last_updated: 2026-12-28`**. **Sin cambio desde la 177** (once pasadas).
   - `git ls-remote --heads origin` sobre `gmilano/globant-kb`: **3.449** cabezas, **3.447** bajo
     `refs/heads/claude/` (la 187 midió 3.448 / 3.446; la 186, 3.447 / 3.445) ⇒ **+1 / +1 por pasada,
     tercera medición consecutiva del mismo incremento**.
   - Esta sesión publica en **`claude/ecstatic-mccarthy-kgwdp1`**; la 187 publicó en
     **`claude/ecstatic-mccarthy-jswgqx`** ⇒ **una rama por pasada, ninguna fusionada.**
   - **Consecuencia medida, no supuesta:** la rotación relee `next: 6` y vuelve a caer en `travel`
     por **octava vez consecutiva** (pasadas 181–188 todas de `travel`, `git log --date=iso`), y
     **las otras once industrias llevan 5 días sin pasada**.
   - **No resoluble desde esta sesión:** el contrato de rama prohíbe empujar a `main`.

4. **POBLACIÓN DE `188-P2`, medida antes de sellar** (`Patrón 443`), re-corriendo
   `compose/code/p187-celdas/celdas187f.py` **hoy** (`185-D2`: la cifra de control se lee corriendo el
   instrumento viejo, no copiándola del cuaderno):
   **101 celdas** con columna de licencia e identificador extraíble — **93 `IGUAL`**,
   **2 `F_MAS_PRECISO`**, **6 `FAMILIA_DISTINTA`**, **0 `F_MAS_BASTO`**.
   La 187 publicó 100 / 91 / 2 / 6 / 0: **+1 celda y +2 `IGUAL`**, consistente con la única celda que
   la 187 escribió (`LGPL` → `LGPL-3.0`) más una fila nueva.
   Las **2 `F_MAS_PRECISO`** son las dos `CC0` de `HL7/fhir-ips` y `HL7/davinci-pas`. Las **6
   `FAMILIA_DISTINTA`** son etiquetas de cardinalidad (`DOS-LICENCIAS`, `MULTI`, `POR-FICHERO`,
   `ACUERDO-CLICK`) sobre 5 slugs.

5. **POBLACIÓN DE `188-P3`, medida antes de sellar.** `compose/code/p187-censo/censo_cc187.py`
   re-corrido **hoy sobre HEAD** (`96f67b1`) devuelve **179 / 206 / 198** donde la 187 publicó
   **172 / 198 / 191**: **+7 en los tres patrones a la vez**. El control de superconjunto sigue en
   **0 perdidas**. 🔑 **El instrumento no cambió; cambió el corpus que mide.**

6. **CANALES DE RED, probados antes de sellar** (`184-D1` sobre rutas, su equivalente sobre canales):
   `gh api search/repositories` **responde** (`OpenHands/OpenHands`, 96.844★, `pushed_at`
   `2027-01-02T00:20:59Z`, `license.spdx_id` MIT); `raw.githubusercontent.com` **200**;
   `git ls-remote` **resuelve** (`c9efdf1a65c3`). **`gh api rate_limit`: `search` = 30/min**, `core` =
   15.000/h ⇒ **el barrido de `188-P1` está limitado por la API de búsqueda, no por la red**, y eso
   está contado en el presupuesto.
   🔴 **`curl -sI` sigue inservible — 20.ª pasada**: a través del proxy devuelve
   `HTTP/1.1 200 Connection Established`, **que es la respuesta del CONNECT y no la del recurso**.
   Se usa `curl -s -o /dev/null -w '%{http_code}'`.

## Las seis cotas de la pasada 188

### `188-P1` — La firma de renombrado, segundo tramo: 600 slugs NUEVOS del censo
**Nominación 1.** Censo: `compose/code/p171-descubre/censo_total.txt`, **2.157 slugs** (`wc -l`); la
187 barrió los **320** primeros limpios. Esta pasada barre el tramo siguiente.
**Métrica declarada (nueva, no jubilada): _sucesores probados por identidad de HEAD por cada 100 slugs
barridos_.** Referencia de la 187: **4 sucesores / 320 slugs = 1,25 por 100**.

> **COTA: ACIERTO si el rendimiento de la 188 cae DENTRO del intervalo [0,60 , 2,50] sucesores por
> 100 slugs** — esto es, **entre 4 y 15 sucesores sobre 600 slugs barridos**, con el control de
> repetición de `187-D3` (3 intentos antes de contar un disparo).
> **REFUTADA fuera del intervalo, por cualquiera de los dos lados.**

🔴 **Perdible por abajo, y la propia nominación lo teme:** si el ritmo real de renombrado del censo es
~1 %, 600 slugs darían ~3 sucesores y la cota cae. 🔴 **Perdible por arriba:** un tramo del censo con
muchas organizaciones renombradas la rompería al alza. **Presupuesto: ~1.200 peticiones + reintentos,
~25 min de reloj por el límite de 30/min de la API de búsqueda.**
**Higiene aparte (NO es la cota):** escribir los **4 sucesores de la 187** donde el censo y las tablas
citen el slug muerto.

### `188-P2` — La clase `VERSION_NO_EN_EL_CUERPO`
**Nominación 2.** Hoy `celdas184c.py`/`celdas187f.py` tienen 4 clases y **las dos patologías de la 187
caen en la clase de MEJORA**: el brazo emite `CC0-1.0` donde el cuerpo dice `CC0` **a secas** y el
instrumento lo archiva `F_MAS_PRECISO`. La clase nueva se decide **LEYENDO EL CUERPO**, no la celda.

> **COTA: ACIERTO si la clase nueva se asigna a EXACTAMENTE las 2 celdas hoy `F_MAS_PRECISO`
> (`HL7/fhir-ips`, `HL7/davinci-pas`) y a 0 de las 93 `IGUAL`.**
> **REFUTADA si deja fuera alguna de las 2, o si marca ≥ 1 de las 93 `IGUAL`.**

🔴 **Perdible, y por ahí está el hallazgo que `187-P1` dejó abierto:** si el cuerpo de alguna de las 93
`IGUAL` tampoco contiene la versión que celda y brazo comparten, entonces **celda y brazo coinciden
porque comparten el MISMO error**, la clase lo marcará y la cota caerá. **Cero red.**

### `188-P3` — La población CC no es propiedad de la REGLA, es propiedad del CORPUS
**Nominación 4, reformulada por lo medido en el punto 5:** el patrón de la 187, **sin tocar una
línea**, devuelve hoy **198** donde su propio cuaderno publicó **191**. La nominación pedía *«que el
censo devuelva 190 o 191»*; **eso ya es inalcanzable y el motivo es la pregunta.**

> **COTA, dos piernas, ambas numéricas:**
> **(a) ACIERTO si el patrón 187 corrido sobre el árbol CONGELADO en `ec79e5f` devuelve
> exactamente 191** — es decir, el cuaderno de la 187 dijo la verdad sobre su propio árbol.
> **(b) ACIERTO si ≥ 5 de las 7 celdas de diferencia entre `ec79e5f` y HEAD están en ficheros
> `compose/predictions_*`** — es decir, **el cuaderno que publica el recuento es parte del corpus que
> el recuento cuenta.**
> **REFUTADA si (a) no da 191, o si (b) da ≤ 4.**

🔴 **Perdible en las dos:** (a) cae si el 191 del cuaderno nunca fue reproducible ni sobre su propio
árbol —y entonces el problema es peor que la deriva—; (b) cae si las 7 celdas están repartidas por los
ficheros de contenido, en cuyo caso la deriva es del contenido y no del cuaderno. **Cero red.**
**Entregable aparte:** la **REGLA ESCRITA** que adjudica `CC0 1.0 Universal` (nombre oficial de
CC0-1.0) y `CC-BY-SA-3.0 anotada` (el fallo opuesto, que el conjunto de prueba de la 187 no nombraba).

### `188-P4` — El canal B, tercera pasada: ¿se agota al ampliar?
**Nominación 3.** **Métrica declarada:** _% de repositorios NUEVOS REALES_ = candidatos que (i) no
están en el censo, (ii) existen (`git ls-remote`) y (iii) no son **alias por identidad de HEAD** de un
miembro del censo. Serie: **4 consultas → 42,9 %** (186); **8 consultas → 61,0 %** (187).

> **COTA: ACIERTO si con ≥ 12 consultas de artefacto curado el rendimiento de nuevos REALES se
> mantiene ≥ 40,0 %.** **REFUTADA por debajo de 40,0 %.**

🔴 **Perdible, y es LA pregunta:** el rendimiento **subió** al pasar de 4 a 8 consultas, lo que sugiere
que las 4 primeras eran las malas y no que el pozo sea profundo. Si el pozo es superficial, 12
consultas lo secan y la cota cae.
⚖️ **ÉSTA ES LA COMPARATIVA de la pasada:** se mide contra `188-P6`, el canal mandado corrido **el
mismo día y contra el mismo censo**. La 187 midió **61,0 % contra 4,3 % ⇒ factor ≈ 14×**.

### `188-P5` — El canal wiki, sondado por `.wiki.git` — y CERRADO por número
**Nominación 5 / `187-D5c`.** La 187 sondó 62 slugs sin fichero de concesión por **4 grafías de página
de inicio** vía `raw` y encontró **4 wikis**; `git ls-remote ….wiki.git` encontró **5** sobre la misma
base ⇒ **sub-conteo declarado del 20 %**.

> **COTA: ACIERTO si `git ls-remote https://github.com/<slug>.wiki.git` sobre los MISMOS 62 devuelve
> ≥ 6 wikis existentes Y exactamente 0 que declaren una licencia ausente del repositorio.**
> **REFUTADA si devuelve ≤ 5 wikis** (la sonda por grafías no sub-contaba y `187-D5c` era ruido)
> **o si ≥ 1 declara licencia sólo ahí** (el canal no estaba vacío y la 187 lo cerró antes de tiempo).

🔴 **Perdible por los dos lados, y ambos resultados CIERRAN el canal con un número.** Presupuesto:
**62 `ls-remote` + lectura de las páginas de inicio que existan**. 🔴 **`89-D2`: el control positivo va
con los negativos** — `odoo/odoo` y `dcm4che/dcm4chee-arc-light` **deben** devolver wiki por este
transporte; si no, el instrumento no mide nada y la cota no se puntúa.

### `188-P6` — El canal mandado, como UMBRAL (nunca como cero)
**Nominación 6.** Las **8 consultas mandadas por la rutina** (4 globales + 4 regionales, con el año
CALCULADO = **2027**) se corren enteras y su resultado se escribe, **los ceros incluidos**. La 185
selló un **cero** y lo perdió por un repo; la 186 ganó con umbral; la 187 acertó **en el límite
exacto** (1 de 23).

> **COTA: ACIERTO si el canal mandado devuelve ≤ 1 repositorio NUEVO verificado** (existente, con
> concesión leída del cuerpo, ausente del censo y no alias). **REFUTADA con ≥ 2.**

🔴 **Perdible: la 187 salió en el límite exacto, así que un solo repositorio más la refuta.**
**Sub-medida declarada, no cota:** cuántos **repositorios** devuelven las 4 consultas **regionales**
(33 saturaciones consecutivas en cero).

## Resumen del sobre

| Cota | Qué mide | Número sellado | ¿Perdible? |
|---|---|---|---|
| `188-P1` | firma de renombrado, 600 slugs nuevos | **4–15 sucesores** (0,60–2,50 por 100) | ✅ por los dos lados |
| `188-P2` | clase `VERSION_NO_EN_EL_CUERPO` | **exactamente 2 de 101, y 0 de 93 `IGUAL`** | ✅ |
| `188-P3` | la población CC es del corpus | **(a) 191 exacto en `ec79e5f`; (b) ≥ 5 de 7** | ✅ las dos piernas |
| `188-P4` | canal B con ≥ 12 consultas | **≥ 40,0 % nuevos reales** | ✅ |
| `188-P5` | wiki por `.wiki.git` | **≥ 6 wikis y 0 declaraciones** | ✅ por los dos lados |
| `188-P6` | canal mandado como umbral | **≤ 1 repo nuevo** | ✅ |

**Seis cotas, seis perdibles, una comparativa (`188-P4` contra `188-P6`), y las seis nombran un número
que puede salir del lado malo** (`187-D7`). **Poblaciones de `188-P2` y `188-P3` medidas y escritas
arriba antes de sellar** (`Patrón 443`). **Ninguna `WebSearch` corrida todavía.**
