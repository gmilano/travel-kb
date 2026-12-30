# Sobre de predicciones — pasada 125 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a
`search/repositories`, ANTES del primer `git ls-remote` sobre un repositorio de TERCEROS,
ANTES del primer `git clone --filter=tree:0` ajeno y ANTES del primer byte de
`raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `add_repo(gmilano/travel-kb, access:push)`
**primero** (tercera pasada consecutiva que se hace al principio, como la 123 pidió
presupuestar), luego `git clone --depth 50`. 🟢 **ESTA PASADA ROMPE UNA LIMITACIÓN QUE LAS
CINCO ANTERIORES DECLARARON NO REPRODUCIBLE:** se clonó con **`--depth 50`** y no `--depth 1`,
así que **`git log` da 20+ commits y el ritmo de commits ES verificable en este clon por
primera vez desde la 119.** La 120, 121, 122, 123 y 124 lo declararon imposible **y ninguna
cambió el flag.** 🔑 **La limitación no era del entorno: era del comando.**

**Cero búsquedas, cero `search/repositories`, cero `ls-remote` de terceros, cero `tree:0`
ajeno, cero `raw` antes de esta línea. CERO RED ABSOLUTA**, salvo el propio `clone` de esta KB.
Si el entorno resulta bloqueado, las cotas de red se declararán **NO MEDIBLES**, no se
reinterpretarán.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `sed -n`, `grep -n`, `awk`,
`wc`, `ls`, `git log`) el `rotation.json` de la flota, las nominaciones para la 125 al final de
`intel/trends.md`, las cabeceras y colas de los ocho ficheros de contenido,
`compose/lector_concesion_v2.py`, `compose/pasada124_canal_tree0.sh` y
`compose/pasada124_canal_tree0.tsv`. Se escribió y corrió **un** instrumento propio con
`python3 -I`: `compose/pasada125_grafias.py`. **No abre un socket.**

🟢 **LA 125 COMPARTE FECHA CON LA 120, 121, 122, 123 Y 124: las seis son `2026-12-30`.**
**Sexta** pasada consecutiva con la misma fecha. **Quien lea estos ficheros por fecha leerá SEIS
pasadas como una; la unidad que discrimina es `pasada NN`, no la fecha.** El año se calcula
(`date -u +%Y` = **2026**), nunca se escribe a mano.

🔵 **CONVENCIONES RE-MEDIDAS EN CÓDIGO PARA `travel`, NO HEREDADAS DE `retail`** (el marcador de
la flota lo exige explícitamente): idioma **ESPAÑOL**; unidad **`pasada NN`**, cerrada en **124**;
cinco ficheros **APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); los dos `trending.md`
**PREPEND en la línea de la primera cabecera `## 2026-…`, MEDIDA con `sed -n '1,20p' | cat -n`:
hoy **17** en `agents/trending.md` y **16** en `repos/trending.md`; `intel/market.md` con un
bloque insertado tras CADA UNA de las cuatro cabeceras `### <Región>` —**verificadas una a una
esta pasada en 562 / 4690 / 9792 / 14378**, con `## Opportunities by region` en **560** y
`## Posicionamiento Globant` en **19458**— **más un bloque al EOF**. Vocabulario de región
**CERRADO**: `North America`, `EMEA`, `APAC`, `LATAM` (más `Global` sólo en el frontmatter).
**`intel/market.md` NO tiene `### Global` y no se le añade.** **Desfase del puntero regional: 0,
undécima pasada consecutiva.**
Ids: **`125-MN`** (medido al sellar), **`125-PN`** (cota), **`125-DN`** (defecto).
Patrones en secuencia **GLOBAL**: máximo escrito y citado coinciden en **239** ⇒ esta pasada
continúa desde **240**. Recetas **`Receta P125-n`**, ámbito de pasada.
🔴 **`travel` NO tiene `Makefile`** (`ls Makefile` → ausente): invocar `make gate` o `make accuse`
aquí sería un **control FABRICADO**.

