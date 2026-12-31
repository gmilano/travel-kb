
## Pasada 145 (2026-12-31) — cuatro filas de par partidas con la licencia de cada mitad leída por separado, y la que no se partió porque nunca fue un par

> **Serie de ruido #84–#85** (publicación canónica en `agents/trending.md`). **`145-P4` ACIERTO en 4
> de 5**, sobre sellado `dac88d2` antes de la primera sonda.

### Lo que la partición demuestra, que la celda única escondía

`Receta P144-1` dejó cinco líneas nombradas con fichero y línea. **Cuatro eran pares de verdad y se
partieron**; la quinta (`agents/top.md:8090`) **no era un par** y se explica en el bloque de
`agents/top.md`. Para las ocho mitades resultantes se sondeó **una por una**: existencia con
`git ls-remote`, **rama por defecto con `git ls-remote --symref`** y licencia **leída del blob** en
16 grafías × 2 ramas (`sonda145.sh`).

| mitad | existencia | concesión, leída de SU fichero |
|---|---|---|
| [`AccessMap/accessmap`](https://github.com/AccessMap/accessmap) | vivo, `main` | 🔴 **0 de 32 rutas** |
| [`AccessMap/accessmap-webapp`](https://github.com/AccessMap/accessmap-webapp) | vivo, `master` | 🔴 **0 de 32 rutas** |
| [`wmo-im/iwxxm`](https://github.com/wmo-im/iwxxm) | vivo, `master` | 🔴 **0 de 32 rutas** |
| [`wmo-im/BUFR4`](https://github.com/wmo-im/BUFR4) | vivo, `master` | ✅ **MIT**, `master/LICENSE.md`, **1.083 B** |
| [`DATEX-II-EU/datexiimodel`](https://github.com/DATEX-II-EU/datexiimodel) | vivo, `main` | 🔴 **0 de 32 rutas** |
| [`DATEX-II-EU/Extensions`](https://github.com/DATEX-II-EU/Extensions) | vivo, `main` | 🔴 **0 de 32 rutas** |
| [`TaskarCenterAtUW/workspaces-backend`](https://github.com/TaskarCenterAtUW/workspaces-backend) | vivo, `main` | ✅ **MIT**, `main/LICENSE.template`, **1.074 B** |
| [`TaskarCenterAtUW/workspaces-frontend`](https://github.com/TaskarCenterAtUW/workspaces-frontend) | vivo, **`develop`** | 🔴 **0 de 41 rutas** (32 + 9 en `develop`) |

🔑 **Dos resultados que no se podían ver sin partir la fila:**

1. **`144-D3` queda cerrado con los dos blobs leídos.** `verticals/solutions.md:3318` publicaba
   `🔴 sin licencia · MIT (1.083 B)` para el par IWXXM + BUFR4 **en la misma celda**. Leídos por
   separado: **el MIT de 1.083 B es de `BUFR4`** y **la ausencia es de `iwxxm`** — que es, además,
   **el que la norma OBLIGA a usar**. El byte-count coincide exactamente, así que la atribución queda
   probada, no inferida.
2. 🔴 **El par de `TaskarCenterAtUW` es asimétrico y la celda única lo escondía en una subordinada.**
   El backend es MIT íntegra; **el frontend no tiene concesión en ninguna de sus 41 rutas**. Para un
   encargo eso no es «medio stack»: es que **la mitad que ve el cliente no es redistribuible.**

### 🔴 `145-D8` — el barrido de 16 grafías × 2 ramas casi publica una ausencia falsa

`TaskarCenterAtUW/workspaces-frontend` **no vive en `main` ni en `master`: su rama por defecto es
`develop`**. El barrido de 32 rutas devolvió cero **sin haber mirado su rama**, y ese cero es
indistinguible de una ausencia real. Se resolvió la rama con `git ls-remote --symref` y se re-barrió:
**sigue siendo cero, ahora sobre 41 rutas y sobre la rama correcta.** 🔑 **Esta KB ya sabía la lección
—`repos/foundations.md:5565` publica `hove-io/navitia` con rama `dev`— y el barrido de esta pasada la
volvió a olvidar.** La ausencia de una rama adivinada no es la ausencia de una concesión.

### 🥇 El sexto caso, sondeado por primera vez: `AIS-Catcher-PLUGINS`

`144-D2` / `Patrón 309` nombró a [`jvde-github/AIS-Catcher-PLUGINS`](https://github.com/jvde-github/AIS-Catcher-PLUGINS)
como **la dependencia de plano real de la que esta KB afirmaba ausencia de licencia sin haberla
sondeado nunca**. Sondeado ahora:

| | resultado |
|---|---|
| existencia (`git ls-remote`) | ✅ **VIVO** |
| rama por defecto (`--symref`) | `main` |
| concesión en 16 grafías × 2 ramas | 🔴 **0 de 32 rutas** |

✅ **La afirmación que esta KB llevaba publicando sin prueba resulta ser CIERTA**, y ahora lleva la
medición al lado. 🔑 **Vale la pena decir en qué se diferencia de un acierto: la celda no estaba mal,
estaba SIN RESPALDO. Una afirmación correcta sin medición y una incorrecta sin medición se parecen
exactamente igual hasta que alguien mide, y esta KB tenía 28 celdas de ausencia en ese estado.**

### Dónde quedó el denominador de este fichero

`145-P3` **REFUTADA en 26** (sellado 9, ACIERTO `[4,18]`): **26 líneas publicadas en 6 ficheros citan
`238` o `300` como denominador de ausencias**, entre ellas cuatro de este fichero
(`:10334`, `:10335`, `:10383`, `:10462`, `:10512`). 🔴 **No se re-escriben.** La lista completa está en
`compose/code/p145-denominador/denominador145.json` y la re-división se publica al lado, en
`intel/trends.md`. **Re-escribir una cifra histórica borra la prueba de que estuvo mal, que es justo
el hallazgo estrella de la 144** (`144-P2`): de 19 celdas que la 143 mandó retirar, 18 eran el acta de
una corrección ya hecha.

**Y el número que esta pasada deja como canónico para la próxima no es ninguno de los seis anteriores:**

| | celdas | qué mide |
|---|---|---|
| `300` (142) · `306`/`307` (re-run) | — | el vocabulario inflado, sin regla de pertenencia |
| `200` (publicado por la 144) | — | 🔴 **no lo imprimió ningún instrumento** |
| `205` / `206` | — | la **intersección** de dos vocabularios ciegos |
| `227` | — | la regla **sellada** por la 144 (R1∧R2∧R3), que su código no corrió |
| **`286`** | ✅ | **celdas que afirman AUSENCIA DE CONCESIÓN**, con `no leído` y `NO USAR` fuera |

🔑 **`286` es el único de los siete que responde a la pregunta «¿cuántas celdas dicen que el dueño no
concedió nada?».** Los demás responden a «¿qué casó mi regex?». ⇒ `Receta P145-1`.
