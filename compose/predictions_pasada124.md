# Sobre de predicciones — pasada 124 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a
`search/repositories`, ANTES del primer `git ls-remote` sobre un repositorio de TERCEROS,
ANTES del primer `git clone --filter=tree:0` ajeno y ANTES del primer byte de
`raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `add_repo(gmilano/travel-kb, access:push)`
**primero** (la 123 lo dejó escrito como paso a presupuestar y aquí se hizo al principio, por
segunda vez), luego `git clone --depth 1`. **El clon es superficial: `git log` da UN commit
(`0d53ea2`), así que cualquier verificación de ritmo de commits sigue siendo NO REPRODUCIBLE en
este clon y NO se hereda como medida.** **Cero búsquedas, cero `search/repositories`, cero
`ls-remote` de terceros, cero `tree:0` ajeno, cero `raw` antes de esta línea. CERO RED ABSOLUTA**,
salvo el propio `clone` de esta KB. Si el entorno resulta bloqueado, las cotas de red se declararán
**NO MEDIBLES**, no se reinterpretarán.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `sed -n`, `grep -n`, `wc`, `ls`,
`find`) el `rotation.json` de la flota, el marcador de la 123, el sobre
`compose/predictions_pasada123.md`, las cabeceras y colas de los ocho ficheros de contenido, las
**nominaciones para la 124** al final de `intel/trends.md`, y `compose/lector_concesion_v2.py`. Se
escribieron y corrieron **dos** instrumentos propios con `python3 -I`:
`compose/pasada124_recetas.py` y `compose/pasada124_estrato.py`. **Ninguno abre un socket.**

🟢 **LA 124 COMPARTE FECHA CON LA 120, 121, 122 Y 123: las cinco son `2026-12-30`.** **Quinta**
pasada consecutiva con la misma fecha. **Quien lea estos ficheros por fecha leerá CINCO pasadas
como una; la unidad que discrimina es `pasada NN`, no la fecha.** El año se calcula
(`date -u +%Y` = **2026**), nunca se escribe a mano.

🔵 **CONVENCIONES RE-MEDIDAS EN CÓDIGO PARA `travel`, NO HEREDADAS DE `retail`** (el marcador de la
flota lo exige explícitamente): idioma **ESPAÑOL**; unidad **`pasada NN`**, cerrada en **123**;
cinco ficheros **APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); los dos `trending.md`
**PREPEND en la línea de la primera cabecera `## 2026-…`, MEDIDA con `sed -n '1,20p' | cat -n`:
hoy **17** en `agents/trending.md` y **16** en `repos/trending.md`; `intel/market.md` con
`#### Añadido pasada 124 (…)` insertado tras CADA UNA de las cuatro cabeceras `### <Región>`
—**verificadas una a una esta pasada en 562 / 4663 / 9739 / 14300**, con
`## Opportunities by region` en **560** y `## Posicionamiento Globant` en **19351**, exactamente el
puntero regional que la 123 dejó escrito (**desfase 0, décima pasada consecutiva**)— **más un
bloque al EOF**. Vocabulario de región **CERRADO**: `North America`, `EMEA`, `APAC`, `LATAM` (más
`Global` sólo en el frontmatter). **`intel/market.md` NO tiene `### Global` y no se le añade.**
Ids: **`124-MN`** (medido al sellar), **`124-PN`** (cota), **`124-DN`** (defecto).
Patrones en secuencia **GLOBAL**: el máximo **escrito** y el máximo **citado** coinciden hoy en
**236** (la desincronización que denunció `123-M2` quedó resuelta al escribirse 233–236) ⇒ esta
pasada continúa desde **237**. Recetas **`Receta P124-n`**, ámbito de pasada.
🔴 **`travel` NO tiene `Makefile`** (`ls Makefile` → ausente): invocar `make gate` o `make accuse`
aquí sería un **control FABRICADO**.

🔵 **SERIE DE RUIDO: `#64`.** `rotation.json` dice `travel: 23`; el **máximo ETIQUETADO leído en los
ficheros** (`grep -ohoE 'Serie de ruido #[0-9]+'`) es **`#63`** ⇒ se publica desde
`max(23, 63) + 1 = 64`. **Octava vez en la flota que leer el campo solo habría re-emitido ids ya
usados (40 por debajo).** **Una pasada, un id** — ésa es la convención de `travel`, medida contando
las ocurrencias de `#50`…`#63`, no la de `retail` (un id por fichero).

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

Una cota sobre un número que ya está en mi pantalla no es una cota (regla de la 118, séptima pasada
que se aplica).

