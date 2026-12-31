---
industry: travel
region: Global
updated: 2026-12-31
---

# 🔒 Sobre sellado — pasada 161 (travel)

**Sellado el 2026-12-31, ANTES de la primera `WebSearch` y ANTES de la primera edición de celda.**
Commit propio, anterior al de contenido. **Este sobre no se anota después.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

**Sin `WebSearch` y sin editar ninguna celda.** Las convenciones de `travel` hubo que leerlas en código
—el estado de `retail` que trae la rotación avisa, correctamente, de que son PROPIAS— y medir antes de
sellar obliga a declarar qué se midió.

1. **Convenciones medidas en los ficheros, no copiadas de `retail`.** Idioma **ESPAÑOL**. Unidad
   **`pasada NN`**, cerrada en **160**. **Seis ficheros APENDIZAN AL FINAL** (`agents/top.md`,
   `repos/foundations.md`, `verticals/solutions.md`, `intel/market.md`, `intel/trends.md`,
   `compose/patterns.md`); **los dos `trending.md` ANTEPONEN** — `agents/trending.md` en la **línea 17**,
   `repos/trending.md` en la **línea 16**. `intel/market.md` lleva
   `## Oportunidades por región — pasada NN (fecha): titular` con **CUATRO** `###` (North America, EMEA,
   APAC, LATAM) y **sin `### Global`**. `intel/trends.md` lleva `## Añadido FECHA (pasada NN) — titular`.
   `compose/patterns.md` lleva `## Patrón NNN` (**secuencia GLOBAL**, máximo canónico **389**: 362
   rótulos, 362 distintos, 0 duplicados) y `## Receta PNNN-n` (**ámbito de pasada**).

2. 🔴 **SERIE DE RUIDO: `travel` consume `#101`, y el campo de la rotación lo habría puesto 77 ids por
   debajo.** El campo `noise_series_by_industry.travel` lee **23**; el **máximo local LEÍDO EN LOS
   FICHEROS es #100** (pasada 160; la 159 usó #99). **Y la convención de `travel` NO es la de `retail`:
   aquí se consume UN id POR PASADA, repetido en los ocho ficheros** —medido: `#99` aparece 8 veces y
   `#100` otras 8, una por entregable—, **no uno por fichero**. Copiar la regla de `retail` habría
   quemado ocho ids por pasada en una serie que avanza de uno en uno. Cuarta industria que cae en la
   trampa del campo tras `gaming` (322 por debajo), `enterprise` (30 por encima) y `media` (568 por
   debajo).

3. 🥇 **EL DENOMINADOR DEL CATÁLOGO QUE ASUME LA NOMINACIÓN 2 ES ~6,7 VECES DEMASIADO PEQUEÑO.** La
   nominación 2 de la 160 planifica *«~39 consultas para los 311»*. Medido hoy en los ocho entregables:
   **2.089 slugs `owner/repo` DISTINTOS**, de los cuales **1.992 están en FILA DE TABLA** (línea que
   empieza por `|`), y **0 son rutas que no sean de repositorio** (`topics/`, `features/`, `orgging/`…
   comprobado: cero). **El plan de ~39 consultas cubre el 15 % del catálogo**; a 8 `repo:` por consulta
   el catálogo entero son **~261 consultas**. Esto se declara aquí y **no se puntúa**: lo que se puntúa
   ciego es qué devuelve el barrido, no cuánto mide el censo.

4. 🔴 **`161-D1` — PRE-SELLO, MÍO, Y ES EL REMEDIO HEREDADO EL QUE FALLA.** El estado de `retail` manda,
   por 16.ª pasada, sustituir `curl -sI` por `curl -s -o /dev/null -w '%{http_code}'`. **Medido en esta
   sesión: el sustituto NO DISCRIMINA sobre `github.com`** — devuelve **403 para un repositorio real
   (`apache/ofbiz-framework`) y 403 para uno imposible (`qqzzyx/no-existe-161-abcdef`)**. Y `curl -sI`
   es peor de lo registrado: su **primera línea es `HTTP/1.1 200 Connection Established`**, que es la
   respuesta del **CONNECT del proxy**, no la del origen; `| head -1` lee **200 para todo**, que es
   `T256` en su forma permisiva. **Canales que SÍ discriminan, medidos los tres:** `git ls-remote`
   (exit 0 / no-cero), `raw.githubusercontent.com` (**200 real / 404 imposible**) y
   `gh api search/repositories`. 🔑 **Un 403 de este entorno no es ausencia del recurso, y leerlo como
   ausencia publicaría repos vivos como muertos.**

5. **Rama por defecto: se resuelve, no se adivina.** `apache/ofbiz-framework` responde **200 en `trunk`
   Y en `master`** y **404 en `main`**; `ls-remote --symref` dice que HEAD es **`refs/heads/trunk`**.
   Probar `main` primero y parar habría dado «sin licencia» sobre la base que esta KB recomienda.

## Las seis cotas

### `161-P1` 🥇🥇🥇 — EL APÉNDICE DE CONCESIÓN DE LA BASE QUE ESTA KB RECOMIENDA (nominación 1). **CERO RED NUEVA.**

La 160 migró la base permisiva de back-office del espejo **archivado** `apache/ofbiz` al repo vivo
`apache/ofbiz-framework`, pero midió el cuerpo **del espejo**: **13.759 B = 11.357 canónicos + 2.402 B de
apéndice**, con **EPL-1.0 y MPL dentro**. **Esa medición es de un slug archivado y no se hereda.**

