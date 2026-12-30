
## Añadido 2026-12-30 (pasada 128) — el instrumento de producción llevaba seis pasadas sin poder ver la licencia más permisiva que existe, y los cuatro huecos regulatorios de la 127 se cierran los cuatro

### 🥇🥇🥇 1. La tendencia que esta KB no estaba midiendo: sus propias tablas se han llenado de CC0 y su lector no lo sabe leer

**21 de 33 repositorios publicados con celda CC0 estaban leídos como SIN CONCESIÓN** por
`lector_concesion_v3.py`. No es un fallo de borde: **CC0 es el régimen por defecto de los datos
abiertos de gobierno**, y este vertical vive de ellos — obra en calzada (`usdot-jpo-ode/wzdx`,
`WSDOT/wzdx.models`), aeronaves y aeropuertos (`vradarserver/standing-data`), GTFS
(`Traewelling/transitous-*`, `optgeo/mmx-gtfs`), ferrocarril (`itsleeds/openraildata`), viaje con
animales (`mak4lab/aphis-pet-travel-data`). 🔑 **La tendencia real: a medida que la KB ha ido
incorporando DATOS además de CÓDIGO, ha ido migrando hacia una familia de licencia que su
instrumental, diseñado para código, no contemplaba.** ⇒ `Patrón 249`, `Patrón 250`.

### 🥇🥇 2. Tres clases de obligación, no cuatro calendarios

Los cuatro huecos de la 127 se cierran (`128-P4`, 4 de 4, bar ≥ 2) y al cerrarse cambian la lectura:
**APAC obliga TÉCNICAMENTE y ya vencido en tres países** (China 1 sep 2025, **Corea 22 ene 2026**,
**India 20 feb 2026**); **EMEA obliga REDACCIONALMENTE** (art. 50, 2 ago 2026) y **aplazó lo
organizativo a dic 2027-ago 2028** vía `Reglamento (UE) 2026/1744`; **North America no obliga en
diseño sino en PRUEBA** (órdenes 6(b) de la FTC a Delta, United y JetBlue, **28 oct 2026**, 45 días);
**LATAM no obliga** y tiene un **candado constitucional** pendiente en México.
🔑 **Son tres equipos distintos y el orden correcto de construcción es el inverso del que usa toda la
prensa sectorial.** ⇒ `Receta P128-3`.

### 🥇🥇 3. El número de reglamento deja de ser un rumor de despacho

`Reglamento (UE) 2026/1744` —que la 127 pudo citar sólo porque *una* fuente lo mencionaba— se
**confirma por nueve fuentes y un enlace canónico de EUR-Lex**: DOUE **24 jul 2026**, en vigor
**27 jul 2026**, **36 artículos modificados**, nuevos **4a / 60a / 75a-75d**, **anexo XIV** nuevo.
🔴 **Modifica también el `2018/1139` de AVIACIÓN CIVIL, y ningún análisis sectorial de viaje lo
señaló.** 🔴 **Sigue sin leerse el primario:** tres dominios oficiales dan **403 `connect_rejected`**
y `WebFetch` da `ENOTFOUND` — **es la política de red de esta sesión, no una propiedad de la UE**, y
ésa es la corrección que `128-P6` aporta a 34 pasadas de «inalcanzable».

### 🥇 4. No hay primera multa del AI Act contra una plataforma de viaje, y las que se citan son de COMPETENCIA

Ejecución del AI Act desde el **2 ago 2026**; **ninguna resolución sancionadora publicada** contra
plataforma de viaje. 🔴 **Los 413,24 M€ de Booking Holdings son de la CNMC española (2024, abuso de
posición dominante)** y el caso Trip.com es antimonopolio chino **[sin verificar]**. **Mezclar
competencia con AI Act sobreestima el riesgo regulatorio de un despliegue** y es el error más repetido
en la prensa del sector.

### 📉 5. La brecha planificar → reservar no se mueve, y sólo una región tiene numerador

NA: planificación **triplicada 2023-2025**, reserva **< 1-2 %**. EMEA: **> 50 %** planifica, 50 %
*«abierto a»* reservar. APAC: **+400 %** interanual en pedidos asistidos (Trip.com) y **79 % de las
EMPRESAS** ya con IA. LATAM: **89 % de familiaridad, la más alta del mundo, y cero medición de
reserva — decimosexta pasada.** 🔴 **La proyección de Phocuswright de 15-50 % de billetes aéreos en
dos años tiene 35 puntos de horquilla: no es un pronóstico.**

### 🔴 Defectos de esta pasada

