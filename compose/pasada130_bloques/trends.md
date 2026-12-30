
## Añadido 2026-12-30 (pasada 130) — la frontera comercial de un repositorio de viaje ya no está en su licencia, y la obligación regulatoria del agente ya está escrita en un sitio

### 14. El apéndice comercial: la restricción que ningún instrumento de licencia puede ver

**`letsfg/LetsFG` (2.357★, MCP de búsqueda y reserva de vuelos) concede la MIT íntegra en las
primeras 21 líneas de su `LICENSE` y, tras un `---`, añade un `COMMERCIAL USE ADDENDUM` que pide
el 1 % del valor de cada reserva (mínimo 1 USD), vía Stripe Connect.** El apéndice se declara a sí
mismo **«optional»** y usa **«we ask»**; la MIT de arriba condiciona **sólo** el aviso de copyright.

**Como está escrito, NO es una restricción de licencia.** Y de ahí sale lo que importa:

- El campo `license` de la API devuelve **`NOASSERTION`** ⇒ un filtro por SPDX lo descarta como «sin
  licencia» **con la MIT intacta delante**.
- El lector de concesión de esta KB devuelve **`familia: MIT, CONCEDE: true`** ⇒ publicaría una celda
  **«MIT» a secas**.
- **Ninguno de los dos está roto.** La información comercial **no vive en la concesión**.

🔑 **Es la tercera forma del mismo movimiento y la más difícil de detectar.** `retail` encontró la
**MIT con alcance recortado** (*«MIT License (code only)»*); `travel` encontró el **core MIT con
módulos *Enterprise* de pago**; **esto es un texto que no es licencia, dentro del fichero de
licencia.** 🔴 **Para un estudio: utilizable bajo MIT, y aun así a legales antes de enchufar la
reserva de un cliente — no por la licencia, sino porque un «we ask» dentro de un `LICENSE` crea
expectativa comercial documentada.** ⇒ `Patrón 259`, `Receta P130-1`.

### 15. El lector de licencias falla por DOS ejes, y las familias de cada eje no se solapan

Medido contra **los 24 textos canónicos de `spdx/license-list-data`** (`130-P1`, **ACIERTO**):

- **Eje del VERBO — 4 de 24 no conceden:** `EPL-2.0` (ya medido en la 129), **`ODbL-1.0`,
  `BUSL-1.1`, `Elastic-2.0`**. **Las cuatro OTORGAN explícitamente.** **Tres de las cuatro se
  recuperan añadiendo UN `re.I`**: `familia()` compara insensible a caja y `concede()` no — y el
  discriminante de BUSL y Elastic es **la `y` minúscula de «you»**. Sólo `ODbL` sobrevive: ningún
  verbo cubre *«Licensor grants to You»*. ⇒ `Patrón 256`.
- **Eje del NOMBRE — 3 de 24 no se reconocen:** `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense`
  **no contienen su propio nombre en su texto canónico** (`grep -c` = 0). El lector devuelve
  `familia: None` **aunque los tres CONCEDEN**, y esta KB archiva `familia: None` como *«sin
  concesión localizable»*. ⇒ `Patrón 257`.
- 🔑 **La intersección de los dos ejes es VACÍA (medida).** **7 de 24 familias (29,2 %) se leen mal en
  al menos un eje, y mirando un solo eje no se ve el otro.** Eso explica por qué cinco pasadas de
  arreglos dejaron el problema abierto: **cada una arregló el eje que estaba mirando.**

### 16. El canal REUSE es un singleton en `travel`, y eso es una decisión de ingeniería

**0 de 97 repositorios, 1.158 peticiones** (`130-P2`, **REFUTADA**). `transitous` sigue solo.
🔑 **Un cero con denominador es un hallazgo: el barrido por defecto de un engagement de `travel` NO
necesita el canal REUSE.** Lo que sí necesita, y esta pasada lo demuestra, es **clonar** cuando haya
que contar un directorio: `raw` no sabe listar, y por eso `LICENSES/` de `transitous` parecía tener
4 ficheros y tiene **11** — **con un `CC-BY-NC-ND-4.0` dentro** (no comercial, sin derivadas).

### 17. La obligación del agente de viaje: APAC ya tiene marco escrito, LATAM sigue en proyecto

