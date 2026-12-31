# Sobre sellado — pasada 144 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera sonda, de la primera búsqueda y de la primera
edición de celda.** **No se anota después.** La comprobación es
`git diff <sha-del-sobre> -- compose/predictions_pasada144.md` = vacío, verificada antes y después
del commit de contenido y citada en el marcador.

## Convenciones de `travel` MEDIDAS EN CÓDIGO (no copiadas de `retail`)

Idioma **español**. Unidad **`pasada NN`**, cerrada en la **143** (`compose/predictions_pasada143_scored.md`).
`compose/patterns.md` lleva **`## Patrón NNN` en secuencia GLOBAL** — máximo local leído con
`grep -ohE 'Patrón [0-9]+' *.md */*.md | sort -n | tail -1` = **306**, así que esta pasada empieza
en **307** — y además **`## Receta P{NN}-{n}` por pasada** (última: `P143-3`).
Los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
**16** (medidas con `grep -n 'pasada 143'`). Los otros seis ficheros **APPEND al final**.
`intel/market.md` lleva `## Tamaño de mercado — addendum de la pasada NN`, luego
`## Oportunidades por región — pasada NN` con **cuatro `###` (North America · EMEA · APAC · LATAM) y
NINGÚN `### Global`**, luego `## Pasada NN — lectura cruzada entre regiones` y
`### 🔧 Higiene de esta pasada`. Frontmatter de los 8: `industry: travel` · `region: Global` ·
`updated: YYYY-MM-DD`. Ids: cotas `144-Pn`, defectos `144-Dn`, huecos `144-Gn`.

**Serie de ruido: el campo `travel` de `rotation.json` lee `23`; el máximo local LEÍDO EN LOS
FICHEROS es `82`** (`grep -rhoE 'Serie de ruido #[0-9]+' | sort -n | tail -1`) — **59 ids por
debajo**, cuarta industria que cae en la trampa tras `gaming` (322), `enterprise` (30) y `media`
(568). Se publica desde **max(23, 82) + 1 = #83**. 🔴 **Y se declara antes de medir nada: la pasada
143 NO emitió ningún id de la serie** (último emisor: la 142, `#82`, sello `8758f8e`); **esta pasada
no rellena el hueco, lo nombra.**

## Reglas heredadas que esta pasada aplica

1. **De `141-D1` (vía la 142): las zonas de ACIERTO y de REFUTADA cubren la RECTA ENTERA.** Ningún
   resultado puede caer en un hueco. Comprobado cota a cota abajo.
2. **De `Patrón 300` (nominación 5 de la 142): antes de numerar un patrón se mide si el canal ya
   está publicado en esta KB** (`grep` sobre `compose/patterns.md` + los ocho ficheros de contenido).
3. **De `Patrón 301` (la 143): el bar y la pregunta se escriben en dos líneas y se subraya el
   SUSTANTIVO de cada una antes de sellar.** Hecho cota a cota.
4. **De `Patrón 304` (la 143): un control sólo es un control si atraviesa LA RUTA QUE PRODUCE EL
   NÚMERO**, con guarda de forma (`NF != k`) que el reparto de campos no pueda falsificar.
5. **De `Patrón 305` (la 143): detrás de este proxy NO se lee la primera línea de `curl -sI`** —
   es el `CONNECT` del túnel. Se pide `%{http_code}`.

## 🔴 Lo que se leyó ANTES de sellar, declarado

Sólo **ficheros ya commiteados por pasadas anteriores**: `compose/code/p143-caducidad/clase143.json`
y `vocab143.json`, `compose/code/p142-reuse/censo142.json` y `censo142.py`, y las nominaciones de
`intel/trends.md:28937`. **Ninguna sonda de red y ninguna medición nueva.** Las poblaciones que
estas cotas usan **ya estaban contadas y no se vuelven a contar** (regla de la 143).

---

## `144-P1` — nominación 1: RE-ENUMERAR LA POBLACIÓN DE AUSENCIA CON REGLA DE PERTENENCIA. **CERO RED**

**Pregunta:** ¿cuántas *CELDAS* del censo de la 142 afirman de verdad ausencia **de su propio
sujeto**?
**Bar:** cuenta de *CELDAS* que pasan las tres condiciones. **El sustantivo de las dos líneas es el
mismo: CELDA.** (`Patrón 301` aplicado al propio sobre.)

Población: **las 300 celdas de `censo142.json`** (`filas_que_afirman_ausencia_y_traen_slug` = 292
filas, 300 celdas, 238 slugs distintos). **Ya contada.** Regla de pertenencia, escrita entera antes
de correr:

- **(a)** la línea empieza por `|` (ya en el censo);
- **(b)** el slug es el **SUJETO** de la línea — `143-D6`: una línea con dos slugs atribuía el
  veredicto a los dos. Sujeto := el primer slug que aparece dentro de la **primera** celda de la
  fila (el campo 1 tras partir por `|`); si la primera celda no trae slug, el primero de la fila;
- **(c)** el texto afirma ausencia **con frontera por la derecha** — `143-D5`:
  `sin\s+licencia\b(?!\s+(comercial|de\s+uso))` y análogos, de modo que *«No sin licencia
  comercial»* y *«sin licencia de uso»* **no cuenten**, porque afirman RESTRICCIÓN, no ausencia.

- **Cota sellada: `255` de las 300 celdas pasan la regla.**
- **ACIERTO `[245,275]` · REFUTADA `[0,244]` ∪ `[276,300]`.** Cobertura de `0` a `300`, sin hueco.
- **Obligación sellada:** se publica el **desglose por condición** — cuántas caen por (b) y cuántas
  por (c) por separado, y **la lista nominal de las que caen**. Un número agregado no es un
  denominador auditable. 🔴 **Si el desglose no se publica, la cota NO se puntúa como acierto**
  aunque el número caiga dentro.
- **Controles por la MISMA función de pertenencia, impresos ANTES del veredicto:** 2 positivos
  (`maicen/bim-guard` en `agents/top.md:2907`, celda de ausencia desnuda, **debe PASAR**;
  `Badfishdivers/dchq-core` en `verticals/solutions.md:2610`, **debe PASAR**) y 2 negativos
  (`alibaba-flyai/flyai-skill` en `agents/top.md:8090`, que es el **segundo** slug de una línea
  cuyo sujeto es otro — `143-D6` —, **debe CAER por (b)**; y una fila sintética
  `| x | github.com/gmilano/no-existe-144 | No sin licencia comercial |`, **debe CAER por (c)**).
  **Guarda de forma: toda fila parseada debe dar el mismo número de campos que su cabecera; las que
  no, se cuentan e imprimen aparte y no entran en el número** (`Patrón 304`).
- 🔴 **Trampa declarada: el censo de la 142 y el clasificador de la 143 usan DOS regex de ausencia
  distintas** (`censo142.py:AUSENCIA` vs `clase143.py:AUS`); por eso los 7 de clase C tienen
  `celdas_ausencia = 0` y aun así están en los 238. **Esta cota mide la regla NUEVA sobre la
  población de la 142, no reconcilia las dos regex viejas**, y se dice así.

## `144-P2` — nominación 2, PRIMERA MITAD: el SUSTANTIVO de la nominación. **CERO RED**

**Pregunta:** ¿cuántas **celdas** de ausencia tienen los **slugs** de clase B?
**Bar:** la nominación 2 dice literalmente *«RETIRAR LAS 9 CELDAS DE CLASE B»* y *«los 9 slugs están
nombrados con fichero y línea»*. **Son dos sustantivos distintos en una frase.** `vocab143.json`
clasifica **9 SLUGS** como `B_PATRON_294`; `clase143.json` da sus `refs_ausencia`.

- **Cota sellada: los 9 slugs de clase B suman `19` celdas de ausencia, NO 9.**
- **ACIERTO: exactamente `19`. REFUTADA: cualquier otro valor, incluido `9`.** Partición entera de
  la recta: todo entero ≥ 0 cae en una de las dos zonas.
- **Obligación sellada:** se publica la tabla **slug → nº de celdas → fichero:línea de cada una**,
  las 19 filas. **Y se declara de antemano de dónde sale el 9**: `MobilityData/gbfs` es clase A con
  el vocabulario heredado (`clase143.json`) y clase B con el ancho (`vocab143.json`), y aporta
  **8** de las 19. **Si la clase B se lee del fichero heredado el total es 11 y la cota queda
  REFUTADA; se leerá del ancho, que es el que la 143 PUBLICÓ (9 B · 1 A · 7 C).** Esto se sella
  ahora para que no se pueda elegir el fichero después de ver el número.
- 🔴 **Trampa declarada: esto NO acusa a la 143 de un error de cuenta.** Los dos ficheros son dos
  instrumentos y los dos están commiteados. Lo que se mide es que **la nominación arrastró «slug»
  a «celda»**, que es `Patrón 301` cometido dentro de una nominación.

## `144-P3` — nominación 2, SEGUNDA MITAD: RETIRAR las celdas EN SU SITIO. **CERO RED**

**Pregunta:** ¿se puede corregir una celda de ausencia **sin romper la tabla que la contiene**?
**Bar:** cuenta de *FILAS TOCADAS* que conservan su número de campos y pierden su token de ausencia.
**Cuatro pasadas han descrito `Patrón 294` y ninguna ha retirado una sola celda.**

- **Cota sellada: se retiran `19` de `19`, y las `19` filas conservan EXACTAMENTE su número de
  campos `|`.**
