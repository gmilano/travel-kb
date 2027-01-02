# Sobre sellado — pasada 190 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada190.md` = vacío.
> **Serie de ruido #447.**

Regla de sellado heredada (nominación 8 de la 189): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **tachar las clases casi-universales** (`184-D6`), **auditar
todo extremo antes del titular** (`184-D3`), **comprobar con `ls` toda ruta declarada** (`184-D1`),
**declarar la métrica y comprobar que no esté jubilada** (`185-D3`), **comprobar que la columna
significa lo mismo** (`185-D1`), **leer toda cifra de control corriendo el instrumento viejo**
(`185-D2`), **re-correr todo instrumento que cite `fichero:linea`** (`186-D3`), **una cota nombra un
NÚMERO que puede salir del lado malo** (`187-D7`), **toda sonda de red que alimente un recuento se
REPITE antes de contar** (`187-D3`), **para cambiar una variable se EDITA el instrumento** (`187-D1`),
**todo recuento sobre el propio repositorio se publica CON EL COMMIT sobre el que se midió**
(`Patrón 474`), **probar qué devuelve el canal cuando FALLA antes de contar** (`188-D4`), **toda
comprobación de pertenencia al censo con `-i`** (`188-D5`), **y las cinco cláusulas que compró la 189:**
- **`189-P2` / `Patrón 482`:** cuando una cota compara proporciones, su **PRIMERA PIERNA es el
  DENOMINADOR**; si esa pierna cae, la segunda **NO se puntúa** aunque el número salga.
- **`189-D2` / `Patrón 479`:** la población sellada se reproduce **con SU COMANDO**, no con uno que
  parece equivalente — `find -path '*X*'` es **SUBCADENA** y un glob `*/X/*` no lo es.
- **`189-D1`:** todo control negativo va con un **POSITIVO en la MISMA corrida**; una fila de ceros es
  indistinguible de un instrumento que no leyó nada.
- **`189-D6` / `Patrón 480`:** toda sonda de familia de licencia por PROSA lleva **`-w`**.
- **Tercer borde consecutivo (187-P6, 188-P1, 189-P1):** si una cota sale en el extremo exacto de su
  intervalo, **decirlo y ensanchar o mover el intervalo**, no celebrarlo. **Esta pasada mueve los
  intervalos de sitio y no los centra en el número ya conocido.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO, con el comando al lado** (`183-D6`). El
   `last_status` de `rotation.json` lo sigue escribiendo **`retail`**, en **inglés**, unidad
   **`pass NN`**. **No se hereda ninguna.**

   | Convención | Comando que la midió | Resultado |
   |---|---|---|
   | Unidad e idioma | `ls compose/ \| grep -oE 'predictions_pasada[0-9]+' \| grep -oE '[0-9]+' \| sort -n \| tail -1` | sobre más alto **189** y `predictions_pasada189_scored.md` **existe** ⇒ ésta es la **190**. Idioma **español**, unidad **`pasada NN`** |
   | Los dos `trending.md` **ANTEPONEN** | `git diff --unified=0 7207d4e^ 7207d4e -- <los 8> \| grep -E '^(\+\+\+\|@@)'` | `agents/trending.md` `@@ -16,0 +17,88` ⇒ inserción en **17**; `repos/trending.md` `@@ -15,0 +16,63` ⇒ inserción en **16**. **Medido en el diff de la 189, no supuesto** |
   | Los otros **seis APILAN AL FINAL** | el mismo `git diff` | seis hunks al final (`-12948,0`, `-13481,0`, `-8177,0`, `-37036,0`, `-36182,0`, `-25416,0`) |
   | **CERO supresiones** | `git diff --numstat 7207d4e^ 7207d4e -- <los 8>` | `90/88/171/112/169/79/63/46` añadidas, **0 borradas en los ocho** |
   | `## Patrón NNN` es **GLOBAL** | `grep -rIohE 'Patr(ó\|o)n[[:space:]]+[0-9]+' --include=*.md . \| grep -oE '[0-9]+' \| sort -n \| tail -1` | cerrada en **483** sobre **3.346** apariciones ⇒ los nuevos arrancan en **484**. 🔴 **`188-D1` otra vez: `[óo]` casa BYTES en UTF-8 y devuelve **481**, un máximo FALSO y PLAUSIBLE a sólo 2 del real** |
   | `## Receta P190-n` es **por pasada** | `grep -oE '^## Receta P[0-9]+-[0-9]+' compose/patterns.md \| tail -5` | `P189-1..4` ⇒ secuencia por pasada, no global |
   | `intel/market.md` **sin `### Global`** | `grep -c '^### Global' intel/market.md` | **0** ⇒ cuatro `###` regionales y sólo cuatro. 🔴 **`185-D4`/`189-D7`: imprime `0` y sale con código 1; NO encadenar con `&&`** — esta pasada corrió cada medición en su propia línea y la cadena no se partió |
   | `intel/trends.md` cierra con nominaciones | `grep -n '^## Nominaciones' intel/trends.md \| tail -1` | `## Nominaciones para la pasada 190` (línea **36287**) ⇒ esta pasada escribe la de la **191** |
   | 🔴 **`travel` NO tiene `Makefile`** | `ls Makefile` | `No such file or directory` ⇒ `make gate`/`make accuse` aquí sería un **control fabricado**. Son de `media` |

