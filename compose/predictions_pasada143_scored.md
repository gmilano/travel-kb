# Marcador — pasada 143 (`travel`) — 2026-12-31

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada143.md`, commit
**`6b6c45f`**) **no se anotó**: comprobado con `git diff 6b6c45f -- compose/predictions_pasada143.md`
= **vacío**, verificado antes y después del commit de contenido (**`07cfbeb`**).

## Las seis cotas

| cota | bar sellado | medido | veredicto |
|------|-------------|--------|-----------|
| `143-P1` | **13** de los 19 de `141-P1` sobreviven al retirar `sin concesión` y `NO USAR` de `FAM`; ACIERTO `[10,16]`, REFUTADA `[0,9]` ∪ `[17,19]` · 2 POS + 2 NEG por la misma ruta · trampa: `EULA` se queda | **10** · controles **3/4** 🔴 (el POSITIVO `odoo/odoo` falla) · reproducción **17, no 19** · con 4 tokens: **8** · con vocabulario ancho: **8** (no mueve) | **ACIERTO en el BORDE EXACTO** |
| `143-P2` | **18** de los 238 devuelven `200` en ≥1 de las 5 grafías canónicas; ACIERTO `[8,40]`, REFUTADA `[0,7]` ∪ `[41,238]` · obligación: la FECHA de la celda al lado · trampa: un `200` no es una concesión | **15** · **1.180 sondas**, `1.164×404 + 16×200` · controles **5/5 por la ruta del lote** + 2 guardas · obligación **CUMPLIDA** (400 encabezados fechados) · trampa **PISADA y declarada** (`143-D9`) | **ACIERTO — y casi vacío (`Patrón 301`)** |
| `143-P3` | **5** slugs ADICIONALES al extender a los 16 nombres × 2 ramas; ACIERTO `[2,15]`, REFUTADA `[0,1]` ∪ `[16,238]` | **2** · **6.047 sondas**, `6.044×404 + 3×200` · subcuenta **2 de 17 = 11,8 %** | **ACIERTO en el BORDE EXACTO** |
| `143-P4` | las 4 consultas REGIONALES devuelven **0** repositorios nuevos; `≥1` REFUTADA · declarado de antemano como acierto que no enseña nada | **0** · las 4 regionales devolvieron **0 slugs de `github.com`** · controles de presencia **4/4** | **ACIERTO** (decimocuarta saturación) |
| `143-P5` | las 4 consultas GLOBALES devuelven **0** repositorios nuevos Y de travel; `≥1` REFUTADA · obligación: el conteo de celdas de cada slug | **0** · **16 slugs, los 16 YA en fila**, de **4 a 169 celdas** · obligación cumplida | **ACIERTO** |
| `143-P6` | `curl -sI` sobre una URL `404` comprobada imprime **`200`** en su primera línea; REFUTADA si `404`, `403` u otro · obligación: el mismo URL con `%{http_code}` | **`HTTP/1.1 200 Connection Established`** · obligación cumplida: `-o /dev/null -w '%{http_code}'` → **`404`** · **y `curl -sI -w '%{http_code}'` → `404`** | **ACIERTO, y con la CAUSA nombrada** |

**6 ACIERTO — 0 REFUTADA.**

## 🔴 Lo primero que hay que decir del marcador: 6 de 6 NO es un buen pase aquí

**Un pase en el que todas las cotas aciertan es un pase con los bares anchos.** Desglose honesto:

- **`143-P4` y `143-P5` no enseñan nada y el sobre lo dijo ANTES de medirlas** (*«esta cota ha
  acertado trece veces seguidas y por sí sola NO ENSEÑA NADA»*). Son dos aciertos de trámite.
- **`143-P1` y `143-P3` aciertan en el BORDE EXACTO de su zona** (10 sobre `[10,16]`, 2 sobre
  `[2,15]`). Un punto menos en cualquiera de los dos y son refutaciones. **Eso no es puntería: es
  una zona de acierto lo bastante ancha como para alcanzar el borde.**
- **`143-P2` acierta y responde otra pregunta** (`Patrón 301`).
- **`143-P6` es el único acierto limpio y útil**, y lo es porque su **obligación** —medir los dos
  comandos sobre la misma URL— era más exigente que su bar.

🔑 **Lo que esta pasada aprendió salió entero de (a) las OBLIGACIONES selladas junto a los bares y
(b) DOS CONTROLES QUE FALLARON. De los veredictos no salió nada.** ⇒ `Patrón 276`, que ya existía —
y **por eso no se numeró uno nuevo**, que es la regla de la nominación 5 funcionando.

**Las zonas de ACIERTO y REFUTADA cubren la recta entera en las seis cotas** (regla de la 142, de
`141-D1`): comprobado cota a cota; **ningún resultado cayó en un hueco.**

## 🔑 Lo que de verdad pasó en esta pasada

**`143-P2` es el caso de estudio: un bar cumplido que contesta a otra pregunta.**
La nominación pedía *«medir cuántas celdas de ausencia han CADUCADO»*; el bar contó *«cuántos
REPOSITORIOS sirven hoy un fichero»*. 15 de 238 → ACIERTO. Clasificados los 17 (cero red): **1
caducidad real, 9 `Patrón 294`, 7 artefactos del censo.** Un repositorio puede servir un fichero por
tres razones y **sólo una hace caducar una celda**. ⇒ `Patrón 301`, con su regla operativa:
**escribir bar y pregunta en dos líneas y subrayar el sustantivo de cada una antes de sellar.**

**Y la única caducidad real va en la dirección cara.** `maicen/bim-guard`, celda
`agents/top.md:2907` *«Sin licencia»* del **2026-12-03 (pasada 25)**, sirve hoy `LICENSE@main` de
**34.522 B** = **`AGPL-3.0`**. **28 días, y el movimiento es de «desconocido» a copyleft fuerte.**
La nominación lo vendió como *«el único barrido que mueve celdas de verdad»*; movió **una** y la
movió hacia un **no más duro**. ⇒ `Patrón 306`.

**`143-P1` acierta en el borde y lo que enseña es la RECLASIFICACIÓN, no el número.**
7 de los 19 mueren al retirar los dos tokens, y **6 de los 7 son el par (familia, ausencia)** —la
clase que `Patrón 299` nombró en la 142 y que `143-P2` mide por el otro lado. **Las dos mitades de
esta pasada miden el mismo objeto con instrumentos distintos y coinciden**, que es el único control
cruzado real que tuvo.
🔴 **El séptimo abre una contradicción entre industrias:** `prhost/fnrh-sdk` enfrenta
`SIN CONCESIÓN` contra `PROPIETARIO`, **que para un estudio son la misma respuesta**; `retail` 89
escribió que son **opuestas**. **Ninguna de las dos lo ha medido** → nominación 5 de la 144.

**`143-D3` es el defecto más caro, y no publicó ni un dato falso.**
El barrido devolvió **0 de 238 con los controles en verde 5/5**: `IFS=$"\t"` es **sintaxis de
traducción** en bash, así que el lote partió los campos **por la letra `t`** y las 1.180 sondas
pidieron URLs inexistentes (`000`). **Los controles corrían por llamada directa; el número lo
producía `xargs`.** ⇒ `Patrón 304` + `Receta P143-3`. **Es `89-D2` de `retail` comprado por segunda
vez.** 🔑 **La guarda `NF != 5` lo habría cazado en la primera corrida, antes de que el `0 de 238`
pareciera un hallazgo.**

**`143-P6` cierra una nominación que cinco pasadas repitieron sin tocarla.**
El `200` de `curl -sI | head -1` es el **`CONNECT` del proxy**, no el estado del recurso; con
`%{http_code}`, **`-I` devuelve el `404` correcto**. **`curl -sI` no está roto: está roto leer su
primera línea detrás de un proxy.** ⇒ `Patrón 305`. **El síntoma estaba publicado siete veces en
este repositorio y la causa cero** (`grep` sobre los cuatro entregables = 0 antes de hoy).
🔑 **Cinco pasadas copiaron la nota de la anterior; ninguna pidió `%{http_code}` a `-I`.** Es
exactamente lo que `Patrón 300` castiga, cometido sobre una nominación en vez de sobre un patrón.

**✅ Y por primera vez esta KB midió su propia reparación.** La población sellada de «los 19» **da 17
hoy**: `odoo/odoo` (arreglado por la **141**) y `noi-techpark/transmodel-api` (por la **142**) ya no
se contradicen. 🔴 **El precio fue un control:** `odoo/odoo` estaba sellado como POSITIVO y **falla**,
porque se ancló en un DEFECTO y el defecto se reparó. ⇒ `Patrón 303`. **El número se publica con el
fallo declarado; lo que permite leerlo es que el control NEGATIVO acertó.**

## Nueve defectos (`143-D1`…`143-D9`)

`D1` la población de 19 da 17 · `D2` el control positivo caduca con el defecto ⇒ `Patrón 303` ·
**`D3` `IFS=$"\t"`, 5/5 en verde sobre 1.180 sondas vacías ⇒ `Patrón 304`** · `D4` un control
positivo extraído de la población que mide (`MobilityData/gbfs`) · **`D5` mi propio vocabulario de
ausencia casó `sin licencia comercial` dentro de «No sin licencia comercial» — `142-D4` cometido en
la pasada que lo audita** · `D6` una línea con DOS slugs atribuye el veredicto a los dos ·
`D7` el vocabulario no ve `CC0`/`CC-BY`/`EUPL`, 449 celdas ⇒ `Patrón 302` · **`D8` el denominador
«238 slugs de ausencia» está inflado: ≥7 de 17 no tienen celda de ausencia** · `D9` un `200` de
180 B es un PUNTERO a la licencia, no la licencia.

## Lo que esta pasada NO hizo, como se declaró antes de empezar

- **Nominación 3 de la 142 (ancla con alcance de encabezado): NO se corrió.** Esta pasada eligió
  profundidad en dos ejes en vez de tocar seis. **Sigue abierta con su bar intacto.**
- **Nominación 4 (cabecera SPDX como canal propio): NO se corrió, y el sobre dijo por qué** — exige
  adivinar la ruta de entrada de 238 repos y **la ausencia de una ruta adivinada no es la ausencia de
  una cabecera**. Se re-nomina con población explícita.
- **Nominación 1 de la 140 (canal de negación sobre toda la flota): INEJECUTABLE.**
  `gh api repos/{slug}` → **403**, quinta pasada que lo declara.
- **Nominaciones de permiso de escritura (licencia propia del repositorio, bloqueo de rotación): no
  son medibles desde dentro de una pasada.** Se vuelven a declarar **con su medición**.
