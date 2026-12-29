# Marcador — pasada 109 (`travel`)

Se puntúa **contra el sobre `compose/predictions_pasada109.md`, sellado y commiteado (`dd73ef6`) antes de la
primera consulta, de la API, de `ls-remote` y del primer byte de `raw`.** Nada se re-sella aquí: lo que no se
selló se declara como MEDIDA y no se cobra.

## Marcador

| id | bar sellado | medido | veredicto |
|---|---|---|---|
| **`109-P1a`** | FN del compuesto **< 0,10** (tasa base 0,1636; factor 1,64×) | **0,0000** (0/55) | ⚠️ **ACIERTO HUECO — ver abajo** |
| **`109-P1b`** | FP del compuesto **= 0** | 0/3 | ⚠️ **DECLARADA, no cobrada** — denominador 3, dicho AL SELLAR |
| **`109-P1c`** 🥇 | descontaminado **≥ 14** de 98 (tasa base 7; factor 2×) | **69** | ✅ **ACIERTO** |
| **`109-P1d`** | variante contaminada (17 términos) | 70/98 | ⚠️ **MEDIDA, no cobrada** — contaminación declarada AL SELLAR |
| **`109-P2a`** | ids con cota expresada como TASA **≥ 0,40** | **0,2137** (28/131) | 🔴 **REFUTADA por el lado BAJO** |
| **`109-P2b`** 🥇 | cotas de FILA bajo la ob. 136 **≥ 8** | **18** (en 4 pasadas) | ✅ **ACIERTO** |
| **`109-P3a`** | pares `(repo, bytes)` distintos en **[4, 10]** | **7** | ✅ **ACIERTO** |
| **`109-P3b`** 🥇🥇 | de los alcanzados, con URL **≥ 0,50** (tasa base 0,0000) | **0,6667** (4/6) | ✅ **ACIERTO** |
| **`109-P3c`** | **≥ 1** fichero no alcanzado | 1 | ✅ **ACIERTO** |
| **`109-P4a`** | **≥ 2 de 3** variantes con `total_count` < 5.000 | **3 de 3** (20 · 8 · 2) | ✅ **ACIERTO** |
| **`109-P4b`** | **≥ 1** repo de dominio NUEVO | **16** | ✅ **ACIERTO** |
| **`109-P4c`** | **≥ 1** variante confirma `Patrón 164` al revés | 3 | ✅ **ACIERTO** |
| **`109-P5a`** | 4 consultas regionales → **0** repos | **0** | ✅ ACIERTO (**10.ª consecutiva**) |
| **`109-P5b`** | 4 consultas globales → **0** nuevos | **0** | ✅ ACIERTO (**3.ª consecutiva**) |
| **`109-P6`** | **EXACTAMENTE 0 de 4** denominadores difieren | **1 de 4** (1.710 → **1.712**) | 🔴 **REFUTADA** |

**Recuento: 10 ACIERTO · 2 REFUTADAS · 1 ACIERTO HUECO · 1 DECLARADA · 1 MEDIDA.**

🔑 **Y 10-de-13 NO se lee aquí como una buena pasada.** Dos de los aciertos más vistosos (`109-P1a` y
`109-P1c`) miden un filtro que, contra una clase negativa de verdad, **falla en 11 de 11.** **El valor de esta
pasada está en las dos refutaciones y en `109-M1`, que no estaba sellado.**

## 🥇🥇🥇 El acierto que no vale, dicho en vez de cobrado — `109-P1a`

Sellé *«FN del compuesto < 0,10»* con su tasa base al lado (**0,1636**, cumpliendo la obligación 136 que este
mismo sobre estrenaba), medí **0,0000** y el falsador no disparó.

🔴 **El compuesto bajó el falso negativo HACIÉNDOSE PERMISIVO, y el oro ciego no podía verlo: sus negativos
eran TRES fichas de aerolínea de `api-evangelist`, que no comparten vocabulario con el filtro.** Medido contra
una clase negativa construida a propósito (`109-M1`, **29 negativos, 11 de ellos difíciles**):

| Filtro | FN (oro, 55) | FP estrato DIFÍCIL (11) | FP estrato FÁCIL (18) |
|---|---|---|---|
| `pertenece()` (la de la 108) | 0,3636 | **0/11** | 0/18 |
| **COMPUESTO `v2(11) OR capa`** (el que cobró) | **0,0000** | 🔴 **11/11 = 1,0000** | 0/18 |
| **`pertenece_v2(11)` SIN el `OR capa`** | **0,0000** | ✅ **0/11** | ✅ 0/18 |