🔵 **SERIE DE RUIDO: `#65`.** `rotation.json` dice `travel: 23`; el **máximo ETIQUETADO leído en
los ficheros** (`grep -rohoE 'Serie de ruido #[0-9]+'`) es **`#64`** ⇒ se publica desde
`max(23, 64) + 1 = 65`. **Novena vez en la flota que leer el campo solo habría re-emitido ids ya
usados (42 por debajo).** **Una pasada, un id** — convención de `travel`, no la de `retail`.

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

Una cota sobre un número que ya está en mi pantalla no es una cota (regla de la 118, octava
pasada que se aplica).

> ### `125-M1` — 🥇🥇🥇 LA NOMINACIÓN 2 NO TIENE NADA QUE ARREGLAR, Y EL FALLO QUE DENUNCIA ESTÁ EN EL INSTRUMENTO QUE LA ESCRIBIÓ
> La nominación 2 de la 124 dice, literalmente: *«ARREGLAR LA CAJA EN `lector_concesion_v2.py` Y
> MEDIR LO QUE RECUPERA. `122-D4` lo anotó, no se arregló, y en la 124 **ha vuelto a costar una
> fila** (`license.txt`)»*. Se comprobó la **premisa** antes de gastar la pasada en el arreglo,
> con `compose/pasada125_grafias.py` (**CERO RED**), extrayendo **las dos listas de sus propios
> ficheros, sin transcribir ninguna a mano**:
>
> | lista | n | contiene `license.txt` |
> |---|---|---|
> | `lector_concesion_v2.py` → `NOMBRES` | **36** | ✅ **SÍ** |
> | `pasada124_canal_tree0.sh` → `GRAFIAS` | **22** | ❌ no |
>
> 🔴 **`122-D4` SÍ SE ARREGLÓ.** `v2` trae las once variantes de caja (`license`, `license.md`,
> `license.txt`, `licence`, `licence.md`, `licence.txt`, `License`, `License.md`, `License.txt`,
> `Licence`, `Licence.txt`) que la 122 añadió exactamente para eso. **Lo que no se arregló es
> otra cosa: el script de la 124 RE-IMPLEMENTÓ la lista a mano y regresó el arreglo.**
> **14 de las 36 grafías de `v2` faltan en el script**, y **11 de esas 14 son precisamente las
> variantes de caja de `122-D4`**.
>
> 🔴 **Y el comentario del script se equivoca TRES VECES EN UNA LÍNEA.** Dice
> *«Las 21 grafias EXACTAS leidas de compose/lector_concesion_v2.py»*: **no son 21** (su propia
> lista tiene **22**), **no son las de `v2`** (`v2` tiene 36), y **no fueron leídas de `v2`**
> (ninguna de las 14 que faltan podría faltar si lo hubieran sido).
>
> **CONSECUENCIA MEDIDA, fila a fila.** El script marcó `fuera_de_21 = SI` en **2 de 30**:
>
> | slug | ruta | ¿está en `v2`? | veredicto |
> |---|---|---|---|
> | `Kamra-PMS/kamra-pms` | `license.txt` | ✅ **SÍ** | 🔴 **FALSO POSITIVO** |
> | `TaskarCenterAtUW/workspaces-backend` | `LICENSE.template` | ❌ no | ✅ verdadero |
>
> ⇒ **`124-P3` se midió «2 de 30» y uno de los dos es un artefacto de su propio instrumento: el
> número real es 1 de 30.** La cota pedía ≥ 3 y se declaró REFUTADA *«a una fila»* — **estaba a
> DOS filas, no a una.**
> 🔑 **Esta es la tercera vez en seis pasadas que una nominación de esta KB pide arreglar algo que
> ya estaba arreglado** (la 121 lo midió, la 124 lo repitió). **El patrón no es el bug: es que una
> nominación se escribe desde el ÚLTIMO instrumento que falló y no desde el módulo que acusa.**
> **Una nominación que nombra un fichero sin abrirlo hereda el error del que la escribió.**
>
> **Control POSITIVO impreso antes de usar el reparto:** las **23** filas cuya ruta es `LICENSE` o
> `LICENSE.md` están **todas** marcadas `fuera_de_21 = no` ✅ — el detector no marca lo que sí
> está en ambas listas. **Control NEGATIVO:** una grafía inventada (`__NO_EXISTE__`) no aparece en
> ninguna de las dos listas ✅. Artefacto: `compose/pasada125_grafias.json`.

