# Puntuación — pasada 176 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre (`650924d`) **no se anotó**: verificado
con `git diff 650924d -- compose/predictions_pasada176.md` = **vacío**.

## Marcador: 4 ACIERTO / 2 REFUTADA

| Cota | Cota sellada | Medido | Veredicto |
|---|---|---|---|
| `176-P1` | tabla + decisión + (≥ 50 ids repetidos ∧ mult. máx. ≥ 3) | 64 ids repetidos, mult. máx. **43** | **ACIERTO** |
| `176-P2` | 3 marcadores → 0 excluyendo ` ``` ` ∧ ≤ 15 legítimos perdidos | **1 de 3** cayó; la variante que tumba el 2.º cuesta **43** | **REFUTADA** |
| `176-P3` | ≤ 2 pares reales de las 12 flechas | **0 de 12** | **ACIERTO** |
| `176-P4` | semiamplitud Wilson < 6 pp ∧ decir si el 26,9 % entra | **6,144 pp**; el 26,9 % **sí** entra | **REFUTADA** por 0,144 pp |
| `176-P5` | LATAM con instrumento nombrado y fechado | **3** instrumentos, ninguno en vigor | **ACIERTO** |
| `176-P6` | 0 filas publicables de las consultas globales | **0 de 21** | **ACIERTO** |

🔑 **4 de 6 no es una buena pasada por sí mismo, y conviene decir por qué.** `176-P1` **acertó
sobre la serie que la nominación nombraba**, y el hallazgo de la pasada fue que **a esa serie no
la cita nadie**: las 73 citas externas resuelven 73/73 contra `## N.` y la cota medía `### N.`.
**Una cota puede cumplirse y apuntar al sitio equivocado** — es la lección `89-P1` de `retail` en
otra forma. **El valor de esta pasada está en las dos REFUTADAS.**

## Lo que cada refutación compró

- **`176-P2`** → los «3 marcadores» son **2 marcadores y 1 repositorio real**
  (`aisstream/example`, 137★, ya verificado dos veces por esta KB), y la regla léxica propuesta
  **cuesta 43 repositorios legítimos de travel**. Sin refutarla se habría adoptado una regla que
  borra señal para quitar un ruido que, en dos de tres casos, no era ruido.
- **`176-P4`** → el `n` mínimo llevaba **dos pasadas** calculándose sobre una `p` equivocada. A la
  `p` sellada (24,5 %) el mínimo era **196** y se selló **195**; a la `p` real (27,5 %) hacen falta
  **209**. ⇒ `Patrón 415`.

## Defectos: 7, y tres los imprimió un control antes de tocar dato alguno

| Id | Defecto | Cómo se cazó |
|---|---|---|
| `176-D1` | El sobre de la 175 publicó *«sólo G, D y P existen en esta KB»*; existen **`M` (395)** y **`R` (10)** | Barrido del corpus entero, **antes de sellar** |
| `176-D2` | La fórmula de serie de ruido de `retail` (`max(noise_series_next, local)+1`) da **#516** aquí; es errónea entre industrias | El campo `noise_series_semantics`, **antes de sellar** |
| `176-D3` | **Control positivo apuntado a la rama `main` de un repo cuyo defecto es `master`**: falló por una razón ajena al instrumento | El propio control |
| `176-D4` | `comm` sobre entrada ordenada con `sort -n`: imprimió error **y una lista igualmente** | Mensaje de `comm`, leído en vez de ignorado |
| `176-D5` | Mi clasificador de roles midió la serie equivocada (`###` en vez de `##`) | Se delató solo: el cubo «canónico» tenía `### 1.` 13 veces |
| `176-D6` | `FORMA_MALA` conflaba **estrangulamiento / no-indexado / ausencia** | Reintento + `ls-remote` como tercer canal |
| `176-D7` | El censo cuenta **6 repositorios dos veces** por la caja de las letras | Comparación en minúsculas contra el censo |

🔑 **`176-D3` es el que más cerca estuvo de ensuciar un veredicto**: con el control positivo
caído, «`hiborn4/travel-agent` no tiene concesión» era indistinguible de «la sonda no funciona».
**La regla de la 175 —un control negativo sólo es control si algo positivo pasa a su lado— es la
que lo salvó, y esta pasada añade el corolario: el control positivo tiene que apuntar a algo que
de verdad exista, rama incluida.**

## Higiene verificada

- **Sobre sellado en commit propio `650924d`, anterior a la primera `WebSearch`.** No anotado.
- **Serie de ruido `#335`–`#342`**, uno por fichero de contenido en orden de fichero, **sin
  repetición** (verificado). Publicada desde `max(entrada propia de travel = 23, máximo local
  leído = 334) + 1`.
- **Cero borrados en siete de los ocho ficheros.** El octavo, `intel/trends.md`, tiene **−7**: son
  las 7 cabeceras `## 0.`–`## 6.` del bloque de la pasada 75 degradadas a `### `, el arreglo de
  `176-P1`, **publicado con sus números de línea (14937–15030) y verificado** (la serie canónica
  queda en 766 ids, rango 1–766, cero duplicados, cero huecos).
- **Las 8 URLs nuevas verificadas una por una con `ls-remote`**: 8 de 8 existen.
- **Ninguna fila de cabecera o de ejemplo quedó como dato.**
- **`curl -sI` sigue siendo 403** en este entorno (17.ª pasada): se usó
  `curl -s -o /dev/null -w '%{http_code}'`.
- **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`** antes de poder empujar.

## Tokens inutilizables que añade la pasada 176

- Una cota que se cumple sobre **la serie que no cita nadie**.
- **`max(noise_series_next, local) + 1`** cuando el campo lo escribió otra industria.
- Una convención medida sobre **una ventana de seis pasadas** y publicada como propiedad de la KB.
- Un **control positivo apuntado a una rama que el repositorio no tiene**.
- **`comm` sobre `sort -n`**.
- **`FORMA_MALA`** (o `422`, o `error`) **como diagnóstico**.
- **La forma `owner/repo` como prueba de que algo es un repositorio** — tercera pasada de esta
  flota que lo aprende.
- **La palabra `MIT` en un README** como prueba de concesión.
- Un **censo con dos cajas para el mismo slug** y cualquier comparación sensible a la caja contra él.
