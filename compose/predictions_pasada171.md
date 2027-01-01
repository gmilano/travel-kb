# Sobre sellado — pasada 171 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo` y el
`git clone --depth 1` de este repositorio; y sobre `gmilano/globant-kb` (que ya estaba en el
entorno) `git ls-remote --heads origin`, `git show origin/main:rotation.json` y `git rev-parse`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repos de terceros, cero `gh api`.** Todo lo demás se midió **en local** sobre el clon.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada y no heredadas de `retail`:**
   idioma **español**; unidad **`pasada NN`**, cerrada en **170** ⇒ ésta es la **171**.
   Los dos `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...` — medido de nuevo con
   `grep -n '^## ' | head -1`: **línea 17** en `agents/trending.md`, **línea 16** en
   `repos/trending.md`. Los otros seis **APILAN AL FINAL**. `compose/patterns.md` como
   `## Receta P171-n` (**numeración por pasada, no global** — la 170 cerró en `P170-4`);
   `intel/trends.md` continúa la numeración `###` **desde la 30** (la 170 cerró en la 29) y
   **cierra con** `## Nominaciones para la pasada 172`; `intel/market.md` con
   `## Tamaño de mercado — pasada 171 addendum: ...` y `## Oportunidades por región — pasada 171
   (fecha): ...` con **cuatro `###` regionales y SIN `### Global`**, seguido de
   `### 🔧 Higiene de esta pasada`. Ids **`NN-Gn`, `NN-Dn`, `NN-Pn`**.
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza real leída en los ficheros es `#294`** (barrido **insensible a
   mayúsculas**, que es la lección que la 170 compró: en minúscula el máximo sale `#29` y habría
   reiniciado la serie 265 ids por debajo). El campo `noise_series_by_industry.travel` lee **`23`**
   ⇒ **271 ids POR DEBAJO**, octava caída en la misma trampa.
   ⇒ **Esta pasada publica `#295`–`#302`**, uno por fichero de contenido, en orden de fichero.

3. 🔴🔴 **EL DIAGNÓSTICO DE ROTACIÓN DE LAS PASADAS 167–170 ESTÁ CONTRA LA REFERENCIA EQUIVOCADA,
   y se midió ANTES de sellar.** La nominación 8 de la 170 afirma *«`main` de `gmilano/globant-kb`
   sigue en `8f251eb` — el mismo hash que midieron la 167, la 168 y la 169»*. **Medido hoy:
   `origin/main` es `3c12ca5` y `8f251eb` es la cabeza de la RAMA de ingesta
   `claude/ecstatic-mccarthy-rnuyc1`, tres commits POR DELANTE de `main`** (`8f251eb` → `c207cd9`
   → `34880ce` → `3c12ca5`). 🔑 **Cuatro pasadas leyeron `git rev-parse HEAD` —que en este entorno
   devuelve la rama de sesión— y lo publicaron como «el hash de `main`».** El hecho de fondo
   (la rotación atascada) **es cierto y se confirma por `rotation.json` en `main`:
   `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}`, con 3.427 cabezas
   `claude/ecstatic-mccarthy-*` de 3.429**. Pero **la evidencia que se citaba no era la evidencia
   que se creía citar**, y eso cambia el arreglo: `main` está detrás **incluso de los commits de
   investigación** de la otra rutina. Esto se declara aquí y **NO se puntúa como predicción.**

## Predicciones de la pasada 171

### `171-P1` — 🥇🥇🥇 El umbral de POSICIÓN contra un corpus que no lo parió (nominación 1)
Reutilizar `compose/code/p170-sujeto/posicion170.sh` **SIN TOCAR EL UMBRAL DE 400 B** sobre las
**filas 201–400** de `compose/code/p170-cabecera/filas_all.txt` (1.090 filas; la 170 sólo usó las
200 primeras, así que 201–400 es una rebanada nueva). Disparo = primer término de salud a
`offset < 400 B`. **ACIERTO si la precisión se mantiene ≥ 80 % sobre ≥ 3 disparos nuevos.**
🔴 **Prohibido ajustar los 400 B después de ver los resultados.** `ilyankou/passport-index-dataset`
**no cuenta** para el denominador nuevo (además está en las filas 1–200).
**REFUTADA si la precisión cae por debajo del 80 % con ≥ 3 disparos, o si hay < 3 disparos.**

### `171-P2` — 🥇🥇 Las fechas absolutas de «último push» se pudren en silencio (nominación 2)
Barrer las filas de la KB con columna «último push» **con fecha absoluta**, re-medir `pushed_at`
por `gh api search/repositories`. **Comparador con tolerancia de ≥ 3 meses** (sin ella se
reproduce `170-D2`: 4 falsos positivos de 5 por división entera contra prosa que redondea).
**ACIERTO si ≥ 3 filas llevan más de 6 meses de retraso.** **Marcar, no borrar**, con fecha de
re-medición al lado.

### `171-P3` — 🥇 El canal de MANIFIESTO (nominación 3)
Barrer el censo por `package.json` / `pyproject.toml` / `Cargo.toml` / `composer.json`.
**ACIERTO si ≥ 2 filas publicadas contradicen a su manifiesto.** 🔴 **Un campo de manifiesto es una
DECLARACIÓN, no un texto de concesión** — misma clase que el badge del README. Se publica como
«declarado en el manifiesto», **nunca** como «concesión leída».

### `171-P4` — 🔴 Las ocho consultas obligatorias también en español y portugués (nominación 4)
**ACIERTO si ≥ 2 regiones devuelven material específico del vertical que la consulta en inglés no
devolvió.**

### `171-P5` — 🔴 Una consulta de regulación POR PAÍS en APAC (nominación 5)
China, Japón, Singapur, Australia e India, una consulta cada uno. **ACIERTO si ≥ 2 países
devuelven un instrumento regulatorio NOMBRADO Y FECHADO.** North America se mide aparte: allí ya
se midió dos pasadas seguidas que **no hay**, y eso puede ser el dato y no el hueco.

### `171-P6` — El canal GLOBAL de descubrimiento, que la 170 midió vivo
Las 4 consultas globales obligatorias. **ACIERTO si ≥ 2 repositorios NUEVOS (no presentes en
`censo_total.txt`) se publican con concesión permisiva LEÍDA DEL FICHERO.** **REFUTADA si < 2.**
🔴 **Padding con una licencia verificada sigue siendo padding:** un repo que no sea travel **no se
escribe**, aunque la consulta lo haya devuelto (lección de `retail` `89-P5` y de `OrcaReplay` en
la 170).