> ### `125-M2` — LA COMPOSICIÓN DEL ESTRATO, CONTADA ANTES DE PONER NINGÚN NÚMERO EN UN BAR
> La nominación 1 ordena *«Séllese el bar tras contar la composición, nunca antes»* (lección de
> `123-M1`, que la 124 aplicó y que aquí se aplica por **tercera vez consecutiva**). Contado sobre
> `pasada124_canal_tree0.tsv`, **sin red**:
>
> - **Denominador real = 28, no 30.** De los 30 slugs congelados, **1 no resuelve**
>   (`Gribadan/RentTools`, desaparecido) y **1 no tiene concesión en la raíz**
>   (`moizkamran/ExcursioX`): **ninguno de los dos puede tener «más de un fichero»**, así que
>   incluirlos en el denominador habría sesgado el bar hacia abajo desde el principio.
> - **Reparto por familia de los 28:** AGPL-3.0 **9** · MIT **8** · Apache-2.0 **7** · LGPL **2** ·
>   OSL-3.0 **1** · GPL **1**.
> - **Estructuralmente plausibles para un segundo fichero: 19 de 28** — las **12** de familia GNU
>   (convención `COPYING` + `COPYING.LESSER`) y las **7** Apache-2.0 (convención
>   `LICENSE` + `NOTICE`).
>
> 🔴 **Y se declara AQUÍ, antes de medir, el modo en que esta medida puede mentir:** el regex de
> candidatas del script de la 124 **admite `notice.*`**, y un `NOTICE` **no es una concesión**.
> Si se cuentan las familias de todos los ficheros hallados, los **7** pares `LICENSE` + `NOTICE`
> aparecerán como «familias que DIFIEREN» **sin que haya ningún conflicto de licencia**.
> **Es la lección de `retail` pasada 89 —21 de 38 miembros del residuo no eran concesiones— y se
> aplica aquí ANTES de que produzca el número, no después.** Por eso `125-P2` se sella **sobre
> concesiones REALES** y la cuenta bruta se publicará **al lado**, como control, no como hallazgo.

> ### `125-M3` — LA ÚNICA DISCREPANCIA QUE LA 124 PUBLICÓ SOBRE 30 SLUGS YA ESTABA EXPLICADA EN ESTA KB, DOS PASADAS ANTES
> El TSV de la 124 trae **un solo `cambia = SI`**: `GIScience/openrouteservice`, leído **`GPL`**
> contra una `licencia_publicada` de **`LGPL-3.0`**. **El docstring de
> `lector_concesion_v2.py`, escrito en la pasada 122, ya dice por qué**, literalmente:
> *«`GIScience/openrouteservice` publica `LICENSE.LESSER` (HTTP 200) y sin él la lectura da
> `GPL-3.0` donde la concesión es `LGPL-3.0`»*.
> ⇒ **El `head -1` del script tomó `LICENSE` y nunca vio `LICENSE.LESSER`.** La fila publicada
> (**LGPL-3.0**) es **CORRECTA** y **el instrumento es el que se equivoca**.
> 🔑 **La única «discrepancia de datos» de la pasada 124 es una discrepancia de INSTRUMENTO, y la
> respuesta llevaba dos pasadas escrita en el módulo que el propio script dice haber leído.**
> Por eso `125-P3` no pregunta *si* hay discrepancias: pregunta si **quitar el `head -1` la
> apaga**, que es falsable y además audita mi propio arreglo.

