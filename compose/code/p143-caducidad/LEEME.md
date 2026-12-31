# Instrumentos de la pasada 143 — `travel`

**Sobre sellado:** `compose/predictions_pasada143.md`, commit `6b6c45f`, **antes** de la primera
sonda y de la primera búsqueda. Comprobado intacto con
`git diff 6b6c45f -- compose/predictions_pasada143.md` = vacío.

## Cero red

| fichero | qué mide |
|---|---|
| `fam143.py` | **`143-P1`** — los 19 de `141-P1` con los tokens de ausencia retirados de `FAM`. Regla copiada literal de la 141; sólo cambia el vocabulario |
| `diagnostico143.py` | **`143-D1`/`143-D2`** — por qué el control de reproducción da 17 y no 19, y por qué el control positivo `odoo/odoo` falla |
| `clase143.py` | clasifica los 17 de `143-P2` en **A caducidad real · B `Patrón 294` · C artefacto** |
| `vocab143.py` | **`143-D7`/`Patrón 302`** — las 449 apariciones de familia que el vocabulario heredado no ve |
| `fecha143.py` | la **obligación sellada** de `143-P2`: la fecha de cada celda de ausencia (400 encabezados fechados) |
| `yapublicado143.sh` | **nominación 5 de la 142 / `Patrón 300`** aplicada: ¿el patrón ya está publicado antes de numerarlo? |

## Con red

| fichero | qué mide |
|---|---|
| `barrido143.sh` | **`143-P2`/`143-P3`** — 7.227 sondas. **Controles COMO FILAS DEL LOTE** + guardas `000` y `NF!=5` |
| `sonda143.sh` | **`143-P6`** (los tres comandos sobre la misma URL 404) y la **primera versión ROTA** del barrido |
| `presencia143.sh` | **`143-P4`/`143-P5`** — presencia en fila de los slugs que devolvieron las 8 consultas |

## 🔴 Los ficheros `*_ROTO_143D3.*` se conservan a propósito

Son la salida de la **primera** corrida del barrido, la que devolvió **0 de 238 con los controles en
verde 5/5** porque `IFS=$"\t"` en bash es **sintaxis de traducción** y el lote partió los campos por
la letra `t`. El reparto de códigos de `p2_barrido_ROTO_143D3.tsv` es **1.180 × `000`**, y los campos
llegan troceados (`0chu0/Triply-` + `ramo`…). **Se conservan como prueba de `Patrón 304`: un control
que no atraviesa la ruta que produce el número no es un control.** No se usan para ningún dato
publicado.
