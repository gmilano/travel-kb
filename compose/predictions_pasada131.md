# Sobre sellado — pasada 131 (`travel`)

**Commiteado ANTES de la primera búsqueda.** No se anota después (se verifica con
`git diff <este commit> -- compose/predictions_pasada131.md` = vacío).

## Convenciones MEDIDAS EN CÓDIGO esta pasada (no heredadas de `retail` ni de `media`)

Medidas sobre el árbol clonado. Idioma **castellano**; unidad **`pasada NN`** (la 130 cerró en
`213c574`). **CINCO ficheros APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); **los DOS `trending.md`
PREPEND** en la primera cabecera `## 2026-` (medidas hoy en **17** y **16**, y por eso **no se
publican como control**); **`intel/market.md` lleva bloque al EOF**. Las cuatro cabeceras
`### <Región>` bajo `## Opportunities by region` (**560**) están en **562 / 4847 / 10154 / 14938`**;
**`### Global` NO existe en este fichero** (`grep -c` = 0) **y no se crea**.

🔴 **Las anclas NO son control reproducible** (`128-D3`). Se miden inmediatamente antes de escribir
y se publican sólo en la higiene.

Ids: **`131-Pn`** (cotas), **`131-Dn`** (defectos), **`131-Mn`** (mediciones). 🔴 **En `travel` NO
existen `NN-Gn` ni `NN-Fn` ni `NN-Rn`.** `Patrón` es **secuencia GLOBAL** (la 130 cerró en **260**
⇒ ésta abre en **261**, medido con `grep`); las recetas son **`### 🧪 Receta P131-n`, por pasada**.
**`travel` NO tiene `Makefile`: `make gate` / `make accuse` serían un control FABRICADO**
(comprobado: `ls Makefile` → no existe). Serie de ruido: **#71**, desde
`max(campo 23, máximo local LEÍDO 70) + 1` — **el campo de flota va 47 ids POR DEBAJO**,
**decimoséptima pasada consecutiva**. **UN id por PASADA.**

## `131-M1` — EL CENSO QUE LA NOMINACIÓN 1 EXIGE, HECHO ANTES DEL SELLO, Y QUE REFUTA SU PREMISA

La nominación 1 de la 130 ordena: *«Séllese el bar DESPUÉS de contar cuántas de las 97 tienen
cuerpo cacheado, no antes»*, y añade *«**Cero red** (los cuerpos están en `pasada128_cuerpos/` y
`pasada130_spdx/`)»*. **Contado antes de sellar, con `pasada130_poblacion.json` y `ls`:**

| magnitud | medida |
|---|---|
| `POBLACION` en el fichero de la 130 | **98** (la 130 publicó **97** en prosa) |
| de ésos, **con cuerpo cacheado** en `pasada128_cuerpos/` | **1** (`Project-OSRM/osrm-backend`) |
| **sin** cuerpo cacheado | **97** |
| ficheros en `pasada128_cuerpos/` | **81**, de **63** repositorios distintos |
| textos canónicos en `pasada130_spdx/` | **24** |

🔴 **La premisa de la nominación 1 es FALSA, y por una razón estructural, no por un descuido:
la población de ausencia son celdas que dicen «sin fichero». Un fichero que no existe no tiene
cuerpo que cachear, así que `re.I` no puede cambiar su veredicto — no hay texto que releer.**
**La bandera sólo puede mover una celda donde SÍ se leyó un cuerpo.** ⇒ **la población correcta de
la nominación 1 no son las 97 celdas de ausencia, sino los 63 repositorios con cuerpo cacheado**
(81 ficheros) y los 24 textos canónicos. **Las cotas de abajo se sellan contra ESA población.**

## `131-M2` — UNA ENTRADA DE LA POBLACIÓN NO ES UN REPOSITORIO, Y PASA LA PRUEBA DE FORMA

