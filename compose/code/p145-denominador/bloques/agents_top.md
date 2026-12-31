
## Pasada 145 (2026-12-31) — la población de ausencia de la 144 estaba filtrada por el vocabulario que venía a reemplazar, y las 86 celdas que publicó como «no afirman ausencia» afirman ausencia las 86

> **Serie de ruido #84–#85** (publicación canónica en `agents/trending.md`).
> **`145-P1` REFUTADA · `145-P2` ACIERTO en 0 · `145-P3` REFUTADA en 26 · `145-P4` ACIERTO en 4
> · `145-P5` ACIERTO en 103 · `145-P6` REFUTADA.** Sobre sellado en `compose/predictions_pasada145.md`,
> committeado en `dac88d2` **antes de la primera sonda y de la primera búsqueda**.

### 🥇🥇🥇 El hallazgo: `144-P1` midió una INTERSECCIÓN y la publicó como una re-enumeración

La nominación 1 de la 144 —la de tres medallas— mandaba **re-dividir todas las tasas de ausencia de
esta KB por «161 slugs / 200 celdas»**. Antes de dividir por un número hay que saber si el número lo
imprimió un instrumento. `145-P1` lo comprobó corriendo **`pertenencia144.py` VERBATIM** contra `HEAD`:

| origen | slugs | celdas |
|---|---|---|
| prosa publicada por la 144 (4 sitios) | **161** | **200** |
| su propio artefacto `pertenencia144.json` | **160** | **206** |
| el re-run del mismo código contra `HEAD` | **160** | **205** |

🔑 **Ningún miembro del par publicado coincide con ninguna medición.** El instrumento es reproducible
—160 slugs las dos veces—; **la prosa no lo es.** La diferencia 206 → 205 sí está explicada: la 144
retiró una celda de `verticals/solutions.md` *después* de escribir su artefacto. El **161** y el
**200** no tienen explicación: no los imprimió nada. 🔴 **La pasada 145 iba a dividir toda la KB por
un par que nunca se midió, y lo iba a hacer porque venía con tres medallas y un `Bar:` delante.**

### 🥇🥇🥇 Y la causa, que es peor que el número: la PUERTA

`144-P1` selló su población como *«las 3.134 filas entregables con slug»* más la regla
**R1 ∧ R2 ∧ R3**, con `R3` = el vocabulario estricto `AUS` de `clase143.py`. **El código hace otra
cosa** (`compose/code/p144-pertenencia/pertenencia144.py`, líneas 63-65 y 108):

```python
f142      = [r for r in filas if AUS_142.search(r["linea"])]   # <-- la PUERTA
celdas142 = [(r, s) for r in f142 for s in r["slugs"]]
for r, s in celdas142:          # R2 y R3 sólo se aplican AQUÍ DENTRO
```

**La población se construye con `AUS_142` —el vocabulario INFLADO que `144-P1` existía para
reemplazar— y R2 ∧ R3 se aplican sólo dentro de él.** Medido por `puerta145.py`, con el control de
contención impreso antes del veredicto (`CON ⊆ SIN = True`):

| conjunto | celdas |
|---|---|
| `AUS_142` ∧ R1 ∧ R2 | **291** |
| `AUS_143` ∧ R1 ∧ R2 (la regla **sellada**) | **227** |
| **intersección — lo que el código corrió, publicado como «200»** | **205** |
| unión | **313** |
| sólo `AUS_142`: ciegas para `AUS_143` | **86** |
| sólo `AUS_143`: ciegas para `AUS_142` | **22** |

🔴 **Ninguno contiene al otro** (`142⊆143 = False`, `143⊆142 = False`). **La «re-enumeración con
regla explícita» es la intersección de dos vocabularios, cada uno ciego a una clase de ausencia que
el otro sí ve.**

### 🥇🥇 Las 86 que la 144 contó como «no afirman ausencia» afirman ausencia las 86

Éste es el daño concreto, y se ve sin interpretar nada: basta contar la grafía que las admite.

