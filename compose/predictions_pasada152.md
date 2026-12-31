# Sobre sellado — pasada 152 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de población.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada152.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` (pasada 89, OTRO idioma, OTRA numeración, OTROS ids) ni de `media`.
Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **151** (`git log --format=%s -1` → *«151:
  marcador - anade 151-D7 y 151-D8…»*). Esta es la **152**.
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*, re-medido esta pasada).
  `make gate` / `make accuse` / `make coverage180` son de **`media`**; invocarlos aquí sería un control
  **FABRICADO**.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-' <f> | head -1`).
- los otros seis **APPEND al final**: `## Pasada 152 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 152) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 153`.
- `intel/market.md`: `## Oportunidades por región — pasada 152 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 152 addendum` y seguido de `## Pasada 152 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **345**, medido con
  `grep -ohE '^## Patrón [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`) y
  **`## Receta P152-{n}` por pasada** (máxima local `P151-3`).
- Ids de esta pasada: cotas **`152-Pn`**, defectos **`152-Dn`**, huecos **`152-Gn`**.
  **NO existen `152-Fn` ni `152-Rn`** — ésos son de `media`.
- Instrumentos en **`compose/code/p152-fecha/`**.

### Serie de ruido: `#92`, por continuidad y por PRESENCIA

Cabeza viva **`#91`**, contada por **PRESENCIA**: `grep -ciE 'ruido #91([^0-9]|$)'` = 1 en los **ocho**
entregables; `#92` = 0 en los ocho. Esta pasada consume **`#92`**, **un solo id presente en los ocho**,
no ocho ids.

🔴 **NO se publica desde el máximo del fichero** (la numeración `#245` de las pasadas 76–77 está
**ABANDONADA**). 🔴 **Tampoco desde `noise_series_next` de `rotation.json`, que vale `515` y es la serie
de `retail`**: el propio campo `noise_series_semantics` dice que es **PER-INDUSTRY, no global**, y que lo
escribe el último corredor con SU PROPIA serie. El campo `travel` sigue diciendo **`23`**, **68 ids por
debajo** del contenido real — **duodécima pasada** con el campo de flota por debajo del contenido.
Adoptar `515+1` habría bifurcado la serie de esta KB 423 ids hacia arriba.

---

## Cotas selladas

### `152-P1` — la única celda que sobrevivió a la verificación se corrige, y las otras cinco NO se tocan

Nominación 1 de la 151 (`151-D7`, `Patrón 345`). `repos/foundations.md:9550` dice **`CC-BY-4.0`** para
`MobilityData/gbfs` y la 151 midió que debe decir **`CC-BY-3.0`**.

- **Censo base medido ANTES de tocar nada: `python3 -I compose/code/p151-ambito/censo151b.py` da
  `16` supervivientes** (contados con `grep -c '🔴'`), con `mobilitydata/gbfs → CC-BY-3.0/CC-BY-4.0`
  entre ellos.
- **RED declarada: UNA sola lectura `raw` del fichero de concesión de `MobilityData/gbfs`.** Se lee
  antes de escribir, porque una celda no se corrige contra otra celda.
- **COTA: ACIERTO si (a) el cuerpo leído dice literalmente «Attribution 3.0 Unported», (b) el censo
  baja a `15`, y (c) las tres celdas protegidas —`agents/top.md:8608`, `repos/foundations.md:742`,
  `verticals/solutions.md:257` (`LGPL-3.0`, CORRECTAS)— y `repos/foundations.md:6373` y `:7719`
  (`CC0`, CORRECTAS) quedan BYTE-IDÉNTICAS, verificado con `git diff --stat`.
  REFUTADA si el cuerpo dice `4.0` (entonces la celda vieja tenía razón y la acusación era la tercera
  falsa), o si el censo no baja, o si cualquiera de las cinco protegidas cambia.**

### `152-P2` — las 4 consultas regionales obligadas no están agotadas: están preguntando por EMPRESAS

Nominación 2 de la 151 (`Patrón 342`), **novena pasada pidiéndolo**. El prompt de ingesta manda
`AI {industria} {región} {año} adoption regulation players`. **«Players» son empresas y las empresas no
tienen repositorio**, así que catorce «saturaciones regionales» consecutivas pueden ser un **desajuste de
categoría escrito en el prompt**, no un vertical agotado.

- Se ejecutan **las 8 consultas obligadas tal como las manda el prompt** (4 globales + 4 regionales) y
  **además 4 consultas con forma de GEOGRAFÍA**: `open source travel {país} github license`, un país por
  región.
- **COTA: ACIERTO si las 4 consultas de geografía devuelven ≥ 1 repositorio NUEVO en dominio travel,
  con concesión LEÍDA DEL FICHERO, que las 4 regionales obligadas NO devolvieron. REFUTADA con 0.**
- **Se cuenta y se publica, pase lo que pase, cuántos slugs de `github.com` devuelve cada canal por
  separado** — el número de las regionales obligadas es el que lleva catorce pasadas en cero.

### `152-P3` — fechar toda celda de licencia reclasifica contradicciones como relicenciamientos

Nominación 3 de la 151 (`Patrón 341`). Hoy el censo no puede distinguir *«dos celdas en contradicción»*
de *«dos celdas que tuvieron razón en fechas distintas»*, y `Kamra-PMS/kamra-pms` relicenció en 48 horas.

- **Convención que esta pasada adopta: toda celda de licencia que la 152 escriba lleva su fecha de
  lectura** (`Receta P142-2` extendida de las ausencias a TODAS las celdas).
