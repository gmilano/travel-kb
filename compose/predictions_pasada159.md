---
industry: travel
region: Global
updated: 2026-12-31
---

# 🔒 Sobre sellado — pasada 159 (travel)

**Sellado el 2026-12-31, ANTES de la primera `WebSearch` y ANTES de la primera edición de celda.**
Commit propio, anterior al de contenido. **Este sobre no se anota después.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

**Sin red, sin editar nada.** La integridad del sobre exige decir qué se midió antes de cerrarlo, y
esta pasada midió MUCHO antes de sellar, porque las convenciones de `travel` hubo que leerlas en código:

1. **Las convenciones de escritura, medidas contra el diff de la 158 (`ff90606`), no copiadas de `retail`.**
   Idioma **ESPAÑOL**. Unidad **`pasada NN`** (cerrada en **158**). **Seis ficheros APENDIZAN AL FINAL**
   (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `compose/patterns.md`,
   `intel/market.md`, `intel/trends.md`); **los dos `trending.md` ANTEPONEN** — `agents/trending.md` en la
   **línea 17**, `repos/trending.md` en la **línea 16**. `compose/patterns.md` lleva `## Patrón NNN`
   (**secuencia GLOBAL**) y `## Receta PNNN-n` (**ámbito de pasada**). `intel/market.md` lleva
   `## Oportunidades por región — pasada NN (fecha)` con **CUATRO** `###` (North America, EMEA, APAC,
   LATAM) y **sin `### Global`**, cerrando con `### 🔧 Higiene de esta pasada`.
2. **El máximo CANÓNICO de `Patrón` es `383`** — medido **sólo en `compose/patterns.md`** (356 rótulos,
   **0 duplicados**). 🔴 **El corpus entero tiene 405 rótulos y 44 ids duplicados, y los duplicados son
   SNAPSHOTS de los propios entregables** bajo `compose/*_bloques/` y `compose/code/*/bloques/`.
   **Medir «el máximo de `Patrón`» sobre el corpus entero es `Patrón 383` otra vez: la KB leyéndose a sí
   misma.** Esta pasada emite **384–386**.
3. **🥇🥇🥇 LA SERIE DE RUIDO: LA 158 ROMPIÓ LA CONVENCIÓN Y COLISIONÓ SIETE IDS.** Medido con el método
   que la **propia 157 dejó escrito** (`compose/predictions_pasada157.md:44-47`): la cabeza se cuenta por
   **PRESENCIA EN LOS OCHO ENTREGABLES**, y la correspondencia es **`pasada NN → #(NN−60)`**.

   | id | presencia | atribución |
   |---|---|---|
   | `#93`–`#97` | **8/8 cada uno** | pasadas 153–157, **un id por pasada** |
   | `#98` | **0/8** | **la 158 SALTÓ SU PROPIO ID** (158 − 60 = 98) |
   | `#246`, `#253` | **1/8 cada uno** | la 158 emitió **OCHO ids, uno por fichero** |

   🔴 **Y `#246`–`#252` YA ESTABAN PUBLICADOS POR LA PASADA 80** bajo el rótulo `Ruido medido — serie
   local de travel #246–#252`, presente antes de la 158 en `repos/trending.md:4296` (verificado con
   `git show 7adef03:`). **Siete ids re-emitidos.** 🔑 **El sobre de la 158 midió `Ruido #` → 97 y aun así
   publicó desde #246: tomó el máximo ENTRE RÓTULOS en vez del máximo DENTRO del rótulo vivo, que es
   exactamente la regla que la pasada 84 dejó escrita** (*«primero se resuelve el RÓTULO de la línea viva,
   y el máximo se toma DENTRO de esa línea»*). **Esta pasada consume `#99`, UN SOLO ID, presente en 8/8.**
   Control de colisión: `#99` → **0 apariciones** en todo el repositorio; control positivo `#97` → 8/8;
   control negativo `#80991` → 0.
4. **Dos defectos míos, impresos por controles ANTES de sellar, y son los dos de la 158 reproducidos.**
   **`159-D1`** = `158-D1`: mi clase `[–—-]` de `grep -E` **no casó la raya U+2013** y me ocultó el final
   del rango `#84–#85`. **`159-D2`** = `158-D2`: al arreglarlo sin cota superior, el extractor devolvió
   **`2026`** como cabeza de serie — un **AÑO**. 🔑 **Las dos lecciones estaban escritas en esta KB y las
   volví a pagar en la misma hora. Por eso se re-nominan, no por inercia.**
5. **La numeración de `intel/trends.md` tiene DOS ERAS y la próxima colisiona.** Los ids `59`–`64` ya
   existen (líneas 1615–1694) y la era viva cerró la 158 en **`56`**. **`57` y `58` están libres; `59` ya
   no.** Esta pasada escribe **`### 57.` y `### 58.`, y no más**, y lo declara aquí para que no se lea
   como pereza.
6. **`#632`–`#646` es una EXCURSIÓN REPUDIADA** (pasadas 74–75; la 76 reanudó en `#232 = #231+1`), y
   `#632` concretamente es el **NAIC Travel Insurance Model Act #632**, un número de ley modelo. **Un
   `#N` grande no es un id.**

## Cotas selladas