| grafía que sólo ve `AUS_142` | celdas |
|---|---|
| `sin fichero de licencia` | **53** |
| `sin archivo de licencia` | **9** |
| `sin fichero de concesión` | **8** |
| `no hay fichero de licencia` | **6** |
| `sin licencia` | **4** |
| `no tiene licencia` | **2** |
| `no hay archivo de licencia` | **2** |
| `sin concesión` | **1** |
| `no tiene fichero de licencia` | **1** |

🔑 **Las 86 son afirmaciones explícitas de ausencia, y `AUS_143` no ve una sola de ellas** porque
`SIN LICENCIA\b` **no casa con `sin ARCHIVO de licencia`** — la palabra `archivo` se mete en medio, y
ésa es la grafía más común de esta KB. **El titular de la 144 —*«un tercio del denominador no
existe»*— no mide un denominador inflado: mide una regex que no sabe leer cómo escribe esta KB.**
El defecto se encontró porque **un control NEGATIVO falló**: se esperaba que las dos regex vieran
`sin archivo de licencia` y una no la veía. ⇒ `145-D1`, `145-D2`, **`Patrón 310`**.

### 🥇🥇 Y la asimetría no es simétrica en SIGNIFICADO: `no leído` no es una ausencia

Las 22 que sólo ve `AUS_143` entran por dos tokens: **`no leído` (14)** y **`NO USAR` (8)**.
**Ninguno de los dos afirma que el dueño no haya concedido nada.** `no leído` dice que **esta KB no
abrió el fichero**; `NO USAR` es un **veredicto** cuya causa puede ser ausencia, PolyForm o
propietario. Separadas en tres clases con frontera por la derecha (`vocabulario145.py`, 8/8 controles):

| clase | qué afirma | celdas |
|---|---|---|
| **A — AUSENCIA** | el dueño no concedió nada | **286** |
| **B — SIN MEDIR** | hueco de **esta KB**, no hecho del repo ajeno | **32** |
| **C — VEREDICTO** | «no usar», causa fuera del token | **10** |
| **A ∩ B** | | **0** |
| **B \ A** — dicen «no leído» y **ninguna ausencia** | 🔴 | **32** |

🔑 **`A ∩ B = 0`: ninguna celda dice las dos cosas, así que la confusión no está en los datos, está
en el vocabulario.** Y es la confusión más cara posible para un estudio: **`SIN MEDIR` es trabajo
pendiente de esta KB; `AUSENCIA` es un hecho del repositorio ajeno.** Meterlos en el mismo
denominador hace que el trabajo propio sin hacer parezca un defecto del mercado. ⇒ `145-D6`,
**`Patrón 311`**, `Receta P145-1`.