> ### `124-M1` — 🥇🥇🥇 LA NOMINACIÓN 1 TIENE UN TECHO DE **4**, NO DE DOCENAS — Y SU UNIDAD ESTABA MAL ELEGIDA
> La nominación 1 pide *«`grep -n` sobre los ocho ficheros, ¿cuántas recetas dicen «módulo» como
> sitio de la extensión propietaria? **Bar: localizarlas TODAS**»*, y añade explícitamente
> *«aplíquese la lección de `123-M1`: cuéntese la COMPOSICIÓN del conjunto antes de poner un número
> en el bar»*. Se hizo, y lo primero que aparece es que **la unidad que la nominación propone no
> mide lo que la nominación quiere**:
>
> - 🔴 **`grep` POR LÍNEA sobre los ocho ficheros da 4 líneas** que contienen `qloapps` y `módulo`
>   a la vez, sobre **239 líneas** que nombran QloApps. **Pero una receta cita el repositorio en una
>   línea y dice «módulo» en otra**: el `grep` por línea mide **coincidencia tipográfica dentro de
>   una línea**, no recomendación. **La unidad correcta es el BLOQUE de cabecera markdown.**
> - Re-contado por bloque con `compose/pasada124_recetas.py` (**CERO RED**), sobre
>   **4.572 bloques** en los ocho ficheros, **197 mencionan QloApps**. Reparto por rol:
>
> | clase | n | qué es |
> |---|---|---|
> | `A_RECOMIENDA_MODULO_SIN_AVISO` | **4** | 🔴 **recomienda el módulo como sitio de la extensión y NO trae aviso** |
> | `B_RECOMIENDA_MODULO_CON_AVISO` | 14 | ya trae el EULA / `Patrón 233` / `Receta P123-1` al lado |
> | `C_NOMBRA_MODULO_SIN_RECOMENDAR` | 34 | dice `modules/` como hecho, no como recomendación |
> | `D_EXTIENDE_SIN_NOMBRAR_MODULO` | 32 | habla de extender, no nombra el módulo |
> | `E_SOLO_CITA_QLOAPPS` | 113 | lo cita como fila, estrella o comparación |
>
> ⇒ **El conjunto que la nominación 1 quiere marcar tiene exactamente 4 miembros**, los cuatro en
> `verticals/solutions.md` (**2918**, **3255**, **3516**, **4563**), y los cuatro **LEÍDOS Y
> CONFIRMADOS** antes de escribir esto: el de **4563** dice literalmente *«Extender QloApps
> (OSL-3.0 núcleo + AFL-3.0 módulos)»* y el de **2918** publica *«Módulo de ficha de destino y motor
> de reserva»* — **el motor de reserva es justo la carpeta bajo EULA de Webkul.**
> 🔑 **Si esta pasada hubiera sellado «≥ 10 recetas» o «≥ 20», habría fallado por construcción sobre
> un denominador de 4, que es el error de la 122 que `123-M1` destapó, repetido una pasada después.
> Contar la composición primero es lo único que lo evitó, y es la segunda vez consecutiva que lo
> evita.**
>
> **Control POSITIVO impreso antes de usar el reparto:** `Receta P123-1` —que SÍ avisa— cae en
> **`B`** ✅, no en `A`: el detector de aviso funciona. **Control NEGATIVO:** los 4.375 bloques sin
> QloApps **no entran al conjunto** ✅. Artefacto: `compose/pasada124_recetas.json`.

> ### `124-M2` — EL ESTRATO DE LA NOMINACIÓN 2 ES **16 VECES** MAYOR QUE SU PROPIA ESTIMACIÓN
> La nominación 2 dice *«acótese a un estrato nombrado —p. ej. las **~20 filas** de
> `verticals/solutions.md`»*. El conteo real (`grep -ohoE 'github\.com/[^ )|`]+' | sort -u`) da
> **336 slugs distintos** en ese fichero, y **244** de ellos aparecen en una **fila de tabla con
> token de licencia en la misma línea**. **No son ~20: son 244 candidatos, 16× la estimación de la
> nominación que los iba a recorrer.** ⇒ El estrato se **congela por construcción reproducible**
> —filas de tabla con slug y licencia en la misma línea, deduplicadas por slug, en orden de
> aparición, **las 30 primeras**— y se publica **antes de medir** en
> `compose/pasada124_estrato.json`, con `Qloapps/QloApps` (L18, `OSL-3.0`) en el puesto 1.
> 🔑 **Una nominación que estima su propio denominador a ojo entrega una cota con el presupuesto
> mal puesto. Ésta se corrige antes de gastarlo, no después.**

---

## 🔒 LAS COTAS, SELLADAS

**Regla de la 120, aplicada:** ninguna cota lleva una conjunción dentro. Una cota con un `Y` dentro
no se puede refutar por la mitad poblada.

