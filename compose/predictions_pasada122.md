# Sobre de predicciones — pasada 122 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`,
ANTES del primer `git ls-remote` sobre un repositorio de TERCEROS y ANTES del primer byte de
`raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `git clone` de `gmilano/travel-kb` **primero**, sin
`add_repo` previo; el clon de lectura salió solo. **El `add_repo(access:push)` queda declarado como
pendiente para el momento del empuje, no para el del sello.** **Cero búsquedas, cero
`search/repositories`, cero `ls-remote` de terceros, cero `raw` antes de esta línea** — y a
diferencia de la 121, esta pasada **no hizo verificación de capacidad del entorno antes de sellar**,
así que aquí sí se declara **CERO RED ABSOLUTA hasta esta línea**. Si el entorno resulta estar
bloqueado, las cotas de red se declararán **NO MEDIBLES**, no se reinterpretarán.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `grep -n`, `wc`,
`ls`, `git log`, `git show --numstat`) el marcador y el sobre de la 121, las cabeceras y colas de los
ocho ficheros de contenido, las **nominaciones para la 122** al final de `intel/trends.md`, el
`rotation.json` de la flota, el módulo `compose/lector_concesion_mod.py`, el instrumento de inserción
`compose/pasada121_insercion.py` y su artefacto, y `compose/pasada121_prosa_sin_url.json`. Se
escribieron y se corrieron **dos** instrumentos propios con `python3 -I`:
`compose/pasada122_sombra.py` y `compose/pasada122_estrato.py`. **Ninguno abre un socket.**

🟢 **LA 122 COMPARTE FECHA CON LA 120 Y LA 121: las tres son `2026-12-30`.** Tercera pasada
consecutiva con la misma fecha. **Quien lea estos ficheros por fecha leerá TRES pasadas como una; la
unidad que discrimina es `pasada NN`, no la fecha.** El año se calcula (`date +%Y` = **2026**).

🔵 **CONVENCIONES RE-MEDIDAS EN CÓDIGO PARA `travel`, NO HEREDADAS DE `retail`:** idioma
**ESPAÑOL**; unidad **`pasada NN`** (cerrada en **121**); ritmo de **tres commits**
(`sello:` → `ingest:` → `marcador:`), verificado en `git log` para las pasadas 118–121; cinco
ficheros **APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`,
`compose/patterns.md`, `intel/trends.md`); los dos `trending.md` **PREPEND en la línea de la primera
cabecera `## YYYY-MM-DD` MEDIDA** (17 y 16 en la 121); `intel/market.md` con **`#### Añadido pasada
NN` insertado tras CADA UNA de las cuatro cabeceras `### <Región>`** (vocabulario CERRADO) **más un
bloque al EOF con el puntero regional**; ids **`122-MN`** (medido al sellar), **`122-PN`** (cota),
**`122-DN`** (defecto); patrones en secuencia **GLOBAL** (`Patrón 228` es el último escrito); recetas
**`Receta P122-n`**, ámbito de pasada. 🔴 **`travel` NO tiene `Makefile`: invocar `make gate` aquí
sería un control FABRICADO.** 🔴 **Y `travel` SÍ admite edición en sitio**: la 120 borró 8 líneas y
la 118 borró 10 en los ocho ficheros (`git show --numstat`), así que la nominación 3 —editar filas—
es ejecutable y no sólo narrable.

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

Una cota sobre un número que ya está en mi pantalla no es una cota (regla de la 118, quinta pasada).

