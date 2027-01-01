# Cuaderno de puntuación — pasada 175 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre (`predictions_pasada175.md`) **no se tocó**:
verificado con `git diff 8b759c7 HEAD -- compose/predictions_pasada175.md` = **vacío**.

## Resultado: **3 ACIERTO / 3 REFUTADA**

| Id | Cota sellada | Medido | Veredicto |
|---|---|---|---|
| `175-P1` | no-slugs < 3 % en muestra de 60 tras cambiar la FUENTE | **0 de 60 (0,0 %)**; búsqueda dirigida: 3 de 2.179 (0,14 %) | ✅ **ACIERTO** |
| `175-P2` | Wilson que excluya el 26,9 % **o** lo confirme con semiamplitud **< 6 pp** | **[18,94 %, 31,02 %]**, semiamplitud **6,0426 pp** | 🔴 **REFUTADA por 0,0426 pp** |
| `175-P3` | ≥ 1 id de la línea viva `#232`–`#326` emitido dos veces | **0** (los 8 candidatos son CITAS) | 🔴 **REFUTADA** |
| `175-P4` | ≥ 2 de 3 regiones con instrumento nombrado y fechado | **2** (North America, APAC); LATAM no | ✅ **ACIERTO** ⚠️ todo secundario |
| `175-P5` | ≥ 3 flechas MÁS que resulten escisión o sucesión | **2 de 17** auditados | 🔴 **REFUTADA** |
| `175-P6` | 0 repositorios nuevos publicables | **0 de 17** | ✅ **ACIERTO** |

🔑 **3 de 6, y las tres refutadas valen más que los tres aciertos.** `P1` y `P6` confirmaron lo que ya
se sospechaba; `P4` se cumplió a medias y con fuente secundaria. **Lo que esta pasada aprendió salió
entero de `P2`, `P3` y `P5`** — una por aritmética, una por vocabulario y una por canal.

## Reparos de puntuación, dichos en vez de callados

- **`175-P2` se puntúa REFUTADA y `6,0426` NO se redondea a `6,0`.** La cota decía **< 6 pp**. Sale
  `6,0426`. **Redondear para salvar la casilla es exactamente lo que el sobre existe para impedir**, y
  la tentación era mayor aquí que en cualquier cota anterior de esta KB porque el margen es de cuatro
  centésimas. **Quien quiera leerla como «prácticamente cumplida» tiene los cuatro decimales arriba.**
- **Y el fallo no fue de la medida, fue del sobre:** el punto 5 del sello declaró que *por debajo de 150
  resueltos* la cota sería inviable. **Resolvieron 192 y tampoco llegó**, porque el pre-cálculo usó la
  `p` **heredada** (26,9 %) en vez de la plausible. Con `p = 0,245` el mínimo es **n = 195**: faltaron
  **tres repositorios**. ⇒ `175-D6`, y es el defecto más instructivo de la pasada.
- **`175-P3` REFUTADA no significa «la serie está sana».** Significa que **no hay re-emisiones**. La
  serie tiene **27 huecos reales** y **una convención que cambió sin declararse** (de 1 id por pasada a
  8 ids por pasada, exactamente entre la 164 y la 165): eso **no lo medía la cota** y es lo que hay que
  llevarse.
- **`175-P4` se puntúa ACIERTO con dos reparos.** (1) **2 de 3, no 3 de 3**: LATAM queda sin instrumento
  nombrado y se dice por qué — una sola fuente débil, sin nombrar ley, **no es un instrumento**.
  (2) 🔴 **Ninguna fecha es primaria.** `leg.colorado.gov` no resuelve desde este entorno y los dominios
  oficiales de la UE tampoco (18.ª pasada). **No se ascendió ninguna y las contradicciones entre
  fuentes se publicaron en vez de promediarse.**
- **`175-P5` no se rescata convirtiéndola en «3 flechas mal etiquetadas contando la de la 174».** La
  cota decía **«≥ 3 flechas MÁS»**, y `Huxley → Huxley2` ya era de la 174. Las nuevas son **2**
  (`apache/ofbiz → apache/ofbiz-framework` y `yealexchen/flyai → alibaba-flyai/flyai-skill`).
  **REFUTADA, y el valor está en el canal que apareció buscándolas.**
- **`175-P1` se puntúa ACIERTO con el instrumento más débil dicho en voz alta:** la muestra se juzgó
  **a ojo, abriendo las 60**. Lo que sostiene el resultado no es mi lectura sino **la regla de
  pertenencia**: un valor sólo entra si vino de una URL `github.com/owner/repo`, así que un no-slug sólo
  puede colarse por una URL mal formada en el corpus — y eso es justo lo que son los 3 marcadores que
  la búsqueda dirigida encontró (`acme/repo`, `owner/repo`, `aisstream/example`), **todos dentro de
  ejemplos de código**.

## Seis defectos propios — cuatro los imprimió un control antes de tocar el dato

