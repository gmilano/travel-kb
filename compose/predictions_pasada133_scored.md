# Marcador — pasada 133 (`travel`)

**Sobre sellado en `8bfe2e5`, ANTES de la primera búsqueda. No anotado** (verificable con
`git diff 8bfe2e5 -- compose/predictions_pasada133.md` = **vacío**, comprobado).

## MARCADOR: 4 ACIERTO · 2 REFUTADA · 1 CONTROL excluido

| Cota | Bar sellado | Medido | Veredicto |
|---|---|---|---|
| **`133-P1`** | de los **151** slugs publicados con marcador de no-concesión, **≥ 5** dan `CONCEDE` al releer el fichero | **51 de 151 (33,8 %)** | ✅ **ACIERTO** |
| **`133-P2`** | **≥ 1** de los recuperados es atribuible al arreglo `re.S` (misma lista de patrones con y sin la bandera) | **1** — `aixm/browser`, BSD-3 | ✅ **ACIERTO** *(y mi predicción, errónea)* |
| **`133-P3`** | tras una regla de pertenencia explícita, el residuo `familia: None` queda **por debajo de 3** | **6** | 🔴 **REFUTADA** |
| **`133-P4`** | los 4 repos de README nombran familia desde un fichero de concesión real **en ≥ 3 de 4** | **2 de 4** | 🔴 **REFUTADA** |
| **`133-P5`** | **≥ 2** repos de viaje NUEVOS con la concesión **leída del fichero** | **5** (de 9 verificados; un sexto concedía pero YA estaba publicado) | ✅ **ACIERTO** |
| **`133-P6`** | `WebSearch` con `allowed_domains` devuelve contenido primario de **≥ 1** de los 2 dominios pendientes | **2 de 2** | ✅ **ACIERTO** |
| **`133-P7`** | **CONTROL, excluido:** el canal REGIONAL no aporta repos nuevos (19.ª) | **0 publicables** (6 filas, todas ≤ 1★), **con control positivo pasando** | ⬜ **CONTROL** |

🔑 **4 de 6, y lo que más vale de la pasada son las DOS QUE CAYERON.** Las cuatro que acertaron
confirmaron cosas que ya se sospechaban; las dos refutadas destaparon **cuatro licencias que un
estudio no puede usar** y **dos defectos distintos del instrumento de lectura**.

## Dónde acerté el número y dónde acerté la razón

🥇 **`133-P1`: acerté el bar, acerté la razón, y el sobre acertó en no fiarse de su propio
acierto.** Sellé que se cumpliría *«con holgura, pero por la razón menos interesante»* —porque
nunca se leyó el fichero, no por el salto de línea— y **por eso sellé `133-P2` aparte**. Midió
**51**, de los cuales **1** es del salto de línea. 🔑 **Sin esa separación, `133-P1` habría sido una
cota de 51 que no distingue dos causas, y el mérito del arreglo de la 132 se habría inflado 51×.**

🔴 **`133-P2`: la cota ACIERTA y mi predicción fue ERRÓNEA, y se dice en ese orden.** Sellé
*«predigo que CAE: saldrá 0»* razonando desde la tasa de la 132 (1 de 126). Salió **1**, el bar era
**≥ 1**: **ACIERTO.** 🔑 **Se puntúa el resultado, no la predicción** — exactamente la disciplina
que la 132 aplicó contra sí misma en `132-P2`, donde predijo bien y la cota cayó igual.
**La simetría importa: si una predicción correcta no salva una cota caída, una predicción errónea
no derriba una cota cumplida.** Y la consecuencia sustantiva: **`132-D1` era una clase, no un caso
—dos instancias, las dos BSD-3— así que el arreglo global sí tenía una ganancia detrás, y la 132
acertó sin poder demostrarlo.**

🥇🥇🥇 **`133-P3`: el filo que el sobre se puso a sí mismo apareció, y la cota cayó por el lado
correcto.** El sobre advertía que *«una regla de pertenencia escrita DESPUÉS de ver el residuo es
una regla ajustada al resultado»* y se obligó a enunciarla **sin nombrar ni un fichero**
(«un cuerpo pertenece si su NOMBRE promete una concesión») y a dejar los punteros de HL7 **dentro**
del corpus, en clase propia. **Se cumplió las dos cosas y aun así midió 6.**
🔑 **Y al abrir los seis apareció lo que ninguna cota mencionaba: los seis TIENEN licencia.
Ninguno es un repositorio sin licenciar, y cuatro son inutilizables para un entregable de cliente.**
🔴 **Si hubiera salido 2, el informe diría «residuo resuelto» y se habrían ido con él dos PolyForm
Noncommercial, un módulo Enterprise de n8n y un puntero a los términos de Visa.** ⇒ `Patrón 272`.

