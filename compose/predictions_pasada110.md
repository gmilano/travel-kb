# Sobre de predicciones — pasada 110 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda literal la precisión de la
93–109: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él no se conocen ni las
convenciones ni el fichero donde se escribe el sello.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR, Y SE DECLARA EN VEZ DE QUE LO DESCUBRA EL MARCADOR:** se **LEYERON**
(`cat`, `sed -n`, `grep`, `python3 -c json.load`) el marcador de la 109 y sus nominaciones, el sobre de la 109,
`compose/pasada109_censo_cotas.json`, `compose/pasada109_clase_negativa.json`,
`compose/pasada109_tasa_base_v2.json`, `compose/pasada109_ruido_resultado.json`,
`compose/pasada109_insercion_regional.{py,json}`, `compose/pasada109_insercion_trending.py`,
`compose/pasada109_puerta.py`, `compose/pasada109_capas_lib.py` y las cabeceras y colas de los ocho ficheros de
contenido. **Leer un artefacto no es ejecutar una sonda.** No se ejecutó ningún instrumento, ni nuevo ni
heredado — **en particular NO se ejecutó `pasada109_capas_lib.py`, y por eso los «128 términos» de la
nominación 3 entran abajo como cifra HEREDADA SIN RE-DERIVAR.** **Cero red y cero sondas antes de este sello.**

## 🥇🥇🥇 LA OBLIGACIÓN QUE ESTA PASADA ESTRENA, Y ES LA NOMINACIÓN 1 DE LA 109

⇒ **OBLIGACIÓN 137, estrenada aquí: toda cota sobre UNA dirección del error se sella junto a la tasa base de
LA OTRA dirección, y esa otra dirección debe tener un denominador PUNTUABLE (≥ 10).** Si no lo tiene, la cota
se sella igual pero **se declara NO COBRABLE antes de medirla.**

Razón, y es un caso y no una intuición: `109-P1a` selló *«FN del compuesto < 0,10»* **con su tasa base al lado**
—cumpliendo la obligación 136 que ese mismo sobre estrenaba— midió **0,0000**, el falsador no disparó, y el
filtro premiado **mete 11 falsos positivos de 11** en el estrato difícil de `109-M1`. 🔑 **La 136 pedía la tasa
base; no pedía la tasa base DE LA OTRA DIRECCIÓN, y un filtro tiene dos.** La 137 es la obligación 110
(*las dos direcciones*) aplicada a la 136.

🔴 **Y esta pasada se somete a su propia obligación: abajo, cada cota de filtro lleva DOS columnas de tasa base
—la de su dirección y la de la contraria— y el denominador de la contraria con su puntuabilidad dicha.**

---

## Denominadores conocidos AL SELLAR (obligación 133), todos a RE-DERIVAR (obligación 116)

| Denominador | Valor al sellar | Fuente (artefacto, leído) | ¿respaldo? |
|---|---|---|---|
| Cotas de FILA de las 104–108 | **18** | `pasada109_censo_cotas.json: 109-P2b.ids_fila` | ARTEFACTO |
| Ids sellados en las 100–108 | **131** | `pasada109_censo_cotas.json: 109-P2a.ids_totales` | ARTEFACTO |
| Negativos de la clase `SIRI-29` | **29** | `pasada109_clase_negativa.json: denominador_negativos` | ARTEFACTO |
| Estrato DIFÍCIL de `SIRI-29` | **11** | ídem `gate_134_dificiles` | ARTEFACTO |
| Positivos del oro ciego de la 108 | **55** | `pasada108_admision.py: NO_ARTEFACTO` | ARTEFACTO |
| Términos de `CAPAS` | **128** | nominación 3 de la 109 — 🔴 **NO re-derivado: la librería no se ejecutó** | HEREDADO A CIEGAS |
| Celdas con bytes Y familia | **1.712** | marcador de la 109 (`109-P6`, medido en `HEAD` de la 109) | **CORPUS** |
| Serie de ruido de la 109 | **49** | `pasada109_ruido_resultado.json: serie` ⇒ **la 110 publica #50** | ARTEFACTO |
| Puntero regional de las 5 fronteras | **562 · 4228 · 8789 · 12874 · 17379** | `pasada109_insercion_regional.json: puntero_110` | **CORPUS** |

