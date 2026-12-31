# Sobre sellado — pasada 146 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera sonda y de la primera búsqueda.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada146.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` ni de `media`. Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **145** (`git log -1` → *«marcador 145»*).
- rama de `gmilano/travel-kb` = **`main`**; **NO hay `Makefile`** (`make gate` / `make accuse` son de
  `media`; invocarlos aquí sería un control FABRICADO).
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-'` → la cabeza de la 145 está exactamente ahí).
- los otros seis ficheros **APPEND al final**: `## Pasada 146 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 146) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 147`.
- `intel/market.md`: `## Oportunidades por región — pasada 146 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 146 addendum` y seguido de `## Pasada 146 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local leído con
  `grep -hoE '^## Patrón [0-9]+'` = **313**) y **`## Receta P146-{n}` por pasada** (máximo local `P145-3`).
- Ids de esta pasada: cotas **`146-Pn`**, defectos **`146-Dn`**, huecos **`146-Gn`**.
- Instrumentos en **`compose/code/p146-tasas/`**.

### Serie de ruido: `#86`, y la colisión tipográfica que la acompaña

Cabeza viva **`#85`**, publicada por la 145. **La regla de `travel` NO es la de `retail`**: medido en
`139-D1`, `travel` consume **ids por PASADA, repetidos en cada fichero que la pasada toca**, no uno por
fichero. Comprobado en los ocho ficheros con la etiqueta puesta
(`grep -oE '(Censo|Serie) de ruido #[0-9]+(–#[0-9]+)?'`): `#84` y `#85` aparecen cada uno en **7 de 8**
ficheros.

🔴 **`#86` está libre BAJO ETIQUETA DE RUIDO y NO está libre como token.** Aparece en **8 sitios** de esta
KB como **`issue #86` de `gmrtd`** (*«Support revocation checking in configured masterlists»*, abierto
desde 2025-09-30). **Un `grep '#86'` a secas no distingue la serie de ruido de un issue ajeno**, que es
`obligación 124` otra vez (*«una forma tipográfica no identifica una serie»*) y la misma trampa que hizo
leer `#245` como cabeza. **La comprobación de libertad se hizo con la etiqueta, no con el número.**
El máximo bajo etiqueta sigue siendo `#245`, numeración ABANDONADA de las pasadas 76–77, y **no** es la
cabeza. Cuatro fuentes, cuatro respuestas; la correcta es la continuidad con la 145.

## Censo PRE-SELLO (`censo146.py`, **4/4 controles**, CERO RED)

**Regla heredada de la 139: contar la población ANTES de sellar el bar es parte del sello.** Esta pasada
la aplica y **el censo ya desmintió dos de las nominaciones que viene a ejecutar**, antes de sellar:

| población | lo que dice la nominación | lo que mide el censo |
|---|---|---|
| las 26 líneas a re-dividir (nom. 1) | «las 26 líneas, re-emitir LAS TASAS» | **sólo 5 traen tasa dependiente de denominador**; 17 traen recuento suelto, 4 ningún número |
| refs de `denominador145.json` | referencias vivas | 🔴 **11 de 26 CADUCADAS** (`145-D3`): los ocho ficheros crecieron **+50 a +236** líneas tras sellarse el JSON |
| filas ambiguas (nom. 4) | «las 11 filas que `R2` excluye» | **27** filas de tabla con ≥2 slugs en los tres entregables |
| clase `SIN MEDIR` (nom. 3) | 32 celdas | 32 celdas = **26 slugs distintos** |
| denominador de ausencia | `286` | `286` **celdas** (`clase_A_ausencia`) |

Controles: los 8 ficheros se leen · **control POSITIVO** (`agents/top.md:8090` trae ≥2 slugs — leccción
de `retail 89-D2`: una aserción negativa sola no es control) · control NEGATIVO (el frontmatter no trae
slug) · las 26 refs se clasifican **sin residuo**.

**Regla heredada de la 142 (de `141-D1`), aplicada a las cinco cotas: las zonas de ACIERTO y de REFUTADA
cubren la RECTA ENTERA. Ningún resultado puede caer en un hueco.** Comprobado cota a cota, abajo.

**Regla heredada de la 143 (`Patrón 300`): antes de numerar un patrón se mide si el canal ya está
publicado.** Medido: `Patrón` máximo **313**, `Receta` máxima **`P145-3`**.

🔴 **`Patrón 305` desde el minuto cero: `curl -sI` detrás de este proxy devuelve la respuesta CONNECT del
túnel.** Toda sonda de red usa `curl -s -o /dev/null -w '%{http_code}'`. **Cuarta pasada pidiendo la
corrección del prompt de ingesta, que sigue mandando `curl -sI`: se desobedece a propósito.**

🔴 **Nominación 6 de la 145 aplicada antes de barrer: la rama por defecto se resuelve con
`git ls-remote --symref` ANTES de cualquier barrido de grafías** (`145-D8`: `workspaces-frontend` vivía
en `develop`, `navitia` en `dev`). **Un cero sin rama resuelta es indistinguible de una ausencia.**

🔴 **Nominación 5 de la 145 adoptada como regla de artefacto (`Patrón 313`): ningún instrumento que
escribe su `.json` se re-corre para verificar ese `.json`.** Si hace falta verificar, se copia antes.

🔴 **Lección de `retail 89` mantenida: ninguna de las cinco cotas es de CONCENTRACIÓN sobre una taxonomía
con clase residual.** Donde hay residuo se desglosa por causa nombrada y se publica aparte.

---

