
## Añadido 2026-12-30 (pasada 131) — el acto que la ley regula no es «usar IA», es DECIDIR SIN HUMANO; y un arreglo correcto que este corpus no ejercita

> **Serie de ruido #71.** Sobre sellado en `bccb572` **antes de la primera búsqueda**; marcador en
> `compose/predictions_pasada131_scored.md`. **Nominaciones 1, 2 y 4 de la 130: ejecutadas las tres.
> Nominación 3 declarada NO medida con su coste dicho; nominaciones 7 y 8, declaradas y no
> prometidas.** Instrumentos: `compose/pasada131_concesiones.py`, `pasada131_reI.py`,
> `pasada131_familia_verbo.py`, `pasada131_unidad.py`.

### 1. 🥇🥇🥇 El deber vigente en cuatro regiones es el mismo deber, y ninguna lo llama igual

Cuatro pasadas preguntando por «ley de IA» en LATAM devolvieron proyectos de ley. **La nominación 5
ordenó cambiar la pregunta a datos personales y consumo, y el instrumento apareció a la primera.**

| Región | Instrumento vigente | Qué exige | Nombre que le da |
|---|---|---|---|
| EMEA | **Reglamento (UE) 2024/1689, art. 50** — aplicable **desde el 2026-08-02** | revelar que se habla con IA; marcar contenido generado | **transparencia** |
| LATAM / Brasil | **LGPD, Lei 13.709/2018, art. 20** | revisión de decisión **únicamente** automatizada | **revisión** |
| LATAM / México | **LFPDPPP**, DOF **2025-03-20**, vigor **2025-03-21**, art. 26 fr. II | oposición al tratamiento automatizado **sin intervención humana** | **oposición** |
| APAC / Corea | **`AI Basic Act`** (fuente secundaria única) | explicabilidad y revelación en sistemas de «alto impacto» | **explicabilidad** |
| North America | — | **nada escrito todavía** | — |

🔑 **Es UNA pieza de arquitectura, no cuatro proyectos de cumplimiento: declarar que es un agente,
registrar qué decidió solo, y saber devolver la decisión a una persona.** ⇒ `Receta P131-2`.
🔴 **Y la inversión que hay que decir en voz alta: la región con más adopción (APAC, 64 % de
viajeros) es la que menos deber escrito tiene, y la que ya multa (EMEA, hasta el 3 % de facturación
global) es la de menor crecimiento orgánico. El riesgo regulatorio no está donde está el volumen.**

### 2. 🥇🥇 Un arreglo correcto, probado, y que este corpus no ejercita

**`131-P1` REFUTADA: 0 de 63 repositorios cambian de veredicto** al añadir `re.I` a `concede()`.
Sobre los **24 textos canónicos** la bandera **recupera 3 de 4** y reproduce a la 130. **El arreglo
está bien; lo que estaba mal era suponer que el corpus lo necesitaba.**

🔴 **Y la que no se arregla es la única que importa aquí: `ODbL-1.0` sigue sin conceder.** Es la
licencia del dato de **OpenStreetMap**, sobre el que se apoya la capa geoespacial entera de
`repos/foundations.md`. ⇒ `Patrón 263`: *priorícese el arreglo de clasificador por la frecuencia de
la familia EN EL CORPUS, no por el número de familias que el arreglo toca.* ⇒ `Patrón 261`.

### 3. 🥇 La «huella» de esta KB tiene 12 caracteres, y aun así verifica

**`131-P3` REFUTADA por su propia unidad.** `7.047` aparece **48** veces en los ocho ficheros de
contenido y **73** en el árbol entero; son **20 celdas de tabla** (ese número **sí** reproduce), de
las cuales **15** llevan hex en su fila y **5** no — **no 13 y 7**. Y el dato que cambia la lectura:
**0 celdas llevan un `sha256` completo**, y **0 huellas de 64 hex existen en los ocho ficheros**.
Lo publicado es **`6d489af62926`**, un **prefijo de 12 hex** — que **sí** casa con
`sha256(CC0-1.0 menos el salto final)` = `6d489af6292662d9e…`. ⇒ `Patrón 262`.

### 4. Dos repositorios que no declaran nada, con los dos canales probados

