## 2026-12-30 — pasada 131: 🥇🥇🥇 **La bandera que cinco pasadas pidieron arreglar está bien, y este corpus NO la ejercita: 0 de 63 repositorios cambian de veredicto. El arreglo era correcto y la conclusión es sobre el PLAN DE TRABAJO, no sobre el lector**

> **Serie de ruido #71**, desde `max(campo de flota 23, máximo local LEÍDO 70) + 1`.
> **El campo de flota va 47 ids POR DEBAJO del máximo real — decimoséptima pasada consecutiva.**
> Sobre sellado en `bccb572` ANTES de la primera búsqueda; marcador en
> `compose/predictions_pasada131_scored.md`.

**`131-P1` REFUTADA, y refutada donde el propio sobre dijo que caería.** El bar pedía que añadir
`re.I` a `concede()` cambiara el veredicto en **≥ 2 de los 63** repositorios con cuerpo cacheado.
**Midió 0.** El sobre había escrito, antes de medir: *«la predicción que puede caer, y creo que
caerá: saldrá 0 o 1»*, con la razón correcta — **las cuatro familias que fallaban (`EPL-2.0`,
`ODbL-1.0`, `BUSL-1.1`, `Elastic-2.0`) son familias de DATO y de FUENTE-DISPONIBLE, y el corpus de
agentes de viaje está hecho de MIT, Apache y GPL.**

🔑 **El enunciado publicable no es «la bandera no sirve».** Sobre los 24 textos canónicos la bandera
**recupera 3 de 4** (`BUSL-1.1`, `EPL-2.0`, `Elastic-2.0`) y reproduce exactamente lo que la 130
midió. **El enunciado es: cinco pasadas arreglando el lector han estado arreglando un fallo que este
corpus no ejercita.** Eso es una conclusión sobre **dónde gastar la próxima pasada**, no sobre el
clasificador. ⇒ `Patrón 261`.

🔴 **Y queda UNA familia que `re.I` no arregla: `ODbL-1.0` sigue sin conceder con la bandera puesta.**
Es la licencia de **OpenStreetMap**, es decir, **la capa de datos sobre la que se apoya medio
`repos/foundations.md` de esta KB**. **La única de las cuatro que de verdad importa en travel es la
única que el arreglo no toca.**

### Lo que sí se ganó esta pasada: la familia sin nombre, resuelta por el verbo

**`131-P2` ACIERTO limpio: 3 de 3 recuperadas, 0 falsos positivos sobre los otros 21 textos.**
`BSD-2-Clause`, `BSD-3-Clause` y `Unlicense` **no contienen su propio nombre** en su texto canónico
(`Patrón 257`), así que `familia()` devolvía `None` **aunque los tres conceden** — y esta KB archiva
`familia: None` como *«sin concesión localizable»*.

🔑 **El sobre predijo el filo exacto y el filo apareció: `BSD-2` y `BSD-3` comparten el verbo
literal.** Se distinguen **no por el verbo sino por la tercera cláusula**, la de no-endoso
(*«Neither the name of … may be used to endorse»*). Con ese discriminante salen **3 de 3 y no 2 de 3
con una ambigüedad**. ⇒ `Receta P131-1`.

### Agentes nuevos de esta pasada

Tres con la concesión **leída del fichero**: [`inhotel-io/govisit-toolkit`](https://github.com/inhotel-io/govisit-toolkit)
(**MIT**, 8★, push **de hoy**), [`wang-bool/travel-story-dsh`](https://github.com/wang-bool/travel-story-dsh)
(**MIT**, 9★) y [`ran-net/hotel-booking-assistant`](https://github.com/ran-net/hotel-booking-assistant)
(**MIT**, 2★, y **sirve `LICENSE.txt`, no `LICENSE`**). Ver `agents/top.md`.

🔴 **Y dos que no declaran nada en ningún canal**, con los dos canales probados:
[`shouzhuoshouzhuo/FloatTrip`](https://github.com/shouzhuoshouzhuo/FloatTrip) (**85★**, push de este
mes, **0 de 15 grafías y README sin una sola mención**) y
[`nbellocam/travel-agent`](https://github.com/nbellocam/travel-agent) (11★, ídem).

---

