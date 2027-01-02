# Puntuación del sobre — pasada 184 (`travel`) — 2027-01-02

> Sobre sellado en **`e80ad9c`**, **antes de la primera `WebSearch`**, en commit propio.
> **No anotado**: `git diff e80ad9c -- compose/predictions_pasada184.md` = **vacío** (verificado).
> Contenido en **`0c4adef`** (+720 / −8; **las 8 bajas son la línea `updated:` del frontmatter**).

## Marcador: **2 ACIERTO — 3 REFUTADA**

| Id | Veredicto | Cifra que decide |
|---|---|---|
| `184-P1` | 🔴 **REFUTADA** | de las 32 celdas que cambiarían: **REFINAMIENTO 2 < FAMILIA_DISTINTA 6**, y la clase dominante es **`E_MAS_BASTO` 24** |
| `184-P2` | 🔴 **REFUTADA** | la clase mayor es **`ND` ausente, 172/172 = 100,0 %**, no la versión. *(La segunda cláusula sí se cumple: sin versión = 79/172 = 45,9 % ≥ 30 %.)* |
| `184-P3` | ✅ **ACIERTO** | gana **H-CC0**; cuerpo de 167 B citado; oro corregido; brazo E **intacto en 71/88** (suelo sellado: 71) |
| `184-P4` | 🔴 **REFUTADA** | reproduce la métrica 2 **al decimal** (65,9 / 77,3 / 85,2) ✅ pero **ningún par de brazos cambia de orden**: `E > D > C > B > A` bajo las dos |
| `184-P5` | ✅ **ACIERTO** | **10 de 146** declaran por `pom.xml` (cota ≥ 3); controles **200 real** y **404 real** sostienen |

**Heredada, no cota mía** — la predicción que la **183** selló para que la 184 la refutara
(*«`CC-BY-NC` sin `SA` serán MÁS que las `CC-BY` sin versión»*): 🔴 **REFUTADA**, **10 contra 25**,
2,5× al revés. *(El sobre declaró en su § 5 haber contado TOKENS antes de sellar, por eso esta
puntuación no se acredita como ciega.)*

## 🔑 Por qué 2-de-5 es una pasada mejor que el 4-de-6 de `retail`

**Las tres refutaciones son el entregable y las dos aciertos son trabajo de encargo.**

1. **`184-P1` es la refutación más cara de esta KB en varias pasadas, y llega a tiempo.** La
   nominación que refutó era la **🥇🥇🥇 propia**, con «cero red» y los cuerpos ya versionados: la
   pasada *podía* haberla ejecutado sin medir nada y habría **degradado 24 celdas buenas**
   (`LGPL-3.0` → `LGPL`, `EUPL-1.2` → `EUPL`) presentándolo como una mejora de 87,5 % de exactitud.
   🔑 **El valor no está en el número: está en que la cota obligaba a clasificar los cambios y por eso
   se vio que 24 de 32 iban hacia atrás.** Una cota que sólo hubiera pedido «re-escribir y publicar
   cuántas cambiaron» habría publicado **32 celdas corregidas** y sería falso.
2. **`184-P2` se refuta contra una lección que estaba escrita y que esta pasada leyó.** `retail`
   publicó el 2026-12-28 *«no sellar una cota de concentración sobre una taxonomía con clase
   residual»*; está en el `last_status` de `rotation.json`; **y aun así se selló.** 🔴 **Eso es peor
   que un fallo nuevo** y va como `184-D6`, con su regla añadida a la nº 9 de las nominaciones. **El
   contenido que la cota produjo sí vale** (172 celdas, no 1.290 tokens — el recuento estaba 7,5×
   inflado), pero lo vale **a pesar** de la cota, no gracias a ella.
3. **`184-P4` se refuta por su cláusula dura, que es justo la que el sobre puso para que pudiera
   perder.** La primera mitad (reproducir la métrica 2) es trabajo; la segunda (mover el orden de
   algún par) es la apuesta, y **sale que no**. ⇒ **la métrica jerárquica compra interpretación y no
   compra decisión.** Sin esa cláusula la pasada habría publicado «métrica nueva, 87,5 %» como si
   hubiera cambiado algo.

### La cota menos perdible, dicho aquí y no en el sobre

**`184-P5`.** Barrer cuatro manifiestos sobre 146 slugs **es un encargo**: la única forma de que
diera < 3 era que Maven no existiera en el censo. El sobre ya lo marcó como perdible *«pueden ser 0»*
citando la nominación, **pero con 146 slugs de un corpus lleno de proyectos Java
(OpenTripPlanner, OneBusAway, HL7, openmrs) era previsible que no lo fueran.** **El premio real de
`P5` no fue el 10, que era casi seguro: fueron las DOS SALVEDADES** (`EUPL-1.2 with modifications`,
`MPL-2.0 with Healthcare Disclaimer`) **que el sobre no predijo y que ninguna cota cubría.**