[`shouzhuoshouzhuo/FloatTrip`](https://github.com/shouzhuoshouzhuo/FloatTrip) (**85★**, push
2026-12-16) y [`nbellocam/travel-agent`](https://github.com/nbellocam/travel-agent) (11★): **0 de 15
grafías de fichero** y **README servido con 0 menciones de licencia**. **Ausencia MEDIDA en los dos
canales**, no supuesta. 🔴 **El de 85★ encabeza una búsqueda obligada: es el que un estudio apurado
copiaría.**

### 5. Tres agentes nuevos utilizables, y la grafía que casi los esconde

**`131-P4` ACIERTO con 3 (bar: ≥ 2).** `inhotel-io/govisit-toolkit` (**MIT**, 8★, push **de hoy**),
`wang-bool/travel-story-dsh` (**MIT**, 9★) y `ran-net/hotel-booking-assistant` (**MIT**, 2★).
🔴 **El tercero sirve `LICENSE.txt`, no `LICENSE`.** **Y la condición de honestidad del sobre se
aplicó: los *frameworks* genéricos que devolvieron las consultas NO se escribieron como fila de
`agents/top.md`** — rellenar con licencia verificada sigue siendo rellenar.

### Los cuatro defectos de esta pasada

**`131-D1`** 🔑 **el más barato de cometer y el peor de publicar: escribí la conclusión en el mismo
comando que la medición.** El `echo` decía *«(empty above = NOT in KB; my earlier count was buggy)»*
**y la salida de arriba NO estaba vacía** — `yealexchen/flyai` **sí** está en la KB, con 171
menciones. **El recuento original era correcto y el rótulo lo desmentía.** **Una etiqueta escrita
antes de ver la salida es un control FABRICADO**, igual que publicar un ancla pre-inserción
(`128-D3`).
**`131-D2`** **`curl` contra `github.com/<slug>` devuelve `403` para TODOS los slugs, existan o no.**
Lo usé como canal de verificación de existencia para el listón de calidad y **no verifica nada**: el
403 es del proxy. **Inexistente, privado y vivo dan la MISMA señal** — familia de `130-D5`
(`could not read Username`) y `129-D7` (`000`). **Lo que sí verifica: `ls-remote --symref` +
`raw.githubusercontent.com`.**
**`131-D3`** mi patrón de huella era `\b[0-9a-f]{12,64}\b` y **habría publicado «15 celdas llevan un
`sha256`»**. **Llevan 12 caracteres hexadecimales. Son 0 los `sha256`.** **Un patrón laxo leyó un
prefijo como un digest completo**, y el número no cambia — cambia qué palabra puede ir encima.
**`131-D4`** **sellé «73 ocurrencias» sin declarar sobre qué conjunto de ficheros**. Sobre los ocho
de contenido son **48**; las otras 25 están en sobres, marcadores y bloques de pasadas anteriores.
**Ninguno de los dos números está mal y publicar cualquiera sin su denominador es `Patrón 260`.**

🔑 **`D3` y `D4` son otra vez la misma ley (`Patrón 244`): la unidad —de carácter, de celda, de
fichero, de CONJUNTO de ficheros— decide el número. Séptima pasada consecutiva.** **Y `D1` es de
otra familia y peor: no es un error de unidad, es haber dicho el resultado antes de mirarlo.**

### Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `raw.githubusercontent.com` · `git ls-remote --symref` (resuelve la rama por
  defecto) · `gh api search/repositories` (`stargazers_count`, `pushed_at`, `license.spdx_id`,
  `default_branch`; **y acepta calificadores `created:` y `pushed:`, que es el canal más productivo
  de esta pasada**) · `WebSearch` (las 8 obligadas + 3 recalibradas).
- 🔴 **`curl` a `github.com/<slug>`: `403` universal** (`131-D2`). **`curl -sI`: 403, decimoséptima
  pasada.** **`gh api repos/{slug}`: 403** (*«sessions are bound to their configured repositories»*).
- 🔴 **El campo `license` de la API sigue siendo aserción de tercero** y por eso
  `Trip-com-Group/trip-deals-plugin` **no se promueve a fila verificada** sin leerle el fichero.
- **`gmilano/travel-kb` necesitó `add_repo(access:push)` — NOVENA pasada consecutiva.**
- **Dominios oficiales de la UE: siguen fuera de la lista de permitidos de la sesión.**

