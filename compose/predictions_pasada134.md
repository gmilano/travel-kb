# Sobre sellado — pasada 134 (`travel`)

**Sellado ANTES de la primera búsqueda y de la primera lectura de un cuerpo de esta pasada.**
Este fichero **no se anota nunca**: el marcador va en
`compose/predictions_pasada134_scored.md`, en su propio commit, y la comprobación es
`git diff <este commit> -- compose/predictions_pasada134.md` = vacío.

Ids de esta pasada: **`134-Pn`** (cotas) · **`134-Dn`** (defectos) · **`134-Mn`** (higiene/medidas).

**Serie de ruido de esta pasada: `#74`**, publicada desde
`max(campo de flota 23, máximo local LEÍDO 73) + 1`. 🔴 **El campo `travel` de `rotation.json`
dice 23 y el máximo local realmente publicado es 73: el campo va 50 ids por debajo, vigésima
pasada consecutiva.** Leer el campo solo habría re-emitido 50 ids ya usados.

**Estado de la rotación al abrir esta pasada, medido:** `rotation.json` de `globant-kb` dice
`next: 6` (`travel`), `last_industry: retail`, `last_updated: 2026-12-28`, **mientras que la
pasada 133 se publicó hoy a las 13:57 UTC**. ⇒ **La 133 actualizó la KB y NO avanzó la
rotación.** Esta pasada toma `travel` por lo que dice el fichero de rotación, no por lo que
dice el reloj, y **cierra la rotación en 7 (`technology`) al terminar.**

## Poblaciones enumeradas ANTES de sellar (denominadores, no resultados)

Contado con `python3` sobre los cinco directorios de cuerpos cacheados, **sin abrir un solo
cuerpo** (sólo nombres de fichero y recuentos de artefactos ya publicados por la 133):

- El corpus de cuerpos son **408 ficheros en 5 directorios** (`pasada126/127/128/132/133_cuerpos`),
  **396 nombres distintos**, **12 nombres presentes en más de un directorio**. El 396 coincide
  con el denominador que la 133 publicó.
- **16 cuerpos** salen hoy `CONCEDE` con **familia `None`** (`pasada133_concede_sin_nombre.json`,
  sobre 378). De esos, la 133 nombró **4 Creative Commons NO COMERCIALES**
  (`pasada133_nc_corregido.json`).
- **12 cuerpos = 8 repositorios distintos** traen el aviso corto de la FSF y el lector dice que
  **no conceden** (`pasada133_gpl_corto.json`, sobre 396).
- **99 cuerpos** están hoy clasificados `CONCESION` (`pasada133_membresia.json`, sobre 352
  miembros). Es el conjunto contra el que se mide **regresión**.
- **289 filas de tabla publicadas** llevan marcador de no-concesión y un slug de GitHub; citan
  **151 slugs distintos**; la 133 recuperó **51** de esos 151 y dejó **100 sin concesión
  localizable**.

## Las cotas

| Cota | Bar sellado | Red |
|---|---|---|
| **`134-P1`** | añadiendo a `TITULO` las familias **NonCommercial** (`CC-BY-NC-4.0`, `CC-BY-NC-SA-4.0`, `CC-BY-NC-ND-4.0`), `Attribution 3.0`, `MPL 1.1` y `MIT No Attribution`, los cuerpos **`CONCEDE` + familia `None`** caen **por debajo de 8** (hoy 16), **con los 4 NC nombrados**, los dos controles del autotest siguen pasando y hay **0 regresiones** (ningún cuerpo que hoy nombra familia cambia de familia) | CERO |
| **`134-P2`** | añadiendo a `VERBO_OTORGA` el aviso corto de la FSF (`is free software[:;,]? you can redistribute it and/or modify`), **los 8 repositorios** del aviso corto pasan a `CONCEDE` **sin una sola regresión sobre los 99** que hoy ya conceden | CERO |
| **`134-P3`** | de las **289 filas** publicadas con marcador de no-concesión, **≥ 30 celdas concretas, con fichero y número de línea**, dicen hoy algo que el fichero del repositorio contradice (slug entre los 51 recuperados). 🔴 **Contar, NO reescribir** (`128-P1`) | CERO |
| **`134-P4`** | barriendo la **extensión en MAYÚSCULAS** (`LICENSE.TXT`, `LICENCE.TXT`, `COPYING.TXT`, `LICENSE.MD`, `README.MD`) sobre una **muestra declarada de 30** de los 100 slugs sin concesión localizable, **≥ 1 recupera concesión leída del fichero**. 🔴 **Versión ACOTADA de la nominación 3: 30 slugs × 5 grafías × 2 ramas ≈ 300 peticiones, no las ~1.000 de la nominación entera. El coste se dice antes y la muestra se declara antes de pedirla.** | SÍ |
| **`134-P5`** | **regulación APAC POR PAÍS**: una norma de IA aplicable al sector viaje, **fechada y citada de fuente oficial**, para **≥ 2 de China / Singapur / Japón**, probando primero `allowed_domains` contra dominios oficiales | SÍ |
| **`134-P6`** | **≥ 2 repositorios de viaje NUEVOS** entran con la concesión **LEÍDA del fichero**, no del campo `license` de la API | SÍ |
| **`134-P7`** | **CONTROL, excluido del marcador:** el canal **REGIONAL** no aporta repositorios nuevos publicables (vigésima saturación). 🔴 **Obligatorio por `132-D2`: no se declara saturación sin un control POSITIVO al lado**, en la misma corrida y con la misma sintaxis | SÍ |

