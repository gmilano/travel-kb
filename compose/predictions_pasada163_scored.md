---
industry: travel
region: Global
updated: 2027-01-01
---

# 🎯 Marcador del sobre — pasada 163 (travel)

**El sobre (`compose/predictions_pasada163.md`) se selló en su propio commit (`ab9c3de`) ANTES de la
primera `WebSearch` y ANTES de la primera edición de celda. No se ha anotado** (verificable con
`git diff ab9c3de -- compose/predictions_pasada163.md` = vacío).

## Resultado: **5 aciertos, 2 refutaciones y 1 NO PUNTUABLE sobre 8 mitades — y el valor de la pasada está en las dos refutadas y en un defecto que cometí DENTRO de la propia pasada**

| Mitad sellada | Veredicto | Medido |
|---|---|---|
| `163-P1` (a) ≥ 15 de 24 resultan `CANON` | ❌ **REFUTADA, de raíz** | **0 de 24.** La 162 tenía razón en el fondo: sí eran renombres |
| `163-P1` (b) la clase no queda vacía: ≥ 1 renombre probado o ausente | ✅ **ACIERTO** | **15 de 24 `RENOMBRE_PROBADO`** por identidad de HEAD |
| `163-P2` (a) censo con `fork:true` > 1.980 resueltos | ❌ **REFUTADA** | **1.948** sobre el denominador de la 161 (1.991). La 161 dio 1.940 ⇒ **+8** |
| `163-P2` (b) ≥ 3 archivados nuevos | ✅ **ACIERTO** | **9 archivados** que ningún censo anterior vio |
| `163-P3` saturación regional, 20.ª | ✅ **ACIERTO** (semi-vacuo, declarado) | **0 slugs** de `github.com` en las 4 regionales |
| `163-P4` canal global, 6.º a cero | ✅ **ACIERTO** | **8 repos de viaje devueltos, los 8 ya publicados**; 4 no-travel excluidos por la cláusula |
| `163-P5` ≥ 50 % de los superlativos falsos o indecidibles | ⚠️ **ACIERTO AL 97,8 %** | **224 de 229.** Un bar al doble que vuelve a no medir nada |
| `163-P6` ≥ 1 de `flyai`/`transit` no necesita repunte | 🔲 **NO PUNTUABLE COMO SELLADA** | El predicado *«vivo bajo su propio nombre»* **no es medible aquí** (`163-D3`) |

## Lo que de verdad enseñó cada una

### `163-P1` — **la refutación vale más que el acierto, y las dos juntas valen más que cualquiera**

Predije que 15 de los 24 serían `CANON` porque la clase contenía `facebook/prophet` y
`All-Hands-AI/OpenHands`. **Fueron 0.** La 162 clasificó bien: **los 24 son renombres o no-indexados.**

**Pero la RAZÓN que la 162 publicó para los 24 era falsa.** Escribió, literal, *«el nombre canónico NO es
legible con los canales de este entorno»*. **Sí lo es**, y esta pasada lo probó para 15 con `<nombre>
in:name` + identidad de HEAD (`Patrón 397`).

🔑 **Una clasificación puede ser correcta y su explicación publicada ser falsa, y cuatro pasadas
heredaron la explicación sin tocar la clasificación.** Lo que se hereda no es el dato: es la frase.

### `163-P2` — **refutada, y el motivo es un muestreo que nadie cuestionó**

La cota la heredé **verbatim** de la nominación 1 de la 162, que era la 🥇🥇🥇 de la pasada anterior. Salió
**1.948 contra 1.980**, y la razón es que la nominación extrapolaba **9 forks en una muestra de 51** al
catálogo entero.

**Esos 51 eran los «invisibles»: exactamente los slugs que `search` no había podido ver.** Un subconjunto
definido por el fallo del instrumento **está enriquecido en la causa del fallo por construcción.** El
17,6 % de la muestra predecía ~370 forks; **hay 10 en 2.046 (0,48 %)**, y **un solo fork archivado** en
todo el catálogo (`FATMAP/liftie`).

