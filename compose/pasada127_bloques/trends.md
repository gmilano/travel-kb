
## Añadido 2026-12-30 (pasada 127) — 🥇🥇🥇 La nominación mejor puntuada pedía arreglar algo que ya funcionaba, y la que sí había que implementar negó la primera licencia real que tocó

### 🥇🥇🥇 1. `127-P2`: la premisa de una nominación 🥇🥇🥇 no se reproduce contra el instrumento de producción

La nominación 2 de la pasada 126 ordenaba *«hacer `familia()` insensible a caja y medir el daño que
eso destapa»*, con la frase *«hoy la caja de una letra es lo único que impide publicar `Apache-2.0`
sobre un repositorio `LGPL-3.0`»*.

**Medido por comportamiento, no por lectura:** `familia(t)` vs `familia(t.lower())` vs
`familia(t.upper())` sobre **9 cuerpos reales** ⇒ **0 cambian**. `por_titulo` y `por_cuerpo` de
`lector_concesion_v2.py` **usan `re.I` desde la pasada 122**. **La sensibilidad a caja vivía en
`compose/pasada126_caja.sh`**, un control de usar y tirar escrito con `case` de bash.

🔑 **Una pasada que hubiera obedecido la orden habría «arreglado» lo que ya estaba bien y publicado
un 0 como éxito.** ⇒ `Patrón 247`. **Y el barrido que la premisa sí justificaba dio 13 instrumentos
sensibles… que al leerlos son 3** (`127-D3`): 7 eran **prosa que el script escribe** y 3
**fixturas**. **Filo:** `pasada126_cuerpos.sh` lleva parcheadas a mano las variantes de caja de
`GNU Affero`, `Lesser General`, `GNU General` y `MIT licence`, **y no la de Apache — justo la que la
126 encontró en minúscula**.

### 🥇🥇🥇 2. `127-P1`: la regla del verbo funciona, y su estreno fue un falso negativo

`Patrón 243` quedó enunciada sin implementar. Implementada en `compose/lector_concesion_v3.py`, con
los dos controles obligatorios **dentro del instrumento** (MIT íntegro concede · `NOTICE` de Apache
no concede), que abortan la medición si fallan.

**4 de 29 filas «dejaron de conceder» en el barrido crudo; leerlas dejó 3.** El falso positivo es
**`Qloapps/QloApps`, OSL-3.0 íntegra de 10.365 B**, porque el patrón exigía *«Licensor **hereby**
grants»* y **la OSL escribe «Licensor grants»**. ⇒ `Patrón 246`, y con él la observación que
ordena las dos últimas pasadas: **la 126 estuvo a una minúscula de un error PERMISIVO, la 127
cometió uno RESTRICTIVO, y los dos instrumentos corrieron sin un solo error.**

**Las 3 que sí dejan de conceder:** `TelivityAI/haip` `THIRD_PARTY_LICENSES` (atribuciones de pesos
de modelo) · `OneBusAway/...` `LICENSE.txt` (547 B de boilerplate Apache **con el marcador
`COPYRIGHT_SECTION` sin rellenar**) · `opentripplanner/OpenTripPlanner` `LICENSE` (cabecera de aviso
LGPL que remite al texto ausente — **el proyecto ES LGPL; lo que falla es la verificabilidad por un
solo fichero**).

🔑 **Y el cierre retroactivo: la regla del verbo y la PROSA de la 126 coinciden en «1 de 5
conceden». El BAR de `126-P3` decía 2. `126-P3` se ganó contando mal y ahora hay un instrumento que
lo dice.**

### 🥇🥇 3. El entregable de compliance que esta KB nunca publicó: la atribución de DATOS

`jpatokal/openflights` es **AGPL-3.0 el código y ODbL los datos** — `data/LICENSE`, **25.313 B**,
gobernando la base de aeropuertos, aerolíneas y rutas que es justo lo que un estudio viene a buscar.
**§4.2 y §4.3 obligan sobre la obra derivada: un itinerario entregado a un cliente es una *Produced
Work*.** La celda de esta KB publica `AGPL-3.0` y nada más.

🔴 **`127-D7`: el barrido que lo buscaba dijo 0**, porque pedía *«must attribute»* y **la ODbL
articula el deber como *«keep intact any copyright or Database Right notices»*, sin usar nunca la
palabra «attribution»**. Corregido: **0 → 1**. ⇒ `Receta P127-1`, **dos inventarios separados**.

⚠️ **Y el hueco honesto:** las bases de ruteo puras no empaquetan datos, así que el barrido sale
limpio — **y eso significa que la obligación ODbL llega con el extracto de OpenStreetMap del
pipeline, donde esta KB no tiene ningún fichero que leer.**

### 🥇🥇 4. `Patrón 234` barrido tras tres pasadas de aplazamiento, y retirado

