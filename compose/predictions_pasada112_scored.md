# Marcador — pasada 112 (`travel`)

**Puntuado DESPUÉS del commit de contenido `64b55f6` y en commit propio, como las 111 anteriores.**
El sobre es `compose/predictions_pasada112.md`, sellado en `62b05e6` **antes de la primera búsqueda web, de la
primera llamada a la API de GitHub, del primer byte de `raw.githubusercontent.com` y del `add_repo`**.
✅ **El sello NO se anotó** (verificable con `git diff 62b05e6 -- compose/predictions_pasada112.md` = vacío).

## Marcador — 10 mitades PUNTUABLES y 4 DECLARADAS NO PUNTUABLES por la obligación que esta pasada estrena

| id | Predicción (forma sellada) | Medido | Veredicto |
|---|---|---|---|
| `112-P1a` | con la poda, admisiones sobre las 420 **≤ 120** | **114** (de 242); recuperación **38 → 38** | ✅ ACIERTO |
| `112-P1c` | la poda pierde **< 10 %** de lo que `capa_de()` admite en `foundations.md` | **7 de 220 = 3,18 %** | ✅ **ACIERTO, y la prosa vale más que la cifra** |
| `112-P2a` | FN sobre los 38 positivos de `mrz`+`visa` **< 0,20** | **0,2895** (11 de 38) | 🔴 **REFUTADA** |
| `112-P2b` | FP sobre los 22 negativos **≤ 4** | **1** (base `capa_de()` = **11**) | ✅ ACIERTO |
| `112-P2c` | 🥇 **(ob. 138) en una aguja TERCERA del mismo estrato, el FN NO se degrada: ≤ 0,20** | **1,0000** en la única aguja LIMPIA (`pkpass`) | 🔴 **REFUTADA, y es el dato** |
| `112-P3a` | **≤ 2 de 8** términos-palabra con precisión < 10 % | **8 de 8**, todas en **0,0 %** | 🔴 **REFUTADA** |
| `112-P3b` | alguna capa contiene a la vez ≥ 50 % y < 10 % | `documento`: `mrz` **96,3 %** y `credential` **0,0 %** | ✅ ACIERTO |
| `112-P3c` | **≥ 1 de 8** aporta un repositorio de dominio NUEVO | **0 de 8** | 🔴 **REFUTADA** |
| `112-P4a` | **≥ 50 %** de los 373 denominadores se fechan con `git log -S` | **373 de 373 (100 %)** … **49 (13,1 %) inequívocos** | ⚠️ **ACIERTO HUECO** |
| `112-P5c` | hechos de mercado publicables en las CUATRO regiones | **4 de 4** | ✅ ACIERTO (declarado barato al sellar) |
| `112-P6` | publicar **#52** desde el ARTEFACTO, no desde el campo | **#52**; campo `travel` = 23 | ✅ ACIERTO |
| — | — | — | — |
| `112-P1b` | 5 controles y `DOMINIO_sí` = 9 se mantienen | **5/5 y 9 → 9** | ⬜ **NO PUNTUABLE (ob. 139)**, replicado |
| `112-P4b` | el puntero regional tiene desfase 0 | 🔴 **`0 · 0 · 0 · 0 · 6`** | ⬜ **NO PUNTUABLE — y REFUTA** |
| `112-P5a` | 4 consultas regionales: 0 repositorios | **0** (13.ª consecutiva) | ⬜ **NO PUNTUABLE (margen 0)** |
| `112-P5b` | 4 globales: 0 repositorios NUEVOS | **0** de 6 candidatos vivos | ⬜ **NO PUNTUABLE (margen 0)** |

**6 ACIERTO (uno hueco) · 4 REFUTADAS · 1 acierto de procedimiento (`P6`) · 4 comprobaciones no puntuables.**
🔑 **Y la medida de la pasada no es el 6-de-10: es que de las CUATRO mitades que esta pasada renunció a
cobrarse, UNA produjo el hallazgo** (`112-P4b`). La obligación 139 se estrenó para dejar de cobrar aciertos
vacíos y **lo primero que hizo fue encontrar algo en el sitio donde doce pasadas no habían mirado.**

## 🥇🥇🥇 Las cuatro refutaciones, que es donde está el valor

