# Sobre sellado — pasada 136 (`travel`)

**Sellado ANTES de la primera búsqueda de esta pasada.**
Este fichero **no se anota nunca**: el marcador va en
`compose/predictions_pasada136_scored.md`, en su propio commit, y la comprobación es
`git diff <este commit> -- compose/predictions_pasada136.md` = vacío.

Ids de esta pasada: **`136-Pn`** (cotas) · **`136-Dn`** (defectos) · **`136-Mn`** (medidas/higiene).

**Serie de ruido de esta pasada: `#76`**, publicada desde
`max(campo de flota 23, máximo local LEÍDO 75) + 1`. 🔴 **El campo `travel` de `rotation.json`
dice 23 y el máximo local realmente publicado es 75: el campo va 52 ids por debajo,
VIGÉSIMA SEGUNDA pasada consecutiva.** Y comprobado antes de publicar nada: el
`grep -o 'ruido #[0-9]*'` ingenuo sigue devolviendo **241** (`Censo de ruido`, otra serie con la
misma forma tipográfica) y habría saltado la serie viva **166 ids**. `obligación 124`, tercera
medición, otra vez **antes** del daño.

## 🔴 `136-M1` — LA ROTACIÓN: EL REF QUE SE LEE NO ES EL REF QUE SE ESCRIBE

**Medido al abrir, ANTES de sellar, y por eso se publica como MEDIDA y no como cota**
(`obligación 126`: una pregunta ya respondida no se sella).

La nominación 5 de la 135 pedía «empujar el fichero de rotación en su propio commit antes de dar
la pasada por cerrada». **La 135 hizo exactamente eso y lo verificó con `ls-remote`, y su cota
`135-P7` se puntuó ACIERTO.** Medido hoy:

| ref | `next` | `last_industry` | campo `travel` |
|-----|--------|-----------------|----------------|
| `origin/main` (`dcd1f68`) | **6** | **retail** | **23** |
| `origin/claude/ecstatic-mccarthy-u75r9r` (rama de la 135) | **7** | **travel** | **75** |

⇒ 🔑 **La 135 no incumplió su cota: la cumplió, y la rotación no avanzó igualmente.** El commit
existe y `ls-remote` lo confirma — **en la rama de sesión de la 135**, que ninguna pasada
posterior lee. Cada corredor clona la rama por defecto, lee `next: 6`, trabaja `travel`, y empuja
su rotación a `claude/ecstatic-mccarthy-<sufijo propio>`. **`origin` lleva 3.387 ramas
`claude/*`** y `main` no ha movido la rotación desde el 2026-12-28.

🔴 **Por eso la cota de la 135 era infalsificable en la práctica: `ls-remote` sobre la rama propia
se satisface SIEMPRE, y no es lo que hace avanzar la rotación.** Una cota que se cumple sin
producir el efecto que la motiva mide el acto, no el resultado. Es la forma de `135-P1` y del
«acierto vacío» de la 134 por **cuarta vez consecutiva**, y aquí con consecuencia operativa
medible: **seis pasadas de `travel` mientras once industrias esperan.**

⇒ **Esta pasada NO vuelve a sellar la rotación como cota.** Escribe el fichero y lo empuja a su
rama (es lo único que esta sesión tiene permitido: `main` no es rama de desarrollo autorizada), y
**publica el bloqueo con nombre y remedio para el dueño**, que es la única acción que puede
cerrarlo. Fingir que el push a la rama de sesión lo resuelve sería escribir un ACIERTO falso por
séptima vez.

## Poblaciones enumeradas ANTES de sellar (denominadores, no resultados)

Contado con `python3` sobre nombres de fichero y sobre JSON ya commiteados, y **leyendo los 9
cuerpos de `135-D5`** (se declara: sus familias ya me constan, así que ninguna cota de abajo
sella «nombrar los 9» como si fuese incógnita):

- **6 directorios** de cuerpos, **419 ficheros**, **405 nombres distintos**, **14 nombres en más de
  un directorio**, **36 parejas `main`+`master`** entre esos 405.
