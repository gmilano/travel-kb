# Predicciones selladas — pasada 139 (travel) — 2026-12-30

> **Sellado ANTES de la primera consulta y antes de abrir un solo cuerpo nuevo.**
> Este fichero NO se anota después. El marcador va en `predictions_pasada139_scored.md`.
> Convenciones medidas en código para `travel` esta pasada: idioma **español**, unidad
> **`pasada NN`** (la 138 cerrada), los seis ficheros de contenido **APPEND al final**, los dos
> `trending.md` **PREPEND** (línea 17 en `agents/`, línea 16 en `repos/`), `compose/patterns.md`
> en **secuencia GLOBAL `## Patrón NNN`** (la 285 cerrada ⇒ esta pasada abre en **286**),
> `intel/trends.md` como `## Añadido YYYY-MM-DD (pasada NN) — …`, e `intel/market.md` con
> `## Market size — pasada NN addendum: …` + `## Opportunities by region — pasada NN (fecha): …`
> con CUATRO `###` regionales + `## Pasada NN (fecha) — lectura cruzada de regiones`.
> Ids de esta pasada: `139-Pn` predicciones, `139-Dn` defectos, `139-Mn` mediciones sin predicción.

## Población, medida ANTES de sellar (y corrige a la nominación que la pide)

La nominación 1 de la 138 dice *«Medusa apareció porque se barrieron **25** repositorios; los otros
**~190** no se barrieron»*. **Contado en los ficheros, esa cifra no es la población.** Extrayendo
`owner/repo` **sólo de URLs `https://github.com/…`** y **sólo de líneas que empiezan por `|`**
(regla de `Patrón 283`: la prosa cuenta sintaxis markdown, no repositorios):