**Las 32 celdas `SIN MEDIR` son una cola de trabajo, no un hallazgo**, y varias son de peso:
[`apache/ofbiz`](https://github.com/apache/ofbiz), [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm),
[`camunda/camunda`](https://github.com/camunda/camunda), [`OFA-Sys/Chinese-CLIP`](https://github.com/OFA-Sys/Chinese-CLIP)
y [`cquest/aixmParser`](https://github.com/cquest/aixmParser) —esta última, *«WTFPL por badge, no por
bytes»*, la única fila de su tabla no leída—. **La lista completa, con fichero y línea, está en
`compose/code/p145-denominador/vocabulario145.json` (`B_sin_A`).**

### Una fila nueva, y es del canal que las ocho consultas obligadas no tocan

Las cuatro consultas globales y las cuatro regionales del prompt devolvieron **cero** repositorios que
esta KB no tuviera ya (`145-P6`). **El censo de ruido en portugués devolvió cuatro, verificados leyendo
su fichero.** Entra uno, el que es de dominio y de agente:

| Agente | Repo | Licencia (**LEÍDA del blob**) | ★ | Rama | Qué es, y qué NO se verificó |
|---|---|---|---|---|---|
| **O Roteiro** | [`ogallotti/o-roteiro`](https://github.com/ogallotti/o-roteiro) | ✅ **MIT** — `main/LICENSE`, **1.074 B leídos** (*«Copyright (c) 2026 Vinicius Gallotti»*) | **4** | `main` | **Skill de viaje para agentes de IA** en portugués: app de itinerario local. **Primera fila de esta KB encontrada por el canal de idioma y no por las ocho consultas obligadas.** 🔴 **4★ es un proyecto personal, no una base: entra como espécimen de dominio, no como fundación.** No se midió `pushed_at` ni actividad de issues |

**Los otros tres verificados y NO promovidos aquí** —[`Programou-io/OurTrip`](https://github.com/Programou-io/OurTrip)
(MIT, 1.079 B, 5★), [`eldermoraes/viagem-app`](https://github.com/eldermoraes/viagem-app) (Apache-2.0,
11.357 B, 12★) y [`mascenaa/Air`](https://github.com/mascenaa/Air) (MIT, 1.076 B, 5★)— **se publican en
`agents/trending.md` con su número de estrellas delante.** 🔑 **Son de dominio y están verificados, y
aun así 4–12★ es trabajo de estudiante: la obligación sellada de esta pasada dice que padding con
licencia leída sigue siendo padding, y un piso de estrellas es lo que esta KB le reprocha al pipeline
de julio.**

### Las dos filas que esta pasada parte en `agents/top.md`: ninguna

🔴 **`agents/top.md:8090` NO se partió, y es un hallazgo contra `Receta P144-1`.** La receta nombró
*«las cinco líneas con dos repositorios»*; esta línea tiene **un solo sujeto**
([`yealexchen/flyai`](https://github.com/yealexchen/flyai)) y su segundo slug es una **referencia
cruzada** —*«No confundir con `alibaba-flyai/flyai-skill`»*—. **Partirla habría inventado una fila.**
`R2` la excluye por el motivo correcto (la línea es ambigua **para una máquina**) y la receta prescribió
el arreglo equivocado: lo que falta no es partir la fila, es **marcar cuál de los dos slugs es el
sujeto**. ⇒ `145-D7`, `Receta P145-2`.

**Lo que sí se verificó de esa línea, leyendo los dos ficheros por separado** (`sonda145.sh`, 16 grafías
× 2 ramas, rama por defecto resuelta con `git ls-remote --symref`):
`yealexchen/flyai` → **0 de 32 rutas, vivo** (confirma las «52 rutas» publicadas);
`alibaba-flyai/flyai-skill` → **MIT, 1.070 B leídos** (*«Copyright (c) 2026 alibaba-flyai»*).

### 97 filas de este fichero y de los otros dos ahora dicen QUÉ obliga a hacer el repo que citan

`145-P5`, **ACIERTO en 103 de 103** (`obligacion145.py` + la corrección `obligacion145b.py`). La 144
midió que **ninguna** de las 103 filas con obligación de producto decía cuál era. Ahora las 103 la
dicen, con el deber **concreto por familia** y **sin cambiar el número de columnas de ninguna tabla**
(contado `|` fila a fila, y el número de líneas de los tres ficheros idéntico antes y después).

🔴 **Y la corrección que hizo falta en el camino, `145-D4`:** la lista `OBLIG` que la 144 selló mete
**`OpenStreetMap` entre las familias de licencia**. No lo es — **es una fuente de datos**. Las filas
que casan sólo ese token llevan licencia propia **Apache-2.0, MIT, GPL-3.0 o EUPL-1.2**, ninguna ODbL,
y una de ellas ni siquiera es un repositorio. **Anotarlas como si su concesión obligase en el producto
era sencillamente falso, y la primera corrida lo escribió en 103 filas antes de que se leyera la
salida.** Re-escritas con rama propia: **97 `⚖️ Obligación de producto` + 6 `⚖️ Obligación sobre el
DATO (no sobre esta licencia)`**. ⇒ **`Patrón 312`**.