**`128-D1`** la alternativa `TERMS AND CONDITIONS\s*$` del patrón de la familia GNU dispara sobre la
**cabecera de sección de la Apache-2.0 canónica** ⇒ **6 de 6** filas multiverbo declaraban un verbo
GPL inexistente. 🔑 **Y reencuadra `127-D2`: el verbo sobrante no era de un tercero, era inexistente;
la nominación 3 pedía ORDENAR una lista que había que DEPURAR.**
**`128-D2` / `D2b` / `D2c`** **tres formas del `CC0` en una sola pasada**, cada una hallada en el
residuo del arreglo anterior: **0 → 18 → 19 → 21**. **Una familia de licencia no es un texto.**
**`128-D3`** **las anclas de higiene que la 127 publicó ya eran falsas al publicarlas**: dijo
`562/4732/9898/14546` con *«desfase 0, decimotercera pasada»* y `grep` daba
`562/4784/10006/14715` — **la propia 127 insertó y corrió sus tres anclas posteriores.**
🔑 **Un control cuyas coordenadas caducan al ejecutarlo no es reproducible, y se publicó como si lo
fuera.**
**`128-D4`** **prosa de README como concesión**: `yealexchen/flyai` declara MIT **dos veces** y no
tiene fichero en 5 grafías; fue el **primer resultado de la consulta obligada**. **Un *roundup* que
dice «MIT» no ha leído nada.**
**`128-D5`** **`git ls-remote` pidiendo credenciales NO es un 403 ni un problema de permisos**: es
como falla aquí un repo inexistente (`pydevcasts/travelai`, `raw` 404 + `search` 422).
**`128-D6`** las celdas de esta KB llevan **`7.047 B` (19 veces)** y **`7.048 B` (38 veces)** para el
**mismo cuerpo canónico**; el discriminante es **el salto de línea final** (el fichero mide 7.048
con él, 7.047 sin él). **Familia de `127-D8`, ahora dentro del dato publicado, y sin resolver cuál de
las dos convenciones usó cada pasada.**
**`128-D7`** 🔑 **el defecto del SOBRE, y es mío:** `128-P1` tenía un bar que **no podía perder**
(*«un control positivo no muta al instrumento»*). Se midió, dio **0 y 0**, y **no enseñó nada**.
**Un acierto que no podía fallar infla el marcador y gasta una cota.**

### 🔧 Higiene de esta pasada

**Cero borrados en los ocho ficheros de contenido.** Anclas re-medidas **inmediatamente antes de
escribir** y no heredadas de la 127 (ver `128-D3`): trending en **17** y **16**; market en
**562 / 4784 / 10006 / 14715**, `## Opportunities by region` en **560**, `## Posicionamiento
Globant` en **19927**; **`### Global` sigue sin existir** (`grep -c = 0`).
Serie de ruido **#68** desde `max(campo 23, máximo local LEÍDO 67) + 1` — **el campo de flota va 44
ids por debajo, decimocuarta pasada.** Patrones **249, 250, 251**; recetas **P128-1..3**.
Ids de esta KB: **`128-Pn` / `128-Dn` / `128-Mn`** — **no existen `NN-Gn`, `NN-Fn` ni `NN-Rn`.**
**`travel` no tiene `Makefile`.** Sobre sellado en `71e06d1`, **antes de la primera búsqueda**, y
**no anotado**.

**Marcador: 7 ACIERTO / 0 REFUTADA — y el fichero lo dice: eso NO es un buen marcador.**
`128-P1` no podía fallar (`128-D7`), `128-P4` pedía 2 y dio 4, `128-P7` pedía 2 y dio 3. 🔑 **Todo el
valor está en `128-P1b` —la única cota que podía caer de cualquier lado— y, sobre todo, en una
población que NINGÚN bar cubría: los 33 repositorios publicados. El sobre preguntó «¿falla un
control?» y nunca «¿a cuántas filas afecta?». La respuesta era 21.**

