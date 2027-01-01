---
industry: travel
region: Global
updated: 2027-01-01
---

# 🧮 Marcador — pasada 164 (travel)

**Sobre sellado en `4dcf155`, ANTES de la primera `WebSearch`. Contenido en `ce9f39f`.
Este marcador es commit aparte y posterior a la medición. El sobre NO fue anotado**
(`git diff 4dcf155 -- compose/predictions_pasada164.md` = vacío).

## Resultado: 5 ACIERTO · 1 REFUTADA — y el pase NO lo pagan los cinco aciertos

| Cota | Veredicto | Medido | Cota sellada |
|---|---|---|---|
| `164-P1` canal que ve renombres | ✅ **ACIERTO** | **9 de 9**, 8 de ellos distintos de `google/transit` | ≥ 4, con ≥ 3 ≠ `google/transit` |
| `164-P2` salud ≠ nombre (cero red) | ✅ **ACIERTO** | **5 de 15** archivados o parados > 12 m | ≥ 4 |
| `164-P3` la nom. 4 pide reescribir append-only | ❌ **REFUTADA** | **52 de 230** (22,6 %) en los dos `trending.md` | ≥ 100 |
| `164-P4` trazabilidad de adopción (cero red) | ✅ **ACIERTO** | **24 de 44** sin pregunta ni población | ≥ 4 |
| `164-P5` saturación regional | ✅ **ACIERTO** | **0 repositorios** de las 4 consultas regionales (7.ª vez) | 0 |
| `164-P6` las globales no están agotadas | ✅ **ACIERTO** | **6** repos travel, ausentes del censo, concesión leída | ≥ 1 |

🔑 **5 de 6 no es un buen pase aquí, y conviene decir por qué.**

- **`P4` se cumplió a SEIS VECES su cota y `P6` a SEIS VECES la suya.** Una cota que se cumple al
  séxtuplo no discriminó nada: estaba puesta donde no podía fallar. Es exactamente la lección que
  `retail` p89 compró con `89-P1` y que esta pasada volvió a pagar **dos veces**.
  ⇒ `Patrón 405`: **toda cota sobre «repositorios nuevos» lleva piso de ★ y ventana de `pushed_at`,
  o no se sella.**
- **`P6` es verdadera y casi inútil:** las 6 filas que la cumplen tienen **0–26 ★** y varias llevan
  18–32 meses paradas. **La única fila de esta pasada que se puede poner en una propuesta
  (`TelivityAI/otaip`, Apache-2.0, 50★, viva) NO vino de ninguna de las 8 consultas obligadas:
  vino del canal de renombre.**
- **`P1` es el acierto que sí vale**, y además cierra una clase abierta desde la 155.
- **Lo mejor del pase es la REFUTADA.** `P3` decía que la nominación 4 de la 163 era inejecutable por
  chocar con el append-only; medido, **178 de 230 superlativos están en ficheros editables**. La
  refutación **desbloquea** una nominación que habría quedado archivada por un motivo falso.
- **Y lo más caro del pase no es ninguna cota:** las **617 citas a nombres muertos** y la identidad
  `webkul/hotelcommerce` ≡ `Qloapps/QloApps` salieron de **mirar qué había alrededor del canal**, no de
  las seis preguntas selladas.

## Defectos de esta pasada (5), cuatro de ellos impresos por un control antes de publicar nada

- **`164-D0` (PRE-SELLO).** `curl -sI https://github.com` devuelve **`HTTP/1.1 200 Connection Established`**
  — la respuesta del **proxy al CONNECT**, no el estado del recurso. 🔴 **El `curl -sI` que el prompt de
  ingesta manda para «verificar cada URL» devuelve 200 para cualquier cosa, un 404 incluido.** En
  `retail` p89 este canal daba 403; **el síntoma cambió y el nuevo es peor, porque 200 parece éxito.**
  Toda la pasada usó `-o /dev/null -w '%{http_code}'`.
- **`164-D1`.** Un **`422`** de `search/repositories q=repo:OWNER/NAME` **no es ausencia: es firma de
  renombre.** Dos instancias positivas (`yealexchen/flyai` → `alibaba-flyai/flyai`, `hiborn4/travel-bot`
  → `HiBorn4/Travel-Agent`): las dos devuelven 422 **y existen**. 🔴 **Mi propio control negativo sellado
  —un repo inventado da 422— confundía las dos causas, porque ambas dan 422.** ⇒ `Patrón 402`, y la
  nominación 4 de la 165: **re-sondear todo slug que esta KB declaró ausente por un 422.**