⇒ **`Patrón 394` es correcto como MECANISMO y marginal como MAGNITUD.** El fork archivado invisible existe
—está nombrado— pero «re-censar el catálogo entero» costó **263 consultas para encontrar 1.**
🔴 **Acepté una cota 🥇🥇🥇 sin auditar su denominador. El sobre la copió verbatim y eso no es rigor, es
obediencia.**

### `163-P5` — **acierto al 97,8 %, que es el error de `162-P6` cometido por tercera vez**

El bar pedía ≥ 50 %; salió **97,8 %**. **Un bar que se cumple al doble no midió nada.** Lo útil es la
estructura, y ésta sí es nueva:

| Clase (excluyentes, suma = **229**) | N | % |
|---|---|---|
| `B_CONJUNTO_NO_ENUMERABLE` — nombra un conjunto que esta KB nunca enumera | **139** | 60,7 % |
| `C_CONJUNTO_SIN_NOMBRAR` — no dice de qué conjunto es el máximo | **85** | 37,1 % |
| `D_NO_ES_AFIRMACION` — habla del recuento, no del mundo | **3** | 1,3 % |
| `A_CONJUNTO_ENUMERABLE` — comprobable (cita `tema \`adsb\``) | **2** | 0,9 % |

**Sólo 2 de 229 son comprobables**, y las dos son **ciertas hoy**: `Jxck-S/plane-notify` sigue siendo el
segundo más estrellado del tema `adsb` (**2.556★**, detrás de `BigBodyCobain/Shadowbroker`, 12.042★) —
aunque la celda publica **2.554★**, dos de menos.

🔑 **La conclusión contradice la nominación 5 de la 162, que pedía FECHARLOS: una fecha sobre una
afirmación infalsificable la deja infalsificable.** Lo que hay que hacer con las 85 que no nombran
conjunto **no es fecharlas, es borrarlas o reescribirlas.**

### `163-P6` — **no puntuable, y la culpa es del sobre, no del mundo**

Sellé una cota sobre *«resulta `CANON` o vivo bajo su propio nombre»*. **Horas después, un control
positivo de esta misma pasada demostró que ese predicado no se puede medir aquí:**
`pytorch/torchrec` (renombrado) y `graphhopper/graphhopper` (canónico) **devuelven ambos `200 OK` en
`info/refs`, sin `301` ni cabecera `Location`.** Un repositorio renombrado sirve git bajo su nombre viejo.

**Lo que sí se puede decir, y se dice:** `yealexchen/flyai` → `alibaba-flyai/flyai` está **probado**
(HEAD `214bfcc62740…`, idéntico al de la 162) ⇒ ese repunte es correcto. `google/transit` **no obtuvo
candidato de mi canal**, mientras la 162 ya tenía `MobilityData/gtfs` probado ⇒ **el repunte correcto
existía y mi instrumento no lo vio.** El falsador (*«los dos repuntes eran correctos»*) **no se cumplió**,
pero la cota tampoco: **se registra como no puntuable y no se cobra como acierto.**

## Ocho defectos — tres impresos por un control antes de tocar un dato, y dos son míos dentro de la pasada

**`163-D0`** 🔴 **Impreso por el PRIMER control, antes de cualquier dato.**
`git ls-remote URL 2>&1 | head -2; echo $?` devuelve **el código de `head`, no el de git** — es decir `0`
siempre. **La primera corrida del control negativo imprimió `exit=0` para un repositorio inexistente.**
Repetido sin tubería: **128**. **Un control con tubería no es un control.**

**`163-D1`** 🔴 **Impreso por un control.** `repo:gmilano/no-existe-este-repo-163` y `repo:facebook/prophet`
devuelven **el mismo 422 de 316 bytes**. **El código no discrimina entre un repositorio inventado y uno de
20.577★**, y cuatro pasadas construyeron una taxonomía encima. `Patrón 399`.

