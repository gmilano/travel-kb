---
industry: travel
region: Global
updated: 2026-12-31
---

# 🎯 Marcador del sobre — pasada 161 (travel)

**Sobre sellado en `9476d7b`, antes de la primera `WebSearch`. Contenido en `4f30318`.**
**El sobre NO se anotó** (`git diff 9476d7b -- compose/predictions_pasada161.md` = vacío).

## Resultado: **6 ACIERTOS de 6 cotas — y el acierto limpio es el que REFUTA su propia mitad (b)**

| Cota | Veredicto | Medido |
|---|---|---|
| `161-P1` (a) apéndice > 11.400 B | ✅ **ACIERTO** | **11.906 B** (+547 sobre 11.359 canónicos) |
| `161-P1` (b) el apéndice nombra familia NO Apache | ❌ **REFUTADA** | **Apache-2.0 + Public Domain** (+ MIT en plugins). **Cero** familias no permisivas |
| `161-P2` ≥ 3 archivados nuevos, ≥ 1 en fila | ✅ **ACIERTO** | **70 archivados**, **60 en fila de recomendación** |
| `161-P3` saturación regional 18.ª | ✅ **ACIERTO** | **0 slugs** de las 4 consultas regionales |
| `161-P4` canal global 4.º a cero | ✅ **ACIERTO** | **9 slugs, los 9 ya publicados**; 5 no-travel excluidos |
| `161-P5` (a) marco en ≥ 3 de 6 | ✅ **ACIERTO** | **6 de 6** jurisdicciones |
| `161-P5` (b) sigue siendo fuente secundaria | ✅ **ACIERTO** | **8 dominios**, `connect_rejected`, 16.ª pasada |
| `161-P6` ≥ 25 % parados > 12 meses | ✅ **ACIERTO** | **27,1 %** (525 de 1.940); máximo **191 meses** |

🔑 **Y aquí va la lectura honesta del marcador, que no es «6 de 6».** La 89 de `retail` dejó escrito que
una cota cumplida al doble puede no medir nada. **Esta pasada tiene el problema inverso y conviene
decirlo:**

1. **`161-P1` (b) es el único resultado que cambió una recomendación**, y **es el que falló**. Sellé que
   el apéndice nombraría EPL o MPL; nombra Apache-2.0 y Public Domain. **La refutación es la que vale: la
   base que esta KB recomienda es permisiva entera y ahora se puede decir sin nota al pie.** Las cinco
   cotas que acerté no cambiaron ninguna decisión de producto.
2. **`161-P2` acertó por un factor de 23** (70 archivados contra una cota de 3). **Eso es una cota mal
   calibrada, no un buen pronóstico.** Lo que salvó la medición de ser un número vacío fue la **segunda
   mitad** —«≥ 1 en fila de tabla»— que obligó a cruzar con los ficheros de recomendación y produjo la
   lista de **60 filas nombradas** que la 162 puede editar. **La mitad que exige NOMBRAR es la que
   produjo trabajo; la mitad que exige CONTAR no.**
3. **`161-P3` y `161-P5` (b) estaban declaradas semi-vacuas en el sobre** y lo eran: 18.ª y 16.ª
   confirmación. **No cuentan como pronóstico.** Se corren por el día que cambien.
4. **`161-P6` acertó por poco (27,1 % contra 25 %)** y es la única cota numérica que **pudo haber
   fallado de verdad**. Es, por eso, la mejor calibrada de las seis.

**Lectura: 6 de 6 es un marcador malo si cinco de las seis no movían nada.** El valor de la pasada está
en `P1(b)` refutada, en la lista de 60 filas de `P2`, y en dos hallazgos que **ninguna cota predijo**.

## Lo que NINGUNA cota predijo y salió de mirar lo que la cota permitía ignorar

- 🔴🔴 **`amadeus4dev`: 18 de 18 archivados, 0 vivos.** El mayor GDS del mundo apagó su estado entero de
  SDK abierto. **Cambia una cifra de esfuerzo en una propuesta**, y no estaba en ninguna cota: salió de
  preguntar *«¿y los otros repos del mismo dueño?»* ante un `amadeus-python` archivado. Control
  `org:duffelhq` = 6 de 11, así que **la medición distingue**.
- 🥇 **`422` + vivo = RENOMBRADO.** 24 de los 52 no resueltos. **Y esta KB ya registraba el 422 de
  `yealexchen/flyai` como «metadatos no disponibles»** desde hacía pasadas, en un slug citado en **153
  ficheros**. La cota no preguntaba por el cubo de no resueltos; **el hallazgo estaba en el cubo que la
  cota dejaba fuera**, igual que en la 89 de `retail`.
- 🥇 **Un superlativo publicado caducó en 7 meses.** *«El único marco agentic del mundo»* (IMDA, enero de
  2026) es falso desde el **2026-05-08**. **Ninguna cota vigila las afirmaciones ya publicadas**, y por
  eso se nomina un barrido de superlativos para la 162.

