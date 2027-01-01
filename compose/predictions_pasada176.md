# Sobre sellado — pasada 176 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** el `add_repo` y el
`git clone --depth 1` de este repositorio; y sobre `gmilano/globant-kb` (ya en el entorno)
`git fetch origin main`, `git show origin/main:rotation.json`, `git log HEAD..origin/main`,
`git rev-list --count HEAD..origin/main` y `git rev-parse origin/main`.
**Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `curl` a
repos de terceros, cero `gh api` sobre repos de terceros.** Todo lo demás se midió **en local**.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO esta pasada**, no heredadas de `retail`
   (cuyo `last_status` en `rotation.json` las describe **en inglés**, con unidad `pass NN`,
   ids `NN-Fn`/`NN-Rn` e instrumentos en `compose/code/pNN-slug/`): idioma **español**; unidad
   **`pasada NN`**, cerrada en **175** (`ls compose/ | grep -E '^predictions_pasada[0-9]+\.md$'`)
   ⇒ ésta es la **176**. Los dos `trending.md` **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...`;
   medido con `grep -n '^## 20' | head -1`: **línea 17** en `agents/trending.md`, **línea 16** en
   `repos/trending.md`. Los otros seis **APILAN AL FINAL**. `compose/patterns.md` lleva **DOS
   secuencias**: `## Patrón NNN` **GLOBAL**, cerrada en **414** (medido) ⇒ los nuevos arrancan en
   **415**, y `## Receta P176-n` **por pasada**. `intel/market.md` con
   `## Tamaño de mercado — pasada 176 addendum: ...` y
   `## Oportunidades por región — pasada 176 (fecha): ...` con **cuatro `###` regionales
   (North America, EMEA, APAC, LATAM) y SIN `### Global`** (medido: `grep -c '^### Global'` = **0**),
   seguido de `### 🔧 Higiene de esta pasada`. `intel/trends.md` **cierra con**
   `## Nominaciones para la pasada 177`.
   🔴 **`travel` NO tiene `Makefile`:** cualquier `make gate` aquí sería un **control fabricado**.

2. 🔑 **EL SOBRE DE LA 175 PUBLICÓ UNA CONVENCIÓN FALSA Y SE CORRIGE AQUÍ.** Dice, literal:
   *«Ids `NN-Gn`, `NN-Dn`, `NN-Pn` — medido: **sólo G, D y P existen en esta KB**, no hay `F` ni
   `R`»*. **Es falso en dos puntos.** Barriendo `\b1[0-9][0-9]-[A-Z][0-9]+\b` sobre todo el
   corpus: **`D` 2.493, `P` 2.902, `G` 454, `M` 395, `R` 10**. Existen **`123-M1`, `112-M1`,
   `125-M2`, `100-M3`…** (filas de MEDICIÓN en tablas de instrumento) y **`127-R4`** (una REGLA
   ascendida a condición de publicación). **La causa es medible: la 175 barrió la ventana
   `17[0-9]-` y publicó el resultado como propiedad de LA KB ENTERA.** Una convención medida
   sobre las seis pasadas más recientes no es una convención de 176 pasadas. ⇒ `176-D1`,
   registrado antes de sellar. **Las familias operativas de una pasada siguen siendo G/D/P**;
   `M` y `R` son de tabla y de regla, y ésa es la distinción que la 175 borró al negarlas.

