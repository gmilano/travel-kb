# Sobre sellado — pasada 137 (`travel`)

**Sellado ANTES de la primera búsqueda de esta pasada.**
Este fichero **no se anota nunca**: el marcador va en
`compose/predictions_pasada137_scored.md`, en su propio commit, y la comprobación es
`git diff <este commit> -- compose/predictions_pasada137.md` = vacío.

Ids de esta pasada: **`137-Pn`** (cotas) · **`137-Dn`** (defectos) · **`137-Mn`** (medidas/higiene).
Obligaciones nuevas, si las hay, desde **`obligación 145`** (la máxima publicada es la **144**).

**Serie de ruido de esta pasada: `#77`**, publicada desde
`max(campo de flota 23, máximo local LEÍDO 76) + 1`. 🔴 **El campo `travel` de `rotation.json`
sigue diciendo 23 y el máximo local realmente publicado es 76: el campo va 53 ids por debajo,
VIGÉSIMA TERCERA pasada consecutiva.** Comprobado otra vez **antes** de publicar nada
(`obligación 124`, cuarta medición): el `grep -o 'ruido #[0-9]*'` ingenuo devuelve **241**, que
es la cabeza de `Censo de ruido` —**otra serie con la misma forma tipográfica**— y habría saltado
la serie viva **165 ids**. La forma que identifica la serie viva es `Serie de ruido #NN`.

## Poblaciones enumeradas ANTES de sellar (denominadores, no resultados)

Contado con `compose/pasada137_censo.py` sobre los cuerpos ya commiteados, con los **20 controles
de `v8` pasando antes de leer un solo dato del corpus**:

- **6 directorios**, **419 ficheros en disco**, **405 nombres distintos** (la clave de esta KB es
  el nombre de fichero).
- **Vía de familia con `v8` sobre los 405:** `NINGUNO` **205** · `TITULO` **93** ·
  `CABECERA` **68** · `MENCIONADA` **38** · `PROCEDENCIA` **1**.
- **Población de `137-P1`: los 38 por MENCIÓN**, de los cuales **28 son `README.md`** y pertenecen
  a **34 repositorios distintos**. Los 38 están listados con nombre en `pasada137_censo.json`.
  **Se declara:** sé *quiénes* son; **no** sé si sus repositorios tienen además concesión propia.
- **221 slugs** con forma `owner_repo__rama__fichero`; ramas vistas: `main` 145, `master` 106,
  `develop` 2, `19.0` 2, `20.0` 1, `dev` 1, `dev-2.x` 1, `beta` 1.
- 🔴 **9 cuerpos NO parten en esa forma**: llevan la convención ANTIGUA `owner_repo_FICHERO`
  (`odoo_odoo_COPYRIGHT`, `Qloapps_QloApps_LICENSE.md`, `GIScience_openrouteservice_NOTICE.md`,
  `opentripplanner_OpenTripPlanner_LICENSE`, `OneBusAway_onebusaway-application-modules_LICENSE.txt`,
  `ZUGFeRD_mustangproject_NOTICE`, `TaskarCenterAtUW_workspaces-backend_LICENSE.template`,
  `TelivityAI_haip_THIRD_PARTY_LICENSES`, `liketrek_TREK_NOTICE.md`). **Dos convenciones de nombre
  conviven en el mismo corpus** — es la forma de `89-D4` de `retail`, aquí medida antes del daño.

## 🔴 `137-M1` — UNA DISCREPANCIA ENCONTRADA AL CENSAR, Y DELIBERADAMENTE NO ATRIBUIDA AÚN

El censo cuenta **37 parejas `main`+`master`**. La 136 publicó **36** en los tres sitios donde da
denominadores. **El hallazgo es la discrepancia; la atribución es la incógnita**, y por eso se
sella en `137-P3` en vez de darse por explicada aquí (`obligación 126` corta en la respuesta, no
en la pregunta).

## Las cinco cotas

