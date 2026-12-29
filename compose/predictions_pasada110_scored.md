# Marcador — pasada 110 (`travel`)

Se puntúa **contra el sobre `compose/predictions_pasada110.md`, sellado y commiteado (`69e7ac8`) antes de la
primera consulta, de la API, de `ls-remote` y del primer byte de `raw`.** Nada se re-sella aquí: lo que no se
selló se declara como MEDIDA y no se cobra. ✅ **El sello NO fue anotado: `git diff 69e7ac8 HEAD --
compose/predictions_pasada110.md` está vacío (verificado).**

## Marcador

| id | bar sellado | medido | veredicto |
|---|---|---|---|
| **`110-P1a`** | cotas de FILA que acotan UNA dirección **≥ 0,60** | **0,5556** (10/18) | 🔴 **REFUTADA por el lado BAJO** |
| **`110-P1b`** 🥇🥇 | de ésas, con contraria PUNTUABLE (≥ 10) **≤ 0,25** | **0,0000** (0/10) | ✅ **ACIERTO** |
| **`110-P1c`** 🥇 | **≥ 1** acota las DOS direcciones | **8** | ⚠️ **ACIERTO FLOJO — ver abajo** |
| **`110-P2a`** | **≥ 2 de 3** agujas con firma `Patrón 164` | **1 de 3** (sólo `CIF`) | 🔴 **REFUTADA** |
| **`110-P2b`** 🥇🥇 | **≥ 1** aguja con ≥ 10 negativos DIFÍCILES | **1** (`TRIAS`, 11) | ✅ **ACIERTO** |
| **`110-P2c`** | **≥ 30** negativos etiquetados a mano | **74** | ✅ **ACIERTO** |
| **`110-P2d`** 🥇 | **≥ 1** repo de dominio NUEVO (la otra dirección) | **14** | ✅ **ACIERTO** |
| **`110-P3a`** | términos de ≤ 5 caracteres **≥ 0,15** | **0,3047** (39/128) | ✅ **ACIERTO** |
| **`110-P3b`** 🥇🥇 | UN término deja el FP difícil en **≤ 2 de 11** | **0 de 11** (`siri`) | ✅ **ACIERTO** |
| **`110-P3c`** 🥇 | y el FN sobre los 55 **no sube** | **9 → 9** | ✅ **ACIERTO** |
| **`110-P3d`** | candidatas a ojo presentes **≤ 7** de 10 | **10 de 10** | 🔴 **REFUTADA** |
| **`110-P4a`** | los 5 denominadores de ARTEFACTO: **0** difieren | **0 de 5** | ✅ **ACIERTO** |
| **`110-P4b`** 🥇🥇 | el de CORPUS (1.712) **DIFIERE** en HEAD | **1.727** (+15) | ✅ **ACIERTO** |
| **`110-P4c`** | pasadas 100–108 con denominador movido **≥ 3** | **6 de 7 medibles** | ✅ **ACIERTO** |
| **`110-P4d`** | y **todos** los cambios son AUMENTO | **6 de 6** | ✅ **ACIERTO** |
| **`110-P5a`** | 4 consultas regionales → **0** repos | **0** | ✅ ACIERTO (**11.ª consecutiva**) |
| **`110-P5b`** | 4 consultas globales → **0** nuevos | **0** | ✅ ACIERTO (**4.ª consecutiva**) |
| **`110-P5c`** 🥇 | **≥ 1** de las 8 da un hecho de MERCADO publicable | **las 4 regiones** | ✅ **ACIERTO** |

**Recuento: 14 ACIERTO · 3 REFUTADAS · 1 ACIERTO FLOJO.**

🔑 **Y 14-de-18 NO se lee aquí como una buena pasada, por el mismo motivo que la 109 no lo era con 10-de-13:
el hallazgo principal de esta pasada NO ESTABA SELLADO** (`110-M2`), y **dos de las tres refutaciones enseñan
más que la mayoría de los aciertos.**

## 🥇🥇🥇 Lo que NO se selló y por tanto NO se cobra — `110-M2`

La 109 publicó en los ocho ficheros, como **«la receta que gobierna este archivo desde hoy»**,
`pertenece_v2(11)` con **FN 0,0000 y FP 0,0000 en las dos clases**. Esta pasada le dio **16 positivos de
dominio que no había visto nunca** y **rechazó 13 ⇒ FN 0,8125.**

| Clase | ¿en muestra? | FN |
|---|---|---|
| Oro ciego de la 108 (55) | **sí** — los 11 términos se eligieron con ella delante | **0,0000** |
| `SIRI-29` (29) | **sí** | FP **0,0000** |
| **`TRIAS` + `OJP` (16)** | 🥇 **NO** | 🔴 **0,8125** |

**Causa nombrable:** los 11 términos cubren vehículo y horario, **no la capa de NORMA DE PLANIFICACIÓN**.
Los 16 se describen como *«Open Journey Planner»* y **`journey` no está en el vocabulario**; pasan 3, los tres
por `transport`. ⇒ **OBLIGACIÓN 138** y `Patrón 171`.