- **ACIERTO: 19 retiradas Y 0 filas con el recuento de campos alterado Y 0 tokens de ausencia
  supervivientes en las celdas tocadas.** **REFUTADA: cualquier retirada menos de 19, o ≥1 fila con
  el recuento alterado, o ≥1 token superviviente.** Partición entera.
- **Obligación sellada:** la verificación se hace con un `awk -F'|' '{print NF}'` sobre **la misma
  línea antes y después**, y el diff se publica con `git diff --stat` de los tres ficheros; **las
  retiradas no borran la fila: sustituyen el veredicto por la familia YA PUBLICADA en otra celda del
  mismo slug, con la referencia `fichero:línea` de dónde salió.** 🔴 **Retirar una celda sin citar
  de dónde viene la familia que la sustituye es cambiar un dato sin fuente, y eso es peor que la
  celda caducada.**
- 🔴 **Trampa declarada: `MobilityData/gbfs` tiene `familias_ya_publicadas = []` en
  `clase143.json`** — su familia sólo aparece con el vocabulario ANCHO (es un feed, `CC-BY`/`CC0`,
  `Patrón 302`). **Si sus 8 celdas no tienen familia citable sin red, NO se retiran y la cota queda
  REFUTADA.** Se dice ahora, antes de abrir el fichero.

## `144-P4` — nominación 4: la OBLIGACIÓN DE PRODUCTO al lado del repo. **CERO RED**

**Pregunta:** ¿alguna fila entregable **dice** la obligación de producto que su licencia impone?
**Bar:** cuenta de *FILAS* que citan un repo con familia de obligación **y** enuncian la obligación.
La nominación afirma *«ninguna celda de esta KB lo dice»*. **Se mide, no se repite.**

Familias con obligación de PRODUCTO (lo que el cliente ve, no el código): `CC-BY*` y `CC-BY-SA*`
(atribuir en la UI), `ODbL` y `ODC-BY` (compartir la base derivada / atribuir la fuente de datos),
`AGPL-3.0` (entregar fuente al usuario de red), `OSL-3.0`, `EUPL-1.2`, `MPL-2.0` (fuente del
fichero modificado). **`CC0`, `PDDL` y `Unlicense` NO entran: no imponen obligación.**

- **Cota sellada: `0` filas enuncian la obligación.**
- **ACIERTO `0` · REFUTADA `≥1`.** Partición de la recta.
- **Obligación sellada (y es la parte que vale, no el veredicto):** se publica **el DENOMINADOR** —
  cuántas filas entregables citan hoy un repo de familia con obligación, por fichero y por familia —
  **y se entrega la columna de obligación para las filas de las tablas principales**, no un
  apéndice (`Patrón 294`). 🔴 **Si el denominador no se publica, la cota no se puntúa**, porque
  «ninguna lo dice» sin denominador es una frase, no una medida.
- 🔴 **Declarado antes de medir: un `0` aquí NO ENSEÑA NADA por sí solo** — es la predicción trivial
  de que una KB que nunca escribió una columna no la tiene. Se sella porque **obliga a producir el
  denominador y la columna**, igual que `143-P6` sacó su valor de la obligación y no del bar.

## `144-P5` — nominación 5: ¿`SIN CONCESIÓN` y `PROPIETARIO`, sinónimos u opuestos? **CERO RED**

**Pregunta:** ¿cuántas **celdas** enfrentan los dos veredictos a la vez?
**Bar:** cuenta de *CELDAS* donde casan a la vez el vocabulario de ausencia y un token propietario.
`travel` 143 los lee como la misma respuesta operativa (`prhost/fnrh-sdk`); `retail` 89 escribió que
son **opuestas**. **Dos industrias, dos lecturas, ninguna medición.**

- **Cota sellada: `4` celdas** de los 8 ficheros de contenido casan **a la vez**
  `(ausencia con frontera por la derecha)` y `(PROPIETARIO|PROPRIETARY|All rights reserved|Todos los
  derechos reservados)`.
- **ACIERTO `[1,12]` · REFUTADA `0` ∪ `[13,∞)`.** Cobertura entera de los enteros ≥ 0, sin hueco.
- **Obligación sellada:** se publica **la decisión de estudio para cada una de las dos respuestas en
  una tabla de dos columnas** (¿se puede entregar al cliente? ¿se puede pedir licencia? ¿se puede
  reemplazar?). 🔴 **La pregunta «sinónimos u opuestos» NO la contesta el conteo: la contesta si la
  decisión cambia.** Si las dos columnas salen idénticas, son sinónimos operativos y `retail` 89 está
  equivocada **para un estudio**; si difieren en una sola fila, son opuestas. **El conteo es el
  denominador; la tabla es la respuesta.**

