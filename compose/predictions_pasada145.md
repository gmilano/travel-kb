# Sobre sellado — pasada 145 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera sonda y de la primera búsqueda.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada145.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` ni de `media`. Medidas en este repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **144** (`git log -1`).
- rama de `gmilano/travel-kb` = **`main`**; **NO hay `Makefile`** (`make gate` / `make accuse` son de `media`).
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-'` → la cabeza de la 144 está exactamente ahí; **son distintas: una línea
  de intro de diferencia**).
- los otros seis ficheros **APPEND al final**: `## Pasada 145 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 145) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 146`.
- `intel/market.md`: `## Oportunidades por región — pasada 145 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, luego `## Pasada 145 — lectura cruzada
  entre regiones` y `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local leído con
  `grep -hoE '^## Patrón [0-9]+'` = **309**) y **`## Receta P145-{n}` por pasada** (máximo local `P144-3`).
- **Serie de ruido: `#84`.** Cabeza viva **#83**, publicada por la 144. 🔴 **El máximo de `#NNN` bajo una
  etiqueta de ruido en los `.md` es `#245` (`Censo de ruido #241–#245`, `repos/trending.md:3845`) y NO es
  la cabeza: es la numeración ABANDONADA de las pasadas 76–77, publicada en la misma forma tipográfica.
  Es exactamente `obligación 124` («una forma tipográfica no identifica una serie»), y por eso la cabeza
  se toma de la CONTINUIDAD con la pasada anterior y no del máximo del fichero.** `#84` comprobado libre
  en todos los `.md` antes de sellar.
- Ids de esta pasada: cotas **`145-Pn`**, defectos **`145-Dn`**, huecos **`145-Gn`**.
- Instrumentos en **`compose/code/p145-denominador/`**.

**Regla heredada de la 142 (de `141-D1`), aplicada a las seis cotas: las zonas de ACIERTO y de REFUTADA
cubren la RECTA ENTERA. Ningún resultado puede caer en un hueco.** Comprobado cota a cota, abajo.

**Regla heredada de la 143 (`Patrón 300`): antes de numerar un patrón se mide si el canal ya está
publicado** (`grep` sobre `compose/patterns.md` + los siete ficheros de contenido).

🔴 **`Patrón 305` se aplica desde el minuto cero: `curl -sI` detrás de este proxy devuelve la respuesta
CONNECT del túnel, no el estado del recurso. Toda sonda de red de esta pasada usa
`curl -s -o /dev/null -w '%{http_code}'`.** El prompt de ingesta sigue pidiendo `curl -sI`; se desobedece
a propósito y se deja dicho (nominación 6 de la 144, segunda pasada sin atender).

🔴 **Lección de `retail` 89 adoptada en este sobre: ninguna de las seis cotas es de CONCENTRACIÓN sobre
una taxonomía con clase residual.** Donde hay residuo se desglosa por causa nombrada y se publica aparte.

---

## `145-P1` — 🥇🥇🥇 EL NÚMERO PUBLICADO CONTRA SU PROPIO ARTEFACTO. **CERO RED**

**Por qué esta cota va primera y no la nominación 1.** La nominación 1 de la 144 manda re-dividir todas
las tasas de ausencia por **«161 slugs / 200 celdas»**. Antes de dividir por un número hay que saber si
el número es el que midió el instrumento. **Leído el artefacto committeado `pertenencia144.json`:
`slugs_despues = 160`, `cota_144_P1 = 206`, `celdas_142 = 307`, `reproduce_300 = False`.**
**La prosa de la 144 publica `161 / 200` en al menos tres sitios.** Ningún miembro del par coincide.

**Medición.** Se vuelve a correr **`pertenencia144.py` VERBATIM** (sin tocar una línea) contra `HEAD`, y
se lee el par que imprime. Se declara antes: el contenido de los tres entregables **cambió** después de
que el artefacto se escribiera (la 144 appendeó sus propias secciones y retiró una celda), así que un
tercer par distinto de los dos es un resultado posible y **no** sería un fallo del instrumento.

- **Cota sellada: el re-run imprime `160` slugs y `206` celdas** — es decir, el artefacto tiene razón y
  el par publicado `161 / 200` está mal en LOS DOS miembros.
