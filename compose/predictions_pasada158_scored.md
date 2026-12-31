---
industry: travel
region: Global
updated: 2026-12-31
---

# 📊 Marcador — pasada 158 (travel)

**Sobre sellado:** `0c31527` (antes de la primera `WebSearch` y de la primera edición de celda).
**Contenido:** `ff90606`. **Este marcador va en su propio commit, después de la medición.**
**El sobre NO ha sido anotado** — verificable con `git diff 0c31527 -- compose/predictions_pasada158.md`.

## Resultado: **4 ACIERTO — 2 REFUTADA**, y uno de los aciertos se declaró semi-vacuo AL SELLARLO

🔑 **4 de 6 no es un buen pase por sí mismo. Lo que vale de esta pasada son las DOS REFUTACIONES**, y
las dos matan nominaciones que esta flota llevaba repitiendo: una **cuatro pasadas** (el sesgo LATAM) y
otra **catorce** (que el canal global seguía produciendo).

| Cota | Veredicto | Medición |
|---|---|---|
| `158-P1` las dos filas nombradas | ✅ **ACIERTO** | Las dos citas de la 157 **eran correctas** (verificado antes de editar) y las dos celdas llevan ya el alcance |
| `158-P2` consecuencia del campo de ruido | ✅ **ACIERTO (semi-vacuo, declarado en el sobre)** | 97 vs cabeza real **#245** = **148 ids por debajo** ⇒ ≥ 100 ✔; publicado desde **#246** ✔ |
| `158-P3` saturación regional, 15.ª | ✅ **ACIERTO** | 4 consultas regionales → **0 slugs de `github.com`** |
| `158-P4` el canal global NO está agotado | 🔴 **REFUTADA** | 4 consultas globales → **9 slugs, los 9 YA en los ficheros de contenido** |
| `158-P5` español y portugués en los detectores | 🔴 **REFUTADA** | **0 de 641** cuerpos de licencia, con **control positivo de 78** pasando en la misma corrida |
| `158-P6` el bloqueo de rotación sobrevive | ✅ **ACIERTO** | `rotation.json` empujado y **verificado** en `f70e07c`; `origin/main` sigue en **`c207cd9`, `next` = 6** |

### `158-P1` — ✅ ACIERTO

La cota tenía una pata de refutación explícita: *«REFUTADA si alguna de las dos líneas no contiene lo
que la 157 dijo que contiene»*, puesta porque la 157 había acusado a la 155/156 de citar líneas falsas.
**Las dos líneas contenían exactamente lo acusado.** `repos/foundations.md:3896` decía `**MIT**
(1.596 B)` plana; `agents/top.md:10448` decía `**Apache-2.0** @33 (13.759 B) | ✅ la KB tenía razón`.
Las dos llevan ahora el alcance **en la celda**, y el `LICENSE` de `apache/ofbiz` se re-leyó de los
bytes (`@trunk`, **13.759 B**) como control positivo del lector. **Borrados en los 8 ficheros de
contenido: 2, y son exactamente estas dos líneas.**

### `158-P2` — ✅ ACIERTO, y se selló sabiendo que ya estaba medido

**El sobre lo declaró antes de cerrarse** (*«por eso `158-P2` NO se sella como predicción: ya está
medida»*). Se puntúa porque la pata abierta —publicar bien— se cumplió: **#246–#253**, uno por fichero,
cada id exactamente una vez. 🔑 **Un ACIERTO declarado semi-vacuo vale más que un ACIERTO que finge
ceguera: `retail` cerró su `89-P1` «a más del doble» y no explicó nada.**

### `158-P4` — 🔴 REFUTADA, y es la refutación más consecuente

Catorce pasadas midieron saturación **regional** mientras el canal **global** seguía dando. Esta mide
**las dos mitades agotadas a la vez, por primera vez**: 5 de los 9 slugs están en **8 de 8** ficheros de
contenido. **La cota pedía ≥ 1 nuevo; salió 0.**

⚠️ **Y la cota incluía una cláusula anti-padding que resultó innecesaria** (*«un repo que no sea de
travel NO cuenta, aunque traiga licencia verificada»*): **no hubo nada que rechazar**. En `retail`
pasada 89 esa cláusula sí mordió (dos repos Apache/MIT verificados y descartados por no ser del
vertical). **Aquí el canal no trajo ni padding.**

### `158-P5` — 🔴 REFUTADA, y mata una nominación de cuatro pasadas

