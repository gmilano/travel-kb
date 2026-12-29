#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Appendea los patrones de la pasada 112 al final de `compose/patterns.md`. CERO RED.
Convencion MEDIDA: en travel los patrones son SERIE GLOBAL (`## Patron N`), no por pasada.
El ultimo publicado es el 178 (pasada 111) => esta pasada abre en 179."""
import re
RUTA = "compose/patterns.md"
texto = open(RUTA, encoding="utf-8").read()
ultimo = max(int(m.group(1)) for m in re.finditer(r'^## Patrón (\d+)', texto, re.M))
print(f"=== ultimo patron publicado: {ultimo}")
assert ultimo == 178, f"la serie no esta donde se creia: {ultimo}"

BLOQUE = r"""
## Patrón 179 — Una cota que la tasa base ya satisface no mide nada, y se cobra igual

**Caso medido (pasada 111 → obligación 139 de la 112):** `111-P1c` selló *«FP de la lista limpia ≤ el de la
receta anterior»* cuando el FP de la receta anterior **era 0**. Se midió `0 ≤ 0` y el marcador tuvo que
etiquetarlo *acierto flojo* **después** de cobrarlo. La 136 exigía la tasa base **al lado**; la 137, la de **la
otra dirección**; ninguna prohibía que la cota estuviera **donde ya estaba la base**.

**La receta:**
1. Al sellar, escribir tres cosas, no dos: la **cota**, la **tasa base** y el **MARGEN** = distancia entre
   ambas, en las unidades de la cota.
2. Si el margen es **≤ 0** —la tasa base ya satisface la cota— la predicción se sella **DECLARADA NO
   PUNTUABLE**. Se ejecuta igual y se publica como **comprobación**.
3. Una refutación en una comprobación **sigue siendo un hallazgo**; un acierto **no lo es**.

**Precio pagado por aplicarlo (pasada 112):** cuatro de once mitades quedaron no puntuables, incluidas
**las dos del canal obligado que esta KB llevaba doce y cinco pasadas cobrándose como aciertos** con una cota
(`0 repositorios nuevos`) idéntica a su tasa base (`0 repositorios nuevos`).

🔴 **Y el límite del patrón, medido en la misma pasada que lo estrena:** `112-P4a` tenía margen enorme (cota
≥ 50 %, base inexistente) y aun así **no podía fallar**, porque el OPERADOR —`git log -S` sobre un numeral
desnudo como `7`— devuelve algo en casi cualquier fichero: **373 de 373 (100 %)**, de los cuales sólo
**49 (13,1 %)** tienen un origen inequívoco. **El margen es necesario y no suficiente: hay que demostrar
además que el operador PUEDE devolver el valor que falsa.** ⇒ nominación de obligación 140.

## Patrón 180 — El nombre del OBJETO capta; el nombre de la FUNCIÓN lo posee el software general

**Caso medido (pasada 112), 330 fichas en una sola tabla:**

| Tipo de término | Agujas | Fichas | Positivos de dominio | Precisión |
|---|---|---|---|---|
| **Nombre del OBJETO o del FORMATO** | `mrz`, `visa` (111) + `bcbp`, `pkpass`, `emrtd` (112) | 150 | **112** | **74,7 %** |
| **Nombre de una FUNCIÓN** | `availability`, `inventory distribution`, `credential`, `wallet`, `ledger`, `refund`, `tile`, `spatial` | 240 | **0** | **0,0 %** |
| **Sigla de tres letras** | `otp` `crs` `rms` `ota` `pms` `gds` `bsp` `dtc` `sca` `pci` `pix` `h3` | 210 | 2 | ≈ 1 % |

**La hipótesis que esto refuta** —escrita y sellada antes de sondear— era *«la precisión correlaciona con la
LONGITUD del término»*. **Los términos-palabra dieron 0,0 % los ocho: son más largos y peores que las
siglas.** Lo que separa a `mrz` 96,3 % y `pkpass` 90,0 % de `refund` 0,0 % no es el largo: es que los
primeros **nombran una cosa que sólo existe en este vertical** y los segundos nombran algo que hace todo el
software del mundo. `wallet` devuelve criptomoneda; `availability` devuelve alta disponibilidad de bases de
datos; `tile` devuelve **gestores de ventanas en mosaico**; `inventory distribution` devuelve **28 cuadros de
mando de Blinkit**.

