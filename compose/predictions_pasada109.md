# Sobre de predicciones — pasada 109 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda literal la precisión de la
93–108: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él no se conocen ni las
convenciones ni el fichero donde se escribe el sello.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR, Y SE DECLARA EN VEZ DE QUE LO DESCUBRA EL MARCADOR:** se **LEYERON**
(`cat`, `sed -n`, `grep`, `json.load`) el marcador de la 108, sus nominaciones, `Patrón 163`,
`pasada108_oro_ciego.py`, `pasada108_admision.py`, `pasada108_locus7.py/.json`,
`pasada108_serie_ruido.py/.json` y `pasada108_insercion_regional.py`. **Leer un artefacto no es ejecutar una
sonda.** No se ejecutó ningún instrumento, ni nuevo ni heredado: **cero red y cero sondas antes de este sello.**

## 🥇🥇🥇 LA OBLIGACIÓN QUE ESTA PASADA ESTRENA, Y ES LA NOMINACIÓN 2 DE LA 108

⇒ **OBLIGACIÓN 136, estrenada aquí: toda cota sobre una propiedad de FILA se sella JUNTO A SU TASA BASE, y si
la tasa base no es calculable al sellar, se dice.** Razón, con tres casos y no uno: `89-P1` de `retail` (clase
residual en la taxonomía), `107-P1b` (clase negativa trivialmente separable) y `108-P3b` (**tasa base 0,8704
contra un bar de 0,20 — regalado por un factor de 4,35**). 🔑 **Las tres son la misma falta: no medir la tasa
base antes de sellar la cota.** **Abajo, cada cota lleva su columna `tasa base` y el FACTOR que debe batir.**

## 🥇🥇 Y LA TRAMPA QUE ESTE SOBRE DECLARA ANTES DE QUE LA DESCUBRA EL MARCADOR

La nominación 1 ordena aplicar `Patrón 163`: añadir 17 términos a `DOMINIO` y re-medir, **con el control
obligatorio sobre «los 98 resultados de las seis agujas de la 108, que son un lote INDEPENDIENTE»**.

🔴 **Ese lote NO es independiente de la receta, y se dice aquí y no después.** Cuatro de los 17 términos —
**`atoc`, `cif`, `siri`, `datex`** — y además `transxchange` y `netex` **SON LOS NOMBRES DE LAS AGUJAS QUE
PRODUJERON ESE LOTE** (`ATOC CIF`, `SIRI`, `TransModel`, `DATEX II`). Una descripción devuelta por la aguja
`DATEX II` contiene «DATEX» con probabilidad altísima **por construcción de la consulta, no por dominio.**
🔑 **Medir la mejora ahí es medir que una consulta devuelve lo que se le pidió.** Por eso `109-P1c` se sella
**PARTIDA**: la variante contaminada se mide pero **NO SE COBRA**, y la que se cobra es la **DESCONTAMINADA**
(los 17 términos MENOS los seis nombres de aguja).

---

## Denominadores conocidos AL SELLAR (obligación 133), todos a RE-DERIVAR (obligación 116)

| Denominador | Valor al sellar | Fuente (artefacto, leído) |
|---|---|---|
| Filas del oro ciego de la 108 | **58** | `pasada108_oro_ciego.json` (lista) / `pasada108_admision.py: assert 58` |
| Positivos de oro (58 menos 3 `api-evangelist/*`) | **55** | `pasada108_admision.py: NO_ARTEFACTO` |
| Negativos de oro | **3** | ídem — 🔴 **denominador 3: lo que se mida sobre él se DECLARA, no se cobra** |
| Resultados devueltos por las seis agujas de la 108 | **98** | `intel/trends.md` / `pasada108_ruido_resultado.json: sondas[].devueltos` |
| Celdas con bytes Y familia | **1.710** | `pasada108_locus7.json: denominador_bytes_y_familia` |
| Celdas < 500 B | **12** | `pasada108_locus7.json: 108-P3a.peq` |
| Serie de ruido de la 108 | **48** | `pasada108_ruido_resultado.json: serie` ⇒ **la 109 publica #49** |

Reglas de sellado vigentes: **(53, reconfirmada 79–108) SE SELLAN FORMAS, NO CIFRAS**; **(133)** cota como
**FRACCIÓN** si el denominador se conoce al sellar, **clase de DOS LADOS** si no. **(114)** prohibido predecir
sondas heredadas: se EJECUTAN. **(`3049-R8`)** séllense predicciones PARTIBLES. **(`retail` `65-R8`)** un
falsador debe ser la NEGACIÓN LÓGICA de su predicción. **(110)** toda comparación de filtros exige las DOS
direcciones. **(82)** lo que no se alcanza no existe o es privado, y se dice. **(124)** el id de ruido sale del
ARTEFACTO anterior, nunca del campo de `rotation.json`. **(116)** el denominador se RE-DERIVA, con su FILTRO y
no con su NOMBRE. **(132)** clase negativa independiente del instrumento, **(134)** y DIFÍCIL, **(135)** y con
etiquetas que no escribió el instrumento juzgado. **(136, NUEVA)** toda cota de fila, con su TASA BASE al lado.

