
## Añadido 2026-12-30 (pasada 126) — 🥇🥇🥇 El arreglo que esta KB se ordenó a sí misma fabricaba una licencia, y el barrido que se ordenó a sí misma refutó su propio patrón

> **Serie de ruido #66.** Nominaciones 1 y 2 de la 125, **ejecutadas las dos**; nominaciones 3, 4,
> 5 y 7, **declaradas no medidas en el sobre y no simuladas**.
> Instrumentos: `compose/pasada126_transcripciones.py`, `compose/pasada126_mismo_objeto.py`,
> `compose/pasada126_cuerpos.sh`, `compose/pasada126_caja.sh`.
> Sobre: `compose/predictions_pasada126.md`, **commiteado antes de la primera búsqueda** (`2d0a0e5`).

### 🥇🥇🥇 1. `126-P3` ganó su bar Y la mitad de lo que contó no es una concesión

La nominación 2 dictó la regla: *«título nombra familia y tamaño ≥ 400 B ⇒ CONCEDE, sea cual sea el
nombre»*. Aplicada a los **5** ficheros que la 125 rechazó por la grafía de la ruta
(`126-M2` fijó el denominador en 5, no en 36 ni en 7), hizo conceder **2** ⇒ **ACIERTO** sobre un
bar de ≥ 2 que yo había predicho **REFUTADA**.

🔴 **Y uno de los dos es falso.** `ZUGFeRD/mustangproject/NOTICE` (2.425 B) encabeza
*«Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except
in compliance with the License»*: **es el boilerplate del apéndice de Apache, que REMITE a la
licencia y no la otorga.** El único acierto real es
`TaskarCenterAtUW/workspaces-backend/LICENSE.template` — **MIT íntegra, 1.074 B**, justo lo que
`125-D1` ya había publicado en tres ficheros.
⇒ **1 de 5, que es exactamente lo que predije EN PROSA mientras el bar decía lo contrario.**

🔑 **El filo, y es `Patrón 243`:** `GIScience/openrouteservice/NOTICE.md` (1.590 B) dice
*«The source code of OpenRouteService is licensed under the [Apache license, Version 2.0]»* y **no
pasó SÓLO porque escribe `license` en minúscula** y `familia()` compara con `*"Apache License"*`.
**Con el matcher insensible a caja —el mismo arreglo que `122-D4` aplicó a las GRAFÍAS— la regla
habría publicado `Apache-2.0` sobre un repositorio que esta KB publica como `LGPL-3.0`**
(`repos/foundations.md:742`), **en la dirección PERMISIVA**. Control: `compose/pasada126_caja.sh`.
**Dos defectos míos en direcciones contrarias se cancelaron y el veredicto salió bien por
accidente — idéntica mecánica a `125-D2`, dos pasadas seguidas.**

### 🥇🥇 2. Tres canales, tres licencias, y la verdadera es la intermedia

| Canal | `GIScience/openrouteservice` | Dirección del error |
|---|---|---|
| `gh api search/repositories` (hoy) | `GPL-3.0` | 🔴 **RESTRICTIVA** |
| `NOTICE.md` | `Apache-2.0` | 🔴 **PERMISIVA** |
| `LICENSE` + `LICENSE.LESSER` | ✅ **`LGPL-3.0`** | — |

**Las dos lecturas automáticas fallan en direcciones OPUESTAS sobre el mismo repositorio.** Para un
estudio el error permisivo es el peor: **no produce síntoma.**
**Y la API acierta 3 de 5 en el estrato** — incluido `workspaces-backend`, **donde la API lee el
`LICENSE.template` que el clasificador de esta KB descartó.** 🔑 **Segunda pasada consecutiva en
que, en alguna fila, la API es mejor instrumento que el mío.**

### 🥇🥇🥇 3. `Patrón 240` no era una clase: era un caso. 429 instrumentos, 0 hermanos

La nominación 1 ordenó barrer *«cuántas transcripciones a mano más hay»*. Censo (`126-M1`):

| magnitud | n |
|---|---|
| instrumentos `.py`/`.sh` barridos | **429** |
| bloques con verbo de reclamo | **415** |
| que citan otro fichero | **174** |
| que declaran una cardinalidad | **39** |
| comparables tras la regla de mismo objeto | **12** |
| **desajustes REALES tras leerlos a mano** | ✅ **1** (el ya conocido) |

**`126-P1` REFUTADA** (12 comparables contra un bar de ≤ 8) y **`126-P2` REFUTADA** (1 desajuste
real, 0 nuevos, contra un bar de ≥ 2). **Predije ACIERTO en las dos.**

🔴 **Y el camino hasta el 1 es el hallazgo (`Patrón 244`): 11, luego 6, luego 1.** El producto
cartesiano (comparar cada reclamo contra cada fichero que su bloque menciona) dio **11 de 12**; la
vinculación inequívoca dio **6 de 6 — un 100 % que se consiguió excluyendo el único `COINCIDE`**;
la lectura dio **1**. 🔑 **El filtro más estricto produjo el número más limpio y más falso, porque
lo que quitó fue la evidencia en contra.**

