# Sobre sellado — pasada 130 (`travel`)

**Commiteado ANTES de la primera búsqueda.** No se anota después (se verifica con
`git diff <este commit> -- compose/predictions_pasada130.md` = vacío).

## Convenciones MEDIDAS EN CÓDIGO esta pasada (no heredadas de `retail` ni de `media`)

Medidas sobre el árbol clonado, no copiadas de la nota de flota. Idioma **castellano**; unidad
**`pasada NN`** (la 129 cerró en `091fcf1`, **único commit del clon: `--depth 1`**).
**CINCO ficheros APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); **los DOS `trending.md`
PREPEND** en la primera cabecera `## 2026-`; **`intel/market.md` lleva bloque al EOF**, e
inserción **DE ABAJO ARRIBA** si se tocan las cuatro cabeceras `### <Región>` bajo
`## Opportunities by region` (`128-D3`). **`### Global` no existe en este fichero y no se crea.**

🔴 **Las anclas NO se escriben aquí** (`128-D3`: una coordenada pre-inserción caduca al escribirla;
publicarla como control reproducible es un control FABRICADO). Se miden inmediatamente antes de
escribir y se publican sólo en la higiene.

Ids: **`130-Pn`** (cotas), **`130-Dn`** (defectos), **`130-Mn`** (mediciones). 🔴 **En `travel` NO
existen `NN-Gn` ni `NN-Fn` ni `NN-Rn`** (son de `retail` y de `media`). `Patrón` es **secuencia
GLOBAL** (la 129 cerró en **255** ⇒ ésta abre en **256**, medido con `grep`); las recetas son
**`### 🧪 Receta P130-n`, por pasada**. **`travel` NO tiene `Makefile`: `make gate` / `make accuse`
serían un control FABRICADO** (comprobado: `ls Makefile` → no existe). Serie de ruido: **#70**, desde
`max(campo 23, máximo local LEÍDO 69) + 1` — **el campo de flota va 46 ids POR DEBAJO**,
decimosexta pasada consecutiva. **UN id por PASADA** (uno por fichero es de `retail`).

## `130-M1` — EL CENSO DE FAMILIAS QUE LA NOMINACIÓN 1 EXIGE, HECHO ANTES DEL SELLO

La nominación 1 de la 129 ordena literalmente: *«Séllese el bar DESPUÉS de contar cuántas familias
tiene el listado, no antes»* y *«cuéntese por FAMILIA, no por fichero del corpus»* (`128-M1`).
Contado en `compose/pasada130_censo_familias.py`, **cero red**, importando el listado del propio
lector de producción:

- **`TITULO` declara 24 familias**, 24 distintas, **0 duplicadas**.
- **24 de 24 tienen texto canónico en `spdx/license-list-data`** ⇒ el test del verbo puede correrse
  sobre las 24; no hay ninguna que quede fuera por falta de sujeto.
- **Dos son PARAGUAS sin versión propia** (`GPL`, `LGPL`): se les asigna la versión más antigua de
  su familia (`GPL-1.0-only`, `LGPL-2.0-only`) y **se declara que son paraguas, no una licencia**.
- `VERBO_OTORGA` declara **13 verbos** para esas 24 familias.

🔑 **Esto NO se predice, se declara: ya está contado.** Poner un bar sobre *«¿cuántas familias
hay?»* sería puntuar un número que ya conozco — el error de `127-D4`, de `128-P1` y de `129-M1`.
**El bar se gasta en lo que el censo deja ABIERTO: cuántas de las 24 NO tienen verbo.**

## `130-M2` — Y EL CENSO YA ACOTA EL TECHO DEL ARREGLO, ANTES DE EMPEZAR

