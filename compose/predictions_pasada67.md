---
industry: travel
region: Global
updated: 2026-12-14
---

# Sobre sellado — pasada 67

**Sellado el 2026-12-14T15:4xZ (véase el sello real abajo), ANTES de la primera llamada a `WebSearch` y
ANTES de la primera a `search/repositories`.** Copia fuera del repositorio verificada con `cmp`.

**Nominación heredada de la pasada 66 (§ «NOMINACIÓN PARA LA PASADA 67»), literal:** *un solo valor
normativo, un solo emisor, y N repositorios AGUAS ABAJO que vendorizan una copia de ese valor dentro de su
propio árbol — ¿siguen diciendo lo que dice el emisor, y la divergencia crece con el tiempo transcurrido
desde la copia?*

## 0. DADOS — medidos ANTES de sellar, por bytes, y por tanto NO son predicciones

Leídos con `git cat-file` sobre clones `--filter=blob:none --no-checkout`. **Ningún canal de búsqueda
usado.** Se publican como GIVENS para que no se puedan apuntar como aciertos.

| id | Hecho medido antes de sellar |
| --- | --- |
| `G1` | Emisor [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) `HEAD` = `d8d1ca110acc77bdaaeebdd2a6a480266970eeb6`, **empujado el 2026-12-14T13:56:43+01:00** (vivo, se mueve a diario) |
| `G2` | Emisor `opentraveldata/optd_por_public.csv` = **13.260.765 B / 20.950 filas de datos / 51 columnas**, `sha256₂₄ f84ba153d6ad3edf0d18f854` |
| `G3` | Emisor `opentraveldata/optd_airline_best_known_so_far.csv` = **201.138 B / 1.336 filas / 18 columnas**, `sha256₂₄ 3e07f4310709c22d37a59eee` |
| `G4` | Consumidor [`benct/iata-utils`](https://github.com/benct/iata-utils) `HEAD` = `9d95673c23baaa318db2fa2c3088e82f87be3c53`, **2024-06-21T11:52:47+02:00**; los dos ficheros vendorizados se tocaron por última vez el **2024-06-21T11:25:54+02:00** |
| `G5` | Copia `data/optd_por_public.csv` = **12.577.584 B / 20.713 filas**, `sha256₂₄ d10810e767c7c8d8f7fb7ef5`; copia `data/optd_airline_best_known_so_far.csv` = **172.157 B / 1.180 filas**, `sha256₂₄ 8766666494b74c164c2c2627` |
| `G6` | **Las cabeceras son BYTE-IDÉNTICAS** entre emisor y consumidor en los dos ficheros; separador `^`; **0 filas con recuento de columnas erróneo** en los cuatro ficheros ⇒ **la rama (d) de la nominación NO se dispara para este consumidor: la identidad de origen ES detectable** |
| `G7` | El `README` del consumidor **documenta la URL `raw` del emisor sobre `master`**, no una versión fijada (`curl -o data/optd_por_public.csv https://raw.githubusercontent.com/.../master/opentraveldata/optd_por_public.csv`) ⇒ **la rama (a) NO se dispara: no es anclaje deliberado, es «cópiese lo último»**, y por tanto la divergencia SÍ es obsolescencia |
| `G8` | Licencia del consumidor: **MIT, «Copyright (c) 2018 Ben Tomlin»**; su `README` **sí** reconoce **CC-BY-4.0 sobre el dato de OPTD** |
| `G9` | Revisiones del fichero POR en el emisor: **3.332 commits** (`--follow`: **3.329**); del fichero de aerolíneas: **400** (`--follow`: **398**); **9.125 commits** en total; la serie del POR arranca el **2014-10-28** ⇒ **la rama (b) se declara: se usará `--follow` y se publica que se usó** |
| `G10` | **Clave unívoca medida, no supuesta:** `pk` es único en los dos ficheros de aerolíneas (1.336 / 1.180). En el POR, `iata_code` solo NO es clave (20.950 filas → 12.065 valores). `iata_code+location_type+geoname_id` es **único en la copia de 2024 (20.713/20.713)** y **NO en el emisor de hoy (20.950 → 20.949)** ⇒ **el fichero normativo VIGENTE del emisor contiene UNA colisión de clave que su propia copia de 2024 no tenía** |

## 1. Normalización declarada ANTES de medir (obligación 9)

- **Clave POR:** `(iata_code, location_type, geoname_id)`. **Clave aerolínea:** `pk`.
- **Comparación por FILAS EMPAREJADAS POR CLAVE, nunca por texto ni por orden de líneas** (rama (c) de la
  nominación).
- **Dos denominadores (obligación 5):** `clasificadas` = filas con clave única; `NO CLASIFICABLES` = filas
  cuya clave colisiona dentro de su propio fichero. Se publicará el **listado crudo y los primeros bytes de
  al menos una muestra** (obligación 4).
- **Simetría (obligación 2):** `solo_en_emisor` y `solo_en_consumidor` se cuentan como **columnas
  SEPARADAS**, jamás como un único «número de diferencias».
- **Una medida mide una sola cosa (obligación 3):** «fila cambiada» y «celda cambiada» son métricas
  distintas y se publican por separado; el recuento de celdas NO se mezcla con el de filas.
- **Subconjunto deliberado (rama (e)):** si el consumidor vendorizó filas filtradas, **eso no es
  divergencia**; se mide sobre la **intersección de claves** y se dice.

## 2. Instrumento decisivo: DATADO POR CONTENIDO

Para cada copia de consumidor se busca, en el histórico del PROPIO emisor, una revisión cuyo conjunto de
filas normalizado **coincida exactamente** con la copia. Tres desenlaces, declarados por adelantado:

- coincide con `HEAD` ⇒ **H1** (el consumidor sigue al emisor);
- coincide con una revisión histórica `R` de fecha `T` ⇒ **copia NO MODIFICADA, puro envejecimiento (H2)**,
  y además queda **DATADA por contenido**, con independencia de la fecha del commit;
- **no coincide con NINGUNA revisión** ⇒ **la copia fue MODIFICADA (H3)** y lo que hace falta no es un
  refresco sino una **reconciliación**.

**Rama indecidible pre-declarada sobre el instrumento:** 3.332 revisiones × 13 MB **no se pueden descargar**.
Se hará **ventana alrededor de la fecha del commit del consumidor** (±45 revisiones) y, si no hay
coincidencia, se ensancha una vez. **Si aun así no la hay, el resultado se publica como «no datado por
contenido dentro de la ventana medida», NO como «modificada»** — y se dice cuántas revisiones se miraron.

## 3. Predicciones

| id | Predicción falsable |
| --- | --- |
| `67-P1` | **Canal:** `search/code` **no** responderá consultas fuera del alcance de GitHub de esta sesión ⇒ el descubrimiento de consumidores caerá en `WebSearch` + `search/repositories`, y el total de repositorios vendorizadores distintos hallados será **≤ 12**, y se publicará como **SUELO, no como población**. *(Rama: si `search/code` sí responde en todo GitHub, se dice que el canal funcionó y el techo puede romperse.)* |
| `67-P2` | **El datado por contenido SE DISPARA:** la copia POR de `iata-utils` coincidirá, fila a fila, con **alguna revisión histórica** del emisor hallada **dentro de ±45 revisiones** del 2024-06-21 ⇒ **copia NO MODIFICADA** |
| `67-P3` | **H1 es FALSA y gana H2 (envejecimiento puro)** para este consumidor: divergencia > 0 y **atribuible íntegramente a cambios del lado del emisor** |
| `67-P4` | **La divergencia es ASIMÉTRICA y crece por arriba:** `solo_en_emisor` > `solo_en_consumidor` en **los dos** ficheros, **y** el número de claves presentes en AMBOS con ≥1 celda distinta será **MAYOR** que el número de filas añadidas ⇒ **el envejecimiento es sobre todo CHURN DE CAMPO EN SITIO, no alta de filas** |
| `67-P5` | **El churn está CONCENTRADO:** ≥ 50 % de las celdas cambiadas caerán en **≤ 5 de las 51 columnas** del POR, y **`page_rank` estará entre ellas** |
| `67-P6` | **CONDICIONAL de `67-P2`:** la revisión histórica que case **no** tendrá la colisión de clave de `G10` ⇒ **la colisión del fichero normativo vigente APARECIÓ DESPUÉS del 2024-06-21**. *(Si `67-P2` falla, `67-P6` queda UNDEFINED y así se publica.)* |
| `67-P7` | **CONDICIONAL de N ≥ 2:** entre los consumidores hallados, **≥ 1 vendoriza el dato de OPTD SIN reproducir la atribución CC-BY en ningún sitio** (ni `LICENSE`, ni `README`, ni manifiesto). *(Si N = 1, se publica como **INCONTESTABLE por población**, rama pre-declarada.)* |
| `67-P8` | **CONDICIONAL de N ≥ 2:** **LATAM dará 0 consumidores vendorizadores**, acompañado de su **control intra-región** (obligación 13) con > 0 repositorios ajenos; habrá **≥ 1 consumidor en EMEA**. *(Si N = 1, UNANSWERABLE y así se dice.)* |
| `67-P9` | **Puerta:** **0 placeholders reales**, ancla `^## Opportunities by region$` **exactamente 1**, subcadena laxa **> 36**, con **5 controles positivos y 3 negativos asertados ANTES** del escaneo del corpus, y los bloques de código cercado **excluidos** |
| `67-P10` | **Locus del defecto de sonda:** estará en el **emparejamiento de claves / filas** (claves duplicadas, separador `^`, celdas multivaluadas o codificación), **NO en la red** y **NO en la consistencia interna del sobre** |

## 4. AUDITORÍA DE CONSISTENCIA INTERNA (obligación 1 de la pasada 67 — NUEVA Y CENTRAL)

**Motivo:** la pasada 66 selló `66-P3` y `66-P5` siendo incompatibles; una estaba **garantizada a fallar**
antes de medir nada. La obligación se implementa aquí **como lista de pares, no como consejo**.

Se enfrentan las **45 parejas** de las 10 predicciones. Se declaran sólo las que tienen relación lógica; el
resto son independientes por construcción.

| Par | Relación | Veredicto |
| --- | --- | --- |
| `P2` ↔ `P3` | `P2` (copia no modificada) **implica** la atribución al emisor de `P3` | **COMPATIBLES, mutuamente sustentantes** — no contradictorias |
| `P2` ↔ `P6` | `P6` **presupone** que exista revisión que case | **DEPENDENCIA declarada**: si `P2` falla, `P6` se publica UNDEFINED, no «fallada» |
| `P3` ↔ `P4` | `P3` fija la causa, `P4` la forma | **COMPATIBLES** |
| `P4` ↔ `P5` | `P4` dice «hay mucho churn de celda», `P5` dice «ese churn está concentrado» | **COMPATIBLES**: una habla de VOLUMEN, la otra de DISPERSIÓN |
| `P1` ↔ `P7`, `P1` ↔ `P8` | `P7` y `P8` **presuponen** N ≥ 2, que `P1` no garantiza (`P1` sólo pone techo, no suelo) | **DEPENDENCIA declarada**: con N = 1 se publican UNANSWERABLE, rama pre-declarada |
| `P9` ↔ `P10` | `P10` dice que el defecto NO estará en la puerta; `P9` afirma que la puerta pasará | **COMPATIBLES** y además `P9` es el control de `P10` |
| `P2` ↔ `P10` | `P10` sitúa el defecto en el emparejamiento de claves, que es el instrumento de `P2` | ⚠️ **TENSIÓN, declarada y aceptada**: `P2` puede acertar y `P10` también si el defecto se caza y se corrige. **No son incompatibles**, pero si `P2` fallase POR un defecto de emparejamiento, el fallo se apuntaría a `P2` y el acierto a `P10`, y se diría así |
| `G10` ↔ `P6` | `G10` es DADO (medido antes), `P6` es la pregunta histórica | **Sin conflicto**: `P6` no reafirma `G10`, pregunta CUÁNDO apareció |

🔴 **Ninguna pareja es mutuamente excluyente ⇒ ninguna predicción está garantizada a fallar por
construcción. El sobre pasa la auditoría de consistencia interna.**

## 5. Celdas nombradas por adelantado que pueden quedar VACÍAS

- **«consumidor sin identidad de origen detectable»** (rama (d)): un CSV con las columnas renombradas del que
  no se pueda probar de qué emisor salió. **Para `iata-utils` ya se sabe que NO aplica (`G6`).**
- **«revisión que case fuera de la ventana»**: declarada en §2.
- **«N = 1»**: si el plano de vendorización resulta tener un solo consumidor, `67-P7` y `67-P8` son
  **UNANSWERABLE** y el resultado se publica **sin inflarlo**, igual que hizo la 66 con n=1 emisor.
- **«región sin ningún consumidor»**: se publicará con su control intra-región, nunca sola.

## 6. Lo que este sobre NO predice, dicho para que no se le apunte

No predice el tamaño del mercado, ni la licencia del emisor (ya medida: `R66-5` la fijó en **CC-BY-4.0** vía
`README`, sin fichero `LICENSE`), ni nada sobre los gemelos JSON/YAML de Amadeus, que la 66 marcó ⛔ como
corpus agotado.