1. **`112-P3a` — la hipótesis de la longitud muere en la dirección CONTRARIA.** Se predijo que los
   términos-palabra se portarían **mejor** que las siglas (≤ 2 de 8 malos contra 8 de 14). Resultado: **8 de 8
   en 0,0 %, peores que las siglas**, con `mrz` (96,3 %) y `visa` (57,1 %) como únicos términos que pagan.
   ⇒ `Patrón 180`: **no es el largo, es que el nombre de una FUNCIÓN lo posee el software general y el nombre
   del OBJETO sólo existe en este vertical.**
2. **`112-P2c` — mi propia hipótesis muerta, y dos de tres validaciones contaminadas por mi propio sobre.**
   Proponía partir `Patrón 171` diciendo que una receta sí generaliza *dentro* de su estrato. Sobre la única
   aguja tercera limpia (`pkpass`): **FN 1,0000**. 🔴 **`bcbp` (0,0952) y `emrtd` (0,1538) parecían
   confirmarla y están contaminadas: sellé sus nombres DENTRO de la receta.** ⇒ `Patrón 171` **reforzado**, y
   la receta queda descrita con precisión: **es un ÍNDICE, no un clasificador.**
3. **`112-P2a` — la cota se incumple por un término que decidí no sellar.** FN 0,2895 contra la cota 0,20:
   **10 de los 11 fallos son repositorios de `visa`**, término que está en la capa `documento` y que **no
   incluí en los 6**. El 11.º es `konstantint/PassportEye` y su causa es otra (`112-D2`: el plural).
   📌 **Contrafactual, declarado como tal y NO cobrado: con `visa` dentro, el FN habría sido 1 de 38.**
4. **`112-P4b` — el puntero regional se refuta a la treceava medida, y no por deriva del corpus.** Ver
   `112-M1`. **La racha honesta es 12, no 13.**

## 🥇🥇 `112-M1` — Lo que NO se selló y resultó ser el hallazgo de procedimiento

La 111 publicó `puntero_112` con la quinta frontera en **17619** y escribió, **dentro de `intel/market.md`**,
que *«los valores de arriba son post-append»* y que *«esta pasada lo COMPRUEBA en vez de advertirlo»*.
Medido sobre el fichero tal como quedó commiteado en `bcfe15f`: **17625**. Desfase **`0·0·0·0·6`**, y
🔑 **las seis líneas que faltan son el párrafo que anuncia la comprobación.** El texto que afirma que el
número es post-append **es exactamente lo que lo volvió pre-append.**

✅ **Arreglo aplicado, no prometido:** el puntero se appendea como **marcador de una sola línea** → se mide el
fichero releído → se **sustituye** el marcador por las cifras sin cambiar el recuento de líneas → se **vuelve a
medir** y se asevera la igualdad. **El número publicado es post-append por construcción, no por afirmación.**

## Siete defectos, los siete míos, y los DOS últimos los cerró la puerta

- **`112-D1`** la 111 publicó **el mismo denominador dos veces desde dos caminos de código** (243 contra 242).
  Re-derivado: **242 filas · 241 slugs distintos · 1 duplicado** (`friendlyarm/h3_lichee`), y la fila de más es
  `trilomix/GDS3D`, que el camino flojo admite y `capa_de()` rechaza (la frontera corta en `gds3d`).
  **Tres números para un denominador.**
- **`112-D2`** 🥇 **la frontera de palabra de `102-D1` también mata el PLURAL**: `passport` no casa
  `passports`. **13 de 420 y 6 de 897** filas casan **sólo en plural**, entre ellas
  `jllarraz/AndroidPassportReader`. 🔴 **Todos los controles del clasificador son en singular: el agujero es
  invisible por construcción.**
- **`112-D3`** el lector de concesiones **para en el primer fichero que da 200** y publica **media
  disyunción**; cuál mitad sale depende del **orden de la lista**. ⇒ `Patrón 182`.
- **`112-D4`** 🥇 **mi propio sobre contaminó 2 de 3 agujas terceras.** La obligación 138 exige que la aguja
  sea **otra**; **no exige que su NOMBRE no esté en la receta.** Sin la comprobación escrita en código se
  habría publicado *«FN 0,0952: la receta generaliza dentro del estrato»*, que es falso.
- **`112-D5`** 🥇 **`112-P4a` acertó con un criterio que casi no podía fallar**: `git log -S` sobre un numeral
  desnudo devuelve algo en casi cualquier fichero. **373/373 contra una cota del 50 %, y sólo 49 (13,1 %)
  inequívocos.** 🔑 **La obligación 139 NO basta: el margen era enorme y el OPERADOR seguía sin poder devolver
  el valor que falsa.** ⇒ nominación de **obligación 140**.
