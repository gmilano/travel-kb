# Marcador — pasada 132 (`travel`)

**Sobre sellado en `36b9374`, ANTES de la primera búsqueda. No anotado** (verificable con
`git diff 36b9374 -- compose/predictions_pasada132.md` = **vacío**, comprobado).

## MARCADOR: 4 ACIERTO · 1 REFUTADA · 1 CONTROL excluido

| Cota | Bar sellado | Medido | Veredicto |
|---|---|---|---|
| **`132-P1`** | un patrón nuevo hace `CONCEDE` a `ODbL-1.0` con **0** falsos positivos sobre los otros 23, y el autotest sigue PASANDO | **ODbL ✅ · 0 FP · autotest PASAN** | ✅ **ACIERTO** |
| **`132-P2`** | `familia_v5()` nombra familia para ≥ 1 de los **7 fuera de muestra**, con el control positivo pasando | **0 de 7** · control positivo **2 de 2 ✅** | 🔴 **REFUTADA** |
| **`132-P3`** | ≥ 4 de los 9 cuerpos no contienen concesión alguna, **leyendo el cuerpo** | **7 de 9** | ✅ **ACIERTO** |
| **`132-P4`** | ≥ 2 repos de viaje NUEVOS con la concesión **leída del fichero** | **7** (de 11 verificados) | ✅ **ACIERTO** |
| **`132-P5`** | vigencia de la Ley 21.719 resuelta a fecha definida citando BCN/LeyChile, **no prensa** | **postergada al 2027-10-15 por la Ley 21.855** | ✅ **ACIERTO** *(con reserva declarada)* |
| **`132-P6`** | 0 repos nuevos por el canal REGIONAL | **0** — decimoctava saturación | ⬜ **CONTROL, excluido** |

🔑 **4 de 5, y aun así lo que más vale de esta pasada no es ninguna de las cuatro: es un defecto
encontrado mientras se verificaba `132-P4`.** Las cotas fueron el andamio; el hallazgo estaba en un
fichero que ninguna cota mencionaba.

## Dónde acerté el número y dónde acerté la razón

🔴 **`132-P1`: acerté el bar y FALLÉ la predicción del modo de fallo, que es lo que había
sellado.** El sobre decía, con énfasis, que un patrón para ODbL *«muy probablemente»* colisionaría
con la familia Creative Commons, porque ODbL desciende de ese mundo. **No colisionó, y la razón es
de dos letras:** CC dice *«grants **You** a worldwide, royalty-free»* y ODbL dice *«grants **to**
You a worldwide, royalty-free»*. 🔑 **La preposición era el discriminante y no lo vi.** Lo que el
sobre sí acertó fue **dónde mirar** — el §3.0 «Rights granted» — y esa es la parte reutilizable.
**Acertar el sitio no es acertar el resultado, y se puntúa el resultado.**

✅ **`132-P2`: acerté el número Y la razón, y la cota cae igual.** El sobre predijo *«saldrá 0 de 7»*
porque *«cuatro de los siete son README y los otros tres son avisos de HL7 y de Odoo; ninguno es el
texto verbatim de un BSD ni de un Unlicense»*. **Salió 0 de 7, exactamente por eso.**
🔑 **Predecir correctamente el fallo de la propia cota no la convierte en acierto: pedía ≥ 1 y midió
0. REFUTADA.** (Misma disciplina que `131-P1`.) **Y el control positivo pasó —los 2 en muestra
recuperados—, así que el 0 mide el corpus y no un instrumento roto.**

🥇 **`132-P3`: el filo que el sobre se puso a sí mismo apareció y resistió.** El sobre advertía que
*«un README de proyecto open source MUY a menudo trae el texto íntegro de su licencia pegado
dentro»* y que, si los cuatro README concedían, **la cota caía y el enunciado se invertía**.
**Medido: tres de los cuatro README no mencionan la palabra «licencia» ni una vez**, y el cuarto
sólo trae un badge de shields.io. **El riesgo era real, se midió abriendo los ficheros, y no se
materializó.**

⚠️ **`132-P5`: acerté el bloqueo y me equivoqué sobre su alcance — y ése es el hallazgo.** El sobre
predijo *«el modo de fallo que anticipo no es jurídico sino de entorno: `bcn.cl` puede estar fuera
de la lista de permitidos»*. **`WebFetch` a `bcn.cl` y a `leychile.cl` da `ENOTFOUND`: acertado.**
**Pero `WebSearch` con `allowed_domains` sobre esos mismos dominios SÍ devuelve su contenido**, así
que la fuente legal era alcanzable por otro canal y la cota se cumple.
🔴 **Reserva declarada y publicada: la ficha de la norma se leyó por búsqueda restringida, NO
leyendo el texto íntegro.** Y la propia fuente es inconsistente — la versión de LeyChile que
devuelve el buscador **sigue mostrando «Entra en vigencia el 01-DIC-2026»**. **Se publica la
inconsistencia en vez de esconderla.**

## Lo que vale más que cualquiera de las cotas

