# Sobre sellado — pasada 192 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada192.md` = vacío.
> **Serie de ruido #463.**

Regla de sellado heredada (nominación 9 de la 191): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **auditar todo extremo antes del titular** (`184-D3`),
**comprobar con `ls` toda ruta declarada** (`184-D1`), **declarar la métrica y comprobar que no esté
jubilada** (`185-D3`), **comprobar que la columna significa lo mismo** (`185-D1`), **leer toda cifra de
control corriendo el instrumento viejo** (`185-D2`), **re-correr todo instrumento que cite
`fichero:linea`** (`186-D3`), **una cota nombra un NÚMERO que puede salir del lado malo** (`187-D7`),
**toda sonda de red que alimente un recuento se REPITE** (`187-D3`), **para cambiar una variable se
EDITA el instrumento** (`187-D1`), **todo recuento sobre el propio repositorio se publica CON EL COMMIT
sobre el que se midió** (`Patrón 474`), **probar qué devuelve el canal cuando FALLA antes de contar**
(`188-D4`), **toda comprobación de pertenencia al censo con `-i`** (`188-D5`), **la PRIMERA PIERNA es el
DENOMINADOR** (`Patrón 482`), **todo control negativo va con un POSITIVO en la MISMA corrida**
(`189-D1`), **toda sonda de familia por PROSA lleva `-w`** (`Patrón 480`), **se puntúa sobre disparos
ADJUDICADOS A MANO** (`190-P1`), **una ventana de negación no CRUZA cláusulas** (`190-D5`), **un control
positivo se VERIFICA antes de usarlo** (`Patrón 488`), **todo patrón de número de pasada lleva frontera
derecha** (`190-D1`), **nada de clases de BYTES en corchetes** (`190-D2`), **y las cuatro cláusulas que
compró la 191:**
- **`191-P1`:** **un no-dato (`NOASSERTION`, `UNKNOWN`, `N/A`) NO entra en un vocabulario de valores.**
  Si entra, la cota mide el tamaño del no-dato y lo llama hallazgo.
- **`191-D3`:** **antes de lanzar un instrumento, `pgrep -f <instrumento>`** — dos barridos concurrentes
  dieron 351 filas para una población de 191 **y el log imprimió `FIN`**.
- **`191-D4`:** **todo comando de red dentro de un `while read` lleva `</dev/null`.** Sin eso el bucle
  cubrió **8 de 24** y escribió `FIN`: cobertura de un tercio con forma de informe completo.
- **`191-D5` (tercera vez):** **todo instrumento empieza con `cd "$(git rev-parse --show-toplevel)"`**, y
  **toda ruta absoluta heredada se comprueba con `ls`**.
- **Y por el QUINTO borde** (`191-P4` salió en 24 con intervalo `[2,25]`, a uno del extremo): **los
  intervalos de esta pasada se MUEVEN respecto de los nominados, y se dice de dónde sale el
  desplazamiento.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO en esta copia**, commit **`e22621dc8af1`**. El
   `last_status` de `rotation.json` lo sigue escribiendo **`retail`**, en **inglés**, con unidad
   `pass NN`, ids `NN-Fn`/`NN-Rn` y patrones `P{NN}-{n}` **que no existen aquí**:
   - Unidad **`pasada NNN`**, máxima **191** ⇒ ésta es la **192**.
     `ls compose/predictions_pasada*.md | grep -oE 'pasada[0-9]+' | grep -oE '[0-9]+' | sort -n | tail -1` → `191`
   - Patrones: **secuencia GLOBAL**, máxima **495** ⇒ los nuevos son **496+**.
     `grep -rhoE 'Patr(o|ó)n [0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1` → `495`
   - Ids: **`192-Pn`** (cotas), **`192-Dn`** (defectos), **`192-Gn`** (huecos). **`-M` no se emite**
     (`grep -rho '19[0-9]-M[0-9]' --include='*.md' . | sort -u | wc -l` → `0`).
   - **Seis ficheros de contenido APENDAN AL FINAL**; los **dos `trending.md` PREPENDEN** sobre el `##`
     más reciente: línea **17** en `agents/trending.md`, **16** en `repos/trending.md`.
     `grep -nE '^## 20' agents/trending.md | head -1` → `17`; ídem `repos/trending.md` → `16`
   - `intel/market.md`: **cuatro `###`** bajo un solo `## Oportunidades por región`, y
     **`grep -c '^### Global' intel/market.md` → `0`**. 🔑 **Y ese comando SALE CON CÓDIGO 1 cuando
     cuenta 0** — es `89-D1` de `retail`; encadenado con `&&` mata la cadena. Medido hoy, en vivo.
   - `intel/trends.md` apenda `## Añadido YYYY-MM-DD (pasada NNN) — titular` con `###` numerados, y
     **`## Nominaciones para la pasada NNN+1` al final del todo**.
   - Instrumentos en **`compose/code/p192-<slug>/`**; cuaderno en
     `compose/predictions_pasada192_scored.md`, **commit aparte y posterior**.
   - 🔴 **`travel` NO tiene `Makefile`** (`ls Makefile` → *No such file*): `make gate` / `make accuse`
     son de **`media`** y aquí serían un **control FABRICADO**.