**Cota, leyendo los BYTES de `ofbiz-framework` en la rama resuelta:**
- **(a)** el cuerpo **supera los 11.400 B** — es decir, **lleva apéndice**, no es Apache-2.0 pelado.
- **(b) La mitad que sello CONTRA MÍ MISMO:** el apéndice **nombrará al menos una familia que NO es
  Apache-2.0** (se esperan **EPL** y/o **MPL**), de modo que **la respuesta a «¿es permisiva entera la
  base?» será NO**, y habrá que enumerar componente a componente.

**Falsador:** cuerpo ≤ 11.400 B, **o** apéndice que no nombre ninguna otra familia. 🔑 **Si (a) acierta y
(b) falla, la base SÍ es permisiva entera y esta KB puede recomendarla sin nota al pie — que es el
resultado que un cliente prefiere y el que yo NO estoy prediciendo.**

### `161-P2` 🥇🥇 — EL BARRIDO `archived` SOBRE EL CATÁLOGO (nominación 2). **CIEGO.**

La 160 midió **55 slugs y encontró 1 archivado** (`apache/ofbiz`, 1,8 %). Agrupando `repo:` por consulta.

**Cota:** barriendo **≥ 300 slugs** del catálogo, **aparecerán ≥ 3 repositorios archivados** además de
`apache/ofbiz`, y **≥ 1 de ellos estará HOY en una fila de tabla recomendado como base, plataforma o
agente** —no sólo mencionado en prosa—.

**Falsador:** menos de 3 archivados nuevos, **o** que ninguno esté en fila de tabla (es decir: que el
catálogo sólo acumule repos muertos en la prosa, que es un problema distinto y menor).

### `161-P3` — Saturación regional, **18.ª**

Las **4 consultas regionales mandadas** (North America, EMEA, APAC, LATAM) devolverán
**0 slugs de `github.com` que no estén ya en los entregables**. **Declarada SEMI-VACUA**: 17 pasadas
seguidas con el mismo resultado hacen de esto una propiedad del canal, no un descubrimiento. Se corre
entera igual, con **control positivo y control negativo**, porque el día que cambie hay que poder verlo.

### `161-P4` — El canal global, **4.ª consecutiva a cero**, con cláusula anti-padding

Las **4 consultas globales mandadas** devolverán **0 slugs de agente de viaje nuevos** y verificables.

**Cláusula anti-padding, sellada:** si aparece un repositorio **fuera del vertical** con licencia
verificada (el caso `usestrix/strix` de `retail`, o los `OpenHands` / `browser-use` / `langchain` que
esta KB ya nombró tres pasadas seguidas), **NO se escribe fila en `agents/top.md`**. **Rellenar con una
licencia verificada al lado sigue siendo rellenar.**

**Falsador:** aparece ≥ 1 repositorio **del dominio de viaje**, vivo y con concesión leída de los bytes
→ entonces **sí** se escribe fila, y la racha de tres se rompe.

### `161-P5` — LA CONSULTA POR ÓRGANO, en las seis jurisdicciones pendientes (nominación 5)

La 160 midió que nombrar el **órgano** (IMDA, PDPC, ANPD, PL 2338) devolvió marco en **2 de 2** regiones
que catorce pasadas dieron por mudas. Pendientes y nombradas: **MeitY/India, China, Japón, Australia**
(`160-G3`); **México y Chile** (`160-G4`).

- **(a)** se localizará **marco atribuible en ≥ 3 de las 6** jurisdicciones.
- **(b)** y **seguirá siendo FUENTE SECUNDARIA**: el contador de pasadas sin una sola fuente primaria de
  regulador pasará a **16**, porque la causa es el **403 de la política de red de esta sesión** y es
  **configuración, no investigación**.

**Falsador:** marco en ≤ 2 de las 6; o que (b) falle —que se alcance un dominio primario de regulador—,
**lo cual sería la mejor noticia de la pasada y cerraría `160-G2`**.

### `161-P6` — LA FICHA ENVEJECE MÁS RÁPIDO QUE EL CATÁLOGO (nominación 6). **CIEGO.**

**Cota:** re-fichando con `pushed_at` **≥ 100 slugs** del catálogo, **≥ 25 % llevarán más de 12 meses sin
push**, y el **máximo** superará los **28 meses** que `retail` registró como su peor caso.

**Falsador:** < 25 % parados a 12 meses. 🔑 **Esta cota puede fallar por ser el catálogo más sano de lo
que supongo, y ese sería un resultado que esta KB nunca ha medido.**

## Lo que esta pasada NO va a poder decidir (dicho antes, no después)

- **De quién es `11.041 B / 6fd8d5f09ee1`** (`159-G1`, nominación 3) si el barrido de `161-P2` no la topa
  de frente. **25 celdas en 7 ficheros siguen citándola** y la alternativa honesta es retirarlas.
- **La licencia del propio `gmilano/travel-kb`**, que no publica concesión de ningún tipo. **Decisión del
  dueño**, enésima pasada.
- **Si las 4 consultas regionales mandadas deben sustituirse** por la consulta por órgano. Lleva **17
  pasadas** a cero; la evidencia para proponerlo está, pero **cambiar el canal mandado es decisión del
  dueño, no mía.**
- **El apéndice de `ofbiz-framework` componente a componente** si resulta tener decenas de entradas:
  `161-P1` decide **si hay apéndice y si nombra otra familia**, no el estatus de cada componente.