> ### `122-M1` — 🔴 LA NOMINACIÓN 2 NO ES EJECUTABLE COMO ESTÁ ESCRITA: LOS CUERPOS NO ESTÁN ARCHIVADOS
> La nominación 2 de la 121 dice textualmente *«Es un fichero y cero red: **los cuerpos están en los
> artefactos**»*. **Es falso, y se comprueba sin red:** `grep -l '"cuerpo"' compose/*.json` devuelve
> **3 ficheros**, ninguno con texto de concesión completo, y el único campo de cuerpo que el lector
> archiva es **`primera_linea`, truncada a 90 caracteres**, presente en **4 artefactos** con
> **27 registros en total**. 🔑 **No hay un solo cuerpo de licencia completo guardado en esta KB:
> `lector_concesion_mod.py` devuelve `familia`, `bytes` y `primera_linea`, y DESCARTA el texto.**
> ⇒ **la mitad «medir cuántos veredictos cambian» EXIGE RED**, y por eso es `122-P1`/`122-P2` y no
> una medida de sello. **Lo que sí se salva: `primera_linea` ES la línea de título, así que el
> arreglo propuesto se puede probar sobre los 27 registros archivados sin red —pero 27 registros no
> son el corpus, y decirlo es la medida.**

> ### `122-M2` — 🥇🥇🥇 EL LECTOR NO PUEDE DEVOLVER CUATRO FAMILIAS, Y ESTA KB PUBLICA 296 OCURRENCIAS DE EXACTAMENTE ESAS CUATRO. CERO RED: SE LEE EL MÓDULO, NO EL CORPUS.
> `compose/pasada122_sombra.py` deriva la taxonomía del **FLUJO DE CONTROL** de
> `lector_concesion_mod.py` (método de la pasada 89 de `retail`, el único que funcionó allí), sin
> abrir un solo cuerpo. `FAMILIAS` tiene **21 entradas / 19 familias distintas**, `familia()` devuelve
> el **PRIMER** match sobre los **primeros 8.000 caracteres**, y de ahí salen dos clases:
>
> **(A) SIN ENTRADA — no devolvibles jamás: `OSL`, `AFL`, `EPL`, `PolyForm`.**
> Y el corpus publica, con etiqueta semántica anclada a palabra: **`OSL-3.0` 136 ocurrencias**,
> **`PolyForm*` 125**, **`AFL-3.0` 14**, **`EPL-2.0`+`EPL-1.0` 17**, `SSPL-1.0` 2, `Zlib` 1 ⇒
> **296 ocurrencias publicadas que el propio lector de esta KB no puede confirmar ni desmentir.**
> 🔑 **Entre ellas está la pieza más citada del vertical: `Qloapps/QloApps` (14.500★) es
> «OSL-3.0 el core + AFL-3.0 los módulos», y esa asimetría —que esta KB vende como *la clave* en
> `verticals/solutions.md`— es INVERIFICABLE con su propio instrumento. Las dos familias faltan.**
>
> **(B) SOMBREADAS — el pariente está ANTES en la lista de prioridad:**
> `LGPL` (índice 15) tras `GPL-3.0` (13) y `GPL-2.0` (14) · `EPL` (sin índice) tras `GPL-2.0` (14) ·
> `EUPL` (índice 16) tras `MPL-2.0` (11), `AGPL-3.0` (12), `GPL-3.0` (13) y `GPL-2.0` (14).
> 🔑 **La ley, que generaliza `Patrón 226`: toda licencia DERIVADA nombra a su pariente en su propio
> texto, y `familia()` devuelve el primer match ⇒ una derivada se lee como su pariente siempre que el
> pariente esté antes en la lista. `Patrón 226` (la EPL leída como GPL-2.0, cobrada en Huly, 28.409★)
> no es una rareza: es UN MIEMBRO de una clase de tres que el módulo exhibe por construcción.**
> **Control positivo impreso antes de usar el recuento: `MIT`, `Apache-2.0`, `GPL-3.0` y `AGPL-3.0`
> SÍ tienen entrada propia ✅ — la clase no es «todo está roto».**

