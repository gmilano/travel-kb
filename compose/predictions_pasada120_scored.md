# Marcador — pasada 120 (`travel`)

**9 ACIERTO / 2 REFUTADA**, sobre once cotas selladas en `compose/predictions_pasada120.md`
(commit `72ccafa`, **anterior a la primera búsqueda**).

🔴 **UN 9-A-2 ES UNA ADVERTENCIA, NO UN RESULTADO, Y ESTA KB YA LO TIENE ESCRITO.** El marcador de la
118 llamó a su 6-a-0 *«el peor número con el que puede abrirse un marcador de esta KB»* porque
significaba que las cotas se sellaron por debajo de lo medible. **Aquí pasa en tres de las nueve:**
`120-P1a` se selló en **≥ 1** y midió **12**; `120-P4` acertó **por el enunciado y no por el mundo**;
`120-P5` y `120-P6` son re-confirmaciones de saturación que **no pueden fallar**. 🔑 **Las dos
REFUTADAS son, otra vez y por cuarta pasada consecutiva, donde está la información.**

---

## Veredicto cota por cota

| Cota | Enunciado sellado | Medido | Veredicto |
|---|---|---|---|
| **`120-P1`** | ≥ 40 de 56 serán *main-only* | **43** (76,8 %) | **ACIERTO** |
| **`120-P1a`** | ≥ 1 será *master-only* | **12** (21,4 %) | **ACIERTO ×12** |
| **`120-P1b`** | ≥ 1 tendrá AMBAS ramas | **0** | 🔴 **REFUTADA** |
| **`120-P2`** | ≥ 15 de los 20 con `Book` implementada | **19** | **ACIERTO** |
| **`120-P2a`** | ≥ 1 de los 20 ausente de `ADAPTER_STATUS.md` | **0** | 🔴 **REFUTADA** |
| **`120-P3`** | ≥ 4 de 8 rechazadas por el umbral ≤ 3 homónimos | **5** | **ACIERTO** |
| **`120-P3a`** | ≥ 1 con exactamente 1 homónimo | **1** | **ACIERTO** |
| **`120-P4`** | no existe repo que CRUCE citación × referrer | **0 que crucen** | **ACIERTO (hueco)** |
| **`120-P5`** | 0 repos nuevos en las 4 consultas regionales | **0** | **ACIERTO** |
| **`120-P5a`** | ≥ 1 repo nuevo global con concesión leída | **1** | **ACIERTO** |
| **`120-P6`** | ningún ERP/CRM de travel bajo MIT/Apache/BSD | **ninguno** | **ACIERTO (20.ª)** |

---

## Lo que de verdad enseñó la pasada

### 🥇🥇🥇 `120-P1b` REFUTADA EN 0 ES LA QUE HACE APLICABLE TODO LO DEMÁS

Se selló *«≥ 1 de los 56 tendrá ambas ramas como cabezas distintas, luego la inflación no se puede
corregir dividiendo por 2 en todas partes»*. **Cero.** **55 de 56 tienen EXACTAMENTE UNA.**
🔑 **La refutación es mejor noticia que el acierto habría sido: el factor 2 no tiene excepciones en
este censo, así que «62 rutas» describe 31 rutas, exactamente, sin casos especiales.**

### 🥇🥇🥇 `120-P1a` ACERTÓ A 12 VECES SU COTA, Y ESO VUELVE DEL REVÉS LA CORRECCIÓN NOMINADA

Se selló en **≥ 1** *«para que sondear `main` introduzca una ceguera NUEVA»*. Salieron **12 de 56
(21,4 %)**. Y la dirección, medida con control en los dos sentidos (12 `master-only`: `main` **404
×12**, `master` **200 ×12**; 5 `main-only`: **200 en las dos**), dice que **`master` se sirve como
alias de `main` y `main` no se sirve como alias de `master`**.
🔴 **La nominación 1 de la 119 proponía sondear `main`. Habría devuelto 404 en 12 repositorios, y un
404 es indistinguible de «no tiene fichero de concesión». Una cifra inflada se detecta dividiendo;
una ausencia fabricada no se detecta nunca.** ⇒ `Patrón 220`: sólo `main` cubre **43/56**, sólo
`master` cubre **55/56**, `ls-remote` cubre **56/56**.
🔑 **Sellar en ≥ 1 cuando el resultado era 12 es exactamente el fallo que el marcador de la 118
describió. La cota acertó y midió mal el tamaño de lo que iba a encontrar.**

