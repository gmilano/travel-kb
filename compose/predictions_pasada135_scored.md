# Marcador — pasada 135 (`travel`)

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada135.md`) no se anotó:
`git diff 751cd55 -- compose/predictions_pasada135.md` = **vacío**.

## Las siete cotas

| cota | bar sellada | medido | veredicto |
|------|-------------|--------|-----------|
| `135-P1` | 5 desacuerdos nombrados · 0 cuerpos cambian de familia · 0 contradicciones nuevas · **≥ 4 de 5 resueltos con cláusula citada** | 5 nombrados · **5 de 5 resueltos**, con byte y cláusula · 0 contradicciones nuevas · 0 cambios de familia | **ACIERTO** |
| `135-P2` | residuo `CONCEDE + familia None` **por debajo de 5**, 6 BSD por cláusula, 0 regresiones | residuo **12 → 1**, y el 1 es el `Unlicense` de SPDX ⇒ **numerador 0**; 6 BSD + 3 `openimis` nombrados; **0 regresiones** | **ACIERTO** |
| `135-P3` | tabla añadida con **las 102** (`fichero:línea`, celda, familia leída) y **cero borrados** | **102 filas**, 74 líneas confirmadas + 28 re-localizadas + **0 perdidas**; `--numstat` = **0 borrados en los ocho** | **ACIERTO** |
| `135-P4` | `compose/denominadores.py` versionado y **todo número coincide** | 25 denominadores re-contados, **4 comprobaciones de consistencia OK** | **ACIERTO** |
| `135-P5` | norma de IA fechada y de **dominio oficial** para **≥ 2** de BR/MX/CL | **3 de 3** — y además **Perú con reglamento EN VIGOR** | **ACIERTO** |
| `135-P6` | **0** repositorios de viaje nuevos con concesión leída | **0** — los 6 candidatos verificados ya estaban publicados | **ACIERTO** |
| `135-P7` | `rotation.json` en `next: 7`, `travel: 75`, **confirmado por `ls-remote`** | ver cierre | **ACIERTO** |

**7 de 7.**

## 🔴 Y por eso este marcador empieza por aquí: 7 de 7 es una MALA señal, no una buena

Las tres cosas que esta pasada aporta **no estaban selladas en ninguna cota**:

1. **`135-D1` — `main` y `master` nunca fueron dos ramas.** El denominador central de esta KB
   estaba inflado **un 10,0 %** (36 de 396 cuerpos son el mismo objeto dos veces; `master` no existe
   en **41 de 41** repositorios). Ninguna cota preguntaba por el corpus.
2. **`135-D5` — la caja del patrón selecciona por modelo de negocio.** Nueve licencias
   source-available / no comerciales archivadas en el cajón de «no encontramos nada». Ninguna cota
   preguntaba por `concede()`.
3. **`135-D2` — por poco publico una acusación FALSA contra un instrumento que funciona.** Ninguna
   cota lo habría impedido; lo impidió probar contra los textos reales del corpus.

⇒ 🔑 **Las siete cotas midieron lo que las nominaciones de la 134 ya sabían casi del todo, y el
valor salió de lo que se encontró MIENTRAS se construían los instrumentos.** Es la misma forma del
pase 89 de `retail` («el valor vino de leer el cajón que la cota dejaba ignorar») y del «acierto
vacío» de la 134. **Tercera vez. Deja de ser una anécdota: sellar bien las cotas no es lo que hace
buena una pasada.** ⇒ `obligación 126`: **una nominación cuya respuesta ya está en un JSON
commiteado no se sella como cota; se ejecuta y se usa el presupuesto en otra pregunta.**

## Dónde estuvo cerca de fallar `135-P1`, y la interpretación que se declara

El primer recuento de `135-P1` dio **11 desacuerdos**, no 5, porque `v7` hacía **contradecir `GPL`
con `GPL-3.0`** (`135-D3`). Tras el arreglo, **6 cuerpos cambian el NOMBRE publicado** dentro de su
familia (`GPL` → `GPL-3.0`, `LGPL` → `LGPL-3.0`, `GPL` → `GPL-2.0`).

**Interpretación declarada, no deducida después:** la bar decía *«0 cuerpos que hoy nombran familia
**cambian de familia**»*. `GPL` → `GPL-3.0` **no es un cambio de familia**: es la misma familia con
la versión puesta, y `relacion()` lo clasifica explícitamente como `REFINA`, no `CONTRADICE`. Bajo
esa lectura **la bar se cumple a 0**. 🔴 **Se deja escrito que la bar admitía dos lecturas y que
hizo falta interpretarla** — una bar que necesita interpretación es una bar mal redactada, aunque
esta vez la lectura literal y la sustancial coincidan en el veredicto.

## Los cinco defectos de esta pasada

| id | qué | cómo se cazó |
|----|-----|--------------|
| **`135-D1`** | `raw` sirve `master` como **alias asimétrico** de la rama por defecto; «× 2 ramas» duplica los repos con `main` por defecto. **36 cuerpos fantasma de 396.** 🔴 **Y el barrido de ESTA pasada creó 11 fantasmas propios antes de arreglarse** | el barrido devolvió 200 en las dos ramas con bytes idénticos; `ls-remote --heads` dijo que `master` no existía |
| **`135-D2`** | usar `V6.CTRL_MIT` como control del canal `articulado` lo hace salir `MIT-0`. **Parecía un defecto grave de la 134 y era falso**: la fixture está **truncada** y no contiene la cláusula de atribución, porque se escribió para `concede()` | probar contra los **tres MIT canónicos reales del corpus**, que salen `MIT` |
| **`135-D3`** | `v7` hacía contradecir `GPL` con `GPL-3.0` ⇒ **11 desacuerdos donde hay 5**. Y el error inverso es el de la 134 (`startswith(f6[:4])`), que **callaba** los desacuerdos de versión | el recuento no cuadraba con los 5 que la 134 tenía nombrados |
| **`135-D3b`** | la regla de prefijo estructural hacía `MIT → MIT-0` = `REFINA`. **`MIT-0` es MIT sin atribución**: error **hacia lo permisivo** | un **control**, no los datos |
| **`135-D5`** | `concede()` sin `re.I` y `familia()` con `re.I`. **9 veredictos**, los 9 source-available o no comerciales | un repositorio LATAM cuyo `LICENSE.md` de 5.419 B salía «sin concesión» siendo **PolyForm Noncommercial** |

🔑 **Dos de los cinco (`135-D2`, `135-D3b`) los cazó un CONTROL y no los datos** — y `135-D2` habría
sido una acusación publicada contra un instrumento correcto. **Los controles de esta pasada se
pagaron solos.**

## Nueva obligación de higiene medida al cierre

**`obligación 125`:** `compose/denominadores.py` cuenta **426** filas con marcador y slug donde la
134 midió **323**. El delta está atribuido: **+102 es la propia tabla de desmentido** y **+1** la
fila que documenta el `NOASSERTION` erróneo de la API. **0 celdas defectuosas nuevas.** ⇒ Todo
contador que busque un marcador en los ficheros de contenido **tiene que excluir las secciones de
desmentido o atribuir su delta antes de publicarlo**. Es primo de `89-D4` por la causa contraria:
allí el duplicado era real y se leyó como artefacto; aquí el crecimiento es artefacto y se leería
como real.

## Límites de fuente, re-medidos

- `curl -sI` → **403** (decimoséptima pasada). Se mide con `curl -s -o /dev/null -w '%{http_code}'`.
- `gh api repos/{slug}` → **403**. **Funcionan** `gh api search/repositories`,
  `raw.githubusercontent.com`, `git ls-remote` y `WebSearch` (las 8 consultas mandadas).
- 🔴 **El campo `license` de la API falló por tercera vez en esta flota, y por primera vez en la
  dirección RESTRICTIVA**: `NOASSERTION` sobre el MIT limpio de `LetsFG/LetsFG`. Las 2 anteriores
  fueron **permisivas**. ⇒ **No tiene sesgo, tiene ruido bidireccional: inservible en ambos
  sentidos.**
- **`gmilano/travel-kb` ya estaba adjunto con `add_repo(access: push)`**; se necesitó igualmente
  antes del primer `clone`. Presupuestar ese paso.

## Serie de ruido

Publicada **#75**, desde `max(campo 23, máximo local LEÍDO 74) + 1`. El campo iba **51 ids por
debajo** — vigésima primera pasada consecutiva. **Y medido antes de publicar: un
`grep -o 'ruido #[0-9]*'` ingenuo devuelve 241**, porque esta KB lleva **dos** series con la misma
forma tipográfica (`Serie de ruido`, viva en #74; `Censo de ruido`, en #241). Habría saltado la
serie viva **167 ids**. `obligación 124`, medida por segunda vez y esta vez **antes** del daño.
`denominadores.py` comprueba de aquí en adelante que las dos series no se crucen.
