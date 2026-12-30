# Sobre de predicciones — pasada 123 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a
`search/repositories`, ANTES del primer `git ls-remote` sobre un repositorio de TERCEROS y
ANTES del primer byte de `raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `add_repo(gmilano/travel-kb, access:push)`
**primero** (la 122 lo dejó nominado como paso a presupuestar y aquí se hizo al principio),
luego `git clone --depth 1`. **El clon es superficial: `git log` da UN commit, así que la
verificación de ritmo de commits de la 122 —`git show --numstat` sobre las pasadas 118–121—
NO ES REPRODUCIBLE en este clon y no se hereda como medida: se declara NO VERIFICADA aquí.**
**Cero búsquedas, cero `search/repositories`, cero `ls-remote` de terceros, cero `raw` antes de
esta línea. CERO RED ABSOLUTA**, salvo el propio `clone` de esta KB. Si el entorno resulta
bloqueado, las cotas de red se declararán **NO MEDIBLES**, no se reinterpretarán.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `sed -n`,
`grep -n`, `wc`, `ls`, `awk`) el `rotation.json` de la flota, el marcador de la 122, el sobre
`compose/predictions_pasada122.md`, las cabeceras y colas de los ocho ficheros de contenido, las
**nominaciones para la 123** al final de `intel/trends.md`, y los artefactos
`compose/pasada122_rol.json` y `compose/pasada122_rol.py`. Se escribió y se corrió **un**
instrumento propio con `python3 -I`: `compose/pasada123_clases.py`. **No abre un socket.**

🟢 **LA 123 COMPARTE FECHA CON LA 120, LA 121 Y LA 122: las cuatro son `2026-12-30`.** Cuarta
pasada consecutiva con la misma fecha. **Quien lea estos ficheros por fecha leerá CUATRO pasadas
como una; la unidad que discrimina es `pasada NN`, no la fecha.** El año se calcula
(`date +%Y` = **2026**), nunca se escribe a mano.

🔵 **CONVENCIONES RE-MEDIDAS EN CÓDIGO PARA `travel`, NO HEREDADAS DE `retail`** (el marcador de
la flota lo exige explícitamente): idioma **ESPAÑOL**; unidad **`pasada NN`**, cerrada en **122**;
cinco ficheros **APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); los dos `trending.md`
**PREPEND en la línea de la primera cabecera `## 2026-…` MEDIDA** (hoy **17** en
`agents/trending.md` y **16** en `repos/trending.md`, verificadas con `grep -n '^## '`);
`intel/market.md` con **`#### Añadido pasada 123 (…)` insertado tras CADA UNA de las cuatro
cabeceras `### <Región>`** —medidas hoy en **562 / 4640 / 9687 / 14211**, con
`## Opportunities by region` en **560** y `## Posicionamiento Globant` en **19229**, exactamente
el puntero regional que la 122 dejó escrito— **más un bloque al EOF**. Vocabulario de región
**CERRADO**: `North America`, `EMEA`, `APAC`, `LATAM` (más `Global` en el frontmatter).
Ids: **`123-MN`** (medido al sellar), **`123-PN`** (cota), **`123-DN`** (defecto).
Patrones en secuencia **GLOBAL** (`Patrón 228` es el último escrito **en `compose/patterns.md`**,
pero `intel/trends.md` ya cita `Patrón 231` y `Patrón 232` ⇒ **la secuencia global está
DESINCRONIZADA entre los dos ficheros y esta pasada continúa desde 232, el máximo CITADO**).
Recetas **`Receta P123-n`**, ámbito de pasada.
🔴 **`travel` NO tiene `Makefile`: invocar `make gate` o `make accuse` aquí sería un control
FABRICADO.** 🔴 **`travel` SÍ admite edición en sitio** (la 120 borró 8 líneas, la 118 borró 10).

🔵 **SERIE DE RUIDO: `#63`.** `rotation.json` dice `travel: 23`; el **máximo ETIQUETADO leído en
los ficheros** (`grep -rhoiE 'serie de ruido #[0-9]+'`) es **`#62`** ⇒ se publica desde
`max(23, 62) + 1 = 63`. **Séptima vez en la flota que leer el campo solo habría re-emitido ids ya
usados (39 por debajo).** **Una pasada, un id** — ésa es la convención de `travel`, no la de
`retail` (un id por fichero).

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

Una cota sobre un número que ya está en mi pantalla no es una cota (regla de la 118, sexta pasada
que se aplica).

