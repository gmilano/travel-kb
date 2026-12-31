# Marcador — pasada 147 (`travel`) — 2026-12-31

**Sobre sellado:** `64ca1d7`, escrito y commiteado **antes de la primera búsqueda y de la primera sonda**.
**Comprobación de no-anotación:** `git diff 64ca1d7 -- compose/predictions_pasada147.md` = **vacío**,
verificada **antes y después** del commit de contenido (`f92ca93`).
**Contenido:** 8 ficheros, **+707 líneas y CERO borrados** (`git diff --numstat`).
**Push verificado:** `git ls-remote origin refs/heads/main` == `git rev-parse HEAD` == `f92ca93`.

## Resultado: **3 ACIERTO — 2 REFUTADA**

**Contado con un script, no escrito a ojo** (`146-D6` fue *«una cifra escrita y no contada»*, en el
documento que denunciaba justamente eso; aquí el recuento lleva `assert a+r == 5`).

| cota | veredicto | medido |
|---|---|---|
| `147-P1` — la aguja lusófona aguanta a N=30 (≥25) | ✅ **ACIERTO** | **28 de 30** estricta (93,3 %) · **29 de 30** inclusiva (96,7 %). **Acierta por las DOS lecturas**, fijadas antes de contar |
| `147-P2` — ≥10 de 20 con concesión leída en bytes | 🔴 **REFUTADA** | **3 de 20** (15 %), con 14 grafías por repo sobre rama resuelta |
| `147-P3` — ≥1 de 30 sirve el quinto canal | 🔴 **REFUTADA** | **0 de 30**, 270 sondas, **con control positivo que SÍ dispara** |
| `147-P4` — canal obligado a cero en sus dos mitades | ✅ **ACIERTO** | global **0** · regional **0**. **Tercera** pasada consecutiva de doble cero |
| `147-P5` — el bloqueo de rotación sigue en pie tras el push | ✅ **ACIERTO** | `origin/main` sigue en `next: 6`, `last_industry: retail`, `last_updated: 2026-12-28`; ramas del remoto **3.403** |

🔑 **Y lo que de verdad pasó esta pasada no se lee en el 3–2: se lee en que las dos refutadas y el acierto
estrella son LA MISMA MEDICIÓN.** `147-P1` encontró la población lusófona entera y `147-P2` midió que el
**85 % de ella no tiene licencia**. **Ver la población y poder usarla resultaron ser cosas distintas, y la
pasada compró las dos en la misma sonda.**

## `147-P1` — la primera nominación estrella en cuatro pasadas que no se desintegra al contarla

Las pasadas **144, 145 y 146** perdieron su nominación estrella en el paso de población: *un número que no
existía*, *un `11` que contaba otro objeto*, *22 de 24 «tasas» que no eran tasas*. La nominación 1 de la
147 mandaba **publicar el recuento con el comando que lo produce antes de proponer el bar**. Se aplicó y
**la población sobrevivió a la criba**: las **262** y las **30** son las mismas antes y después.

**El hallazgo de método, exportable a las doce industrias (`Receta P147-3`):** cuatro pasadas de esta KB
culparon a la **aguja** de borrar LATAM. La culpa era del **orden por `stars`**.

| orden | resultado sobre `roteiro de viagem` |
|---|---|
| por `stars` | **techo 2★, 29 de 30 a 0★** ⇒ cualquier umbral de estrellas borra la población entera |
| **por `updated`** | **326 items**, **28 de 30 en dominio**, colisión **1 de 30** (3,3 %) |

🔑 **Las dos lecturas (estricta e inclusiva) se fijaron ANTES de contar y se publicaron juntas**, para que
el acierto no dependiera de una criba elegida después de ver el dato. **Es la lección de `146-D5` aplicada
en positivo**: allí la criba habría convertido una REFUTADA en ACIERTO y no se cobró; aquí el bar se
cumple **por las dos lecturas**, así que la elección no decide nada.

**La colisión de la aguja larga es accidental, no estructural:** 1 de 30
(`PedroZef/agente-financeiro-com-MCP`, chat financiero) frente a las dos colisiones **sistemáticas** que la
145 midió para `viagem` a secas (`viagem no tempo` — semántica; `A Viagem de Chihiro` — de título).

## `147-P2` — la refutación que le pone precio al acierto