### 🥇🥇 `120-P2a` REFUTADA EN 0: LA AUTODECLARACIÓN AGUANTA Y LA SOSPECHA ERA MÍA

Se selló que `ADAPTER_STATUS.md` no cubriría a los 20, razonando sobre *«12 celdas `TCK verified` +
2 `Pending` = 14»*. **Las 14 eran de UNA COLUMNA (`Status`).** El fichero tiene **dos tablas de
adaptador: 15 Standalone + 12 Connect = 27**, y los 20 están. **19 con `Book` implementada; el único
`Pending` es `siteminder`**, y el propio repositorio dice por qué: *partner tokenization*, WSDLs
*partner-gated*. 🔑 **Segunda auditoría consecutiva de una autodeclaración de `otaip` que se sostiene.
La hipótesis por defecto sobre este repositorio debería invertirse: ha aguantado dos veces y mi
sospecha ha fallado dos veces.**

### 🔴 `120-P4`: EL ACIERTO MÁS HUECO DE LA PASADA, Y SE PUBLICA COMO TAL

Se selló *«no existe repositorio abierto que CRUCE los dominios citados por un asistente con el log
de referrers»*. **Existen cinco repositorios MIT que miden referidos de asistente** — la **mitad
poblada** del espacio, con licencia leída del fichero y nuevos para este corpus — **y ninguno hace el
cruce, así que la cota salió ACIERTO.**
🔴 **Una cota con conjunción (`A` y `B`), cuando `B` es raro, no puede fallar: acierta mientras `A`
se llena de software usable.** **Misma forma que la cota con clase residual de `retail`-89.**
⇒ `Patrón 222`. 📌 **El valor no está en el veredicto: está en que el entregable se encogió — ya no
hay que construir el medidor, sólo el probe de citación (`Receta P120-1`).**

### `120-P5a` ACERTÓ CON UN REPOSITORIO QUE NO ES DE TRAVEL, Y SE DICE

`sugeerth/agentic_data` (**MIT leído de `main/LICENSE`**, 1★, nuevo para el corpus) cumple la cota al
pie de la letra. **No es travel.** 🔑 **Tercera pasada seguida en que la mitad global del canal
obligado devuelve algo verificable y no de la industria. La cota como está sellada premia volumen;
lo que falta es una cota que exija PERTENENCIA AL VERTICAL, y eso es materia de sello, no de
búsqueda.**

---

## Seis defectos, los seis míos, y cuatro impresos por un control antes de publicar un número

- **`120-D1` — 🥇 EL QUE HABRÍA PUBLICADO UNA ACUSACIÓN FALSA.** La regla de enlace estaba
  **DECLARADA** como *«primer token alfanumérico»* e **IMPLEMENTADA** como *«todo lo anterior al
  paréntesis»*: `«Accelya FLX (NDC)»` → `accelyaflx`, directorio que no existe ⇒ **la fila quedó sin
  enlazar y `120-P2a` salió ACIERTO.** 🔴 **Habría publicado «el fichero no cubre el catálogo» de un
  fichero que lo cubre entero.** **El control que lo cazó YA ESTABA IMPRESO —`enlazadas: 26` frente a
  `suman_27: true`— pero NO era condición de aborto.** Corregido en los dos sitios: la regla ahora
  toma el primer token y **`ENLAZA_LAS_27` aborta el instrumento**. 🔑 **Un control que se imprime
  pero no detiene es documentación, no control.**
- **`120-D2` — `curl https://github.com/<slug>` DEVUELVE 403 PARA TODO SLUG, EXISTA O NO.** No sirve
  como prueba de existencia en este entorno. La existencia de los cinco repos de referidos se
  estableció con **`git ls-remote`**. **Misma familia que el `422` leído como ausencia
  (`117-D`): un código de entorno no es una propiedad del objeto.**