- **COTA: ACIERTO si ≥ 1 de los 16 supervivientes queda reclasificado como «candidato a
  relicenciamiento» CON evidencia de fecha en las dos celdas. REFUTADA si ninguno se puede reclasificar
  porque ninguna celda vieja trae fecha.**
- 🔴 **Sellado aquí para no elegirlo después: «no es retroactivo» NO cuenta como ACIERTO.** Si las
  celdas viejas no traen fecha, la cota es **REFUTADA** y el valor está en decir cuántas no la traen.

### `152-P4` — los 10 supervivientes sin cuerpo cacheado se adjudican con 15 grafías y v4

Nominación 4 de la 151 (`151-G1`, `Patrón 343`). **Medido localmente antes de sellar: de los 16
supervivientes, exactamente 10 no tienen cuerpo en `compose/code/p150-concesion/cuerpos/` ni en
`compose/code/p151-ambito/cuerpos151/`** — `1sdv/TripStar`, `bustimes/bustimes.org`,
`gtfs-zone/gtfs-zone-feed-list`, `itsleeds/UK2GTFS`, `jpatokal/openflights`, `Kamra-PMS/kamra-pms`,
`open-ndc/ndc-validator`, `OpenTripPlanner/OpenTripPlanner`, `public-transport/transitous`,
`yenbuilds/flightfabric-desktop`. **Coincide con la lista de la nominación, verificada con
`ls | grep -ic "_${repo}$"`.**

- **RED presupuestada: 10 repos × 15 grafías × 2 ramas = 300 sondas**, con
  `curl -s -o /dev/null -w '%{http_code}'` (**no `-sI`**: por `Patrón 305` su primera línea es el
  `200 Connection Established` del proxy).
- **Adjudicación con `compose/code/p151-ambito/lector_v4_151.py`.**
- **COTA: ACIERTO si ≥ 7 de los 10 quedan adjudicados con familia resuelta del FICHERO.
  REFUTADA con ≤ 6.**

### `152-P5` — la firma de dos canales separa *movido* de *desaparecido*

Nominación 5 de la 151 (`151-G2`). `retail` midió que un **renombrado** da `raw` **200** + `search`
**422**; `pydevcasts/travelai` da `raw` **404** + `search` **422** y por eso **no está movido, no está**.

- **Población sellada: los primeros 100 slugs únicos de `repos/foundations.md`**, en el orden que
  devuelve `grep -ohE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' repos/foundations.md | sed 's#github.com/##' | sort -u`
  (**1.073 únicos medidos hoy** con ese comando; la KB venía diciendo 1.012). **Se sella 100 y no 1.073
  porque `search/repositories` está limitado por minuto y un barrido entero no cabe en una pasada.**
- **COTA: ACIERTO si el barrido separa las dos clases y nombra ≥ 1 de cada una (≥ 1 renombrado
  `raw 200 + search 422` y ≥ 1 muerto `raw 404 + search 422`). REFUTADA si una de las dos clases
  sale vacía en los 100.**

### `152-P6` — control de la sonda de 15 grafías, sellado AL LADO de `152-P4` y no después

Por `143-D2` y `151-D5`: **un control que no atraviesa la ruta que produce el número no es un control**,
y **un control negativo sólo es control si algo POSITIVO pasa a su lado**.

- **Control positivo:** `odoo/odoo` — concesión conocida y servida. La sonda de 15 grafías debe
  devolver **≥ 1 código 200** y v4 debe resolver **`LGPL-3.0`**.
- **Control negativo:** `dingtom336-gif/flyai-plan-japan-travel` — ausencia que la 150 publicó y la 151
  re-sondeó a 15 grafías × 2 ramas con **30 de 30 en `404`**. Debe seguir dando **30 de 30 `404`**.
- **COTA: ACIERTO si el positivo da ≥ 1 `200` con familia `LGPL-3.0` Y el negativo da 30 de 30 `404`,
  los dos en la MISMA corrida que produce el número de `152-P4`. REFUTADA si cualquiera de los dos
  falla, y entonces `152-P4` NO SE PUNTÚA** — un número cuyo instrumento no pasó su control no es
  un número.

---

## Obligaciones de esta pasada, selladas junto a los bares

1. **Las 8 consultas obligadas se ejecutan tal como las manda el prompt**, aunque `152-P2` sostenga que
   4 de ellas preguntan por la categoría equivocada. **Se mide el prompt, no se desobedece.**
2. **Cada región escribe lo que encontró Y lo que NO**: un hueco declarado es información, el silencio
   parece cobertura. **Cuatro `###` en `intel/market.md`, ninguna sección sólo-LATAM.**
3. **Ninguna fila de cabecera ni de ejemplo como dato.** Si salen tres filas reales, se escriben tres
   y se dice que son tres.
4. **Toda celda de licencia que escriba la 152 lleva fecha de lectura** (`152-P3`).
5. **El bloqueo de rotación se mide, no se narra:** `origin/main` de `gmilano/globant-kb` leía
   **`"next": 6`** al abrir esta pasada (`git show origin/main:rotation.json`) y la rama de esta sesión
   es **`claude/ecstatic-mccarthy-y4i875`** — **nombre nuevo otra vez, duodécima vez consecutiva**.
6. **El sobre no se anota.** Lo que esta pasada aprenda va al marcador
   `compose/predictions_pasada152_scored.md`, en su propio commit.
