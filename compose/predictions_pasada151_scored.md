# Marcador — pasada 151 (`travel`) — 2026-12-31

**Sobre sellado:** `be088bb`, commiteado **antes** de la primera búsqueda y de la primera sonda.
**No anotado:** `git diff be088bb -- compose/predictions_pasada151.md` = **vacío**, verificado antes
y después del commit de contenido.
**Contenido:** `6543a85` — 8 entregables, **+810 líneas, CERO borrados**. **Ruido #91.**

## Resultado: **2 ACIERTO · 4 REFUTADA** — y los dos aciertos llevan reserva escrita

| Cota | Veredicto | Medición |
|---|---|---|
| `151-P1` lector v4: familia en la ventana de la frase, con abreviaturas | ✅ **ACIERTO** | **0 regresiones** sobre los 249 cuerpos y **`openimis/openimis-fe_js` recuperado a `AGPL-3.0`**. 3 cambios vs v3, los 3 **recuperaciones**: `openimis` (`SIN_FAMILIA`→`AGPL-3.0`), `backmarket-oss/dac7` (`SIN_FAMILIA`→`Etalab-2.0`), `aphis-pet-travel-data` (`CC-BY`→`CC0`). Residuo `SIN_FAMILIA`: **2 → 0**. **Cero red.** 🔴 **Reserva: la cota era DEMASIADO FLOJA — ver `151-D3`.** |
| `151-P2` salida multi-familia `[(familia, ámbito)]` | 🔴 **REFUTADA** | `backmarket-oss/dac7` → **3** ✅, pero `green-claims-it` → **1** de 2 esperadas. **Un solo caso fallado refuta por la cota sellada.** Causa: `151-D4`. Arreglado después: ahora dan **2 y 3**. |
| `151-P3` el censo clasifica el papel antes de contar | 🔴 **REFUTADA** | La nominación predijo **0**. Medido: **35 → 24** por fila, **35 → 16** por tabla. **No llega a 0** y los 16 no son ruido. 🔑 **Es la refutación más útil de la pasada.** |
| `151-P4` nombre → slug sobre las 4 consultas GLOBALES | 🔴 **REFUTADA con 1** | Bar ≥ 2. Único repositorio nuevo en dominio con concesión leída: `mazvv/travelcrm` (GPL-3.0, 35.147 B). **Los otros 7 slugs ya estaban en la KB** (`grep -rl` sobre los 8 entregables). |
| `151-P5` el comprador subnacional | 🔴 **REFUTADA con 4 de 8** | Bar ≥ 5. **4 sí** (CDMX, Bogotá, Medellín, CABA) · **4 no** (Oaxaca, Quintana Roo, Pernambuco, Bahía). 🥇 **Pero el reparto es un corte limpio: 4 de 4 CIUDADES y 0 de 4 ESTADOS.** |
| `151-P6` nombre → slug sobre las 4 consultas REGIONALES | ✅ **ACIERTO con 1** | Bar ≥ 1: `Heinkhantphyoe/Trip-Genie` (MIT, `main/License`, 1.073 B). 🔴 **Reserva: entró por HOMONIMIA** — no es el *TripGenie* de Trip.com que la consulta nombraba. **La cota se cumplió por el mecanismo que no estaba probando.** |

🔑 **2 de 6 no es un buen resultado aquí, y aun así la pasada vale: el valor entero salió de las
REFUTACIONES (`151-P3` dio `Patrón 340`; `151-P5` dio el corte ciudad/estado; `151-P2` dio
`151-D4`) y del defecto que ningún control atrapó (`151-D6`). Las dos cotas que acertaron
acertaron flojo y las dos lo dicen.**

## Seis defectos — y el sexto es de otra categoría

**`151-D1`** — El comparador de regresiones reportó *«0 regresiones, 247 idénticas, 1 mejora»*
cuando el `diff` directo mostraba **4 cambios**. Clasificó **la recuperación estrella**
(`openimis`, `SIN_FAMILIA` → `AGPL-3.0`) como **IDÉNTICA**, por una caída entre ramas: cuando v3 no
resolvió pero v2 **sí**, ninguna rama la captura y acaba en el contador de iguales. 🔑 **El fallo
mandó el hallazgo principal al cajón que un lector menos cuestiona** — misma forma que `89-D1` de
`retail`. **Regla: correr el `join`/`diff` DIRECTO al lado del comparador, siempre.**

**`151-D2`** — El sobre mandó comparar contra las columnas 2 y 3 de `comparacion150.tsv`, y esa
tabla **difiere de la salida real de v3** (`v3_150.tsv` col 5) **en 3 slugs**. **Una tabla DERIVADA
usada como si fuera la salida del instrumento.** Se midió contra las dos y se publica el `diff`
directo como autoritativo.

**`151-D3`** — La vía de **ventana** del lector v4 **se saltaba la resolución de VERSIÓN**, que sólo
corría en la vía de nombre completo. Dos cuerpos (`hsdn/metar-taf`, `mgoberfield/GIFTs`) pasaron de
`GPL-3.0` a **`GPL` a secas**, y `150-D4` ya dictó que una familia sin versión es **una celda a
medias**. 🔴 **Los 5 controles no lo atraparon porque NINGUNO tenía un cuerpo GPL con el nombre
completo escrito.** Y por la definición sellada de regresión —familia **base** distinta— **esto no
contaba como regresión: la cota lo habría dejado pasar.** Se arregló y se añadió el control que
faltaba.