> ### `124-P1` — nominación 1: ¿la marca que voy a escribir APAGA de verdad la clase `A`?
> Tras marcar los **4** bloques de `A_RECOMIENDA_MODULO_SIN_AVISO` localizados en `124-M1`,
> re-correr `compose/pasada124_recetas.py` **sin tocar el clasificador** devuelve
> **`A_RECOMIENDA_MODULO_SIN_AVISO` = 0**.
> *Mi predicción: **ACIERTO**.* 🔑 **Es la cota que comprueba mi propio arreglo con el mismo
> instrumento que diagnosticó el problema, y puede refutarme: si marco en prosa que el detector no
> reconoce, la clase NO baja a 0 y el arreglo era cosmético.**

> ### `124-P2` — nominación 2: ¿cuántas licencias del estrato CAMBIAN al leerlas por `tree:0`?
> Sobre los **30 slugs congelados** en `compose/pasada124_estrato.json`: **≥ 3 de 30 resultan tener
> una familia de licencia DISTINTA de la que la fila publica**, leyendo el fichero de concesión
> localizado por `git clone --filter=tree:0 --no-checkout` + `git ls-tree`.
> *Mi predicción, escrita antes de medir: **REFUTADA**. Espero ≤ 2, porque estas filas ya se
> verificaron leyendo fichero en pasadas anteriores.* **Se sella igual porque el resultado vale en
> las dos direcciones: si son ≥ 3, el corpus publica mal y hay que reabrirlo.**

> ### `124-P3` — nominación 2, el canal: ¿el sondeo de 21 grafías tiene un punto ciego REAL?
> Sobre esos mismos 30 slugs: **≥ 3 de 30 tienen su fichero de concesión en una ruta que NO está
> entre las 21 grafías** de `compose/lector_concesion_v2.py` (`LICENSE`, `LICENCE`, `COPYING`,
> `COPYING.LESSER`, `NOTICE`, `UNLICENSE`, `MIT-LICENSE`, `LICENSE-APACHE`, `LICENSE-MIT`,
> `LICENSE.LESSER`, `LICENSE.code` y variantes de caja/extensión).
> *Mi predicción: **ACIERTO**.* 🔑 **Ésta es la cota que decide si `Receta P123-3` jubila de verdad
> al método primario de 123 pasadas o sólo lo adorna. Si sale 0, el sondeo de grafías estaba bien y
> la receta nueva es cara sin motivo.**

> ### `124-P4` — saturación regional, DÉCIMA consecutiva
> Las **cuatro consultas regionales obligadas** (North America, EMEA, APAC, LATAM) devuelven
> **0 repositorios nuevos para este corpus que pasen verificación de licencia LEÍDA DEL FICHERO**.
> *Mi predicción: **ACIERTO en 0**, como las nueve anteriores.* **Si fuese ≥ 1, la saturación se
> rompe y eso es el hallazgo de la pasada.**

> ### `124-P5` — el canal global, que la 123 midió agotado por PRIMERA VEZ a la vez que el regional
> Las consultas **globales** obligadas devuelven **≥ 2 repositorios nuevos** que pasen las dos
> verificaciones de pertenencia (licencia leída del fichero **y** dominio travel: un repositorio con
> licencia verificada que no es de viaje **no es miembro** de esta cota y no se escribe como fila).
> *Mi predicción: **REFUTADA**. La 123 lo midió en 0 y espero que siga en 0 ó 1.*
> 🔴 **El filtro de dominio no es un conjunto de la cota: es la definición de miembro, sellada aquí
> para que no se relaje después.** **Padding con licencia verificada sigue siendo padding**
> (lección de `retail` 89, aplicada aquí por tercera vez).

---

## 🚫 LO QUE ESTA PASADA NO VA A PODER DECIR

- **La nominación 3** (barrer `Patrón 234`, divergencia por rama, sobre las filas publicadas)
  **no se intenta**: `124-P2` y `124-P3` ya consumen el presupuesto de red sobre el estrato de 30 y
  un barrido de ramas lo multiplicaría. **Se re-nomina, no se simula.**
- **La nominación 4** (español y portugués en el lector de familias) **se declara, no se promete**:
  entra sólo si sobra presupuesto tras las cinco cotas. **Heredada de la flota, nunca medida en
  `travel`.**
- **La nominación 6 / nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`):
  **vigesimonovena pasada sin medir.** **Declarado, no prometido.**
- **La licencia propia de `gmilano/travel-kb`**: **quincuagésima segunda pasada.** Decenas de miles
  de filas bajo ninguna concesión. **Bloqueo nombrado, decisión del dueño.** No es algo que esta
  pasada pueda arreglar.

---

*Sellado el 2026-12-30. Serie de ruido `#64`. Este fichero NO SE ANOTA después: el marcador y el
scorecard van en ficheros propios (`compose/predictions_pasada124_scored.md`).*
