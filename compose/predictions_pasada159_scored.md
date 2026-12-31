---
industry: travel
region: Global
updated: 2026-12-31
---

# 📊 Marcador — pasada 159 (travel)

**Sobre sellado:** `0afa6b6` (antes de la primera `WebSearch` y de la primera edición de celda).
**Contenido:** `a888b02`. **Este marcador va en su propio commit, después de la medición.**
**El sobre NO ha sido anotado** — verificable con `git diff 0afa6b6 -- compose/predictions_pasada159.md`.

## Resultado: **5 ACIERTO — 1 REFUTADA**, y el pase vale por la refutada

🔑 **5 de 6 no es un buen pase, y conviene decir por qué antes de la tabla.** `159-P6` **se declaró
semi-vacua al sellarla**. `159-P2` y `159-P3` son **confirmaciones de saturación** —la 16.ª y la 2.ª—
que por definición no descubren nada. `159-P5` arbitró una discrepancia **cuya premisa resultó falsa**.
**El valor del pase está en `159-P1`, que es mi propia cota REFUTADA, y en una medición que NINGUNA cota
predijo: las 23 celdas con una huella que no es de nadie.**

| Cota | Veredicto | Medición |
|---|---|---|
| `159-P1` ¿es la 158 la única que rompió la forma 8/8? | 🔴 **REFUTADA** | **44 ids** con presencia 1/8, no 8. La forma `8/8` sólo la cumplen **13 ids** |
| `159-P2` saturación regional, 16.ª | ✅ **ACIERTO** | 4 consultas regionales → **0 slugs de `github.com`** |
| `159-P3` el canal global sigue agotado | ✅ **ACIERTO** | 4 consultas globales → **11 slugs, los 11 YA en fila** (5/8 a 8/8) |
| `159-P4` ¿la doble era es exclusiva de `trends.md`? | ✅ **ACIERTO** | **4 entregables más** con secuencia `### N.` duplicada |
| `159-P5` `144-G1`: arbitrar el `LICENSE` de OTAIP | ✅ **ACIERTO** | **11.357 B / `c71d239df917`**, uno de los dos números, **y la celda lleva ya la FECHA** |
| `159-P6` el bloqueo de rotación sobrevive | ✅ **ACIERTO (semi-vacuo, declarado en el sobre)** | `origin/main` sigue en **`c207cd9`, `next` = 6** |

### `159-P1` — 🔴 REFUTADA, y es la que paga el pase

El sobre selló que los ocho ids de la 158 (`#246`–`#253`) serían **los únicos** del corpus con presencia
**1/8**. **Medido: 44 ids.** Y el reparto corrige mi propio marco:

- **Forma `8/8`** (un id presente en los ocho entregables): **13 ids** — `#71`, `#74`, `#84`, `#88`–`#97`.
- **Forma `1/8`**: **44 ids**, muchos en bloques regularmente espaciados (`#153`, `#158`, `#163`, `#168`…
  de cinco en cinco), que es la firma de las eras en que cada pasada consumía **un id por fichero**.

🔑 **Así que la 158 no inventó una rotura: volvió al estilo de bloque antiguo, que es el histórico.** La
convención `8/8` es **la nueva**. **Mi sobre acusó a la 158 de romper una norma y la norma era la
excepción.** 🔴 **Lo que sí queda verificado, y es independiente del estilo, es la COLISIÓN:** la 158
emitió `#246`–`#253` cuando **`#246`–`#252` ya estaban publicados por la pasada 80**
(`repos/trending.md:4296`, `git show 7adef03:`), y **saltó el `#98`** que le tocaba por
`pasada NN → #(NN−60)`. **Siete ids re-emitidos.**

⚠️ **Límite del instrumento, declarado antes del veredicto (`159-D3`): la sonda mide REDACCIÓN, no
emisión.** Cuenta la frase `ruido #N`, así que un id emitido con otra grafía cuenta como ausente.
**El 1/8 de los 44 es un SUELO de la rotura, no su medida** — y eso hace la refutación **más fuerte, no
más débil**: el número real sólo puede ser mayor. **Control positivo en la misma corrida: `#97` → 8/8.**