**Y el corolario que costó seis pasadas:** `pkpass` **ya estaba** en el vocabulario del filtro desde la
pasada 106 y había producido **cero** filas. Sondeado como aguja dio **27 de 30, las 27 nuevas**.
🔑 **Un término del vocabulario FILTRA lo que ya se trajo; no TRAE nada. Sólo una aguja trae.** Mantener un
vocabulario no es lo mismo que enumerar los objetos del vertical, y esta KB llevaba 112 pasadas confundiendo
las dos tareas.

**La receta:** para ingestar, hacer la lista de **artefactos, formatos y normas con nombre propio** del
vertical (`MRZ`, `BCBP`, `PKPASS`, `eMRTD`, `NDC`, `OSDM`, `GTFS`, `NeTEx`, `VDS`, `CIN`…) y sondear **cada
uno como aguja**. No sondear verbos ni capacidades.

## Patrón 181 — La precisión de un término es propiedad del término Y DEL CORPUS, no del término

**Caso medido (pasada 112):** los 8 términos que `Patrón 177` mandó podar por precisión < 10 % se podaron, y
se midió en **dos** corpus en vez de uno:

- Sobre las **420 fichas** traídas **buscando esos mismos términos en GitHub**: admisiones **242 → 114**, con
  **coste 0** en recuperación. La poda es claramente correcta.
- Sobre **`repos/foundations.md`**, 897 filas **ya curadas**: pierde **7 filas (3,18 %)** — y **6 de las 7
  llevan la sigla en su acepción del vertical**: `ota` = **OpenTravel Alliance** (el organismo de esquemas),
  `otp` = **OpenTripPlanner**, `gds` = **Global Distribution System** (una de las filas tiene 3.510★),
  `crs` = el **código de estación de National Rail**.

🔑 **El mismo término es basura en el corpus de ingesta y correcto en el corpus curado, porque el corpus de
ingesta se obtuvo buscando el término y por eso está dominado por su homónimo más popular.** Una cifra de
precisión sin su corpus pegado al lado no es un dato — exactamente la misma forma que esta KB ya había
medido para las cifras de adopción de mercado.

**La receta:** el vocabulario tiene **alcance por USO**, no uno global.
1. **ADMITIR** (decidir si una ficha recién traída entra): vocabulario **podado**.
2. **RETENER / CLASIFICAR** (decidir qué capa es una fila que ya está en la KB): vocabulario **completo**.
3. Nunca publicar una poda sin medirla en los dos, y **nombrar las filas perdidas una por una**: una pérdida
   del 3 % que incluye al organismo de esquemas del propio vertical no es una pérdida del 3 %.

## Patrón 182 — Una concesión puede ser una DISYUNCIÓN, y leer un fichero no la ve

**Caso medido (pasada 112):** [`wearekesk/identity-crates`](https://github.com/wearekesk/identity-crates)
publica **`LICENSE-MIT` y `LICENSE-APACHE`, las dos con HTTP 200** — la convención habitual de Rust para
*«MIT **O** Apache-2.0, a elección del licenciatario»*. **Tres canales, tres respuestas, ninguna completa:**
el lector de esta KB, que **para en el primer nombre que da 200**, publicó `MIT`; el campo `license` de la API
dijo `Apache-2.0`; y cuál de los dos sale del lector **depende del ORDEN de la lista de nombres**, no del
repositorio.

🔑 **Es el inverso de `Patrón 175`.** Allí la frontera de la licencia vivía en una **ruta** (`MIT` fuera de
`autogpt_platform`, Polyform dentro) y era **más restrictiva** de lo que la insignia decía. Aquí vive en una
**disyunción** y la verdad es **más permisiva** que lo que informaron los dos canales. **Las dos son
invisibles para quien lee un solo fichero y se detiene.**

**La receta:**
1. **No parar en el primer acierto.** Barrer la lista entera de nombres y quedarse con **todos** los que dan
   200. Coste: una petición más por nombre; beneficio: la disyunción aparece.
2. Si aparecen dos familias, publicar **`A` *O* `B`**, no una de las dos.
3. Comparar con el campo de la API **en las dos direcciones** (`Patrón 166`): un desacuerdo donde el fichero
   dice MIT y la API dice Apache-2.0 **no es un error de ninguno de los dos** — es la firma de la doble
   concesión. **Medido: 1 de 40 repositorios leídos.**
"""
open(RUTA, "a", encoding="utf-8").write(BLOQUE)
rel = open(RUTA, encoding="utf-8").read()
nuevos = sorted(int(m.group(1)) for m in re.finditer(r'^## Patrón (\d+)', rel, re.M))[-5:]
print(f"=== patrones tras el append: ...{nuevos}")
print(f"=== {len(texto.splitlines())} -> {len(rel.splitlines())} lineas")
assert rel.startswith("---\n"), "ABORTA: frontmatter tocado"
