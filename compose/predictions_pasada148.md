# Sobre sellado — pasada 148 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de datos.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada148.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` ni de `media`. Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **147** (`git log -1` → *«147: marcador - 3
  ACIERTO 2 REFUTADA…»*, 2026-12-31 06:52 UTC).
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*). `make gate` / `make accuse` son de
  `media`; invocarlos aquí sería un control **FABRICADO**.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-' <f> | head -1`).
- los otros seis **APPEND al final**: `## Pasada 148 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 148) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 149`.
- `intel/market.md`: `## Oportunidades por región — pasada 148 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 148 addendum` y seguido de `## Pasada 148 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **321**) y
  **`## Receta P148-{n}` por pasada** (máxima local `P147-3`).
- Ids de esta pasada: cotas **`148-Pn`**, defectos **`148-Dn`**, huecos **`148-Gn`**.
- Instrumentos en **`compose/code/p148-agujas/`**.

### Serie de ruido: `#88`, por continuidad

Cabeza viva **`#87`**, medida con el extractor **con rango** (`ruido #[0-9]+(–#[0-9]+)?`) y contada por
**PRESENCIA**, no por máximo: **presente en 7 de los 8 entregables** (falta sólo en `compose/patterns.md`,
que se queda en `#86`). Esta pasada consume **`#88`**.

🔴 **NO se publica desde el máximo del fichero.** El máximo bajo etiqueta en los dos `trending.md` es
**`#245`** y en `intel/trends.md` **`#207`**: numeración **ABANDONADA** de las pasadas 76–77. Leer el
máximo habría saltado 157 ids. Tampoco desde el campo de flota de `rotation.json`, que sigue diciendo
**`23`**, **64 ids por debajo de `#87`**.
**Convención de `travel` re-confirmada (`139-D1`): ids por PASADA, repetidos en cada fichero que la pasada
toca — no uno por fichero, que es `retail`.**

## Batería de controles de canal, corrida ANTES del sello y declarada aquí

| # | canal | resultado | consecuencia para esta pasada |
|---|---|---|---|
| C1 | `git ls-remote --symref` | `refs/heads/main` | rama de push resuelta, no supuesta |
| C2 | `ls Makefile` | ausente | ningún `make` se invoca |
| C3 | `grep -n '^## 2026-'` | 17 / 16 | los dos `trending.md` PREPEND ahí |
| C4 | extractor de ruido con rango | `#87` en 7/8 | cabeza = `#87` ⇒ consume `#88` |
| C5 | `gh api search/repositories` | **200**, `total_count=326` | **VIVO**: da `default_branch`, `license.spdx_id`, `stargazers_count` |
| C6 | `raw.githubusercontent.com` | POS **200** / NEG **404** | canal de concesión en bytes, con control negativo |
| C7 | `curl` a `www.peru.travel` y `www.chile.travel` | **403 `connect_rejected`** | 🔴 **fuera de la política de red de esta sesión** |
| C8 | `WebFetch` a `www.peru.travel` | **`ENOTFOUND`** | 🔴 **el segundo canal falla igual: no hay sonda posible a un sitio no-GitHub** |

🔴 **C7 + C8 cambian una cota antes de escribirla.** La **nominación 3 de la 147** pedía resolver el
asistente turístico nacional **«por sonda a la plataforma»**. En esta sesión **no existe ese canal**: los
dos clientes HTTP rebotan contra la política de red, no contra el sitio. **Sellar esa cota como sonda
sería sellar un instrumento que no puede correr.** Se re-escribe como `148-P3` sobre el canal que SÍ
existe (`WebSearch`), **con el sustantivo cambiado y subrayado** — que es exactamente la disciplina que
`Patrón 301` dejó escrita tras el desastre de la 143.

## Contaminación declarada del control C5

`C5` corrió con `per_page=3` y por tanto **vio 3 de los ~200 items que `148-P1` va a enumerar**
(`caiofelipe04/Roteiro-de-Viagem` → `MIT`, `C12V/roteiro-viagem` → `MIT`, `ticiacruzcosta/planejador-viagem`
→ `null`). Son **1,5 % de la población** y **los tres ya estaban publicados por la 147**. Se declara en vez
de esconderse: ninguna de las tres lecturas determina la tasa, y la tasa se publicará sobre el total
enumerado, no sobre estas tres.

---

# COTAS SELLADAS

## `148-P1` — la fracción edificable de la población lusófona (nominación 1, 🥇🥇🥇)

