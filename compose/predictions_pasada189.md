# Sobre sellado — pasada 189 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada189.md` = vacío.
> **Serie de ruido #439.**

Regla de sellado heredada (nominación 9 de la 188): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **tachar las clases casi-universales** (`184-D6`), **auditar
todo extremo antes del titular** (`184-D3`), **comprobar con `ls` toda ruta declarada** (`184-D1`),
**declarar la métrica y comprobar que no esté jubilada** (`185-D3`), **comprobar que la columna
significa lo mismo** (`185-D1`), **leer toda cifra de control corriendo el instrumento viejo**
(`185-D2`), **comprobar que la cota PASA POR el componente que declara limitante** (`186-D1`),
**re-correr todo instrumento que cite `fichero:linea`** (`186-D3`), **publicar el conjunto de prueba
al ensanchar un patrón** (`186-D6`), **una cota nombra un NÚMERO que puede salir del lado malo**
(`187-D7`), **toda sonda de red que alimente un recuento se REPITE antes de contar** (`187-D3`),
**para cambiar una variable se EDITA el instrumento** (`187-D1`), **y las cuatro cláusulas que compró
la 188:**
- **`188-P3` / `Patrón 474`:** todo recuento sobre el propio repositorio **se publica CON EL COMMIT
  sobre el que se midió**. *«censo CC = 191»* no es un dato; *«191 @ `ec79e5f^`»* sí.
- **`188-D4`:** un test de canal que no distingue su propio **ERROR** de la señal mide el límite de
  tasa, no el mundo. **Antes de contar, probar qué devuelve el canal cuando FALLA.**
- **`188-D2` / `Patrón 477`:** cuando una sonda de grafías alimenta un veredicto, **publicar el
  reparto POR GRAFÍA**; si la minoritaria tiene ≤ 3 casos, **ésos son el hallazgo**.
- **`188-D5` / `Patrón 476`:** toda comprobación de pertenencia al censo va **con `-i`**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO, con el comando al lado** (`183-D6`). El
   `last_status` de `rotation.json` lo sigue escribiendo **`retail`**, en **inglés**, unidad
   **`pass NN`**, con `make gate`/`make accuse`. **No se hereda ninguna.**

   | Convención | Comando que la midió | Resultado |
   |---|---|---|
   | Unidad e idioma | `ls compose/ \| grep -oE 'predictions_pasada[0-9]+' \| grep -oE '[0-9]+' \| sort -n \| tail -1` | sobre más alto **188** y `predictions_pasada188_scored.md` **existe** ⇒ ésta es la **189**. Idioma **español**, unidad **`pasada NN`** |
   | Los dos `trending.md` **ANTEPONEN** | `git diff 137f0da^ 137f0da --unified=0 -- <los 8> \| grep -E '^(\+\+\+\|@@)'` | `agents/trending.md` `@@ -16,0 +17` ⇒ inserción en **17**; `repos/trending.md` `@@ -15,0 +16` ⇒ inserción en **16**. **Medido en el diff, no supuesto** |
   | Los otros **seis APILAN AL FINAL** | el mismo `git diff` | seis hunks al final (`-12829,0`, `-25201,0`, `-36887,0`, `-35951,0`, `-13378,0`, `-8141,0`) |
   | `## Patrón NNN` es **GLOBAL** | `grep -rIohE 'Patr(ó\|o)n[[:space:]]+[0-9]+' --include=*.md . \| grep -oE '[0-9]+' \| sort -n \| tail -1` | cerrada en **478** sobre **3.302** apariciones ⇒ los nuevos arrancan en **479**. 🔴 **`188-D1`: el grupo `(ó\|o)` es obligatorio; `[óo]` casa BYTES en UTF-8 y devolvió un máximo FALSO y PLAUSIBLE de 421** |
   | `## Receta P189-n` es **por pasada** | `grep -oE '^## Receta P[0-9]+-[0-9]+' compose/patterns.md \| tail -5` | `P188-1..4` ⇒ secuencia por pasada, no global |
   | `intel/market.md` **sin `### Global`** | `grep -c '^### Global' intel/market.md` | **0** ⇒ cuatro `###` regionales y sólo cuatro. 🔴 **`185-D4`: imprime `0` y sale con código 1; NO encadenar con `&&`** — esta pasada volvió a partirse la cadena por eso |
   | `intel/trends.md` cierra con nominaciones | `grep -n '^## Nominaciones' intel/trends.md \| tail -1` | `## Nominaciones para la pasada 189` (línea **36116**) ⇒ esta pasada escribe la de la **190** |
   | 🔴 **`travel` NO tiene `Makefile`** | `ls Makefile` | `No such file or directory` ⇒ `make gate`/`make accuse` aquí sería un **control fabricado**. Son de `media` |

