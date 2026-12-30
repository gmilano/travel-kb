# Marcador — pasada 131 (`travel`)

**Sobre sellado en `bccb572`, ANTES de la primera búsqueda. No anotado** (verificable con
`git diff bccb572 -- compose/predictions_pasada131.md` = vacío).

## MARCADOR: 3 ACIERTO · 2 REFUTADA · 1 CONTROL excluido

| Cota | Bar sellado | Medido | Veredicto |
|---|---|---|---|
| **`131-P1`** | `re.I` cambia el veredicto en ≥ 2 de 63 repos con cuerpo cacheado | **0 de 63** (y **3 de 4** familias canónicas recuperadas) | 🔴 **REFUTADA** |
| **`131-P2`** | 3 de 3 familias sin nombre recuperadas, 0 falsos positivos sobre las otras 21 | **3 de 3 · 0 FP** | ✅ **ACIERTO** |
| **`131-P3`** | 20 celdas con `7.047`, de ellas 13 con huella y 7 sin | **20 celdas ✅ pero 15 / 5**, y **0 `sha256` completos** | 🔴 **REFUTADA** |
| **`131-P4`** | ≥ 2 repos de viaje NUEVOS con concesión leída del fichero | **3** (`govisit-toolkit`, `travel-story-dsh`, `hotel-booking-assistant`) | ✅ **ACIERTO** |
| **`131-P5`** | ≥ 1 instrumento nombrado, fechado y vigente en ≥ 2 de 3 países LATAM | **2 de 3** (Brasil art. 20 LGPD · México art. 26 fr. II LFPDPPP) | ✅ **ACIERTO** |
| **`131-P6`** | 0 repos nuevos por el canal REGIONAL | **0** — decimoséptima saturación | ⬜ **CONTROL, excluido** |

🔑 **3 de 5, y las dos REFUTADAS son otra vez las que dejan trabajo utilizable.** `131-P1` cayó
donde el propio sobre escribió que caería y **convirtió una tarea de mantenimiento en una decisión de
plan**; `131-P3` cayó **por su propia unidad**, que es la trampa que el sobre se puso a sí mismo, y
de paso descubrió que **esta KB no publica ni una huella completa en sus ocho ficheros de contenido**.

## Dónde acerté el número y dónde acerté la razón

✅ **`131-P1`: acerté la razón ANTES de medir.** El sobre decía *«creo que caerá: saldrá 0 o 1»*
porque *«las cuatro familias que fallaban son de DATO y de FUENTE-DISPONIBLE, y el corpus de agentes
de viaje está hecho de MIT, Apache y GPL»*. **Salió 0 y por esa razón.** 🔑 **Predecir correctamente
el fallo de la propia cota no la convierte en acierto: la cota pedía ≥ 2 y midió 0. Se puntúa
REFUTADA.**

✅ **`131-P2`: el sobre nombró el filo exacto y el filo apareció.** Predije que `BSD-2` y `BSD-3`
**comparten el verbo literal** y que resolver sólo por verbo daría *«una familia ambigua y 2 de 3, no
3 de 3»*. **Apareció tal cual, y por eso el arreglo se construyó con el discriminante correcto —la
cláusula de no-endoso— en lugar de con el verbo.** **La predicción del modo de fallo fue lo que
produjo el acierto.**

🔴 **`131-P5`: acerté el país que iba a fallar.** El sobre decía *«Chile es el candidato a fallar…
"vigente hoy" puede ser literalmente falso»*. **Y es literalmente indeterminado:** la Ley 21.719
vencía el 2026-12-01, hay proyecto del Ejecutivo para postergarla a 2027 con discusión inmediata
desde el 21-10-2026, y una Ley 21.855 del 23-11-2026 que toca la Agencia. **Las fuentes se
contradicen ⇒ se publica INDETERMINADO y se remite a LeyChile.** **No se contó como el tercer país.**

## Lo que vale más que cualquiera de las cotas

🥇 **`131-M1`, hecho ANTES del sello, refutó la premisa de la nominación que venía a ejecutar.**
La nominación 1 afirmaba *«cero red: los cuerpos están cacheados»* y ordenaba medir el delta sobre
*«las 97 celdas de ausencia»*. **Contado: 1 de 98 tiene cuerpo.** Y la razón no es un descuido sino
**estructural: una celda de ausencia dice «sin fichero», y un fichero que no existe no tiene cuerpo
que releer.** 🔑 **La nominación pedía medir una bandera de relectura sobre la única población que
por definición no se puede releer.** **Sin ese censo, la pasada habría publicado un 0 de 97 como si
midiera el lector, cuando sólo mide que no había nada que leer.**

🥇 **`ODbL-1.0` es la única de las cuatro que `re.I` NO arregla, y la única que esta KB usa de
verdad.** Tres de cuatro suena a casi resuelto; el resto es **la licencia del dato de OpenStreetMap**,
sobre la que se apoya la capa geoespacial entera de `repos/foundations.md` ⇒ `Patrón 263`.