2. **LA SERIE DE RUIDO: la cabeza viva es `#446`** (medido con
   `grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md . | grep -oE '[0-9]+' | sort -n | tail -1`
   ⇒ **446**, sobre **493** apariciones). Esta pasada consume **`#447`–`#454`**, uno por fichero en
   orden de fichero; el sobre declara **`#447`**.
   🔴 **Regla de `travel` (`176-D2`), que NO es la de `retail`:**
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria.** El campo `travel`
   sigue leyendo **23**, ahora **423 ids por debajo** de la cabeza viva ⇒ leerlo solo habría
   re-emitido 423 ids ya en uso. **15.ª industria-pasada que encuentra la trampa.**

3. 🔴🔴🔴 **`190-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 36.ª pasada.** Medido **antes** de sellar
   ⇒ **no se puntúa**. `git show origin/main:rotation.json` de `gmilano/globant-kb`: **`next: 6`,
   `last_industry: retail`, `last_updated: 2026-12-28`** — **sin cambio desde la 177** (trece pasadas).
   `git ls-remote --heads origin`: **3.451** cabezas, **3.449** bajo `refs/heads/claude/` (la 189 midió
   3.450 / 3.448; la 188, 3.449 / 3.447) ⇒ **+1 / +1 por pasada, quinta medición consecutiva del mismo
   incremento**. **`travel` por décima vez consecutiva (181–190)** y las otras once industrias llevan
   **10 días** sin pasada. **No resoluble desde dentro de una pasada.**

4. 🔑🔑 **LA NOMINACIÓN 1 DE LA 190 ES INVÁLIDA POR POBLACIÓN, Y SU CASO FUNDADOR NO REPRODUCE.**
   Medido antes de sellar, con `Receta P125-2` (*comprobar la PREMISA de una nominación antes de gastar
   la pasada en ella*) ⇒ **no se puntúa**, pero **reescribe la cota**.
   - **(a) Población inalcanzable.** La nominación pide *«≥ 150 entradas del censo que lleven familia
     cosechada»* comparadas con *«la familia leída del CUERPO»*, y afirma **«cero red si las familias
     del cuerpo ya están en `concesiones*.tsv`»**. **Sólo 2 de los 8 `concesiones*.tsv` tienen columna
     `familia_en_el_cuerpo`** (`head -1` de los ocho), con **16 + 12 = 28 slugs**. Intersección con la
     cosecha: **26**. Ampliando a *cualquier* evidencia de cuerpo (388 slugs, columnas
     `primera_linea`/`titulo_leido`, que **no significan lo mismo** — `185-D1`): **124**.
     ⇒ **El techo de la rama «cero red» es 124 < 150.** `Patrón 443`: una cota con `n` inalcanzable
     **no es ciega, es inválida**.
   - **(b) El caso fundador no reproduce.** `cosecha190.py` sobre `Qloapps/QloApps` devuelve
     **`OSL-3.0` en 8 de 8 filas**. El **único** token `MIT` en una fila de QloApps está en
     `agents/top.md:10453`, y esa fila es **la propia 189 registrando el defecto**:
     *«✅ defecto de MI CENSO: la fila publicada dice OSL, el censo cosechó «MIT»»*.
     ⇒ **Familia `189-D3`, tercer golpe: una MENCIÓN EN FICHERO leída como un DATO.** La KB registrando
     un defecto se lee igual que el defecto.
   - ⇒ **`190-P1` se sella contra lo que sí es medible y sí es el hallazgo: la cosecha se contradice
     A SÍ MISMA.**

5. **Poblaciones de esta pasada, medidas y con su comando** (`Patrón 443`):

   | Población | Comando | Cifra |
   |---|---|---|
   | Filas de tabla con slug + familia | `python3 -I cosecha190.py` (stderr) | **4.279** |
   | Slugs distintos cosechados | idem | **1.580** |
   | Slugs con familia cosechada **CONTRADICTORIA** entre filas | `awk` sobre `cosecha190.tsv` | **64** |
   | Filas que nombran **más de una** familia | idem | **283** de 4.279 (6,6 %) |
   | Slugs distintos en FILA publicada | `grep -ohE 'github\.com/…' \| sort -u` | **2.134** (2.120 en minúscula) |
   | Slugs publicados **SIN CONCESIÓN** | `grep -iE 'NINGUNA\|sin concesi'` sobre filas | **255** |
   | Candidatos del canal B por pasada | `wc -l candidatos_B{187,188,189}.txt` | **41 / 44 / 57** |

   🔴 **`64` y `255` están medidos ANTES de sellar: ninguna cota puede pedir esos números.** Las cotas
   piden lo que **aún no se sabe**: cuántas de las 64 contradicciones son **defecto real** adjudicado a
   mano, y cuántos de los 255 tienen concesión **bajo `COPYING*`**.

---

## Las seis cotas

### `190-P1` — La cosecha se contradice a sí misma: ¿defecto real o licencia dual?
**Población declarada: 64 slugs contradictorios de 1.580 cosechados** (`contradice190.txt`, medido
arriba). Cada uno se **adjudica A MANO** (`182-D2`) abriendo **todas** sus filas y comparando la
familia cosechada con la celda publicada y con el cuerpo si lo hay.

**ACIERTO si el número de contradicciones que son DEFECTO REAL** — la cosecha atribuye al slug una
familia que **ni la celda publicada ni el cuerpo conceden** — **cae entre 6 y 34 inclusive**, **y al
menos 1 de ellas es en sentido PERMISIVO** (la cosecha atribuye una familia **más permisiva** que la
concedida).

🔴 **Perdible por los dos lados, y el intervalo está MOVIDO, no centrado en 64** (tercer borde
consecutivo): **≤ 5 defectos reales dice que las 64 son licencia dual legítima** (`OSL-3.0 core +
AFL-3.0 módulos` es una fila correcta, no un error) **y cierra la línea del censo que la 189 abrió**;
**≥ 35 dice que la cosecha por fila es un instrumento inservible y hay que reemplazarlo, no parchearlo**.
**Si los defectos reales son ≥ 6 pero NINGUNO es permisivo, la cota sale REFUTADA aunque el número
caiga dentro** — porque el permisivo era el hallazgo que la 189 nominó.
**Cero red.**

### `190-P2` — La prueba de NOMBRE en el descuento del canal B (nominación 2, verbatim)
Población: **candidatos del canal B de las pasadas 186, 187 y 188** (`nuevos186.json`,
`candidatos_B187.txt` = 41, `candidatos_B188.txt` = 44). Prueba: un «nuevo real» cuyo **nombre de
repositorio** (la parte tras `/`, con `-i`, `188-D5`) coincide con el de un miembro del censo **y tiene
HEAD distinto** es un *fork* divergente (`Patrón 481`) y **no cuenta como nuevo**.

**ACIERTO si, re-puntuando las tres pasadas con la prueba de nombre, el rendimiento de AL MENOS DOS de
las TRES baja ≥ 5,0 puntos porcentuales.**

🔴 **Perdible:** si las tres se mueven **menos de 5,0 puntos**, el *fork* divergente es una rareza de la
189 y **la prueba no paga su coste**; se retira y se dice. **Cero red: los TSV están en `compose/code/`.**
⚠️ **`185-D1`: antes de puntuar hay que comprobar que `candidatos_B*.txt` significa lo mismo en las tres
pasadas.** Si no lo significa, **la cota se declara NO MEDIBLE** y se dice por qué.

### `190-P3` — `COPYING*` como grafía de primer nivel (nominación 4)
Población: **255 slugs publicados hoy como SIN CONCESIÓN** (`sin_concesion190.txt`). Se re-sondean con
**`COPYING`, `COPYING.LESSER`, `COPYING.txt`, `COPYING.md`** × **3 ramas** (`HEAD`, `main`, `master`).

**ACIERTO si entre 1 y 12 inclusive resultan tener concesión bajo una grafía `COPYING*`.**

🔴 **Perdible:** **0 significa que el barrido ancho ya estaba aplicado donde importaba** y `89-D9` deja
de ser una deuda abierta en este canal; **> 12 significa que la cifra «255 sin concesión» que esta KB
publica es falsa a gran escala** y hay que re-sondear las 255 enteras antes de volver a citarlas.
**Red: ~12 sondas por slug, sobre `raw.githubusercontent.com`, que la 189 midió en 200.**
⚠️ **`188-D4`: antes de contar, probar qué devuelve el canal cuando FALLA** (un slug inexistente debe
dar 404, no 200), **y `189-D1`: el control negativo va con un POSITIVO en la misma corrida** — se usa
`airsim` (que sirve `COPYING`, LGPL-2.1) como positivo.

### `190-P4` — El canal mandado global, sellado como UMBRAL y nunca como cero
Las **4 consultas globales mandadas** por la rutina, corridas enteras, con el año **calculado**
(`date -u +%Y` = **2027**).

**ACIERTO si los repositorios NUEVOS (no presentes en el censo, con `-i`) que devuelven las 4 consultas
globales son ≤ 1.**

🔴 **Perdible:** **≥ 2 repositorios nuevos reales refuta la saturación** (sería la **36.ª** medición) y
**reabre el canal mandado como canal de descubrimiento**, que es exactamente lo que la 186 probó que
estaba cerrado. **Sellado como UMBRAL por `189-P6`: sellar `= 0` acertaría por casualidad.**

### `190-P5` — La derivada del canal B: ¿sigue cayendo? (COMPARATIVA)
La 189 midió **54,4 %** (31 nuevos reales de 57 candidatos), con **Δ = −11,5 puntos** sobre el 65,9 %
de la 188. Esta pasada corre el canal B con **≥ 12 consultas de artefacto curado, todas nuevas**.

**ACIERTO si el rendimiento del canal B de esta pasada es ≤ 54,4 %** (es decir, la caída **continúa o
se mantiene**), **medido con los mismos tres descuentos de `Receta P187-3`** (fuera del censo,
inexistentes, HEAD idéntico) **y declarando aparte el efecto de la prueba de nombre de `190-P2`**.

🔴 **Perdible:** **> 54,4 % dice que el pozo NO se está secando** y que el −11,5 de la 189 fue ruido de
muestreo, no una derivada. 🔑 **COMPARATIVA obligatoria del sobre: este número se publica AL LADO del
de `190-P4`, el mismo día y contra el mismo censo.** La 189 dio **54,4 % contra 0,0 %**.

### `190-P6` — El canal REGIONAL: ¿devuelve alguna vez un repositorio?
Las **4 consultas regionales mandadas** (North America, EMEA, APAC, LATAM), corridas enteras.

**ACIERTO si las 4 consultas regionales devuelven 0 slugs de `github.com`** (sería la **36.ª**
saturación consecutiva de este canal).

🔴 **Perdible:** **≥ 1 slug refuta** trece pasadas de saturación regional y **cambiaría el uso del
canal**: hoy esta KB lo corre para `intel/market.md` y **no** para repositorios, y esa decisión se
apoya en esta medición. **Se escriben los ceros, los cuatro, uno por región** — un cero regional
escrito es información y el silencio se lee como cobertura.

---

## Lo que esta pasada NO promete

- **No normaliza la caja del censo** (nominación 3). Población **2.134 slugs en fila**, y la cota
  nominada pedía **corregir entre 20 y 120 `full_name`**. 🔴 **Se declara en conflicto con una
  invariante medida de este repositorio: los ocho ficheros de contenido llevan CERO supresiones en cada
  pasada** (`git diff --numstat 7207d4e^ 7207d4e` ⇒ `0` borradas en los ocho). **Corregir la caja de
  filas publicadas es BORRAR líneas históricas.** Hasta que el dueño decida si los ocho ficheros son
  append-only por convención o por costumbre, **corregirlas sería romper en silencio la única
  invariante que esta KB verifica en cada pasada.** Se nomina como **decisión, no como cota**.
- **No vuelve a sondear la firma de renombrado** (cerrada en 0 por `189-P1`), **ni la separación
  `422`/`total_count: 0`** (cerrada en 4 de 920 por `189-P2`), **ni el canal wiki** (cerrado por la 188),
  **ni el detector de acotación** (cerrado en 5 de 659 por `189-P5`; queda como control de regresión).
- **No resuelve la licencia de `gmilano/travel-kb`** (49.ª pasada nominándola): ~23.000 filas bajo
  ninguna concesión. **Decisión del dueño, no resoluble desde aquí.**
