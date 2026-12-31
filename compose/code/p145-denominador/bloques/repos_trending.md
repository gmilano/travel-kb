## 2026-12-31 — pasada 145: 🥇🥇 **Las ocho mitades de los cuatro pares partidos, sondeadas una a una: dos llevan MIT leída del blob, cinco no tienen concesión en ninguna ruta, y una vivía en una rama que el barrido no miró**

> **Serie de ruido #84–#85** (publicación canónica en `agents/trending.md`).
> **`145-P4` ACIERTO en 4 de 5.** Sobre sellado `dac88d2`.

`Receta P144-1` dejó cinco líneas con dos repositorios, nombradas con fichero y línea. **Cuatro eran
pares de verdad; la quinta no lo era** (`agents/top.md:8090`: su segundo slug es una referencia cruzada,
*«No confundir con»*, no un componente ⇒ `145-D7`). Para las ocho mitades: existencia con
`git ls-remote`, **rama por defecto con `git ls-remote --symref`** y licencia **leída del blob** en 16
grafías × 2 ramas.

| mitad | rama | concesión, leída de SU fichero |
|---|---|---|
| [`AccessMap/accessmap`](https://github.com/AccessMap/accessmap) | `main` | 🔴 **0 de 32 rutas** |
| [`AccessMap/accessmap-webapp`](https://github.com/AccessMap/accessmap-webapp) | `master` | 🔴 **0 de 32 rutas** |
| [`wmo-im/iwxxm`](https://github.com/wmo-im/iwxxm) | `master` | 🔴 **0 de 32 rutas** |
| [`wmo-im/BUFR4`](https://github.com/wmo-im/BUFR4) | `master` | ✅ **MIT**, `LICENSE.md`, **1.083 B** |
| [`DATEX-II-EU/datexiimodel`](https://github.com/DATEX-II-EU/datexiimodel) | `main` | 🔴 **0 de 32 rutas** |
| [`DATEX-II-EU/Extensions`](https://github.com/DATEX-II-EU/Extensions) | `main` | 🔴 **0 de 32 rutas** |
| [`TaskarCenterAtUW/workspaces-backend`](https://github.com/TaskarCenterAtUW/workspaces-backend) | `main` | ✅ **MIT**, `LICENSE.template`, **1.074 B** |
| [`TaskarCenterAtUW/workspaces-frontend`](https://github.com/TaskarCenterAtUW/workspaces-frontend) | 🔴 **`develop`** | 🔴 **0 de 41 rutas** |

### 🥇🥇 Dos cosas que la celda compartida escondía

1. **`144-D3` cerrado con los dos blobs y el byte-count coincidente.** `verticals/solutions.md:3318`
   publicaba `🔴 sin licencia · MIT (1.083 B)` para IWXXM + BUFR4 **en una celda**. **El MIT de 1.083 B
   es de `BUFR4`; la ausencia es de `iwxxm`** — y **`iwxxm` es el esquema que la norma OBLIGA a usar.**
   🔑 **Un encargo de meteorología aeronáutica parte de un artefacto obligatorio y sin licencia: eso es
   riesgo de contrato, y hasta hoy estaba escondido en una celda compartida.**
2. 🔴 **El par de `TaskarCenterAtUW` es ASIMÉTRICO.** Backend MIT íntegra; **frontend sin concesión en
   41 rutas**. La celda vieja lo decía en una subordinada —*«sigue siendo medio stack»*—. **No es medio
   stack: es que la mitad que ve el cliente no es redistribuible.**

### 🥇 El sexto caso, sondeado por primera vez en 145 pasadas

[`jvde-github/AIS-Catcher-PLUGINS`](https://github.com/jvde-github/AIS-Catcher-PLUGINS) —la dependencia
de plano real de la que esta KB **afirmaba ausencia de licencia sin haberla sondeado nunca**
(`144-D2` / `Patrón 309`)— está **VIVO**, rama `main`, y tiene **0 de 32 rutas**.
✅ **La afirmación resulta CIERTA.** 🔑 **Y vale la pena decir en qué se diferencia de un acierto: la
celda no estaba mal, estaba SIN RESPALDO. Una afirmación correcta sin medición y una incorrecta sin
medición se parecen exactamente igual hasta que alguien mide** — y esta KB tenía 28 celdas de ausencia
en ese estado.

### 🔴 `145-D8` — el barrido casi publica una ausencia falsa

`workspaces-frontend` **no vive en `main` ni en `master`: su rama por defecto es `develop`**. El barrido
de 32 rutas devolvió cero **sin mirar su rama**, y ese cero es indistinguible de una ausencia real.
Resuelta la rama con `--symref` y re-barrida: **sigue siendo cero, ahora sobre 41 rutas y sobre la rama
correcta.** 🔑 **`repos/foundations.md:5565` ya publicaba `hove-io/navitia` con rama `dev`: la lección
estaba comprada y se volvió a olvidar.** ⇒ nominación 6 de la 146: **resolver la rama por defecto antes
de todo barrido de grafías, siempre, que cuesta una llamada.**

### Y una cola de trabajo propia, enumerada por primera vez

**32 celdas de esta KB declaran `SIN MEDIR`** —*«por insignia»*, *«no leído por bytes»*, *«blob no
leído»*— **y no afirman ninguna ausencia** (`Patrón 311`). **No son un hallazgo sobre el mercado: son
ficheros que esta KB no ha abierto.** Varias pesan: [`apache/ofbiz`](https://github.com/apache/ofbiz),
[`krayin/laravel-crm`](https://github.com/krayin/laravel-crm),
[`camunda/camunda`](https://github.com/camunda/camunda),
[`OFA-Sys/Chinese-CLIP`](https://github.com/OFA-Sys/Chinese-CLIP) y
[`cquest/aixmParser`](https://github.com/cquest/aixmParser) —ésta última, **WTFPL por badge y nunca por
bytes, la única fila no leída de su tabla**. **Lista completa con fichero y línea en
`compose/code/p145-denominador/vocabulario145.json` → `B_sin_A`.**