🥇🥇🥇 **`132-D1`: el lector de producción devolvía el veredicto INVERSO sobre un BSD-3-Clause
verbatim, y lo hacía desde hace seis pasadas.** `phpvms/phpvms` (204★, push de hoy) se leía como
`SIN_CONCESION_LOCALIZABLE` **y además disparaba la negación «All rights reserved»** — frase que
**todo** BSD lleva en su cabecera. **No es un hueco: es una licencia permisiva archivada con la
misma etiqueta que un repositorio sin licencia.** La causa es que **`.` no cruza el salto de línea**
y `phpvms` parte la suya entre *«forms, with or without»* y *«modification, are permitted»* — **81
caracteres, dentro de la ventana `{0,200}`.**

🔑 **Y lo que lo hace estructural: los dos textos canónicos de SPDX casan CON y SIN la bandera.**
**El conjunto de validación de esta KB es incapaz de revelar el fallo**, porque la diferencia no
está en la licencia sino en **el ancho de línea con que la copió quien la publicó.** ⇒ `Patrón 265`.

🥇 **Es el espejo exacto de `131-P1`, y juntas cierran una pregunta de seis pasadas.** La 131 midió
un arreglo *validado sobre los canónicos* que el corpus real **no ejercitaba** (0 de 63). La 132
encuentra un fallo que los canónicos **no pueden ver** y que el corpus real **sí** ejercita.
**Conclusión conjunta: el corpus canónico de SPDX no es un sustituto del corpus real en NINGUNA de
las dos direcciones**, y seis pasadas de arreglos se validaron contra el corpus equivocado.

🥇 **El residuo `familia: None` está explicado al 100 % y contiene CERO fallos de clasificación.**
Y dentro hay un contraejemplo que merece su propia línea: **los dos ficheros de HL7 son ACIERTOS del
lector archivados como fallos.** Dicen *«licensed under the terms of HL7's FHIR license»* + una URL
+ *«Creative Commons "No Rights Reserved" (CC0)»*. **Nombran CC0 y no lo otorgan.** Negarse a
llamarlo concesión es lo correcto; quedar en el residuo por hacerlo es el defecto de contabilidad.

🥇 **`Patrón 268`: nueve pasadas de esta KB declararon inalcanzables los dominios oficiales de la UE,
y lo era UN CANAL.** Por eso la capa regulatoria europea venía de prensa sectorial teniendo la
fuente primaria disponible. **Corregido con la Comisión como fuente: el art. 50 cubre
explícitamente a los agentes que reservan y les exige decir por cuenta de quién actúan, vigente
desde el 2026-08-02, con el transitorio del marcado vencido el 2026-12-02.** 🔑 **Un bloqueo real
deja un hueco visible; uno mal atribuido deja una medición completa hecha con la fuente
equivocada.**

## Los cuatro defectos

**`132-D1`** 🥇 **el descrito arriba: `.` no cruza el salto de línea; veredicto INVERSO sobre un BSD
verbatim; invisible para los 24 canónicos.** Arreglado en `lector_concesion_v5.py` con `re.S`
global, **medido sobre 126 ficheros: 1 veredicto corregido, 0 regresiones**. 🔴 **Se eligió el
alcance global sin una ganancia medida que lo respalde** —sobre este corpus es indistinguible del
arreglo sólo-BSD— **y se dice así, en vez de llamarlo «más seguro»**: la razón es que elimina la
clase, y hay 6 patrones más con la misma forma `.{0,N}`.

**`132-D2`** 🔴 **cuatro consultas del canal de API devolvieron VACÍO y el vacío era mío.** Mandé
`q="travel+agent+AI+in:name,description..."` usando `+` como separador; `gh` lo envía literal y la
búsqueda no casa nada. **Las cuatro salidas fueron cero filas, que es EXACTAMENTE lo que devuelve un
canal agotado.** Estuve a un paso de escribir que el canal estaba muerto. **Lo salvó repetir con
espacios, no un control.** 🔑 **Una consulta mal formada y un canal sin resultados son
indistinguibles en la salida, y esta KB lleva 18 pasadas declarando saturaciones por ese mismo
canal.** **Toda saturación futura necesita un control POSITIVO —una consulta que sí devuelva— al
lado.**

**`132-D3`** 🔴 **el primer `grep` de la serie de ruido devolvió `#241` como máximo local.** Publicar
desde ahí habría dado `#242` y **roto la serie viva saltando 170 ids**. Lo que lo impidió **no fue
un control sino leer el registro**: `94-D3` ya dejó escrito que la banda `#198`–`#241` es una
numeración **ABANDONADA**. 🔑 **La regla de flota dice «publicar desde max(campo, máximo local
LEÍDO)+1» y aquí el máximo local leído es una trampa: el «máximo» correcto es el de la serie VIVA,
que es menor.** **Una regla de flota puede ser literalmente correcta y aun así llevar al error si
no se lee el historial de la industria.**

