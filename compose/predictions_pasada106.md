# Sobre de predicciones — pasada 106 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda literal la precisión de la
93–105: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él no se conocen ni las
convenciones ni el fichero donde se escribe el sello. Lo que de verdad se sella es **el canal de medida**: al
escribir este byte **no se ha tocado ninguna consulta, ninguna URL de repositorio y ninguna API**. Lo único
ejecutado antes es la **obligación 130**, que es cero red y sobre ficheros propios (`106-M1`).

🔴 **LA CORRECCIÓN QUE ESTA PASADA APLICA, Y ES LA DEUDA DE LA 103, LA 104 Y LA 105: EL BAR REGALADO.** La 105
cerró con `105-P4c` **sellado en ≥ 11 y medido en 86** — un bar cumplido 7,8 veces que no midió nada, y era la
**tercera pasada seguida** con el mismo vicio (`104-D5`). ⇒ Aquí, donde una cota pueda clarearse sola, **se dice
ANTES de medir y se marca ⚠️ VACÍA de antemano**, y **no se le concede la categoría de ACIERTO aunque la cifra
la cumpla**. `106-P1a` nace declarada vacía por eso.

🔴 **Y LA FRONTERA NUEVA DE ESTA PASADA, QUE ES UN DEFECTO DE LA PROPIA OBLIGACIÓN 130 (`106-D1`).** En su
**primera ejecución** la obligación 130 devolvió `DISJUNTOS: true` en **dos de las tres parejas** — y era
**vacuo**: el conjunto B se leía de `pasada105_falso_negativo.json`, **que guarda CIFRAS y no items**, así que
`|B| = 0`. 🔑 **La obligación que existe para que un solapamiento no pase inadvertido pasó porque un lado
estaba vacío.** Familia exacta de `105-D5` y `89-D8`: **la FORMA del resultado no se comprobó.** ⇒ Arreglado
**antes de sellar** con (a) B **re-derivado del fichero vivo** con el enumerador de la 105 (obligación 116),
(b) un **control positivo** en la propia obligación —una pareja que DEBE intersectar— y (c) un campo
`VEREDICTO_LEGIBLE` que **anula** la disyunción cuando un lado es vacío. **Obligación 131, estrenada aquí:
una aserción de disyunción con un lado vacío NO ES UNA MEDIDA, y debe anularse, no reportarse.**

Reglas de sellado vigentes, heredadas: **(53, reconfirmada 79–105) SE SELLAN FORMAS, NO CIFRAS** — donde se
sella una cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN** (obligación 114).
**(`3049-R8`) Séllense predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA
DE SU PREDICCIÓN.** **(110) Toda comparación de filtros exige las DOS direcciones.** **(82)** lo que no se
alcanza **no existe o es privado**, y se dice. **(124)** el id de ruido sale del ARTEFACTO anterior, nunca del
campo de `rotation.json`. **(116)** el denominador se RE-DERIVA, nunca se hereda de prosa.

---

## `106-M1` — Obligación 130, ejecutada ANTES del sello (cero red)

Artefacto: `compose/pasada106_obligacion130.json`. Los tres conjuntos contra los que esta pasada mide:

| Conjunto | Qué es | Tamaño MEDIDO |
|---|---|---|
| **A_CC** | slugs distintos en líneas con etiqueta CC, los 8 ficheros | **77** |
| **B_824** | filas de tabla con slug en `repos/foundations.md`, re-derivadas | **824** |
| **C_86** | eje de artefacto de la 105 (`pasada105_canal_resultado.json`) | **86** |

| Pareja | Intersección | Disjuntos | ¿Veredicto legible? |
|---|---|---|---|
| A_CC ∩ B_824 | **57** (Jaccard 0,0675) | **NO** | ✅ sí |
| A_CC ∩ C_86 | **0** | sí | ✅ sí |
| B_824 ∩ C_86 | **0** | sí | ✅ sí |

🔴 **CONSECUENCIA DIRECTA SOBRE EL DISEÑO DE ESTA PASADA, y por eso la obligación existe: `B_824` NO PUEDE
SERVIR DE CLASE NEGATIVA PARA `106-P1`,** porque **57 de los 77** del conjunto A viven dentro de él. La clase
negativa de esta pasada es **`C_86`**, que sale disjunta **con veredicto legible en las dos parejas**.
🔑 **Y la cifra que cambia el sello: la cota publicada en `105-D4` era «≥ 25 slugs en líneas con etiqueta CC»;
medido son 77, es decir 3,1× la cota.** Por eso `106-P1a` se declara **VACÍA antes de medir** en lugar de
cobrarse como acierto.

---

## `106-P1` — Nominación 1: re-barrido de familias CC sobre TODO el corpus con el lector extendido

Instrumento heredado: `compose/pasada105_lector_extendido.py` (se **ejecuta**, no se predice). Canal: bytes de
`raw.githubusercontent.com`, 18 grafías × 2 ramas.

- **`106-P1a` ⚠️ DECLARADA VACÍA ANTES DE MEDIR.** *El denominador de slugs con etiqueta CC es ≥ 25*
  (`105-D4`). **Medido ya en 77 por `106-M1`: el bar está cumplido 3,1× al sellar y NO MIDE NADA.** Se escribe
  para dejar constancia de que se vio venir, **no se puntúa como ACIERTO.** Falsador: < 25.