`POBLACION` contiene **`GPL/LGPL`**. Casa `[A-Za-z0-9._-]+/[A-Za-z0-9._-]+` **perfectamente**, así
que ninguna prueba de forma lo rechaza. Su `procedencia` declarada es `repos/foundations.md`, y el
origen real es **PROSA**, no una celda: línea **5466**, *«tres son GPL/LGPL»*.
🔑 **Es `89-D7` de `retail` con ropa de `travel`: `owner/repo` y `FAMILIA/FAMILIA` son LA MISMA
FORMA.** Y explica la discrepancia 98/97 sin necesidad de suponer un error de recuento.
**Medido antes del sello; no se puntúa, se publica.**

---

# LAS COTAS

## `131-P1` — LA BANDERA `re.I` ES CORRECTA Y ESTE CORPUS CASI NO LA EJERCITA

`130-D1` dejó identificado que `familia()` normaliza con `re.I` y `concede()` **no**, probado sobre
los 24 textos canónicos y **sin aplicar**. Aplicada ahora sobre **los 81 cuerpos cacheados de los 63
repositorios**:

**Bar: la bandera cambia el veredicto de `CONCEDE` (de `false` a `true`) en ≥ 2 de los 63
repositorios.**

🔴 **La predicción que puede caer, y creo que caerá: saldrá 0 o 1.** Las cuatro familias que la 130
midió fallando (`EPL-2.0`, `ODbL-1.0`, `BUSL-1.1`, `Elastic-2.0`) son familias **de dato y de
fuente-disponible**, y los 63 cuerpos cacheados vienen del barrido de agentes y plataformas de
viaje de la 128, donde lo que se repite es MIT, Apache y GPL. **Si sale 0, el enunciado publicable
no es «la bandera no sirve» sino «cinco pasadas arreglando el lector han estado arreglando un fallo
que este corpus no ejercita», que es una conclusión sobre el PLAN DE TRABAJO, no sobre el lector.**

## `131-P2` — LA FAMILIA SIN NOMBRE SE RECUPERA POR EL VERBO, SIN FALSO POSITIVO

`Patrón 257`: `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense` **no contienen su propio nombre** en su
texto canónico ⇒ `familia()` devuelve `None` aunque **los tres conceden**. El arreglo nominado no es
un patrón de título sino **reconocer la familia POR SU VERBO cuando el título falta**.

**Bar: se recuperan 3 de 3, con 0 falsos positivos sobre los otros 21 textos canónicos.**

🔴 **Dónde puede caer: `BSD-2-Clause` y `BSD-3-Clause` comparten el verbo literal**
(*«Redistribution and use in source and binary forms… are permitted»*) **y se diferencian sólo por
una tercera cláusula.** Si el discriminante se pone en el verbo, **devolverá una familia ambigua
`BSD-2/BSD-3` y no 3 de 3** — y entonces el veredicto honesto es **2 de 3 con una ambigüedad
nombrada**, no 3. **Prefiero publicar la ambigüedad a publicar un `BSD-3` inventado.**

## `131-P3` — LAS CELDAS DE `7.047 B`: 13 CON HUELLA Y 7 SIN ELLA

Nominación 4. `130-P3` probó con `sha256` que `7.047` es **el canónico de 7.048 B menos el salto
final**, y dejó **13 celdas normalizables y 7 sin huella**.

**Bar: la unidad «celda» se reproduce — exactamente 20 celdas publican el tamaño `7.047`, de las
cuales 13 llevan `sha256` y 7 no.**

🔴 **Y aquí está la trampa que esta pasada se pone a sí misma: `grep -c '7\.047'` sobre los ocho
ficheros da 73, que NO es 20 ni 45.** `130-D4` cerró con que *«un recuento heredado sin su unidad
declarada no se puede ni confirmar ni refutar»* (`Patrón 260`). **Si las 20 celdas no se reproducen
contando CELDAS, la cota se declara REFUTADA POR SU PROPIA UNIDAD y se publica el número con la
unidad que de verdad lo genera.** Séptima pasada seguida en la que la unidad decide el número.