> ### `122-M3` — EL ESTRATO DEL SONDEO, NOMBRADO ANTES DE SONDEARLO: 71 SLUGS
> `compose/pasada122_estrato.py` extrae los slugs que esta KB publica con una familia de la clase (A)
> o (B): **71 slugs distintos**, y **644 líneas con familia y SIN URL quedan descartadas** por
> `87-D1`/`89-D7` (`owner/repo` y `dir/fichero.md` son la misma forma; el slug se toma **sólo** de
> `github.com/<owner>/<repo>` en la MISMA línea). Reparto: **EUPL 29 · LGPL 26 · PolyForm 10 ·
> OSL 4 · EPL 2**.
> 🔑 **Y el reparto es una lectura regional por sí solo: el estrato EUPL es la capa de sector público
> de EMEA de esta KB (`entur` ×5, `eurostat` ×2, `eu-digital-identity-wallet` ×3, `eurocontrol`,
> `SEMICeu`, `ec-europa`, `ConnectingEurope`) y el estrato LGPL es su núcleo de ruteo
> (`odoo/odoo`, `OpenTripPlanner`, `Project-OSRM/osrm-backend`, `motis-project/motis`,
> `GIScience/openrouteservice`). Las dos familias que el lector sombrea son las dos capas que esta
> KB más recomienda.**

---

## 🎯 LAS COTAS SELLADAS

**La muestra de `122-P1`/`122-P2` se FIJA AQUÍ, 20 slugs nombrados, para que no se pueda re-elegir
después de ver los cuerpos** (`89-D5`: un instrumento más estrecho que su cota no puede puntuarla):

```
OSL (3)      Qloapps/QloApps · fleetbase/fleetbase · webkul/hotelcommerce
EPL (2)      hcengineering/platform · Henningzen/clj-transmodel
PolyForm (4) Jxck-S/plane-notify · MikkoParkkola/trvl · sepehr071/snapptrip-mcp · mater1996/travel-planning
EUPL (6)     entur/tiamat · eurostat/eurostat-map · eu-digital-identity-wallet/eudi-app-android-wallet-ui
             eurocontrol/pybada · SEMICeu/sdep · ConnectingEurope/eInvoicing-EN16931
LGPL (5)     odoo/odoo · OpenTripPlanner/OpenTripPlanner · Project-OSRM/osrm-backend
             motis-project/motis · GIScience/openrouteservice
```

**VERDAD DE REFERENCIA, DEFINIDA ANTES DE LEER: la LÍNEA DE TÍTULO del fichero de concesión
realmente descargado** (primeras 3 líneas no vacías). No la afirmación de esta KB, no el campo
`license` de la API, no mi memoria. **Si la línea de título no nombra familia alguna, el cuerpo sale
del denominador y se dice cuántos salieron.**

### `122-P1` — EL SOMBREADO ES REAL Y MAYORITARIO
Corriendo el lector **SELLADO** (`lector_concesion_mod.py` tal cual, sin tocar) sobre los cuerpos
descargados de los 20, **≥ 12 de 20 (60 %) devuelven una familia que CONTRADICE su propia línea de
título** (contando `None` como contradicción **sólo** cuando la línea de título sí nombra familia).
🔴 **Puede fallar y se espera que pueda: `EUPL` es el grupo más grande (6 de 20) y `familia()`
trunca a 8.000 caracteres, así que si el apéndice de la EUPL —que es donde nombra a la MPL y a la
GPL— cae MÁS ALLÁ del byte 8.000, los seis se clasifican BIEN y la cota se queda en ~6 de 20.**
**Esa es la razón exacta por la que la cota se sella en 12 y no en 6.**

### `122-P2` — EL ARREGLO CORRIGE SIN ROMPER
Un lector corregido que (1) resuelve la familia desde la **LÍNEA DE TÍTULO** antes que desde el
cuerpo, (2) **añade entradas propias para `OSL`, `AFL`, `EPL`, `PolyForm`, `SSPL`, `CDDL`,
`Artistic` y `Zlib`**, y (3) sólo cae al cuerpo si el título no nombra nada, alcanza
**≥ 16 de 20 correctos** **Y** **0 regresiones** sobre un control positivo de **≥ 8 cuerpos**
que el lector sellado ya acertaba (MIT / Apache-2.0 / BSD / ISC / AGPL-3.0 / GPL-3.0).
🔴 **La conjunción es deliberada y la segunda mitad es la que puede refutarla: `120-P4` enseñó que
una cota con una conjunción dentro y una mitad ya poblada NO PUEDE fallar. Aquí el control positivo
NO está poblado al sellar: se descarga después.**

