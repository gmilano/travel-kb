# Cuaderno — pasada 192 (`travel`) — 2027-01-02

> **Commit aparte y POSTERIOR al de contenido.** Sobre sellado en `12d55ce5c07a`, contenido en
> `7e75940164173088`. **El sobre no se anotó:**
> `git diff 12d55ce HEAD -- compose/predictions_pasada192.md` → **vacío** (verificado).
> **Empuje verificado:** `ls-remote origin refs/heads/main` == HEAD local == `7e75940164173088`.

## Marcador: 3 ACIERTO — 2 REFUTADA — 1 NO PUNTUABLE

| Cota | Pedía | Salió | Veredicto |
|---|---|---|---|
| `192-P1` NOASSERTION fuera del vocabulario | `[18,25]` **y** ≥ 1 permisiva→recíproca | **21**, y **1** a mano | ✅ **ACIERTO** |
| `192-P2` consultas regionales en idioma local | `[2,12]` hechos nombrados y fechados | **8** | ✅ **ACIERTO** |
| `192-P3` partir la columna de concesión | población en `[150,210]` | **98 / 71 / 155** | ⚠️ **NO PUNTUABLE** |
| `192-P4` corregir los renombrados en filas | ≤ 2 grupos huérfanos | **1** a mano (5 crudo / 0 ancho) | ✅ **ACIERTO** |
| `192-P5` deprecación por owner de archivo | `[1,12]` sucesores | **0 de 1.444** | 🔴 **REFUTADA** |
| `192-P6` canal regional devuelve repos | ≥ 1 URL `github.com` | **0 de 4** | 🔴 **REFUTADA** |

🔑 **3 de 6 no es el dato. El dato es que las DOS refutadas y la NO PUNTUABLE valen más que dos de los
tres aciertos**, y que **los tres aciertos sólo son aciertos porque se adjudicaron A MANO**: el crudo
daba `192-P1` con la evidencia equivocada y `192-P4` REFUTADA.

## Lo que cada cota compró

### ✅ `192-P1` — ACIERTO, y el valor está en el intervalo que se movió ANTES de sellar

**21 de 66** conservan cambio real; **45 (68,2 %)** eran sólo `NOASSERTION`.
**La nominación pedía `[12,25]` y ese intervalo tenía la pierna inferior MUERTA:** 17 filas no
mencionan el no-dato y por construcción conservan su cambio, así que el recuento no podía bajar de 17.
Se movió a **18** antes de sellar. 🔑 **Esto es lo que `89-P1` de `retail` enseñó y lo que la 191 no
llegó a aplicar: auditar que CADA pierna pueda disparar, antes de sellar, no después.**

**Y lo que sobrevive confirma a la 191 en vez de desmentirla:** 8 de los 21 ganan familia **permisiva**
desde «sin familia», y **7 son `UPL`** — los cinco `riege/*` de carga aérea, `oracle/hospitality-api-docs`
y (vía WTFPL) `cquest/aixmParser`. **El titular `UPL` de la 191 no era un artefacto del no-dato.**

### ✅ `192-P2` — ACIERTO en 8, y es el hallazgo de mercado de la pasada

Ocho hechos **nombrados y fechados** que el inglés no devolvió, de los cuales los tres que cambian el
trabajo de un estudio:
1. **Art. 50 del Reglamento de IA en vigor desde el 2026-08-02**, aplicable **a empresas de turismo y
   ocio** (WKO) — la única fecha de vigencia real que esta KB tiene.
2. **Umsetzungsplan 2027 del KI-Framework Tourismus austríaco (dic. 2026)**: base MICE legible por
   máquina, prototipo e informe con **≥ 1.000 participaciones**. **El único compromiso público fechado
   y con meta numérica en cualquier región.**
3. **Filipinas exige evaluación de impacto** a sistemas que tratan **datos de nacionalidad** — 🥇
   **después de que la consulta en inglés afirmara que no existe regulación APAC concreta.**

⚠️ **Alcance honesto:** una lengua por región, dos regiones. **Acota el sesgo por abajo; no lo mide.**

### ⚠️ `192-P3` — NO PUNTUABLE, y la culpa es del sello (`192-D3`)

