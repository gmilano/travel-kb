# Puntuación — pasada 178 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre (`predictions_pasada178.md`) **no se anotó**:
se deja con el error de `178-D5` dentro, que es el precio de la regla.

**Marcador: 5 ACIERTO · 0 REFUTADA · 1 NO PUNTUABLE.**
🔴 **Y el marcador es la mala noticia de la pasada.** Cinco de las seis cotas se satisfacían
**completando el encargo**; la única comparativa pura (`178-P6`) es la única que no se pudo puntuar.

| Id | Cota sellada | Resultado medido | Veredicto |
|---|---|---|---|
| **`178-P1`** | Nota fechada bajo `:35085` con `Ley 31814` y El Salvador **Y** veredicto de las otras 3 regiones **Y** recuento de cuántas de las 4 | Nota insertada en **`:35086`**; las 4 con veredicto; **3 de 4 llevan el defecto** (LATAM y APAC plenas, EMEA parcial, North America no) | ✅ **ACIERTO** ⚠️ *no era falsable: se cumple escribiéndola* |
| **`178-P2`** | ≥ 80 huecos nuevos auditados **Y** ≥ 3 contradicciones, separando parciales de plenas | **100** auditados (muestra con semilla 178, cuota por tipo). **3 contradicciones adjudicadas a mano: 1 plena** (`:18941`, *«la ley de IA aún no existe»* en LATAM, contra Perú en `:28815`) **y 2 parciales** (`:32536` APAC; `:2838` North America, que se contradice **dentro de su propia celda**) | ✅ **ACIERTO** |
| **`178-P3`** | Las 3 filas nombran el destino canónico **Y** concesión leída **del fichero** en los 2 `NOASSERTION`, con grafía y bytes | **`LetsFG/LetsFG`**: `LICENSE`, **2.173 B**, `main` y `master` ⇒ **MIT**. **`ipea/gtfstools`**: `LICENSE` **34 B** = fichero de **parámetros**; **`DESCRIPTION` 2.016 B** ⇒ **`License: MIT + file LICENSE`** ⇒ **MIT** | ✅ **ACIERTO** ⚠️ **con cláusula VACÍA**: la 1.ª mitad ya era cierta antes de empezar |
| **`178-P4`** | Flechas crudas del corpus completo **Y** pares reales **Y** crudas **> 121** | **317** crudas (definición de la 175, reconstruida) · **101** ocurrencias / **47** pares únicos (estricta) · **21 pares reales**. 🔴 La primera medición dio **98** y habría REFUTADO la cota **comparando dos instrumentos** | ✅ **ACIERTO** — la única que pudo perderse por los datos |
| **`178-P5`** | ≥ 2 de 4 relojes resueltos a fuente fechada con veredicto explícito | **3 de 4**: Colorado (reglas **2027-01-14** + **abstención del AG hasta 2027-04-14**, carta del 2026-12-11), Chile (idea de legislar **2026-12-22**, sustitutiva que **elimina riesgos/prohibiciones/multas**, indicaciones hasta **2027-01-08**), Brasil (**1.ª semana de febrero de 2027**). **Corea: NO resuelto** — suelo ~2027-01-22, sin anuncio del MSIT | ✅ **ACIERTO** |
| **`178-P6`** | Tasa de contradicción de `T1` **estrictamente mayor** que la de `T2` | El instrumento construido **propone candidatos, no los juzga**: laxo **98/100** (no mide nada), estricto **42/100** con falsos positivos a la vista. **`T1` tiene `n = 4`.** Leer `75 % > 61,9 %` como acierto sería **puntuar un instrumento más estrecho que la cota** (`89-D5`) | 🔲 **NO PUNTUABLE**, declarado |

## Lo que esta pasada deja y no estaba sellado

- 🔴🔴 **`178-G2`:** el constructo *«la única región donde»* aparece **77 veces** (69 en
  `intel/market.md`). Esta pasada verificó **1** y cayó. ⇒ nominación 1 de la 179.
- 🥇 **Cuarto canal de declaración** (manifiesto del ecosistema) y **corrección de media conclusión
  del pase 89 de `retail`** sobre los ficheros de parámetros. ⇒ `Patrón 421`.
- **Seis defectos** (`178-D1`…`178-D6`), **cinco en instrumentos de esta misma pasada**.
- 🔴🔴🔴 **`178-G1`**, la rotación: **23.ª pasada**, 3.435 ramas huérfanas (**+1 por ejecución**),
  `main` parado desde el **2026-12-28**, **once industrias sin pasada**. **Decisión del dueño.**

## Regla que esta pasada compra con su propio marcador

**Al menos 3 de 6 cotas deben poder PERDERSE sin que la pasada haya hecho nada mal.** Una cota que
se cumple *escribiendo lo que el encargo ya pide* es una **lista de control**, no una predicción.
**La 178 cerró 5–0 y ése es su peor dato.**