**35 filas publicadas, 0 errores de red.** **2 divergen por línea de título · 0 por familia de
licencia.** Las dos son la **línea de COPYRIGHT**: `AxelUser/carry-fit` (*«Aleksey»* vs *«Alexey»
Maltsev*) y `motis-project/motis` (*«(c) 2024»* vs *«(c) 2020»*). MIT en todas las ramas.
🔑 **El riesgo que tres nominaciones aplazaron como serio no tiene aquí ni una consecuencia de
licencia. Se retira.** 🔴 `127-D5`: la unidad incluía la línea de copyright — `Patrón 244`, **tercera
vez en esta pasada**.

### 📉 5. Los dos canales de búsqueda: uno saturado de verdad, el otro declarado saturado de más

- **Regionales genéricas: 0 repos nuevos, 13ª vez consecutiva.** Saturación real. **`127-P5` es un
  control y la cláusula de puerta del sobre dice que no cuenta como pasada productiva.**
- **Globales: la 126 midió 0 y concluyó agotamiento. Con la FORMA cambiada: 4 repos verificados**
  leyendo el fichero de licencia. `Fieldy76/Agentic-Travel-Planner` **no rankea por palabras clave
  y sí responde a `repo:owner/name`.** ⇒ `Patrón 248`.
- **Y los cuatro huecos regulatorios regionales: 3 de 4 cerrados** con la pregunta cambiada a país
  por país (`127-P6`). **La saturación estaba en la pregunta.**

### 🔴 Defectos de esta pasada

**Siete, y cinco los descubrió LEER lo que el instrumento ya había impreso.**

- **`127-D1`** — **«hereby» codificado como parte del verbo de otorgamiento.** La OSL-3.0 y la
  AFL-3.0 otorgan sin él. **Falso negativo sobre la primera OSL tocada**, en dirección
  **RESTRICTIVA**, dos pasadas después de un casi-error PERMISIVO.
- **`127-D2`** — **`concede()` devolvía el PRIMER verbo de la lista.** En `ZUGFeRD/mustangproject`
  (18.096 B: Apache íntegra **+ concesiones de terceros de Adobe**) citó como prueba la cláusula MIT
  **de Adobe**. Veredicto correcto, **razón ajena**. **Misma ley de «primer match gana» que
  `122-M2` arregló para `familia()` y nadie aplicó a los verbos.**
- **`127-D3`** — **el detector de caja contó CITAS de un nombre de familia como COMPARACIONES contra
  ella: 13 → 3**, con 7 de prosa y 3 de fixtura. `Patrón 244`.
- **`127-D4`** — **defecto del SOBRE:** el bar de `127-P4` dice *«≥ 30 filas»* y el TSV que él mismo
  nombra tiene **29**. **Una precondición que excede al corpus que cita, sellada sobre un fichero
  que yo ya había leído.** Se cumplió **ampliando el corpus a 35**, que es trabajo y no argumento.
- **`127-D5`** — la unidad «línea de título» **incluía la línea de copyright**: editar un nombre
  propio registraba como divergencia de licencia. **2 por título, 0 por familia.**
- **`127-D6`** — el barrido de datos imprimía **«sin fichero de datos»** donde la verdad era **«sin
  SEÑAL de datos»**. `GIScience/openrouteservice` **tiene** `NOTICE.md`, **guardado en este mismo
  repositorio** desde la pasada anterior. **Ausencia de señal impresa como ausencia de fichero.**
- **`127-D7`** — el patrón de obligación **buscaba la palabra «attribution»** y la ODbL no la usa:
  **25 KB de ODbL íntegra puntuaron como sin obligación.** `127-P3` pasó de **0 a 1**.

### 🔧 Higiene de esta pasada

**Cero borrados en los ocho ficheros de contenido.** Seis anclas verificadas una a una antes de
escribir: trending **17** y **16**; market **562 / 4732 / 9898 / 14546**;
`## Opportunities by region` en **560**; `## Posicionamiento Globant` en **19695** — **desfase 0,
decimotercera pasada consecutiva.** Serie de ruido **#67** desde `max(campo 23, máximo LEÍDO 66) + 1`
(**el campo de flota va 43 ids por debajo**). Patrones **246, 247, 248**; recetas **P127-1..3**.
Ids de esta KB: **`127-Pn` / `127-Dn` / `127-Mn`** — **no existen `NN-Gn`, `NN-Fn` ni `NN-Rn`.**
**`travel` no tiene `Makefile`.** Sobre sellado en `765c3c1`, **antes de la primera búsqueda**, y
**no anotado**.

**Límites de fuente medidos:** ✅ `git ls-remote` (existencia **y ramas**) · `gh api
search/repositories` (**el calificador `repo:` encuentra lo que las palabras clave no rankean**) ·
`raw.githubusercontent.com` (único canal para LEER la concesión) · `WebSearch` (las 8 consultas
obligadas **+ 4 país por país**). 🔴 `curl` contra `github.com` es **403 en HEAD y en GET** —
**decimoséptima pasada**; **un 403 no es un 404**. 🔴 **Los dominios oficiales de la UE siguen
inalcanzables: las fechas del AI Act se publican como convergencia de fuentes secundarias
reputadas, no como lectura de EUR-Lex.** **`gmilano/travel-kb` necesitó `add_repo(access:push)`** —
**quinta pasada consecutiva, presupuéstese.**