### `159-P2` y `159-P3` — ✅ ACIERTO las dos, y juntas dicen algo que ninguna dice sola

**Segunda pasada consecutiva con las OCHO consultas mandadas a cero.** Las 4 regionales no devolvieron
**ni un** slug de `github.com`; las 4 globales devolvieron **11** y **los 11 ya estaban en los
entregables** (`grep` sobre los ocho; control positivo `apache/ofbiz` 7/8, control negativo
`qqzzyx/no-existe-159` 0/8).

⚠️ **Y la cláusula anti-padding de `159-P3` volvió a no tener nada que rechazar**, igual que en la 158:
no apareció ni un repo fuera del vertical con licencia verificada. **El canal no trae ni relleno.**

🔑 **Lo accionable no es «buscar más».** Dos pasadas con el canal entero a cero convierten la rotación
mandada en un canal **agotado de hecho**, y la nominación 6 propone **cambiarlo** (descubrir desde las
dependencias de los repos ya catalogados). **Lo que sí cambió son las FICHAS:** tres recuentos de
estrellas subieron en 1 (439→440, 1.119→1.120, 39→40) y dos `pushed_at` son de 2026-12-29. **La ficha
envejece aunque el catálogo no descubra nada.**

### `159-P4` — ✅ ACIERTO

**Cinco** de los ocho entregables tienen secuencias `### N.` duplicadas, no sólo `intel/trends.md`:

| Fichero | Total `### N.` | ids duplicados |
|---|---|---|
| `intel/trends.md` | 388 | **21** |
| `agents/trending.md` | 30 | **7** |
| `repos/trending.md` | 17 | **4** |
| `agents/top.md` | 6 | **3** |
| `repos/foundations.md` | 13 | **3** |

⚠️ **Matiz que la cota no pedía y que cambia la lectura:** los ids duplicados son **todos bajos (1–21)**
y corresponden a listas que **reinician dentro de cada sección fechada**, lo cual es legítimo. **El
riesgo de colisión real existe sólo donde la secuencia es CRUZADA entre secciones**, y eso **sí es
exclusivo de `intel/trends.md`**, cuya era viva llegó a `56` mientras `59`–`64` ya existían. **Por eso
esta pasada escribió sólo `57` y `58`.**

### `159-P5` — ✅ ACIERTO, y la premisa de la pregunta era falsa

Re-lectura de los bytes el 2026-12-31, rama `main` resuelta con `--symref`: `TelivityAI/otaip` mide
**11.357 B / `c71d239df917`** — **uno de los dos números**, y la celda lleva ya **la cifra y la FECHA**.
**`144-G1` CERRADA tras quince pasadas.**

🔑 **Pero la cota preguntaba mal, y medirla lo destapó.** No era *«¿11.357 o 11.041 para OTAIP?»*: la
huella `11.041 B / 6fd8d5f09ee1` estaba en **23 celdas** y **cuatro** repositorios. Releídos los cuatro:

| Repo | Bytes HOY | sha256 |
|---|---|---|
| `TelivityAI/otaip` | 11.357 | `c71d239df917` |
| `MobilityData/gtfs-validator` | 11.327 | `4ca8bf86d222` |
| `MobilityData/gtfs` | 11.328 | `9ebd66b7d7dd` |
| `dbinfrago/openstation-docs` | 11.344 | `21a84bedec7f` |

**Ninguno es 11.041.** La pregunta correcta era *«¿de quién es 11.041?»* y la respuesta es **de ninguno
de los cuatro**. ⇒ `Patrón 384`. **De dónde salió sigue sin establecerse (`159-G1`): no es «Apache-2.0
sin apéndice», porque el cuerpo hasta `END OF TERMS AND CONDITIONS` mide 10.174 B y el apéndice 1.183 B.**

### `159-P6` — ✅ ACIERTO, y como el sobre advirtió, no es un logro

