---
industry: travel
region: Global
updated: 2026-12-31
---

# 🔒 Sobre sellado — pasada 162 (travel)

**Sellado el 2026-12-31, ANTES de la primera `WebSearch` y ANTES de la primera edición de celda.**
Commit propio, anterior al de contenido. **Este sobre no se anota después.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

**Sin `WebSearch` y sin editar ninguna celda.** El estado de `retail` que trae la rotación avisa de que
las convenciones de `travel` son PROPIAS; se midieron en código y medir antes de sellar obliga a
declarar qué se midió.

1. **Convenciones medidas en los ficheros, no copiadas de `retail`.** Idioma **ESPAÑOL**. Unidad
   **`pasada NN`**, cerrada en **161**. **Seis ficheros APENDIZAN AL FINAL** (`agents/top.md`,
   `repos/foundations.md`, `verticals/solutions.md`, `intel/market.md`, `intel/trends.md`,
   `compose/patterns.md`); **los dos `trending.md` ANTEPONEN** — `agents/trending.md` en la **línea 17**,
   `repos/trending.md` en la **línea 16**. `intel/market.md` lleva
   `## Oportunidades por región — pasada NN (fecha): titular` con **CUATRO** `###` (North America, EMEA,
   APAC, LATAM), **sin `### Global`**, y cierra con `### 🔧 Higiene de esta pasada`. `intel/trends.md`
   lleva `## Añadido FECHA (pasada NN) — titular` con `###` numerados **desde 1, ámbito de pasada**, y
   `## Nominaciones para la pasada NN+1` al final. `compose/patterns.md` lleva `## Patrón NNN`
   (**secuencia GLOBAL**: máximo **392**, 365 rótulos, 365 distintos, **0 duplicados**, medido) y
   `## Receta PNNN-n` (**ámbito de pasada**). Ids: `NN-Gn`, `NN-Dn`, `NN-Pn`; **no existen `NN-Fn` ni
   `NN-Rn` en travel**.

2. **SERIE DE RUIDO: `travel` consume `#102`.** La correspondencia medida es `pasada NN → #(NN−60)`:
   `#99` (159), `#100` (160), `#101` (161), **un id POR PASADA repetido en los ocho entregables**, no uno
   por fichero. El campo `noise_series_by_industry.travel` lee **23** y `noise_series_next` **515**:
   🔴 **los dos son inservibles aquí, y la regla de flota `max(campo, máximo local) + 1` sigue siendo
   ACTIVAMENTE DAÑINA en este corpus** — el máximo local entre rótulos es **#241** (`Censo de ruido`,
   era muerta) y aplicarla emitiría `#516`, abandonando una serie densa que avanza de uno en uno.
   **Se toma el máximo DENTRO del rótulo vivo (`Serie de ruido #N`), no entre rótulos** (`Patrón 385`).

3. **El censo de la 161 es REPRODUCIBLE, y eso es lo que habilita la nominación 1 sin red.** Releído hoy
   `compose/code/p161-censo/censo161.tsv` (1.940 filas; campos `slug, archived, stars, pushed_at,
   licencia, rama`): **70 archivados**, y en **fila de tabla** (línea que empieza por `|`)
   **47 en `repos/foundations.md`, 26 en `agents/top.md`, 9 en `verticals/solutions.md` = 82 filas**.
   **Coincide exactamente con lo que publicó la 161.** Esto se declara y **no se puntúa**.

4. **Los tres canales que discriminan, re-verificados en esta sesión antes de sellar.** `git ls-remote`
   (exit **0** real / **no-cero** imposible), `raw.githubusercontent.com` (**200** / **404**) y
   `gh api search/repositories` (devuelve `archived`, `stargazers_count`, `pushed_at`, `license.spdx_id`,
   `default_branch`). 🔴 **Se mantiene `161-D1`: `curl -s -o /dev/null -w '%{http_code}'` sobre
   `github.com` devuelve 403 para todo y NO discrimina; el remedio que la rotación manda por 17.ª pasada
   sigue sin servir aquí.** Un 403 de este entorno no es ausencia del recurso.

## Las seis cotas

### `162-P1` 🥇🥇🥇 — ¿LA FILA YA LO DECÍA? (nominación 1). **CERO RED NUEVA. CIEGO.**

Arreglar las 82 filas es mecánico y no se puntúa. Lo que no se sabe es **si el fichero ya llevaba la
señal impresa**. Las 82 filas fueron «verificadas» para licencia, estrellas y `pushed_at`.

- **(a)** **menos de 5 de las 82 filas** llevan hoy marca alguna de archivado, muerte o abandono.
- **(b) La mitad que sello CONTRA MÍ MISMO:** **≥ 20 de las 82 filas publican una fecha de push o una
  celda de estado que YA mostraba más de 12 meses de parón** — es decir, **el dato estaba impreso en la
  propia celda recomendadora y nadie lo leyó**, que es un fallo peor que no tenerlo.

