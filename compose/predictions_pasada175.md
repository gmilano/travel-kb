# Sobre sellado — pasada 175 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo` y el
`git clone --depth 1` de este repositorio; y sobre `gmilano/globant-kb` (ya en el entorno)
`git fetch origin main`, `git show origin/main:rotation.json`, `git log origin/main`,
`git ls-remote --heads origin` y `git rev-list --count origin/main..HEAD`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repos de terceros, cero `gh api` sobre repos de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail` (cuyo
   `last_status` en `rotation.json` las describe en inglés y con otra unidad) ni copiadas de la
   prosa del sobre de la 174: idioma **español**; unidad **`pasada NN`**, cerrada en **174**
   (medido: `ls compose/ | grep -E '^predictions_pasada[0-9]+\.md$' | sort -V | tail`) ⇒ ésta es
   la **175**. Los dos `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...`; medido con
   `grep -n '^## 20' | head -1`: **línea 17** en `agents/trending.md`, **línea 16** en
   `repos/trending.md`. Los otros seis **APILAN AL FINAL**. `compose/patterns.md` como
   `## Receta P175-n` (**numeración por pasada**; la 174 cerró en `P174-4`), y los `## Patrón NNN`
   siguen una **secuencia GLOBAL** cerrada en **408** (medido) ⇒ los nuevos arrancan en **409**.
   `intel/market.md` con `## Tamaño de mercado — pasada 175 addendum: ...` y
   `## Oportunidades por región — pasada 175 (fecha): ...` con **cuatro `###` regionales
   (North America, EMEA, APAC, LATAM) y SIN `### Global`**, seguido de
   `### 🔧 Higiene de esta pasada`. `intel/trends.md` **cierra con**
   `## Nominaciones para la pasada 176`. Ids **`NN-Gn`, `NN-Dn`, `NN-Pn`** — medido: **sólo G, D y
   P existen en esta KB**, no hay `F` ni `R`.
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza de la línea VIVA es `#326`** y esta pasada consume **#327–#334**,
   uno por fichero de contenido en orden de fichero. **Y el camino hasta ese número es la parte que
   hay que dejar escrita, porque mi primer barrido dio otro:**
   - Un barrido insensible a mayúsculas sobre **todos** los ficheros con la grafía de la 174
     (`serie de ruido #N`) da cabeza **#326** (la 174 consumió `#319`–`#326`).
   - Un barrido **con la coma** (`ruido,? ?#N`) añade **`#632`** y **`#638`**, y el máximo literal
     del corpus bajo cualquier rótulo es **`#646`**. Por la regla de la flota
     («publicar desde `max(campo, máximo local LEÍDO EN LOS FICHEROS) + 1`») eso habría mandado
     publicar desde **`#647`**, y así lo tuve escrito.
   - 🔑 **Es incorrecto, y lo resuelve un fichero de esta KB, no un criterio mío:**
     `agents/trending.md:5218` declara que `#646` es *«una **excursión** de las pasadas 74–75 que la
     pasada 76 ya repudió al reanudar en `#232 = #231+1`»*, y `compose/predictions_pasada170.md:45`
     lo reconfirma (*«`#632`–`#646` sigue siendo la excursión repudiada»*). **El máximo del corpus
     y la cabeza de la serie viva son dos cosas distintas, y la regla de la flota nombra la
     segunda.** ⇒ Se publica desde **`max(23, 326) + 1 = #327`**.
   - El campo `noise_series_by_industry.travel` lee **23**, es decir **303 ids POR DEBAJO** de la
     cabeza viva. **Décima medición de la misma trampa** (gaming 322 abajo, enterprise 30 arriba,
     media 568 abajo, retail 265/273/281, travel 287, 295 y ahora 303).
   - **Controles corridos antes de escribir:** colisión de `#327`…`#334` — se exige **0 apariciones
     de cada uno** y el barrido devolvió **0 para los ocho** (`awk '$1>=327 && $1<=334'` sobre la
     lista de ids deduplicada: salida **vacía**); positivos **`#326`, `#322`, `#318`** (los tres
     presentes). **`#632`–`#646` sigue siendo la excursión repudiada y NO se reanuda.**