- **`120-D3` — ESTUVE A PUNTO DE LEER UN `200` DE `raw` COMO PRUEBA DE QUE UNA RAMA EXISTE.**
  `sugeerth/agentic_data` no tiene `master` entre sus cuatro cabezas (`ls-remote`) y
  `raw .../master/LICENSE` devuelve **200**. ⇒ `Patrón 221`: **`ls-remote` es el oráculo de ramas;
  `raw` responde otra pregunta.**
- **`120-D4` — UNA COTA DE AUSENCIA SELLADA CON UNA CONJUNCIÓN DENTRO.** Ver `120-P4` arriba.
  **El defecto está en el SOBRE, no en la medida**, y por eso es el más caro de los seis: se cometió
  antes de poder medir nada. ⇒ `Patrón 222`.
- **`120-D5` — MI INSERTOR ESCRIBIÓ 7 DE 8 FICHEROS Y MURIÓ EN EL OCTAVO.** Un nombre de bloque mal
  mapeado (`mkt_North_America.md` por `mkt_NA.md`) abortó a mitad, dejando el repositorio con
  **contenido nuevo y frontmatter viejo**. Se restauró con `git checkout --` (los ocho volvieron a su
  recuento exacto de líneas: 8288, 6710, 8522, 7677, 5041, 25826, 25083, 14689) y se añadió
  **PRE-VUELO: los 12 bloques se comprueban ANTES de escribir el primer byte.** 🔑 **Un script de
  inserción no es atómico; la única atomicidad barata es validar las ENTRADAS antes de tocar las
  SALIDAS.**
- **`120-D6` — MI PROPIA PUERTA SUSPENDIÓ LOS OCHO FICHEROS LEGÍTIMOS.** Exigía *cero borradas* y las
  ocho «borradas» eran la línea `updated: 2026-12-29` del frontmatter, **que esta pasada está
  obligada a cambiar** (git cuenta una modificación como 1 borrada + 1 añadida). **Familia exacta de
  la puerta de la 118, que suspendió 132 cabeceras de tabla legítimas.** Criterio corregido a *«la
  única línea borrada puede ser la fecha del frontmatter»*, con control **+** (`updated:` pasa) y
  **−** (una cabecera real NO pasa). **Resultado final: 696 añadidas, 8 borradas, `0` de contenido.**

---

## Medidas que NO fueron cotas (declaradas al sellar)

- **`120-M1`** — puntero regional de la 119 (`562 · 4544 · 9472 · 13892 · 18783`) **exacto** contra
  `git show HEAD`, **y confirmado por segunda vía**: el instrumento de inserción halló las cuatro
  cabeceras ancladas a línea en **esos mismos números**. **Racha honesta de desfase cero: 20.**
  Control `116-D9` por séptima vez: subcadena `### EMEA` = **22**, cabecera anclada = **1**.
- **`120-M2`** — las **17** afirmaciones de ausencia usan **las 17** un denominador **PAR**
  (5×2, 6×2, 26×2, 27×2, 31×2). **Cero red.** Excedente de la marca tipográfica: **155** (172 vs 17).
- **`120-M3`** — campo de flota `travel: 23` frente a máximo etiquetado **#59** ⇒ **36 ids por
  debajo**, **quinta vez en la flota**. Esta pasada publicó **#60**, con 0 apariciones previas.
- **`120-M4`** — la **dirección** del alias de rama, con control en los dos sentidos sobre 17
  repositorios más uno independiente. ⇒ `Patrón 220` y `Patrón 221`.

## Tokens INUTILIZABLES que añade la pasada 120

Una regla de enlace declarada de un modo e implementada de otro · **un control que se imprime pero no
aborta** · `curl` contra `github.com` como prueba de existencia · un `200` de `raw` como prueba de que
una rama existe · **una cota de inexistencia con una conjunción dentro** · un script de inserción sin
pre-vuelo · **una puerta que no distingue modificación de borrado** · sondear `main` como corrección
del producto cartesiano de ramas.