### 🥇 NOMINACIONES PARA LA PASADA 132

1. 🥇🥇🥇 **`ODbL-1.0`: LA ÚNICA FAMILIA QUE `re.I` NO ARREGLA Y LA QUE ESTA KB MÁS USA.**
   Medido hoy: no concede ni con la bandera. *Pregunta acotada: ¿cuál es su verbo operativo, y por
   qué no casa ninguno de los 13 patrones de `VERBO_OTORGA`?* 🔴 **Mídase sobre `ODbL-1.0.txt`, que
   ya está cacheado — cero red — y pruébese el patrón nuevo contra los otros 23 ANTES de aceptarlo.**
   🔑 **El impacto es directo: la capa geoespacial entera de `repos/foundations.md` es dato de OSM.**
2. 🥇🥇🥇 **APLICAR `familia_v5()` A LAS FILAS YA PUBLICADAS Y MEDIR EL DELTA.** `131-P2` dejó el
   reconocimiento por verbo **probado sobre los 24 canónicos (3 de 3, 0 falsos positivos) y SIN
   APLICAR al corpus.** *Bar: ¿cuántas de las celdas que hoy dicen `familia: None` pasan a nombrar
   familia?* 🔴 **Cuéntese ANTES de reescribir ninguna celda** (`128-P1`), y **sépase que el
   denominador honesto son los 81 cuerpos cacheados de 63 repositorios, NO las 97 celdas de
   ausencia** — `131-M1` ya demostró que esas no tienen cuerpo que releer. **Cero red.**
3. 🥇🥇 **EXCLUIR `GPL/LGPL` DE LA POBLACIÓN Y BUSCAR SUS HERMANOS POR VOCABULARIO.** `131-M2`:
   `FAMILIA/FAMILIA` y `owner/repo` **son la misma forma**. *Pregunta: ¿cuántas entradas más del
   corpus son pares de familias (`MIT/X11`, `AGPL/Commercial`, `BSD/MIT`) admitidas por forma?*
   🔴 **El filtro debe ser una LISTA DE VOCABULARIO de identificadores SPDX, no un patrón** — y el
   superviviente ambiguo se **imprime para auditoría**, porque un repo puede llamarse así.
   **Cero red.**
4. 🥇 **NORMALIZAR LAS 15 CELDAS CON PREFIJO Y DEJAR LAS 5 SIN HEX COMO ESTÁN** — corrige el reparto
   13/7 que la nominación 4 de la 130 heredaba. 🔴 **Y decídase una cosa que esta pasada deja
   abierta: si se publica un prefijo de 12 hex, ¿se le llama «huella» o se escribe el `sha256`
   entero?** **Hoy los ocho ficheros de contenido no contienen ni una huella completa.**
5. ⬜ **LOS HUECOS REGULATORIOS QUE QUEDAN: CHINA e INDIA.** **Corea CERRADA** por esta pasada
   (`AI Basic Act`, con descargo de fuente única). **China tiene sanción de COMPETENCIA, no de IA**
   — no confundirlas. **India devolvió CERO.** 🔴 **Y queda CHILE INDETERMINADO**: la Ley 21.719
   puede estar vigente desde el 2026-12-01 o postergada a 2027; **las fuentes se contradicen y esta
   KB no lo afirma.** *Resuélvase contra LeyChile, no contra prensa.*
6. ⬜ **NOMINACIÓN 3 DE LA 130 (contar `LICENSES/` clonando 97 repositorios): NO MEDIDA, con el
   coste dicho antes de no gastarlo** — 97 clones para un canal que la 130 midió en **0 de 97**.
   **Declarado, no prometido.** **La nominación 7 de la 101** (ceguera de la API sobre los 236 de
   `99-M3`): **trigésima séptima pasada sin medir.**
7. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — QUINCUAGÉSIMA NOVENA pasada.** Decenas de miles
   de filas bajo **ninguna concesión**. 🔑 **El filo de esta pasada: acaba de publicar dos
   repositorios como NO USABLES por no declarar licencia en ninguno de los dos canales, y este
   repositorio no declara nada en ninguno de los dos canales.** **Bloqueo nombrado, decisión del
   dueño.**