Reglas de sellado vigentes: **(53, reconfirmada 79–109) SE SELLAN FORMAS, NO CIFRAS**; **(133)** cota como
**FRACCIÓN** si el denominador se conoce al sellar, **clase de DOS LADOS** si no. **(114)** prohibido predecir
sondas heredadas: se EJECUTAN. **(`3049-R8`)** séllense predicciones PARTIBLES. **(`retail` `65-R8`)** un
falsador debe ser la NEGACIÓN LÓGICA de su predicción. **(110)** toda comparación de filtros exige las DOS
direcciones. **(82)** lo que no se alcanza no existe o es privado, y se dice. **(124)** el id de ruido sale del
ARTEFACTO anterior, nunca del campo de `rotation.json` (**`travel: 23`, VEINTISIETE ids por debajo**).
**(116)** el denominador se RE-DERIVA, con su FILTRO y no con su NOMBRE. **(132)** clase negativa independiente
del instrumento, **(134)** y DIFÍCIL, **(135)** y con etiquetas que no escribió el instrumento juzgado.
**(136)** toda cota de fila, con su TASA BASE al lado. **(137, NUEVA)** y con la tasa base de LA OTRA
DIRECCIÓN, sobre denominador ≥ 10.

---

## `110-P1` — Nominación 1: LA OBLIGACIÓN 137 APLICADA HACIA ATRÁS, SOBRE LAS 18 COTAS DE FILA

Se releen los sobres `predictions_pasada104.md` … `108.md` y, para cada uno de los **18** ids que
`109-P2b` marcó como cota de FILA, se clasifica: **(a)** ¿acota UNA sola dirección del error (sólo FN, o sólo
FP, o una sola cola de un recuento) o las DOS?; **(b)** si acota una sola, ¿existe en ese mismo sobre un
denominador PUNTUABLE (≥ 10) para la dirección contraria? **Cero red.**

| id | cota sellada | **tasa base de SU dirección (ob. 136)** | **tasa base de LA OTRA (ob. 137)** |
|---|---|---|---|
| **`110-P1a`** | de las 18 cotas de fila, las que acotan **UNA SOLA dirección** son **≥ 0,60** (≥ 11 de 18) | 1 de 1 conocida con certeza (`109-P1a`) | denominador 18, **PUNTUABLE** |
| **`110-P1b`** 🥇🥇 | de esas cotas de una sola dirección, las que **SÍ tienen** denominador contrario ≥ 10 son **≤ 0,25** | 0 de 1 conocida (`109-P1a` tenía 3, no puntuable) | ídem, **PUNTUABLE** |
| **`110-P1c`** 🥇 | **≥ 1** de las 18 resulta acotar **las DOS direcciones** ya al sellarse — es decir, la 137 **no es nueva del todo** y alguna pasada la cumplió sin nombrarla | 🔴 no calculable al sellar: **se dice** | — |

**Falsador de `110-P1a`:** **< 0,60**. **Falsador de `110-P1b`:** **> 0,25** — y entonces la 137 estaba
mayormente cumplida y `109-D6` era un caso aislado, no un patrón. **Falsador de `110-P1c`:** **ninguna de las
18** acota las dos direcciones.

🔑 **`110-P1b` se sella en la dirección que me deja peor:** predigo que **casi ninguna** de mis propias 18
cotas podía cobrarse honestamente, lo que convierte a `109-D6` en deuda de cinco pasadas y no en un tropiezo.