**13 verbos para 24 familias no puede cubrirlas todas aunque cada verbo fuera perfecto**, porque
seis de las entradas de `VERBO_OTORGA` son de UNA sola familia (las cuatro formas del CC0, MIT/ISC e
ISC). 🔴 **Se declara aquí para que no se publique luego como hallazgo: el déficit de cobertura es
aritmético y visible sin tocar un solo texto.** Lo que el censo NO sabe —y es lo que se sella— es
**cuáles** fallan: un verbo escrito para una familia puede acertar en otra por solapamiento de
articulado (el de OSL/AFL es literalmente el mismo *«Licensor grants You»*), y un verbo propio
puede fallar por una grafía.

## Las cotas

**`130-P1` — EL LECTOR DE PRODUCCIÓN FALLA EN MÁS DE UNA FAMILIA, Y `129-D6` NO ERA UN CASO SUELTO.**
Las **24 familias** de `130-M1`, cada una contra **su texto canónico de `spdx/license-list-data`**
(no contra un fichero del corpus — `128-M1`), pasadas por `concede()` de `lector_concesion_v4.py`
**sin tocar el lector antes de medir**. **Bar: ≥ 4 de las 24 devuelven `CONCEDE: false`**, con
EPL-2.0 entre ellas (ya medido en la 129, **se declara y no cuenta como hallazgo nuevo**) ⇒ **hacen
falta ≥ 3 familias NUEVAS para que la cota acierte**.
🔴 **Predicción nombrada para que se pueda refutar: las que espero ver caer son `OSL-3.0`/`AFL-3.0`
(cuyo verbo exige la grafía exacta `Licensor grants You`), `ODbL-1.0`, `BUSL-1.1` y `Elastic-2.0`
—estas dos últimas porque NINGUNA entrada de `VERBO_OTORGA` fue escrita para ellas.**
🔴 **Si salen ≤ 3, `129-D6` era un singleton y el lector está mejor de lo que la nominación supone —
y eso también es información.** **Red mínima: sólo SPDX.**

**`130-P2` — EL CANAL REUSE NO ES EL CASO DE `transitous`: HAY MÁS, Y ESTÁN EN LAS FILAS QUE ESTA KB
YA PUBLICA.** Nominación 2. Sobre los repositorios que esta KB publica con celda *«sin fichero»*,
*«sin concesión localizable»*, `UNKNOWN` o `familia: None`, se barre
**`REUSE.toml` · `.reuse/dep5` · `LICENSES/`** por `raw.githubusercontent.com`.
**Bar: ≥ 2 repositorios, aparte de `public-transport/transitous` (ya declarado, NO cuenta),
tienen un artefacto REUSE servido con HTTP 200.**
🔴 **Si sale 0, el canal REUSE en `travel` es un singleton y la nominación 2 estaba
sobredimensionada — se declarará con el número de repositorios barridos en la mano**, no con un
*«no se encontró»* sin denominador.

**`130-P3` — LAS CELDAS DE `7.047 B` MIDEN UN CUERPO RECORTADO, NO OTRO DOCUMENTO.** Nominación 3,
**cero red** (los cuerpos están en `compose/pasada128_cuerpos/`, 81 ficheros).
**Bar: de las celdas publicadas que citan `7.047`, ≥ 80 % corresponden a un cuerpo que, añadiéndole
el salto de línea final, reproduce EXACTAMENTE `sha256` del CC0 canónico de 7.048 B.**
🔴 **Y la predicción que puede caer: el recuento de 19 que la nominación 3 cita es un recuento de
OCURRENCIAS de la cadena, no de celdas, y al contarlo por celda el número NO será 19.** Si el 80 %
no se alcanza, hay cuerpos CC0 realmente distintos circulando y la normalización sería un borrado
de información, no una corrección.

**`130-P4` — `AGPL-3.0-only` vs `-or-later` EN `transitous`: LAS CABECERAS SPDX DE LOS FUENTES Y EL
DIRECTORIO `LICENSES/` NO DICEN LO MISMO, Y LA MAYORÍA DICE `-or-later`.** Nominación 4.
**Bar: se cuentan las cabeceras `SPDX-License-Identifier` de los fuentes servidos por `raw`, y
> 50 % de las que nombran AGPL dicen `-or-later`**, mientras `LICENSES/` publica el fichero de la
otra variante. 🔴 **Si el reparto es el contrario, el que hereda la versión es el que `LICENSES/`
dice y la nominación 4 se cierra al revés de como la escribí.** **Afecta a qué versión de la AGPL
hereda quien enlace ese código, y esta KB lo RECOMIENDA.**

