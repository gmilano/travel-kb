# Pasada 144 (`travel`) — instrumentos. CERO RED salvo las 8 consultas mandadas.

**Sobre sellado:** `compose/predictions_pasada144.md`, commit `3e7023a`, **antes** de la primera
sonda, la primera búsqueda y la primera edición de celda. Comprobación:
`git diff 3e7023a -- compose/predictions_pasada144.md` = vacío.

| fichero | cota | qué mide |
|---|---|---|
| `presencia144.sh` + `globales144.txt` | `144-P7`, `144-P8` | celdas que cada slug devuelto ya tiene en los 8 ficheros. Controles 2 POS + 2 NEG por la misma función `celdas()` |
| `pertenencia144.py` → `.json` | `144-P1` | la regla sellada (a)+(b)+(c). Incluye el **control de reproducción** del censo de la 142 que falló a la primera |
| `cita144.py` → `.json` | `144-D1` | condición **(d)**: cuántas celdas CITAN otra celda (`fichero.md:NNN`) |
| `campo144.py` → `.json` | `144-D2` | en qué **CAMPO** vive la cadena de ausencia; frontera por la derecha → **256 vivas** |
| `simetrico144.py` → `.json` | `144-D3`, `144-D4` | la frontera **simétrica** → **229 vivas**; **un control POSITIVO falla aquí y por eso la verdad queda acotada** |
| `disputa144.tsv` | — | **las 27 filas que las dos reglas disputan** = la población de la nominación 1 de la 145 |
| `claseB144.py` → `.json` | `144-P2` | las celdas de ausencia de los 9 slugs de clase B, en los ficheros de HOY |
| `fuente144.py` → `.json` | `144-P3` | de dónde sale la familia que sustituye a cada celda retirada |
| `retirar144.json` | `144-P3` | las candidatas tras cruzar con el clasificador de campo |
| `obligacion144.py` → `.json` | `144-P4` | denominador de la **obligación de producto**: 352 filas, 33 la dicen |
| `pareja144.py` → `.json` | `144-P5` | celdas con `SIN CONCESIÓN` **y** `PROPIETARIO` juntos |
| `ibero144.py` → `.json` | `144-P6` | celdas que cambian de veredicto al añadir ES y PT |
| `yapublicado144.sh` | regla de `Patrón 300` | si el canal ya estaba publicado, antes de numerar patrón |

**Cómo correrlos** (desde la raíz del repositorio, con `-I` porque leen ficheros del propio repo):

```bash
bash compose/code/p144-retirada/presencia144.sh
python3 -I compose/code/p144-retirada/pertenencia144.py
python3 -I compose/code/p144-retirada/campo144.py
python3 -I compose/code/p144-retirada/simetrico144.py
```

🔴 **Los `.json` de esta carpeta se midieron sobre `HEAD` del momento, no sobre un SHA sellado.**
Es exactamente el defecto que `Patrón 308` nombra, y la nominación 4 de la 145 pide arreglarlo
poniendo el SHA dentro del censo. **Se declara aquí en vez de dejarlo implícito.**
