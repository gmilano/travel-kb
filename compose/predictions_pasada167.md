# Sobre sellado — pasada 167 (`travel`) — 2027-01-01

Commit propio, anterior al de contenido. **Este sobre no se anota después.**

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** **ninguna.**
Cero `WebSearch`, cero `search/repositories`, cero `raw.githubusercontent`, cero `git ls-remote`.
Todo lo que sigue se midió **en local**, sobre el clon de `47caf22`: los ocho ficheros de
contenido, el sobre y el marcador de la 166, y los instrumentos `compose/code/p164-renombre/*`,
`compose/code/p165-canal/*` y `compose/code/p166-*/*`.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

1. **Convenciones de `travel`, medidas en código y no heredadas de `retail`:** idioma **español**;
   unidad **`pasada NN`**, cerrada en **166** ⇒ ésta es la **167**. Los dos `trending.md`
   **ANTEPONEN** `## YYYY-MM-DD — pasada NN: ...` en la línea **17** (`agents`) y **16** (`repos`).
   Los otros seis **APILAN AL FINAL**. Ids **`NN-Gn`, `NN-Dn`, `NN-Pn`** — **no existen `NN-Fn`
   ni `NN-Rn`** (son de `media`). `intel/market.md` cierra con cuatro `###` regionales y
   **sin `### Global`**.

2. **🥇🥇🥇 LA SERIE DE RUIDO: EL MÁXIMO DE LA 166 (`#112`) SALE DE UN RÓTULO ESTRECHO, Y HAY
   DOS BLOQUES CONSUMIDOS POR ENCIMA.** Medido con tres barridos de grafía creciente:
   - `Serie de ruido #` → máximo **#120**;
   - tolerante (`ruido` … `#`) → aparecen **#125–#132**, y `intel/trends.md:8199` dice
     literalmente ***«Usados #125–#132»*** (pasada ~55, ids `G55-n`): **están consumidos**;
   - `Ruido #` → **#246–#253**, emitidos por la **80** y **re-emitidos por la 158**
     (la 159 lo documentó: *«siete ids re-emitidos»*).

   🔴 **Es decir: la 166 publicó `#113`–`#120` con `#125`–`#132` y `#246`–`#253` ya en uso.**
   No es una colisión literal, pero **la cabeza real de lo emitido en los ficheros es `#253`, no
   `#112`**. ⇒ **Esta pasada publica `#261`–`#268`, uno por fichero de contenido**, primer bloque
   contiguo de 8 **totalmente libre** por encima de todo lo emitido.
   **Controles corridos antes de sellar:** colisión `#261`…`#268` → **0 apariciones cada uno**;
   positivos `#253` → 10, `#132` → 4, `#120` → 4; negativo inventado `#77412` → **0**.
   🔴 **Y un control que se volvió inútil: `#80991`, el control NEGATIVO de la 159, devuelve hoy
   `2` — porque la 159 lo ESCRIBIÓ en los ficheros. Un control negativo publicado deja de ser
   negativo.** (Por eso el negativo de esta pasada es nuevo: `#77412`.)
   `#632`–`#646` sigue siendo la excursión repudiada (`#632` = NAIC Model Act, un número de ley).

3. **El conjunto de entrada de la nominación 1 de la 166: `esperados166.txt` (845) −
   `resueltos166.txt` (660) = 185 slugs SIN FILA.** Guardado para esta pasada.

4. **🔴 UNA TERCERA CAUSA DE «SIN FILA» QUE LA 166 NO NOMBRÓ: `vistos166.txt` contiene
   14 respuestas `"you have exceeded a secondary rate limit"`.** La 166 diagnosticó **dos**
   causas (HTTP 422 por owner inexistente, y amontonamiento de página) y **el límite secundario
   no está entre ellas**. Las tres devuelven lo mismo —nada— y la tercera **es transitoria**,
   así que es la única de las tres que se cura repitiendo la consulta.

