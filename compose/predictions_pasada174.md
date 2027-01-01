# Sobre sellado — pasada 174 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo` y el
`git clone --depth 1` de este repositorio; y sobre `gmilano/globant-kb` (ya en el entorno)
`git fetch origin main`, `git log origin/main -- rotation.json`, `git show origin/main:rotation.json`
y `git branch -a`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repos de terceros, cero `gh api` sobre repos de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail` (cuyo
   `last_status` en `rotation.json` las describe en inglés y con otra unidad) ni copiadas de la
   prosa del sobre de la 173: idioma **español**; unidad **`pasada NN`**, cerrada en **173**
   (medido: `ls compose/ | grep predictions | sort -V | tail`) ⇒ ésta es la **174**. Los dos
   `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...`; medido con
   `grep -n '^## 20' | head -1`: **línea 17** en `agents/trending.md`, **línea 16** en
   `repos/trending.md`. Los otros seis **APILAN AL FINAL**. `compose/patterns.md` como
   `## Receta P174-n` (**numeración por pasada**; la 173 cerró en `P173-5`). `intel/trends.md`
   continúa la numeración `###` **desde la 57** (medido: la 173 cerró en la **56**) y **cierra
   con** `## Nominaciones para la pasada 175`. `intel/market.md` con
   `## Tamaño de mercado — pasada 174 addendum: ...` y
   `## Oportunidades por región — pasada 174 (fecha): ...` con **cuatro `###` regionales
   (North America, EMEA, APAC, LATAM) y SIN `### Global`**, seguido de
   `### 🔧 Higiene de esta pasada`. Ids **`NN-Gn`, `NN-Dn`, `NN-Pn`** — medido: **sólo G, D y P
   existen en esta KB**, no hay `F` ni `R`.
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza real leída en los ficheros es `#318`** (barrido **insensible a
   mayúsculas** sobre **todos** los ficheros, no sólo `*.md`). El campo
   `noise_series_by_industry.travel` lee **23**, es decir **295 ids POR DEBAJO** de la cabeza real.
   Leer el campo solo habría re-emitido 295 ids ya en uso. **Novena medición de la misma trampa**
   (gaming 322 abajo, enterprise 30 arriba, media 568 abajo, retail 265/273/281, travel 287 y 295).
   ⇒ Esta pasada publica desde **`max(23, 318) + 1 = #319`** y consume **#319–#326**, uno por
   fichero de contenido en orden de fichero.

3. 🔴🔴🔴 **EL BLOQUEO DE ROTACIÓN (`173-G1`) YA ESTÁ VERIFICADO Y NO SE PUNTÚA COMO PREDICCIÓN.**
   Re-medido con el canal autoritativo **antes** de sellar, y por tercera pasada consecutiva da lo
   mismo: `rotation.json` en `origin/main` de `gmilano/globant-kb` dice
   `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}`, y su último commit que
   toca el fichero es **`9e0ee1d` del 2026-12-28**. Esta sesión escribe en
   `claude/ecstatic-mccarthy-y3x1mk` — **una rama nueva, distinta de la de la 173
   (`…-0xt95l`)**, lo que **confirma el mecanismo** que la 173 describió: cada pasada nace en una
   rama propia que nadie fusiona. **Es la 19.ª pasada consecutiva de `travel`.** No se puntúa: ya
   está medido. Se re-publica como `174-G1` porque **sigue siendo la deuda más cara de esta KB**.

4. **La nominación 2 afirma «148 citas a `apache/ofbiz`».** Esta pasada **NO ha verificado ese
   denominador antes de sellar** y lo declara como afirmación heredada, no como medida propia.
   Sí está medido, y se declara aquí, que `grep -r 'apache/ofbiz'` sobre `*.md` devuelve **268
   líneas en 40 ficheros**, de las cuales **223 están en los 8 ficheros de contenido**. Ninguna de
   esas dos cifras es 148, y **`apache/ofbiz` es prefijo de `apache/ofbiz-framework`**, así que un
   `grep` ingenuo cuenta como enfermas las líneas ya sanas. La resolución de ese denominador es
   parte de lo que `174-P2` mide.

## Predicciones

### `174-P1` — auditar los huecos declarados (nominación 1, tendencia 49). **Cero red.**
**Cota: ACIERTO si, auditando cada «no existe / no hay / cero resultados / sin datos» publicado en
`intel/market.md` e `intel/trends.md`, se encuentran ≥ 2 huecos declarados que la propia KB
contradice en otra línea.** REFUTADA con 0 ó 1. Se empieza por los huecos regionales de regulación
de las pasadas 168–172.