### `184-P3`, la comparativa: cumplió su propiedad

Era falsable en los dos sentidos **y no satisfacible haciendo el encargo**: adjudicar las dos filas no
dice *de quién* es el error. **Dijo que era del oro, no del brazo** — y el oro lo había escrito la
pasada anterior. 🔑 **Una comparativa que puede acusar al patrón de oro es la única que puede
corregirlo; una que sólo puede acusar al clasificador lo da por bueno por construcción.**

## Intenciones contra cambios (`183-D1`, aplicado)

| Intención del sobre | Qué se cambió de verdad |
|---|---|
| `184-P1`: re-escribir las celdas de los **84** slugs con fila | **0 celdas re-escritas.** Se publican las 32 divergencias con fichero:línea y **las 24 degradaciones nombradas**; se anota el **ámbito** en 5 filas confirmadas. **El arreglo NO llegó a dispararse, y es correcto que no lo hiciera** |
| `184-P3`: arreglar el brazo si gana H-NO-CC0 | **Brazo sin tocar** (ganó H-CC0). Cambió **el oro**: `oro184.tsv`, 2 filas. **Suelo 71 intacto** |
| `184-P4`: una métrica que sustituya a las dos | **`metrica184.py` escrita, 9 controles, los 9 pasan.** Sustituye a las dos ✅. **Ninguna decisión cambió** |
| `184-P5`: 4 manifiestos × 146 slugs | **Corrido. 10 declaraciones, todas `pom.xml`.** `build.gradle` / `pubspec.yaml` / `go.mod` = **0** |
| `184-P2`: censo del corpus entero | **Corrido. 172 celdas, 15 formas, `censo_cc184.tsv` con fichero:línea de las 172** |

## Seis defectos, dos impresos por un control antes de tocar dato

Están desarrollados en `intel/trends.md` → *Defectos de la pasada 184*. En una línea:
**`184-D1`** el sobre nombró mal los dos ficheros `HL7` que decía haber medido (`__master__LICENSE.md`
por `__LICENSE`) · **`184-D2`** 🥇 el `LEEME.md` de la 183 publica `D = 67/88` donde su instrumento
imprimió **68**, y el porcentaje de la propia tabla lo delata · **`184-D3`** 🥇🥇 el primer instrumento
imprimió `MEJORA 138/138` comparando token pelado contra celda anotada, **sin casilla para «peor»** ·
**`184-D4`** localizar la columna por ENCABEZADO admite la columna histórica, el badge de la API y un
**nombre de fichero** (9 de 1.116 tablas) — **tercera pasada seguida en que el defecto es
«identificar la columna»** · **`184-D5`** el primer control de red dio **404 y 404** y dos negativos
no son un control (`183-D2`) · **`184-D6`** 🔴🔴 cota de concentración sellada sobre taxonomía con
clase residual, **con la lección ya escrita en el `last_status` leído**.

## Higiene

- **Las 8 consultas mandadas corridas**, resultado escrito **incluido el cero**, **ninguna puntuó**
  (nominación 7 de la 183, respetada por 4.ª pasada).
- **Saturaciones:** global **13.ª** (**20 de 20** en censo, el 100,0 % más ancho medido, con el
  cuádruple de muestra que la 183); regional de repos **30.ª** (0 slugs); regulatorio por región
  **5.ª** (sólo EMEA con instrumento nombrable).
- **Serie de ruido `#399`–`#406`**, uno por fichero en orden de fichero, **verificado fichero a
  fichero**. Regla de `travel` (`176-D2`) aplicada: `max(entrada propia, máximo local LEÍDO)+1` =
  `max(23, 398)+1`. **El campo `travel` leía 23, 375 ids por debajo de la cabeza viva.**
  🔴 **Aplicar la regla de `retail` (`max` con `noise_series_next` = 515) habría publicado
  `#516`–`#523` y abierto un hueco de 117 ids.** **Novena industria-pasada que encuentra la trampa.**
- **Convenciones re-medidas en código, con el comando al lado** (`183-D6`): ver § 1 del sobre.
  `## Patrón` global cerrada en **457** ⇒ los 5 nuevos son **458–462**. `travel` **sigue sin
  `Makefile`**.
- **Instrumentos versionados en `compose/code/p184-celdas/`:** `brazos184.py` (los 5 brazos bajo una
  interfaz + control de fidelidad), `metrica184.py` (+9 controles), `censo_cc184.py` / `.tsv`,
  `celdas184.py` (v1, **conservado porque su fallo es `184-D3`**), `celdas184b.py`, `celdas184c.py`,
  `cambios184.tsv`, `oro184.tsv`, `barre184.sh`, `lee_lic184.py`, `manifiesto184.tsv`.