- **`106-P1b` 🥇 LA PREDICCIÓN DE VERDAD.** *De los slugs con etiqueta CC cuya concesión sea **legible por
  bytes**, la fracción que **CAMBIA de familia** al releerla con el lector extendido es **≥ 0,33***
  — que es **1 de 3 = 0,33**, la **única tasa que la 105 midió** (`105-P3b`), y se sella **contra ella y no
  contra una cota cómoda**. 🔑 **No es un bar regalado y se argumenta por qué: la 105 midió ese 1 de 3 sobre
  filas PRE-SELECCIONADAS por sospecha de tamaño; aquí el denominador son los 77 SIN ese filtro, de modo que lo
  esperable es una tasa MENOR.** Falsador: **< 0,33**.
- **`106-P1c`** *Al menos una fila publicada con familia CC resulta ser **NO COMERCIAL** (`CC-BY-NC` / `-ND`) al
  releerla.* Clase: **unidades** (1–9). Falsador: **0**.
- **`106-P1d`** *El lector extendido deja ≥ 1 slug del conjunto A **sin concesión legible** tras las 36 sondas*
  (obligación 82: no existe **o es privado**). Falsador: 0 — es decir, los 77 legibles.

## `106-P2` — Nominación 5: concentración de *owner* como filtro de ruido (CERO RED)

Denominador: los **86** de `pasada105_canal_resultado.json`. Las dos direcciones son obligatorias (110).

- **`106-P2a`** *Un corte «≥ 2 repos del mismo owner en el mismo barrido» descarta **≥ 34 de 86***, que es la
  cifra **publicada** de concentración de los cinco mayores owners (**34 de 86 = 0,395**). Falsador: **< 34**.
- **`106-P2b` 🥇 LA DIRECCIÓN QUE DECIDE.** *Frente a un piso de estrellas, el corte por owner **tira MENOS
  inventario real**,* donde «inventario real» = filas que pasan `pertenece()`. Falsador: **el piso de estrellas
  tira igual o menos que el corte por owner.** 📌 **Partible: `P2a` puede acertar y `P2b` fallar, y entonces la
  lección es que la concentración existe pero no sirve de filtro.**

## `106-P3` — Nominación 2: pertenencia por CAPA sobre las 824 filas (CERO RED)

`Patrón 154` propone **capas**: ruteo · geo · GTFS/NeTEx/GBFS · documento · pago · PMS/OTA/GDS.

- **`106-P3a`** *Un clasificador por capa recupera un número **NO NULO** de las **670** que `pertenece()`
  rechaza, y la cifra cae en la clase **DECENAS (10–99)**.* **Falsador, y es de DOS LADOS a propósito: 0
  recuperadas, o ≥ 100.** 🔑 **El lado alto es el que importa: un «filtro» que recupera cientos no es un
  filtro, es un pase libre, y ese resultado REFUTA la nominación en vez de confirmarla.**
- **`106-P3b`** *Los falsos positivos del clasificador por capa sobre `C_86` —la clase negativa **disjunta con
  veredicto legible** de `106-M1`— son **≤ 16**,* que es **0,1875 × 86** con la tasa de falso positivo de
  dominio **publicada** (3 de 16 = 0,1875). Falsador: **> 16**.

## `106-P4` — Las ocho consultas obligadas

- **`106-P4a`** *Las **4 consultas REGIONALES** devuelven **0 repositorios nuevos** verificables*
  (`105-P4a` midió **0**; sería la saturación regional consecutiva de esta KB). Falsador: **≥ 1**.
- **`106-P4b`** *Las consultas **GLOBALES** devuelven **≥ 1** repositorio nuevo que pase `pertenece()` **y**
  cuya licencia se lea **del fichero**.* Falsador: **0**. 📌 **Separadas a propósito: `105` ya midió que
  regional y global son DOS CANALES y no uno.**
- **`106-P4c`** *Al menos una región devuelve **prensa sectorial y ningún repositorio**, y **se escribe como
  hueco informado** en lugar de callarse.* Falsador: las cuatro regiones devuelven repositorios.

## Sondas heredadas que se EJECUTAN (obligación 114, prohibido predecirlas)

- `compose/pasada106_serie_ruido.py` — id **derivado en código** del artefacto de la 105 (`serie` = 45 ⇒ **46**).
  **NO del campo `travel` de `rotation.json` (= 23, 23 ids por debajo).**
- `compose/pasada106_puerta.py` — con sus controles positivo y negativo leídos antes de todo veredicto.
- `compose/pasada106_insercion_regional.py` — **re-mide las cinco fronteras en el fichero vivo** y **no suma
  líneas** (`103-D10`). Puntero heredado a comprobar: **562 · 4145 · 8608 · 12597 · 16995**.
- `compose/pasada105_lector_extendido.py` — el lector, tal cual.

## Lo que esta pasada NO va a poder cerrar, dicho ahora

- **Nominación 3** (`camara.leg.br` / `senado.leg.br`): **bloqueo de configuración del entorno**, no de código.
  Decisión del dueño. **No se gasta esfuerzo en ella.**
- **Nominación 6** (locus 7, el mapa que apunta fuera del repositorio): **sin instrumento, décima pasada.**
  Declarado, no prometido.
- **Nominación 8** (licencia propia de `gmilano/travel-kb`): **trigésima cuarta pasada.** Bloqueo nombrado.