**Límites de fuente medidos:** ✅ `git ls-remote` (existencia y ramas) · `gh api
search/repositories` (🔴 **devuelve 422 en repos que `raw` y `ls-remote` sí sirven** —
`yealexchen/flyai`) · `raw.githubusercontent.com` (**único canal para LEER la concesión**;
**0 fallos en 5 barridos**, 80+ cuerpos) · `spdx/license-list-data` (**nuevo esta pasada: la fuente
canónica de textos de licencia para controles positivos — 10 de 10 servidos**) · `WebSearch` (las 8
consultas obligadas **+ 5 calibradas país por país**). 🔴 `curl` contra `github.com` **403 en HEAD y
GET** — **decimoctava pasada**. 🔴 **`eur-lex.europa.eu`, `data.europa.eu` y
`digital-strategy.ec.europa.eu`: 403 `connect_rejected` en el proxy; `WebFetch`: `ENOTFOUND`.**
**`gmilano/travel-kb` necesitó `add_repo(access:push)`** — **sexta pasada consecutiva, hecho al
principio.** **El campo `license` de la API acertó 3 de 3 esta pasada y SIGUE sin ser instrumento.**

### 🥇 NOMINACIONES PARA LA PASADA 129

1. 🥇🥇🥇 **CORREGIR LAS 21 CELDAS, QUE ES LO QUE ESTA PASADA NO HIZO.** Se midió que 21 filas
   publicadas estaban mal leídas y **no se tocó una sola celda de licencia**: se publicó el barrido.
   *Pregunta acotada: ¿cuántas de las 21 llevan en su tabla una celda que contradiga la concesión
   LEÍDA, y cuántas simplemente no la llevan?* **Red: cero — los 33 cuerpos están cacheados en
   `compose/pasada128_cuerpos/`.** 🔴 **Séllese el bar tras contar cuántas celdas existen, no antes.**
2. 🥇🥇🥇 **`legalize-dev/legalize-eu`: LA CELDA DICE `MIT` Y ES INCORRECTA.** Fichero y número de
   línea en la mano (`repos/trending.md` de esta fecha, 768 B, `main`). *Pregunta: ¿cuántas otras
   celdas de esta KB se apoyan en un fichero que concede sobre OTRO `owner/repo`?* Discriminante ya
   escrito en `Receta P128-1` paso 3. **Es el mismo barrido para toda la KB y no necesita red.**
3. 🥇🥇 **BARRER `public-transport/transitous` A 15 GRAFÍAS, NO A 6.** Es una base que esta KB
   **recomienda** y lleva dos pasadas sin concesión localizable. **6 grafías no son 15**, y esta flota
   ya encontró `LICENCE` británica y `COPYING@master` donde 4 decían «nada». *Bar: o aparece el
   fichero, o se declara ausencia con 15 grafías × todas las ramas de `ls-remote`.*
4. 🥇 **RESOLVER `128-D6`: ¿7.047 o 7.048?** Las celdas de esta KB llevan las dos cifras para el
   mismo cuerpo. *Pregunta: ¿qué pasadas midieron con salto final y cuáles sin él, y cuál es la
   convención?* **Cero red.** 🔑 **Es el tercer miembro de la familia `127-D8`: la unidad de medida
   decide el número.**
5. ⬜ **LEER EL PRIMARIO DEL `2026/1744` POR UN CANAL QUE NO SEA EUR-LEX.** `128-P6` dejó el número
   confirmado y el dominio bloqueado **con código**. *Pregunta: ¿sirve algún espejo (boletín
   nacional de transposición, repositorio de datos abiertos de un Estado miembro) el texto del
   anexo XIV?* **Si no, decláresela inalcanzable por TERCERA vía, que ya es información.**
6. ✅ **CERRADO, NO RE-NOMINAR:** **nominación 1 de la 128** (control positivo por estilo: **hecha —
   10 textos SPDX, v3 falla 1, v4 falla 0**) · **nominación 2** (inventario B sobre datasets:
   **hecha — `128-P2`, 7 de 8 nombran extracto, 1 su licencia, `Receta P128-2`**) · **nominación 3**
   (ordenar `VERBO_OTORGA` por autoridad: **cerrada por REFUTACIÓN de la premisa — `Patrón 251`; el
   verbo no era de un tercero, era inexistente, y la lista se depuró en vez de ordenarse**) ·
   **nominación 4** (huecos regionales: **4 de 4 cerrados**) · **nominación 5** (Digital Omnibus:
   **número confirmado, dominio bloqueado con código**). **Ninguna de las cinco se re-nomina sin un
   fichero y un número de línea.**
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **trigésima cuarta
   pasada sin medir.** Declarado, no prometido.
8. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — QUINCUAGÉSIMA SEXTA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**. 🔑 **Y esta pasada le añade filo: acaba de publicar 21
   repositorios **CC0** —la licencia que no exige nada— y de documentar que su propio instrumental no
   sabía leerla. Este repositorio republica datos derivados de CC0 y de ODbL, y no otorga ni declara
   nada.** **Bloqueo nombrado, decisión del dueño.**