**`163-D2`** 🔴 **Mío.** La clase POSIX `l[ao]s?` casa «la», «lo», «las», «los» y **no casa «el»** — el
artículo que el recuento buscaba. **El primer recuento de «el más estrellado» devolvió `1`.** El correcto
es **76**. 🔑 **No falló: devolvió un número pequeño y verosímil**, que es el modo de fallo caro. Familia
de `retail 89-D6`.

**`163-D3`** 🔴 **Mío, en el sobre.** `163-P6` selló un predicado (*«vivo bajo su propio nombre»*) que esta
misma pasada probó inmedible. **Sellar antes de medir es correcto; sellar un predicado sin comprobar que
existe un canal que lo mida, no.**

**`163-D4`** 🥇 **Mío, en el instrumento, y es el que vale la pena llevarse.** `canoniza163.sh` recupera el
nombre canónico buscando por el **nombre VIEJO** (`<nombre> in:name`), luego **no puede hallar, por
construcción, un renombre que cambie el nombre.** **Medido: 15 de 15 conservan el nombre, 0 lo cambian** —
y el contraejemplo lo tenía la pasada anterior (`google/transit` → `MobilityData/gtfs`).
🔴 **`VIVO_SIN_CANDIDATO` se leyó durante horas como «no tiene sucesor» cuando significa «no tiene sucesor
que conserve el nombre».** `Patrón 398`.

**`163-D5`** 🔴 **Mío, y ocurrió DENTRO de esta pasada.** Publiqué
`amadeus4dev/amadeus-ruby` → `amadeus4dev-examples/amadeus-ruby` como **la corrección** en dos ficheros…
y **después medí que el destino está archivado desde el 2022-12-21**. **Probar el nombre y probar la salud
son dos preguntas, y publiqué la respuesta a la primera como si contestara a la segunda.** Corregido en
sitio (`1/1` en `numstat`), **pero estuvo publicado y eso cuenta.**

**`163-D6`** Una cota 🥇🥇🥇 heredada **verbatim** cuyo denominador no auditó nadie (ver `163-P2`).
**Copiar la cota de la pasada anterior no es continuidad metodológica si no se audita su muestra.**

**`163-D7`** `sort -t'★'` falla con *«multi-character tab»*: **`★` es multibyte y no puede ser separador
de campo.** Trivial, pero imprimió un error en vez de ordenar mal — **que es el comportamiento que se
quiere de un fallo.**

## Lo que el sobre dijo que no podría decidir, y no decidió

- **Los 8 dominios de regulador de 6 jurisdicciones** (`162-G2`, **19.ª pasada**). Configuración de red.
- **La licencia de `gmilano/travel-kb`** (`162-G4`). Decisión del dueño.
- **Si las 4 consultas regionales mandadas deben sustituirse.** **20 pasadas a cero.** La evidencia está
  completa; **cambiar el canal mandado es decisión del dueño, no mía.**
- **La tasa de archivado del catálogo entero si `fork:true` no funcionaba agrupado**: el control **pasó**
  (7 sin `fork:true`, 8 con él, sobre un lote que contenía un fork conocido), así que la cota **sí** se
  pudo puntuar. Se declara que el control se corrió antes de leer el veredicto.

## Compromiso ejecutado: `159-G1` CERRADA

El sobre de la 162 dio un ultimátum: **retirar las 25 celdas o nombrar la fuente.** Se ejecutó, y la
respuesta honesta resultó ser **ninguna de las dos: SUSTITUIR**. Los cinco cuerpos candidatos, re-leídos de
los bytes hoy, miden **11.357 / 11.327 / 11.328 / 11.344 / 10.760 B**, con cinco hashes distintos y
**ninguno es 11.041 B** (control: `grep -c` = 0). Los cuatro primeros **reproducen byte a byte lo que
midieron la 159 y la 160**: tres pasadas independientes, el mismo número.

🔑 **La licencia que esas celdas publican (Apache-2.0) era CORRECTA; sólo la huella era inventada.
Retirarlas habría destruido un dato verificado para castigar a un identificador falso.** `Patrón 400`.
