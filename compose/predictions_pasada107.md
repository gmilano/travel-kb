# Sobre de predicciones — pasada 107 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda literal la precisión de la
93–106: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él no se conocen ni las
convenciones ni el fichero donde se escribe el sello. Lo que de verdad se sella es **el canal de medida**: al
escribir este byte **no se ha tocado ninguna consulta, ninguna URL de repositorio y ninguna API**. En esta
pasada **no se ejecuta nada antes del sello**, ni siquiera cero-red: la 106 ejecutó la obligación 130 antes de
sellar y eso obligó a declararla como `106-M1`; aquí el sello va primero y limpio.

🔴 **LA DEUDA QUE ESTA PASADA HEREDA ES LA CALIBRACIÓN DE LAS COTAS, Y ES NOMINACIÓN 5 DE LA 106.** `106-P3a`
se selló como **«clase DECENAS (10–99)»** y se refutó por **7 unidades sobre un borde de 99** con denominador
**670** — es decir, se refutó por el lado alto una cifra (**106**, el **15,8 %**) que la interpretación atada al
sello llamaba *«un pase libre»* y que no lo es. **El error fue mío y fue de calibración: sellé una MAGNITUD
ABSOLUTA contra un denominador que ya conocía al sellar.** ⇒ **OBLIGACIÓN 133, estrenada aquí: cuando el
denominador se conoce en el momento de sellar, la cota se expresa como FRACCIÓN de ese denominador y se escribe
al lado su equivalente en unidades. Sólo cuando el denominador NO se conoce al sellar se admite una clase de
magnitud, y entonces la clase se sella de DOS LADOS.** Las cinco predicciones de abajo la cumplen y cada una
imprime su denominador.

🔴 **Y LA OTRA DEUDA, CUARTA PASADA CONSECUTIVA: EL BAR REGALADO** (`104-D5`, `105-P4c`, `106-P1c`). La 106 lo
volvió a cometer **en el mismo sobre cuyo párrafo de apertura lo declaraba como deuda**: `106-P1c` selló *«≥ 1
fila CC resulta NO COMERCIAL»*, midió **7** y **descubrió CERO**, porque las siete ya estaban publicadas como NC
por esta misma KB. ⇒ Aquí, **`107-P5c` nace declarada ⚠️ VACÍA, antes de medir**, y **no se le concederá la
categoría de ACIERTO aunque la cifra la cumpla**. Y `107-P5b` **sube el bar de la 106 de `≥ 1` a `≥ 2` y le
añade DOS condiciones** (dominio y licencia leída del fichero), precisamente porque `≥ 1` ya se cumplió dos
pasadas seguidas.

Reglas de sellado vigentes, heredadas: **(53, reconfirmada 79–106) SE SELLAN FORMAS, NO CIFRAS** — donde se
sella una cifra se declara la **CLASE**, y desde la **133** como FRACCIÓN si el denominador se conoce.
**Prohibido predecir sondas heredadas: se EJECUTAN** (obligación 114). **(`3049-R8`) Séllense predicciones
PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU PREDICCIÓN.** **(110)** toda
comparación de filtros exige las DOS direcciones. **(82)** lo que no se alcanza **no existe o es privado**, y se
dice. **(124)** el id de ruido sale del ARTEFACTO anterior, nunca del campo de `rotation.json`. **(116)** el
denominador se RE-DERIVA, nunca se hereda de prosa. **(132)** una clase negativa debe ser independiente del
INSTRUMENTO, no sólo disjunta del ORO.

---

## Denominadores conocidos AL SELLAR (obligación 133)

Todos salen de artefactos de la 106, no de prosa, y **los cinco se RE-DERIVAN en código antes de puntuar**
(obligación 116). Si al re-derivarlos cambian, **manda el valor re-derivado y la cota se recalcula sobre él**,
dejándolo escrito.

| Denominador | Valor al sellar | Fuente (artefacto) |
|---|---|---|
| Filas de tabla con slug en `repos/foundations.md` | **824** | `pasada106_capas.json: denominador_filas` |
| De ellas, **RECHAZADAS** por `pertenece()` | **670** | `pasada106_capas.json: rechaza` |
| De esas 670, recuperadas por CAPA sola | **106** (0,1582) | `pasada106_capas.json: 106-P3a.recuperadas` |
| Filas con DOBLE concesión halladas por `106-D6` | **14** | `pasada106_cc_filas.json` |
| Secciones distintas entre las 670 rechazadas | **96** | `pasada106_capas.json: secciones_rechazadas` |

---

## `107-P1` — Nominación 1 (🥇🥇🥇): el filtro de RETENCIÓN compuesto, contra una clase negativa CONSTRUIDA

`pertenece()` detecta **0 de 32** del filler que la 106 auditó, y el corte por owner da **0,9412** de precisión
contra ese filler. La capa sola recupera **106 de 670 = 0,1582**. Se mide ahora el compuesto **capa ∨ sección**.

🔴 **Declaración de dependencia, dicha ANTES de medir y no después:** el canal «sección» se operacionaliza como
*«la sección retiene si al menos una de sus filas es ACEPTADA por `pertenece()`»* — es decir, **se apoya en
`pertenece()` como semilla POR SECCIÓN, no por fila**. Eso es culpabilidad por vecindario y **no es un canal
independiente de `pertenece()`**; es independiente del **léxico de capa**, que es lo que se compara. **Se sella
así, con la dependencia a la vista, en vez de llamarlo independiente y que lo descubra la puntuación.**