---

## 🔒 LAS COTAS, SELLADAS

**Regla de la 120, aplicada:** ninguna cota lleva una conjunción dentro. Una cota con un `Y`
dentro no se puede refutar por la mitad poblada.

> ### `125-P1` — nominación 1: ¿cuántos de los 28 tienen MÁS DE UN fichero de concesión en la raíz?
> Re-corriendo el canal `tree:0` sobre el estrato congelado **sin el `head -1`**, el número de
> slugs con **≥ 2** blobs de forma de concesión en la raíz es **≥ 8 de 28**.
> **Bar puesto DESPUÉS de contar la composición** (`125-M2`: 19 de 28 estructuralmente
> plausibles); 8 es **menos de la mitad** de esos 19, **de modo que puede fallar**.
> *Mi predicción: **ACIERTO**.*

> ### `125-P2` — ¿y en cuántos de ésos DIFIEREN las familias, contando sólo CONCESIONES?
> Excluidos `NOTICE`, `COPYRIGHT` y los ficheros plantilla (`125-M2` declara por qué), el número
> de slugs cuyos ficheros de concesión devuelven **familias distintas** es **≥ 2**.
> **El bar está por ENCIMA del único caso ya conocido** (`openrouteservice`, `125-M3`): para
> acertar tiene que aparecer **al menos uno nuevo**.
> *Mi predicción: **ACIERTO** — `odoo/odoo` y `OpenTripPlanner` son LGPL y la convención GNU les
> hace publicar la GPL al lado de la LGPL.*

> ### `125-P3` — ¿quitar el `head -1` APAGA la única discrepancia publicada?
> Tras el re-sondeo, `GIScience/openrouteservice` resuelve a **`LGPL`** (la familia que la fila
> ya publicaba) y su `cambia` pasa de **`SI`** a **`no`**.
> *Mi predicción: **ACIERTO**.* 🔑 **Es la cota que comprueba MI PROPIO arreglo contra un caso que
> esta KB tenía escrito y no estaba usando.**

> ### `125-P4` — las cuatro consultas REGIONALES obligatorias
> Las consultas `AI travel {North America|EMEA|APAC|LATAM} 2026 adoption regulation players`
> devuelven **0** repositorios nuevos verificables (licencia leída de fichero **y** dominio travel).
> *Mi predicción: **ACIERTO** — sería la **undécima** saturación regional consecutiva.*

> ### `125-P5` — las consultas GLOBALES obligatorias
> Las cuatro consultas globales devuelven **≥ 2** repositorios **que no estén ya en el corpus** y
> que pasen lectura de fichero de licencia **y** filtro de dominio travel.
> *Mi predicción: **REFUTADA** — la 123 dio 0 y la 124 dio 0; el buscador lleva dos pasadas
> devolviendo este mismo KB.* **Se sella ALTA a propósito para poder fallar.**

> ### `125-P6` — nominación 3: `Patrón 238` fuera del estrato insignia
> De las filas que este corpus archiva como **sin concesión**, **≥ 1** tiene la rama por defecto
> **fuera de `main`/`master`** (resuelta por `ls-remote --symref` ANTES de nada).
> *Mi predicción: **ACIERTO** — `moizkamran/ExcursioX`, el único `SIN_CONCESION_EN_RAIZ` del
> estrato, ya trae `developMain`; la cota pregunta si el efecto sobrevive FUERA del estrato.*

---

## ⬜ LO QUE ESTA PASADA DECLARA QUE NO VA A MEDIR

- **Nominación 4** (`Patrón 234`, divergencia por rama sobre filas ya publicadas): **no se
  intenta, y no se simula.** Se re-nomina si sigue viva.
- **Nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`): **trigésima pasada sin
  medir. Declarado, no prometido.**
- **Nominación 5 de la 124** (español y portugués en el lector de familias): la 124 la degradó
  **con medida**; esta pasada **no la re-mide**.