3. **LA SERIE DE RUIDO: la cabeza de la línea VIVA es `#334`** y esta pasada consume
   **`#335`–`#342`**, uno por fichero de contenido en orden de fichero. El campo `travel` de
   `rotation.json` lee **23** — **311 ids POR DEBAJO** de la cabeza viva; leerlo solo habría
   re-emitido 311 ids en uso (gaming 322 abajo, enterprise 30 arriba, media 568 abajo, retail
   281 abajo ⇒ **sexta industria-ocasión con la misma trampa**).
   🔑 **Y la fórmula que `retail` dejó escrita — «publicar desde `max(noise_series_next, máximo
   local) + 1`» — da `#516` aquí y es INCORRECTA**, porque `noise_series_next` **= 515 lo
   escribió `retail` con SU serie**. Lo resuelve el propio campo `noise_series_semantics`
   (*«PER-INDUSTRY, no global … cada industria continúa desde su propia entrada»*, con el caso
   `enterprise` p68 ya documentado: el campo estaba ARRIBA y usarlo habría saltado 30 ids).
   ⇒ **Regla correcta: `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`**,
   y `noise_series_next` **no entra en el `max` cuando lo escribió otra industria.** ⇒ `176-D2`.
   **Y el máximo LITERAL del corpus no es la cabeza viva:** `#632`–`#646` es la **excursión de
   las pasadas 74–75 repudiada por la 76** (`agents/trending.md:5218`,
   `compose/predictions_pasada170.md:45`). Se publica desde **`max(23, 334) + 1 = #335`**.

4. **EL RESIDUO DE FLECHAS NO SON 24 PARES, SON 12, Y LA MAYORÍA NO SON PARES.** La nominación 3
   pide *«auditar los 24 restantes»*. Medido: `pares_auditables.tsv` tiene **29** filas, `canal4.tsv`
   auditó **17**, ⇒ **quedan 12**, no 24. **Y de las 12, a ojo, 10 tienen a la DERECHA algo que no
   es un repositorio**: rutas de fichero (`input/fsh`, `input/images`, `data/license.txt`,
   `main/LICENSE`, `main/LICENSE.md`, `js/rules.js`, `test/data`, `repos/foundations.md`), **dos
   ramas `claude/…`** (`claude/skip-permissions-check-srnws`, `claude/ecstatic-heisenberg-c1auf3`)
   y **un slug truncado con elipsis** (`travelswitch/amadeus-fare-rules-...`). **`owner/repo` y
   `dir/fichero` son LA MISMA FORMA** — la familia `87-D1`/`89-D7` de esta flota. **Esto está
   medido y NO se puntúa**; lo que se sella abajo es lo que la red dirá de ellas.

## Las seis cotas de esta pasada

**`176-P1` — OCUPACIÓN DE LA SERIE `### N.` DE `intel/trends.md` (nominación 1).**
Se publicará la tabla de ocupación completa y se tomará **UNA decisión explícita** (renumerar o
declarar los ids no-únicos y dejar de tratarlos como clave). **Porque una cota que no puede
fallar no mide nada** (lección `89-P1` de `retail`: un bar cumplido al doble que explicó cero),
la cota lleva **parte falsable**: **ACIERTO si (a) se publica la tabla, (b) se toma la decisión,
y (c) los ids `### N.` DISTINTOS con más de una aparición son ≥ 50 y la multiplicidad máxima
es ≥ 3.** **REFUTADA si los duplicados distintos son < 50 o ningún id aparece 3+ veces.**
🔴 No renumerar en silencio: son ~68 ids citados desde otros ficheros. Cero red.