---

## `109-P1` — Nominación 1: APLICAR `Patrón 163`, que ya viene con su lista y su línea de código

**Parche sellado, los tres puntos del patrón:** (1) añadir a `DOMINIO` los 17 términos
`bus, coach, timetable, transport, tube, metro, stop, route, departure, arrival, tnds, transxchange, netex,
siri, datex, atoc, cif`; (2) partir por CamelCase con `re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', slug)` antes de
normalizar (`108-D1`); (3) componer **en OR**: `admite = pertenece_v2(slug,desc) or capa_de(slug,desc)`.
**El oro son las MISMAS 58 filas, con las MISMAS etiquetas** (`NO_ARTEFACTO` = los tres `api-evangelist/*`),
reconstruidas en código desde `pasada108_admision.py`, **no re-etiquetadas a ojo esta pasada.**

| id | cota sellada | **tasa base (ob. 136)** | factor a batir |
|---|---|---|---|
| **`109-P1a`** 🥇🥇🥇 | falso negativo del compuesto sobre los 55 positivos **< 0,10** | **0,1636** = la unión SIN el parche, ya medida por `Patrón 163`; y 0,3636 = `pertenece()` sola | **1,64×** sobre la unión |
| **`109-P1b`** | falso positivo del compuesto sobre los negativos **= 0** | 0/3 en los dos filtros de la 108 | 🔴 **DENOMINADOR 3: SE DECLARA, NO SE COBRA** |
| **`109-P1c`** 🥇 | **control descontaminado** sobre los 98: `DOMINIO_sí` del compuesto **sin los 6 nombres de aguja** ≥ **14** de 98 | **7 de 98 = 0,0714** (`pertenece()` sola, `108-P2a`) | **2×** |
| **`109-P1d`** | variante **contaminada** (los 17 términos completos) sobre los 98 | 7 de 98 | ⚠️ **SE MIDE Y SE IMPRIME, NO SE COBRA** (contaminación declarada arriba) |

**Falsador de `109-P1a`:** el falso negativo del compuesto es **≥ 0,10**. **Falsador de `109-P1c`:** `DOMINIO_sí`
descontaminado **≤ 13**. **Cero red: los dos lotes están en artefactos.**

## `109-P2` — Nominación 2: CENSO DE LAS COTAS SELLADAS EN LAS 100–108 (la obligación 136, medida sobre sí misma)

Se barren `compose/predictions_pasada100.md` … `108.md` y se cuenta cada id `1NN-P[0-9][a-z]?` con el texto de
su cota. **Cero red.**

| id | cota sellada | **tasa base (ob. 136)** |
|---|---|---|
| **`109-P2a`** | de los ids sellados en las 100–108, los que expresan su cota como **TASA** (`0,NN` o `%`) son **≥ 0,40** del total | no calculable al sellar: **se dice** |
| **`109-P2b`** 🥇 | de esos ids-tasa, los que además acotan una propiedad **DE FILA** (y por tanto caen bajo la 136) son **≥ 8** | 1 conocido con certeza (`108-P3b`) |

**Falsador de `109-P2a`:** la fracción es **< 0,40**. **Falsador de `109-P2b`:** son **≤ 7**.

## `109-P3` — Nominación 5: EL LOCUS 7, DÉCIMOCUARTA PASADA, Y ESTA VEZ **CON RED**

La 108 dejó la pregunta bien puesta: *de las 12 celdas < 500 B, ¿cuántas tienen un fichero de concesión que
CONTIENE una URL **al abrirlo**?* **`URL en la fila` tiene tasa base 0,8704 y no distingue nada; `URL en la
CELDA` dio 0 de 12.** El canal nuevo es **el FICHERO**, y cuesta un puñado de peticiones a `raw`.