2. **Serie de ruido, anclada A LA ETIQUETA y no a la marca tipográfica** (`144-D6`, ya medido en las
   pasadas 115/116). El campo `travel` de `rotation.json` lee **23**; el máximo **leído por etiqueta**
   es **#462**:
   `grep -rhoiE 'serie de ruido[:]?[[:space:]]*(\*\*|`)*#[0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1` → `462`
   🔴 **La regla de flota tal cual (máximo tipográfico) daría `#1904`, saltando 1.441 ids**, porque
   `#1901` es **un PR de QloApps**, `#1902`/`#1903` son **citas de esa misma medición** y `#1064` es
   **un recuento de estrellas**: **numeraciones AJENAS, no la serie.** Se publica **#463–#470**, uno por
   fichero de contenido en orden de fichero.
3. **Tamaño del propio repositorio**, medido sobre `e22621dc8af1` (`Patrón 474`): **27.261 filas de
   tabla**, **2.485 slugs distintos**, **240.881 líneas de `.md`**, y **ningún fichero de concesión**
   (`ls LICENSE* LICENCE* COPYING*` → *No such file*). 🔴 **El censo creció de 2.138 a 2.485 desde la
   191**: la nominación 4 cita 2.138 y **ese denominador ya caducó** (`Patrón 174`).
4. **Poblaciones de las cotas, medidas ANTES de sellar** (`Patrón 443`):
   - `192-P1`: `compose/code/p191-vocabulario/cambian191.tsv` — **66 filas de datos**, **49 mencionan
     `NOASSERTION`**, **17 no lo mencionan**.
   - `192-P3`: `compose/code/p191-concesion/poblacion191.txt` — **226 slugs**; `otrocanal191.tsv` — **36
     filas**. `pobla191.sh` es **CERO RED** (leído: sólo `grep` sobre ficheros locales) y apunta a
     `/home/user/travel-kb`, que **sí existe** (`ls` comprobado).
   - `192-P4`: `compose/code/p191-homonimos/pares191.tsv` — **81 grupos**, de ellos **24 `MISMO-HEAD`**
     y **57 `DISTINTO`**. La línea base de `191-P4` es **24**. El valor de la columna es literalmente
     **`MISMO-HEAD`**, no `MISMO`: filtrar por `MISMO` da **0** y parecería un arreglo perfecto.
     **Comprobado hoy, antes de sellar.**
   - `192-P5`: slugs en **filas publicadas** — `agents/top.md` **1.144**, `repos/foundations.md`
     **1.111**, `verticals/solutions.md` **362**.
5. 🔴 **Límites de fuente heredados, a re-comprobar, no a asumir:** `gh api repos/{slug}` → **403**;
   `curl -sI` → **403** (`Patrón 305`: la primera línea es el CONNECT del túnel) ⇒ toda sonda usa
   `-o /dev/null -w '%{http_code}'`; `raw.githubusercontent.com` → **200**; dominios oficiales de la UE
   **fuera de alcance**; `gmilano/travel-kb` **requiere `add_repo(access:push)`** — hecho hoy.

## 🎯 Cotas selladas

### `192-P1` — Sacar `NOASSERTION` del vocabulario (nominación 1). **Cero red.**