`130-P6` (**ACIERTO**) cierra tres de los seis huecos de la 129, **todos en APAC**:
**Singapur** — `IMDA Model AI Governance Framework for Agentic AI`, **enero de 2026, actualizado en
mayo de 2026**, voluntario, y sus cuatro exigencias describen un agente de reserva; **Japón** —
`AI Promotion Act`, **junio de 2025**, ley **sin sanciones**; **Australia** — **sin ley**, aplica
privacidad y consumo, política en el `National AI Plan` de **diciembre de 2025**.
🔴 **LATAM: cuarta pasada sin norma propia en vigor.** Brasil `PL 2338/2023` **aprobado por el Senado
y pendiente en la Cámara**; Chile **aún en el Senado**; México **sin ley general**.
🔑 **La consecuencia operativa: en APAC un pliego puede alinearse con un marco aunque no obligue; en
LATAM lo que gobierna el riesgo del agente es la norma de DATOS PERSONALES y de CONSUMO, no la de IA.**
**Todo de fuente secundaria y marcado como tal.**

### 🔴 Los defectos de esta pasada, seis, y cinco los imprimió un control antes de tocar un dato

**`130-D1`** **las dos mitades del mismo lector discrepan en sensibilidad a mayúsculas**: `familia()`
usa `re.I` y `concede()` no. **Es el 75 % del fallo de `130-P1` y se arregla con una bandera.**
**Medido y DELIBERADAMENTE SIN ARREGLAR** — `128-P1` enseñó que arreglar antes de contar deja un bar
vacío; **el arreglo se nomina con el número delante.**
**`130-D2`** 🔑 **EL QUE MÁS VALE: mi propio instrumento dijo 6 y la verdad es 3.** Midiendo *«¿el
texto contiene su propio nombre?»* sobre el texto **CRUDO** salían `GPL-2.0`, `GPL-3.0` y `LGPL-2.1`
como anónimas. **Falso:** `familia()` busca sobre la cabecera **PLEGADA** con `" · "`, y el patrón
`...LICENSE.{0,40}Version 3` no cruza el salto de línea que el título canónico lleva en medio.
**Tres de los seis eran un artefacto de MI normalización.** **Es `Patrón 244` —la unidad decide el
número— en su sexta pasada seguida, y la unidad era el PLEGADO DE LÍNEA.**
**`130-D3`** **una lista fija de nombres de fichero NO es una enumeración de un directorio**, y la usé
como tal **en la pasada que medía un canal de directorio**: 4 nombres probados, **11 ficheros reales**
en `LICENSES/` de `transitous`. **El 0 de 97 se sostiene** (ninguno sirvió el manifiesto, que no
depende de la lista) **pero un repo con sólo `LICENSES/ISC.txt` se habría contado como ausencia.**
**`130-D4`** **el «19 celdas» que heredé de la nominación 3 no corresponde a NINGUNA unidad medible:
por ocurrencia de la cadena son 45, por celda de tabla son 20.** 🔴 **Mi sobre predijo *«19 son
ocurrencias»* y eso también es falso.** **Un recuento heredado sin su unidad declarada no se puede
ni confirmar ni refutar** ⇒ `Patrón 260`.
**`130-D5`** **`git ls-remote` contra un repositorio inexistente devuelve
`could not read Username for 'https://github.com'`** — **un prompt de autenticación, no un 404.**
**Inexistente y privado dan la MISMA señal por este canal**, igual que `curl` imprime `000` donde el
proxy rechaza el CONNECT (`129-D7`).
**`130-D6`** **contar «cabeceras AGPL» sin separar código de activos** habría publicado una conclusión
sobre la licencia del CÓDIGO a partir de **metadatos de tres LOGOS**. Son 3 de 163 — suficientes para
escribir *«hay ficheros bajo la variante estricta»* y dejar al lector creyendo que afectan al
software. **Y un token `CC0-1.0\n\n')` demostró que un `grep` de identificadores SPDX admite cadenas
dentro del CÓDIGO FUENTE, no sólo cabeceras.**

🔑 **`D2`, `D3`, `D4` y `D6` son la MISMA ley: la unidad —de carácter, de fichero, de celda, de clase
de artefacto— decide el número. Sexta pasada seguida.** **Y tres de los cuatro se los hizo esta
pasada a sí misma y los cazó antes de publicar la cifra, que es la única diferencia que cuenta.**

### 🥇 NOMINACIONES PARA LA PASADA 131