**0 de 641 cuerpos** en español o portugués. **El control positivo obligatorio (nominación 3 de la 157)
pasó: 78 cuerpos con `GNU GENERAL PUBLIC LICENSE` en inglés**, así que el cero es del dato.

🔴 **Lo caro: el mismo barrido sobre los 761 ficheros juntos devuelve 18 aciertos y la nominación se
declara ACERTADA.** Los 18 están en `*_bloques` —**prosa de esta KB**— y 16 de ellos son la palabra
`PROPIETARIO` escrita por nosotros. **La KB se habría usado a sí misma como prueba de un sesgo en
terceros.** ⇒ `Patrón 383`.

### `158-P6` — ✅ ACIERTO, y un acierto que no es un logro

Como el propio sobre advirtió: *«un ACIERTO aquí NO es un logro»*. Medido tras el empuje:

| | |
|---|---|
| `rotation.json` escrito y commiteado | `f70e07c` (`next` 6 → **7**, campo `travel` 23 → **253**) |
| Remoto, rama de sesión obligatoria | **`f70e07c`** ✅ verificado con `ls-remote` |
| Remoto, **`main`** de `gmilano/globant-kb` | **`c207cd9`** — `next` = **6** 🔴 |

**Y un nivel más abajo que la 157:** no se pierde sólo la rotación. `gmilano/travel-kb` arrastra **dos
ramas huérfanas** con **pasadas enteras** dentro —`...-23xl37` (4 commits, **pasada 144**) y
`...-xnohh5` (3 commits, **pasada 137**)—, de modo que **`main` va de la 136 a la 138 sin pasar por la
137**. ⚠️ **Acción humana, la única de esta pasada.**

## Cinco defectos, los cinco míos, y **tres los imprimió un control** antes de publicar nada

| Id | Defecto | Qué lo delató |
|---|---|---|
| `158-D1` | La clase `[–—-]` de `grep -E` **no casa la raya larga U+2013**: el extractor de rangos devolvió **0 de 59** | 🔧 **control positivo** `#241–#245`, que se **sabe** que existe |
| `158-D2` | Extractor sin cota superior: devolvió **2026** como cabeza de serie. Es un **AÑO**, de `#24 — 2026-12-28`; **el separador id/FECHA tiene la misma forma que un rango** | 🔧 cordura: 2026 ≫ 245 |
| `158-D3` | 🥇 Detector de AGPL por subcadena: **la §13 del GPL-3.0 se titula *«Use with the GNU Affero General Public License»*** ⇒ **todo GPL-3.0 marcado AGPL-3.0**, en dirección **RESTRICTIVA** | 🔧 **las celdas publicadas**, que llevan los BYTES (`Patrón 382`) |
| `158-D4` | **`curl` a `github.com` = 403 para TODO**, control positivo incluido ⇒ el código HTTP no es canal de existencia aquí | 🔧 **control positivo** `apache/ofbiz` (239 refs, vivo, **403**) |
| `158-D5` | Contaminación **endógena**: barrido léxico sobre un corpus que contiene la prosa del que barre | 🔧 separar `*_cuerpos` de `*_bloques` y publicar **los dos** números |

🔑 **La obligación 3 de la 157 (control positivo en todo instrumento que pueda devolver cero) se cobró
TRES veces en una sola pasada.** `89-D2` de `retail` la escribió, la 157 la nominó, y **aquí pagó**.
🔴 **Se re-nomina para la 159 por eso, no por inercia.**

## Lo que esta pasada NO pudo decidir

- **`144-G1`, decimoquinta pasada:** la celda no lleva **fecha de medición**, así que la discrepancia
  **11.357 B / 11.041 B** del `LICENSE` de OTAIP **sigue sin poder arbitrarse**. 🔑 **Y esta pasada le da
  el mejor argumento que ha tenido: `Patrón 382` funciona porque la celda lleva los BYTES; con la FECHA
  cerraría esto.** **Cambio de esquema del compilador: no se decide dentro de una pasada de ingesta.**
- **Si `yealexchen/flyai` es un fork o una copia manual de `alibaba-flyai/flyai`.** Ambos tienen **4
  refs** y `gh api repos/{slug}` es **403** en este entorno, así que **no hay canal para leer
  `fork: true`**. Se registra como **copia** por la URL del README (`Patrón 381`) y **se declara que la
  distinción fork/copia no se pudo probar**.