Re-cosechar `cambian191.tsv` **excluyendo `NOASSERTION` del conjunto `ext`** y contar los slugs que
**conservan un cambio de familia REAL** (`ext` depurado ≠ `base`).

**ACIERTO si el recuento cae entre 18 y 25 y ≥ 1 sigue siendo permisiva→recíproca.**

🔴 **INTERVALO MOVIDO, y de dónde sale:** la nominación pedía `[12, 25]`. **Medido antes de sellar, 17
filas no mencionan `NOASSERTION` en absoluto**, y por construcción todas conservan su cambio ⇒ **el
recuento NO PUEDE salir por debajo de 17 y la pierna inferior de `[12,25]` estaba MUERTA.** Sellar esa
pierna habría sido `89-P1` de `retail`: una cota que no puede fallar por abajo. **El suelo se mueve a
18**, estrictamente por encima de los 17 gratuitos, de modo que la pierna inferior mide lo único que
queda por saber: **si alguna fila aporta una familia real ADEMÁS de las 17.**
- **Perdible por abajo:** **exactamente 17** ⇒ todo el ensanche más allá de las 17 era `NOASSERTION` y
  la nominación 1 de la 190 era retórica.
- **Perdible por arriba:** **> 25** ⇒ el recuento adjudicado a mano de la 191 (**19**) está mal y hay
  que rehacer la adjudicación.

### `192-P2` — Las consultas regionales en SU idioma (nominación 2). **Red: `WebSearch`.**

`191-P5` / `Patrón 493` midió el sesgo **sólo en LATAM** y allí fue total. Correr la consulta de **EMEA
en alemán o francés** y la de **APAC en japonés o chino**.

**ACIERTO si entre 2 y 12 hechos NOMBRADOS Y FECHADOS aparecen que la consulta en inglés no devolvió.**
- **Perdible por abajo:** **0–1** ⇒ el sesgo es exclusivo de LATAM y **se cierra la línea**.
- **Perdible por arriba:** **> 12** ⇒ **toda la inteligencia regional de esta KB está construida sobre
  un canal monolingüe** y hay que re-correr las cuatro regiones, no parchear dos.
- **Definición sellada de «hecho nombrado y fechado»:** lleva **un actor nombrado** (empresa, regulador
  o norma) **y** un **año o fecha explícita**. Un titular sin actor o sin fecha **no cuenta**.

### `192-P3` — Partir la columna de concesión (nominación 5). **Cero red.**

Partir en **`fichero_de_concesión`** y **`declaración`** y re-ejecutar la población de `pobla191.sh`.

**ACIERTO si la población cae entre 150 y 210 slugs** (hoy **226**).
- **Perdible por arriba:** **> 210** ⇒ partir la columna **no limpió nada**.
- **Perdible por abajo:** **< 150** ⇒ **más de un tercio de la categoría eran falsos positivos** y hay
  que auditar qué más capturó el comando.

### `192-P4` — Corregir los 23 renombrados en las filas publicadas (nominación 3). **Red: ~50 peticiones.**

Corregir en las filas los slugs cuyo sucesor la 191 ya nombró, y **re-correr la firma de homónimos**.

**ACIERTO si se corrigen los 23 y la re-corrida devuelve ≤ 2 grupos `MISMO-HEAD`.**
- 🔴 **DESVIACIÓN DECLARADA respecto de la nominación 3:** la nominación pide re-correr **`191-P4`
  entero** (~180 peticiones sobre los 81 grupos). **Aquí se re-corre sólo sobre los 24 grupos
  `MISMO-HEAD`** (`compose/code/p192-renombrados/entrada_24grupos.tsv`, **24 líneas**, ya extraído).
  **Es un instrumento MÁS ESTRECHO que la nominación**, que es `89-D5` de `retail` y `144-D4` de aquí;
  se declara **antes** de medir y **la cota se puntúa sobre el instrumento estrecho**, no sobre el ancho.
  Los 57 grupos `DISTINTO` **no entran**: no son candidatos a renombrado.
- **Perdible:** **> 2** ⇒ las correcciones **no alcanzaron las filas que el censo lee**, y el censo lee
  otras filas que las que se editaron.