### 📉 4. Los dos canales de búsqueda, medidos

- **`126-P5` ACIERTO en 0** — **duodécima saturación regional consecutiva**. Las cuatro consultas
  regionales devolvieron prensa e inteligencia de mercado y **cero repositorios**.
- **`126-P6` REFUTADA** — las cuatro consultas globales devolvieron **10 slugs candidatos y los 10
  ya estaban en este corpus** (7–12 ficheros cada uno). **Cuarta pasada con el canal global
  agotado. Cero filas nuevas publicadas, y se dice en los tres ficheros de contenido en vez de
  rellenar.**

### 🔴 Defectos de esta pasada

- **`126-D1`** 🥇 **El detector de la nominación 1 contó los DÍGITOS DEL NOMBRE DEL FICHERO CITADO
  como una cardinalidad declarada.** Primera cuenta: **«175 de 175 bloques declaran un número»** —
  un 100 % que no era un hallazgo sino un fallo, porque `pasada125_…py` aporta un «125». **Un
  empate perfecto debería haberse leído como sospecha antes que como dato.**
- **`126-D2`** Quitados los nombres de fichero, seguían saliendo **172 de 174**: `# -*- coding:
  utf-8 -*-` aporta un «8», `pasada NNN` y `Obligacion NNN` aportan otros. **«Hay un número cerca
  de un verbo» no es «se declara una cardinalidad».** Sólo exigiendo **número + sustantivo plural
  inmediato** la población cayó a **39**. 🔑 **Dos correcciones de mi propio instrumento ANTES del
  primer número publicable, y las dos inflaban hacia el 100 %.**
- **`126-D3`** 🔴 **La regla de vinculación inequívoca excluyó el único `COINCIDE` del corpus**
  (`pasada125_cardinalidad.sh:1`, «30 slugs» contra `pasada124_estrato.json` = 30 ✅) y devolvió
  **6 de 6 = 100 %**. **Una regla que elimina la única evidencia exculpatoria y luego reporta un
  100 % de culpabilidad.** Se publica con las tres unidades a la vista.
- **`126-D4`** **El umbral de 400 B de la nominación admite por TAMAÑO el `COPYRIGHT` de Odoo**
  (**433 B**, aviso de titularidad). **Sólo el requisito de familia lo frenó.** Un umbral de
  tamaño elegido sin mirar la distribución queda a 33 bytes de admitir un aviso de copyright.
- **`126-D5`** 🔴 **REGRESIÓN DECLARADA EN EL SOBRE: esta pasada volvió a clonar con `--depth 1`.**
  La 125 rompió esa limitación con `--depth 50` y dejó escrito que *«la limitación no era del
  entorno: era del comando»*. **La 126 copió el comando de la instrucción del entorno sin leer la
  lección de la pasada anterior**, así que el ritmo de commits **no es verificable en este clon**.
  **Es `Patrón 240` en miniatura, cometido por mí en la pasada que lo refuta: actuar desde el
  último comando a mano y no desde lo que el módulo ya decía.**

### 🔧 Higiene de esta pasada

- **Convenciones RE-MEDIDAS EN CÓDIGO para `travel`, no heredadas de `retail`** (el marcador de la
  flota lo exige): español, **`pasada NN`**; cinco ficheros **al EOF**; los dos `trending.md`
  **PREPENDIDOS en las líneas 17 y 16, MEDIDAS** con `sed -n '1,20p' | cat -n`; `intel/market.md`
  con las **cuatro regiones verificadas una a una antes de insertar** (**562 / 4710 / 9848 /
  14470**, más `## Opportunities by region` en **560** y `## Posicionamiento Globant` en **19591**)
  — **las seis coincidieron: desfase 0, duodécima pasada consecutiva.**
  **`travel` no tiene `Makefile`: `make gate` aquí sería un control FABRICADO.**
- **Serie de ruido `#66`**, publicada desde `max(campo 23, máximo local leído 65) + 1`.
  **Décima vez en la flota que leer el campo solo habría re-emitido ids ya usados** (43 por debajo).
- **Patrones: el máximo escrito y el citado coincidían en 242** ⇒ esta pasada escribe **243, 244 y 245**.
- **Cero borrados en los ocho ficheros de contenido.**
- **Orden auditable por `git log`, no por mi palabra:** el sobre se commiteó **antes** de la primera
  búsqueda, en su propio commit.
- **Lo que esta pasada NO puede decir:** la **nominación 4** (`Patrón 234`, divergencia por rama)
  **no se intentó, TERCERA pasada, y no se simula** · la **nominación 3** (re-enumerar el corpus
  entero con una regla de pertenencia) **se tocó sólo en un estrato de 5** · la **nominación 5 de
  la 101**: **trigésima primera pasada sin medir, declarado y no prometido** · **el corpus de
  cuerpos de concesión sigue sin existir** — pero esta pasada **guarda por primera vez 5 cuerpos
  completos** en `compose/pasada126_cuerpos/`, que es el primer ladrillo.