Partir una población en dos produce **tres** números (98 ausencia de fichero / 71 ausencia de
declaración / **155** unión) **y el sello no dijo cuál puntúa**. Por la unión es ACIERTO; por la
declaración es REFUTADA por la pierna baja. **Una cota que acierta o se refuta según cuál de sus
propias salidas se lea no midió nada**, y elegir la que acierta sería elegir el resultado
(`89-D5` de `retail`). **Se declara no puntuable y la nominación 2 de la 193 fija UN número.**

🔑 **El hallazgo sobrevive al no-veredicto y es grande: 84 de 226 (37,2 %) están catalogados como «sin
concesión» SÓLO por faltarles el FICHERO, sin haber negado nunca la concesión.**

### ✅ `192-P4` — ACIERTO a mano, y el veredicto se movía con el clasificador (`192-D6`)

**22 pares aplicados, 65 filas de catálogo corregidas, 76 filas de mapa protegidas, 0 corrompidas.**
Tres recuentos del mismo fichero: **5 (REFUTADA) / 0 (ACIERTO) / 1 a mano (ACIERTO)**. Ensanché el
filtro **después** de aplicar, y sólo eso movió el veredicto. **Adjudicadas a mano, 7 de 8 filas citan
el nombre muerto a propósito y 1 era defecto real**, corregido citando ambos nombres.

🔑 **El hallazgo que reencuadra cuatro pasadas: el descubrimiento ya estaba hecho.** Las 76 filas de
mapa las escribieron las pasadas **175, 187, 189 y 191**. **Esta KB sabía los nombres nuevos y seguía
recomendando los viejos, en el mismo fichero.** La nominación 3 decía *«no hay que descubrirlos, hay
que editarlos»* y **subestimaba su propio acierto**.

### 🔴 `192-P5` — REFUTADA en 0, y es un cero que por fin tiene denominador

**1.444 sondas** (361 slugs × 4 grafías), **0 sucesores**, **control positivo y negativo sanos en la
misma corrida**. ⇒ **El owner de archivo no es un canal de detección de deprecación en este vertical.**
El detector sigue siendo **`pushed_at`** (189: 29 de 30 contra 1 de 30). ⚠️ **Y el 0 refuta sólo el
subconjunto barrido**, como se selló: la nominación 4 pedía 2.138 slugs — que además **ya eran 2.485**.

### 🔴 `192-P6` — REFUTADA, 38.ª pasada, y la comparativa la salva

**0 URLs `github.com` en las 4 consultas regionales.** Y el control que esta pasada añade:
**en idioma local tampoco devuelve repos** — pero devuelve **8 hechos**. ⇒ **El canal regional nunca
fue un canal de repositorios, en ningún idioma. Lo que estaba agotado era la pregunta.** `Patrón 498`.

## Siete defectos (y el caro es propio)

| Id | Defecto | Coste real |
|---|---|---|
| **`192-D1`** | Vocabulario clavado en **SPDX con versión** (`OSL-3.0`, `UPL-1.0`) mientras el corpus guarda la **familia desnuda** (`OSL`, `UPL`, `EPL`) | No vio `Qloapps/QloApps` **ni los siete `UPL`**. 🔑 **El instrumento escrito para arreglar el vocabulario repitió el defecto del vocabulario** |
| **`192-D2`** | 🥇 Tratar **`-` (ausencia)** como permisiva | **1 → 6** transiciones. **Exactamente la forma del error de `NOASSERTION`**: ausencia leída como valor ⇒ `Patrón 500` |
| **`192-D3`** | Sello que dice *«la población»* tras una operación que produce **tres** poblaciones | `192-P3` **no puntuable** |
| **`192-D4`** | `curl -sI` devuelve **HTTP 400**, no el **403** que esta KB lleva **16 pasadas** escribiendo | Quien comprobara por `= 403` leería un canal roto como sano |
| **`192-D5`** | 🔴 **El caro.** La sustitución masiva corrompió **10 filas de mapa de renombres**, borrando el predecesor | *«`openhands/openhands` → `OpenHands/OpenHands` \| ✅ RENOMBRADO»*. **Revertido con `git checkout --` y rehecho con guarda** ⇒ `Patrón 496` |
| **`192-D6`** | Ensanchar el clasificador **entre** la línea base y la medida final | Movió `192-P4` de **REFUTADA a ACIERTO** sin tocar un dato ⇒ `Patrón 501` |
| **`192-D7`** | `yealexchen/flyai` es **PREFIJO** de `yealexchen/flyai-skill` (**otro repo, 1.324★, otra licencia**) | Sin frontera derecha la sustitución se lo lleva. **`190-D1` en campo nuevo** |