**3 de 20**, contra un bar de 10. Las tres son **MIT por frase canónica** (*«Permission is hereby granted,
free of charge»*, `Patrón 317`), ~1 KB cada una, **copyright 2026**: `caiofelipe04/Roteiro-de-Viagem`
(1.082 B), `C12V/roteiro-viagem` (1.063 B), `davigaborim/claude-skills-ptbr` (1.069 B). **Los otros 17 no
sirven nada en 14 grafías sobre la rama resuelta.**

🔴 **El caso más caro de los 30:** `ticiacruzcosta/planejador-viagem` es **el único que nombra un modelo**
(Google Gemini, salida estructurada) y **no tiene concesión en 14 grafías**. Es a la vez el repositorio del
que más apetecería partir y el que no se puede tocar.

**En esta población el campo `license` de la API acertó 3 de 3.** Se publica porque `retail 89` lo midió
**equivocado en 2 de 11, las dos en dirección permisiva**: que aquí coincida es un dato, no una absolución.

## `147-P3` — un cero que sólo es publicable porque tiene pata positiva

**0 de 30**, 9 grafías selladas, 270 sondas. El **mismo código** sobre `KDE/itinerary@master` devuelve
**`HIT` con 4 grafías** (`REUSE.toml`, `LICENSES/Apache-2.0.txt`, `LICENSES/BSD-3-Clause.txt`,
`LICENSES/CC0-1.0.txt`); una grafía inventada sobre ese mismo repo devuelve **`404`**.

🔴 **Sin esa pata, el cero habría sido indistinguible de `retail 89-D2`** —*tres aserciones negativas
pasaron mientras el instrumento no leía NINGÚN fichero*. ⇒ `Receta P147-2`.

**Lo que deja dicho, anticipado en el sobre:** `Patrón 316` es **real e IRRELEVANTE para esta población**.
REUSE es práctica de proyecto grande y gobernado; la población de ausencia de `travel` son repositorios que
**no declaran nada en ninguna ruta**. **El barrido de raíz no perdía nada aquí.** Nominación 3 cerrada.

**La rama pagó otra vez:** **10 de 30 viven en `master`** (30 de 30 resueltas). Un barrido que hubiera
supuesto `main` habría devuelto **un tercio de ceros falsos**, cada uno con aspecto de ausencia.

## Defectos de esta pasada

| id | qué | consecuencia |
|---|---|---|
| **`147-D1`** | 🔑 **atrapado ANTES del sello**: `grep -oE 'ruido #[0-9]+'` **lee sólo el extremo izquierdo de un rango** (`#84–#85`). Reportó la cabeza viva `#85` **ausente de los 8 ficheros** (está en 5) y el máximo bajo etiqueta **`#241`** (es `#245`) | `Patrón 318`. **Los dos errores en dirección de AUSENCIA**, que es la que nadie cuestiona. Familia de `146-D4` con otra grafía: **el guión** |
| **`147-D2`** | el `248` heredado de la 146 es hoy **326** (**+31,5 % en una jornada**) | `Patrón 319`. **`146-D3` en otra capa**: allí caducaban refs `fichero:línea`, aquí caduca un `total_count` |
| **`147-D3`** | `curl` contra `https://github.com/<slug>` es **`403` en 5 de 5** repos vivos | `Patrón 321`. **La instrucción del prompt de ingesta está rota por dos motivos a la vez: la bandera y el host** |
| **`147-D4`** | el barrido de placeholders (`TODO`) de esta misma pasada **se disparó 9 veces sobre la palabra española «todo»** | **`Patrón 317` cometido por el instrumento de control**: un token buscado sin frontera de palabra, en un corpus de otro idioma. Inocuo aquí sólo porque se leyó la salida |

## Huecos

- **`147-G1`** — 🔴 **NO se encontró NINGUNA regulación de IA específica de LATAM aplicable a viajes, por
  SEGUNDA pasada consecutiva** (`146-G2`). Se publica **como hueco informado**, no como silencio, y se
  distingue de *«no existe»*: lo medido es que **dos rondas de la consulta obligada no la devuelven**.
- **`147-G2`** — **la población lusófona es visible y NO es edificable**: 0★ y **85 % sin concesión**. El
  hueco no es de descubrimiento (ya está resuelto): es de **derechos**.
- **`147-G3`** — no se encontró **normativa de IA a nivel de país en APAC** (China, Japón, Singapur,
  Australia) aplicable a viajes. **Registrado como no-buscado-a-fondo, no como ausencia.**