| | |
|---|---|
| `rotation.json` escrito y empujado | `2c86051` → corregido en `9bf5c72` (`next` 6 → **7**, campo `travel` 23 → **99**) |
| Remoto, rama de sesión obligatoria | **`9bf5c72`** ✅ verificado con `ls-remote` |
| Remoto, **`main`** de `gmilano/globant-kb` | **`c207cd9`** — `next` = **6**, `last_industry` = `retail` 🔴 |

**Quinta confirmación de que la acción correctiva está fuera del alcance de una pasada automática.**
Empujar a `main` sin permiso explícito está prohibido en este entorno y **no se hizo**. ⚠️ **Y el daño
compuesto sigue creciendo:** `gmilano/travel-kb` arrastra **dos ramas huérfanas con pasadas enteras
dentro** (`...-23xl37`, 4 commits, pasada 144; `...-xnohh5`, 3 commits, pasada 137), así que `main` va
de la 136 a la 138 **sin pasar por la 137**. **Acción humana, la única de esta pasada.**

## Cuatro defectos, y **los dos primeros son los de la 158 reproducidos por mí en la misma hora**

| Id | Defecto | Qué lo delató |
|---|---|---|
| `159-D1` | = **`158-D1`**. La clase `[–—-]` de `grep -E` **no casa la raya U+2013**: me ocultó el final del rango `#84–#85` y leí la cabeza del rótulo vivo como `#84` | 🔧 el rango `#84–#85`, que **se sabe** que existe |
| `159-D2` | = **`158-D2`**. Al arreglarlo con `grep -P` **sin cota superior**, el extractor devolvió **`2026`** como cabeza de serie: un **AÑO**, del separador id/FECHA | 🔧 cordura: 2026 ≫ 97 |
| `159-D3` | La sonda de presencia mide **REDACCIÓN, no emisión**: un id emitido con otra grafía cuenta como ausente | 🔧 declarado **antes** de leer el veredicto de `159-P1` |
| `159-D4` | 🔴 **`git ls-remote` ante un repo inexistente PIDE CREDENCIALES**: no distingue «no existe» de «privado» | 🔧 el control negativo, que **no discriminó** |

🔑 **`159-D1` y `159-D2` son la lección más cara de esta pasada y no es técnica.** Las dos estaban
**escritas en esta KB, en el marcador de la pasada anterior, que yo había leído entero antes de empezar**
— y las volví a pagar **en la misma hora**. 🔴 **Leer un defecto no lo evita; sólo lo evita un control
que lo imprima.** Las dos las imprimió un control, las dos **antes** de que nada se publicara.

⚠️ **`159-D4` tiene consecuencia hacia fuera:** el control negativo de existencia de esta KB **no es un
control**. `gh api search/repositories` **sí** discrimina (devuelve **422** con *«resources do not exist
or you do not have permission»*), y es el que hay que usar. **Familia de `95-D4` y `158-D4`, tercera
forma.**

## Lo que esta pasada NO pudo decidir

- **La procedencia de `11.041 B / 6fd8d5f09ee1`** (`159-G1`). Descartado que sea «Apache-2.0 sin
  apéndice». **El número tuvo que salir de una lectura real, y encontrarla es trabajo de archivo, cero
  red.**
- **Si hay MÁS huellas compartidas en el catálogo.** Esta pasada midió 4 repos de 23 celdas; el catálogo
  publica **cientos** de filas con `(N B, hash)`. **Agrupar por hash es cero red y es la nominación 1.**
- **La regulación de IA de viaje en APAC (`159-G3`) y LATAM (`159-G4`).** Las consultas mandadas **no la
  encuentran**, y dos de cuatro regiones quedan sin marco localizable. **Hace falta una consulta
  DISTINTA, no otra pasada de la misma.** 🔴 **Decimocuarta pasada consecutiva sin una sola fuente
  primaria de regulador alcanzable desde este entorno.**
- **La licencia del propio `gmilano/travel-kb`**, que no publica grant de ningún tipo. **Bloqueo
  nombrado, decisión del dueño.**