- **`107-P1a`** — el compuesto recupera **≥ 0,30 de las 670** (**≥ 201 filas**).
  **Falsador: < 0,30 (≤ 200).** No es regalado: la capa sola da 0,1582, así que el bar exige que la sección
  **casi duplique** lo que ya hay.
- **`107-P1b`** — la tasa de **FALSOS POSITIVOS** del compuesto sobre la clase negativa `N_107` es
  **≤ 0,1875** (la tasa de falso positivo de dominio ya publicada por esta KB). **Falsador: > 0,1875.**
- **`107-P1c`** — **GATE, no predicción:** `N_107` cumple la **obligación 132** verificada EN CÓDIGO — cada
  aguja que la construye comparte **CERO** tokens con `VOCAB_PLANO` (el léxico plano de las seis capas), con el
  mismo chequeo que `106-M3` estrenó. 🔴 **Si el gate no pasa, `107-P1b` se declara ILEGIBLE y NO se puntúa**,
  porque sería `106-D3` por tercera vez.

## `107-P2` — Nominación 2 (🥇🥇): la guardia de TAMAÑO sobre las otras columnas de licencia

Bytes ya medidos varias veces por esta KB: `7.048 B = CC0`, `18.657 B = CC-BY-4.0`, `11.357 B = Apache-2.0`,
`34.523 B = AGPL-3.0`, `32.607 B = GPL-3.0`. 🔴 **Sólo la CELDA, nunca la línea (`106-D6`, `Patrón 156`).**

- **`107-P2a`** — **MEDIDA, no predicción** (obligación 133: el denominador **NO** se conoce al sellar): cuántas
  celdas del corpus llevan **a la vez** un recuento de bytes y una familia de licencia **en la misma celda**.
  **No se cobra.**
- **`107-P2b`** — la tasa de **CONTRADICCIÓN** entre bytes y familia, sobre ese denominador, cae en
  **[0,01 , 0,20]**. **Falsador de DOS LADOS: < 0,01 (incluido el 0) o > 0,20.** El lado bajo dice que la
  nominación estaba sobrevalorada; el lado alto, que la columna de bytes no es una guardia sino ruido.

## `107-P3` — Nominación 3 (🥇🥇): un lector que lea MÁS DE UN FICHERO por repositorio

Denominador **14**, conocido al sellar: las filas con doble concesión de `106-D6`.

- **`107-P3a`** — **≥ 0,50 de las 14** (**≥ 7**) tienen **AMBOS** ficheros de concesión alcanzables por `raw`.
  **Falsador: ≤ 6.**
- **`107-P3b`** — la fracción que declara la segunda concesión **SÓLO EN PROSA** (sin segundo fichero
  alcanzable) cae en **[0,07 , 0,50]** (**1 a 7 de 14**). **Falsador de DOS LADOS: 0 o ≥ 8.**

## `107-P4` — Nominación 4 (🥇): `repos/foundations.md` mezcla dos verticales y no lo marca

Denominador **824**. Cuatro filas `HL7/*` y `CMSgov/*` ya están nombradas por la 106, así que **el lado bajo del
falsador no es 0 sino 5**: si no hay al menos una más que las cuatro ya conocidas, la nominación no tenía cuerpo.

- **`107-P4a`** — las filas del **plano clínico** (no de viaje) son una fracción de 824 en
  **[0,006 , 0,05]** (**5 a 41 filas**). **Falsador de DOS LADOS: ≤ 4 o > 41.**

## `107-P5` — Las ocho consultas obligadas

- **`107-P5a`** — las **4 consultas regionales** devuelven **0** repositorios de travel nuevos (**octava pasada
  consecutiva de saturación regional**). **Falsador: ≥ 1.**
- **`107-P5b`** — las consultas **globales** devuelven **≥ 2** repositorios nuevos que cumplan **LAS DOS**
  condiciones: (i) pasan `pertenece()` y (ii) su licencia se leyó **del fichero**, no del badge ni del campo
  `license` de la API. **Falsador: ≤ 1.** 🔴 **Bar subido desde el `≥ 1` de la 105 y la 106, que ya se cumplió
  dos veces.**
- **`107-P5c`** — ⚠️ **DECLARADA VACÍA ANTES DE MEDIR, Y NO SE COBRARÁ AUNQUE SE CUMPLA.** ≥ 1 región
  devuelve prensa y **ningún** repositorio. Se cumplió en las dos pasadas anteriores sobre **las cuatro**
  regiones; sellarla como acierto sería el bar regalado por quinta vez. Se mide y se informa, **no se puntúa**.

---

## Lo que esta pasada NO promete (declarado, no prometido)

- **El locus 7** (el mapa que apunta fuera del repositorio): **undécima pasada sin instrumento, duodécima vez
  que se nombra.** Declarado.
- **La nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`): **novena pasada sin medir.**
- **`camara.leg.br` / `senado.leg.br`**: bloqueo de ENTORNO. **No se gasta esfuerzo hasta que se permita el
  canal.** Decisión del dueño.
- **La licencia propia de `gmilano/travel-kb`**: **trigésima quinta pasada.** Decenas de miles de filas bajo
  ninguna concesión. Bloqueo nombrado, decisión del dueño.
