# Scorecard — pasada 124 (`travel`)

**Sobre sellado:** `compose/predictions_pasada124.md`, commit **`19f8651`**, **antes de la primera
búsqueda, del primer `ls-remote` de terceros y del primer `tree:0` ajeno.**
**Este scorecard es fichero aparte y commit aparte: el sobre NO se anota.**

## Resultado

| cota | qué pedía | medido | veredicto | mi predicción | ¿acerté la predicción? |
|---|---|---|---|---|---|
| **`124-P1`** | tras marcar, `A_RECOMIENDA_MODULO_SIN_AVISO` **= 0** | **0** (4 → 0; `B` 14 → 18; `C`/`D`/`E` intactas) | ✅ **ACIERTO** | ACIERTO | ✅ sí |
| **`124-P2`** | **≥ 3 de 30** con familia distinta de la publicada | **0 de 30** | ❌ **REFUTADA** | REFUTADA | ✅ sí |
| **`124-P3`** | **≥ 3 de 30** con concesión fuera de las 21 grafías | **2 de 30** | ❌ **REFUTADA** (a una fila) | ACIERTO | 🔴 no |
| **`124-P4`** | las 4 consultas regionales → **0 repos nuevos** | **0** | ✅ **ACIERTO** | ACIERTO en 0 | ✅ sí |
| **`124-P5`** | las consultas globales → **≥ 2 repos nuevos** | **0** (los 10 candidatos ya estaban en el corpus) | ❌ **REFUTADA** | REFUTADA | ✅ sí |

**SCORECARD: 2 ACIERTO · 3 REFUTADA.** Predicciones declaradas acertadas: **4 de 5**.

## Lectura

🔑 **Mismo 2 de 5 que la 123, y por el mismo motivo: las dos cotas acertadas enseñaron poco.**
`124-P1` confirmó **mi propio arreglo** (útil como control, no como hallazgo) y `124-P4` fue la
**décima saturación regional consecutiva**. **El valor de la pasada está en las tres refutaciones y
en los dos defectos:**

- **`124-P2` se refutó CONTRA MI PROPIO INSTRUMENTO.** El único `cambia=SI` de la tabla
  (`openrouteservice`: publicado LGPL-3.0, leído GPL-3.0) resultó ser **`124-D1`**, no un error del
  corpus: el repositorio trae **`LICENSE` (GPL) y `LICENSE.LESSER` (LGPL)** y mi lector tomó
  `head -1`. ⇒ **se puntúa 0, no 1**, y de ahí salió **`Patrón 237`**. **Es la segunda pasada
  consecutiva con una cota refutada contra un instrumento propio roto (`123-P3` lo fue).**
- **`124-P3` se quedó a UNA fila** del bar, como `123-P2`. Las dos que salieron son reales y
  opuestas entre sí (`license.txt` en minúscula; `LICENSE.template` con 1.074 B de MIT íntegra)
  ⇒ **`Patrón 239`**. **El canal `tree:0` mejora el sondeo de grafías en 6,7 %, no en el grueso:
  no lo jubila, y `Receta P124-3` lo deja escrito para que nadie lo prometa.**
- **`124-P5` en 0 con señal nueva:** la 123 midió 0 porque lo hallado no pasaba el filtro; **la 124
  mide 0 porque lo hallado YA ESTABA ESCRITO** (entre 12 y 132 menciones previas por candidato).

## Lo que la cota NO pedía y resultó ser el hallazgo mayor

**`Patrón 238`:** **9 de 30 (30 %)** de las filas insignia tienen rama por defecto **fuera de
`main`/`master`**, con una familia nueva —**versión (`19.0`, `20.0`)**— que **no se adivina probando
nombres**. `Patrón 228` llevaba cuatro instancias contadas de una en una.
🔑 **Ninguna cota de este sobre lo pedía. Salió del censo de ramas que el instrumento tenía que hacer
igualmente para poder clonar.**

## Defectos

**Cinco, los cinco míos.** Los dos que valen:

- **`124-D1`** — `head -1` sobre varias candidatas devolvió la **mitad GPL de un par LGPL**, y
  🔴 **la API de GitHub devolvió el mismo valor incompleto**: una verificación cruzada **habría
  confirmado el error**. ⇒ *Dos fuentes que coinciden no se corroboran cuando pueden fallar por el
  mismo motivo.*
- **`124-D2`** — 🔴 **dos métodos contaron `4` y no comparten NI UN MIEMBRO.** El `grep` por línea
  dio 4 líneas que caen en bloques de clase **`C`, `D`, `C`, `C`**; el análisis por bloque dio 4 de
  clase **`A`**. **Intersección verificada: vacía.** Quedarse en el `grep` habría dado **el número
  correcto por el motivo equivocado**, marcando los cuatro bloques que no eran, **y el total habría
  cuadrado**.

Los otros tres (`124-D3` barrido sólo de la raíz, `124-D4` rama de respaldo blanda en el lector de
familias, `124-D5` `column -t` inexistente) están en `intel/trends.md` de esta pasada.

---

*Puntuado el 2026-12-30. Serie de ruido `#64`.*