- **`112-D6`** 🥇 **el instrumento de la serie de ruido leyó SU PROPIA PUBLICACIÓN.** Corrido después del
  contenido, el máximo local que lee ya incluye el `#52` recién publicado, así que propuso `#53`. **La puerta
  lo cerró**; habría quemado un id y dejado un hueco permanente. Familia de `111-D1`.
- **`112-D7`** escribí la referencia cruzada del id **en negrita** —la forma reservada a la publicación— **en
  el mismo párrafo que declaraba que no lo era**; `111-D6a` otra vez. 🔑 **Y al redactar el defecto, citar la
  forma prohibida la REPRODUJO y volvió a cerrar el commit: una puerta que valida por `grep` no distingue una
  mención de un uso.** **Toda puerta de texto tiene ese punto ciego y aparece justo al documentarla.**

## Lo que se publicó, con su verificación

**26 filas nuevas** en `repos/foundations.md` y `verticals/solutions.md` (las tres capas del documento que
viaja: `BCBP`, `eMRTD`, `.pkpass`), **todas con la concesión LEÍDA DEL FICHERO** — 22 nombres × 2 ramas =
**44 rutas por repo, 436 rutas gastadas en 40 repositorios**:
**17 MIT · 5 Apache-2.0 · 4 GPL-3.0 · 1 AGPL-3.0 · 1 MPL-2.0 · 1 EUPL-1.2 (la primera de la KB) · 2 sin
concesión en 44 rutas.**
🔴 **Los copyleft y los dos sin concesión se publican FUERA de toda tabla usable, con el motivo escrito**,
incluido `ICAO-TRIP-ISO-WG3/39794-5-AP` — el perfil de aplicación de la ISO/IEC 39794-5 del grupo de trabajo
**de la propia OACI**, sin conceder nada (`Patrón 173`).
📌 **Dos trampas de nombre de fichero cobradas otra vez** (`111-D9`): `ThatDesert/bcbp` ships **`LICENCE`** y
`pablo-s/passes` ships **`COPYING`**.
📌 **El campo `license` de la API coincidió con el fichero en 39 de 40 filas**; el desacuerdo (`MIT` contra
`Apache-2.0`) **no era un error de ninguno de los dos: era la firma de la doble concesión** (`Patrón 182`).
📌 **+823 líneas y CERO borrados** en los ocho ficheros de contenido (`git diff --numstat`, re-medido **tras el
último arreglo**, que es lo que `111-D8` dejó escrito y esta pasada sí cumplió).

## Límites de fuente de esta pasada

**FUNCIONA:** `gh api search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`) ·
`raw.githubusercontent.com` (200) · `WebSearch` (las 8 consultas obligadas) · `git log -S` sobre 168 commits
de historia local (**el clon llegó COMPLETO esta vez: no hizo falta `git fetch --depth`**).
🔴 **NO FUNCIONA:** `gh api repos/{slug}` (403) · `curl -sI` (403, **21.ª pasada**) ·
**`*.europa.eu` (9.ª pasada)** · `camara.leg.br` y `senado.leg.br` · 🔴 **NUEVO: `www.phocuswright.com` NO
RESUELVE** (`getaddrinfo ENOTFOUND`), y es la fuente de **cuatro** de las nueve cifras de adopción de
`intel/market.md`: todas quedan como **secundarias declaradas** (obligación 82).
🔴 **`repo:<slug>` devuelve HTTP 422 también para repositorios QUE EXISTEN** (`110-D7`, con testigo positivo
esta vez): `yealexchen/flyai` da **422 en la API y 200 en `raw`**. **Un 422 no es una ausencia, y esta pasada
lo demuestra en vez de recordarlo.** De los 4 candidatos con 422, `OpenTravelAI/OTAIP` y `otaip/otaip`
—la «Open Travel AI Platform de 70 agentes Apache-2.0» que anunciaba un artículo de dev.to— dan **404 en
`raw` en las dos ramas**: **no se afirma que no exista; se declara no hallada en 2 grafías y el artículo no da
URL.**

## Nota de procedimiento sobre la identidad de los commits

Los commits de esta pasada usan **la identidad git del clon** (`Claude <noreply@anthropic.com>`) pasada en
línea con `-c`, en vez de una dirección personal: el guardia de privacidad del entorno rechaza una orden que
lleve correo personal incrustado. **Se declara, como hicieron la 109, la 110 y la 111.**