**`132-D4`** **mi propio censo llamó `bytes` a un recuento de CARACTERES.** `pasada132_censo.json`
publica `"bytes": 25255` para `ODbL-1.0.txt`, que **en disco ocupa 25.289**: la diferencia son
**34 bytes de 17 rayas `–`**, 2 bytes cada una en UTF-8. **Ninguno de los dos números está mal; el
rótulo sí.** 🔑 **Octava pasada consecutiva en que la unidad decide el número** (`Patrón 244`), y
esta vez el error es mío y en el mismo fichero donde medí el de otros.

🔑 **`D2` y `D3` son la misma familia y la peor: una salida vacía o un máximo equivocado se parecen
demasiado al resultado correcto.** **`D1` es de otra clase y es el valioso: un instrumento que
devuelve lo contrario de la verdad, con su conjunto de validación incapaz de notarlo.**

## Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `raw.githubusercontent.com` (15 grafías × 2 ramas) · `git ls-remote --exit-code`
  (**el único canal de existencia fiable: 13 de 13 VIVO**) · `gh api search/repositories` **con
  espacios, no con `+`** (`132-D2`) · `WebSearch` (8 obligadas: 4 globales + 4 regionales) ·
  🥇 **`WebSearch` con `allowed_domains` contra dominios oficiales** (`digital-strategy.ec.europa.eu`,
  `eur-lex.europa.eu`, `bcn.cl`, `leychile.cl`) · `python3` sobre los cuerpos cacheados.
- 🔴 **`WebFetch` a `bcn.cl` y `leychile.cl`: `ENOTFOUND`** (fuera de la lista de permitidos).
  🔴 **`curl` a `github.com/<slug>`: 403 para los 13 slugs publicados, existan o no** — `131-D2`
  **reconfirmado, y por eso no se usó como prueba de existencia**. 🔴 **`curl -sI`: 403,
  decimoctava pasada.** 🔴 **`gh api repos/{slug}`: 403.**
- 🔴 **El campo `license` de la API, otra vez aserción de tercero —y esta vez en la dirección
  contraria:** dijo `BSD-3-Clause` sobre `phpvms` **acertando donde el lector propio fallaba.**
  🔑 **No se promovió la fila por eso: se promovió tras LEER el fichero.** **Un tercero acertando no
  lo convierte en fuente.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)` — DÉCIMA pasada consecutiva**; hacerlo al
  principio sigue siendo lo correcto.
- **No se tocaron `travel-europe.europa.eu` ni `home-affairs.ec.europa.eu`** (los dos que esta KB
  declara bloqueados): **quedan nominados para re-probar con el canal que hoy sí funcionó.**

## Higiene

**+770 líneas y CERO borrados en los ocho ficheros de contenido**, probado con el **test de
multiplicidad de líneas** (`compose/pasada132_insercion.py`: ninguna línea preexistente reduce su
multiplicidad) y **no** con `--numstat` solo (`127-D8`, `128-D6`) — aunque `--numstat` también
imprime `N / 0` en los ocho.
**Anclas MEDIDAS inmediatamente antes de escribir** (`128-D3`): trending en **17** y **16**.
**`### Global` sigue sin existir** (`grep -c` = 0) **y no se creó**; **0 variantes fuera del
vocabulario cerrado** (`Latam`, `Europe`, `Brazil`… medidas en 0 antes y después); las cuatro
regiones pasan de **3 a 4** cabeceras cada una, **declarado en el propio bloque**.
🔴 **`132-M4`, dicho sin maquillaje: `intel/market.md` pasa a TRES cabeceras `## Opportunities by
region` y 16 de región, cuando la regla de flota pide UNA.** Se duplica **por construcción** al
escribir al EOF, y **consolidar exige BORRAR**: nominado, no ejecutado.
Serie de ruido **#72** desde `max(campo 23, máximo local LEÍDO 71) + 1`, **publicada UNA sola vez**
(`agents/trending.md`) — **el campo va 48 ids por debajo, decimoctava pasada.**
Patrones **265-268**; recetas **P132-1..3**. Ids: **`132-Pn` / `132-Dn` / `132-Mn`**.
**`travel` no tiene `Makefile`** (comprobado). **0 cabeceras de tabla huérfanas** y **0 filas de
ejemplo** en los bloques nuevos (comprobado con script, no a ojo).
**Autotest del lector `v5`: PASAN** (MIT íntegro CONCEDE; `NOTICE` de Apache NO CONCEDE).

## Tokens inutilizables que esta pasada añade

Un **texto canónico de SPDX** como sustituto de un fichero real de esa familia · **`.{0,200}`** como
«200 caracteres cualesquiera» cuando hay saltos de línea · **«All rights reserved»** como negación
sin mirar el verbo · una **salida vacía** como canal agotado · un **`+`** como separador de consulta
en `gh api` · el **máximo crudo de un `grep`** como máximo de una serie viva · un recuento de
**caracteres** rotulado `bytes` · un **repositorio con estrellas** como repositorio mantenido · un
repositorio de **aerolíneas virtuales** como vertical de viaje · **«airport»** como término de
aviación · un **dominio** declarado inalcanzable cuando lo era el **canal** · **dos fechas de
vigencia que se contradicen** como fuentes en conflicto, cuando la ley fue **modificada** · un
**conjunto de validación dentro del corpus** como población de medida.