**Falsador:** ≥ 5 filas con marca, **o** < 20 filas con la señal ya impresa. 🔑 **Si (b) falla, el
catálogo no se contradecía a sí mismo y el problema es sólo de canal — mejor noticia, y no la que
predigo.**

### `162-P2` 🥇🥇 — SUCESOR, NOMBRADO Y PROBADO (nominaciones 1, 2 y 3)

La 161 dejó tres sucesores verificados y **se negó** a escribir `alibaba-flyai/flyai` como destino de
`yealexchen/flyai`. **Esta pasada no hereda candidatos como resueltos.**

- **(a)** se nombrará sucesor **vivo y con licencia leída de los bytes** para **≥ 10 de los 70**
  archivados.
- **(b)** **`osmdroid/osmdroid` (`161-G1`, 3.081★, archivado, sin sucesor localizado) SÍ tendrá
  sustituto vivo y permisivo** que sea de verdad una vista de mapa Android, y `161-G1` **se cierra**.

**Falsador:** < 10 sucesores, **o** que `osmdroid` siga sin sustituto nombrable — en cuyo caso la acción
honesta sellada aquí es **retirarlo de las dos filas y decir que no hay**, no dejarlo recomendado.

### `162-P3` — Saturación regional, **19.ª**

Las **4 consultas regionales mandadas** (North America, EMEA, APAC, LATAM) devolverán **0 slugs de
`github.com` que no estén ya en los entregables**. **Declarada SEMI-VACUA**: 18 pasadas seguidas con el
mismo resultado la hacen propiedad del canal, no descubrimiento. Se corre entera igual, **con control
positivo y control negativo en la misma corrida**, porque el día que cambie hay que poder verlo.

### `162-P4` — El canal global, **5.ª consecutiva a cero**, con cláusula anti-padding

Las **4 consultas globales mandadas** devolverán **0 slugs de agente de viaje nuevos** y verificables.

**Cláusula anti-padding, sellada:** si aparece un repositorio **fuera del vertical** con licencia
verificada (`OpenHands`, `browser-use`, `langchain`, `strix` y familia), **NO se escribe fila en
`agents/top.md`**. **Rellenar con una licencia verificada al lado sigue siendo rellenar.**

**Falsador:** aparece ≥ 1 repositorio **del dominio de viaje**, vivo y con concesión leída de los bytes.

### `162-P5` — LOS SLUGS QUE NO ESTÁN EN FILA (nominación 5). **CIEGO.**

La 161 midió los **1.992 de fila**; el catálogo entero son **2.089**. Los ~97 restantes viven **sólo en
prosa**.

**Cota:** barridos con `archived`, **su tasa de archivado SUPERARÁ el 3,6 %** medido sobre las filas de
tabla — la prosa acumula menciones más viejas y nadie las re-verifica.

**Falsador:** tasa ≤ 3,6 %. 🔑 **Puede fallar porque la prosa de esta KB cite sobre todo repos recientes
de hallazgo, y eso sería un resultado que esta KB nunca ha medido.**

### `162-P6` — LOS SUPERLATIVOS PUBLICADOS (nominación 7). **CERO RED. CIEGO.**

La frase *«el único marco agentic del mundo»* caducó en 7 meses y siguió publicada.

**Cota:** `grep` de «el único / la única», «el primero / la primera / el primer», «el mayor», «el más»
en los **ocho entregables** devolverá **≥ 25 ocurrencias que son AFIRMACIONES SOBRE EL MUNDO** (no prosa
interna del tipo «el más arriba»), y **≥ 60 % de ellas no llevan fecha en que fueron ciertas**.

**Falsador:** < 25 afirmaciones, **o** < 60 % sin fecha.
🔴 **Lección de `retail` pasada 89, aplicada por adelantado: el recuento BRUTO y el recuento de
AFIRMACIONES se publican POR SEPARADO, y la clase descartada («prosa interna») se publica con su tamaño,
no se esconde en el denominador.** Un bar sobre una taxonomía con cajón de sastre no mide nada.

## Lo que esta pasada NO va a poder decidir (dicho antes, no después)

- **De quién es `11.041 B / 6fd8d5f09ee1`** (`159-G1`, **cuarta** pasada nominada). **25 celdas en 7
  ficheros la citan.** Si la 162 tampoco la resuelve, la nominación se **retira** y con ella las 25
  celdas: la alternativa honesta a una fuente que nadie encuentra es no publicarla.
- **La licencia del propio `gmilano/travel-kb`**, que no publica concesión de ningún tipo. **Decisión del
  dueño**, enésima pasada.
- **Los 8 dominios de regulador de 6 jurisdicciones** (`161-G2`). **17 pasadas sin fuente primaria. Es
  configuración de red, no investigación.**
- **Si las 4 consultas regionales mandadas deben sustituirse.** Lleva **18** pasadas a cero; la evidencia
  está, pero **cambiar el canal mandado es decisión del dueño, no mía.**
- **El estatus de cada uno de los 24 renombrados** (nominación 2): `162-P2` decide **cuántos sucesores se
  prueban**, no el censo completo de renombres.