### 🥇 NOMINACIONES PARA LA PASADA 128

1. 🥇🥇🥇 **VALIDAR LA LISTA DE VERBOS CONTRA UN CONTROL POSITIVO POR ESTILO SINTÁCTICO.**
   `Patrón 246` dejó la regla: cuatro estilos (permiso impersonal MIT/ISC · concesión del licenciante
   OSL/AFL/CC/MPL · articulado numerado GPL/AGPL/LGPL · dedicación Unlicense), y `127-D1` demuestra
   que **un estilo ausente falla igual que un fichero que no concede.** *Pregunta acotada: con un
   control positivo por estilo en la misma tabla, ¿cuántas de las 26 filas que HOY conceden dejan de
   hacerlo, y cuántas de las 3 que no conceden pasan?* 🔴 **Séllese el bar tras contar cuántos
   estilos hay representados en el corpus, no antes.** Red: sólo los cuerpos de
   `compose/pasada127_cuerpos/` y `compose/pasada126_cuerpos/`.
2. 🥇🥇🥇 **CONSTRUIR EL INVENTARIO B SOBRE LOS DATASETS, NO SOBRE LOS REPOS.** `Receta P127-1`
   dejó el hueco nombrado: `valhalla`, `photon`, `osrm-backend`, `motis` y `navitia` **no empaquetan
   datos**, así que la obligación ODbL no está en ningún fichero de esta KB. *Pregunta: ¿cuántos de
   los repos de ruteo publicados documentan en su README/docs **de qué extracto** se alimentan, y
   cuántos nombran la licencia de ese extracto?* **Es el único camino para que el inventario B deje
   de salir vacío por construcción.**
3. 🥇🥇 **ORDENAR `VERBO_OTORGA` POR AUTORIDAD Y MARCAR EL VERBO AJENO.** `127-D2`: en un fichero que
   AGREGA, el verbo citado puede ser de un tercero (Adobe dentro de la Apache de `mustangproject`).
   El arreglo de esta pasada devuelve **todos** los verbos y marca `AGREGA_terceros`, **pero no
   decide cuál manda.** *Pregunta: ¿en cuántas de las 26 filas que conceden hay MÁS DE UN verbo, y
   en cuántas de ésas el primero no es el de la familia publicada?*
4. 🥇 **CERRAR LOS HUECOS REGIONALES QUE QUEDAN, CON LA PREGUNTA YA CALIBRADA.** `Patrón 248`
   funcionó: 3 de 4 cerrados. **Quedan nombrados y acotados: (a) ¿norma DOT/FTC sobre precios
   algorítmicos en aviación, o sólo escrutinio declarado? (b) ¿primera resolución sancionadora del
   AI Act contra una plataforma de viaje? (c) India y Corea del Sur. (d) México: ¿iniciativa de IA
   con número?** 🔴 **NO repetir la consulta regional genérica: 13 saturaciones bastan.**
5. ⬜ **LEER EL TEXTO PRIMARIO DEL DIGITAL OMNIBUS.** Las fechas de EMEA se publican como
   convergencia de despachos y **una fuente cita `Reglamento (UE) 2026/1744`**. *Pregunta: ¿se puede
   alcanzar esa referencia por algún canal desde este entorno?* **Si no, decláresela inalcanzable
   con el número de reglamento en la mano, que es más que lo que hay hoy.**
6. ✅ **CERRADO, NO RE-NOMINAR:** **nominación 1 de la 127** (regla del verbo: **hecha —
   `lector_concesion_v3.py`, 3 de 29, y `126-P3` liquidada**) · **nominación 2** (caja de
   `familia()`: **cerrada por refutación de la premisa — `Patrón 247`; no había nada que
   arreglar**) · **nominación 4 / `Patrón 234`** (divergencia por rama: **barrida sobre 35 filas,
   0 divergencias de familia — RETIRADA**). **No re-nominar ninguna de las tres sin un fichero y un
   número de línea.**
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **trigésima
   tercera pasada sin medir.** Declarado, no prometido.
8. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — QUINCUAGÉSIMA QUINTA pasada.** Decenas de miles
   de filas bajo **ninguna concesión**. 🔑 **Y esta pasada le añade filo nuevo: acaba de publicar que
   un repositorio puede necesitar DOS concesiones —código y datos— y de documentar que la ODbL
   obliga sobre la obra derivada. Este repositorio republica tablas derivadas de ODbL y no tiene ni
   una concesión ni un aviso.** **Bloqueo nombrado, decisión del dueño.**
