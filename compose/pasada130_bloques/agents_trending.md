## 2026-12-30 — pasada 130: 🥇🥇🥇 **El agente de viaje más grande de la pasada (2.357★) concede MIT íntegro y pide el 1 % de cada reserva en un apéndice declarado «opcional» — y por eso NINGÚN instrumento de licencia lo ve: ni el SPDX, ni el verbo, ni esta KB**

> **Serie de ruido #70.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros era **#69** ⇒ se publica
> `max(23, 69) + 1 = #70`. **El campo va 46 ids POR DEBAJO del máximo real**, decimosexta pasada
> consecutiva en que leerlo solo habría re-emitido ids ya usados.
> Barridos de esta pasada: **24 textos canónicos de SPDX** por el test del verbo · **97
> repositorios × 6 rutas × 2 ramas = 1.158 peticiones** por el canal REUSE · **19 grafías** sobre
> 12 candidatos · **460 ficheros** de un clon `--depth 1` para contar cabeceras SPDX.
> **Cero red en `130-P1` (salvo SPDX), `130-P3` y `130-M3`.**

**Lo que esta pasada encontró, y no es lo que venía a buscar.** Venía a arreglar un lector de
licencias (`nominación 1`) y a barrer un canal (`nominación 2`). Las dos se cumplieron —una acertó,
la otra quedó **refutada con denominador**— pero el hallazgo que cambia un pliego está en una fila
nueva: **`letsfg/LetsFG`, 2.357★, empujado anteayer, servidor MCP de búsqueda *y reserva* de vuelos.**

Su `LICENSE` mide **2.173 B**. Las primeras 21 líneas son la **MIT literal**. Luego, tras un `---`:

> *«**COMMERCIAL USE ADDENDUM.** The MIT License above grants full rights for personal and commercial
> use… However, if you integrate LetsFG's booking functionality into a product or service offered to
> third parties, we ask that you contact us… Commercial terms (**optional**, for booking
> integration): Search is free… **Booking fee: 1 % of booking value (minimum $1 USD per booking)**.»*

**Medido en los tres canales que esta KB usa:** el campo `license` de la API devuelve
**`NOASSERTION`** (un estudio que filtre por SPDX lo tira como «sin licencia», **y la MIT está
íntegra**); el lector de esta KB devuelve **`familia: MIT, CONCEDE: true`** y publicaría una celda
**«MIT» a secas**; y **sólo leer el fichero entero enseña el 1 %.**

🔑 **Y aquí está el filo, que es lo contrario de una alarma: el apéndice dice «optional» y «we ask», y
la MIT de arriba condiciona SÓLO el aviso de copyright. Como está escrito NO es una restricción de
licencia — por eso ningún instrumento de licencia puede verlo, y por eso ninguno está roto.**
🔴 **La frontera comercial se ha mudado FUERA de la concesión.** `retail` encontró la MIT con el
alcance recortado (`MIT License (code only)`) y `travel` encontró los módulos *Enterprise* junto a un
core MIT; **esto es el tercer sitio y el más difícil: un texto que no es licencia, dentro del fichero
de licencia.** ⇒ `Patrón 259`.

### Las seis filas nuevas de agente, y las cuatro que no se escriben

`130-P5` pidió **≥ 6** (la 129 pidió 3 y midió 9: *un bar que se cumple al triple mide el bar*) y
midió **10 de 12 conceden, leído el fichero**. 🔴 **Pero sólo 7 son de viaje.** `browser-use`
(MIT, 1.069 B), `All-Hands-AI/OpenHands` (MIT, 1.096 B) y `Shubhamsaboo/awesome-llm-apps`
(Apache-2.0, 11.357 B) están **verificados y deliberadamente NO escritos como agente de viaje**.
Tabla completa en `agents/top.md`. Lo más utilizable, aparte de LetsFG:
**`TelivityAI/otaip`** (Apache-2.0 canónica, 50★, empujado **ayer**) — *Open Travel AI Platform*,
**70 agentes en 10 etapas del ciclo de la transacción**, del mismo autor que el PMS `haip` que esta
KB ya recomienda; y **`openbnb-org/mcp-server-airbnb`** (MIT, **588★**, empujado ayer), que **busca
listados y NO reserva**.