2. **LA SERIE DE RUIDO: la cabeza viva es `#438`** (medido con
   `grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md . | grep -oE '[0-9]+' | sort -n | tail -1`
   ⇒ **438**, sobre **484** apariciones). Esta pasada consume **`#439`–`#446`**, uno por fichero en
   orden de fichero; el sobre declara **`#439`**.
   🔴 **Regla de `travel` (`176-D2`), que NO es la de `retail`:**
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria.** El campo `travel`
   sigue leyendo **23**, ahora **415 ids por debajo** de la cabeza viva ⇒ leerlo solo habría
   re-emitido 415 ids ya en uso. **14.ª industria-pasada que encuentra la trampa.**

3. 🔴🔴🔴 **`189-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 35.ª pasada.** Medido **antes** de sellar
   ⇒ **no se puntúa**. `git show origin/main:rotation.json` de `gmilano/globant-kb`: **`next: 6`,
   `last_industry: retail`, `last_updated: 2026-12-28`** — **sin cambio desde la 177** (doce pasadas).
   `git ls-remote --heads origin` sobre `gmilano/globant-kb`: **3.450** cabezas, **3.448** bajo
   `refs/heads/claude/` (la 188 midió 3.449 / 3.447; la 187, 3.448 / 3.446) ⇒ **+1 / +1 por pasada,
   cuarta medición consecutiva del mismo incremento**.
   Esta sesión publica en **`claude/ecstatic-mccarthy-kixug2`**; la 188, en
   **`claude/ecstatic-mccarthy-kgwdp1`** ⇒ **una rama por pasada, ninguna fusionada.** Consecuencia
   medida: `travel` por **novena vez consecutiva** (181–189) y **las otras once industrias llevan 6
   días sin pasada**. **No resoluble desde esta sesión: el contrato de rama prohíbe empujar a `main`.**

4. **POBLACIÓN DE `189-P2`, medida antes de sellar** (`Patrón 443`), sobre
   `compose/code/p188-renombrado/firma188.tsv` **@ `c356ddf`** (`Patrón 474`: el recuento va con su
   commit):
   **600 slugs barridos — `search` = `1`: 584, `422`: 14, `0`: 2.** Restringido a **disparos**
   (`raw` 200 **y** `search` ∈ {422, 0}): **8 con `422` y 1 con `0`**.
   🔴 **Esto ya corrige a la nominación 2, que pedía comparar proporciones entre los dos estados: el
   estado `0` tiene denominador UNO. Una proporción sobre n = 1 no mide nada, y habría salido
   ACIERTO por los 50 puntos que separan 4/8 de 0/1.** Por eso la cota de abajo tiene **una primera
   pierna que es el denominador**, y puede perderse ahí.

5. **POBLACIÓN DE `189-P5`, medida antes de sellar, y DOS TÉRMINOS DE LOS CINCO NOMINADOS QUEDAN
   TACHADOS POR CASI-UNIVERSALES** (`184-D6`). Corpus:
   `find compose/code -path '*cuerpos*' -type f -size +200c | wc -l` ⇒ **659 cuerpos** (674 ficheros,
   15 de ≤ 200 B). **Control positivo del propio barrido: `permission` casa 592 de 659** — el
   instrumento lee ficheros de verdad.

   | Término nominado | Cuerpos que casa | Veredicto |
   |---|---:|---|
   | `solely` | **234 (35,5 %)** | 🔴 **TACHADO** |
   | `for the purpose of` | **129 (19,6 %)** | 🔴 **TACHADO** |
   | `above-stated purpose only` | 1 (0,1 %) | ✅ discrimina |
   | `no permission is granted` | 2 (0,3 %) | ✅ discrimina |
   | `internal use` | 0 | ✅ discrimina (vacío) |

   Probados además y **tachados**: `noncommercial` **131 (19,8 %)**, `except as expressly`
   **123 (18,6 %)**. Probados y **descartados por ser marca de FAMILIA y no cláusula de acotación**:
   `all rights reserved` 33, `prior written permission` 22 (*boilerplate* de BSD-3-Clause;
   `89-D3` de `retail` ya pagó este error), `non-commercial` 8.
   🔑 **La nominación 5 proponía los cinco a ciegas, y dos de los cinco habrían marcado más de un
   tercio del corpus. El bar habría salido REFUTADO por ≥ 6 y la culpa habría sido del detector.**

   **TÉRMINOS SELLADOS del detector de ACOTACIÓN** (literales, `grep -ilF`, insensible a caja):
   `above-stated purpose only`, `no permission is granted`, `no license is granted`,
   `internal use only`, `not be redistributed`, `personal use only`, `evaluation purposes`,
   `proprietary and confidential`. **La UNIÓN sobre ficheros distintos NO se ha calculado** — es lo
   que la cota pregunta.

6. **CANALES DE RED, probados antes de sellar** (`184-D1` sobre rutas, su equivalente sobre canales):
   `gh api search/repositories` **responde** (`OpenHands/OpenHands`, 96.845★, `pushed_at`
   `2027-01-02T00:20:59Z`, `license.spdx_id` MIT); `raw.githubusercontent.com` **200**;
   `git ls-remote` **resuelve** (`odoo/odoo` ⇒ `75f5378ca5c0`). **`gh api rate_limit`: `search` =
   30/min**, `core` = 15.000/h ⇒ **`189-P1` y `189-P3` están limitados por la API de búsqueda, no por
   la red**, y está contado en el presupuesto.
   🔴 **`curl -sI` sigue inservible — 21.ª pasada**: a través del proxy devuelve
   `HTTP/1.1 200 Connection Established`, **la respuesta del CONNECT y no la del recurso**. Se usa
   `curl -s -o /dev/null -w '%{http_code}'`.
   🔴 **`gh api repos/{slug}` sigue en HTTP 403** (*«sessions are bound to their configured
   repositories»*) — **22.ª pasada**, y sigue siendo el test que resolvería `Patrón 475`.

7. **EL ESTADO DE `firma187.tsv`, medido antes de sellar, y es el motivo de que `189-P1` exista.**
   `wc -l` ⇒ **475 líneas para 320 slugs**, y el reparto de la 3.ª columna es
   **`1`: 260, `{`: 49, `0`: 2, el objeto JSON completo del 422: 9, VACÍO: 154**. **El cuerpo de error
   de `gh api` es JSON MULTILÍNEA y partió el TSV**: los 47 disparos de la 187 no son una medida
   equivocada, son **un fichero estructuralmente roto**. Disparos legibles hoy en ese fichero con el
   criterio de la 188 (`raw` 200 y `search` ∈ {422,0}): **2**.

## Las seis cotas de la pasada 189

### `189-P1` — Re-barrido de los 320 slugs de la 187 con el instrumento arreglado
**Nominación 1.** `barre189.sh` es una **EDICIÓN** de `barre188.sh` (`187-D1`: se edita el
instrumento): `SKIP=0`, `N=320`, y la ruta del censo corregida a este árbol (`184-D1`). La 187 nombró
**4 sucesores**: `all-hands-ai/openhands` → `OpenHands/OpenHands`, `amadeus4dev/amadeus-ruby` →
`amadeus4dev-examples/amadeus-ruby`, `aperturelabsltd/rfidler` → `AdamLaurie/RFIDler`,
`aryamantodkar/oneglanse` → `oneglanse/oneglanse`.
**Métrica declarada (no jubilada): _disparos que PERSISTEN tras 3 intentos_ (`187-D3`) y _sucesores
probados por identidad de HEAD que la 187 NO nombró_.**

> **COTA, dos piernas: ACIERTO si el re-barrido de los 320 devuelve entre 2 y 8 disparos que
> PERSISTEN _Y_ al menos 1 sucesor probado por HEAD que no esté en los 4 de arriba.**
> **REFUTADA fuera de `[2, 8]`, o con 0 sucesores nuevos.**

🔴 **Perdible, y la propia nominación lo dice: si devuelve 0 sucesores nuevos, la 187 no perdió nada
y este trabajo se CIERRA.** 🔴 **Perdible por arriba también:** los 154 vacíos de `firma187.tsv`
podrían esconder más de 8 disparos reales. **Presupuesto: ~640 peticiones, ~12 min de reloj por el
límite de 30/min.**

### `189-P2` — `422` y `total_count: 0` son dos estados, y el segundo puede no tener denominador
**Nominación 2** (`Patrón 478`), **reformulada por el punto 4**: la nominación pedía una diferencia de
proporciones, y el estado `0` tiene **n = 1** sobre los 600 de la 188.

> **COTA, dos piernas, ambas numéricas:**
> **(a) ACIERTO si, sumando los 600 de la 188 y los 320 de `189-P1` (920 slugs), el estado `0`
> alcanza n ≥ 5 apariciones.**
> **(b) ACIERTO si, restringido a disparos, la proporción de sucesores probados por HEAD difiere
> entre `422` y `0` en ≥ 20 puntos porcentuales.**
> **REFUTADA si (a) < 5 — el estado es demasiado raro para sostener una proporción, y entonces la
> firma puede seguir sumándolos con la conciencia tranquila — o si (b) < 20 puntos.**

🔴 **Perdible en (a) y es lo más probable:** 2 de 600 extrapola a ~3 de 920. **Si (a) cae, (b) NO se
puntúa como victoria aunque el número salga: se declara no medible.** **Cero red nueva: reutiliza
`firma188.tsv` y el TSV de `189-P1`.**

### `189-P3` — La caja del censo: ¿cuánto daño hay realmente?
**Nominación 3** (`Patrón 476`, `188-D5`). Población medida antes de sellar:
`grep -cE '[A-Z]' censo_total.txt` ⇒ **0 de 2.157** (el censo está **íntegramente en minúscula**), y
`tr A-Z a-z | sort | uniq -d | wc -l` ⇒ **0 colisiones de caja**.
**Métrica declarada: _slugs cuyo `full_name` devuelto por `search/repositories` difiere, carácter a
carácter, del censado_** — `ls-remote` **no** sirve, no devuelve el nombre.

> **COTA: ACIERTO si, resolviendo `full_name` para ≥ 200 slugs del censo, DIFIEREN ≤ 40.**
> **REFUTADA con ≥ 41: la normalización es un PROYECTO y no una pasada, y hay que decirlo antes de
> empezarla.**

🔴 **Perdible por arriba, y hay motivo concreto para temerlo:** de los 4 sucesores de la 187, **dos
tienen mayúscula en el nombre real** (`OpenHands/OpenHands`, `AdamLaurie/RFIDler`) mientras el censo
los guarda en minúscula. Si esa tasa se sostiene, 200 slugs darían ~100 diferencias y la cota cae.
**Presupuesto: ~200 peticiones de búsqueda, ~7 min.**

### `189-P4` — El canal B, cuarta pasada: la DERIVADA, no el nivel
**Nominación 4.** Serie con la misma métrica (*% de candidatos que no están en el censo, existen por
`git ls-remote` y no son alias por identidad de HEAD*): **42,9 %** (186, 4 consultas) → **61,0 %**
(187, 8) → **65,9 %** (188, 12), con incrementos **+18,1** y **+4,9**.

> **COTA: ACIERTO si con ≥ 16 consultas de artefacto curado el incremento respecto del 65,9 % de las
> 12 es ≤ +3,0 puntos** — esto es, **que el pozo SÍ se está secando y el nivel alto es inercia**.
> **REFUTADA con un incremento > +3,0 puntos.**

🔴 **Perdible en los dos sentidos y es la pregunta que queda:** un salto grande refutaría que el
ascenso se aplana, y entonces el canal no está cerca del fondo.
⚖️ **ÉSTA ES LA COMPARATIVA de la pasada:** se mide contra `189-P6`, el canal mandado corrido **el
mismo día y contra el mismo censo**. La 188 midió **65,9 % contra 0,0 %**.

### `189-P5` — El detector de ACOTACIÓN del permiso, y si esta KB ya publicó permisivo sobre acotado
**Nominación 5** (`Patrón 473`, `Receta P188-3`). Caso fundador: `open-ndc/ndc-java-sdk` devuelve
`MIT` en el brazo F **y prohíbe redistribuir**. Términos **sellados en el punto 5** (ocho literales,
con dos de los cinco nominados ya tachados por casi-universales). Corpus: **659 cuerpos @ `c356ddf`**.

> **COTA, tres piernas: ACIERTO si el detector marca entre 1 y 5 cuerpos, _Y_ al menos 1 de los
> marcados corresponde a un slug que esta KB publica hoy con una celda de familia PERMISIVA
> (MIT / Apache / BSD), _Y_ marca 0 de los cuerpos que son MIT o Apache LITERALES por sha.**
> **REFUTADA si marca 0, si marca ≥ 6, si ninguno de los marcados tiene celda permisiva publicada,
> o si marca ≥ 1 literal.**

🔴 **Perdible, y la pierna del medio es el entregable:** si el detector marca cuerpos pero **ninguno**
está publicado como permisivo, entonces el caso de NDC es único y **esta KB no tiene un problema de
alcance, tiene una anécdota**. Si marca ≥ 1, hay **celdas publicadas que conceden menos de lo que
dicen**. **Cero red.**

### `189-P6` — El canal mandado, como UMBRAL (nunca como cero)
**Nominación 6.** Las **8 consultas mandadas por la rutina** (4 globales + 4 regionales, con el año
**CALCULADO** con `date -u +%Y` = **2027**, nunca escrito a mano) se corren enteras y su resultado se
escribe, **los ceros incluidos**. La 185 selló un **cero** y lo perdió por un repo; la 186 ganó con
umbral; la 187 acertó en el límite exacto (1 de 23); la 188 dio **0 de 23**.

> **COTA: ACIERTO si el canal mandado devuelve ≤ 1 repositorio NUEVO verificado** (existente por
> `ls-remote`, con concesión leída del CUERPO, ausente del censo con `-i` y no alias por HEAD).
> **REFUTADA con ≥ 2.**

🔴 **Perdible: bastan dos repositorios nuevos para refutarla, y la 187 salió en el límite exacto.**
**Sub-medida declarada, no cota:** cuántos **repositorios** devuelven las 4 consultas **regionales**
(34 saturaciones consecutivas en cero) y los huecos regulatorios por región.

## Resumen del sobre

| Cota | Qué mide | Número sellado | ¿Perdible? |
|---|---|---|---|
| `189-P1` | re-barrido de los 320 de la 187 | **2–8 disparos persistentes Y ≥ 1 sucesor nuevo** | ✅ por los dos lados |
| `189-P2` | `422` vs `0` como dos estados | **(a) n ≥ 5 del estado `0`; (b) ≥ 20 puntos** | ✅ las dos piernas |
| `189-P3` | daño real de la caja del censo | **≤ 40 difieren de ≥ 200 resueltos** | ✅ por arriba |
| `189-P4` | canal B: la derivada | **incremento ≤ +3,0 puntos sobre 65,9 %** | ✅ por los dos lados |
| `189-P5` | detector de acotación del permiso | **1–5 marcados, ≥ 1 con celda permisiva, 0 literales** | ✅ las tres piernas |
| `189-P6` | canal mandado como umbral | **≤ 1 repo nuevo** | ✅ |

**Seis cotas, seis perdibles, una comparativa (`189-P4` contra `189-P6`), y las seis nombran un número
que puede salir del lado malo** (`187-D7`). **Poblaciones de `189-P2`, `189-P3` y `189-P5` medidas y
escritas arriba antes de sellar, cada una con el commit sobre el que se midió** (`Patrón 443` +
`Patrón 474`). **Dos términos del detector de `189-P5` tachados por casi-universales ANTES de sellar**
(`184-D6`). **Ninguna `WebSearch` corrida todavía.**
