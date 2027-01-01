# Puntuación — pasada 182 (`travel`) — 2027-01-01

Sobre sellado en **`2b3e112`**, antes de la primera consulta. **El sobre no se anotó**
(verificable con `git diff 2b3e112 -- compose/predictions_pasada182.md` = vacío).
Brazo B commiteado en **`7bc3e2d`**, **antes de abrir ningún cuerpo íntegro**, como exigía el control.

**Marcador: 4 ACIERTO / 1 REFUTADA.** La refutada es **la comparativa, y refuta al propio sobre.**

| Id | Veredicto | Medida |
|---|---|---|
| **`182-P1`** | 🔴 **REFUTADA** | **Brazo A (original + cuerpo íntegro) cambia 21 de 88; brazo B (arreglado + prefijo de 160 car.) cambia 29 de 88.** La cota decía *«ACIERTO si A > B»* ⇒ **A < B**. **Manda el clasificador, no la entrada truncada**, y el § 4 del sobre era una distracción. **88 de 88 cuerpos descargados (`200`), cero errores de canal.** 🔑 **La refutación SOBREVIVE a la métrica buena:** adjudicadas a mano las 46 filas en disputa, la exactitud es **oro 13,0 % < A 26,1 % < B 32,6 % < C 50,0 %** |
| **`182-P2`** | ✅ **ACIERTO** | **7 de 7** celdas en pie anotadas con calificador y `fichero:línea` (la cota pedía ≥ 5) ⇒ **quedan 0**. Segundo constructo censado (*«la única región con código»*): **8 celdas**, de las cuales **4 son afirmaciones y 4 MIDEN el constructo (50,0 %)**. 🥇 **Dos extras no sellados:** **2 de las 7 ya traían el calificador dentro** (el censo las marcó por leer sólo el encabezado), y **tres regiones distintas —EMEA, LATAM, APAC— reclaman el mismo absoluto en el mismo fichero** |
| **`182-P3`** | ✅ **ACIERTO** | Reescritura de `intel/market.md:2822` publicada como apéndice (*«una de las dos regiones donde el plazo no lo fija ninguna norma»*). **Irreparables por acotación: 3 de 52 adjudicadas (5,8 %)**, nombradas con `fichero:línea` — `intel/market.md:1588`, `compose/patterns.md:16211` y `:2822`. 🔑 **Y el mecanismo que las separa: un calificador ESTRECHA el alcance; cuando un par comparte el atributo hay que CONTAR** |
| **`182-P4`** | ✅ **ACIERTO**, y era la predicción **contra la nominación** | Sellado: *«ese NO es el instrumento»*. **Confirmado:** el culpable es **`compose/code/p179-manifiesto/barre179.sh`, líneas 8–9** — dos `grep -v` (lista negra de refs + lista negra de nombres de fichero de licencia) donde sólo funciona una lista blanca; **la línea 3 del mismo fichero declara ser «guarda contra `89-D7`»**. `enumera_poblacion.py` es inocente: su regex sólo emite lo que sigue a `https://github.com/`. **Las 5 entradas contaminadas nombradas y verificadas contra el remoto** (3 ficheros de esta KB + 2 rutas del interior del `LICENCE` de `swlines/CIFReader`); **`181-D4` decía 6 y enumeraba 5: corregido a 5 de 146 (3,4 %)** |
| **`182-P5`** | ✅ **ACIERTO** | **Los 7 sondeados.** **3 declaran por un canal NO probado antes**, con la cadena literal: `ZeroPass/dmrtd` **LGPL-3.0** (badge + **`LICENSE.LGPL`, grafía nº 11**), `OpenTravel/OTM-DE-Compiler` **Apache-2.0** (`pom.xml:108` → `apache2-license.txt`, que existe), `judsonmitchell/ClinicCases` **MIT** (prosa de README). **Cláusula dura cumplida:** de los 4 restantes, **1 privativo declarado** (`microblink/blinkid-android`, clave de producto = reserva de derechos) y **3 descuido** (cero señal en ningún canal) |

## Lo que el sobre se equivocó al creer, dicho aquí

1. 🔴🔴🔴 **El § 4 del sobre presentó como hallazgo nuevo, con 🔴🔴🔴, algo que la 181 YA había
   publicado como `Patrón 441`** (*«No clasificaba el fichero: clasificaba los 160 primeros bytes»*).
   **Causa: audité el instrumento antes de leer el fichero que documenta el instrumento.**
   ⇒ `182-D1`, y la nominación 1 de la 183 existe por esto.
2. 🔴🔴 **La cota `182-P1` midió CAMBIO, no ACIERTO**, y un recuento de cambios mete mejora y
   regresión en el mismo saco: **2 de los 21 cambios del brazo A EMPEORAN la celda** (`odoo/odoo` y
   `entur/osm-to-netex`, donde lo publicado era correcto). **El veredicto se sostiene con la métrica
   buena, pero por suerte y no por diseño.** ⇒ `182-D2`, y la regla de sellado de la 183.
3. 🔴 **Mi propio clasificador arrastra 4 regresiones** (`182-D3`, `182-D4`): SPDX buscado sobre el
   cuerpo entero pisa una cabecera correcta, y quitar *«All rights reserved»* de la clase privativa
   perdió dos EULA reales.

## Cumplimiento de la regla de sellado que compró la 181

- **Perdibles declaradas: 4 de 5.** **Y una se perdió** (`182-P1`) ⇒ la declaración era sincera.
- **Comparativa: 1** (`182-P1`), falsable en los dos sentidos y **no satisfacible haciendo el
  encargo**. **Es la única que se perdió, que es exactamente para lo que sirve.**
- **Población medida antes de sellar para las cinco** (`Patrón 443`), y la medida **volvió a cobrar**:
  reformuló la nominación 3 entera e **invirtió la nominación 4**, que fue el acierto más limpio.
- **La menos perdible era `182-P2`** (anotar es trabajo, no apuesta) y **acertó, como el sobre
  esperaba** — por eso llevaba la cláusula de separar afirmaciones de frases que miden, que es la que
  produjo el hallazgo de `Patrón 447`.
- **El marcador NO es perfecto**, así que la cláusula nueva de la 181 (*«si cierra perfecto, decir qué
  cota era menos perdible de lo que el sobre creía»*) **no aplica**. Se deja dicho igual: **`182-P4`
  era menos arriesgada de lo que parecía** — bastaba leer la línea 4 de `enumera_poblacion.py` para
  ver que no puede emitir `agents/top.md`, y eso **ya estaba medido en el § 5 del sobre**.