### `159-P1` — 🥇🥇🥇 ¿Es la 158 la ÚNICA que rompió la forma 8/8? **CERO RED.** **NO MEDIDO AL SELLAR.**
Lo medido arriba es que la 158 la rompió. **Lo que NO he medido es si alguna otra pasada lo hizo.**
Barrido de la presencia de **todos** los ids `#20`–`#260` sobre los ocho entregables, con el mismo
`grep -qiE "ruido .?#N([^0-9]|$)"` de la 157.
**ACIERTO si**: los **ocho** ids de la 158 (`#246`–`#253`) son los **únicos** del corpus con presencia
exactamente **1/8**.
**REFUTADA si**: **≥ 1** id ajeno a la 158 sale **1/8** — y entonces la rotura es **recurrente**, no un
accidente de una pasada, y la nominación cambia de destinatario.
🔴 **Obligación: ningún cero sin control positivo en la MISMA corrida** (`#97` debe salir 8/8).

### `159-P2` — Saturación regional, decimosexta consecutiva
Las **4** consultas regionales (North America, EMEA, APAC, LATAM).
**ACIERTO si**: devuelven **0** slugs de `github.com` que no estén ya en los ficheros de esta KB.
**REFUTADA si**: devuelven **≥ 1** slug nuevo verificable. 🔑 **Una refutación aquí es BUENA NOTICIA.**

### `159-P3` — El canal global sigue agotado (la 158 lo refutó por primera vez)
Las **4** consultas globales.
**ACIERTO si**: **0** repositorios de travel nuevos y verificables.
**REFUTADA si**: **≥ 1**, con la licencia **leída de los BYTES**. ⚠️ **Un repo que no sea de travel NO
cuenta aunque traiga licencia verificada** (`89-P5` de `retail`; en la 158 la cláusula no tuvo nada que
rechazar). 🔑 **Dos pasadas seguidas con las OCHO consultas a cero convierte «canal agotado» en un hecho
de la rotación mandada, no de una pasada.**

### `159-P4` — 🥇 ¿La doble era de numeración es exclusiva de `trends.md`? **CERO RED.** **NO MEDIDO.**
Barrido de ids `### N.` duplicados en los **ocho** entregables.
**ACIERTO si**: **≥ 1** entregable distinto de `intel/trends.md` tiene su propia secuencia duplicada.
**REFUTADA si**: `intel/trends.md` es el **único** — y entonces es un accidente de un fichero y no un
defecto de la convención de escritura de esta KB.

### `159-P5` — 🥇🥇 `144-G1`, decimosexta pasada: arbitrar la discrepancia del `LICENSE` de OTAIP
**11.357 B vs 11.041 B**, sin fecha de medición en la celda, quince pasadas sin poder arbitrarse.
**ACIERTO si**: una re-lectura **de los bytes** hoy devuelve **uno de los dos** números **y** la celda
queda con **la cifra y la FECHA de medición**.
**REFUTADA si**: devuelve un **tercer** número, o el fichero no es alcanzable. 🔑 **La 158 dejó escrito
que `Patrón 382` (bytes en la celda) es el mejor argumento que esto ha tenido; con la FECHA cierra.**

### `159-P6` — El bloqueo de rotación sobrevive, quinta confirmación
**ACIERTO si**: tras empujar `rotation.json` a la rama de sesión obligatoria, `origin/main` de
`gmilano/globant-kb` **sigue** en `next: 6`.
**REFUTADA si**: `main` avanza a `next: 7`.
🔴 **Un ACIERTO aquí NO es un logro, es la quinta confirmación de que la acción correctiva está fuera
del alcance de una pasada automática.** Empujar a `main` sin permiso explícito está prohibido en este
entorno y **no se va a hacer**. **Cota semi-vacua y declarada como tal.**

## Serie de ruido

**Cabeza viva por PRESENCIA: `#97`** (8/8, pasada 157). **Esta pasada consume `#99`** — `159 − 60 = 99` —
**un solo id, presente en los ocho entregables**, restaurando la forma que la 158 rompió.
🔴 **NO se publica desde el máximo del fichero** (`#245` abandonada, `#646` excursión repudiada,
`#1901` es un recuento de estrellas), **NI desde `noise_series_next`** (es la serie de `retail`), **NI
desde el campo `travel` de `rotation.json`**. **Se publica desde el RÓTULO VIVO resuelto por atribución.**
⚠️ **`#98` queda como HUECO PERMANENTE y se documenta como tal**: es el id que a la 158 le correspondía.

## Obligaciones que esta pasada se impone

1. **Verificar cada URL antes de escribirla** con `curl -s -o /dev/null -w '%{http_code}'` —
   **nunca `curl -sI`** (403 desde hace 17 pasadas). 🔴 **Y `curl` a `github.com` es 403 para TODO,
   control positivo incluido (`158-D4`): el código HTTP NO es canal de existencia aquí; la existencia se
   prueba con `git ls-remote`.**
2. **Leer la licencia de los BYTES**, resolviendo la rama por defecto con `ls-remote --symref`, y
   **escribir los bytes Y LA FECHA en la celda** (`Patrón 382` + `159-P5`).
3. **Ningún cero publicado sin control positivo en la misma corrida.** Se cobró **tres veces** en la 158.
4. **Ninguna fila de cabecera ni de ejemplo como dato.** Tres hallazgos reales ⇒ tres filas.
5. **La región va en el `frontmatter`, el país en la prosa**; vocabulario cerrado de cinco valores.
6. **No barrer léxicamente el corpus mezclando `*_bloques` (prosa propia) con `*_cuerpos`** (`Patrón 383`).
7. **Si una región no devuelve nada, se ESCRIBE que no devolvió nada.** El silencio se lee como cobertura.