## `110-P2` — Nominación 2: LA FÁBRICA DE NEGATIVOS, y es la primera vez que esta KB FABRICA su clase de prueba

`109-M1` demostró que **una aguja HOMÓNIMA produce clases negativas difíciles**, y `Patrón 164` ya sabe
reconocerlas (`total_count` alto con `DOMINIO_sí` = 0 en la primera página). La nominación 2 nombró tres
candidatas del plano del transporte: **`TRIAS`**, **`OJP`** y **`CIF`**. Se sondean **desnudas**, que es como
se sondeó `SIRI`. **Con red: `gh api search/repositories`.**

⚠️ **Advertencia declarada ANTES de medir, porque el marcador no debe descubrirla:** `CIF` **no es virgen** —
la 108 sondeó `ATOC CIF` (con contexto) y obtuvo **4 resultados, 3 de dominio** (`pasada109_tasa_base_v2.json:
por_aguja["ATOC CIF"] = [4, 3, 3]`). **La aguja desnuda `CIF` es otra consulta**, pero la familia no es nueva y
se dice.

| id | cota sellada | **tasa base de SU dirección (ob. 136)** | **tasa base de LA OTRA (ob. 137)** |
|---|---|---|---|
| **`110-P2a`** | **≥ 2 de las 3** agujas desnudas presentan la firma de `Patrón 164`: `total_count` **≥ 5.000** Y `DOMINIO_sí` **= 0** en la primera página | `SIRI` desnuda: 25.597 con `DOMINIO_sí` = 0 (1 de 1) | **dirección contraria = agujas que SÍ devuelven dominio: `ATOC CIF` 3/4, `DATEX II` 2/30, `IATA ONE Order` 1/2 ⇒ denominador 6 agujas de la 108, NO PUNTUABLE (< 10): se declara** |
| **`110-P2b`** 🥇🥇 | **≥ 1 de las 3** produce **≥ 10 negativos DIFÍCILES** (negativos que comparten ≥ 1 token con `VOCAB_PLANO` de `CAPAS`) | **11 de 29** lo hizo `SIRI` (1 de 1 aguja probada) | **contraria = positivos de dominio en el mismo lote; `SIRI` dio 1 de 30. Denominador del lote ≥ 30 por aguja ⇒ PUNTUABLE** |
| **`110-P2c`** | las 3 agujas juntas rinden **≥ 30 negativos** etiquetados a mano (sin exigir dificultad) | 29 de una sola aguja | denominador = resultados devueltos, **PUNTUABLE** |
| **`110-P2d`** 🥇 | **la otra dirección, sellada aparte en vez de ignorada: ≥ 1 de las 3 agujas devuelve también ≥ 1 repositorio de dominio NUEVO para la KB** | — | **16 nuevos dio la 109 desambiguando `SIRI`; 0 dieron las 8 obligadas** |

**Falsador de `110-P2a`:** **≤ 1** aguja presenta la firma. **Falsador de `110-P2b`:** **ninguna** llega a 10
difíciles — y entonces `SIRI` era un caso afortunado y **la fábrica no existe.** **Falsador de `110-P2c`:**
**< 30**. **Falsador de `110-P2d`:** **0** repositorios de dominio nuevos en las tres.

🔑 **`110-P2b` y `110-P2d` son las dos direcciones de la MISMA aguja**, y se sellan separadas a propósito:
una aguja puede ser buena fábrica de negativos **y** mal canal de descubrimiento, o las dos cosas, o ninguna.
**La 137 exige que no se cobre una sin haber mirado la otra.**

## `110-P3` — Nominación 3: `capa_de()` TÉRMINO A TÉRMINO, porque 11 de 11 no es un término malo sino un MÉTODO

Se re-deriva `VOCAB_PLANO` desde `pasada109_capas_lib.py` (que lo extrae por `ast` de `pasada106_capas.py`, sin
efectos) y se mide, término a término, el falso positivo que cada uno aporta sobre la clase `SIRI-29`.
**Cero red.**

