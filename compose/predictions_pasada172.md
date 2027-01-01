# Sobre sellado — pasada 172 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo` y el
`git clone` (completo, no `--depth 1`) de este repositorio; y sobre `gmilano/globant-kb` (que ya
estaba en el entorno) `git ls-remote --heads origin`, `git ls-remote origin refs/heads/main`,
`git fetch origin main`, `git show origin/main:rotation.json` y `git rev-parse origin/main`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repos de terceros, cero `gh api`.** Todo lo demás se midió **en local** sobre el clon.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada y no heredadas de `retail`
   ni copiadas de la prosa del sobre de la 171:** idioma **español**; unidad **`pasada NN`**,
   cerrada en **171** ⇒ ésta es la **172**. Los dos `trending.md` **ANTEPONEN**
   `## YYYY-MM-DD — pasada NN: ...`; medido con `grep -n '^## ' | head -1`: **línea 17** en
   `agents/trending.md`, **línea 16** en `repos/trending.md`. Los otros seis **APILAN AL FINAL**
   como `## Añadido YYYY-MM-DD (pasada NN) — titular`. `compose/patterns.md` como
   `## Receta P172-n` (**numeración por pasada, no global** — la 171 cerró en `P171-5`);
   `intel/trends.md` continúa la numeración `###` **desde la 39** (la 171 cerró en la **38**, con
   la corrección en caliente) y **cierra con** `## Nominaciones para la pasada 173`;
   `intel/market.md` con `## Tamaño de mercado — pasada 172 addendum: ...` y
   `## Oportunidades por región — pasada 172 (fecha): ...` con **cuatro `###` regionales
   (North America, EMEA, APAC, LATAM) y SIN `### Global`** (verificado: `grep -c '^### Global'`
   = **0**), seguido de `### 🔧 Higiene de esta pasada`. Ids **`NN-Gn`, `NN-Dn`, `NN-Pn`**.
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. **LA SERIE DE RUIDO: la cabeza real leída en los ficheros es `#302`** (barrido **insensible a
   mayúsculas**, la lección que compró la 170). El campo `noise_series_by_industry.travel` lee
   **`23`** ⇒ **279 ids POR DEBAJO**, novena caída en la misma trampa.
   ⇒ **Esta pasada publica `#303`–`#310`**, uno por fichero de contenido, en orden de fichero.

3. 🔴🔴 **`171-D7` REPRODUCIDO EN UNA SESIÓN NUEVA, ANTES DE SELLAR — y no fue un accidente de
   aquel clon.** Medido hoy sobre `gmilano/globant-kb`:

   ```
   git ls-remote origin refs/heads/main  → 8f251eb…   ← main REAL
   git rev-parse origin/main             → 3c12ca5…   ← CACHÉ, 3 commits rancia
   ```

   **El clon de sesión vuelve a nacer con la misma caché rancia de hace una pasada.** ⇒ La regla
   de la 171 (*«para afirmar algo sobre una rama remota, `git ls-remote`»*) no es una anécdota de
   un clon roto: es una **propiedad del entorno**, y se confirma en el primer intento.
   **La 171 tenía razón al final y las pasadas 167–170 tenían razón desde el principio: `main` es
   `8f251eb`.** Se declara aquí y **NO se puntúa como predicción.**

4. **LA ROTACIÓN SIGUE ATASCADA, medida hoy y no heredada:** `rotation.json` en `main` dice
   `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}` ⇒ `travel` por
   **17.ª vez consecutiva**; **3.428 de 3.430** cabezas remotas son `claude/ecstatic-mccarthy-*`
   (las otras dos son `main` y `master`); **11 industrias sin una sola actualización.**
   Declarado, no puntuado. **Decisión del dueño** (`172-G1`).

## Predicciones de la pasada 172

### `172-P1` — 🥇🥇🥇 Parsear la expresión SPDX, no compararla como cadena (nominación 1)
Separar cada concesión **declarada** por `AND` / `OR` / `WITH` y por el sufijo `-only` /
`-or-later`, y comparar con la concesión **publicada** en la fila de esta KB.
**Disparo = la publicada es MÁS ANCHA que la declarada** (p. ej. publicar `Apache-2.0` de un árbol
que envía `LICENSE-BUSL`, o publicar el disyunto permisivo de un `AND` que lo estrecha).
**ACIERTO si ≥ 3 filas publicadas resultan más anchas que su declaración.**
**REFUTADA si < 3.** Empezar por las cuatro ya nombradas por la 171:
`sensepraxis/fangmanle-ai-native-pms`, `Matdata-eu/slides-telematics-xsd-source-issues`,
`rustledger/rustledger`, `yenbuilds/flightfabric-desktop`.
🔴 **`LicenseRef-` es el marcador de que hay una concesión NO estándar en el árbol: bandera,
nunca ruido.** 🔴 **Más ancha en la dirección permisiva es el único disparo que cuenta**; publicar
algo MÁS ESTRECHO que la declaración es conservador y **no suma al numerador**.