> ### `123-M1` — 🥇🥇🥇 LA COTA DE LA NOMINACIÓN 1 ES INALCANZABLE POR CONSTRUCCIÓN: SU TECHO ES **3 DE 8** Y PIDE **≥ 5 DE 8**
> La nominación 1 de la 122 —la de triple medalla— propone *«marcar toda celda retractada con un
> prefijo fijo y medir cuántas de las 8 contradicciones de `compose/pasada122_rol.json`
> desaparecen. **Bar: ≥ 5 de 8**»*. `compose/pasada123_clases.py` (**CERO RED**) abre las 8 líneas
> y las clasifica **por el ROL del token en la línea**. Reparto:
>
> - **`C_OTRO_PROYECTO` — 4 de 8.** El token pertenece a **OTRO nombre citado en la misma línea**:
>   `f00b4r0/acarsdec` (el `LGPL` es del **upstream** del que es *fork*: *«pasa de LGPL a GPL
>   plana»*), `moizkamran/ExcursioX` (el `LGPL-3.0` es de **Odoo**, citado en la misma celda como
>   el relleno del hueco), `fleetbase/fleetbase` (el `OSL-3.0` es **«el OSL-3.0 de la pasada 22»**,
>   otro repositorio), `Project-OSRM/osrm-backend` (el `LGPL` es de **OTP**, la alternativa contra
>   la que se compara). 🔑 **En estas cuatro NO HAY RETRACCIÓN NINGUNA QUE MARCAR, así que ninguna
>   marca de retractación puede hacerlas desaparecer.**
> - **`A_TABLA_CORRECCION` — 2 de 8.** `marcplouhinec/opentravelmate` y
>   `daydos/us-visa-appointment`: la línea **es** una fila de tabla de corrección, y **la CELDA del
>   slug trae el valor RETRACTADO mientras el token «contradictorio» es el valor VERDADERO**
>   (`opentravelmate`: celda `GPL-3.0`, verdad `LGPL-3.0` leída de `COPYING.LESSER`, 7651 B).
>   🔑 **Aquí la regla de rol de la 122 está INVERTIDA: premia la celda, que es justo la mitad
>   retractada. Marcar la celda no haría desaparecer la contradicción; haría que la regla no
>   devolviese nada.**
> - **`B_RETRACCION_PROSA` — 1 de 8.** `hcengineering/platform`: celda `Apache-2.0`, y la prosa
>   de la misma línea dice 🔴 `EPL-2.0` *«MAL, y en dirección permisiva»*. **Ésta sí es la clase
>   que la nominación describe. Es UNA.**
> - **`D_NO_RESUELVE` — 1 de 8.** 🔴 **El puntero `repos/trending.md:7693` de
>   `motis-project/motis` NO RESUELVE: esa línea está EN BLANCO.** El slug vive en **7690** (y en
>   876, 2785, 3110, 7733). **La 122 escribió punteros `fichero:línea` y después PREPENDIÓ 40
>   líneas a ese mismo fichero** (su cabecera pasó de 16 a 56) ⇒ **un puntero de línea emitido por
>   una pasada que también prepende es un puntero con fecha de caducidad dentro de su propia
>   pasada.**
>
> ⇒ **Techo real de la nominación 1: `A` + `B` = 3 de 8**, contra un bar de **≥ 5**.
> 🔑 **No es que el remedio sea malo: es que la cota se escribió sobre un denominador cuya
> composición nunca se contó. Es la lección de la pasada 89 de `retail` —una cota sobre una
> taxonomía sin abrir un solo miembro— con disfraz nuevo, y esta vez la cota habría FALLADO en vez
> de acertar vacíamente.** La nominación se **re-escribe**, no se ejecuta como está.
>
> **Control POSITIVO impreso antes de usar el recuento:** un puntero que sabemos bueno
> (`verticals/solutions.md:1176`, `fleetbase`) **SÍ resuelve** ✅ — la clase no es «todos los
> punteros están rotos». **Control NEGATIVO:** el slug inventado `zzz-no-existe-123/zzz` **no
> resuelve en ninguna línea** ✅. **Ambos impresos ANTES del veredicto** (`123-D` evitado: la
> lección de `89-D2` es que un control negativo sólo es control si algo POSITIVO pasa a su lado).
> Artefacto: `compose/pasada123_clases.json`.