🔴 **Y una ausencia que la prosa escondía: `danatoku/travelcrm-suite` se anuncia *«distributed under
the MIT License»* y NO tiene fichero en 19 grafías.** Segundo caso idéntico a `yealexchen/flyai`
(`128-D4`). **La prosa de un *roundup* no es una concesión, y van dos pasadas seguidas encontrándolo.**

### 🔑 Y el lector de esta KB: dos preguntas, dos fallos, y las familias NO se solapan

`130-P1` corrió `concede()` sobre **los 24 textos canónicos de `spdx/license-list-data`** —por
FAMILIA, no por fichero del corpus (`128-M1`)— **sin tocar el lector antes de medir**.
**ACIERTO justo en el bar: 4 de 24 no conceden** (`EPL-2.0`, ya medido por la 129, más **`ODbL-1.0`,
`BUSL-1.1` y `Elastic-2.0`**, nuevas). **Las cuatro OTORGAN explícitamente**, con la cláusula leída:
EPL *«each Contributor hereby grants Recipient…»*, ODbL *«grants to You a worldwide, royalty-free…»*,
BUSL *«The Licensor hereby grants you the right to copy…»*, Elastic *«The licensor grants you a
non-exclusive, royalty-free, worldwide…»*.

🥇 **`130-M3`, que es más barato y más grande que la cota: TRES de las cuatro se recuperan añadiendo
UN SOLO `re.I`.** `familia()` compara con `re.I` y `concede()` no — **las dos mitades del mismo
lector discrepan en sensibilidad a mayúsculas**, y el discriminante de BUSL y Elastic es literalmente
**la `y` minúscula de «you»**. ⇒ `Patrón 256`. Sólo `ODbL` sobrevive al arreglo: ningún verbo del
listado cubre *«Licensor grants to You»*.

🔴 **Y el segundo eje, que ninguna pasada había mirado: `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense`
NO CONTIENEN SU PROPIO NOMBRE en su texto canónico** (`grep -c` = 0). El lector devuelve
`familia: None` sobre los tres **aunque los tres CONCEDEN**. **Y esta KB archiva `familia: None` como
«sin concesión localizable».** ⇒ `Patrón 257`.
🔑 **Los dos fallos son DISJUNTOS: la intersección entre «no reconoce el verbo» y «no reconoce el
nombre» es VACÍA (medida).** 7 de 24 familias (**29,2 %**) se leen mal en al menos un eje, **y
mirando sólo uno de los dos ejes no se ve el otro** — que es exactamente lo que llevaba pasando.

### 🔴 `130-D2` — y el mismo error, en MI instrumento, cazado antes de publicar su número

La primera medida del segundo eje dijo **6 familias sin nombre** e incluía `GPL-2.0`, `GPL-3.0` y
`LGPL-2.1`. **Es falso, y el fallo era mío:** busqué el patrón sobre el texto CRUDO, y `familia()`
busca sobre la cabecera **PLEGADA** con `" · "`. El patrón
`GNU GENERAL PUBLIC LICENSE.{0,40}Version 3` exige «Version 3» a 40 caracteres y **`.` no cruza el
salto de línea**: en el texto crudo el título canónico lleva un `\n` en medio. **La verdad son 3; las
otras 3 eran un artefacto de MI normalización.**
🔑 **Es `Patrón 244` otra vez —la unidad decide el número—, y esta vez la unidad era el PLEGADO DE
LÍNEA. Sexta pasada seguida de la misma ley, y la diferencia que importa es que se aplicó al
instrumento ANTES de publicar su resultado.**

**MARCADOR: 4 ACIERTO (`P1`, `P4`, `P5`, `P6`) · 2 REFUTADA (`P2`, `P3`) · `P7` control, excluido.**
🔑 **Y las dos refutadas valen más que dos de los aciertos:** `130-P2` barrió **97 repositorios y
1.158 peticiones** para decir que el canal REUSE en `travel` es **un singleton** (`transitous` y nadie
más) — *un cero con denominador no es silencio*; y `130-P3` cayó porque **7 de 20 celdas publican un
tamaño en bytes SIN huella**, y un tamaño sin huella no identifica un cuerpo. Detalle en
`repos/trending.md` y en `intel/trends.md`.