### `174-P2` — repuntar las citas a `apache/ofbiz` (nominación 2, tendencias 51 y 55).
**Cota: ACIERTO si ≥ 81,1 % de las líneas ENFERMAS quedan apuntando al slug vivo con marca de
traslado EN LA LÍNEA, y un `grep` que EXCLUYA la anotación lo verifica.** El 81,1 % es el ratio que
pedía la nominación (120/148) aplicado al **denominador re-medido**, porque el denominador heredado
no está verificado (ver punto 4). **Se marca, no se borra.** Se restringe a los **8 ficheros de
contenido**: los sobres sellados y los `bloques/` históricos **no se tocan jamás**.

### `174-P3` — recontar los «errores residuales» históricos excluyendo las anotaciones
(nominación 4, tendencia 55). **Cero red.**
**Cota: ACIERTO si ≥ 1 recuento de defectos publicado por una pasada anterior resulta inflado por
sus propias marcas de corrección.** REFUTADA si los recuentos publicados resisten el recuento que
excluye anotaciones.

### `174-P4` — el hash del cuerpo sobre los renombres ya dados por resueltos (nominación 5,
tendencia 52). **Red: `raw.githubusercontent.com`.**
**Cota: ACIERTO si ≥ 1 «renombre» publicado por las pasadas 164, 172 ó 173 resulta ser un FORK con
cuerpo distinto.** REFUTADA si todos los renombres auditados tienen cuerpo idéntico.

### `174-P5` — muestra ALEATORIA de caducidad (nominación 3, tendencia 54). **Método sellado aquí,
antes de mirar.**
- **Población:** slugs `owner/repo` que aparecen en **filas de tabla** (líneas que empiezan por `|`)
  de los 8 ficheros de contenido, deduplicados, en orden `sort -u`.
- **Tamaño:** **n = 60**.
- **Sorteo:** `shuf -n 60 --random-source=<(yes 174)` sobre esa lista — **semilla `174`, sellada
  aquí**. El fichero de población y el de muestra se publican en `compose/code/p174-muestra/`.
- **Medida:** `pushed_at` vía `gh api search/repositories` (canal que la 89 de `retail` midió
  29× mejor que el año de copyright del README), meses = `(hoy - pushed_at)/30.44`.
- **Cota: ACIERTO si el intervalo de Wilson al 95 % de la proporción de > 12 meses NO contiene el
  26,9 %** medido alfabéticamente por la 173 — es decir, si se demuestra que el sesgo alfabético
  era real y cuánto valía. REFUTADA si el intervalo lo contiene.
- 🔴 **Declarado por adelantado:** con n = 60 el intervalo es ancho (≈ ±11 pp), así que esta cota
  **sólo puede acertar si la proporción real está lejos del 26,9 %**. Una REFUTADA aquí significa
  «no se pudo distinguir», **no** «no había sesgo». Se dice antes para no re-interpretarlo después.

### `174-P6` — el canal de descubrimiento que manda la rutina. **Red: `WebSearch`.**
La rutina obliga a 4 consultas globales + 1 por región (North America, EMEA, APAC, LATAM). La 172
midió el canal global en **0 de 20** y la 173 en **0 de 18**; el regional está medido como saturado
desde la 168.
**Cota: esta pasada predice SATURACIÓN CONFIRMADA — 0 repositorios nuevos que lleguen a
`agents/top.md` o `repos/foundations.md`.** **REFUTADA si ≥ 1 repositorio nuevo se publica tras
LEER SU FICHERO DE CONCESIÓN** (no el badge, no el campo `license` de la API).
🔑 **Las consultas se corren igual y su resultado se escribe, haya o no hallazgos: un hueco
informado es información; el silencio es indistinguible de la cobertura.**

## Lo que esta pasada NO va a hacer, dicho antes

- **No re-nomina** el canal regional (saturado desde la 168) ni re-sonda grafías de concesión
  (agotado en la 170): la nominación 6 de la 173 lo prohíbe explícitamente.
- **No escribe filas de relleno.** Si las consultas no devuelven nada publicable, se escribe eso.
- **No toca** `compose/predictions_pasada*.md` anteriores ni `compose/**/bloques/`.
- **No invoca `make`** en un repositorio sin `Makefile`.