- ⚠️ **Límite de dirección sellado:** en los casos organización↔usuario la firma dice **QUÉ LADO salió
  del índice**, no quién se mudó. **No se inventa la historia.**

### `192-P5` — El renombrado hacia `*-archive` como aviso de deprecación (nominación 4). **Red: ~362 peticiones.**

Barrer en busca de sucesor cuyo **owner** case `-archive|-attic|-retired|-deprecated`.

**ACIERTO si se hallan entre 1 y 12, y TODOS se marcan como deprecados en su fila.**
- 🔴 **DESVIACIÓN DECLARADA:** la nominación pide los **2.138** slugs; **hoy el censo son 2.485** (ya
  caducado) y barrerlo entero no cabe en esta pasada. **Se barre el subconjunto DECLARADO de los 362
  slugs en filas de `verticals/solutions.md`** (14,6 % del censo). **Intervalo movido de `[2,30]` a
  `[1,12]` por el denominador más chico, y el desplazamiento sale de ahí.**
- **Perdible por abajo:** **0** ⇒ sobre este vertical `citesdb` era anecdótico. 🔑 **Un 0 NO refuta la
  nominación 4 sobre el censo entero**, y así se escribirá: refuta sólo el subconjunto barrido.
- **Perdible por arriba:** **> 12** ⇒ esta KB recomienda proyectos archivados **a escala** y el problema
  es de **higiene de catálogo**, no de renombrado.

### `192-P6` — El canal mandado regional, medido por la MÉTRICA CORREGIDA (`Patrón 492`). **Red: `WebSearch`.**

37 pasadas midieron *«cuántos repos NUEVOS»* y salieron **0 de 0**: midieron un numerador sobre un
denominador vacío. `Patrón 492` manda medir **si el canal DEVUELVE repos**, no cuántos son nuevos.

**ACIERTO si las cuatro consultas regionales mandadas devuelven ≥ 1 URL `github.com` en total.**
- **Perdible:** **0** ⇒ **38.ª pasada** y el canal regional queda establecido como **fuente de
  inteligencia, nunca de filas** — lo que ya sugiere la nominación 6.
- **Comparativa con `192-P2`** (requisito de ≥ 1 comparativa): el **mismo** canal regional, en **inglés**
  (`192-P6`) y en **idioma local** (`192-P2`), en la **misma corrida**. Si `P2` acierta y `P6` falla, el
  canal no está agotado: **está mal preguntado.**

## Controles

- **Positivo de `192-P1`:** `ClickHouse/adsb.exposed` (`base` `-`, `ext` `CC-BY-NC,NOASSERTION`)
  **debe** conservar el cambio tras depurar. **Negativo:** `Abrechen2/TravStats` (`AGPL` →
  `AGPL,NOASSERTION`) **debe** perderlo. **Ambos en la MISMA corrida** (`189-D1`).
- **Positivo de `192-P4`:** `amadeus4dev/amadeus-ruby` está vivo en `raw` y **422 en `search`**; su par
  `amadeus4dev-examples/amadeus-ruby` está **indexado**. Si la re-corrida no reproduce esa asimetría,
  **el instrumento no está leyendo nada** (`191-D5`).
- **De red, antes de contar** (`188-D4`): se prueba qué devuelve cada canal **cuando falla** —
  `github.com/gmilano/no-existe-xyz` por `raw` y por `search/repositories` — y se escribe el código.
- **De concurrencia** (`191-D3`): `pgrep -f` antes de cada barrido.
- **De bucle** (`191-D4`): todo `curl`/`gh` dentro de `while read` lleva `</dev/null`.

## Lo que esta pasada NO va a poder

- **Nominación 7 (licencia de `gmilano/travel-kb`), 51.ª pasada:** **decisión del dueño**, no resoluble
  desde aquí. Se re-mide y se vuelve a escribir.
- **Nominación 8 (`191-G1`, la rotación):** se **re-mide** `origin/main` de `globant-kb` y se escribe lo
  que diga. La sesión sólo puede empujar a `claude/<rama>`; **fusionar en `main` requiere a alguien con
  escritura**. No se va a «arreglar» desde aquí y **no se va a declarar arreglado**.
