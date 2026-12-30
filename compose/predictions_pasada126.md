# Sobre de predicciones — pasada 126 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a
`search/repositories`, ANTES del primer `git ls-remote` sobre un repositorio de TERCEROS y
ANTES del primer byte de `raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `add_repo(gmilano/travel-kb, access:push)`
**primero** (cuarta pasada consecutiva que se hace al principio, como la 123 pidió
presupuestar), luego `git clone --depth 1`. 🔴 **Y aquí esta pasada DESHACE una mejora de la
125, sin excusa:** la 125 rompió la limitación clonando con `--depth 50` y dejó escrito que
*«la limitación no era del entorno: era del comando»*. **Esta pasada volvió a `--depth 1` por
copiar el comando de la instrucción del entorno sin leer la lección de la pasada anterior**, así
que `git log` da **un solo commit** y el ritmo de commits **NO es verificable en este clon**.
🔑 **Se declara como regresión mía, no como limitación del entorno** — y es, en miniatura, el
mismo fallo que `Patrón 240` describe: **actuar desde el último comando a mano y no desde lo que
el módulo ya decía.**

**Cero búsquedas, cero `search/repositories`, cero `ls-remote` de terceros, cero `raw` antes de
esta línea. CERO RED ABSOLUTA**, salvo el propio `clone` de esta KB. Si el entorno resulta
bloqueado, las cotas de red se declararán **NO MEDIBLES**, no se reinterpretarán.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `sed -n`, `grep -n`, `awk`,
`wc`, `ls`) el `rotation.json` de la flota, las nominaciones para la 126 al final de
`intel/trends.md`, las cabeceras y colas de los ocho ficheros de contenido,
`compose/predictions_pasada125.md`, `compose/lector_concesion_v2.py`,
`compose/pasada125_cardinalidad.sh`, `compose/pasada125_cardinalidad.tsv` y
`compose/pasada125_sinconcesion.py`. Se escribió y corrió **un** instrumento propio con
`python3 -I`: `compose/pasada126_transcripciones.py`. **No abre un socket.**

🟢 **LA 126 COMPARTE FECHA CON LA 120–125: las siete son `2026-12-30`.** **Séptima** pasada
consecutiva con la misma fecha. **Quien lea estos ficheros por fecha leerá SIETE pasadas como
una; la unidad que discrimina es `pasada NN`, no la fecha.** El año se calcula
(`date -u +%Y` = **2026**), nunca se escribe a mano.

🔵 **CONVENCIONES RE-MEDIDAS EN CÓDIGO PARA `travel`, NO HEREDADAS DE `retail`** (el marcador de
la flota lo exige explícitamente): idioma **ESPAÑOL**; unidad **`pasada NN`**, cerrada en **125**;
cinco ficheros **APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); los dos `trending.md`
**PREPEND en la línea de la primera cabecera `## 2026-…`, MEDIDA con `sed -n '1,20p' | cat -n`:
hoy **17** en `agents/trending.md` y **16** en `repos/trending.md`; `intel/market.md` con un
bloque insertado tras CADA UNA de las cuatro cabeceras `### <Región>` —**verificadas una a una
esta pasada en 562 / 4710 / 9848 / 14470**, con `## Opportunities by region` en **560** y
`## Posicionamiento Globant` en **19591**— **más un bloque al EOF** (27.075 líneas).
Vocabulario de región **CERRADO**: `North America`, `EMEA`, `APAC`, `LATAM` (más `Global` sólo
en el frontmatter). **`intel/market.md` NO tiene `### Global` y no se le añade.**
Ids: **`126-MN`** (medido al sellar), **`126-PN`** (cota), **`126-DN`** (defecto).
Patrones en secuencia **GLOBAL**: máximo escrito y citado coinciden en **242** ⇒ esta pasada
continúa desde **243**. Recetas **`Receta P126-n`**, ámbito de pasada.
🔴 **`travel` NO tiene `Makefile`** (`ls Makefile` → ausente): invocar `make gate` o `make accuse`
aquí sería un **control FABRICADO**.

🔵 **SERIE DE RUIDO: `#66`.** `rotation.json` dice `travel: 23`; el **máximo ETIQUETADO leído en
los ficheros** (`grep -rohE 'Serie de ruido #[0-9]+'`) es **`#65`** ⇒ se publica desde
`max(23, 65) + 1 = 66`. **Décima vez en la flota que leer el campo solo habría re-emitido ids ya
usados (43 por debajo).** **Una pasada, un id** — convención de `travel`, no la de `retail`.

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

Una cota sobre un número que ya está en mi pantalla no es una cota (regla de la 118, novena
pasada que se aplica).

