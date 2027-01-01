# Sobre sellado — pasada 173 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo` y el
`git clone --depth 1` de este repositorio; y sobre `gmilano/globant-kb` (ya en el entorno)
`git ls-remote origin refs/heads/main`, `git ls-remote --heads origin`, `git rev-parse HEAD`,
`git rev-parse origin/main` y `git show origin/main:rotation.json`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repos de terceros, cero `gh api` sobre repos de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail` ni
   copiadas de la prosa del sobre de la 172: idioma **español**; unidad **`pasada NN`**, cerrada
   en **172** ⇒ ésta es la **173**. Los dos `trending.md` **ANTEPONEN**
   `## YYYY-MM-DD — pasada NN: ...`; medido con `grep -n '^## ' | head -1`: **línea 17** en
   `agents/trending.md`, **línea 16** en `repos/trending.md`. Los otros seis **APILAN AL FINAL**
   como `## Añadido YYYY-MM-DD (pasada NN) — titular`. `compose/patterns.md` como
   `## Receta P173-n` (**numeración por pasada**; la 172 cerró en `P172-5`). `intel/trends.md`
   continúa la numeración `###` **desde la 49** (la 172 cerró en la **48**) y **cierra con**
   `## Nominaciones para la pasada 174`. `intel/market.md` con
   `## Tamaño de mercado — pasada 173 addendum: ...` y
   `## Oportunidades por región — pasada 173 (fecha): ...` con **cuatro `###` regionales
   (North America, EMEA, APAC, LATAM) y SIN `### Global`** (medido: `grep -c '^### Global'` = **0**),
   seguido de `### 🔧 Higiene de esta pasada`. Ids **`NN-Gn`, `NN-Dn`, `NN-Pn`** — medido:
   **sólo G, D y P existen en esta KB**, no hay `F` ni `R`.
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza real leída en los ficheros es `#310`** (barrido **insensible a
   mayúsculas** sobre **todos** los ficheros, no sólo `*.md` — la lección que compró la 170). El
   campo `noise_series_by_industry.travel` lee **23**, es decir **287 ids POR DEBAJO** de la cabeza
   real. Leer el campo solo habría re-emitido 287 ids ya en uso. **Octava medición de la misma
   trampa** (gaming 322 abajo, enterprise 30 arriba, media 568 abajo, retail 265/273/281, travel 287).
   ⇒ Esta pasada publica desde **`max(23, 310) + 1 = #311`** y consume **#311–#318**, uno por
   fichero de contenido en orden de fichero.

3. 🔴🔴🔴 **EL BLOQUEO DE ROTACIÓN (`172-G1`) YA ESTÁ VERIFICADO Y NO SE PUNTÚA COMO PREDICCIÓN.**
   Medido con el canal autoritativo antes de sellar: `git ls-remote origin refs/heads/main` sobre
   `gmilano/globant-kb` ⇒ `main` = **`8f251eb`**; y `git rev-parse HEAD` en el clon de ESTA sesión
   ⇒ **`8f251eb` también**. 🔑 **Es decir: a diferencia de la 171 y la 172, este clon NO nace
   rancio — ES `main`.** Eso **refuerza** el diagnóstico en vez de debilitarlo: el `rotation.json`
   que esta sesión lee **es literalmente el de `main`**, y dice
   `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}`. El puntero no está
   desactualizado en el clon: **está atascado en el origen**. Cabezas remotas: **3.431**, de las
   cuales **3.429** son `claude/ecstatic-mccarthy-*` y las otras dos son `main` y `master`.
   **`171-D7` queda RECLASIFICADO**: la rancidez del clon era real en aquellas pasadas pero **no es
   la causa** del atasco, y esta pasada lo demuestra con un clon limpio.

## Predicciones selladas (ciegas, se puntúan)

**`173-P1` — NOMINACIÓN 5, CONSULTA NACIONAL PARA NORTH AMERICA COMO CONTROL.**
Tres pasadas de consulta *regional* sobre North America devolvieron «nada» en regulación.
**ACIERTO si consultas a nivel nacional/federal/estatal por EE. UU., Canadá y México devuelven
≥ 1 instrumento NOMBRADO Y FECHADO aplicable al viaje. REFUTADA si devuelven cero.**
🔑 Una **refutación aquí vale más que un acierto**: confirmaría que el vacío es **del territorio**
y no de la granularidad de la consulta, que es exactamente lo que falta para cerrar la tendencia 32.

**`173-P2` — EL CANAL GLOBAL DE DESCUBRIMIENTO, COMO CONFIRMACIÓN Y NO COMO DESCUBRIMIENTO.**
La nominación 6 prohíbe re-nominarlo como descubrimiento; las cuatro consultas globales son
obligatorias igualmente. **ACIERTO si de las cuatro consultas globales mandatadas sale ≥ 1
repositorio de DOMINIO TRAVEL que esta KB no cite ya, con la concesión LEÍDA DEL FICHERO.
REFUTADA si salen cero.** 🔴 **Un repositorio que no sea de travel NO cuenta**, por ancha que sea
su estrella: *padding con una licencia verificada sigue siendo padding* (regla de `retail` p89).

**`173-P3` — LA COBERTURA REGULATORIA REGIONAL NO ES UNIFORME Y LA ASIMETRÍA ES MEDIBLE.**
**ACIERTO si ≥ 3 de las 4 regiones devuelven al menos un instrumento nombrado y fechado, Y al
menos una región devuelve CERO.** REFUTADA si las cuatro devuelven algo, o si ≥ 2 devuelven cero.

**`173-P4` — LA TABLA DE AGENTES TIENE FILAS MUERTAS Y LA MORTANDAD SE CONCENTRA EN LAS RECOMENDADAS
POR *ROUNDUPS*.** Las pasadas 169 y 170 encontraron repos con 16, 23 y 30 meses sin push, y 5 de 6
slugs de *roundup* muertos o no indexados. **ACIERTO si al re-medir `pushed_at` sobre las filas de
`agents/top.md` vía `search/repositories`, ≥ 1 fila publicada como viva tiene > 12 meses sin push.**
REFUTADA si ninguna los tiene.

## Reglas de puntuación

- El sobre **no se anota**. El marcador va en `compose/predictions_pasada173_scored.md`, en
  **commit separado y posterior** a la medición.
- Un instrumento **más estrecho que su propia cota** no puntúa (regla de `89-D5`).
- Un barrido de API **sin columna de estado** no puntúa: el error **no vota** (regla de la 172,
  tendencia 44).
- `curl -sI` es **403** en este entorno (17.ª pasada): usar `curl -s -o /dev/null -w '%{http_code}'`.
- `gh api repos/{slug}` es **403**; `gh api search/repositories` **sí** funciona.
- El campo `license` de la API es una **aserción de terceros**, no una concesión: la licencia se
  declara sólo tras **leer el fichero**.