**Pregunta:** de la población lusófona entera, ¿qué fracción trae una **concesión** que un estudio pueda
leer?
**Bar:** de ≥ 150 repositorios enumerados de los 326, ¿qué porcentaje sirve un **fichero de concesión
legible en bytes**?

*(Las dos líneas llevan el sustantivo subrayado a propósito: la pregunta dice **concesión**, el bar dice
**fichero de concesión**. No son el mismo sustantivo y por eso el bar NO puede cerrar la pregunta para los
repos cuya concesión viva en otro canal — README, badge, cabecera SPDX. Eso se declara como límite, no se
descubre después.)*

- **Población:** `gh api search/repositories -f q='roteiro de viagem' -f sort=updated`, páginas **1–2**
  (`per_page=100`), deduplicada por `full_name`.
- **Rama:** del campo `default_branch` que la propia API devuelve (`Patrón 320`: cuesta **cero** sondas).
- **Grafías selladas (10):** `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `LICENCE.md`, `COPYING`,
  `COPYING.md`, `LICENSE-MIT`, `license`, `license.md`.
- **Cuenta como concesión** sólo si: `200` **Y** cuerpo ≥ **200 bytes** **Y** contiene un título de familia
  del vocabulario sellado — `MIT`, `Apache`, `BSD`, `GPL`, `AGPL`, `LGPL`, `MPL`, `CC0`, `CC-BY`, `ODbL`,
  `EUPL`, `Unlicense`, `ISC`, `BSL`, `Elastic`, `Proprietary`. **El vocabulario incluye `CC0`/`CC-BY`/
  `EUPL`/`ODbL` por `Patrón 302`**, que la 143 midió ciegos a la capa de datos de esta industria.
- **ACIERTO** si la tasa cae en **[10 %, 20 %]** (el 15 % medido sobre 20 en la 147, ±5 puntos).
  **REFUTADA** fuera.
- **Controles obligatorios, los tres antes de leer el veredicto:** positivo `caiofelipe04/Roteiro-de-Viagem`
  (debe dar concesión), negativo `inventado/no-existe-9999` (debe dar 404 en las 10 grafías), y
  **negativo-con-positivo-al-lado** `ticiacruzcosta/planejador-viagem` (la 147 lo midió sin concesión en 14
  grafías: debe seguir sin ella). 🔑 **`89-D2` de `retail`: una aserción negativa sola no es un control.**
- **RED:** ~1.500 sondas.

## `148-P2` — ¿el sesgo de orden es de `travel` o de la FLOTA? (nominación 2, 🥇🥇🥇)

**Pregunta:** ¿el hallazgo de la 147 —que ordenar por `stars` borra la población iberoamericana y ordenar
por `updated` la devuelve— es propio del portugués o vale para cualquier idioma?
**Bar:** la aguja **castellana** `itinerario de viaje`, enumerada por `updated` y por `stars`, ¿devuelve
poblaciones **en dominio** distintas en los primeros 30?

- **En dominio** se resuelve con un léxico sellado AQUÍ, sobre `full_name` + `description` en minúsculas y
  sin acentos: `viaj`, `viagem`, `travel`, `trip`, `itinerar`, `roteiro`, `turismo`, `tourism`, `vacacion`,
  `ferias`, `holiday`, `hotel`, `vuelo`, `flight`, `destino`, `destination`, `tour`, `excursion`, `crucero`,
  `cruise`, `mochil`, `backpack`.
- **ACIERTO** si `updated` da **≥ 24 de 30** en dominio **Y** la diferencia `updated − stars` es **≥ 10
  puntos de recuento**. **REFUTADA** si cualquiera de las dos falla.
- 🔴 **Si ACIERTA, el sesgo de orden lleva borrando LATAM en las DOCE industrias** y es el hallazgo más
  exportable que esta KB ha producido. **Si REFUTA, el hallazgo de la 147 es del portugués y no se
  exporta** — y eso vale igual, porque hoy se está exportando sin medir.
- **Trampa conocida y declarada antes de mirar:** `tour` captura `tournament` y `detour`; `trip` captura
  `triple` y `stripped`. El léxico se aplica **con frontera por token cuando la aguja tiene ≤ 4 letras**.
- **RED:** 2 consultas.

## `148-P3` — el asistente turístico nacional: ¿patrón o dos casos? (nominación 3, 🥇🥇, CANAL DEGRADADO)

**Pregunta:** ¿cuántas plataformas nacionales de turismo de LATAM **tienen desplegado** un asistente
conversacional?
**Bar:** de 8 países nombrados aquí, ¿para cuántos **se encuentra reportado** un asistente conversacional
oficial en `WebSearch`?

🔴 **Los dos sustantivos son distintos y el sello lo dice antes de medir: la pregunta dice *desplegado*, el
bar dice *reportado*.** `C7`/`C8` dejaron esta KB sin canal de sonda, así que **un cero de este bar NO es
ausencia de asistente, es ausencia de reporte**, y un acierto no prueba despliegue: prueba cobertura de
prensa. Se sella igual porque **un hueco informado es información y el silencio parece cobertura**, pero
**no se le permite cerrar la nominación 3**, que seguirá abierta esperando un canal.

- **Los 8 países, sellados:** México, Brasil, Argentina, Colombia, Chile, Perú, Costa Rica, República
  Dominicana.
- **ACIERTO** si ≥ 4 de 8 traen reporte de asistente conversacional oficial. **REFUTADA** si ≤ 3.
- **RED:** hasta 8 consultas.

## `148-P4` — «conformidad» sin régimen nombrado (nominación 4, 🥇🥇, CERO RED)

**Pregunta:** ¿cuántos artefactos de `compose/patterns.md` prometen conformidad sin decir **de qué
régimen**?
**Bar:** de los bloques `## Patrón NNN` / `## Receta PNNN-n` que contienen una palabra de conformidad
(`conform`, `cumplimiento`, `compliance`, `regulat`, `normativ`, `conforme`), ¿qué fracción **no** nombra
un régimen concreto del vocabulario sellado — `AI Act`, `GDPR`, `RGPD`, `IDD`, `EAA`, `NDC`, `PSD2`,
`DMA`, `DSA`, `CCPA`, `Reglamento (UE)`, `Directiva`, `Ley `, `DGCA`, `EASA`, `FAA`, `CASA`, `TICO`,
`Cadastur`, `CIN`, `Local Law`, `STRA`, `antimonopolio`, `competencia`, `SERNAC`, `Profeco`?
- **ACIERTO** si la fracción sin régimen es **≥ 40 %**. **REFUTADA** si **< 40 %**.
- **Control:** el bloque que la 147 citó explícitamente por nombrar los cuatro regímenes debe salir
  **CON** régimen; si sale sin él, el clasificador está roto y el veredicto no se lee.