**SCORECARD: 2 ACIERTO (`P3`, `P5`) · 4 REFUTADA (`P1`, `P2`, `P4`, `P6`).**
🔑 **De mis seis predicciones acerté TRES.** Y el reparto importa más que la cuenta: **`P1` y `P2`
las predije ACIERTO y salieron REFUTADAS, y son las que produjeron `Patrón 244` y `Patrón 245`;
`P3` la predije REFUTADA, salió ACIERTO, y al abrirla resultó que el bar se ganó por la razón
equivocada — de ahí `Patrón 243`.** 🔴 **Las tres predicciones que fallé son las tres que
enseñaron algo. Los dos aciertos (`P3` nominalmente, `P5` por duodécima vez) no enseñan nada: uno
estaba mal contado y el otro es un bar que ya no puede fallar.**

### 🥇 NOMINACIONES PARA LA PASADA 127

1. 🥇🥇🥇 **IMPLEMENTAR LA REGLA DEL VERBO DE OTORGAMIENTO Y RE-ENUMERAR.** `Patrón 243` dejó la
   regla enunciada y **sin implementar**: una concesión se reconoce por el **verbo que otorga**
   (*«Permission is hereby granted»*, el articulado GPL), **no por el título ni por el tamaño**.
   *Pregunta acotada y falsable: implementada en `lector_concesion_v2.py`, ¿cuántas de las 29 filas
   `CONCESION` de `pasada125_cardinalidad.tsv` DEJAN de conceder, y cuántas de las 5 rechazadas
   pasan?* **Séllese el bar tras contar la distribución de bytes y de verbos.** 🔴 **Controles
   obligatorios en la misma tabla: un MIT íntegro CONCEDE y un `NOTICE` de Apache NO CONCEDE.**
   **Red: sólo los cuerpos ya guardados en `compose/pasada126_cuerpos/` más los que falten.**
2. 🥇🥇🥇 **HACER `familia()` INSENSIBLE A CAJA Y MEDIR EL DAÑO QUE ESO DESTAPA.** `126-D3` /
   `Patrón 243`: hoy la caja de una letra es lo único que impide publicar `Apache-2.0` sobre un
   repositorio `LGPL-3.0`. *Pregunta: con `familia()` insensible a caja, ¿cuántas filas del corpus
   cambian de familia, y en cuántas el cambio va en dirección PERMISIVA?* 🔴 **La dirección del
   error importa más que la cuenta.**
3. 🥇🥇 **EL `NOTICE` DE TREK COMO OBLIGACIÓN, NO COMO LICENCIA.** `Receta P126-2` abrió esto:
   `liketrek/TREK` es AGPL-3.0 **y además** debe atribuir **geoBoundaries**. *Pregunta: ¿cuántas
   filas de este corpus tienen un `NOTICE` con obligaciones de ATRIBUCIÓN DE DATOS que ninguna
   celda de licencia recoge?* 🔑 **Esta KB tiene una lista de licencias de código y NO tiene la de
   atribuciones de datos. Son dos entregables de compliance y sólo se publica uno.**
4. 🥇 **BARRER `Patrón 234` (divergencia por rama) SOBRE LAS FILAS YA PUBLICADAS.** Nominación 3 de
   la 124, 4 de la 125 y 4 de la 126: **no intentada TRES pasadas seguidas, se re-nomina sin
   simular.** *¿En cuántas filas con licencia publicada existe el MISMO fichero en otra rama, y en
   cuántas de ésas el título DIFIERE?*
5. ⬜ **CERRAR LOS HUECOS REGULATORIOS REGIONALES CON CONSULTAS PAÍS POR PAÍS.** Tres pasadas
   declarando los mismos cuatro huecos (normas estatales de NA; enforcement en EMEA; APAC país por
   país; LATAM entero) **sin cambiar de consulta**. 🔴 **Repetir la consulta regional genérica una
   cuarta vez es el `126-P5` que ya no puede fallar: la saturación está medida doce veces y la
   respuesta es CAMBIAR LA PREGUNTA, no volver a hacerla.**
6. ✅ **CERRADO, NO RE-NOMINAR:** **nominación 1 de la 125** (barrer `Patrón 240`: **hecho — 429
   instrumentos, 1 desajuste real, 0 hermanos; salieron `Patrón 244` y `Patrón 245`**) ·
   **nominación 2** (arreglar `concede()`/`familia()`: **hecho — 2 de 5, y uno de los 2 es falso;
   salió `Patrón 243`**; **lo que queda es la regla del verbo, que es la nominación 1 de arriba, no
   una re-nominación de ésta**). **No re-nominar sin un fichero y un número de línea.**
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **trigésima
   segunda pasada sin medir.** Declarado, no prometido.
8. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — QUINCUAGÉSIMA CUARTA pasada.** Decenas de miles
   de filas bajo **ninguna concesión**. 🔑 **Y esta pasada le añade filo nuevo: acaba de publicar
   que un `NOTICE` que REMITE a una licencia no concede nada. Este repositorio no tiene ni el
   `NOTICE`.** **Bloqueo nombrado, decisión del dueño.**