| Población | Cuenta |
|---|---|
| Slugs distintos en los 8 ficheros | **1993** |
| Slugs en **alguna fila de tabla** de los 8 | **1900** |
| Slugs **sólo en prosa**, nunca en una fila | **93** |
| 🎯 Slugs en una fila de los **tres ficheros entregables** (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`) | **1742** |

**La población de la nominación 1 es 1742, no ~190: un factor 9.2.** `139-P1` se sella contra 1742.

## `139-P1` — nominación 1: el fichero de recorte sobre TODO repositorio que esta KB propone entregar

**Predicción numérica: 22 repositorios de los 1742 llevan al menos un fichero de recorte**, leído de
la rama que devuelve `git ls-remote --symref`, en las cinco rutas que la nominación nombra:
`ENTERPRISE-LICENSE.md`, `LICENSE-ENTERPRISE.md`, `COMMERCIAL-LICENSE.md`, `ee/LICENSE`,
`LICENSE.enterprise`.

- **Bar: `[11, 44]` ⇒ ACIERTO. `0` ⇒ REFUTADA. `>= 60` ⇒ REFUTADA.**
- **Obligación, no opcional:** al menos **una celda publicada** debe quedar nombrada **con fichero y
  línea**, o la predicción **no se puntúa como acierto aunque el número caiga dentro del bar**.
- 🔴 **La familia se lee del `LICENSE` de ESA rama, nunca del campo `license` de la API** (`136`: la
  API devolvió `NOASSERTION` para once licencias que prohíben facturar).
- **Controles obligatorios antes de leer el veredicto:** positivo `medusajs/medusa` debe reaparecer
  con recorte; negativo una ruta inexistente del mismo repositorio debe dar 404; negativo un
  `owner/repo` inexistente debe fallar en `--symref`.

## `139-P2` — las cinco rutas selladas NO son la cobertura, y lo predigo por separado

**Las cinco rutas de la nominación encuentran MENOS de la mitad de los recortes que encuentra un
barrido más ancho.** Esta KB ha barrido 12, 15, 26, 41 y 45 grafías en pasadas anteriores y
`89-D9` de `retail` dice que *cuatro grafías no son evidencia de ausencia*; la nominación 1 pide
cinco. **Predigo que la lección comprada se vuelve a cobrar.**

- **Bar: el barrido ancho encuentra `>= 2x` los repositorios que encuentran las cinco ⇒ ACIERTO.
  `< 1.5x` ⇒ REFUTADA.** Se puntúa sobre la MISMA población y la MISMA rama.

## `139-P3` — nominación 2: el canal de PARÁFRASIS (`138-D5`). **CERO RED**

*«Under the terms of the GNU AGPL v3»* sin articulado **es una concesión**, y un lector construido
sobre el articulado devuelve `OTRA`. **Predigo que enseñarle el canal de paráfrasis reclasifica los
tres cuerpos `openimis` a `AGPL-3.0` y que `OTRA` desaparece de todo veredicto de «igual».**

- **Bar: los 3 cuerpos `openimis` ⇒ `AGPL-3.0`-por-paráfrasis, y `OTRA` excluida de «igual»
  ⇒ ACIERTO. Menos de 3 ⇒ REFUTADA.**
- 🔴 **Y el falsador que `89-P1` enseñó: si la clase residual puede concentrar el resultado, el bar
  no mide nada. `OTRA` se puntúa POR SEPARADO y se EXCLUYE del recuento de aciertos.**

## `139-P4` — nominación 3: los 3 hallazgos de alcance que descansan en prosa de README

`Project-OSRM/osrm-backend`, `gadec-uk/departures-board`, `planarnetwork/gb-transit`.
**Predigo que los 3 se RETIRAN, no se confirman**, porque `Patrón 283` ya mostró que el barrido
contaba sintaxis markdown y prosa de artefactos de build no es alcance de licencia.

- **Bar: los 3 resueltos uno a uno con la cadena literal citada, y `>= 2` retirados ⇒ ACIERTO.
  `>= 2` confirmados ⇒ REFUTADA.**

## `139-P5` — las 8 consultas mandadas: ¿décima saturación?

La 138 midió la **novena** saturación regional (0 repositorios nuevos) y, por primera vez, el canal
global **también** seco. **Predigo que el canal regional vuelve a saturar a 0 y que el global
produce entre 0 y 1 repositorio de viaje nuevo con concesión LEÍDA del fichero.**

- **Bar: regional `0` ⇒ ACIERTO de la mitad regional. Global `0–1` ⇒ ACIERTO de la mitad global.
  `>= 3` nuevos verificados en cualquiera de los dos ⇒ REFUTADA.**
- 🔴 **Y la regla que `138-M2` compró: la etiqueta del agregador no es una propiedad del
  repositorio.** Un repositorio etiquetado *«AI travel»* cuyo README no menciona IA **no entra en
  `agents/top.md`**, aunque su licencia esté verificada. **Rellenar con licencia verificada sigue
  siendo rellenar** (`89-P5` de `retail`).

## `139-P6` — la rotación, octava pasada: el remedio que `Patrón 285` dejó escrito

`138-P6` midió que **el servidor acepta el empuje a `main`** y reclasificó el bloqueo de CAPACIDAD a
POLÍTICA de la sesión (*«empuja sólo a tu rama»*). **Predigo que `rotation.json` se publica esta
pasada por la vía que la política SÍ permite —la rama de sesión— y que queda el primer commit
`rotation:` de `travel` en la historia de `gmilano/globant-kb`.**

- **Bar: `rotation.json` empujado y verificado por `ls-remote` ⇒ ACIERTO. No empujado ⇒ REFUTADA,
  y entonces la causa se nombra con el error literal, no con una hipótesis.**

## `139-P7` — `curl -sI` a través de este proxy: lo que 16 pasadas archivaron como «403»

Las pasadas anteriores escribieron *«`curl -sI` es 403»* y lo evitaron. **Predigo que el diagnóstico
archivado es FALSO y que el comportamiento real es peor que un 403: `curl -sI` devuelve DOS líneas
de estado y la primera es la del TÚNEL del proxy, de modo que leer la primera da `200` para un
recurso que es `404`.** El prompt de ingesta **manda `curl -sI` para verificar cada URL**.

- **Bar: `curl -sI` sobre una URL 404 conocida emite `HTTP/1.1 200 Connection Established` como
  primera línea y `404` como segunda ⇒ ACIERTO. Si devuelve 403 ⇒ REFUTADA y las 16 pasadas tenían
  razón.**

## Serie de ruido

El campo `travel` de `rotation.json` lee **23**; el **máximo local LEÍDO EN LOS FICHEROS es #78**
—**55 ids POR DEBAJO**. Leer el campo solo habría re-emitido 55 ids ya en uso. Regla medida ya en
`gaming` (322 por debajo), `enterprise` (30 por encima), `media` (568 por debajo) y `retail` (265,
273, 281): **publicar desde `max(campo, máximo local LEÍDO) + 1`**. Esta pasada consume
**#79–#86**, uno por fichero de contenido, en orden de fichero.