## `144-P6` — nominación 8: ESPAÑOL Y PORTUGUÉS en el vocabulario. **CERO RED. Cuarta pasada pidiéndolo**

**Pregunta:** ¿cuántas celdas cambian de veredicto al añadir las grafías iberoamericanas?
**Bar:** cuenta de *CELDAS* que hoy no nombran familia y que sí la nombran con el vocabulario
ampliado con `PROPIETARIO`, `TODOS LOS DERECHOS RESERVADOS`, `Licencia Pública General`,
`Licença Pública Geral`, `Domínio Público`, `Todos os direitos reservados`.

- **Cota sellada: `12` celdas** cambian de «no nombra familia» a «nombra familia».
- **ACIERTO `[3,40]` · REFUTADA `[0,2]` ∪ `[41,∞)`.** Cobertura entera, sin hueco.
- **Obligación sellada:** el resultado se cruza con **la región de la fila**. La nominación afirma
  que *«todo resultado de familia sobre repos iberoamericanos está sesgado hacia `SIN CONCESIÓN`»*;
  **si las celdas que cambian NO son de repos iberoamericanos, el sesgo afirmado tres pasadas
  seguidas no existe y se retira la nominación.** Se dice ahora.

## `144-P7` — las 4 consultas REGIONALES (DECIMOQUINTA prueba de saturación)

- **Cota sellada: `0` repositorios de `github.com` NUEVOS** (no presentes ya en una fila de los 8
  ficheros de contenido) devueltos por las 4 consultas regionales
  (North America · EMEA · APAC · LATAM).
- **ACIERTO `0` · REFUTADA `≥1`.** Partición de la recta.
- 🔴 **Declarado ANTES de medir: esta cota ha acertado CATORCE veces seguidas y por sí sola NO
  ENSEÑA NADA.** Se sella porque el prompt manda correr las consultas. **Si acierta, el marcador lo
  contará como acierto de trámite, como hizo la 143.**
- **Obligación sellada (lo único nuevo que puede dar este canal): si una región devuelve CERO
  resultados relevantes, se ESCRIBE ESO explícitamente en `intel/market.md`**, con la consulta
  literal al lado. El prompt de ingesta lo exige — *«un hueco informado es información; el silencio
  parece cobertura»*— y es la parte que un acierto de trámite sí puede entregar.
- **Controles de presencia (`grep -F` sobre los 8 ficheros), impresos antes del veredicto:** 2
  positivos (`Qloapps/QloApps`, `public-transport/transitous` → `>0` celdas) y 2 negativos NUEVOS de
  esta pasada (`gmilano/no-existe-144-alpha`, `fictional-org/repo-inventado-144` → `0` celdas).

## `144-P8` — las 4 consultas GLOBALES

- **Cota sellada: `0` repositorios NUEVOS Y DE TRAVEL.** Un repo nuevo que no sea de travel **no
  cuenta como acierto ni como refutación: se declara y NO se escribe fila.** Rellenar con una
  licencia verificada al lado sigue siendo relleno (`89-P5` de `retail`, la 140 de ésta).
- **ACIERTO `0` · REFUTADA `≥1`.** Partición de la recta.
- **Obligación sellada:** se publica el conteo de celdas de CADA slug devuelto, para que
  «recirculación» sea un número y no un adjetivo.

---

## Lo que esta pasada NO va a hacer, dicho antes de empezar

- **La nominación 3 de la 142 (ancla con alcance de encabezado) NO se corre**, tercera pasada. Esta
  pasada elige **ejecutar** las nominaciones 1, 2, 4, 5 y 8 —cinco ejes, todos cero red— en vez de
  tocar seis. **Sigue ABIERTA con su bar intacto, y se dice que no se corrió, no que se cerró.**
- **La nominación 6 (cabecera SPDX como canal propio) NO se corre**, por la misma razón que dio el
  sobre de la 143: exige adivinar la ruta del fichero de entrada de 238 repositorios y **la ausencia
  de una ruta adivinada no es la ausencia de una cabecera**.
- **La nominación 1 de la 140 (canal de negación sobre toda la flota) sigue INEJECUTABLE:**
  `gh api repos/{slug}` → **403** para las otras once KBs. **Sexta pasada que lo declara.**
- **Las nominaciones 7 (corregir el prompt de ingesta), 9 (licencia propia del repositorio) y 11
  (el bloqueo de rotación) no son medibles desde dentro de una pasada: son permiso de escritura del
  dueño.** Se vuelven a declarar **con su medición al lado**, que es lo único que una pasada puede
  hacer con ellas.
- 🔴 **Esta pasada EDITA celdas publicadas por primera vez en la historia de esta KB** (`144-P3`).
  **No borra ninguna fila.** Si una retirada exige una familia que no está citable sin red, la celda
  se deja en pie y se declara.
