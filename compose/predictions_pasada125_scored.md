# Marcador — pasada 125 (`travel`)

**Puntuado contra `compose/predictions_pasada125.md`, sellado en su propio commit `e673f5a`
ANTES de la primera búsqueda.** El orden lo audita `git log`, no mi palabra.

## Resumen

| cota | bar sellado | medido | veredicto | mi predicción | ¿acerté? |
|---|---|---|---|---|---|
| `125-P1` | ≥ 8 de 28 con ≥ 2 ficheros de concesión en la raíz | **5** | 🔴 **REFUTADA** | ACIERTO | ❌ |
| `125-P2` | ≥ 2 slugs con familias distintas, **sólo concesiones** | **1** | 🔴 **REFUTADA** | ACIERTO | ❌ |
| `125-P3` | quitar `head -1` apaga la discrepancia de `openrouteservice` | **LGPL recuperada** | 🟢 **ACIERTO** | ACIERTO | ✅ |
| `125-P4` | 4 consultas regionales → **0** repositorios nuevos | **0** | 🟢 **ACIERTO** | ACIERTO | ✅ |
| `125-P5` | 4 consultas globales → **≥ 2** repositorios nuevos | **0** | 🔴 **REFUTADA** | REFUTADA | ✅ |
| `125-P6` | ≥ 1 fila «sin concesión» con rama fuera de `main`/`master` | **4 de 216** | 🟢 **ACIERTO** | ACIERTO | ✅ |

**SCORECARD: 3 ACIERTO · 3 REFUTADA.** De mis seis predicciones declaradas, **acerté cuatro.**

## Lectura, que importa más que el recuento

🔑 **Las dos que fallé son las que produjeron el patrón.** `125-P1` y `125-P2` las predije ACIERTO y
cayeron **con el denominador correcto**: `125-M2` fijó bien los 28 (excluyendo los dos que no pueden
tener más de uno) y después **dedujo convenciones de fichero a partir de la familia de licencia**.
La convención GNU `COPYING` + `COPYING.LESSER` se cumplió en **0 de 2** LGPL; la Apache
`LICENSE` + `NOTICE` en **2 de 7**; «19 estructuralmente plausibles» resultaron **5**.
⇒ **`Patrón 241`: contar la composición fija el DENOMINADOR y no fija la TASA.** Es la **primera vez
en tres pasadas** que la regla de `123-M1` se muestra insuficiente, y lo muestra **fallando**.

🔑 **Los tres aciertos enseñan menos, y hay que decirlo.** `125-P3` **confirma un arreglo mío**.
`125-P4` es la **undécima saturación regional consecutiva**: una cota que, a estas alturas, **ya no
puede fallar** y por tanto no mide nada — **debe dejar de sellarse como cota y pasar a medida**.
`125-P6` **acertó mientras su propia premisa se encogía dieciséis veces** (30 % → 1,85 %).

🔴 **Y el hallazgo que ordena la pasada no salió de ninguna cota.** `125-M1` —la nominación 2 no
tenía nada que arreglar, y el fallo estaba en el instrumento que la escribió— se midió **con cero
red, antes de sellar**, abriendo `lector_concesion_v2.py`. **Tres artefactos lo citaban sin haberlo
abierto.** ⇒ `Patrón 240`.

## Medidas al sellar (no puntuables, por construcción)

| id | qué midió | resultado |
|---|---|---|
| `125-M1` | premisa de la nominación 2, **cero red** | 🔴 **INVERTIDA**: `v2` tiene **36** grafías, no 21, e incluye `license.txt`; el script de la 124 perdió **14** |
| `125-M2` | composición del estrato antes de poner el bar | denominador **28 y no 30**; modo de fallo (`notice.*`) **declarado por adelantado** |
| `125-M3` | la única discrepancia de la 124 | **fallo de INSTRUMENTO, no de dato** — ya explicado en el docstring de `v2` desde la 122 |

🟢 **`125-M2` se gana el sitio dos veces:** se equivocó en la tasa (`Patrón 241`) **y** su control
declarado por adelantado **impidió un ACIERTO falso** en `125-P2` — la cuenta bruta daba **2** y
habría despejado el bar con un `NOTICE.md` sin familia.

## Defectos — los cinco míos

| id | qué | coste real |
|---|---|---|
| `125-D1` | `concede()` rechazó `LICENSE.template` **por la grafía, sin abrir el cuerpo** — que es **MIT íntegra de 1.074 B**, y esta KB **ya lo publicaba en tres ficheros** | **ningún veredicto cambió, por suerte**: ese slug tiene `n_candidatas = 1` |
| `125-D2` | `THIRD_PARTY_LICENSES` clasificado como CONCESIÓN; devolvió `DESCONOCIDA` **sólo porque `familia()` mira 8 líneas y la familia está en la 9** | **dos defectos míos se cancelaron**; el veredicto salió bien **por accidente** |
| `125-D3` | guarda de forma `owner/repo` vs `rama/fichero`: **descartó 0 de 67** | **control que no disparó, y se publica**: las rutas que vi salían de un `grep` **ad hoc** mío, no del instrumento |
| `125-D5` | 🥇 la población de `125-P6` se construyó con **una sola frase** («sin concesi», 67) y el corpus usa **dos** («sin licencia», 156; unión **219**) ⇒ **152 slugs sin sondear** | **corregido ANTES de publicar**: re-poblado y re-sondeado, **la conclusión se refuerza** (4 de 216). Detectado **por accidente**. Mismo error de unidad que `124-M1` ya había corregido: **un `grep` por línea mide co-ocurrencia, no predicación** |
| `125-D4` | el sobre anunció que `--depth 50` hace verificable el ritmo de commits **y no se usó** | **cero**, pero anunciar capacidad y no gastarla **infla el sobre** |

🔑 **`125-D1` es `Patrón 240` cometido por mí en la misma pasada en que lo publico:** un instrumento
nuevo que **contradice una medida que esta KB ya posee**. La ley se cumple en ambas direcciones y no
se libra quien la escribe.

## Higiene verificada

- **Cero borrados en los ocho ficheros de contenido** (`git diff --numstat` → **893 inserciones, 0
  borrados**). `compose/patterns.md` recibió además **7 líneas de marca de retractación**, contadas
  aparte y **sin borrar el texto retractado**.
- **Seis anclas de `intel/market.md` verificadas una a una antes de insertar, con aborto si alguna
  fallaba** — las seis coincidieron: **desfase 0, undécima pasada consecutiva**. Control negativo:
  **`### Global` ausente**, como debe.
- **Los dos `trending.md` exigieron encontrar la cabecera de la 124** en las líneas 17 y 16 **y
  abortaban si no** — las dos coincidieron.
- **Serie de ruido `#65`**, desde `max(campo 23, máximo local leído 64) + 1`.
- **Patrones 240, 241 y 242**, continuando desde el máximo 239 (escrito y citado coincidían).