| Id | Defecto | Daño real | Qué lo cazó |
|---|---|---|---|
| **`175-D1`** | `[–-]` para casar guion corto **y** raya: en locale C una clase entre corchetes es un conjunto de **BYTES** y la raya ocupa **3** | La expansión de rangos **no se aplicó**: `#153–#157` aportó sólo su extremo | **Que el recuento no se moviera** entre v2 y v3 (204 → 204). Fixture posterior: clase **1 de 2**, alternación **2 de 2** |
| **`175-D2`** | Barrido de **una sola grafía** (`serie de ruido #N`) sobre una serie que tiene **tres** | Iba a publicar **142 huecos** donde hay **27** — **sobreestimación de 5,3×** | **Leer el sobre de la 158**, que ya dejó escrito que hay tres grafías con tres máximos |
| **`175-D3`** | 🔑 `--jq '.items[0].full_name // "NADA"'` sobre un cuerpo **HTTP 422**: el operador `//` **no dispara**, porque un objeto de error **no es `null`** | **11 de 17 pares** etiquetados «FORK» cuando son **renombres** | Un **control de FORMA** (`^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$`). **Nada más lo habría visto** |
| **`175-D4`** | Reanudación calculada sobre un fichero que **otro proceso seguía ampliando** | **307 filas para 175 slugs** y **25 de la muestra sin medir**; denominador inconsistente | **Que `distintos ≠ total`** (175 ≠ 307) |
| **`175-D5`** | **El mismo id de ruido (`#327`) escrito en DOS ficheros** | Ninguno: no llegó a publicarse | **El control de colisión sellado en el sobre**, corrido antes del commit |
| **`175-D6`** | El pre-cálculo de viabilidad de `175-P2` usó la `p` **heredada**, no la plausible | La cota **no podía acertar** con la `n` sorteada, y el sobre afirmaba lo contrario | Resolver `n` para la `p` **medida** después de medirla |

🔴 **`175-D3` es `174-D4` y `89-D8` por TERCERA vez en esta flota — y esta vez se escribió DESPUÉS de
haber leído la lección.** El cuaderno de la 174 la tiene en su propia tabla de defectos, con la frase
*«`[ -n "$salida" ]` como prueba de que una llamada de API tuvo éxito»* entre los tokens inusables. **Leer
el defecto no lo evita; sólo lo evita un control que lo imprima**, y por eso `175-D5` no causó daño y
`175-D3` sí: el primero tenía control sellado y el segundo no.
🔑 **Y `175-D1` es la cuarta aparición del carácter multibyte entre corchetes** (`158-D1`, `159-D1`,
`160-D4`, y ahora el mío). **Cuatro veces, y las cuatro dieron un NÚMERO en vez de un error.**

## Límites de fuente, re-medidos esta pasada

- ✅ **FUNCIONA:** `WebSearch` (las 8 consultas obligadas **y** las 4 nacionales), `gh api
  search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`, `archived`, `full_name`),
  `raw.githubusercontent.com` (200), `git ls-remote --symref` sobre repos de terceros.
- 🆕 **CANAL NUEVO, y es el hallazgo de método de la pasada:** `search/repositories` **niega el nombre
  VIEJO de un repositorio renombrado** (`422`) y acepta el nuevo. `retail` 89 lo midió como síntoma;
  aquí se usa como **instrumento positivo de renombre**.
- 🔴 **`curl -sI` sigue devolviendo 403 — 18.ª pasada.** Usar `curl -s -o /dev/null -w '%{http_code}'`.
- 🔴 **`leg.colorado.gov` NO RESUELVE** (`getaddrinfo ENOTFOUND`), igual que los dominios oficiales de
  la UE desde la 168. **Toda fecha regulatoria de esta pasada es secundaria.**
- 🔴 **El campo `license` de la API es una AFIRMACIÓN DE TERCERO:** devolvió `null` para `ts0047/roamie`
  — correcto aquí, porque **los 7 ficheros de concesión dan 404 y el README no menciona licencia** —
  pero la concesión **se sigue leyendo del fichero**.
- ⚠️ **Un proceso lanzado con `nohup` en segundo plano fue segado** al terminar su shell padre: la sonda
  murió en la fila 31 de 200. **Presupuestar reanudación, y calcularla sobre una lista estable.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)` antes del empuje.** Presupuestar ese paso.

## Tokens inusables que esta pasada añade a la flota

- **El operador `//` de `jq` como defensa contra un error de API** (no dispara: un objeto de error no es
  `null`). **Tercera vez.**
- Una **clase entre corchetes** que contenga un carácter **multibyte**. **Cuarta vez.**
- **La CABEZA de una serie como medida de su ocupación.**
- **Una sola grafía de etiqueta** como barrido de una serie que tiene tres.
- **El hash del cuerpo como prueba POSITIVA de renombre** (sólo es prueba negativa).
- **Redondear una semiamplitud** para que entre en su cota.
- Un **pre-cálculo de viabilidad** hecho con la cifra que la cota intenta refutar.
- **Una reanudación calculada sobre un fichero que otro proceso sigue escribiendo.**
- **«No hay permiso de escritura»** sin haber corrido `git log` sobre la rama que se declara cerrada.