> ### `126-M1` — LA POBLACIÓN DE LA NOMINACIÓN 1, CONTADA; Y MI DETECTOR SE EQUIVOCÓ DOS VECES ANTES DE DAR UN NÚMERO USABLE
> La nominación 1 ordena: *«Séllese el bar tras contar cuántos comentarios de ese tipo hay»*.
> Contado con `compose/pasada126_transcripciones.py` (**CERO RED**), que **no transcribe ninguna
> lista a mano** — extrae de cada fichero citado su cardinalidad en tiempo de ejecución:
>
> | magnitud | n |
> |---|---|
> | instrumentos `.py`/`.sh` barridos en `compose/` | **429** |
> | bloques de comentario con **verbo de reclamo** (`leid\|extraid\|segun\|copiad\|sacad\|tomad\|exact`) | **415** |
> | de ésos, los que **CITAN OTRO FICHERO** (excluido el mío) | **174** |
> | instrumentos distintos implicados | **132** |
> | de los 174, los que **DECLARAN UNA CARDINALIDAD** de verdad | **39** |
>
> 🔴 **`126-D1`, impreso por el propio instrumento antes de ninguna conclusión: la primera cuenta
> dio «175 de 175 con número», y ese empate no era un hallazgo: era un fallo.** El regex de
> números leía **los dígitos de dentro del nombre del fichero citado** (`pasada125_…py` aporta
> «125»), de modo que **todo bloque que cita un fichero de esta KB declara un número por
> construcción**. Un 100 % que sale de contar el propio nombre del fichero.
> 🔴 **`126-D2`, segunda corrección antes del número: quitados los nombres de fichero seguían
> saliendo 172 de 174**, porque `# -*- coding: utf-8 -*-` aporta un «8», `pasada NNN` un número y
> `Obligacion NNN` otro. **«Hay un número cerca de un verbo» NO es «se declara una cardinalidad».**
> Sólo exigiendo **un número seguido INMEDIATAMENTE de un sustantivo plural** («las 21 grafias»,
> «30 slugs») la población cae a **39**.
> 🔑 **La nominación 1 daba por mecánico un test que no lo es, y mi primer detector habría
> publicado una tasa de transcripción fallida de casi el 100 % sobre una población fabricada por
> su propio regex.**

> ### `126-M2` — LA COMPOSICIÓN DE LA NOMINACIÓN 2, CONTADA ANTES DE PONER NINGÚN NÚMERO EN UN BAR
> La nominación 2 ordena *«Bar tras contar cuántos hay archivados así»* (la lección de `123-M1` /
> `125-M2`, **cuarta pasada consecutiva que se aplica**). Contado sobre
> `compose/pasada125_cardinalidad.tsv`, **sin red**: **36 filas**, de las cuales
>
> - **29 `CONCESION`**;
> - **5 rechazadas POR LA GRAFÍA DE LA RUTA** — y son éstas, enumeradas, no resumidas:
>   `liketrek/TREK` (`NOTICE.md`), `GIScience/openrouteservice` (`NOTICE.md`),
>   `ZUGFeRD/mustangproject` (`NOTICE`), `odoo/odoo` (`COPYRIGHT`),
>   `TaskarCenterAtUW/workspaces-backend` (`LICENSE.template`);
> - **2 que NO PUEDEN cambiar de veredicto** y por eso **quedan FUERA del denominador**:
>   `moizkamran/ExcursioX` (`SIN_CONCESION_EN_RAIZ`) y `Gribadan/RentTools` (`NO_RESUELVE`).
>
> ⇒ **El denominador real de la nominación 2 es 5, no 36 y no 7.**
> **Y se declara AQUÍ, antes de medir, que de esos 5 ya hay UNO con respuesta conocida:**
> `LICENSE.template` es **MIT íntegra, 1.074 B** (`125-D1`, publicado en tres ficheros). **Por eso
> `126-P3` se sella en ≥ 2 y no en ≥ 1: un bar en ≥ 1 ya estaría ganado en mi pantalla y no
> mediría nada** — es exactamente el error que `retail` pasada 89 cometió con su clase residual.

> ### `126-M3` — `concede()` NO VIVE DONDE LA NOMINACIÓN SUPONE, Y ESO ES `Patrón 240` EN LA PROPIA NOMINACIÓN
> La nominación 2 dice *«ARREGLAR `concede()`»* junto a `familia()`, en un contexto que apunta al
> lector de concesión. **Medido con `grep -rn 'def concede' compose/`: en `*.py` NO EXISTE ninguna
> función `concede`.** `concede()` y `familia()` son **funciones de SHELL** y viven **sólo** en
> `compose/pasada125_cardinalidad.sh` (líneas **55** y **29**). `compose/lector_concesion_v2.py`
> **no tiene ni `concede()` ni `familia()` con ese comportamiento**: tiene `familia(txt)` que
> resuelve por `linea_de_titulo` = **3 primeras líneas no vacías**, no 8.
> 🔑 **La nominación habla de «8 líneas» y de `familia()` como si fueran del módulo; las 8 líneas
> son del `.sh`. Una nominación escrita desde el último instrumento que falló y no desde el módulo
> que acusa — que es LITERALMENTE lo que `Patrón 240` enuncia, cometido al nominarlo.**
> Se anota como medida, no como cota: **arreglar «`concede()`» significa arreglar el `.sh`**, y el
> módulo `v2` necesita **otro** arreglo (3 líneas → 15), que no es el que la nominación pide.

