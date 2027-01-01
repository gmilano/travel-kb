# Adjudicación a mano — `T4_OTRO` subfamilia **NORMA/LEY** — pasada 180 (`180-P3`)

🔴 **Primero, la población, porque invalida la `n` de la cota.** La nominación 3 de la 179 dijo
*«Quedan **~195** `T4` sin auditar»*. **Medido: quedan 117**, no 195 — la cifra de la nominación es la
población **anterior** a que la 179 tomara sus 80 (197 − 80 = 117). De esos 117, bajo el clasificador
publicado en `t4norma180.py`, la subfamilia **NORMA/LEY son 39**.
⇒ **La cota `180-P3` pedía ≥ 60 NORMA/LEY. No existen 60. Se adjudican los 39, que es el CENSO
COMPLETO de la subfamilia disponible, no una muestra.**

🔴 **Segundo: la estratificación de la 179 NO es reproducible.** `adjudicacion_t4_179.md` tiene 52
líneas y publica la tabla (NORMA/LEY 2/25 = 8,0 %) **sin la asignación por hueco**. No se puede saber
cuáles eran esos 25. Por eso esta pasada **publica su clasificador** (`t4norma180.py`, regex `NORMA`)
para que la 181 pueda reproducir o refutar la partición.

## Resultado — censo de 39

| | n | tasa |
|---|---|---|
| **PLENAS** | **1** | 2,6 % |
| **PARCIALES** | **2** | 5,1 % |
| **Contradicciones (plenas + parciales)** | **3** | **7,7 %** |
| EN PIE | 36 | 92,3 % |

🔑 **7,7 % contra el 8,0 % que midió la 179 sobre 25. La estratificación REPRODUCE** — y ahora sobre el
censo entero de la subfamilia, no sobre una muestra de 25 con 2 eventos.
🔑 **Y las otras subfamilias siguen sin tocarse esta pasada: la cota mandaba dejarlas en paz.**

## Las tres, con cita

1. 🔴🔴🔴 **PLENA — `intel/market.md:33097`**
   > «**No hay una sola norma de jurisdicción APAC nombrable con fuente.**»

   Refutada por **`intel/market.md:31121`**, que está **~2.000 líneas ANTES en el mismo fichero** y
   nombra **cinco** jurisdicciones APAC con norma, fecha y fuente: **Corea del Sur** (*AI Basic Act*,
   en vigor **2026-01-22**, con alcance extraterritorial), **Vietnam** (**2026-03-01**), **Taiwán**
   (**2026-01-14**), **China** (etiquetado desde **2025-09-01**) e **India** (etiquetado).
   Y `intel/market.md:31270` abre la sección APAC con *«**dos leyes entraron en vigor este año**»*.
   🔑 **La celda que refuta no llegó después: ya estaba escrita, más arriba, en el mismo fichero.**
   🔑 **Y no es una celda suelta: es la MISMA sección de canal regional que produce la #26 de
   `180-P2`** (*«APAC … la que no tiene regulador citable»*). **El defecto es la sección, no la línea**
   — exactamente lo que la 179 concluyó de la sección de Perú.

2. ⚠️ **PARCIAL — `intel/market.md:3824`**
   > «**NO HAY LEY HORIZONTAL DE IA**» *(North America)*

   Cierto **a nivel federal**, escrito en absoluto. Esta misma KB documenta el **Colorado AI Act**
   (reglas **2027-01-14**, abstención del AG hasta **2027-04-14**, `intel/market.md:35439`), que es
   **horizontal y estatal**. ⇒ Le falta el calificador «federal».
   🔑 **Es el MISMO defecto que la 179 adjudicó en `intel/market.md:23666`, en otra celda.** Dos
   instancias en dos pasadas ⇒ **no es un desliz, es un hábito de redacción de esta KB.**

3. ⚠️ **PARCIAL — `intel/market.md:3118`**
   > «**La región no tiene obligación** y tiene la mayor presión comercial del mundo. No existe ley
   > federal …»

   La segunda frase acota correctamente a *federal*; **la primera no acota y es la que se lee**.
   Contradicha por el mismo `intel/market.md:35439`. ⇒ **PARCIAL** por la misma causa que la #2.

## Por qué las otras 36 están EN PIE (y no es indulgencia)

**31 de las 36** son declaraciones sobre **LO QUE ESTA KB MIDIÓ**, no sobre el mundo: *«no se
encontró»*, *«no localicé»*, *«Hueco declarado»*, *«no hay cifra nacional de obligados»*, *«NO HAY
SIZING»*. ⇒ **`Patrón 430`: no tienen con qué chocar.** Las 5 restantes son afirmaciones acotadas a
un instrumento, a un país o a una norma nombrada (p. ej. *«en China no existe una norma análoga a
EC261»*, `:12963`), y ninguna celda del corpus las contradice.

🔴 **Una observación sobre el clasificador, declarada:** `intel/market.md:25403` entró en NORMA/LEY
porque la regex casó *«bajo una LEY»* en una frase que habla de **identificadores de licencia**, no de
normas. **1 falso positivo de 39 (2,6 %) en el clasificador.** Se deja dentro y se declara en vez de
retirarlo en silencio, para no mover el denominador después de ver el resultado.