### `122-P3` — EL DENOMINADOR DE LA NOMINACIÓN 1 ESTÁ INFLADO
La 121 publicó **41 afirmaciones `Nombre (LICENCIA)` sin URL, con 11 de ruido declarado** ⇒ ~30. Al
re-derivarlas con un operador que exija que el nombre **resuelva a un nombre de repositorio** (fuera
los tokens que son la licencia misma — `The MIT License`, `Copyleft`, `COPYLEFT` — y los sustantivos
comunes — `Server`, `COVID`, `Caro`, `Elegir Kamra`, `Verlustmeldung`), **el denominador real es
≤ 20 de 41.** 🔴 **Cero red.** Puede fallar: si quedan 21+, el ruido estaba sobre-declarado.

### `122-P4` — LAS AFIRMACIONES SIN URL FALLAN, Y EN DIRECCIÓN PERMISIVA
De las afirmaciones reales de `122-P3` que se resuelvan a un slug y cuyo fichero se lea,
**≥ 2 resultan EQUIVOCADAS**, y **≥ 1 de las equivocadas lo es en dirección PERMISIVA** (la KB
afirma una licencia más permisiva que la que el fichero concede). **Huly ya cuenta como 1 de 1 en la
muestra de 3 de la 121, así que la cota exige al menos uno NUEVO.**

### `122-P5` — LOS DOS CANALES OBLIGADOS, PUNTUADOS POR SEPARADO
La pasada 89 de `retail` midió que el canal regional está saturado y el global no, y que
**demotarlos juntos fue el error de seis pasadas**. Aquí se sellan como **dos veredictos**:
- **`122-P5a` (regional):** las **cuatro** consultas `AI travel {región} 2026 adoption regulation
  players` devuelven **0** repositorios nuevos para este corpus que sobrevivan a verificación
  (existencia + licencia leída del fichero). **Octava saturación regional consecutiva si acierta.**
- **`122-P5b` (global):** las cuatro consultas globales devuelven **≥ 1** repositorio nuevo
  verificado. 🔴 **Y la regla que `retail` compró caro: un repositorio con licencia verificada que
  NO ES DE TRAVEL sigue siendo relleno y NO se escribe como fila.**

### `122-P6` — `Patrón 228` AL ESTRATO NOMBRADO
`git ls-remote --heads` sobre los **71** slugs de `122-M3`: **≥ 2 resuelven a un juego de cabezas
que no contiene NI `main` NI `master`** (`etalab` con 12 cabezas y `apache/ofbiz-framework` con
`trunk` son los dos ya conocidos, y **ninguno de los dos está en los 71**, así que la cota exige dos
NUEVOS). 🔴 **Puede fallar: 71 slugs mayoritariamente institucionales podrían ser todos `main`.**

---

## 📌 LO QUE ESTA PASADA SE OBLIGA A HACER Y **NO** SELLA COMO COTA

**La nominación 3 (reescribir las 20 afirmaciones de «ausente en N rutas» con la N correcta) se
EJECUTA, no se predice.** `Patrón 224` dice que explicar la corrección no basta: hay que **editar las
filas**, y `122-M1` confirma que `travel` admite edición en sitio. **Una cota sobre un número que yo
mismo produzco editando no es una cota** — se reportará como acción con su `git diff`, no como
acierto.

**Serie de ruido: `#62`.** 🔴 **El id NO se lee del campo de flota: `rotation.json` dice
`travel: 23` y el máximo ETIQUETADO leído en los ficheros es `#61` ⇒ se publica desde
`max(23, 61) + 1 = 62`.** **Sexta vez en la flota que el campo solo habría re-emitido ids ya usados
(39 por debajo).** Una pasada, un id.