🥇 **Las cuatro regiones exigen el MISMO deber con cuatro nombres distintos** —transparencia (UE,
art. 50, exigible desde 2026-08-02), revisión (Brasil), oposición (México), explicabilidad (Corea)—
**y North America no lo exige todavía.** ⇒ **una pieza de arquitectura, no cuatro proyectos de
cumplimiento** (`Receta P131-2`). **Y el campo que decide el cumplimiento es un booleano**, porque
Brasil y México muerden sólo sobre decisiones tomadas **únicamente** por la máquina.

## Los cuatro defectos

**`131-D1`** 🔑 **el peor y el más barato: escribí la conclusión en el mismo comando que la
medición.** El `echo` decía *«(empty above = NOT in KB)»* **y la salida no estaba vacía**:
`yealexchen/flyai` sí está, con 171 menciones. **El recuento era correcto y el rótulo lo desmentía.**
**Una etiqueta redactada antes de ver la salida es un control FABRICADO** (familia de `128-D3`).
**`131-D2`** **`curl` a `github.com/<slug>` da `403` para TODOS los slugs, existan o no** — lo usé
como verificación de existencia para el listón de calidad y **no verifica nada**. Familia de
`130-D5` y `129-D7`: **inexistente, privado y vivo dan la misma señal por el canal equivocado.**
**`131-D3`** el patrón `\b[0-9a-f]{12,64}\b` **habría publicado «15 celdas llevan un `sha256`»**.
Llevan **12 caracteres**; los `sha256` completos son **0**.
**`131-D4`** sellé **«73 ocurrencias» sin declarar el conjunto de ficheros**. Sobre los ocho de
contenido son **48**. **Ninguno está mal; publicar uno sin su denominador es `Patrón 260`.**

🔑 **`D3` y `D4` son la misma ley (`Patrón 244`): la unidad —de carácter, de celda, de fichero, de
CONJUNTO de ficheros— decide el número. Séptima pasada consecutiva.** **`D1` es peor y de otra
familia: no es un error de unidad, es haber escrito el resultado antes de mirarlo.**

## Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `raw.githubusercontent.com` · `git ls-remote --symref` · `gh api
  search/repositories` **con calificadores `created:` y `pushed:` — el canal más productivo de la
  pasada, y el que encontró los 3 repos de `131-P4`** · `WebSearch` (8 obligadas + 3 recalibradas) ·
  `python3` sobre los cuerpos cacheados.
- 🔴 **`curl` a `github.com/<slug>`: 403 universal** (`131-D2`) · **`curl -sI`: 403, decimoséptima
  pasada** · **`gh api repos/{slug}`: 403.**
- 🔴 **El campo `license` de la API sigue siendo aserción de tercero** ⇒
  `Trip-com-Group/trip-deals-plugin` (646★, Apache-2.0 por la API) **NO se promovió a fila
  verificada.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)` — NOVENA pasada consecutiva**; hacerlo al
  principio sigue siendo lo correcto.
- **Dominios oficiales de la UE: fuera de la lista de permitidos de la sesión** (no «la UE»).

## Higiene

**+638 líneas y CERO borrados en los ocho ficheros de contenido**, probado con el **test de
multiplicidad de líneas** (`compose/pasada131_insercion.py`) y **no** con `--numstat` solo
(`127-D8`, `128-D6`) — aunque `--numstat` también imprime `N / 0` en los ocho.
**Anclas MEDIDAS inmediatamente antes de escribir** (`128-D3`): trending en **17** y **16**;
`## Opportunities by region` en **560** y las cuatro `### <Región>` en **562 / 4847 / 10154 / 14938**;
**`### Global` sigue sin existir** (`grep -c` = 0). **`intel/market.md` se escribió al EOF sin tocar
las cuatro cabeceras.** Serie de ruido **#71** desde `max(campo 23, máximo local LEÍDO 70) + 1` —
**el campo va 47 ids por debajo, decimoséptima pasada.** Patrones **261-264**; recetas
**P131-1..3**. Ids: **`131-Pn` / `131-Dn` / `131-Mn`**. **`travel` no tiene `Makefile`.**
**0 cabeceras de tabla huérfanas** (comprobado: toda cabecera va seguida de su separador) y
**0 filas de ejemplo**. **Autotest del lector: PASAN** (MIT íntegro CONCEDE; `NOTICE` NO CONCEDE).

## Tokens inutilizables que esta pasada añade

Un **rótulo escrito antes de ver la salida** como lectura de la salida · un **`403` del proxy** como
señal sobre el repositorio · un **prefijo de 12 hex** como `sha256` · un **recuento sin su conjunto
de ficheros** como dato · **«3 de 4 familias arregladas»** como clasificador arreglado · un **arreglo
probado sobre textos canónicos** como arreglo medido sobre el corpus · **una celda de ausencia** como
algo que se puede releer · el **campo `license` de la API** como licencia · **«riesgo limitado»** en
el AI Act como ausencia de obligación · una **sanción de competencia** como regulación de IA.