- **`164-D2`.** `grep -oiE 'm[aá]s estrellad[oa]'` devolvió **0** donde la verdad es **230**: en una clase
  POSIX con UTF-8, `[aá]` no es «a o á». 🔴 **El valor devuelto fue CERO, que es el peor error posible
  aquí porque se lee como «este problema no existe» y habría cerrado la nominación 4 por inexistente.**
  Familia de `160-D1` y `retail 89-D6` — **tercera vez que esta flota compra la misma lección.** Se
  corrige usando el acento literal.
- **`164-D3`.** La primera medición de la doble identidad preguntó a **`censo163.tsv`** y dio **0 de 27**,
  un resultado limpio y tranquilizador. **Era estructuralmente imposible que diera otra cosa: el censo es
  la SALIDA de la resolución y los nombres viejos habían ido al fichero de fallos.** La pregunta correcta
  era por la prosa recomendadora, y ahí hay **617**. ⇒ `Patrón 404`. (Familia de `retail` p89:
  *pertenencia al corpus, no clasificación*.)
- **`164-D4`.** El instrumento de `P4` clasifica por heurística de palabras y **admitió al menos un
  párrafo que no es una cifra de adopción** (un párrafo de puntuación de `155-P5`). **Los 24 se publican
  como «≥ 23 reales» y los casos se imprimen íntegros para auditoría** en
  `compose/code/p164-adopcion/sin_traza164.txt`, en vez de publicar el 24 como cifra limpia.

**Instrumento escrito y NO usado, declarado:** `compose/code/p164-renombre/canon164.sh` implementa el
canal que la nominación 1 *proponía* (`user:<dueño> fork:true` + `<nombre> in:name`). **Queda en el
repositorio sin haberse corrido, y hay que decir por qué: por construcción no puede recuperar el control
positivo** — `google/transit` → `MobilityData/gtfs` cambia **nombre y dueño a la vez**, así que ni el
barrido por dueño ni el barrido por nombre lo alcanzan. **La propuesta de la nominación era insuficiente
y el canal bueno (`hash:`) es más barato: una consulta por slug.**

## Límites de fuente, re-verificados hoy con control positivo

| Canal | Estado | Control |
|---|---|---|
| `git ls-remote <url> HEAD` | ✅ **DISCRIMINA** | exit 0 `graphhopper` / exit 128 inexistente. **Sin tubería** (`163-D0`) |
| `gh api search/commits q=hash:<sha>` | ✅ **DISCRIMINA** | `68a4380e…` → `MobilityData/gtfs` (1) / sha inventado → 0 |
| `gh api search/repositories q=repo:` | ⚠️ **NO discrimina ausencia** | 422 tanto para ausente como para renombrado (`164-D1`) |
| `raw.githubusercontent.com` | ✅ **DISCRIMINA** | 200 / 404, con `-w '%{http_code}'` |
| `gh api repos/{slug}` | 🔴 **403** | «sessions are bound to their configured repositories» |
| `github.com` (HTML) | 🔴 **403 PARA TODO** | También para el control positivo ⇒ **sin canal de redirección HTTP** |
| `curl -sI` | 🔴 **INSERVIBLE** | Devuelve el 200 del proxy (`164-D0`) |
| Dominios oficiales de la UE | 🔴 **Inalcanzables** | Límite declarado desde 2026-11-23, re-confirmado |
| `WebSearch` | ✅ | Las 8 consultas obligadas corrieron |

## Tokens inservibles que esta pasada añadiría si no se marcan

`curl -sI` como verificación de URL; un `422` como prueba de ausencia; `[aá]` como «a o á»; un **0**
obtenido del corpus de SALIDA como prueba de que no hay duplicación; una cota sobre repositorios nuevos
**sin piso de ★ ni ventana de `pushed_at`**; **un enlace que responde 200 como prueba de que el nombre
sigue siendo el bueno**; y `make <algo>` en un repositorio que **no tiene `Makefile`**.