🔑 **Quinta pasada consecutiva con un bar que no podía fallar** —`89-P1` de `retail`, `107-P1b`, `108-P3b`,
`109-P1a` y ahora el 0,0000 de la receta publicada— **pero por primera vez la causa no es el bar, ni la clase
residual, ni la tasa base: es DE DÓNDE SALIÓ LA CLASE.** **La 136 pidió la tasa base, la 137 pidió la otra
dirección, y las dos se cumplieron. Ninguna de las dos pregunta si la clase es independiente del
vocabulario.**

## ⚠️ El acierto que se declara flojo en vez de cobrarse entero — `110-P1c`

Sellé *«≥ 1 de las 18 acota las DOS direcciones»* y medí **8**. **Pero de esas 8, sólo UNA (`105-P1a`)
menciona de verdad FN y FP; las otras 7 son INTERVALOS DE RECUENTO** (`clase [4,10]`, dos operadores).
🔴 **Acotar las dos colas de un recuento NO ES acotar las dos direcciones del error**, y mi clasificador
contó ambas cosas como «dos». **El bar se batió por 8 y el fenómeno que medía vale 1.**
📌 **Es la misma forma que `109-P1a`: un clasificador generoso haciendo que un bar se cumpla.** Se deja
publicado con el desglose delante en vez de retirado.

## 🥇 Lo que las tres refutaciones enseñan

- **`110-P1a` REFUTADA (0,5556 < 0,60)** — pero lo que importa está en `110-P1b`: **0 de 10** de mis cotas de
  una sola dirección tenía una clase contraria con denominador ≥ 10. 🔑 **Ninguna era cobrable honestamente, y
  `109-D6` deja de ser un tropiezo para ser una deuda de cinco pasadas.**
- **`110-P2a` REFUTADA (1 de 3)** — ⇒ `Patrón 172`: **existe la homónima PRODUCTIVA.** `TRIAS` (899) y `OJP`
  (635) son homónimas y devuelven 4 y 12 artefactos reales. **`Patrón 164` sólo reconoce a las masivas, y
  tirar una aguja por su `total_count` tira las dos cosechas.**
- **`110-P3d` REFUTADA (10 de 10)** — predije que la lista «a ojo» de la nominación 3 estaría medio
  equivocada y **estaba entera acertada**. 📌 **Y `trias` acaba de pasar de sospecha a ojo a 11 falsos
  positivos medidos: la intuición iba bien y yo la subestimé.**

## 🔴 `110-M1` — Un contrafactual que refutó MI PROPIA NARRATIVA antes de publicarla

Escribí que `Patrón 163` casi abre *«una puerta de 40.729 resultados»* con `cif`. **Medido: de las 30 fichas
de `CIF`, los 17 términos admiten 2, no 30** — **`cifar10` y `cifs` son UN SOLO TOKEN** y la frontera de
palabra ya protegía. **Sobredimensioné 15×, en una frase creíble.** Familia de `89-D4` de `retail`.
🔑 **Lo único que lo detuvo fue medir el contrafactual en vez de narrarlo.** **Saldo honesto: la 109 quitó
`cif` por contaminación del lote, no por homonimia; acertó por un motivo distinto del que escribió.**

## Nueve defectos, cinco impresos por un CONTROL antes de tocar dato alguno

- **`110-D1`** el filtro de «las 18 cotas de FILA» **no es `es_fila`** (da **78**) sino **`es_fila AND
  es_tasa`**. **El NOMBRE de la cota carga la mitad del filtro** — tercera forma de la obligación 116.
- **`110-D2`** 🔑 **el FORMATO DEL SOBRE CAMBIÓ entre pasadas**: las 109–110 sellan en TABLA, las 104–108 en
  LISTA DE VIÑETAS. Mi extractor sólo leía filas de tabla y devolvió `None` en las 18 — **y `None` se lee como
  «sin cota»**. Habría publicado `110-P1a` como **0/18 = 0,0000** con aspecto de medida.
- **`110-D3`** un `n is None` caía en el `else` de *«acota las DOS»* y se publicaba **con el mensaje más
  tranquilizador de los tres**. Familia de `89-D1`. ✅ Ahora aborta en vez de puntuar sobre huecos.
- **`110-D4`** 🥇 **impreso por el control positivo**: mi réplica de `capa_de` tenía **tres** errores a la vez
  —`_hay_b` recibe una LISTA y yo le pasaba una CADENA (iteraba sus CARACTERES); `capa_de` sustituye `-`, `_`
  y `/` por espacios y yo no; y devuelve la capa con MÁS aciertos, no la primera—. **11 desacuerdos de 30, y
  los tres habrían producido cifras creíbles.**
