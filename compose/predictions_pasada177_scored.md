# Puntuación — pasada 177 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre (`933c168`) **no se anotó**: verificado con
`git diff 933c168 -- compose/predictions_pasada177.md` = **vacío**.

## Marcador: 5 ACIERTO / 1 REFUTADA

| Cota | Cota sellada | Medido | Veredicto |
|---|---|---|---|
| `177-P1` | Semiamplitud de Wilson **< 6 pp** con `n = 290` ∧ decir si el 26,9 % entra | **5,265 pp**; 29,5 % [24,5 %, 35,0 %]; el 26,9 % **sí** entra | **ACIERTO** |
| `177-P2` | 6 de 6 colisiones con nombre canónico ∧ recuento de citas «2.179» publicado y corregidas | **6 de 6**; **12 citas reales**, **0 a corregir** | **ACIERTO**, 2.ª cláusula **VACÍA** |
| `177-P3` | ≥ 50 huecos auditados ∧ ≥ 2 contradicciones | **60** auditados; **2 plenas + 1 parcial** | **ACIERTO** |
| `177-P4` | 0 filas publicables de las 4 consultas globales | **0 de 22** (22/22 ya en el censo) | **ACIERTO** |
| `177-P5` | 4 consultas regionales → 0 instrumentos nuevos ∧ el canal nacional → ≥ 1 no registrado | Regional **0** (3 de 4 regiones lo dicen con sus palabras); nacional **+1**: fin de gracia coreano **2027-01-22** | **ACIERTO** |
| `177-P6` | ≤ 17 supervivientes de los 121 candidatos crudos | **20** | **REFUTADA** |

🔑 **5 de 6 no es lo que hace buena a esta pasada, y conviene decir qué sí.** El valor está en
**`177-P3`** —que refuta el titular 🥇🥇🥇 de la pasada anterior— y en **`177-P6`**, la única
refutada, que compró la lección de método. **`177-P1` y `177-P4` son cierres de serie, no hallazgos.**

## Lo que compró la refutación

- **`177-P6`** → sellé `≤ 17` porque la nominación describía el problema **sólo como exceso**
  (*«ofrece 29 y sólo 17 lo son»*). El filtro de forma tenía **12 falsos positivos Y 3 FALSOS
  NEGATIVOS**. ⇒ `Patrón 418`: **un filtro reconstruido sobre otro criterio no es un subconjunto del
  anterior.** Sin la refutación, tres renombres vivos —uno de **2.363★**— seguirían descartados.

## Lo que se cumplió vacíamente, dicho sin maquillar

🔴 **La segunda cláusula de `177-P2` («y se corrigen las citas de 2.179») no podía fallar, porque
no había nada que corregir — y yo no lo había comprobado antes de sellarla.** Las 12 citas reales
dicen **«slugs»**, que es cierto. **Sellé una cláusula cuya premisa no verifiqué**, y se satisface
por vacío. Es el defecto `89-P1` de `retail` y `176-P1` de esta KB **por tercera vez en la flota**:
una cota puede cumplirse y no medir nada. ⇒ `177-D4`. **Regla: una cláusula sobre «corregir X» exige
contar X ANTES de sellar; si el recuento puede ser 0, la cláusula no es una cota.**

## Defectos: 4, y dos los imprimió un control antes de tocar dato alguno

| Id | Defecto | Cómo se cazó |
|---|---|---|
| `177-D1` | La nominación 2 pedía *«el nombre canónico que devuelve `ls-remote`»*. **`ls-remote` no devuelve nombres, devuelve REFS**: prueba existencia, no caja | Al escribir el instrumento, **antes** de correrlo |
| `177-D2` | Contar citas de «2.179» con `grep '2179'` da **31**; **`2179` está dentro del prefijo sha256 `a217930c3503`**, citado 19 veces en esta KB | Leer los hits en vez de contarlos |
| `177-D3` | `huecos_crudos.txt` **no es UTF-8 válido** (9 de 1.060 líneas): la 174 **cortó por offset de byte y partió emojis multibyte** | `UnicodeDecodeError` al primer intento |
| `177-D4` | Sellé una cláusula (*«y se corrigen»*) **sin contar antes** lo que mandaba corregir ⇒ se cumple por vacío | La propia puntuación |

📌 **Y dos tropiezos propios de herramienta, del mismo género que `89-D1` de `retail`:**
`pgrep -fc` **imprime `0` y sale con 1**, así que `$(pgrep -fc x || echo 0)` vale `"0\n0"` y rompe
`[ ... -le 1 ]`; y el barrido de *placeholders* dio **5 falsos positivos** porque `todo` está dentro
de **«todos», «Todo» y «método»**. 🔑 **Las dos son la misma clase que `177-D2`: contar subcadenas
sin frontera.** Ninguna ensució dato publicado; las tres se cazaron leyendo los hits.

## Higiene verificada

- **Sobre sellado en commit propio `933c168`, anterior a la primera `WebSearch`.** No anotado.
- **Serie de ruido `#343`–`#350`**, uno por fichero de contenido en orden de fichero, **cada uno
  exactamente una vez** (verificado). Publicada desde `max(entrada propia de travel = 23, máximo
  local leído = 342) + 1`, **con `noise_series_next` (515, escrito por `retail`) FUERA del `max`**,
  según la corrección `176-D2`.
- **+766 líneas y CERO borrados en los ocho ficheros** (`git diff --numstat`).
- **Las 8 URLs nuevas verificadas una por una con `ls-remote`: 8 de 8 existen.**
- **Ninguna fila de cabecera o de ejemplo quedó como dato** (0 coincidencias).
- **`intel/market.md` con cuatro `###` regionales y `grep -c '^### Global'` = 0.**
- **Controles positivo y negativo corridos ANTES de los dos barridos**, y el positivo apuntando a
  algo que existe de verdad (`apache/ofbiz`, `google/transit`) — lección `176-D3`.
- **`travel` sigue sin `Makefile`:** no se invocó ningún `make`.
- **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`** antes de poder empujar.

## Tokens inutilizables que añade la pasada 177

- **Una cota heredada del filtro viejo como techo del filtro nuevo.**
- **Un `n` sellado para la `p` esperada**, o incluso para el extremo de su intervalo, en vez de para `p = 0,5`.
- **`ls-remote` como canal de NOMBRE** (sólo es canal de existencia).
- **Contar subcadenas sin frontera**: `2179` dentro de un sha256, `todo` dentro de «método».
- **`pgrep -fc ... || echo 0`** — familia de `89-D1`.
- **Cortar texto por offset de byte** cuando lleva emojis.
- **Un censo regional que cuenta proyectos en trámite y omite las leyes ya en vigor de su región.**
- **«Un año de gracia» sin la fecha en que termina.**
- **Sellar «y se corrigen las citas de X» sin haber contado X.**
- **`NOASSERTION` leído como «sin licencia».**