🥇🥇 **`133-P4`: acerté el modo de fallo que sellé, palabra por palabra.** El sobre decía: *«si sale
< 3, la noticia es mucho mayor que la cota: significaría que la rejilla de 15 grafías × 2 ramas
falla sobre proyectos de primera línea, y entonces el problema no es el residuo sino el barrido»*.
**Salió 2 y es exactamente eso: las dos ausencias son DOS DEFECTOS DEL INSTRUMENTO** —
`LICENSE.TXT` con la extensión en mayúsculas (`Patrón 270`) y el aviso corto de la FSF
(`Patrón 271`) — **no dos repositorios sin licencia.**

⚠️ **`133-P6`: no supe predecirla y lo dije; se cumplió a 2 de 2 y además enseñó algo.** El sobre
temía que los dominios respondieran y **no tuvieran nada que decir** sobre agentes de IA —
*«entonces la cota se cumpliría y no enseñaría nada, igual que `132-P1`»*— y se obligó a separar
**¿responde el canal?** (lo sellado) de **¿aporta la fuente?**. **Respuesta: SÍ y SÍ.**
`Patrón 268` pasa de dos dominios a **cuatro de cuatro**, y la fuente trae la frontera digital
europea: **EES operativo desde el 2026-04-10, ETIAS «not in operation»**.
🔴 **Y una reserva declarada: que ETIAS no arranca en su ventana publicada es una INFERENCIA mía a
partir de tres datos de la Comisión (hoy es 30-12, la ventana cierra mañana, el aviso prometido
«several months prior» no existe), no un anuncio. Se publica como inferencia.**

## Lo que vale más que cualquiera de las cotas

🥇🥇🥇 **Una falsa CONCESIÓN sin familia es peor que una falsa ausencia, y esta KB tenía cuatro.**
Medido sobre **378 cuerpos cacheados, cero red**: **16 CONCEDEN y el lector no nombra su familia**,
y **4 son Creative Commons NonCommercial** (`ClickHouse/adsb.exposed`, `tbsalling/aismessages`,
`chris-dworschak/acled.api`, `Hsuant/LifeLens`). La causa cabe en una línea: **la tabla tiene
`Attribution 4.0` y `Attribution-ShareAlike 4.0` y NINGUNA entrada NonCommercial**, mientras el
verbo genérico de CC *sí* dispara ⇒ **concede + familia `None`**.

🥇 **Es el espejo exacto de `132-D1` y NO son simétricos.** La 132 encontró al lector diciendo
*«sin concesión»* sobre un BSD permisivo: **falsa alarma, conservadora — sólo RETRASA.** La 133 lo
encuentra diciendo *«concede»*, sin nombre, sobre licencias que **prohíben facturar**: **falsa
tranquilidad — INVITA A USAR.** 🔑 **Un estudio que lee «concede» y no ve familia asume permisiva, y
para CC BY-NC esa suposición es la factura.** ⇒ `Patrón 269`.

🥇 **Y el filo que lo vuelve urgente:** `mater1996/travel-planning`, uno de los dos PolyForm
Noncommercial, **apareció recomendado en una de las búsquedas obligadas de ESTA MISMA pasada** como
«proyecto Python de planificación de viaje». 🔑 **El riesgo de `Patrón 266` no era sólo que un repo
de «travel» no fuera de viaje: es que SEA de viaje, tenga estrellas, lo recomiende un recopilatorio
y su fichero prohíba el uso comercial.**

🥇 **La grafía 16 era la misma palabra en mayúsculas.** `Project-OSRM/osrm-backend` —motor de ruteo
de referencia— se publicaba como **sin concesión** tras 30 sondas. Tiene **`LICENSE.TXT`**:
`LICENSE.txt` → **404**, `LICENSE.TXT` → **200**. 🔴 **Las 15 grafías variaban el NOMBRE y nunca la
EXTENSIÓN, y esta KB ya había pagado `LICENCE` británico y `COPYING@master`. La lección estaba
comprada y la rejilla seguía en 15 porque 15 parecen muchas.** ⇒ `Patrón 270`.

🥇 **Ocho repositorios conceden con el aviso que redacta la propia FSF.** `OpenTripPlanner` trae el
texto literal de *«How to Apply These Terms»* y el lector lo archiva como PUNTERO, porque su tabla
sólo tiene el articulado íntegro. **12 cuerpos = 8 repositorios distintos.**
🔑 **Ocho contra el uno del salto de línea: la clase es OCHO VECES la que la 132 arregló, y las dos
son el mismo defecto de fondo — una tabla validada contra los textos canónicos, cuando el mundo
publica formas cortas.** ⇒ `Patrón 271`.