| id | cota sellada | **tasa base de SU dirección (ob. 136)** | **tasa base de LA OTRA (ob. 137)** |
|---|---|---|---|
| **`110-P3a`** | de los términos de `CAPAS`, los que son **siglas de ≤ 5 caracteres** son **≥ 0,15** del vocabulario | 🔴 no calculable al sellar (el vocabulario no se ha ejecutado): **se dice** | — |
| **`110-P3b`** 🥇🥇 | **UN SOLO término** explica **≥ 0,80** de los 11 FP del estrato difícil: quitarlo deja el FP de `capa_de()` en **≤ 2 de 11** | **11 de 11 = 1,0000** es el FP actual de `capa_de()` sola | 🥇 **LA OTRA DIRECCIÓN, y aquí sí es puntuable: el FN de `capa_de()` sobre los 55 positivos del oro ciego. Denominador 55 ⇒ PUNTUABLE. Valor actual a re-derivar** |
| **`110-P3c`** 🥇 | quitar ese término **NO empeora** el FN: el FN de `capa_de()` sobre los **55** positivos **no sube ni un punto** respecto del actual | ídem, denominador 55 | **es literalmente la cláusula que la 137 añade, y se sella como predicción propia y falsable** |
| **`110-P3d`** | de las **10** candidatas nombradas a ojo por la nominación 3 (`siri, otp, h3, trias, crs, rms, ota, pms, gds, visa`), las que **realmente están** en `VOCAB_PLANO` son **≤ 7** | 🔴 no calculable: **se dice** | 🔴 **denominador 10: está EN EL LÍMITE de la 137 y se declara COBRABLE A REGAÑADIENTES** |

**Falsador de `110-P3b`:** ningún término individual baja el FP a ≤ 2 (**el error está repartido**, y entonces
el problema es el método y no una sigla). **Falsador de `110-P3c`:** el FN **sube**, y entonces **quitar la
sigla compra precisión con recuperación** y hay que decirlo con el precio delante. **Falsador de `110-P3d`:**
**≥ 8** de las 10 están en el vocabulario.

🔑 **`110-P3b` y `110-P3c` son el par que `109-P1a` no selló.** Si `P3b` acierta y `P3c` falla, **el arreglo
es un desplazamiento de error, exactamente el que la 137 existe para detectar** — y esta pasada lo sabría
*antes* de publicar la receta, no una pasada después.

## `110-P4` — Nominación 4: UN DENOMINADOR CADUCA, Y SE SEPARA SEGÚN QUÉ LO RESPALDA

`109-P6` mostró que la 108 **invalidó su propio denominador al escribir**. La hipótesis que esta pasada sella
es más fina que la nominación: **no caducan todos, caducan los que cuentan el CORPUS.** Un denominador
respaldado por un ARTEFACTO congelado no puede moverse; uno respaldado por los ocho ficheros de contenido se
mueve cada vez que una pasada escribe. **Cero red: `git show <sha>:<fichero>`.**

| id | cota sellada | base |
|---|---|---|
| **`110-P4a`** | los **5** denominadores de la tabla de arriba con respaldo **ARTEFACTO** (18, 131, 29, 11, 55) → **EXACTAMENTE 0** difieren al re-derivarse en `HEAD` | artefactos congelados: *deberían* cuadrar los cinco |
| **`110-P4b`** 🥇🥇 | el denominador con respaldo **CORPUS** (**1.712** celdas con bytes Y familia) → **DIFIERE** en `HEAD`, porque la 109 publicó 7 filas nuevas | **1.710 → 1.712 entre el sello y el contenido de la 108** (1 de 1) |
| **`110-P4c`** | de las pasadas **100–108**, aquellas en que un denominador de corpus cambia entre el commit de su SELLO y el de su CONTENIDO son **≥ 3** de 9 | 1 de 1 medida (la 108) |
| **`110-P4d`** | en **todos** los casos de `110-P4c` el cambio es un **AUMENTO** (la pasada añadió, no quitó) | 1 de 1 aumento (+2) |