- 🔴 **Dos instrumentos commiteados de la MISMA pasada publican dos corpus distintos y nada los
  reconcilia:** `denominadores.py` excluye `pasada135_cuerpos` y dice **396 nombres − 36 fantasmas
  = 360 objetos reales**; `pasada135_fantasmas.json` los incluye y dice **415 − 46 = 369**.
  Ambos se llaman «objetos distintos reales». Denominador de `136-P3`.
- Los **9** cuerpos de `135-D5`, leídos: **5 `PolyForm-Noncommercial-1.0.0`**
  (`CarregaErvilhas/nap-dashboard`, `MikkoParkkola/trvl`, `abenassi/argentina-data-mcp`,
  `jeangnc/us-visa-bot`, `mater1996/travel-planning`), **2 `Elastic License 2.0`**
  (`SauloCruz/TipPool`, `cotletdev/omio-api-mcp-server`), **1 licencia propia source-available**
  (`Jxck-S/plane-notify`, adaptada de PolyForm Shield + Elastic) y **1 `Sustainable Use License`**
  (`n8n-io/n8n`). **Los 9 disparan el MISMO verbo y es el equivocado.** Denominador de `136-P1`.
- `familia()` nombra hoy **28** familias; **ninguna** de las cuatro de arriba está entre ellas.
- **426 filas** con marcador y slug (`obligación 125`), **102 celdas** desmentidas por la 135.

## Las cotas

**`136-P1` — AMPLIAR EL VOCABULARIO Y LA CAJA A LA VEZ, Y NO CREERSE EL VERBO.**
Un `compose/lector_concesion_v8.py` versionado añade `re.I` a `concede()` **y** las familias que
hoy no existen (`PolyForm-Noncommercial`, `PolyForm-Shield`, `PolyForm-Small-Business`,
`Elastic-2.0`, `Sustainable-Use`, `SSPL`, `Commons-Clause`) **y** el canal
`SPDX-License-Identifier:`.
*Bar: los **9** salen con **familia NOMBRADA**; **0 regresiones** de familia sobre los cuerpos que
hoy nombran una; **un control positivo y uno negativo por familia nueva**, los dos pasando; y
🔴 **0 de los 9 siguen atribuyendo su verbo a «OSL/AFL»**.*  **CERO RED.**
🔑 **Lo que esta pasada NO sabe y por eso es cota:** no cuántas familias hay (eso ya lo leí), sino
**cuántas regresiones produce tocar los dos ejes a la vez** y si el verbo se puede re-atribuir sin
romper los 99 veredictos `CONCESION` ya publicados.
🔴 **El filo medido al abrir:** con `re.I` a secas los 9 conceden **acreditando el verbo de
`OSL/AFL`**, que es una licencia **OSI aprobada**. No es «un cajón incompleto»: es atribuir a nueve
licencias que **prohíben facturar** el articulado de una que no lo prohíbe. **Mover de cajón sin
ampliar vocabulario no deja el dato incompleto, lo deja FALSO y hacia lo permisivo.**
Falsador: menos de 9 con familia, cualquier regresión, o un solo «OSL/AFL» superviviente en los 9.

**`136-P2` — «ALL RIGHTS RESERVED **EXCEPT AS GRANTED BELOW**» ES UNA CONCESIÓN, NO UNA NEGACIÓN.**
`NIEGA` lleva `All rights reserved` sin cualificar. `Jxck-S/plane-notify` abre con *«All rights
reserved **except as granted below**»* — la reserva **cualificada**, que es lo contrario de una
negación.
*Bar, predicción numérica: **≥ 3** cuerpos del corpus disparan `All rights reserved` **mientras el
mismo fichero concede**, el instrumento los nombra a todos y dice de cada uno si la reserva es
**CUALIFICADA** o **DESNUDA**, con los bytes citados.* **CERO RED.**
Falsador: **≤ 2**. 🔑 **Las dos salidas valen**: si son ≤ 2 el patrón es inocuo en este corpus y se
publica como tal; si son ≥ 3 es `89-D3` de `retail` (el «All rights reserved» del BSD leído como
propietario) **en traje nuevo y dentro de esta KB**.