3. 🔴 **`175-G2` — LA SERIE `### N.` DE `intel/trends.md` TIENE LA MISMA TRAMPA QUE LA DE RUIDO, Y
   LA PASADA 174 CAYÓ EN ELLA. Medido, por tanto NO se puntúa como predicción.**
   La 174 selló *«`intel/trends.md` continúa la numeración `###` desde la 57 (medido: la 173 cerró
   en la 56)»* — leyendo **la COLA del fichero**. Medida la **ocupación entera**
   (`grep -oE '^### [0-9]+\.' | sort -n | uniq -c`):
   - `### 57.` y `### 58.` **ya existían** en las líneas **31492** y **31520** (los escribió la
     **159**; el sobre de la 160 lo dice literalmente: *«la 159 escribió 57 y 58»*).
   - `### 59.`–`### 64.` **ya existían** en las líneas **1615–1694**, de una era anterior.
   - `### 65.`–`### 68.` **están ocupados** en las líneas **31577–31655** (los escribió la **160**,
     cuyo sobre declara *«el primer id libre es 65»*).
   - ⇒ La 174 **re-emitió ocho ids en uso** (`57`–`64`, líneas 33538–33596) y **el primer id
     genuinamente libre es el `69`**. Los ids `1`–`64` aparecen **dos o más veces** cada uno; los
     `65`–`68`, una sola.
   🔑 **La lección no es nueva: el propio `### 58.` de la línea 31520 se titula «La rotura de la
   convención de la serie de ruido es RECURRENTE».** Esta KB publicó el síntoma en un fichero y
   repitió la causa en el de al lado. ⇒ Esta pasada escribe desde **`### 69.`**.

4. 🔴🔴🔴 **`175-G1` — LA ROTACIÓN: 20.ª PASADA CONSECUTIVA DE `travel`, Y LA CAUSA QUE LAS
   PASADAS 173 Y 174 PUBLICARON ES FALSA. Medido antes de sellar, por tanto NO se puntúa.**
   | Medida | Valor |
   |---|---|
   | `rotation.json` en `origin/main` de `gmilano/globant-kb` | `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}` |
   | Último commit que toca ese fichero | **`9e0ee1d`, 2026-12-28 12:06 UTC** |
   | **Autor de `9e0ee1d`** | **`Globant KB Curator <gmilano@genexus.com>` — ES ESTA RUTINA** |
   | Rama de escritura de ESTA sesión | `claude/ecstatic-mccarthy-pyg432` (174: `…-y3x1mk`; 173: `…-0xt95l`) |
   | `git rev-list --count origin/main..HEAD` | **0** — la rama nace de `main` y no lo adelanta |
   | **Cabezas remotas en `gmilano/globant-kb`** | **3.433**, de las cuales **3.431** son `claude/ecstatic-mccarthy-*` |
   | **Commits en `origin/main` desde el 2026-12-28** | **17**, el último **2026-12-31 17:44** |
   | Autor de esos 17 | **`Gastón Milano` / `gmilano <gmilano@genexus.com>`** — `research: rss/reddit/news/github feeds (scheduled)` |

   🔑 **`main` NO está congelada: recibe commits cada pocas horas de OTRA rutina programada de esta
   misma cuenta.** Y esta rutina **llegó a `main` una vez** — `9e0ee1d` es suya.
   ⇒ **La causa publicada por la 173 y la 174 («es permiso de escritura, nadie puede tocar `main`»)
   queda REFUTADA por el registro de la propia `main`.** Lo que cambió el 2026-12-28 no es que
   `main` se volviera inescribible, sino que **las sesiones de esta rutina pasaron a nacer ancladas
   a una rama `claude/…` por sesión**, y **3.431 de ellas siguen sin fusionar**.
   🔴 **Sigue sin ser ejecutable desde aquí** — esta sesión tiene instrucción explícita de empujar
   **sólo** a `claude/ecstatic-mccarthy-pyg432` — pero **el arreglo ya no es «dar permiso»: es
   fusionar, o devolver a esta rutina el canal que tenía el 2026-12-28.** Decisión del dueño.