5. **🔴 UNA CITA QUE NO SE SOSTIENE:** `agents/top.md` (cola) dice que *«los 27 `HEAD` están ya
   tomados en `compose/code/p166-candidatos/`»*. **Ese directorio contiene `conc166.tsv`, que son
   14 filas de sondeo de licencia, y un `.sh`.** Los 27 pares están en
   `compose/code/p164-renombre/pares27.tsv` y los 27 destinos en
   `compose/code/p165-canal/dest27.txt`. **El dato existe; la dirección escrita es la equivocada.**

## Cotas selladas

### `167-P1` — 🥇🥇🥇 Los 185 «sin fila», sondeados UNO A UNO con el código HTTP al lado
Nominación 1 de la 166, literal. La 166 dejó escrita la regla (*«un slug sin fila NO es un slug
muerto»*) **sin medir la tasa**.
**ACIERTO si**: **≥ 120 de los 185** (≥ 64,9 %) resultan **vivos** en un sondeo por slug que
**registre el código HTTP de cada uno**.
**REFUTADA si**: < 120.
🔴 **El sondeo no puede ser la consulta por lotes que los omitió** (regla de la 166).

### `167-P2` — El renombre como CUARTA causa de «sin fila», nombrada y contada
Hipótesis propia, no de la 166: si un repositorio fue **renombrado**, la consulta por el nombre
viejo no devuelve fila, y eso **no es ni 422, ni amontonamiento, ni límite secundario**.
**ACIERTO si**: **≥ 8 de los 27** nombres VIEJOS de `pares27.tsv` aparecen en los 185 sin fila.
**REFUTADA si**: ≤ 7.
*(Control de plausibilidad ya visto: `all-hands-ai/openhands` está en los 185 y su par
`All-Hands-AI/OpenHands → OpenHands/OpenHands` está en `pares27.tsv`. Un caso no es una tasa.)*

### `167-P3` — Los 27 destinos canónicos, ¿siguen siendo canónicos? (`166-P1`, NO MEDIDA)
La 166 dejó esto sin medir **por presupuesto de API, no por falta de canal**.
**ACIERTO si**: **≥ 3 de los 27** destinos de `dest27.txt` resuelven hoy a un **TERCER** nombre
(o están archivados/muertos), con `archived` y `pushed_at` al lado, como exige la regla de la 166.
**REFUTADA si**: ≤ 2.

### `167-P4` — Proteger las 36 filas «FALSAS POR DISEÑO» (`166-G1`). **CERO RED.**
**ACIERTO si**: queda **una nota junto a cada una de las 5 cabeceras** que `parece166.py` enumera,
**y** un recuento posterior encuentra las **36 filas intactas** (ninguna «reconciliada»).
**REFUTADA si**: el instrumento no devuelve 5 tablas / 36 filas, o alguna fila queda editada.
🔴 **La nominación 4 de la 165 estuvo a punto de mandar «reparar» estas filas: reparar aquí
destruye un aviso correcto.**

### `167-P5` — Canal regional (b): código en idioma local
`166-P3` quedó **REFUTADA a 0 de 3**. Se baja la cota en vez de repetirla idéntica.
**ACIERTO si**: **≥ 1 de las 4 regiones** produce un repositorio **ausente del censo** Y que pase
el piso de salud (**≥ 50★ y push ≤ 12 meses**).
**REFUTADA si**: 0 de 4.

### `167-P6` — Canal global
**ACIERTO si**: las consultas globales dan **≥ 2 repositorios nuevos**, ausentes del censo, con
**licencia LEÍDA DEL FICHERO** (no del badge ni del campo `license` de la API) y piso de salud.
**REFUTADA si**: ≤ 1.
🔴 **Padding con licencia verificada sigue siendo padding: un repo fuera de plano no cuenta**
(regla comprada por `retail` en su `89-P5`).

---
*Sellado antes de la primera consulta. Marcador en `compose/predictions_pasada167_scored.md`.*