## Qué predigo, y por dónde espero fallar

**`134-P1` — predigo que SE CUMPLE, y temo que se cumpla DEMASIADO.** Añadir seis entradas a una
tabla de títulos es la operación más barata de esta KB, y los 4 NC están identificados por su
primera línea, así que nombrarlos es casi mecánico. 🔴 **El modo de fallo que más temo no es que
el residuo no baje: es que baje nombrando MAL.** `Attribution-NonCommercial-ShareAlike 4.0`
contiene literalmente `Attribution-ShareAlike 4.0` como subcadena, y la entrada
`CC-BY-SA-4.0` **ya existe y se evalúa en orden**: si pongo las NC detrás, un CC BY-NC-SA se
nombrará `CC-BY-SA-4.0` — **permisivo, comercial, exactamente la falsa tranquilidad que
`Patrón 269` existe para matar, y con el residuo bajando igual.** El orden de la tabla es el
riesgo, no el patrón. Lo mismo con `Attribution 3.0` contra `Attribution 4.0`.

**`134-P2` — predigo que SE CUMPLE en los 8 y que NO cierra la clase.** El aviso corto de la FSF
es un texto casi fijo, así que el verbo disparará. 🔴 **Pero predigo que `openimis` (3 de los 8,
el mismo fichero de 1.852 B) seguirá con familia `None` aunque pase a `CONCEDE`**, porque su
fichero no nombra ninguna familia GNU — y entonces el arreglo del verbo deja **otra entrada de
tabla pendiente, no resuelta**. Si eso pasa, el titular honesto no es «8 de 8» sino
«8 conceden y 3 siguen sin nombre».

**`134-P3` — es la cota que menos sé predecir y por eso está sellada.** 51 de 151 repositorios es
el 33,8 %, pero las 289 filas **no se reparten uniformemente**: un repositorio fundacional
aparece en muchas filas y uno de la cola en una. Si los 51 recuperados son los muy citados, el
recuento de filas podría pasar de 100; si son la cola, podría no llegar a 30 y la cota caería
con el porcentaje de repositorios intacto. 🔑 **Es el punto del sobre: el bar está puesto sobre
la unidad que ve el lector (la FILA) y no sobre la que es cómoda de medir (el REPOSITORIO).**

**`134-P4` — predigo que SE CUMPLE, con 1 ó 2, y que será caro por hallazgo.** `LICENSE.TXT`
recuperó a OSRM en la 133, así que la grafía existe en el mundo. 🔴 **Pero el bar es ≥ 1 sobre
30 slugs y lo pongo bajo a propósito: si pusiera ≥ 3 sobre una muestra de 30 estaría prediciendo
una tasa que la 133 no midió. Un bar honesto sobre una muestra pequeña es un bar bajo.**

**`134-P5` — predigo que SE CUMPLE en 2 de 3 y que Japón es el que falla.** `allowed_domains`
funcionó 4 de 4 en la 133 contra dominios oficiales. China (medidas de IA generativa) y
Singapur (IMDA) publican en inglés en dominios `.gov.sg` / `.gov.cn`. 🔴 **Japón publica mucho
en japonés y su marco es de 2026 pero blando (promoción, no obligación): espero encontrar el
documento y NO poder decir que es «aplicable al sector viaje» sin inferir, y la inferencia no
cuenta para esta cota.**

**`134-P6` — predigo que SE CUMPLE, con 2 ó 3, y menos que la 133.** La 133 sacó 5. Las consultas
globales llevan dos pasadas produciendo, pero cada pasada publica lo que encuentra y **el pozo
de repos de viaje con concesión permisiva y más de 1★ no es infinito**. Espero rendimiento
decreciente y lo digo antes de verlo.

**`134-P7` — predigo CONTROL, es decir 0 publicables, por vigésima vez.** Si esta vez el canal
regional SÍ devolviera un repositorio publicable, **eso sería el hallazgo de la pasada** y habría
que preguntarse qué cambió en el canal, no celebrar la fila.

## Lo que esta pasada NO va a hacer, dicho antes

- **No reescribe ninguna celda publicada.** `128-P1` manda contar antes de tocar y esta KB lleva
  133 pasadas con **cero borrados**. `134-P3` cuenta y nomina; no edita.
- **No consolida las 4 cabeceras `## Opportunities by region`** (nominación 5, tercera vez
  nominada): consolidar exige **borrar**, y eso es decisión del dueño, no de la pasada.
- **No declara la licencia propia de `gmilano/travel-kb`** (nominación 7, 62.ª pasada): bloqueo
  nombrado, decisión del dueño.