**`136-P3` — UN SOLO CORPUS, Y LOS DOS NÚMEROS RECONCILIADOS A CERO.**
*Bar: `compose/denominadores.py` imprime **las dos** definiciones de corpus con su nombre, explica
el salto **360 ↔ 369** y **36 ↔ 46** con el delta **atribuido fichero a fichero**, y queda
**0 sin explicar**. Y **ninguna cota de esta pasada se sella sobre 396**.* **CERO RED.**
Falsador: un solo fichero del delta sin atribuir.

**`136-P4` — UNA SONDA EN VEZ DE DOS: `ls-remote --symref`.**
*Bar: la rama por defecto resuelta con **UNA** sonda para **≥ 20** repos del corpus, **≥ 95 % de
acuerdo** con lo que la 135 midió con dos sondas, y **≤ 1 sin resolver**.*
Falsador: < 95 % de acuerdo, o > 1 sin resolver.
🔴 **Y si el proxy rechaza `ls-remote` contra repos no adjuntos, eso NO es un falsador: es un
límite de fuente y se publica como tal** (`gh api repos/{slug}` ya es 403 en esta flota).

**`136-P5` — DOS CANALES DE REGULACIÓN, Y ESTA VEZ SE MIDE CUÁL PRODUCE.**
Las 4 consultas regionales mandadas se corren igual; además se corre el canal de
`allowed_domains` contra dominio oficial.
*Bar, predicción: el canal de **dominio oficial** produce **≥ 2×** afirmaciones regulatorias
publicables (fechadas y citadas de dominio oficial) que las 4 consultas regionales, y el
rendimiento de **cada** canal se escribe en número.* 
🔴 **Pendiente concreto heredado, se contesta sí o no:** ¿ha emitido ya la Comisión Europea la
decisión que podría adelantar el Anexo III del Reglamento de IA antes del 2-dic-2027?
Falsador: las consultas regionales igualan o superan al canal oficial.

**`136-P6` — ¿SIGUE SATURADO EL CANAL GLOBAL DE REPOSITORIOS?** La 135 lo midió en **0** y la 134
lo declaró agotado «y que no se rellena».
*Bar, predicción de SATURACIÓN: las 4 consultas globales mandadas devuelven **0** repositorios de
viaje nuevos para esta KB **con su fichero de concesión LEÍDO**.*
Falsador: **≥ 1**. 🔴 **Un repositorio nuevo con licencia de badge o de campo `license` de la API
NO cuenta**: ese campo ya falló **3 de 11** veces en esta flota, **2 hacia lo permisivo y 1 hacia
lo restrictivo** ⇒ ruido bidireccional, inservible en ambos sentidos.

## Controles obligatorios antes de leer cualquier veredicto

1. `V6.autotest()` y los controles del articulado **tienen que pasar** antes de medir nada
   (`89-D2`: una aserción negativa sola no es un control — al lado tiene que pasar algo positivo).
2. 🔴 **Los controles de `136-P1` se prueban contra los CUERPOS REALES del corpus, no contra
   fixtures recortadas** (`135-D2`: una fixture truncada casi hace publicar una acusación falsa
   contra un instrumento correcto).
3. Todo instrumento de esta pasada vive en **`compose/`**, no en el scratchpad (`134-M1`).
4. `curl -sI` es **403** en esta flota: se mide con `curl -s -o /dev/null -w '%{http_code}'`.
5. `gh api repos/{slug}` es **403**; `gh api search/repositories` y `raw.githubusercontent.com`
   funcionan.
6. Ningún número de este sobre se reescribe después. Si una población estaba mal contada, el
   error se publica en el marcador como defecto, **no se corrige aquí**.