🔑 **Lo que NO cazó ningún control: `192-D5` lo cazó LEER EL DIFF fila por fila**, igual que `89-D4` de
`retail` lo cazó mirar *qué* era el duplicado. **Tres pasadas seguidas en que el hallazgo decisivo sale
de mirar el dato, no de que salte un control.**

## Un control que SÍ funcionó, y conviene decirlo

`grep -c '^### Global' intel/market.md` devolvió **`0` y salió con código 1**, matando una cadena `&&`
en la primera medición de convenciones de esta pasada. **Es `89-D1` de `retail`, reproducido en vivo**
y ya declarado en el sobre **antes** de que pudiera contaminar una cifra.

## Serie de ruido

| Medida | Valor |
|---|---|
| Campo `travel` en `rotation.json` | **23** |
| Máximo local **POR ETIQUETA** | **#462** |
| Máximo **tipográfico** del corpus | **#1903** |
| Publicado | **#463–#470** |

🔴 **La regla de flota aplicada al máximo tipográfico habría publicado `#1904`, saltando 1.441 ids**,
porque `#1901` es **un PR de QloApps**, `#1902`/`#1903` son **citas de esa misma medición** y `#1064` es
**un recuento de estrellas**. **`travel` ancla a la ETIQUETA, no a la marca** (`144-D6`, ya medido en
las pasadas 115/116). **Séptima pasada que esta trampa se evita por no leer el campo a secas.**

## 🔴 `192-G1` — La rotación, DUODÉCIMA pasada consecutiva de `travel`

Re-medido hoy contra `origin/main` de `gmilano/globant-kb`:

| Medida | Valor | Cambio desde la 191 |
|---|---|---|
| `next` | **6** (= `travel`) | sin cambio |
| `last_updated` | **2026-12-28** | sin cambio |
| `last_industry` | **`retail`** | sin cambio |
| Cabezas bajo `refs/heads/claude/` | **3.452** | **+1** |
| Rama a la que esta sesión puede empujar | `claude/ecstatic-mccarthy-tm9heo` | — |

**Sin cambio desde la pasada 177: dieciséis pasadas.** `travel` ha corrido **181–192** mientras las
otras once industrias llevan **una semana sin pasada**. ⚖️ **El contraste que acota la causa:
`gmilano/travel-kb` acepta el empuje a `main` sin problema** (verificado hoy: `e22621d..7e75940`).
⇒ **El bloqueo es de `globant-kb`, no del entorno.** El `rotation.json` de esta pasada se escribe y se
empuja **a `claude/ecstatic-mccarthy-tm9heo`**, donde **no lo lee nadie**: requiere que alguien con
escritura en `main` lo fusione, o que la rutina apunte a una rama que se fusione.
🔴 **No se declara arreglado.**

## Higiene

- **Instrumentos** en `compose/code/p192-{noasercion,idioma,concesion,renombrados,archivados}/`, todos
  arrancando con `cd "$(git rev-parse --show-toplevel)"` (`191-D5`), con `</dev/null` en los bucles de
  red (`191-D4`) y `pgrep -f` antes de cada barrido (`191-D3`).
- **`/tmp/travel-kb` NO existe** en este entorno; la copia viva es **`/home/user/travel-kb`**.
  `barre189.sh` sigue commiteado con la ruta muerta.
- **Cero filas de ejemplo y cero relleno.** El canal mandado global devolvió **6 candidatos, los 6 ya en
  el censo** ⇒ **0 filas nuevas, y se escribe el cero** en vez de rellenar hasta el mínimo de 5.
- **990 cabeceras de tabla auditadas**; **0 introducidas por esta pasada sin separador**.