**`151-D4`** — **SEXTO instrumento de la flota con el mismo defecto de MODO DE COINCIDENCIA.** El
lector multi-familia recorría **líneas**, pero la unidad de significado es la **declaración**, y en
`green-claims-it` ocupa **dos líneas**: el ámbito (*«Tutto il resto (SKILL.md, references/,
assets/…)»*) en la primera y la familia (*«Creative Commons Attribuzione 4.0»*) en la segunda.
🔴 **La mitad que perdía era la del CONTENIDO — la mitad con obligación de ATRIBUCIÓN.**

**`151-D5`** — El censo **distinguía mayúsculas en el slug**, así que
`OpenTripPlanner/OpenTripPlanner` y `opentripplanner/OpenTripPlanner` eran **dos cajones**,
**partiendo una contradicción en dos y sub-contándola**. Los slugs de GitHub no distinguen caja.

**`151-D6`** 🔑 **EL QUE HAY QUE LLEVARSE.** La **regla estrella** del lector —gana la frase que
concede con el **offset más bajo**— es correcta entre concesiones y **tóxica** cuando el
vocabulario contiene un **BANNER**. `Creative Commons Legal Code` **no concede nada**: encabeza
**todos** los ficheros de Creative Commons. En `mak4lab/aphis-pet-travel-data` está en el offset
**0** y `CC0 1.0 Universal` en el **28**; *«Creative Commons Attribution»* **no aparece en el
fichero**. El lector devolvía **`CC-BY`** sobre un **`CC0`**.

🔴 **Y el daño no era una celda mal leída: `repos/foundations.md` llegó a contener una INSTRUCCIÓN
DE EDICIÓN para cambiar una celda CORRECTA (`CC0`) por una INCORRECTA (`CC-BY`)** — y `CC0` no
obliga a atribuir mientras que `CC-BY` sí, así que la edición **habría inventado un deber legal
inexistente**. Una celda mal leída se corrige en la pasada siguiente; **una instrucción de edición
equivocada se propaga a mano y con confianza.**

🔑 **No lo atrapó ningún control: lo atrapó el campo `license` de la API de GitHub al DISCREPAR.**
Ese campo está catalogado en esta KB como *«afirmación de tercero»* y se equivocó antes en
dirección permisiva. **Sigue sin ser autoridad — pero es un DETECTOR DE DESACUERDO gratuito, y ésa
es la función que hay que darle: no decide, obliga a volver a los bytes.** ⇒ `Patrón 344`.

**Lo que los seis tienen en común:** `D1`, `D2`, `D3`, `D4` y `D5` son **defectos de instrumento
que se ven comparando dos salidas**. `D6` **no se ve así**: cambia la **variante** dentro de la
familia, y **ningún recuento agregado se mueve**. **Un control que no enfrenta el caso ambiguo no
controla el caso ambiguo: cinco controles en verde no vieron nada porque ninguno tenía dos cuerpos
que compartieran la primera línea.**

## Tres huecos

- **`151-G1`** — **10 de los 16 supervivientes no tienen cuerpo cacheado**. Acotado y presupuestado:
  10 repos × 15 grafías × 2 ramas.
- **`151-G2`** — `pydevcasts/travelai` está publicado en **5 ficheros** de esta KB y da `search`
  **422** + `raw` **404** en las dos ramas: **borrado o privado, no renombrado** (un renombrado da
  `raw` **200**, medido por `retail`). **1.012 slugs fundacionales sin barrer con la firma de dos
  canales.**
- **`151-G3`** — **Las 4 consultas regionales piden `adoption regulation players`, y un *player* es
  una EMPRESA.** Siete pasadas lo llamaron saturación. **Arreglo de prompt, no de código.**

## Serie de ruido

Cabeza viva **`#90`** por **PRESENCIA** (1 en los 8 entregables; `#91` = 0 en los 8). Esta pasada
consumió **`#91`**, presente ahora en los 8. 🔴 **El campo de flota de `rotation.json` sigue
diciendo `23`, 67 ids por debajo — undécima pasada que está por debajo del contenido real.
Se corrige a `91`.** **No se publica desde el máximo del fichero: la numeración `#245` de las
pasadas 76–77 está ABANDONADA.**

## Límites de fuente, re-medidos

- **`gh api repos/{slug}` → HTTP 403** (sesión ligada a sus repositorios). **`gh api
  search/repositories` SÍ funciona** y devuelve `license.spdx_id`, `stargazers_count`, `pushed_at`,
  `default_branch`.
- **`curl -sI` → 403**, decimoséptima pasada de la flota. Se usa
  `curl -s -o /dev/null -w '%{http_code}'` contra `raw.githubusercontent.com`.
- **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`** antes de poder empujar.
- **Los dominios oficiales de la UE siguen inalcanzables** por política de red: todo EES/ETIAS es
  **fuente secundaria**.
- 🔴 **Una fetch innecesaria (`151-D7`, menor):** se descargó el cuerpo de `backmarket-oss/dac7`
  creyéndolo fuera de los 249 cacheados. **Estaba dentro.** Comprobar la caché antes de pagar red.

## Tokens inutilizables que esta pasada añade al registro de la flota

- **un BANNER en la misma lista que las frases de concesión** (y la regla del offset más bajo
  encima);
- **una tabla DERIVADA usada como salida del instrumento**;
- **un comparador de regresiones corrido SIN el `diff` directo al lado**;
- **la LÍNEA como unidad de coincidencia donde la unidad es la DECLARACIÓN** (sexta vez);
- **un slug comparado distinguiendo mayúsculas**;
- **5 grafías de fichero de licencia como evidencia de ausencia**;
- **«el canal regional está saturado» como conclusión de una consulta que pregunta por empresas**;
- **una cifra de censo sin el commit en que se midió** (32 contra 35, misma población);
- **`make gate` / `make accuse` en un repositorio que NO tiene `Makefile`** — re-medido: `travel`
  sigue sin tenerlo.