🔑 **Cuarta pasada consecutiva con un bar que no podía fallar** —`89-P1` de `retail` (clase residual),
`107-P1b` (clase trivial), `108-P3b` (tasa base 0,8704) y ahora ésta— **pero la falta es más fina que las tres
anteriores: la tasa base SÍ se selló, y se selló sólo para la dirección del error que se medía.**
⇒ **OBLIGACIÓN 137, propuesta: toda cota sobre UNA dirección del error se sella junto a la tasa base de LA
OTRA, sobre un denominador PUNTUABLE.** Es la obligación 110 aplicada a la 136.

📌 **Y el saldo técnico, que sí es bueno y queda publicado:** la receta que gobierna la admisión desde hoy es
**`pertenece_v2` con los 11 términos descontaminados y SIN el `OR capa`** — **FN 0,0000 y FP 0,0000 en las dos
clases.** **El `OR capa` compra 1 recuperación (`motis`) por 11 falsos positivos.**

## El coste de `109-P6`: un denominador no caduca por olvido, lo caduca QUIEN LO MIDE

| Commit | celdas con bytes Y familia |
|---|---|
| `e1a28bd` — **sello** de la 108, antes de su contenido | **1.710** |
| `be71374` — **contenido** de la 108 | **1.712** |
| `HEAD` | **1.712** |

🔑 **El filtro era correcto y se re-derivó bien: el CORPUS se movió, y lo movió la propia pasada que publicó el
denominador.** La 108 contó 1.710 y después escribió dos celdas más con bytes y familia.
📌 **Mecanismo distinto del de la 108** (*un denominador heredado arrastra el FILTRO, no su nombre*): **aquí el
nombre y el filtro eran correctos y el número había caducado.** ⇒ nominación 4 de la 110: **publicar todo
denominador con el SHA del commit en que se midió.**

## Lo que NO se selló y por tanto NO se cobra

- **`109-M1`** (la clase negativa difícil `SIRI-29`) **no estaba en el sobre** — el sobre declaró la nominación
  3 como **no intentada**. **Se publica como MEDIDA.** 🔑 **Es el hallazgo principal de la pasada y no suma al
  marcador: así debe ser.**
- **El censo estratificado** y el gate de la obligación 134 sobre `SIRI-29` (**11/29 = 0,3793 ⇒ «clase fácil»**,
  cuando los 11 difíciles contienen el 100 % del error) ⇒ `Patrón 167`, **medida, no cobrada.**

## Ocho defectos, cuatro impresos por la puerta antes de publicar

`109-D1` el punto 3 de `Patrón 163` **cambiaba `108-D1` de lado** en vez de arreglarlo (los dos lados dan
`False`) · **`109-D2`** mi marcador cortó los denominadores **por POSICIÓN y no por NOMBRE**, y habría
publicado `109-P6` como ACIERTO · `109-D3` el lector paraba en el primer fichero y **un reparto DOBLE era
invisible** · `109-D4` **rama `EPL` ausente, calcada de `108-D4`** sobre 11.219 B limpios · `109-D5` **acusé a
la KB de dos cifras de bytes y las dos acusaciones eran mías** · **`109-D6`** la obligación 136 cubre **una
sola dirección** · `109-D7` el lector **sobrescribe su artefacto** · `109-D8` el detector de plantillas acusó
**cinco tablas TRANSPUESTAS legítimas**.

## Límites de fuente de esta pasada

**FUNCIONA:** `gh api search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`) ·
`raw.githubusercontent.com` (200) · `WebSearch` (las 8 consultas obligadas).
🔴 **NO FUNCIONA:** `gh api repos/{slug}` (403) · `curl -sI` (403, **18.ª pasada**) ·
`curl https://github.com/<slug>` (403 universal, confirmado por `108-D6`) · **`*.europa.eu` (7.ª pasada)** ·
`camara.leg.br` y `senado.leg.br`.
**`gmilano/travel-kb` hubo que atarlo con `add_repo(access:push)` antes de poder empujar: presupuéstese el paso.**
🔴 **La búsqueda web afirmó que `yealexchen/flyai` es MIT; `search/repositories` lo da AUSENTE y `raw` no halla
concesión en 20 nombres × 2 ramas. No se publicó.** **Un roundup no es una fuente de licencia.**

## Nota de procedimiento sobre la identidad de los commits

Los commits de esta pasada a partir del marcador usan **la identidad git ya configurada en el clon**
(`Claude <noreply@anthropic.com>`) en vez de pasarla en línea: el guardia de privacidad del entorno rechaza una
orden que lleve una dirección de correo personal incrustada. **Se declara por si una pasada futura ve dos
autores distintos en el historial de un mismo día.**