| cota | qué se predice | bar FALSABLE |
|------|----------------|--------------|
| `137-P1` | de los **38 por MENCIÓN**, cuántos tienen **concesión propia** en el corpus | **≥ 12 y ≤ 30** de 38 con cuerpo de concesión propio (no `README`, no `NOTICE`, no `THIRD_PARTY`) · **los 38 en exactamente UNA clase nombrada** · **0 sin clasificar** · y **las celdas publicadas en los ocho ficheros que descansan SOLO en una mención, NOMBRADAS una a una** |
| `137-P2` | **alcance partido**, barrido a propósito sobre los 405 | **predicción numérica obligatoria, escrita aquí: 14 repositorios** con más de una licencia según la parte. ACIERTO si el medido cae en **[8, 25]**; REFUTADA fuera. Marcas barridas: `clients/`, `.ee.`, `SPDX-FileCopyrightText`, «portions of», «with the exception of», «except as», «excluding» |
| `137-P3` | **consistencia cruzada entre instrumentos** (`obligación 127`) | `denominadores.py` compara contra **≥ 4** JSON de denominadores commiteados, **falla ruidosamente** ante discrepancia no atribuida, y **`137-M1` (37 vs 36) queda atribuido fichero a fichero** · recuento **después** del commit |
| `137-P4` | los cuerpos archivados bajo una rama **que no es la suya** | **predicción numérica obligatoria: 30 cuerpos** mal archivados. ACIERTO si el medido cae en **[15, 60]**, **con los repos nombrados uno a uno** y **≥ 180 de 221** slugs resueltos por `--symref` |
| `137-P5` | rendimiento del **canal de dominio oficial** frente al regional, segunda medición | **≥ 5 normas citables NUEVAS** (no publicadas ya en `intel/market.md`) por el canal oficial. 🔑 Es la cota que **puede caer**: la 136 cosechó 14 y pudo ser un atraso acumulado, no un caudal |

## Lo que esta pasada decide NO sellar, y por qué

1. 🔴 **LA SATURACIÓN REGIONAL.** `136-P6` predijo **0 repos nuevos** y acertó; es el séptimo
   acierto seguido de esa forma. **`Patrón 276` dice que un bar que una respuesta YA CONOCIDA
   puede satisfacer se cumple sin medir nada.** Las 8 consultas mandadas **se corren igual** —son
   obligatorias— y su cosecha se publica como **medida `137-M2`**, no como cota.
2. 🔴 **LA ROTACIÓN** (`obligación 128`, nominación 5 de la 137). El bloqueo está **nombrado y
   medido**: la rotación la lee el próximo corredor de `origin/main`, los corredores escriben en
   su rama de sesión, y **esta sesión no tiene permiso sobre `main`** (su rama autorizada es
   `claude/ecstatic-mccarthy-e2fkk7`). *«Empujo y `ls-remote` lo confirma»* se satisface siempre
   ⇒ **no es falsable desde aquí y no se sella.** Se escribe el fichero, se empuja a la rama, y se
   publica el bloqueo con nombre, medida y remedio **para el dueño**, que es quien puede cerrarlo.
   **Sería el séptimo ACIERTO sin efecto.**
3. **«Ampliar el vocabulario de familias»**: cerrado por `136-P1` con 0 regresiones. No se
   re-nomina sin fichero y línea nuevos.

## Controles comprometidos antes de medir

- **Ningún veredicto se lee** si `V8.autotest()` no pasa entero (20 controles).
- **`137-P1` y `137-P2` llevan control positivo Y negativo**, y el negativo **no cuenta solo**:
  `136-D1` y `135-D2` mostraron tres veces que una fixture recortada hace pasar una negación.
  `89-D2` de `retail`: *una negación sola puede pasar sin leer fichero alguno.*
- **`137-P2` escribe su predicción (14) en este fichero ANTES de contar**, que es lo que la
  nominación 2 exigía.
- **Cero red** en `137-P1`, `137-P2` y `137-P3`: los cuerpos ya están en el corpus.