1. 🥇🥇🥇 **AÑADIR `re.I` A `concede()` Y MEDIR EL DELTA SOBRE LAS FILAS YA PUBLICADAS.** `130-D1`
   deja el arreglo identificado, probado sobre 24 textos canónicos y **sin aplicar**. *Pregunta
   acotada: de las 97 celdas de ausencia de esta KB, ¿cuántas cambian de veredicto con la bandera?*
   🔴 **Séllese el bar DESPUÉS de contar cuántas de las 97 tienen cuerpo cacheado, no antes** — y
   **mídase el delta ANTES de reescribir ninguna celda.** **Cero red** (los cuerpos están en
   `pasada128_cuerpos/` y `pasada130_spdx/`).
2. 🥇🥇🥇 **DAR NOMBRE A LAS FAMILIAS QUE NO LO LLEVAN — `Patrón 257`.** `BSD-2-Clause`,
   `BSD-3-Clause` y `Unlicense` no se reconocen por su propio texto canónico. **El arreglo no es un
   patrón de título: es reconocer la familia POR SU VERBO cuando el título falta** (*«Redistribution
   and use… are permitted»* ya identifica BSD sin ambigüedad). *Bar: cuántas de las 3 se recuperan
   sin introducir un falso positivo sobre las otras 21.* **Cero red.**
3. 🥇🥇 **CONTAR `LICENSES/` CLONANDO, NO LISTANDO NOMBRES — `130-D3`.** *Pregunta: de los 97
   repositorios de la población de ausencia, ¿cuántos sirven un `REUSE.toml` o un `.reuse/dep5`?*
   **Ya está medido: 0.** Lo que NO está medido es **cuántos tienen un `LICENSES/` con un nombre
   fuera de mi lista de 4.** 🔴 **La única forma honesta es clonar `--depth 1`, y 97 clones es caro:
   acótese a los que `ls-remote` dé por vivos y dígase el coste antes de gastarlo.**
4. 🥇 **NORMALIZAR LAS 13 CELDAS DE `7.047 B` QUE SÍ LLEVAN HUELLA, Y DEJAR LAS 7 SIN HUELLA COMO
   ESTÁN.** `130-P3` probó con `sha256` que `7.047` es **el canónico de 7.048 B menos el salto final**
   (las DOS huellas publicadas por esta KB se reproducen exactamente). 🔴 **Pero 7 de las 20 celdas
   publican un tamaño SIN huella: no se pueden normalizar porque no identifican ningún cuerpo.**
   *Bar: 13 corregidas, 7 marcadas como no verificables.* **Cero red.**
5. ⬜ **LOS HUECOS REGULATORIOS QUE QUEDAN: China, Corea e India (APAC).** Singapur, Japón y Australia
   **CERRADOS** por `130-P6`. **LATAM queda abierto por CUARTA pasada** — y la pregunta cambia:
   *¿cuál es la norma de DATOS PERSONALES y de CONSUMO que hoy gobierna a un agente de reserva en
   Brasil, México y Chile?* 🔑 **Preguntar por «ley de IA» en LATAM lleva cuatro pasadas devolviendo
   proyectos de ley; la obligación real está en otro cuerpo normativo.**
6. ✅ **CERRADO, NO RE-NOMINAR:** **nominación 1 de la 129** (arreglar el lector para EPL-2.0:
   **medido — 4 de 24 familias fallan, causa identificada, `130-D1`**) · **nominación 2** (barrer la
   KB con el canal REUSE: **hecha — 0 de 97 en 1.158 peticiones; es un singleton, `130-P2` REFUTADA**)
   · **nominación 4** (`AGPL-only` vs `-or-later` en `transitous`: **CERRADA — 160 de 163 cabeceras
   dicen `-or-later` y las 3 `-only` son sidecars de LOGOS, no código; `130-P4` ACIERTO**).
   **Ninguna se re-nomina sin un fichero y un número de línea.**
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **trigésima sexta
   pasada sin medir.** Declarado, no prometido. 🔑 **Y esta pasada le quita una excusa: `NOASSERTION`
   en `letsfg/LetsFG` NO es ceguera de canal —el fichero está en la raíz y se llama `LICENSE`— sino
   que el fichero lleva 1.095 B que no son la licencia. Parte de los 236 pueden ser esto.**
8. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — QUINCUAGÉSIMA OCTAVA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**. 🔑 **El filo de esta pasada: acaba de publicar que `transitous`
   reparte once licencias con un manifiesto de 807 B, y que un `CC-BY-NC-ND-4.0` escondido en un
   directorio cambia lo que un estudio puede hacer con un clon. Este repositorio republica datos
   derivados de CC0, de ODbL y de un repositorio REUSE de once licencias, y no declara nada.**
   **Bloqueo nombrado, decisión del dueño.**