## Los seis defectos

**`133-D1`** 🔴 **mi instrumento escribía un nombre de fichero FIJO, y la segunda invocación destruyó
en silencio el resultado de la primera.** Corrí los 151 slugs, luego los 4 de `133-P4` con el mismo
script, y `pasada133_concesiones.json` pasó a contener **4 entradas donde había 151**. 🔑 **Lo que
lo salvó no fue un control: fue que los cuerpos quedaban cacheados**, así que se reconstruyó sin red
con `pasada133_rehace.py` — y la reconstrucción **concuerda con el log de la corrida** (51 + 2 = 53),
que es el control que no tuve antes. **Arreglado: el nombre de salida deriva de la lista de entrada.**

**`133-D2`** 🔴 **mi marcador NO COMERCIAL disparó sobre el UNLICENSE, que es una dedicación al
dominio público.** El Unlicense enumera *«for any purpose, commercial or non-commercial»* como
propósitos **PERMITIDOS**, y mi regex leyó **la palabra sin mirar el verbo**. 🔑 **Es `Patrón 243`
—la regla que esta KB lleva ocho pasadas registrando— cometido por mí en el fichero donde medía el
de otros, igual que `132-D4`.** Corregido exigiendo que el término **RESTRINJA**, con control
positivo (CC BY-NC-SA) y negativo (Unlicense) impresos: **5 → 4 no comerciales.**

**`133-D3`** 🔴 **una afirmación mía del propio sobre, falsa.** Describí `132-D1` como un veredicto
*«inverso»* porque la negación «All rights reserved» disparaba. **Leyendo
`lector_concesion_v5.py:164`, `concede()` devuelve `bool(v)` y la lista de negaciones se calcula
pero NO SE APLICA.** El veredicto inverso fue real en `v3`/`v4`; **en `v5` el fallo era una falsa
ausencia, no una inversión.** 🔑 **Heredé la frase del marcador de la 132 sin abrir la función, y la
sellé.** Un token inutilizable se propaga exactamente así.

**`133-D4`** 🔴 **la rejilla de 15 grafías como prueba de ausencia** — descrito arriba
(`Patrón 270`). **La parte que es defecto y no hallazgo: publiqué «100 de los 151 siguen sin
concesión» calculado con la rejilla que acababa de demostrar incompleta.** Corregido antes de
cerrar: **la cifra se publica como TECHO, no como recuento**, y los cuatro que se nombran se
re-probaron con **20 grafías × 2 ramas** antes de afirmar su ausencia.

**`133-D5`** 🔴 **mi recuento llamó «12 cuerpos» a 8 repositorios.** `OpenTripPlanner` aparece
**cuatro veces** porque este corpus guarda el mismo objeto bajo **tres convenciones de nombre a la
vez** —`owner_repo__rama__fichero`, `owner_repo_fichero` y una **variante de caja en el owner**
(`OpenTripPlanner_…` junto a `opentripplanner_…`)— y `hsdn/metar-taf` dos (LICENSE + README).
**Publicarlo como 12 repositorios habría inflado el hallazgo un 50 %.** Familia de `89-D4` de
`retail`, y **lo único que lo atrapó fue mirar QUÉ eran los duplicados.**

**`133-D6`** **mi propia puerta de higiene marcó 103 falsos positivos.** La comprobación «toda fila
con licencia lleva URL» barría **los ocho ficheros enteros** y marcaba filas **preexistentes** que
citan el slug entre comillas invertidas, o que son tablas de análisis de bytes y no filas de repo.
🔑 **El bar de calidad es sobre lo que esta pasada ESCRIBE: el alcance correcto era el DIFF.**
Re-acotada: **0 sobre 866 líneas nuevas.** **Una puerta demasiado ancha no es más estricta: es
ruido que entrena a ignorarla.**

🔑 **`D1`, `D2`, `D3` y `D5` son todos MÍOS y de la misma familia: un número o una etiqueta que
parecía correcta.** **`D3` es el peor de los cuatro, porque no lo medí mal: lo heredé y lo sellé.**

## Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `raw.githubusercontent.com` (15 grafías × 2 ramas, **y la 16.ª en mayúsculas**) ·
  `git ls-remote --exit-code` (**único canal de existencia fiable: 6 de 6 VIVO**) ·
  `gh api search/repositories` **con espacios, nunca con `+`** (`132-D2`) · `WebSearch` (las 8
  obligadas: 4 globales + 4 regionales) · 🥇 **`WebSearch` con `allowed_domains` contra dominios
  oficiales — ahora 4 de 4** (`travel-europe.europa.eu`, `home-affairs.ec.europa.eu` añadidos a
  `digital-strategy.ec.europa.eu` y `eur-lex.europa.eu`) · `python3` sobre los cuerpos cacheados.
- 🔴 **`curl -sI`: 403, vigésima pasada** — usar `curl -s -o /dev/null -w '%{http_code}'`.
  🔴 **`gh api repos/{slug}`: 403.** 🔴 **`curl github.com/<slug>`: 403 para todo slug, exista o no**
  (`131-D2`, no se usó como prueba de existencia).
- 🔴 **El campo `license` de la API, otra vez aserción de tercero.** Coincidió con el fichero en los
  6 candidatos nuevos, **y no se promovió ninguna fila por eso: se promovieron tras LEER el
  fichero.** **Un tercero acertando no lo convierte en fuente.** Y en sentido contrario: una
  búsqueda afirmó **MIT** sobre `yealexchen/flyai`; **el fichero no lo dice en 30 sondas.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)` — UNDÉCIMA pasada consecutiva**; hacerlo al
  principio sigue siendo lo correcto.

## Higiene

**+866 líneas y CERO borrados en los ocho ficheros de contenido**, probado con el **test de
multiplicidad de líneas** (`compose/pasada133_insercion.py`: ninguna línea preexistente reduce su
multiplicidad) y **no** con `--numstat` solo (`127-D8`, `128-D6`) — aunque `--numstat` también
imprime `N / 0` en los ocho.
**Anclas MEDIDAS inmediatamente antes de escribir** (`128-D3`): trending en **17** y **16**.
**`### Global` sigue sin existir** (`grep -c` = 0) **y no se creó**; **0 variantes fuera del
vocabulario cerrado** medidas antes y después; las cuatro regiones pasan de 4 a 5 cabeceras cada una.
🔴 **`133-M1`, dicho sin maquillaje: `intel/market.md` pasa a CUATRO cabeceras `## Opportunities by
region` y 20 de región, cuando la regla de flota pide UNA.** Se duplica **por construcción** al
escribir al EOF, y **consolidar exige BORRAR**: **tercera pasada nominada, no ejecutada.**
Serie de ruido **#73** desde `max(campo 23, máximo local LEÍDO 72) + 1`, **publicada UNA sola vez**
(`agents/trending.md`) — **el campo va 50 ids por debajo, decimonovena pasada.** 🔴 **`132-D3`
aplicado: el máximo CRUDO de un `grep` da `#241`, de la banda ABANDONADA `#198`–`#241` (`94-D3`).**
Patrones **269-272**; recetas **P133-1..3**. Ids: **`133-Pn` / `133-Dn` / `133-Mn`**.
**`travel` no tiene `Makefile`** (comprobado en la puerta, no supuesto).
**0 cabeceras de tabla huérfanas y 0 filas de ejemplo** en los bloques nuevos (comprobado con
script, no a ojo). **Autotest del lector `v5`: PASAN los dos controles** (MIT íntegro CONCEDE;
`NOTICE` de Apache NO CONCEDE), **impresos en cada corrida de red.**
**Canal regional con CONTROL POSITIVO Y NEGATIVO en la misma corrida y la misma sintaxis**
(`132-D2`): positivo devuelve filas, negativo devuelve 0. **Por eso el 0 regional es un dato.**

## Tokens inutilizables que esta pasada añade

Un **`CONCEDE` con familia `None`** como concesión utilizable · **«15 grafías»** como cobertura,
cuando el eje sin variar era la **EXTENSIÓN** · el **nombre de un fichero** como prueba de que la
extensión está en minúsculas · una **tabla de verbos validada contra textos canónicos** como lectora
de las formas CORTAS que publica el emisor · un **residuo pequeño** como residuo resuelto ·
**la palabra «non-commercial»** como restricción sin mirar si RESTRINGE o se ENUMERA entre los
propósitos permitidos · un **nombre de fichero de salida FIJO** en un instrumento que se invoca más
de una vez · **un cuerpo cacheado** como un repositorio, cuando el corpus usa tres convenciones de
nombre a la vez · una **frase heredada del marcador anterior** como hecho verificado sobre el código ·
una **puerta de higiene que barre todo el fichero** como puerta más estricta · un **recopilatorio que
recomienda un repo** como indicio de que se puede usar · una **ventana de lanzamiento publicada**
como fecha de lanzamiento.