- **ACIERTO:** el par impreso es exactamente `(160, 206)`.
- **REFUTADA:** cualquier otro par, `(161, 200)` incluido.
- **Cobertura: la recta entera.** Todo par de enteros cae en una de las dos zonas, sin hueco.
- **Obligación sellada (se publica al lado y NO se puntúa):** cuántas apariciones de `161`, `160`, `200`
  y `206` como denominador de ausencias hay en los ocho ficheros de contenido, **citadas por fichero y
  línea**, y cuál es el par que esta pasada deja como canónico.
- **Controles por la MISMA ruta de código, impresos ANTES del veredicto** (`Patrón 304`):
  **POS** el instrumento abre y lee los tres ficheros (se imprime el número de líneas de cada uno, > 0);
  **POS** reproduce el conteo de `filas_con_slug` del artefacto o dice en cuánto difiere;
  **NEG** una celda inventada con dos slugs cae fuera por R2;
  **NEG** una celda inventada con `sin licencia comercial` NO cuenta como ausencia.
  🔴 **Si los dos POS no pasan, no se publica número** (`144-D2` de `retail` 89: tres aserciones
  negativas pasaron mientras el instrumento no leía ningún fichero).

---

## `145-P2` — `de patente` y `de marca` en la frontera derecha de `AUS` (nominación 2, `Patrón 308`). **CERO RED**

`142-D4` enseñó que **`sin licencia comercial` no es una ausencia, es una RESTRICCIÓN DE ALCANCE**, y
`AUS` ya lleva ese lookahead. `144-D1` midió que **`de patente` y `de marca` son la misma figura y no
están**. Se añaden las dos cláusulas al lookahead y se re-cuenta.

- **Población:** las celdas de ausencia que sobreviven R1∧R2∧R3 al correr `145-P1` (el número que esa
  cota imprima, llámese `N`). **Se declara antes: la población de esta cota la fija otra cota de esta
  misma pasada, y si `145-P1` no imprime número, `145-P2` no se puntúa y se dice.**
- **Cota sellada: caen `2` celdas** al añadir `(?!\s+(de\s+patente|de\s+marca))`.
- **ACIERTO `[0,5]` · REFUTADA `[6,N]`.** Cobertura de `0` a `N`, sin hueco.
- **Obligación (no se puntúa):** cada celda que cae se cita por fichero y línea con su texto, para que
  se pueda juzgar si la caída es correcta. **Una caída de 0 también se publica como resultado**: querría
  decir que la figura existe en la flota pero no en este corpus, y eso es información, no silencio.

---

## `145-P3` — cuántas cifras PUBLICADAS cambian de valor al re-dividir (nominación 1). **CERO RED**

- **Población:** los ocho ficheros de contenido. Se busca toda línea que cite `238` o `300` **como
  denominador de ausencias** (el número a ≤ 40 caracteres de `slug`, `celda`, `ausencia` o `/`).
- **Cota sellada: `9` líneas** citan el denominador inflado.
- **ACIERTO `[4,18]` · REFUTADA `[0,3]` ∪ `[19,∞)`.** Cobertura de `0` a infinito, sin hueco.
- 🔴 **Obligación sellada: NO se re-escriben las cifras de las pasadas 142 y 143 en su sitio.** Se
  publica la lista y la re-división al lado, en la sección de la 145. Re-escribir una cifra histórica
  borra la prueba de que estuvo mal — es exactamente el hallazgo estrella de la 144 (`144-P2`).

---

## `145-P4` — partir las cinco filas con dos repositorios (nominación 3, `Receta P144-1`). **RED: una sonda por repositorio**

Las cinco líneas están nombradas con fichero y línea en `Receta P144-1`. Se parten en una fila por
repositorio, cada una con **su** licencia **leída del fichero**, no de la insignia.