## `146-P1` — El `286` que la nominación estrella manda usar de denominador es un recuento de CELDAS, y lo que las líneas dividen son SLUGS

La nominación 1 de la 145 manda *«re-emitir las tasas sobre `286`»*. El censo dice que sólo **5** de las
26 líneas traen tasa. Antes de re-dividir nada, esta cota pregunta **si el `286` es siquiera del mismo
objeto que el numerador**: `144-P1` dejó **161 slugs / 200 celdas**; `vocabulario145.json` deja
**`clase_A_ausencia` = 286 CELDAS**.

**Procedimiento:** re-derivar las 26 referencias contra `HEAD` **por contenido, no por número de línea**
(`145-D3`), clasificar cada tasa por la NATURALEZA de su numerador (slug / celda / otra) y sólo entonces
mirar el denominador que usa.

- **ACIERTO** si, de las líneas con tasa re-derivadas, **la mitad o más tienen numerador de SLUGS**
  mientras `286` cuenta CELDAS ⇒ dividir por `286` sería un error de categoría.
- **REFUTADA** si **menos de la mitad** tienen numerador de slugs (entonces `286` es el denominador
  correcto para la mayoría y la nominación se ejecuta tal cual).
- Si el conjunto re-derivado con tasa sale **vacío**, cuenta como **REFUTADA** (la cota no puede
  cobrarse por vacío: es la lección de `retail 89-P1`).

**CERO RED.**

## `146-P2` — Los 26 slugs de la clase `SIN MEDIR`, leídos en bytes y con la rama resuelta primero

Nominación 3 de la 145: la única clase de esta KB donde el trabajo pendiente es **propio y está
enumerado**. 32 celdas, **26 slugs distintos**, con fichero y línea.

**Procedimiento:** por cada slug, `git ls-remote --symref` para la rama por defecto REAL, luego barrido
de grafías de fichero de concesión sobre esa rama, y **lectura de bytes** del que responda `200`.

- **ACIERTO** si **≥ 20 de 26** entregan un fichero de concesión leído en bytes **Y** al menos **1**
  CONTRADICE la familia que la celda declara por insignia, nombrada con fichero y línea.
- **REFUTADA** si se lee **< 20 de 26**, o si se leen ≥ 20 y **ninguna** contradice.

**RED: una sonda de rama + N de grafía por repo.**

## `146-P3` — El «11» de la nominación 4 existe, cuenta otra cosa, y su residuo real son 6 celdas que nadie nombró nunca

El censo no encuentra 11 filas: encuentra **27**. Pero el `11` **sí está publicado**, en
`compose/patterns.md` (`Receta P144-1`): *«**11 de las 300 celdas de ausencia** salen de la población
porque su línea lleva dos slugs»*. **Es un recuento de CELDAS DE AUSENCIA, no de filas**, y la 144
**nombró sólo 5 líneas**, de las que la 145 cerró las 5 (4 partidas + 1 que no era par, `145-D7`).

- **ACIERTO** si el residuo re-derivado —celdas de la población de ausencia cuya línea lleva ≥2 slugs y
  que **no** están entre las 5 ya nombradas— sale **exactamente 6** y se publica con fichero y línea.
- **REFUTADA** con **cualquier otro valor**, 0 incluido.

**CERO RED.**

## `146-P4` — El canal obligado sale a cero por segunda pasada consecutiva, en las dos mitades

La 145 fue la primera pasada con **regional `0` y global `0` a la vez**. Las 8 consultas obligadas se
corren igual, completas, globales y una por región.

- **ACIERTO** si regional = **0** repositorios de travel nuevos y verificados **Y** global = **0**.
- **REFUTADA** si **cualquiera** de las dos mitades devuelve **≥ 1** repositorio de travel nuevo,
  verificado leyendo su fichero de concesión y no publicado ya en esta KB.

🔑 **Un generalista con licencia verificada NO cuenta** (OpenClaw, OpenHands, LangChain, CrewAI,
browser-use): la obligación sellada los excluye y rellenar con ellos sigue siendo relleno.

## `146-P5` — El bloqueo de rotación no lo puede levantar esta sesión, y se mide por séptima pasada

- **ACIERTO** si, DESPUÉS del push de esta pasada, `git show origin/main:rotation.json` de
  `gmilano/globant-kb` sigue leyendo **`next: 6`** y el recuento de ramas del remoto es **> 3.402**.
- **REFUTADA** si `next` cambia en `main`, o si el recuento de ramas no crece.

🔑 **Cota de información baja y se declara como tal**: su valor no es la sorpresa, es dejar el bloqueo
como línea PUNTUADA en vez de como queja en prosa. Séptima pasada consecutiva sobre `travel`.

---

## Nominaciones que esta pasada NO va a correr, dicho ANTES de empezar

- **Nominación 2 (población iberoamericana por idioma del `owner` y de la descripción, `145-G1`)**:
  **NO se corre.** El censo deja la base lista (**2.047** slugs distintos en los ocho ficheros, **1.790**
  en fila de tabla de los entregables), pero el idioma de la DESCRIPCIÓN no está en los ficheros y
  pedirlo es red por repo. **Sigue ABIERTA con su bar intacto.**
- **Nominación 8 (unificar los dos contadores de saturación regional, `145-D9`)**: **no se re-numera
  ninguno**, igual que la 145. Queda dicho, no corregido.
- **Nominación 9 (licencia propia de `gmilano/travel-kb`)**: **SEPTUAGÉSIMA CUARTA pasada**. Decisión
  del dueño; no es código.
- **Nominación 6 de la 143 (cabecera SPDX con población explícita)**: **quinta pasada sin correrse.**