## `131-P4` — EL CANAL GLOBAL SIGUE SIN AGOTARSE

**Bar: las búsquedas GLOBALES obligadas devuelven ≥ 2 repositorios de viaje NUEVOS para esta KB,
con la concesión LEÍDA DEL FICHERO** (no del badge, no del campo `license` de la API).

🔴 **Condición de honestidad declarada antes de buscar, heredada de `retail` `89-P5`: un repositorio
que no es de viaje NO cuenta, aunque traiga licencia verificada.** Si la consulta devuelve
*frameworks* de agentes genéricos, **se nombran en la prosa y NO se escriben como fila de
`agents/top.md`**: rellenar con una licencia verificada sigue siendo rellenar.

## `131-P5` — LA OBLIGACIÓN REAL DE UN AGENTE EN LATAM NO ESTÁ EN UNA «LEY DE IA»

Nominación 5. *«Preguntar por "ley de IA" en LATAM lleva cuatro pasadas devolviendo proyectos de
ley; la obligación real está en otro cuerpo normativo.»*

**Bar: preguntando por DATOS PERSONALES y CONSUMO en lugar de «ley de IA», se cita ≥ 1 instrumento
NOMBRADO Y FECHADO, YA VIGENTE, que gobierne hoy a un agente de reserva, para ≥ 2 de los 3 países
(Brasil, México, Chile).**

🔴 **Si vuelven a salir proyectos de ley, la nominación se cierra al revés: no es que la pregunta
estuviera mal formulada, es que el instrumento vigente es GENÉRICO y la quinta pasada debe dejar de
buscarlo.** **Chile es el candidato a fallar**: su ley de datos personales es de 2026 y su vigencia
es escalonada, así que *«vigente hoy»* puede ser literalmente falso.

## `131-P6` — CONTROL: EL CANAL REGIONAL

**Bar: 0 repositorios NUEVOS por el canal REGIONAL.** Decimoséptima saturación consecutiva.
⬜ **Es un CONTROL y se EXCLUYE del marcador.** Se declara para que, si alguna vez devuelve algo,
se sepa que el canal cambió y no que esta KB dejó de mirar.

---

## Lo que esta pasada NO promete

- **NO** promete la nominación 3 (contar `LICENSES/` clonando 97 repositorios): **el coste se dice
  antes de gastarlo y no se gasta** — 97 clones por un canal que la 130 ya midió en **0 de 97**.
- **NO** promete la nominación 7 (ceguera de la API sobre los 236 de `99-M3`): **trigésima séptima
  pasada sin medir. Declarado, no prometido.**
- **NO** promete tocar los dominios oficiales de la UE (bloqueo de la lista de permitidos de la
  sesión, no «la UE»).
- **NO** reescribe ninguna celda antes de medir el delta (`128-P1`: arreglar antes de contar deja
  un bar vacío).

## Controles obligatorios que corren ANTES de publicar cifra

1. El `--autotest` del lector (MIT íntegro **CONCEDE**, `NOTICE` de Apache **NO CONCEDE**) imprime
   **PASAN** o no se publica nada.
2. Todo verbo nuevo de `131-P2` se prueba contra los **21** textos restantes antes de aceptarse.
3. Toda URL se verifica con `curl -s -o /dev/null -w '%{http_code}'` — **`curl -sI` da 403 en esta
   sesión** (decimoséptima pasada) y `000` es el proxy rechazando el CONNECT, **no un 404**
   (`129-D7`); `git ls-remote` devuelve `could not read Username` para inexistente **y** para
   privado, que **no es un 404** (`130-D5`).
4. La higiene se prueba con el **test de multiplicidad de líneas**, no con `--numstat` solo
   (`127-D8`, `128-D6`).