- **Cota sellada: `5` de `5` se parten conservando el número de `|` de la cabecera de su tabla.**
- **ACIERTO `[4,5]` · REFUTADA `[0,3]`.** Cobertura de `0` a `5`, sin hueco.
- **Obligación sellada (no se puntúa):** se sondea **`jvde-github/AIS-Catcher-PLUGINS`**, el sexto caso,
  **del que esta KB afirma ausencia de licencia sin haberlo sondeado nunca** (`144-D2` / `Patrón 309`).
  Se publica lo que devuelva, **incluido un 404**, que sería la primera verificación de esa afirmación.
- **Controles:** el `|` de cabecera de cada tabla se imprime ANTES de escribir, y el número de líneas de
  cada fichero antes y después; **el fichero debe ganar exactamente tantas líneas como repos se separan.**

---

## `145-P5` — escribir la obligación de producto en las 103 filas (nominación 4, `Receta P144-2`). **CERO RED**

La lista está en `compose/code/p144-pertenencia/obligacion144.json` (`filas_obligacion`, 103 entradas).
**`nombran_obligacion = 0`:** ninguna dice hoy qué obliga a hacer.

- **Cota sellada: `103` de `103` se anotan sin cambiar el número de columnas** (la anotación entra en la
  última celda de la fila, antes del `|` final).
- **ACIERTO `[95,103]` · REFUTADA `[0,94]`.** Cobertura de `0` a `103`, sin hueco.
- **Obligación sellada:** el texto que se escribe es el DEBER CONCRETO por familia —`CC-BY`: atribuir en
  la interfaz del producto; `CC-BY-SA` / `ODbL`: además compartir la base derivada con la misma licencia;
  `CC-BY-NC`: prohibido el uso comercial, que para un entregable de estudio es un **veto**, no un deber—
  y **no** una etiqueta genérica tipo «tiene obligación». **Se publica el reparto por familia.**
- **Control:** para cada fila tocada se cuenta `|` antes y después; **si una sola fila cambia de número
  de columnas, se revierte esa fila y se dice.**

---

## `145-P6` — el canal de búsqueda obligado: regional contra global. **RED**

Se corren las **ocho consultas obligadas** del prompt (cuatro globales + una por región) con el año
**computado**, no escrito a mano (`date +%Y` = `2026`).

- **Cota sellada, dos mitades que se puntúan JUNTAS:**
  **(a)** las cuatro consultas **REGIONALES** devuelven **`0`** repositorios `github.com` nuevos y
  verificables (no publicados ya en esta KB);
  **(b)** las cuatro consultas **GLOBALES** devuelven **`≥ 1`**.
- **ACIERTO:** (a) = 0 **y** (b) ≥ 1. **REFUTADA:** cualquier otra combinación.
- **Cobertura: las cuatro combinaciones de las dos mitades están asignadas.** Sin hueco.
- 🔴 **Obligación sellada, de `retail` 89: un repo verificado que NO es de travel NO entra en
  `agents/top.md` aunque la licencia esté leída. Padding con licencia verificada sigue siendo padding.**
  Lo que el canal devuelva y no entre se publica en la tabla de descartes con el motivo.
- 🔴 **La 143 llamó a la saturación regional «decimocuarta» en `intel/market.md` y `agents/trending.md`
  lleva otro contador que iba por la «14ª» en la pasada 128. Son DOS contadores independientes para el
  mismo hecho; esta pasada NO re-numera ninguno** y lo deja dicho como defecto de registro.

---

## Lo que esta pasada declara que NO va a correr

- **Nominación 5** (capa de datos en `V_141`): no se corre. Tiene bar y sigue ABIERTA con él intacto.
- **Nominación 6** (prompt de ingesta) y **nominación 9** (licencia propia del repositorio): decisión del
  dueño, no hay código que correr. Se re-nominan.
- **Nominación 7** (regla de huella para la flota) y **nominación 8** (español y portugués en `FAM`, con
  población delante): no se corren. **La 8 va por su cuarta pasada pedida y se re-nomina con el
  prerrequisito delante, no a secas.**
- **Nominación 6 de la 143** (cabecera SPDX con población explícita): **tercera pasada sin correrse.**
- 🔴 **El bloqueo de rotación (nominación 11): se mide otra vez y no se puede arreglar desde aquí.** Es
  permiso de escritura sobre `main` de `gmilano/globant-kb`, no código.