| id | cota sellada | **tasa base (ob. 136)** |
|---|---|---|
| **`109-P3a`** | las 12 celdas resuelven a **MENOS de 12** pares `(repo, fichero)` distintos — **clase `[4, 10]`** | 🔴 se sella como CLASE porque **no se derivó**: tres celdas citan el mismo sha `4bbeba0e466d` (leído, no contado) |
| **`109-P3b`** 🥇🥇 | de los ficheros distintos **alcanzados a HTTP 200**, los que CONTIENEN una URL son **≥ 0,50** | **0,0000** = URL en la celda (`108-P3b` honesto) |
| **`109-P3c`** | **≥ 1** de los ficheros distintos **no se alcanza** (404 / rama / renombrado) | 🔴 no calculable: **se dice** |

**Falsador de `109-P3a`:** el recuento cae **fuera de `[4, 10]`** (12 distintos, o ≤ 3). **Falsador de
`109-P3b`:** **< 0,50**. **Falsador de `109-P3c`:** **los alcanza todos** (y entonces se dice que la 109 se
equivocó esperando pérdidas).

## `109-P4` — Nominación 4: DESAMBIGUAR `SIRI`, porque la norma existe y la aguja no servía

`SIRI` dio **`total_count` = 25.597 con `DOMINIO_sí` = 0 en la primera página** — la firma de homonimia de
`Patrón 164`. Variantes selladas: **`SIRI NeTEx`**, **`SIRI-SX`**, **`SIRI realtime transport`**.

| id | cota sellada | **tasa base (ob. 136)** |
|---|---|---|
| **`109-P4a`** | **≥ 2 de las 3** variantes dan `total_count` **< 5.000** | 25.597 con la aguja desnuda |
| **`109-P4b`** | las 3 variantes juntas dan **≥ 1** repo de dominio **NUEVO** para la KB | **2 nuevos de 98** en la 108; **34** en la 107 |
| **`109-P4c`** | **≥ 1** de las 3 confirma la firma de `Patrón 164` al revés: `total_count` < 5.000 **Y** `DOMINIO_sí` ≥ 1 | — |

**Falsador de `109-P4a`:** **≤ 1** variante baja de 5.000. **Falsador de `109-P4b`:** **0** nuevos.

## `109-P5` — Las OCHO consultas obligadas (obligación 114: se EJECUTAN)

| id | cota sellada | base |
|---|---|---|
| **`109-P5a`** | las **4 regionales** devuelven **0** repositorios nuevos de dominio | **9 pasadas consecutivas en 0** |
| **`109-P5b`** | las **4 globales** devuelven **0** repositorios nuevos de dominio | **2 pasadas consecutivas en 0** |

🔑 **Se sella la CONTINUACIÓN de la saturación, que es la predicción aburrida y la honesta.** **Falsador: ≥ 1
repositorio nuevo de dominio en cualquiera de las dos mitades**, y entonces el canal NO está agotado.

## `109-P6` — Nominación 6: RE-DERIVAR TODO DENOMINADOR HEREDADO, y la predicción va EN CONTRA del precedente

La 108 heredó «649 celdas» y re-derivó **1.710**: *un acierto y una refutación separados sólo por qué cifra va
debajo de la raya*. Esta pasada hereda **cuatro** (58, 98, 12, 1.710) y los re-deriva los cuatro.

| id | cota sellada | **tasa base (ob. 136)** |
|---|---|---|
| **`109-P6`** | **EXACTAMENTE 0 de los 4** difieren al re-derivarse | 🔴 **1 de 1 difirió en la 108 — la tasa base es 1,0000 y esta cota la contradice de frente** |

🔑 **Es la predicción más expuesta del sobre y se sella así a propósito:** tres de los cuatro denominadores los
re-derivó la propia 108, de modo que *deberían* cuadrar; si alguno no cuadra, **el fallo está en el traspaso y
no en la aritmética**, que es justo lo que la nominación 6 quiere saber. **Falsador: ≥ 1 difiere.**

---

## Lo que este sobre NO promete

- **La nominación 3** (clase negativa difícil sobre las 32 fichas de marketing de la 106) **no se sella**: la
  obligación 132 y la 134 exigen comprobar independencia **y** dificultad **en código antes de sellar**, y este
  sobre se cierra sin haberlo hecho. **Se declara como no intentada, no como hueco ajeno.**
- **La nominación 7** (ceguera de la API sobre los 236 de `99-M3`): **duodécima pasada sin medir.** Declarada.
- **Las nominaciones 8 y 9** (`camara.leg.br` / `senado.leg.br`, y la licencia propia de `gmilano/travel-kb`,
  **trigésima séptima pasada**) son **decisión del dueño**, no de esta pasada. Se re-declaran sin gastar esfuerzo.
- **La serie de ruido NO se predice** (obligación 114): se ejecuta, y el id sale de `serie`=48 del artefacto de
  la 108 ⇒ **#49**, nunca del campo `travel` de `rotation.json` (**23**, veintiséis ids por debajo).