5. **La nominación 2 cita «26,9 % medido alfabéticamente por la 173» y la 174 midió 32,6 % sobre
   n = 60.** Esta pasada **NO ha re-verificado el 26,9 % antes de sellar** y lo usa como la cifra
   heredada que la cota debe excluir o confirmar, no como medida propia.

## Predicciones

### `175-P1` 🥇🥇🥇 — CAMBIAR LA FUENTE DE EXTRACCIÓN DE LA POBLACIÓN (nominación 1, tendencia 61). **Cero red.**
La 174 midió **10 de 60 (16,7 %)** de no-repositorios **tras DOS endurecimientos del regex**; la
nominación prohíbe un tercero y manda **cambiar la FUENTE**.
**Regla de pertenencia sellada aquí:** un slug entra en la población **sólo si aparece dentro de una
URL `github.com/<owner>/<repo>`** en los 8 ficheros de contenido (no por tener forma `a/b` en una
celda).
**Cota: ACIERTO si la tasa de no-slugs en una muestra aleatoria de n = 60 con semilla nueva cae por
debajo del 3 %** (es decir, **≤ 1 de 60**). REFUTADA con ≥ 2.
**Sorteo:** `shuf -n 60 --random-source=<(yes 175)` — **semilla `175`, sellada aquí**. Población y
muestra se publican en `compose/code/p175-poblacion/`.
🔴 **Obligación sellada junto a la cota:** se **abren las 60** antes de puntuar (la 174 aprendió que
sólo leer la muestra caza este defecto), y se publica **el tamaño de las dos poblaciones**, porque
una regla de pertenencia que deja fuera al 90 % del corpus no es una mejora, es un recorte.

### `175-P2` 🥇🥇🥇 — CADUCIDAD CON n ≥ 200 (nominación 2, `174-P5`). **Red: `gh api search/repositories`.**
- **Población:** la de `175-P1` (la de URL), **no** la de filas de tabla de la 174.
- **Tamaño:** **n = 200**. **Sorteo:** `shuf -n 200 --random-source=<(yes 1752)` — **semilla `1752`,
  sellada aquí**.
- **Medida:** `pushed_at`, meses `= (hoy − pushed_at) / 30,44`.
- **Control de FORMA obligatorio** sobre cada `pushed_at` (`^[0-9]{4}-[0-9]{2}-[0-9]{2}T.*Z$`) antes
  de contarlo como éxito — **`174-D4` contó HTTP 422 como aciertos e imprimió «60 de 60» donde la
  verdad era 46**; sin este control la cota no se puntúa.
- **Cota: ACIERTO si el intervalo de Wilson al 95 % de la proporción de `> 12 meses` EXCLUYE el
  26,9 %, o lo CONFIRMA con semiamplitud < 6 pp.** REFUTADA si lo contiene con semiamplitud ≥ 6 pp
  (es decir, si con n = 200 sigue sin poderse distinguir).
- 🔴 **Declarado por adelantado:** si los repositorios resueltos caen por debajo de **150**, la
  semiamplitud no baja de 6 pp y la cota **no puede acertar por confirmación**; se dirá así y no se
  re-interpretará después.