- **`144-G1` SIGUE ABIERTO, cuarta pasada**: el reparto regional de la obligación de producto no se puede
  medir porque la región vive en el frontmatter. **Vocabulario cerrado de cinco valores respetado.**

## Patrones y recetas numerados

**`Patrón 300` aplicado antes de numerar:** `grep -hoE '^## Patrón [0-9]+'` daba máximo **317** (290
patrones); `## Receta` daba máxima **`P146-2`**. Ambos verificados libres antes de escribir.

`Patrón 318` (una etiqueta con forma de RANGO no se extrae con un patrón de valor único) ·
`Patrón 319` (el `total_count` de una búsqueda es volátil: se re-deriva, no se cita) ·
`Patrón 320` (`search/repositories` ya devuelve `default_branch`: la rama sale gratis) ·
`Patrón 321` (detrás de este proxy la existencia no se verifica por el HTML de GitHub) ·
`Receta P147-1` (la fila ambigua puede no tener sujeto ÚNICO — cierra la nominación 4) ·
`Receta P147-2` (un cero de barrido sin control POSITIVO no es un cero) ·
`Receta P147-3` (para población no anglófona, enumerar por `updated`, nunca por `stars`).

## Instrumentos de esta pasada

Todos en `compose/code/p147-lusofona/`:
`censo147.py` (**4/4**, censo PRE-SELLO, cero red) · `muestra147.py` → `muestra147.tsv` (muestra sellada,
regla publicada) · `ruido147.sh` (extractor **con rango**, `147-D1`) · `rama147.sh` (`ls-remote --symref`,
**30/30**) · `sonda147.sh` (14 grafías × 20 repos, centinela `SONDA147_TERMINADA`) · `quinto147.sh`
(9 grafías × 30 repos, centinela `QUINTO147_TERMINADO`, **con control positivo y negativo**) ·
`dominio147.py` (las dos lecturas de dominio) · `insercion147.py` (**8/8**, con asercion por fichero) ·
`bloques/` (los ocho publicados). Cuerpos leídos en bytes en `compose/pasada147_cuerpos/`.

🔑 **`Patrón 313` de la 145 respetado: ningún instrumento que escribe su `.json` se re-corrió para
verificar ese `.json`.**

## Límites de fuente medidos

- **FUNCIONA:** `gh api search/repositories` (devuelve `total_count`, `default_branch`,
  `stargazers_count`, `license.spdx_id`) · `raw.githubusercontent.com` (200/404 fiables) · `WebSearch`
  (las 8 consultas obligadas) · `git ls-remote --symref` (30/30).
- 🔴 **`curl -sI` sigue devolviendo el CONNECT del túnel — QUINTA pasada** (`Patrón 305`). Se usa
  `curl -s -o /dev/null -w '%{http_code}'`.
- 🔴 **`https://github.com/<slug>` es `403`** (`Patrón 321`, nuevo esta pasada).
- **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`** antes de que el push pasara;
  **presupuestar ese paso** (igual que `retail` con el suyo).
- **El commit se firmó con la identidad genérica ya configurada en el repositorio.** Un intento de fijarla
  en línea fue **rechazado por política de privacidad de la sesión**, y es correcto que lo fuera: el
  historial previo de este repositorio lleva una dirección personal en el campo de autor.

## Unidad y continuidad

**Unidad cerrada en `pasada 147`.** Serie de ruido: **`#87`**, publicada desde la **continuidad con la 146
(`#86`)**. 🔴 **No desde el máximo del fichero (`#245`, numeración abandonada de las pasadas 76–77), ni
desde el campo de flota (que sigue diciendo `23`, **64 ids por debajo de `#87`**).** La comprobación de
libertad se hizo **con la etiqueta puesta y con el rango expandido**, que es justo lo que `147-D1` enseñó.
**Nueva cabeza: `#87`.**

**Convención de `travel` re-confirmada en código (`139-D1`):** esta industria consume **ids por PASADA,
repetidos en cada fichero que la pasada toca** — no uno por fichero, que es `retail`.

🔴 **`travel` encadena OCHO pasadas porque la rotación está bloqueada**, no porque se haya elegido:
`origin/main` de `gmilano/globant-kb` sigue en `next: 6` y esta sesión sólo puede escribir en
`claude/ecstatic-mccarthy-hypfp4`. **Mientras no se integre esa rama en `main`, once industrias no se
tocan.** Es la **séptima** vez que se pide y la **octava** medida.