**`176-P2` — EXCLUIR LOS BLOQUES CERCADOS DE LA POBLACIÓN (nominación 4).**
**ACIERTO si, excluyendo las líneas dentro de ` ``` `, los 3 marcadores (`acme/repo`,
`owner/repo`, `aisstream/example`) caen a 0 Y los slugs LEGÍTIMOS perdidos por el camino son
≤ 15 y se publican nombrados.** **REFUTADA si sobrevive algún marcador, o si se pierden > 15
slugs legítimos.** Cero red.

**`176-P3` — EL RESIDUO DE FLECHAS ES UN PROBLEMA DE PERTENENCIA, NO DE AUDITORÍA.**
Sobre las **12** filas restantes: **ACIERTO si las que la red confirma como relación REAL
repositorio→repositorio son ≤ 2**, con `search/repositories` + `ls-remote` en los dos extremos y
control de forma. **REFUTADA si ≥ 3 resuelven como par real de repositorios** (y existe el riesgo
cierto de que `test/data`, `input/fsh` o `js/rules.js` SEAN repositorios: la forma no decide).

**`176-P4` — CERRAR `175-P2` CON n = 204 SORTEADOS (nominación 2).**
Mínimo calculado **195 útiles**, tasa de resolución medida **96 %**. **Semilla sellada:
`random.seed(176204)` de Python sobre la población ORDENADA (`sort -u`) y ya LIMPIA por
`176-P2`** — ese orden es el que hace reproducible el sorteo. **`p` esperada sellada: 24,5 %.**
**ACIERTO si la semiamplitud de Wilson 95 % queda < 6 pp Y se dice si el 26,9 % entra o no.**
**REFUTADA si la semiamplitud ≥ 6 pp** (la 175 la perdió por **0,0426 pp que no se redondean**).

**`176-P5` — LATAM CON INSTRUMENTO NOMBRADO Y FECHADO (nominación 6).**
Consultas **nacionales**, no regionales: `PL 2338/2023` (Brasil), México, Chile. **ACIERTO si
LATAM queda con instrumento nombrado y fechado, o si se declara con fuente de 2027 que sigue sin
haberlo.** **REFUTADA si la pasada termina sin una cosa ni la otra** — es decir, si vuelve a
quedar en «pendiente» sin fuente nueva.

**`176-P6` — QUINTA SATURACIÓN DEL CANAL GLOBAL.**
Las 4 consultas globales obligadas se corren igual. **Predicción: 0 filas PUBLICABLES nuevas**
(ya en el censo, o sin concesión legible). **REFUTADA si ≥ 1 repositorio de travel nuevo supera
existencia + concesión LEÍDA DEL FICHERO.** 📌 Y si aparece algo verificado pero **ajeno a
travel**, **no se escribe en `agents/top.md`**: rellenar con una licencia verificada sigue siendo
rellenar (lección `89-P5` de `retail`).

## Controles, fijados antes de medir

- **Todo control NEGATIVO va acompañado de uno POSITIVO que debe pasar en la misma corrida**
  (lección `89-D2`: tres aserciones negativas pasaron porque el instrumento no leyó fichero
  alguno). Para `176-P2`: un fixture con un slug legítimo FUERA de bloque (debe sobrevivir) junto
  al marcador DENTRO de bloque (debe caer).
- **Control de FORMA obligatorio en todo lo que venga de `gh api`**: sólo un `owner/repo` con el
  regex completo cuenta como respuesta, sólo un ISO-8601 `Z` cuenta como `pushed_at`
  (`174-D4`/`175-D3`: un objeto de error de `jq` contado como acierto).
- **`grep -c` imprime `0` y sale 1**: nada de `$(grep -c … || echo 0)` (`89-D1` ⇒ `"00"`).
- **`curl -sI` es 403 en este entorno** (17.ª pasada): usar
  `curl -s -o /dev/null -w '%{http_code}'`.
- **El campo `license` de la API de GitHub es una ASERCIÓN DE TERCERO**: toda concesión que se
  publique se lee del **fichero**, en varias grafías y en las dos ramas.
- Instrumentos en `compose/code/p176-ocupacion/`, `p176-poblacion/`, `p176-flechas/`,
  `p176-caducidad/`.

## Lo que esta pasada NO toma, dicho por adelantado

- **Nominación 5** (auditar ≥ 50 huecos declarados de ~1.058): seis cotas con sus controles es lo
  que cabe en una sesión, y la 175 dejó escrito exactamente eso al no tomarla ella.
- **Nominación 7**: no se re-nomina el canal regional (21.ª saturación) ni re-sondar grafías.
  Las consultas regionales **se corren igual** porque son obligadas, y su resultado se escribe
  aunque sea vacío: **un hueco informado es información; el silencio se parece demasiado a la
  cobertura.**
- **Nominación 8** (licencia de `gmilano/travel-kb`) y **nominación 9** (la rotación): no
  resolubles desde aquí, se re-declaran con la medida al día.