**`130-P5` — REPOS Y AGENTES NUEVOS, CON EL LISTÓN SUBIDO OTRA VEZ, Y DICHO POR QUÉ.**
**≥ 6 filas nuevas verificadas LEYENDO el fichero de concesión** por `raw.githubusercontent.com`
(no el badge, no el campo `license` de la API, **no la prosa del README** — `128-D4`). **Bar: ≥ 6.**
🔴 **La 129 pidió 3 y midió que 9 de 12 candidatos concedían: un bar que se cumple al triple no mide
el ecosistema, mide el bar — lo dijo ella misma en su propio fichero. Éste pide 6.** No cuentan los
ya publicados por la 127, la 128 ni la 129.

**`130-P6` — UNO DE LOS SEIS HUECOS REGULATORIOS SE CIERRA CON UN HECHO CITABLE Y FECHADO.**
Nominación 5 (Singapur, Japón, Australia · Brasil, México, Chile). **Bar: se cita, para ≥ 1 de los
seis países, un instrumento de IA con NOMBRE y FECHA aplicable a un agente de viaje, con su
fuente.** 🔴 **Si las seis consultas calibradas país por país tampoco lo encuentran, se declara con
las seis consultas escritas — un hueco informado es información y el silencio parece cobertura.**
**Predigo que el que cae es APAC, no LATAM: la tercera pasada seguida sin norma propia de LATAM es
una señal, no un accidente de muestreo.**

**`130-P7` — CONTROL, NO CUENTA PARA EL MARCADOR.** Las **8 consultas obligadas** (4 globales + 4
regionales) devuelven **0 repositorios nuevos verificables por el canal REGIONAL**: decimosexta
saturación. **Bar: 0 por el canal regional.** 🔴 **Se corre porque el encargo las manda. Se declara
CONTROL de antemano y se excluye del recuento, para no repetir `128-D7` —un acierto que no podía
fallar inflando el marcador— por omisión.** El canal GLOBAL no está saturado y alimenta a `130-P5`.

## Lo que esta pasada NO promete

No promete tocar la **nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`):
**trigésima sexta pasada sin medir, declarada y no prometida** — aunque la 129 le dejó una pista
(`license: null` en REUSE) que `130-P2` roza sin cerrarla. No promete resolver la **licencia propia
de `gmilano/travel-kb`** (**quincuagésima octava pasada**): es decisión del dueño, no de un corredor.
No promete `make` nada: **no hay `Makefile`**. **Y no promete ARREGLAR el lector: `130-P1` MIDE
cuántas familias fallan. Arreglar antes de contar es lo que convirtió `128-P1` en un bar vacío.**

## Límites de fuente que espero reencontrar

`curl` contra `github.com` **403 en HEAD y en GET** (vigésima pasada; **un 403 no es un 404**, y
`curl` imprime `000` donde el proxy rechaza el CONNECT — `129-D7`) · dominios oficiales de la UE y
varios boletines nacionales **403 `connect_rejected`** por la **lista de permitidos de esta sesión**,
no por ser de la UE (corregido en la 129) · `gh api search/repositories` **422 en repos que `raw` y
`ls-remote` SÍ sirven** (`128-D5`) · `gmilano/travel-kb` necesita **`add_repo(access:push)`** antes
del push (**octava pasada consecutiva** — hecho ya, al principio) · el campo `license` de la API
**no es instrumento**: se lee el fichero · `spdx/license-list-data` como **fuente canónica de
textos** (10 de 10 servidos en la 128; esta pasada le pide **24**).