**Falsador de `110-P4a`:** **≥ 1** de los cinco difiere — y entonces *ni los artefactos son estables* y el
traspaso está peor de lo que la 109 creyó. **Falsador de `110-P4b`:** **1.712 sigue siendo 1.712**, y entonces
la 109 no tocó el corpus contado y la distinción artefacto/corpus **no predice nada**. **Falsador de
`110-P4c`:** **≤ 2** de 9. **Falsador de `110-P4d`:** **≥ 1** caso es una DISMINUCIÓN.

🔑 **`110-P4a` y `110-P4b` se sellan en direcciones OPUESTAS sobre la misma pasada**, que es la única forma de
que la distinción *artefacto vs corpus* signifique algo: si ambas aciertan, la regla *«publíquese todo
denominador con el SHA en que se midió»* pasa de propuesta a medida, **y se puede acotar a los de corpus en
vez de cargarla sobre todos.**

## `110-P5` — Las OCHO consultas obligadas (obligación 114: se EJECUTAN)

| id | cota sellada | base |
|---|---|---|
| **`110-P5a`** | las **4 regionales** devuelven **0** repositorios nuevos de dominio | **10 pasadas consecutivas en 0** |
| **`110-P5b`** | las **4 globales** devuelven **0** repositorios nuevos de dominio | **3 pasadas consecutivas en 0** |
| **`110-P5c`** 🥇 | **la otra dirección (ob. 137), y por eso se estrena esta sub-cota: ≥ 1 de las 8 devuelve al menos un hecho de MERCADO publicable** (cifra, regulación o actor con fuente), aunque devuelva 0 repositorios | **las 8 de la 109 dieron 0 repos y SÍ dieron la ficha regional entera de las cuatro regiones** |

🔑 **Se sella la CONTINUACIÓN de la saturación, que es la predicción aburrida y la honesta.** **Falsador de
`110-P5a`/`110-P5b`: ≥ 1 repositorio nuevo de dominio**, y entonces el canal NO está agotado. **Falsador de
`110-P5c`:** las 8 no dan **ningún** hecho de mercado publicable — y entonces el canal está agotado **en las
dos direcciones** y hay que cambiar las consultas, no sólo declararlas saturadas.

📌 **`110-P5c` es la obligación 137 aplicada a la medida más repetida de esta KB:** diez pasadas declarando
«0 repositorios» sin acotar nunca lo que el mismo canal **sí** rinde.

---

## Lo que este sobre NO promete

- **La nominación 5** (`openTdataCH/siri-sx` y `hfjelstad/Profile_Documentation_SIRI`, sin concesión en 20
  nombres × 2 ramas): **lo que falta es que el emisor conceda.** Se re-declara, no se promete.
- **La nominación 6** (ceguera de la API sobre los 236 de `99-M3`): **decimotercera pasada sin medir.**
  Declarada como no intentada, no como hueco ajeno.
- **Las nominaciones 7 y 8** (`camara.leg.br` / `senado.leg.br` / `*.europa.eu`, y la licencia propia de
  `gmilano/travel-kb`, **trigésima octava pasada**) son **bloqueo de ENTORNO y decisión del dueño**. Se
  re-declaran sin gastar esfuerzo.
- **El puntero regional** (desfase 0, **diez pasadas**) está CERRADO y **no se predice**: se vuelve a medir
  dentro del insertador porque es un control, no una predicción.
- **La serie de ruido NO se predice** (obligación 114): se ejecuta, y el id sale de `serie`=49 del artefacto de
  la 109 ⇒ **#50**, nunca del campo `travel` de `rotation.json` (**23**, veintisiete ids por debajo).