## Defectos de esta pasada

- **`161-D1` (PRE-SELLO, declarado).** El remedio heredado de `retail` —`curl -s -o /dev/null -w
  '%{http_code}'` en vez de `curl -sI`— **no discrimina en github.com**: **403 para el repo real y 403
  para el imposible**. Y `curl -sI` da `HTTP/1.1 200 Connection Established` como **primera línea** (el
  CONNECT del proxy), así que `| head -1` lee **200 para todo**. Canales que sí discriminan: `ls-remote`,
  `raw.githubusercontent.com` (200/404) y `search/repositories`. **Las 53 URLs nuevas de esta pasada se
  verificaron con `ls-remote`: 53 de 53 vivas.**
- **`161-D2`.** La 160 publicó *«EPL-1.0 y MPL dentro»*. **El MPL nunca existió**: con `\b` hay cero
  tokens; las 5 coincidencias de `mpl` son `implied` (2), `example`, `complies` y **`compliance`** —
  palabra presente en **todo** texto Apache-2.0. El EPL sí existía pero **mal atribuido de slug**.
  🔑 **Ninguna familia de 2–4 letras se busca sin límite de palabra; `MIT` casa con `limited` y
  `submitted`.**
- **`161-D3` (de mi propio instrumento, atrapado por una guarda que puse antes de usarlo).** Una
  respuesta vacía de la API **no es ausencia**. Sin la guarda `has("total_count")` + 3 reintentos, un 429
  habría marcado los 8 slugs del lote como inexistentes. **Esta corrida dio 0 lotes en error**, y por eso
  los 52 no resueltos **son un resultado** y no un fallo de red. **La guarda no demostró su valor esta
  vez; lo habría demostrado el día que no estuviera.**
- **`161-D4` (mío, y el más caro de los míos).** Mi primer barrido de concesión fue
  **primer-match-gana** sobre `LICENSE, LICENSE.txt, LICENSE.md, COPYING…`, y en `valhalla/valhalla`
  paró en un **`LICENSE.md` de 44 B que es un PUNTERO** (*«For license information see [here](COPYING)»*).
  **Un puntero no es una concesión**, y el orden de barrido lo habría publicado como tal.
- **`161-D5` (casi publico un redescubrimiento).** Estuve a punto de escribir el puntero de `valhalla`
  como hallazgo de esta pasada. **Ya estaba en `repos/trending.md:4727` con la cita literal**, y las dos
  celdas que parecían atribuirle Apache-2.0 son **emparejamientos posicionales correctos** de dos repos
  con dos licencias. 🔑 **En 134.000 líneas el fallo por defecto no es el error: es el redescubrimiento
  publicado como novedad.** Lo atrapó un `grep` antes de escribir, y nada más.
- **`161-D6`.** Agrupar 8 `repo:` por consulta —recomendado por la nominación 2 de la 160 como *«medido:
  funciona»*— **oculta el 422**: el slug renombrado se omite en silencio y la consulta devuelve `total=7`
  sin señal. **Funciona para el caudal y destruye la señal diagnóstica**; hay que re-consultar el cubo de
  no resueltos de uno en uno.

## Límites de la fuente, medidos

**FUNCIONA:** `gh api search/repositories` (`archived`, `pushed_at`, `stargazers_count`,
`license.spdx_id`, `default_branch`), `raw.githubusercontent.com` (200/404), `git ls-remote --symref`
(existencia **y** rama por defecto), `WebSearch` (las 8 consultas mandadas + 6 por órgano).
**NO FUNCIONA:** `gh api repos/{slug}` (**403**, sesión atada a sus repos); `curl` contra `github.com`
(**403 indiscriminado**); los **8 dominios de regulador** (**`connect_rejected`**, y `curl` lo reporta
como **`000`**, indistinguible de un timeout).
🔴 **El campo `license` de la API es aserción de tercero:** **619 de 1.940 (31,9 %) del catálogo sin
aserción utilizable** (`null` 458 + `NOASSERTION` 161), y `valhalla/valhalla` —**MIT** leído de
`COPYING`— sigue devolviendo `NOASSERTION`.

## Tokens inutilizables que añade la pasada 161

Un nombre de familia de licencia buscado **sin `\b`**; un **puntero** de 44 B leído como concesión; el
**orden** de un barrido de ficheros como si fuera una prioridad semántica; una respuesta **vacía** de la
API como ausencia; un **`403`** o un **`000`** de este entorno como ausencia del recurso; **`422` como
«metadatos no disponibles»** en vez de «renombrado»; una consulta **agrupada** como equivalente a la
individual; una licencia medida sobre un **monorepo** heredada a sus mitades; un **superlativo** sin la
fecha en que fue cierto; y una **cota de conteo sin una mitad que obligue a nombrar**.
