## 2026-12-31 — pasada 151: 🥇🥇 **El papel de una celda es propiedad de su TABLA, no de su FILA — y por eso el censo llevaba tres pasadas contando las TABLAS DE AUDITORÍA de esta KB como si fueran sus datos**

> **Ruido #91.** Censo medido sobre el commit `be088bb`, el 2026-12-31. **Cero red.**

- 🥇🥇 **`151-P3` REFUTADA**: la nominación 3 de la 150 predijo que clasificar el papel de la celda
  llevaría los multi-familia **a 0**. Medido: **de 35 a 24** con un clasificador **por fila**, y
  **de 35 a 16** con uno **por tabla**. **No llega a 0, y lo que queda no es ruido.**
- 🔑 **El hallazgo está en la diferencia entre 24 y 16.** Los 8 que caen al pasar de fila a tabla
  viven en bloques como `agents/top.md:9836–9873`, que son **las tablas de auditoría que esta KB
  publica sobre sus propias celdas** (`| slug | celda A | celda B | lo que de verdad pasa |`,
  `| slug | familias en celda |`). **Esas celdas no AFIRMAN una licencia: ENUMERAN las que la KB
  tiene registradas en otro sitio.** Mirada sola, una fila así es **indistinguible** de un dato.
  **La cabecera es lo único que lo dice, y un clasificador por fila nunca la ve.** ⇒ `Patrón 340`.
- **Reparto de papeles medido** (commit `be088bb`, 2.122 filas con slug y celda de familia):
  **DATO 1.718 · CORRECCIÓN 215 · AUDITORÍA 107 · ACUSACIÓN 81 · ÁMBITO 1.**
  **El 19 % de las celdas de licencia de esta KB no son afirmaciones de licencia.**
- 🔴 **`151-D5`: el censo distinguía MAYÚSCULAS en el slug**, así que
  `OpenTripPlanner/OpenTripPlanner` y `opentripplanner/OpenTripPlanner` eran **dos cajones** —
  **partiendo UNA contradicción en dos y sub-contándola**. Los slugs de GitHub no distinguen caja.
  Corregido con `.lower()`; al unirse, ese slug pasa a tener **tres** familias registradas
  (`Apache-2.0` · `LGPL` · `LGPL-3.0`), no dos.
- **De los 16 supervivientes, el lector v4 adjudica 6 con cero red** (ver `repos/foundations.md`):
  **3 son celdas MAL PUBLICADAS** (`openrouteservice` es `GPL-3.0` y no `LGPL-3.0`; `gbfs` es
  `CC-BY-3.0` y no `4.0`; `aphis-pet-travel-data` es `CC-BY` y no `CC0`) y **3 son la misma
  familia a dos precisiones**. **Los otros 10 no tienen cuerpo cacheado** ⇒ `151-G1`.
- 🥇 **Y uno de los 16 puede tener razón DOS VECES.** `Kamra-PMS/kamra-pms` registra `AGPL-3.0` y
  `Apache-2.0`, y `verticals/solutions.md` de esta misma KB dice que **cambió de licencia en 48
  horas** en noviembre de 2026. 🔑 **Dos lecturas de fechas distintas de un repositorio que
  relicenció no son una contradicción: son dos hechos. Una celda sin FECHA DE LECTURA no puede
  distinguir «me equivoqué» de «cambió».** ⇒ `Patrón 341`.

---