### `175-P3` 🥇🥇 — ¿LA SERIE DE RUIDO TIENE EMISIONES DUPLICADAS? **Cero red.**
`175-G2` demuestra que la serie `###` de `intel/trends.md` sí las tiene. La de ruido nunca se auditó
por duplicado: las nueve mediciones anteriores miraron **la cabeza**, no la ocupación.
**Cota: ACIERTO si ≥ 1 id de la línea VIVA (`#232`–`#326`) aparece emitido DOS VECES** en los 8
ficheros de contenido. REFUTADA si cada id vivo se emite como mucho una vez.
Se publica la tabla de ocupación entera, con huecos y repeticiones.

### `175-P4` 🥇🥇 — LOS TRES HUECOS REGULATORIOS, CON CONSULTAS NACIONALES (nominación 4, tendencia 62). **Red: `WebSearch`.**
Correr explícitamente: **China, Singapur, Japón** (APAC); **Brasil, México, Chile** (LATAM);
**California y Colorado frente al marco federal** (North America).
**Cota: ACIERTO si ≥ 2 de las tres regiones quedan con instrumento NOMBRADO y FECHADO**, y se dice
de cada fecha si es de **fuente primaria** o **secundaria**. REFUTADA con ≤ 1.
🔴 **Los dominios oficiales de la UE llevan varias pasadas sin resolver desde este entorno:** si una
fecha no se puede leer de la fuente primaria, **se marca como secundaria y no se asciende**.

### `175-P5` 🥇🥇 — AUDITAR LAS FLECHAS `→` CON EL HASH DEL CUERPO (nominación 3, tendencia 60). **Red: `raw.githubusercontent.com` + `git ls-remote`.**
La 174 auditó **5 pares** y halló **1** mal etiquetado (`Huxley → Huxley2`, que es **sucesión**, no
renombre ni fork).
**Cota: ACIERTO si ≥ 3 flechas MÁS resultan ser escisión o sucesión en vez de renombre**, y cada una
queda reetiquetada **con la palabra correcta en su propia línea**. REFUTADA con ≤ 2.
**Tres canales obligatorios por par** (`Receta P174-2`): `ls-remote` en los dos extremos, `raw` de la
rama resuelta, y **hash del cuerpo**. Un par con un solo HEAD vivo **no cuenta** para la cota.

### `175-P6` — EL CANAL DE DESCUBRIMIENTO QUE MANDA LA RUTINA. **Red: `WebSearch`.**
La rutina obliga a 4 consultas globales + 1 por región. La 172 midió el canal global en **0 de 20**,
la 173 en **0 de 18** y la 174 en **0 de 16**; el regional está saturado desde la 168.
**Cota: esta pasada predice SATURACIÓN CONFIRMADA — 0 repositorios nuevos que lleguen a
`agents/top.md` o `repos/foundations.md`.** **REFUTADA si ≥ 1 repositorio nuevo se publica tras
LEER SU FICHERO DE CONCESIÓN** (no el badge, no el campo `license` de la API).
🔑 **Las consultas se corren igual y su resultado se escribe, haya o no hallazgos: un hueco
informado es información; el silencio es indistinguible de la cobertura.**

## Lo que esta pasada NO va a hacer, dicho antes

- **No re-nomina** el canal regional (saturado desde la 168) ni re-sonda grafías de concesión
  (agotado en la 170): la nominación 6 de la 174 lo prohíbe explícitamente.
- **No toma la nominación 5** (auditar ≥ 50 huecos declarados de los 1.060 pendientes). Se deja
  **explícitamente sin hacer** y se re-nomina; seis cotas es lo que esta sesión puede ejecutar con
  los controles que cada una exige, y una séptima a medias vale menos que una sexta entera.
- **No escribe filas de relleno.** Si las consultas no devuelven nada publicable, se escribe eso.
- **No toca** `compose/predictions_pasada*.md` anteriores ni `compose/**/bloques/`.
- **No invoca `make`** en un repositorio sin `Makefile`.
- **No empuja a `main` de `gmilano/globant-kb`** — instrucción explícita de esta sesión, pese a
  `175-G1`.