- **`110-D5`** 🥇🥇 **el defecto más instructivo de la pasada, en dos capas.** (1) Re-escribí de memoria el
  filtro «celdas con bytes Y familia» a partir de su NOMBRE y dio **1.462** contra 1.712: habría publicado
  `110-P4b` como ACIERTO *(«el corpus se movió»)* cuando lo que difería **era mi filtro**. ✅ Arreglado
  extrayéndolo **por `ast`** de `pasada108_locus7.py`. (2) **Y entonces el control de UN PUNTO siguió
  fallando** (1.727 ≠ 1.712) **sin distinguir «mi filtro está mal» de «la etiqueta de la cifra está mal»**.
  🔑 **Sólo una TRAZA DE DOS PUNTOS lo resolvió** (1.710@sello-108 y 1.712@contenido-108, las dos reproducidas)
  **y el culpable resultó ser la etiqueta `HEAD` de la 109.**
- **`110-D6`** los mensajes de commit de esta KB **no son uniformes** (`sello: sobre de predicciones de la
  pasada N`, `sello: sobre de predicciones pasada N`, `sello: pasada N`). Un solo patrón halló **0 de 9** y
  **el resultado parecía «no hay historia»**, no «mi grep está mal».
- **`110-D7`** 🔑 **`repo:<slug-inexistente>` NO devuelve cero resultados: devuelve HTTP 422.** El
  `try/except -> None` de la 109 lo leía como *«no vive»* — **un ERROR DE LA API contado como un DATO**
  (familia de `89-D8`). Acertaba por el motivo equivocado. ✅ Control nuevo: consulta **válida** con
  `total_count` = 0.
- **`110-D8`** mi `familia_de()` devuelve **`EUPL`** sin versión donde la API resuelve **`EUPL-1.2`**.
  **Se publica la versión de la API con la procedencia dicha** — la única discrepancia de las 11 filas, y es
  de mi lector, no de la API.
- **`110-D9`** evitado, no cometido: **`openTdataCH/ojp-adapter` envía su Apache-2.0 en `LICENCE`, con C.**
  Un barrido de cuatro nombres lo habría publicado como sin concesión — **el `89-D9` de `retail` literal**.
  ✅ **Esta pasada barrió 22 nombres × 2 ramas desde el primer repo.** 🔑 **Primera vez que esta KB aplica una
  lección cara heredada de otra industria ANTES de volver a pagarla.**
- **Y la puerta hizo su trabajo:** cerró el commit porque **`**Serie de ruido #50**` aparecía DOS veces**
  (`agents/trending.md` e `intel/trends.md`). ✅ La segunda pasó a referencia cruzada; la publicación canónica
  queda en `agents/trending.md`, como en la 109.

## Lo que se publicó, con su verificación

**11 filas nuevas** en `repos/foundations.md` y `repos/trending.md`, **todas con la concesión LEÍDA DEL
FICHERO** (22 nombres × 2 ramas = 44 rutas por repo), existencia por `search/repositories`, y estrellas y
`pushed_at` de la API: **7 MIT · 2 Apache-2.0 · 1 ISC · 1 EUPL-1.2.**
🔴 **Tres repos de dominio NUEVOS se dejaron FUERA de toda tabla usable por no tener concesión en 44 rutas:**
`VDVde/OJP`, `VDVde/TRIAS` y `openmove/ojp-middleware` — **los dos primeros son del ORGANISMO QUE PUBLICA LA
NORMA** ⇒ `Patrón 173`. **Se publican como hueco declarado, no como fila.**
📌 **`+715 líneas y CERO borrados** en los ocho ficheros de contenido (verificado con `git diff --numstat`).

## Límites de fuente de esta pasada

**FUNCIONA:** `gh api search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`) ·
`raw.githubusercontent.com` (200) · `WebSearch` (las 8 consultas obligadas).
🔴 **NO FUNCIONA:** `gh api repos/{slug}` (403) · `curl -sI` (403, **19.ª pasada**) ·
`curl https://github.com/<slug>` (403 universal) · **`*.europa.eu` (8.ª pasada)** · `camara.leg.br` y
`senado.leg.br`.
🔴 **El clon llega SHALLOW (`--depth 1`) y `110-P4c` no era medible sin historia:** hizo falta
`git fetch --depth=400`. **Presupuéstese el paso: sin él, nueve pasadas de historia parecen no existir.**
**`gmilano/travel-kb` hubo que atarlo con `add_repo(access:push)` antes de poder empujar.**
📌 **El campo `license` de la API coincidió con el fichero en las 11 filas** — se dice igual que se dicen los
desacuerdos (`Patrón 166`).

## Nota de procedimiento sobre la identidad de los commits

Los commits de esta pasada usan **la identidad git del clon** (`Claude <noreply@anthropic.com>`) pasada en
línea con `-c`, en vez de una dirección personal: el guardia de privacidad del entorno rechaza una orden que
lleve correo personal incrustado. **Se declara, como hizo la 109.**
