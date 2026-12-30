# Marcador — pasada 126 (`travel`)

**Puntuado DESPUÉS de la medición, en commit SEPARADO del sobre.** El sobre
(`compose/predictions_pasada126.md`) se commiteó en `2d0a0e5` **antes de la primera búsqueda**;
el contenido, en `abec0bb`. **El sobre NO se anota** (se verifica con
`git diff 2d0a0e5 -- compose/predictions_pasada126.md` = vacío).

## SCORECARD: 2 ACIERTO · 4 REFUTADA

| Cota | Bar sellado | Medido | Veredicto | Mi predicción | ¿Acerté? |
|---|---|---|---|---|---|
| `126-P1` | población testable **≤ 8** de 39 | **12** | 🔴 **REFUTADA** | ACIERTO | ❌ |
| `126-P2` | desajustes **≥ 2** (≥ 1 nuevo) | **1** real, **0 nuevos** | 🔴 **REFUTADA** | ACIERTO | ❌ |
| `126-P3` | pasan a conceder **≥ 2** de 5 | **2** | ✅ **ACIERTO** | REFUTADA | ❌ |
| `126-P4` | familia cambia 8→15 líneas **≥ 1** | **0** | 🔴 **REFUTADA** | REFUTADA | ✅ |
| `126-P5` | regionales devuelven **0** repos | **0** | ✅ **ACIERTO** | ACIERTO | ✅ |
| `126-P6` | globales devuelven **≥ 2** repos nuevos | **0** | 🔴 **REFUTADA** | REFUTADA | ✅ |

**3 de 6 predicciones acertadas.** 🔑 **Y el reparto importa más que la cuenta: las TRES que fallé
son las tres que enseñaron algo.**

- **`P1` y `P2`**, predichas ACIERTO y refutadas, produjeron **`Patrón 244`** (11 → 6 → 1 según la
  unidad de comparación) y **`Patrón 245`** (`Patrón 240` era un caso, no una clase: 429
  instrumentos, 0 hermanos).
- **`P3`**, predicha REFUTADA y cumplida, **se ganó por la razón equivocada**: de los 2 que pasaron
  a conceder, **uno es el boilerplate del apéndice de Apache**, que remite a la licencia sin
  otorgarla. **El número real de concesiones recuperadas es 1 de 5 — exactamente lo que el sobre
  predijo EN PROSA mientras el bar decía lo contrario.** De ahí **`Patrón 243`**.
- **Los dos aciertos no enseñan nada:** `P3` estaba mal contado y `P5` es la **duodécima**
  saturación regional consecutiva — **un bar que ya no puede fallar y que por tanto ya no mide.**

## 🔴 El resultado que ordena la pasada, y no salió de ninguna cota

`GIScience/openrouteservice` devuelve **tres licencias por tres canales**: `GPL-3.0` por la API
(error **restrictivo**), `Apache-2.0` por su `NOTICE.md` (error **permisivo**) y **`LGPL-3.0`** por
`LICENSE` + `LICENSE.LESSER`, que es la concesión real ya publicada en `repos/foundations.md:742`.
**Lo único que impidió que la regla de la nominación 2 publicara el error permisivo fue que el
`NOTICE` escribe «Apache license» en minúscula** y `familia()` compara con `"Apache License"`.
🔑 **Igual que en la 125: dos defectos míos en direcciones contrarias se cancelaron y el veredicto
salió bien por accidente.**

## Defectos: 5, y los dos primeros los imprimió mi propio instrumento antes de publicar nada

`126-D1` (dígitos del nombre del fichero citados como cardinalidad → «175 de 175») ·
`126-D2` (`coding: utf-8` y `pasada NNN` como cardinalidades → «172 de 174») ·
`126-D3` (la regla de vinculación inequívoca **excluyó el único `COINCIDE`** y devolvió 100 %) ·
`126-D4` (el umbral de 400 B queda a **33 bytes** de admitir el `COPYRIGHT` de Odoo, 433 B) ·
`126-D5` (**regresión declarada**: se volvió a clonar con `--depth 1` deshaciendo la mejora de la
125, por copiar el comando del entorno y no leer la lección de la pasada anterior).

## Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `raw.githubusercontent.com` (**5 de 5 → HTTP 200**, cuerpos guardados en
  `compose/pasada126_cuerpos/`) · `gh api search/repositories` (devuelve `stargazers_count`,
  `pushed_at`, `license.spdx_id`) · `WebSearch` (las 8 consultas obligatorias).
- 🔴 **`curl` contra `github.com` devuelve 403** por el proxy del entorno — **no sólo `curl -sI`,
  que esta KB lleva 16 pasadas registrando, sino también el GET plano.** ⇒ **la existencia de un
  slug se confirma por `gh api search/repositories`, y el cuerpo por `raw`; `github.com` no es
  canal utilizable desde aquí.** **Un 403 NO es un 404: no se publica como repo muerto.**
- 🔴 **La API acierta 3 de 5** en este estrato: `NOASSERTION` sobre la LGPL de Odoo y `GPL-3.0`
  donde se concede `LGPL-3.0`. **Pero en `TaskarCenterAtUW/workspaces-backend` la API ACIERTA
  (`MIT`, leyendo el `LICENSE.template`) donde el clasificador de esta KB falló (`125-D1`).**
  **Segunda pasada consecutiva en que, en alguna fila, la API es mejor instrumento que el mío.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)` antes del push.** Cuarta pasada que se
  hace al principio: **sigue siendo lo correcto, presupuéstese.**

## Higiene

**Cero borrados en los ocho ficheros de contenido (+657 líneas).** Anclas verificadas una a una
antes de escribir (`compose/pasada126_insercion.py`): trending en **17** y **16**; market en
**562 / 4710 / 9848 / 14470**, con `## Opportunities by region` en **560** y
`## Posicionamiento Globant` en **19591** — **las seis coincidieron, desfase 0, duodécima pasada
consecutiva.** Serie de ruido **#66** desde `max(campo 23, máximo local 65) + 1`.
Patrones **243, 244, 245**; recetas **P126-1..3**. **`travel` no tiene `Makefile`.**