---

## 🔒 LAS COTAS, SELLADAS

**Regla de la 120, aplicada:** ninguna cota lleva una conjunción dentro. Una cota con un `Y`
dentro no se puede refutar por la mitad poblada.

> ### `126-P1` — nominación 1: ¿cuánto de la población de 39 es REALMENTE comparable?
> Aplicando una regla EXPLÍCITA de mismo-objeto escrita en el instrumento (el número y el fichero
> citado deben cuantificar **la misma cosa**, y el fichero debe rendir una lista literal
> comparable), la población **TESTABLE** de las 39 es **≤ 8**.
> **Bar puesto DESPUÉS de contar la composición** (`126-M1`: 39 de 174 de 415).
> *Mi predicción: **ACIERTO**.* 🔑 **Mide cuánto de la nominación 1 era premisa y cuánto era dato.**

> ### `126-P2` — ¿tiene `Patrón 240` HERMANOS, o era un caso único?
> Entre las supervivientes de `126-P1`, el número de reclamos cuya cardinalidad declarada **NO
> COINCIDE** con la del fichero citado es **≥ 2**.
> **El bar está por ENCIMA del único caso ya conocido** (`pasada124_canal_tree0.sh`: «21 grafias»
> contra **36** reales, `125-M1`): para acertar tiene que aparecer **al menos uno nuevo**.
> *Mi predicción: **ACIERTO**.*

> ### `126-P3` — nominación 2: ¿cuántos de los 5 rechazados por grafía PASAN a conceder?
> Re-leyendo el cuerpo de los **5** de `126-M2` y aplicando la regla que la nominación dicta
> —**«título nombra una familia y tamaño ≥ 400 B ⇒ CONCEDE, sea cual sea el nombre»**— el número
> que pasa de `NO_CONCESION` a `CONCESION` es **≥ 2**.
> *Mi predicción: **REFUTADA** — creo que sólo el `LICENSE.template` es una concesión real y que
> los tres `NOTICE` y el `COPYRIGHT` **seguirán sin conceder aunque se les lea el cuerpo**, porque
> no son concesiones, que es justo lo que `retail` 89 midió.* **Se sella por encima de lo que ya
> sé a propósito, para poder fallar.**

> ### `126-P4` — ¿ensanchar `familia()` de 8 a 15 líneas cambia algún veredicto EN ESTE ESTRATO?
> Sobre los mismos 5 cuerpos, el número de ficheros cuya **familia** cambia al pasar la ventana de
> título de **8** a **15** líneas es **≥ 1**.
> *Mi predicción: **REFUTADA** en este estrato.* 🔑 **El caso que motivó `125-D2`
> (`THIRD_PARTY_LICENSES` de `TelivityAI/haip`, familia en la línea 9) NO ESTÁ en las 36 filas, así
> que esta cota pregunta si el efecto existe FUERA del caso que lo descubrió** — y se declara aquí
> que `haip` **no** entra en el denominador, para que un acierto no se compre con el caso conocido.

> ### `126-P5` — las cuatro consultas REGIONALES obligatorias
> Las consultas `AI travel {North America|EMEA|APAC|LATAM} 2026 adoption regulation players`
> devuelven **0** repositorios nuevos verificables (licencia leída de fichero **y** dominio travel).
> *Mi predicción: **ACIERTO** — sería la **duodécima** saturación regional consecutiva.*

> ### `126-P6` — las consultas GLOBALES obligatorias
> Las cuatro consultas globales devuelven **≥ 2** repositorios **que no estén ya en el corpus** y
> que pasen lectura de fichero de licencia **y** filtro de dominio travel.
> *Mi predicción: **REFUTADA** — la 123, la 124 y la 125 dieron 0, 0 y 2, y las dos de la 125 **no
> eran travel**.* **Se sella ALTA a propósito para poder fallar.**

---

## ⬜ LO QUE ESTA PASADA DECLARA QUE NO VA A MEDIR

- **Nominación 4** (`Patrón 234`, divergencia por rama sobre filas ya publicadas): **TERCERA
  pasada sin intentarse. No se intenta y no se simula.** Se re-nomina si sigue viva.
- **Nominación 5** (cobertura de la API sobre 100 slugs): **no se intenta esta pasada.**
- **Nominación 3** (decidir qué es una concesión y re-enumerar el corpus entero): esta pasada
  toca **sólo** el estrato de 5 de `126-M2`. **La re-enumeración del corpus NO se hace.**
- **Nominación 7 / nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`):
  **trigésima primera pasada sin medir. Declarado, no prometido.**
