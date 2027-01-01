# `p183-oro` — patrón de oro de las 88 y los brazos C / D / E

## Por qué existe este directorio

La **nominación 2 de la 182** prometía *«Red: cero (los 88 cuerpos ya están descargados)»*.
**No lo estaban**: la 182 los bajó a un directorio temporal y el contenedor de cada pasada es
efímero. `compose/code/p182-entrada/` guarda el **log** (`descarga182.log`: slug, rama, fichero,
código, bytes) pero **ningún cuerpo**. Esta pasada los vuelve a bajar **y los versiona en
`cuerpos/`**, para que la 184 no pague otra vez la misma red.

- `descarga183.sh` → `descarga183.log`: **88 de 88 a `200`**, y **cero deriva de bytes**
  contra `descarga182.log` (medido con `join`) ⇒ la reconstrucción es fiel.
- `cuerpos/` → los 88 cuerpos, 908 KB.

## Ficheros

| Fichero | Qué es |
|---|---|
| `descarga183.sh`, `descarga183.log` | re-descarga y su registro |
| `cuerpos/` | los 88 cuerpos de licencia, **versionados esta vez** |
| `faltan42.txt` | las 42 que la 182 dejó sin adjudicar (`comm -23`) |
| `digesto183.py`, `digesto42.txt` | digesto de señales por cuerpo, para adjudicar leyendo |
| `oro183.tsv` | **las 42 adjudicadas a mano**, con el mecanismo del fallo cuando lo hay |
| `clasifica182.py` | brazo **C** (copia del de la 182, sin tocar) |
| `clasifica183.py` | brazo **D** = C + las correcciones de `182-D3`/`182-D4` (`183-P4`) |
| `clasifica183e.py` | brazo **E** = D + el arreglo de **composición** que compró la refutación de `183-P3` |
| `puntua183.py`, `puntuacion183.txt` | exactitud de A/B/C sobre 46 / 42 / 88 (`183-P2`) |
| `regresion183.py`, `regresion183.txt` | prueba de regresión C→D (`183-P4`) |
| `regresion183e.py`, `regresion183e.txt` | C/D/E con **dos métricas** |

## Resultado

| Brazo | 46 en disputa | 42 de acuerdo | 88 | 88, si un REFINAMIENTO cuenta |
|---|---|---|---|---|
| publicado (`oro_181`) | 6/46 **13,0 %** | — | — | — |
| **A** original | 12/46 26,1 % | 35/42 83,3 % | 47/88 **53,4 %** | — |
| **B** arreglado s/prefijo | 15/46 32,6 % | 35/42 83,3 % | 50/88 **56,8 %** | — |
| **C** arreglado s/íntegro | 23/46 50,0 % | 35/42 83,3 % | 58/88 **65,9 %** | 58/88 65,9 % |
| **D** = C + `183-P4` | 32/46 69,6 % | 35/42 83,3 % | 67/88 **77,3 %** | 68/88 77,3 % |
| **E** = D + composición | — | — | 71/88 **80,7 %** | 75/88 **85,2 %** |

**Métrica:** igualdad exacta de cadena, **la misma que la 182 publicó sobre las 46**, para que
las dos cifras sean comparables (reproduce 26,1 / 32,6 / 50,0 / 13,0 al decimal). La segunda
métrica cuenta como acierto que el brazo sea **más preciso que el oro** (`CC-BY` → `CC-BY-4.0`):
las 4 «regresiones» que le quedan a E son **las cuatro de ese tipo**.