- **CERO RED.**

## `148-P5` — el canal obligado, tramo REGIONAL (decimoquinta saturación)

Las **4 consultas regionales** del prompt de ingesta (`AI travel {región} 2026 adoption regulation
players`) devuelven **0 slugs NUEVOS de `github.com`** (nuevos = no presentes ya en los ocho entregables,
medido con `grep -rilF`).
- **ACIERTO** en **0**. **REFUTADA** con **≥ 1**.
- Son **14 saturaciones consecutivas** publicadas. 🔴 **Y la nominación 8 de la 145 sigue sin tocarse, así
  que esta pasada NO declara ningún ordinal nuevo de saturación** hasta que los dos contadores se unifiquen.

## `148-P6` — el canal obligado, tramo GLOBAL

Las **4 consultas globales** del prompt devuelven **≥ 1 repositorio NUEVO** que supere el filtro de esta KB
(existe por `search/repositories`, en dominio, y con **concesión leída en bytes**).
- **ACIERTO** con ≥ 1. **REFUTADA** en 0.
- 🔴 **Obligación sellada:** un repositorio que venga de una consulta global **no se mezcla** con la
  población de `148-P1` para inflar ninguna de las dos cuentas (`147`: *«mezclar las dos fuentes sería
  exactamente el relleno que la obligación sellada prohíbe»*).

---

## Obligaciones de esta pasada (se cumplen aunque las cotas fallen)

1. **Ninguna fila sin URL real, licencia leída y descripción propia.** Cero filas de ejemplo, cero
   cabeceras publicadas como datos.
2. **Toda celda de ausencia lleva su fecha de lectura** (`Receta P142-2`).
3. **Ninguna referencia nueva en forma `fichero:línea`** (`Patrón 319`): slug + contenido.
4. **Las cuatro regiones se escriben las cuatro**, y si una no da nada se dice que no dio nada.
5. **Ninguna cifra se convierte en tasa si el numerador y el denominador son de objetos distintos**
   (`146-D2` / `Patrón 315`).
6. **El bloqueo de rotación se mide, no se narra**: se lee `origin/main` de `gmilano/globant-kb` y se
   publica el valor leído.