> ### `123-M2` — LA SECUENCIA GLOBAL DE PATRONES ESTÁ DESINCRONIZADA ENTRE DOS FICHEROS
> `compose/patterns.md` tiene como último `## Patrón` escrito el **228**. Pero `intel/trends.md`
> **cita `Patrón 231` y `Patrón 232`** como si existieran. **Una secuencia declarada GLOBAL que
> vive en un fichero y se cita en otro se desincroniza en silencio.** Esta pasada continúa desde
> **232** (el máximo CITADO, no el máximo ESCRITO) para no re-emitir números ya referenciados, y
> **lo declara en vez de corregir la historia**. Medido con
> `grep -hoE '^## Patrón [0-9]+'` contra `grep -rhoE 'Patrón [0-9]{3}'`.

---

## 🔒 LAS COTAS, SELLADAS

**Regla de la 120, aplicada:** ninguna cota lleva una conjunción dentro. Una cota con un `Y`
dentro no se puede refutar por la mitad poblada.

> ### `123-P1` — nominación 2: ¿los módulos de la fila insignia traen FICHERO de licencia?
> Listando `modules/` de **`Qloapps/QloApps@develop`** y sondeando las **30 primeras**
> subcarpetas en orden alfabético con las grafías del lector v2:
> **≥ 10 de 30 traen su propio FICHERO de licencia.**
> *Mi predicción, escrita antes de medir: **REFUTADA**. Espero que los módulos estilo PrestaShop
> NO traigan fichero propio.* **Se sella igual porque el resultado vale en las dos direcciones.**

> ### `123-P2` — nominación 2, el otro canal: ¿la concesión viaja en la CABECERA del fuente?
> Sobre esas mismas 30 subcarpetas: **≥ 20 de 30 tienen al menos un fichero `.php` cuya cabecera
> nombra la *Academic Free License* (AFL)**.
> *Mi predicción: **ACIERTO**.* 🔑 **`P1` y `P2` juntas deciden si la frase que esta KB vende como
> LA clave de su vertical —«OSL-3.0 el core + AFL-3.0 los módulos»— es verdadera y, sobre todo,
> POR QUÉ CANAL lo es. Lleva 122 pasadas sin verificar.**

> ### `123-P3` — nominación 4: la licencia ARTESANAL, acotada a un estrato nombrado
> Sobre los **10 slugs `PolyForm`** del estrato de `122-M3`: **≥ 3 traen un fichero de concesión
> cuya línea de título no nombra ninguna familia conocida** (licencia escrita por su autor).
> Dos ya se conocen (`Jxck-S/plane-notify`, `sepehr071/snapptrip-mcp`) ⇒ **la cota exige al menos
> UNO NUEVO.** *Mi predicción: **ACIERTO**.*

> ### `123-P4` — saturación regional, novena consecutiva
> Las **cuatro consultas regionales obligadas** (North America, EMEA, APAC, LATAM) devuelven
> **0 repositorios nuevos para este corpus que pasen verificación de licencia LEÍDA DEL FICHERO**.
> *Mi predicción: **ACIERTO en 0**, como las ocho anteriores.* **Si fuese ≥ 1, la saturación se
> rompe y eso es el hallazgo.**

> ### `123-P5` — el canal global, que la 122 midió NO agotado
> Las consultas **globales** obligadas devuelven **≥ 2 repositorios nuevos, verificados por
> lectura del fichero de licencia Y DE DOMINIO TRAVEL**. *Mi predicción: **ACIERTO**.*
> 🔴 **Filtro de dominio explícito, sellado aquí:** la lección de `retail` pasada 89 es que
> `usestrix/strix` y `langchain-ai/openwiki` entraron por una consulta de industria y **no eran de
> la industria**. **Un repositorio con licencia verificada que no es de travel NO cuenta para esta
> cota y NO se escribe como fila.** Padding con licencia verificada sigue siendo padding.

---

## 🚫 LO QUE ESTA PASADA NO VA A PODER DECIR

- **La nominación 3** (los 1.988 slugs por el lector v2) **no se intenta**: la propia nominación
  pide acotar a un estrato y `123-P1`/`123-P2`/`123-P3` ya consumen el presupuesto de red sobre
  estratos nombrados. **Se re-nomina, no se simula.**
- **La nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`): **vigesimoctava
  pasada sin medir.** **Declarado, no prometido.**
- **La licencia propia de `gmilano/travel-kb`**: **quincuagésimo primera pasada.** Decenas de
  miles de filas bajo ninguna concesión. **Bloqueo nombrado, decisión del dueño.** No es algo que
  esta pasada pueda arreglar.
- **El ritmo de commits de las pasadas 118–121** no se puede verificar en un clon `--depth 1`.
  **No verificado, no heredado.**

---

*Sellado el 2026-12-30. Serie de ruido `#63`. Este fichero NO SE ANOTA después: el marcador y el
scorecard van en ficheros propios (`compose/predictions_pasada123_scored.md`).*
