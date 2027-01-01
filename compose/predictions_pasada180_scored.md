# Puntuación — pasada 180 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre `compose/predictions_pasada180.md` (`9ceea7a`)
**no se anotó**: verificado con `git diff 9ceea7a HEAD -- compose/predictions_pasada180.md` = vacío.

## Marcador: **3 ACIERTO · 2 REFUTADA · 1 NO PUNTUABLE**

| Id | Cota | Veredicto | Medida |
|---|---|---|---|
| **`180-P1`** | ≥ 10 cifras publicadas re-medidas **Y** ≥ 3 difieren **Y** apéndice por cada una | 🔴 **REFUTADA** | **23 re-medidas, cambian 2** (hacía falta 3) |
| **`180-P2`** | ≥ 40 adjudicadas a mano **Y** tasa por región sujeto **Y** ≥ 4 falsas | ✅ **ACIERTO** | **48 · 4 regiones · 8 falsas** |
| **`180-P3`** | ≥ 60 `T4` de NORMA/LEY a mano **Y** tasa ≥ 4 % | ⚠️ **NO PUNTUABLE** | **sólo existen 39.** Tasa medida: **7,7 %** |
| **`180-P4`** | ≥ 60 slugs sondeados **Y** cuántos por PUNTERO **Y** cuántas no comerciales | ✅ **ACIERTO** | **101 sondeados · 3 punteros · 4 no comerciales** |
| **`180-P5`** | ≥ 2 filas de `manifiesto179.tsv` con valor que no es la licencia **Y** bytes correctos | ✅ **ACIERTO** | **3 de 9**, bytes publicados |
| **`180-P6`** | ≥ 1 hito regulatorio fechado nuevo, en ≥ 2 regiones | 🔴 **REFUTADA** | **0** |

🔑 **3–2–1 no es mal marcador aquí: las DOS REFUTADAS son lo que paga la pasada.**

## Por qué las refutadas valen más que los aciertos

**`180-P1` REFUTADA ⇒ el método de la 179 era correcto.** Las 18 cifras que la 179 publicó reproducen
**exactamente** en su propio commit (`ad16f64`): 12 de la tabla de locales y 6 del desglose de formas.
La nominación 1 daba por contaminados *«los 169 recuentos de celdas de ausencia»*; la medida dice que
no lo están, **porque la 179 publicó LOS DOS LOCALES en vez de uno**. Las únicas dos cifras malas son de
la 178, y la 179 ya las había señalado. ⇒ **El arreglo ya estaba aplicado; la cota sólo sirvió para
confirmarlo, y eso vale más que un acierto.**

**`180-P6` REFUTADA ⇒ el último canal vivo también está agotado.** La nominación 6 de la 179 prohibió
re-nominar el canal global y el regional de repos, y mandó poner el presupuesto de descubrimiento en la
consulta por región, *«la vía probada»*. **Esta pasada la midió con cota y dio 0.** ⇒ **Los tres canales
de descubrimiento de esta KB están saturados a la vez, por primera vez**, y la 181 ya no debe gastar
cota en descubrir: debe gastarla en auditar.

## La no puntuable, y por qué no se fuerza a ACIERTO

`180-P3` pedía **≥ 60** huecos `T4` de NORMA/LEY. **La población es 39.** La nominación 3 decía *«quedan
~195 `T4`»*, pero ésa era la población **anterior** a que la 179 tomara sus 80 (197 − 80 = **117**), y la
subfamilia NORMA/LEY son **39** de esos 117.

**Se adjudicó el censo completo de 39** y la tasa salió **7,7 %** (3 de 39) contra el **8,0 %** (2 de 25)
de la 179 ⇒ **la estratificación REPRODUCE, y ahora sobre el censo entero en vez de sobre una muestra
con dos eventos.** La cláusula sustantiva de la cota **se cumple**.

🔴 **Aun así NO se puntúa ACIERTO.** La cota sellada tiene dos cláusulas unidas por `Y`, y una es
`n ≥ 60`. Darla por buena sería puntuar contra una regla que esta pasada no selló — el error `89-D5` de
`retail`, que este repositorio tiene catalogado. **Se registra como `180-D1` y produce `Patrón 436`:
medir la población ANTES de sellar una `n`.**

## Cumplimiento de la regla que compró la 179 (nominación 9)

| Requisito | Sellado | Cumplido |
|---|---|---|
| ≥ 3 de 6 cotas **perdibles** | 5 de 6 | ✅ **y se perdieron 2** |
| ≥ 1 cota **COMPARATIVA** | `180-P3` | ⚠️ **comparativa sí, pero inválida por `n`** |

🔴 **Lectura honesta del segundo requisito:** la única comparativa de la pasada es justo la que quedó
sin puntuar. **La regla de la nominación 9 se cumplió en la forma y falló en el fondo**, y la causa es
`180-D1`. ⇒ Por eso la nominación 9 de la 181 añade **medir la población antes de sellar**.

## Lectura que NO se cobra, dicha para que no se lea después como hallazgo

El `77` de `178-G2` está publicado en **tres celdas** (`repos/trending.md:84`, `intel/market.md:35431`,
`intel/trends.md:34236`). **Contando por CELDA, `180-P1` sería ACIERTO con 4.** La cota dice *«cifras»*, y
`77` es **una cifra en tres sitios**. **Se puntúa REFUTADA.**

## Defectos de la pasada: 6, cuatro en instrumentos propios

`180-D1` la `n` inalcanzable (arriba) · `180-D2` una cadena `&&` rota por un `grep -c` que devolvió 0
⇒ **`F` sin asignar y nueve filas medidas sobre entrada vacía**, cazado sólo por exigir control positivo
· `180-D3` **el sondeo arrancó leyendo NADA** (heredoc y redirección disputándose `stdin`) · `180-D4`
1 falso positivo de 39 en mi clasificador, **declarado y dejado dentro** para no mover el denominador
· `180-D5` **las citas del censo a los dos ficheros que ANTEPONEN están podridas** (+50 y +33 líneas por
pasada) · `180-D6` **`grep -c` ignora `-o`**, y el `77` se midió sobre un árbol sucio.

🔑 **Dos de los seis (`180-D2`, `180-D3`) son instrumentos que LEÍAN CERO BYTES y devolvían resultados
de aspecto normal.** Familia de `89-D1`/`89-D2`. **Lo único que los cazó fue el control positivo
obligatorio del sobre.**

## Lo no resoluble desde aquí, re-declarado

- **Licencia de `gmilano/travel-kb`** (38.ª pasada): ~23.000 filas bajo ninguna concesión.
- **`180-G1` / la rotación** (26.ª pasada): **3.439 ramas huérfanas**, `rotation.json` de `main` parado
  desde el **2026-12-28**, **once industrias siete días sin pasada**. 🆕 **Causa acotada: `main` recibe
  commits a diario de OTRA rutina programada** (`8f251eb`, 2026-12-31) ⇒ **no es permisos: es que nadie
  fusiona esta rama.**
- **Seis dominios oficiales bloqueados** (`msit.go.kr`, `coag.gov`, `sos.state.co.us`, `senado.cl`,
  `camara.leg.br`, `congreso.gob.pe`) ⇒ **no se selló ninguna cota de fuente primaria**, como mandaba la
  nominación 5 de la 179.