### `172-P2` — 🥇🥇 Arreglar las celdas, no escribir otra nota (nominación 2 / `171-D2`)
Las tres celdas nombradas por la 171:
`agents/top.md` y `repos/foundations.md` con `**2025-04-02**` de
`IfcOpenShell/voxelization_toolkit`, y la fila `sensepraxis/fangmanle-ai-native-pms` de
`repos/foundations.md` que dice `✅ Apache-2.0`.
**ACIERTO si las tres quedan marcadas EN LA CELDA, con fecha de re-medición al lado, y un `grep`
lo verifica sobre el fichero ya escrito.** **REFUTADA si alguna sigue sin marca en la celda.**
🔴 **Prohibido resolver esto escribiendo otra sección de prosa: ése es exactamente el fallo que la
nominación denuncia.** 🔴 **Se MARCA, no se borra** (regla de la 170).

### `172-P3` — 🥇 El umbral de posición necesita un suelo relativo (nominación 3 / `171-G2`)
**Umbral nuevo, sellado AQUÍ y antes de mirar: `min(400 B, 15 % de la longitud del documento)`.**
Población: **filas 401–600** de `compose/code/p170-cabecera/filas_all.txt` (1.090 filas; la 170 usó
1–200 y la 171 usó 201–400, así que 401–600 es una rebanada **disjunta de las dos**, y se
verificará con `comm -12`). Disparo = primer término de salud a `offset < min(400, 0,15·len)`.
**ACIERTO si la precisión se mantiene ≥ 80 % sobre ≥ 3 disparos nuevos Y ningún disparo proviene de
un documento más corto que su propia ventana.**
**REFUTADA si la precisión cae por debajo del 80 % con ≥ 3 disparos, o si hay < 3 disparos.**
🔴 **Prohibido ajustar el umbral después de ver los resultados.** La clase se construye **ciega**
(columna de clase a `?`) y se resuelve después.

### `172-P4` — 🔴 Consultar por PAÍS también en EMEA y LATAM (nominación 4)
Funcionó **5 de 5** en APAC en la 171. EMEA: Reino Unido, Alemania, Francia, España, Emiratos.
LATAM: Brasil, México, Chile, Colombia. Una consulta por país.
**ACIERTO si ≥ 3 países de EMEA y ≥ 2 de LATAM devuelven un instrumento regulatorio NOMBRADO Y
FECHADO que la consulta regional no dio.** **REFUTADA si cualquiera de las dos mitades no llega.**
🔴 **«Nombrado y fechado» = nombre propio del instrumento + fecha de adopción o de entrada en
vigor.** Un artículo que dice «la UE regulará la IA» no cuenta.

### `172-P5` — 🔴 Clasificar las causas del `422` (nominación 5 / `171-G3`)
**ACIERTO si se nombran ≥ 2 causas distintas del `422` de `search/repositories`, con ≥ 2
repositorios cada una.** **REFUTADA si una sola causa explica todo, o si alguna clase se queda con
un solo repositorio.** Probado ya por la 171: renombre (HEAD idéntico en `craveup-oss/openregulars`
≡ `opensource-loyalty`) **y otra cosa** (`ropensci/citesdb`: mismo slug, existe, `raw` 200,
`ls-remote` responde). 🔴 **`ls-remote` sobre un slug inexistente PIDE USUARIO en vez de dar 404
(`171-D6`): eso es una errata de slug, no un corte de entorno.**

### `172-P6` — Las ocho consultas obligatorias como CONFIRMACIÓN, no como descubrimiento
La nominación 6 de la 171 las retira como canal de descubrimiento (regional saturado desde la 168;
global saturado al 95 % en la 171) y las mantiene como **confirmación obligatoria**. Se ejecutan
las 8 y se contrasta cada slug contra `compose/code/p171-descubre/censo_total.txt` (2.157 slugs).
**ACIERTO si ≥ 90 % de los candidatos con slug ya están en el censo** (la saturación se sostiene).
**REFUTADA si < 90 %** — es decir, si el canal vuelve a descubrir, que sería la noticia.
🔴 **Padding con una licencia verificada sigue siendo padding:** un repo que no sea `travel`
**no se escribe**, aunque la consulta lo haya devuelto.
