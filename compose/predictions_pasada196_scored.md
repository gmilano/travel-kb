# Cuaderno — pasada 196 (`travel`) — 2027-01-02

> **Commit aparte y POSTERIOR al de contenido.** Sobre sellado en `977bab0`, contenido en `0cbad82`.
> **El sobre no se anotó:** `git diff 977bab0 -- compose/predictions_pasada196.md` → **0 bytes**
> (verificado antes de escribir esta línea).

## Marcador: 5 ACIERTO — 0 REFUTADA

| Cota | Pedía | Salió | Veredicto |
|---|---|---|---|
| `196-P1` las 8 nominaciones auditadas | `[0,1]` ya contestadas | **1 de 8** | ✅ **ACIERTO** |
| `196-P2` el sujeto de cada cifra | `[400,700]` de 712 con sujeto | **603** | ✅ **ACIERTO** |
| `196-P3` la polaridad del índice | `[8,28]` de 50 que no son de dominio | **12 de 50** | ✅ **ACIERTO** |
| `196-P4` procedencia de los 651 cuerpos | `[3,30]` que no son repositorios | **3 de 651** | ✅ **ACIERTO** (borde exacto) |
| `196-P5` la franja *source-available* | `[3,20]` repositorios en la franja | **12 → 11 corregido** | ✅ **ACIERTO** |

🔑🔑 **5 de 5 es una MALA señal aquí, y conviene decirlo antes que nada.** La 195 cerró 4 de 5 y escribió
que *«4 de 5 NO es un buen marcador aquí»* porque tres aciertos heredaban el intervalo de la nominación.
**Esta pasada cierra 5 de 5 y el argumento se agrava, por tres razones:**
- **Tres intervalos son heredados** (`P1` `[0,1]`, `P2` `[400,700]`, `P5` `[3,20]`). **La 194 ya había
  medido que el intervalo heredado predice bien lo ya medido. Acertar con él confirma esa observación;
  no añade una.**
- **Los dos intervalos propios acertaron, pero `196-P4` salió en el BORDE EXACTO de su pierna baja**
  (`[3,30]` → **3**): **un miembro menos y se cae.** Y la pierna baja decía *«= 2 ⇒ es un accidente
  aislado, no una clase»*. **Con 3 la cota acierta por un miembro, no por margen.**
- 🔴 **Ninguna de las cinco cubría el hallazgo de la pasada.**

⚖️ **El valor de esta pasada está fuera del marcador, y está en dos sitios: el hallazgo de los 722 loci
—que salió de auditar el CONTROL POSITIVO de una cota que YA estaba en ACIERTO— y los cinco defectos.**

## Lo que cada cota compró

### 🔴🔴🔴 El titular, y no es una cota: 722 de 5.081 loci del índice no contienen su entidad

**Cómo se llegó:** `196-P2` salió **603**, dentro del intervalo. Su **control positivo** devolvió el
sujeto **«Repo»** sobre `repos/trending.md:5328` — el nombre de una columna. Auditar ese extremo, que
`Patrón 516` obliga **también cuando el veredicto sale a favor**, dio primero 2 filas de cabecera de
603: una anécdota de muestreo. 🔑 **Pero la línea 5328 no contiene ninguna cifra**, y esa pregunta
—*«¿el `primer_locus` CONTIENE su entidad?»*— no se había hecho nunca.

| Clase | OK | **NO contiene** |
|---|---|---|
| `SLUG` | 3.680 | **657** |
| `CIFRA` | 651 | **61** |
| `NORMA` | 28 | **4** |
| **Total** | 4.359 | **722 (14,2 %)** |

🔴 **El reparto por fichero es una frontera, no un reparto:** `agents/trending.md` **400**,
`repos/trending.md` **322**, **los otros seis CERO** — y esos dos son **los únicos que PREPENDEN**.

| Fichero | Desfase modal | Sobre | `git diff --numstat 64644a3 94ef431` |
|---|---|---|---|
| `agents/trending.md` | **+73** | 390 de 400 | **`73  0`** |
| `repos/trending.md` | **+72** | 314 de 322 | **`72  0`** |

⇒ **El desfase es, línea a línea, lo que la 195 antepuso.** El índice se construyó **antes** del commit
de contenido. **Verificado con `sed -n`:** `195-P1` publicó `C9 → agents/trending.md:1085`; AIDA está en
la **1158**. El `C10` de la misma tabla (`intel/trends.md`, que apenda) **es correcto**.

🔑 **Por qué ninguna regla lo impedía, que es la lección:** `184-D1` obliga a comprobar que la ruta
existe y el constructor de la 195 abortaba si faltaba una línea. **Se cumplieron las dos. Ninguna
comprueba que la línea CONTENGA lo que cita** — y en un fichero que prepende **la existencia siempre es
cierta mientras el contenido siempre está mal.** ⇒ `Patrón 518`.
⚖️ **`195-P1` cerró 10 de 10 con un locus roto dentro de su propia tabla de evidencia.** La 195 escribió
*«un defecto que no mueve el veredicto es el que ningún marcador puede cazar»* y nominó auditar los
extremos por eso. **Esta pasada es la factura, cobrada a la pasada que escribió la cláusula.**

### ✅ `196-P1` — ACIERTO en 1 de 8, y el desglose dice algo peor que el veredicto

**La distinción que esta cota selló antes de medir, y que es su aporte:** `195-G1` metió bajo *«ya
contestada»* dos defectos distintos. **No son lo mismo y tienen remedios opuestos.**

| # | Nominación de la 195 | Clase | Evidencia |
|---|---|---|---|
| 1 | auditar las nominaciones contra el árbol | ✅ limpia | ningún instrumento del árbol lo hace |
| 2 | indexar el sujeto de cada cifra | ✅ limpia | `p169-sujeto/sujeto169.py` es **otra capacidad** (el sujeto de un aviso de mantenimiento, no de una cifra): **misma palabra, distinto significado** |
| 3 | editar las 6 filas huérfanas | 🔴 **`PREMISA_FALSA`** | **0 de los 6 loci son filas de CATÁLOGO** |
| 4 | re-descargar los 4 cuerpos de 14 B | 🔴 **`PREMISA_FALSA`** | **3 de los 4 «slugs» no son repositorios** (`196-G1`, pre-sello) |
| 5 | marcar la franja *source-available* | 🔴 **`YA_CONTESTADA`** | `adjudica182.tsv` adjudicó **9 a mano** en la pasada **182**, **y los 11 ya están marcados en catálogo** |
| 6 | no re-nominar | — `SIN_OPERACION` | no pide operación |
| 7 | licencia del repositorio | — `SIN_OPERACION` | decisión del dueño |
| 8 | la rotación | — `SIN_OPERACION` | observación de entorno |

**El número que puntúa es 1** (`YA_CONTESTADA`), dentro de `[0,1]`. 🔴 **Pero de las CINCO que pedían una
operación, TRES estaban rotas: el 60 %.** ⚖️ **La cota acierta con el número que el sobre eligió y el
desglose demuestra que ése no era el número a contar.** **Es exactamente `Patrón 516` — un veredicto
favorable tapando el estado real— y por eso el desglose se publica entero.**

**La nominación 5, contestada DOS VECES:** pedía *«entre 3 y 20 repositorios en la franja»*. Ya había
**9 adjudicados a mano** 13 pasadas antes, **y los 11 de hoy llevan entre 2 y 8 filas de catálogo
marcadas cada uno.** **`196-P5` no descubrió la franja: la re-contó.**

**La nominación 3, premisa falsa, con las cabeceras como prueba:** las seis filas viven bajo
`| Slug | Cuerpo del índice | ls-remote | Causa |`, `| slug del censo | HEAD | sucesor | HEAD | veredicto |`,
`| Grafía | raw | refs | search | Veredicto |`, `| Caso | HEAD | ramas | bytes | fork | Veredicto |` y
`| raw | search repo: | Significa | Caso medido |` — **todas tablas de MEDIDA**, dos dentro de
`Patrón 429` y `Patrón 486`, **donde los slugs muertos SON la evidencia que define el patrón.**
🔑 **Y el caso que lo cierra: `repos/foundations.md:13336` dice «HEAD distinto ⇒ homónimo, no sucesor»
— una fila que afirma CORRECTAMENTE que NO hay sucesor, contada como defecto por no nombrarlo.**
**`verifica192.py` declara en su cabecera que el defecto es la fila de CATÁLOGO, pero su código sólo
comprueba `ln.startswith("|")`: la prueba de catálogo NO ESTÁ IMPLEMENTADA.** ⇒ **hay que arreglar la
MÉTRICA, no las filas** (nominación 6 de la 197).

### ✅ `196-P2` — ACIERTO en 603, y el veredicto es robusto a las tres adjudicaciones

| Lectura | Número | ¿Dentro de `[400,700]`? |
|---|---|---|
| **Estricta** (la que puntúa) | **603** | ✅ |
| Neta de los 7 loci rotos del numerador | 596 | ✅ |
| Laxa (sólo no vacío) | 607 | ✅ |

**Canal TABLA 210 / PROSA 502.** Vacíos 105; sujeto = la propia cifra 4. **Monotonía comprobada dentro
del instrumento** (`Patrón 517`). ⚠️ **La decisión «un sujeto que repite la cifra no es un sujeto» se
tomó DURANTE la medida, no en el sobre: se declara, y se publican los dos números para que el veredicto
sea auditable.** **Ninguna cifra domina** (la mayor, 0,2 %): el miembro es un texto distinto y cuenta 1
por construcción, así que el guardia de `193-D6` **estaba puesto y no podía disparar**, como en `195-P3`.

### ✅ `196-P3` — ACIERTO en 12 de 50, y dos tercios de la basura ni siquiera son repositorios

| Causa | Cuántos | % del numerador |
|---|---|---|
| **(a) no es un nombre de repositorio** | **8** | **66,7 % — pasa del 50 %, va en el titular** |
| (b) la KB lo declara inexistente | 2 | 16,7 % |
| (d) es el repositorio de la propia KB | 2 | 16,7 % |
| (c) fuera del dominio | **0** | — |

**Controles:** `odoo/odoo` → DOMINIO ✅; `search/repositories` → `NO_ENTIDAD` (a) ✅.
🔑 **El `slug` más citado de esta KB (662) es el nombre de una llamada al API, y el tercero (259) es un
repositorio inexistente mientras el real de su familia se cita 97.** ⇒ `Patrón 519`.
⚠️ **10 de los 50 estaban leídos antes de sellar y se declaró; 40 no.** **Archivado, renombrado,
homónimo o sin licencia NO cuentan:** `ropensci-archive/citesdb` y `alibaba-flyai/flyai` → **DOMINIO**.

### ✅ `196-P4` — ACIERTO en 3 de 651, en el borde, y la clase real la delimita otra cosa

El numerador sellado: `t2`, `tmp` (sin separador) y `yealexchen_flyai` (par inexistente).
🔴 **Al auditar los 31 AMBIGUOS que la regla dejó fuera** (`89-D7`: la ambigüedad de forma se publica,
no se decide) **aparece lo que la regla no podía ver: 7 miembros del corpus son ANDAMIAJE de los
instrumentos** — `CTRL_odoo_odoo__20.0__LICENSE`, `CTRL_valhalla_valhalla__master__LICENSE.md`,
`CTRL_OpenCPN_OpenCPN__master__data_license.txt`, `ARB_odoo_odoo__master__README.md`,
`ARB_nvaccess_nvda__master__readme.md`, más `t2` y `tmp`. **Cinco salen del mismo directorio,
`p155-caja-y-cabecera/cuerpos155`.** 🔑 **Esto NO se suma al numerador y se dice: el sobre midió
`NO_REPOSITORIO` por la FORMA del nombre, y `CTRL_odoo_odoo` sí tiene forma de par. Mover el numerador
ahora sería mover la portería.**

**La factura sobre un número que la 195 publicó:** `repo()` no colapsa esos prefijos, así que
`dedup651_195.tsv` cuenta **`odoo/odoo` CUATRO veces** (`odoo_odoo`, `odoo_odoo__20.0`, `ARB_odoo_odoo`,
`CTRL_odoo_odoo__20.0`), `valhalla`, `OpenCPN` y `nvaccess` **dos cada uno**, más `t2` y `tmp`.
⇒ **Los «571 repositorios» de `195-P5` están inflados en ≥ 8: el valor defendible es ≤ 563.**
**Mismo alcance, unidad y exclusiones** (`Patrón 509`) ⇒ **es una CORRECCIÓN del mismo número**, al
revés que la comparativa sellada contra las 4 filas `404_ALMACENADO` de `195-P3`, **que mide CONTENIDO
donde ésta mide PROCEDENCIA y por eso no se publican como serie.**

### ✅ `196-P5` — ACIERTO en 12, corregido a 11, con los dos ceros auditados

**PolyForm 9 (75 %, al titular) · Elastic License 3 · Sustainable Use 1 · Business Source 0 · Commons
Clause 0.** 🔴 **Los dos ceros auditados ANTES de publicarse** (`Patrón 516`): los regex casan un
positivo **escrito a mano** y rechazan un MIT en la misma corrida, y **ningún cuerpo del corpus menciona
esas dos marcas**. ⇒ **el cero es del CORPUS, no del instrumento.**
🔴 **Corrección propia:** `ianTPE__tetra-unfold` y `ianTPE_tetra-unfold` son el mismo repositorio bajo
las dos convenciones del corpus (familia de `89-D4`) ⇒ **11, no 12.** **El veredicto no se mueve.**
**`195-D4` evitado por diseño:** sin `grep --include` detrás de directorios; **651 ficheros leídos,
comprobado contra el denominador antes de leer el veredicto.**

### La medida lateral declarada (resto ejecutable de la nominación 4), que NO puntúa

`Esri/public-transit-tools`, el único de los cuatro cuerpos de 14 B que es un repositorio real:
**40 sondas, 20 grafías × 2 ramas, 0 concesiones.** **Controles `CTL+` 200 / `CTL-` 404**, y **un
control positivo SOBRE EL PROPIO REPO**: `README.md` → **200 (dos veces)**, `LICENSE.txt` → **404 (dos
veces)**, `git ls-remote` → `48e39474…` **idéntico repetido**.
🔑 **Conclusión de la nominación 4, cerrada: NINGUNO de los cuatro es un fallo de descarga.** Dos son
ficheros temporales, uno es un nombre que nunca existió, **y el cuarto es un repositorio VIVO que
simplemente no tiene fichero de concesión.** **La causa que la nominación mandaba comprobar —*«se
descargaron por el nombre RETIRADO»*— es falsa en los cuatro.**

## Cinco defectos, y dos los cazó un CONTROL (por fin)

| Id | Defecto | Coste real |
|---|---|---|
| **`196-D1`** | El **CTL+** de `196-P2` se eligió como *«el primer miembro que cumple la condición»* y resultó ser una **fila de CABECERA**: devolvió el sujeto «Repo» **y PASÓ** | 🔑 **`194-D1` ya mandaba controles ESCRITOS A MANO y no lo apliqué a los de `P2`.** Es `195-G1` en mi costura: la cláusula estaba puesta y se aplicó a una cosa y no a otra. **Coste directo 2 de 603; coste real: era la boca del hallazgo de los 722** |
| **`196-D2`** | La regla de `196-P4` resolvía *«par declarado inexistente»* por **CO-OCURRENCIA DE LÍNEA** | 🔴 **18 marcados, 1 correcto: precisión 5,6 %.** `odoo/odoo` salía inexistente por 5 líneas. **Lo cazó el CONTROL POSITIVO antes de contar un dato** — segunda pasada seguida en que `195-D1` paga, **y otra vez fue el positivo, no el negativo** |
| **`196-D3`** | Tres sondas de presencia dieron **`SIN ENTRADA`** sobre un hecho que el árbol **ya cita como descarte** (`repos/foundations.md:13972`) | 🔑 **Casi se publica como nuevo.** `195-D5` por la puerta contraria: allí un filtro fabricaba un CERO, aquí una sonda fabrica una NOVEDAD. **El artefacto tiene la forma exacta del dato buscado.** ⇒ `Patrón 520` |
| **`196-D4`** | El borrador de `verticals/solutions.md` afirmaba *«ninguno de los 11 está marcado en catálogo»* y lo dejaba como deuda nombrada | 🔴 **Los 11 YA están marcados, 2–8 filas cada uno.** Lo corrigió el `grep` previo **sobre un párrafo ya escrito**, y de paso demostró que la nominación 5 estaba contestada dos veces |
| **`196-D5`** | `grep196.sh` se consumió por `\| head -120`: **`tee` recibió `SIGPIPE`, el script murió en H15** y el log quedó truncado | ✅ **No se consumió: `193-D8` obliga a leer `FIN` y `grep -c 'FIN 20'` dio `0`.** **La regla que compró la 193 evitó dar por comprobados 6 de 20 hechos sin comprobar.** Re-corrido sin tubería |

🔑 **La lección nueva de esta pasada, que no estaba en la KB:** **`195-D1` manda probar la regla sellada
contra un POSITIVO; esta pasada añade que el positivo NO PUEDE ELEGIRSE DE LOS DATOS.** `196-D1` tomó
*«el primer miembro que cumple»*, le tocó el peor de la población **y pasó**. **Un control tomado del
dato hereda los defectos del dato, y entonces certifica en vez de delatar.**
⚖️ **Y el patrón de las pasadas anteriores se repite por séptima vez: tres de los cinco defectos los
cazó MIRAR EL DATO** (`196-D3` una sonda que decía «nuevo» sobre algo escrito; `196-D4` un párrafo que
afirmaba lo contrario del árbol; `196-D5` un log sin `FIN`). **Pero por primera vez en varias pasadas,
DOS los cazó un control** (`196-D1`, `196-D2`) — **y el que pasó cuando no debía es el más caro de los
cinco.**

## Lo que la inteligencia compró, con denominador en los DOS ejes

| Medida | Valor |
|---|---|
| Consultas mandadas corridas | **8 de 8**, año **calculado** (2027) |
| **Repositorios devueltos ya en el índice** | **11 de 11 (100 %)** |
| Hechos candidatos | **20** |
| Ya presentes en la KB (descartados con `fichero:línea`) | **19 (95 %)** |
| **Hechos nuevos** | **1** — *«para 2027 el 66 % de los viajes se reservará en línea»*, ⚠️ **[sin verificar]**, sin metodología |
| Filas de agente nuevas | **0 — séptima pasada, y se escribe el cero** |

🔴🔴 **Y lo nuevo, que agrava `Patrón 515`: el canal no está sólo SATURADO, está CONTAMINADO.** La
primera consulta mandada devuelve en **posición 1** `yealexchen/flyai` como *«fully open source under the
MIT license»* — **un repositorio que esta KB tiene escrito como inexistente y conserva como control
negativo** (`agents/top.md:3405`, `:4635`). La segunda devuelve **`pydevcasts/travelai`**, también
desmentido. ⇒ **Una pasada que no consulte su propia KB antes de escribir vuelve a publicar la fila.**
**Es la primera vez que esta KB ve demostrado en vivo, y no deducido, para qué sirve `Patrón 508`.**

⚖️ **Y el cruce con `196-P3` cierra el círculo: el canal re-sirve la fabricación, y el índice no puede
marcarla** — cuenta igual las 259 citas que la refutan y las que la afirmarían.

## Serie de ruido

| Medida | Valor |
|---|---|
| Campo `travel` en `rotation.json` | **23** |
| `noise_series_next` (contador de `retail`) | **515** |
| Máximo local **POR ETIQUETA** | **#494** |
| Publicado | **#495–#502** |

**Undécima pasada que la trampa se evita por no leer el campo a secas** (`144-D6`): el campo dice **23**
y el máximo real por etiqueta es **#494** — **471 ids por debajo**. 🔴 **Y la regla literal de `retail`
—`max(noise_series_next, máximo local) + 1`— daría `#516` e importaría a `travel` el contador de
`retail`**, que es lo que `noise_series_semantics` prohíbe. **El sobre comparte id con `agents/top.md`
(#495)**, igual que la 195 con el #487 y la 194 con el #479.

## 🔴 `196-G1`, `196-G2` y `196-G3`

- **`196-G1` (PRE-SELLO, no puntúa):** **la nominación 4 no estaba contestada: su premisa era falsa y su
  cota tenía techo 1 sobre un mínimo de 2.** `t2` y `tmp` son ficheros de scratch de la pasada 187;
  `yealexchen_flyai` es un nombre que nunca existió y cuyo cuerpo `404` **es la respuesta correcta**;
  sólo `Esri_public-transit-tools` es un repositorio real. 🔑 **El filo es sobre la 195: creó el índice,
  escribió `Patrón 508` y aun así nominó una operación sobre cuatro «slugs» sin comprobar que lo
  fueran** — le bastaba `grep yealexchen agents/top.md`, que es lo que hizo con sus hallazgos.
- **`196-G2` (no puntúa):** **la lista de la 195 dice «las 8 nominaciones» y tiene NUEVE puntos.** El 9
  es una regla de sellado. **Denominador declarado como 8 antes de medir.** **Segunda pasada seguida con
  una discrepancia de denominador en la propia lista de nominaciones** (`195-G2` fue la de la 194).
- **`196-G3` (no puntúa):** **la rotación, DECIMOSEXTA pasada consecutiva de `travel`.** `next: 6`,
  `last_updated: 2026-12-28`, `last_industry: retail`, **sin cambio desde la 181**. Rama de esta sesión:
  **`claude/ecstatic-mccarthy-mwg5lw`** ⇒ **quinta confirmación de que cada sesión recibe una rama
  nueva** (`g3fsn0` 195, `z1gobw` 194, `tzmu15` 193, `tm9heo` 192). ⚖️ **`gmilano/travel-kb` acepta el
  empuje a `main`: el bloqueo es de `globant-kb`.** **No se declara arreglado.**

## Higiene

- **Instrumentos** en `compose/code/p196-{nominaciones,sujeto,polaridad,procedencia,franja,huerfanas}/`,
  **los seis declarados EXISTEN** (`ls`, `184-D1`), **todos arrancan con
  `cd "$(git rev-parse --show-toplevel)"`** (`191-D5`), `</dev/null` en el bucle de red (`191-D4`) y
  `pgrep -f` antes del barrido (`191-D3`).
- 🔑 **`193-D7` respetado y VERIFICADO:** `verifica192.py` se copió con **`diff` VACÍO** y
  `poblacion195.py` **cambiando sólo la ruta de salida** (`diff` publicado); **`poblacion196.tsv` sale
  byte a byte igual a `poblacion195.tsv`** (`diff -q` sin diferencias) y los cuatro números del corpus
  (17/674/651/425) **salen idénticos a los de la 195**. `repo()` **copiado LITERAL** en dos instrumentos.
- **`193-D8` respetado, y esta vez evitó un consumo real** — ver `196-D5`.
- **Controles positivo y negativo en la misma corrida** en los cinco instrumentos que alimentan un
  recuento (`189-D1`), **los positivos verificados antes de usarse** (`Patrón 488`). **Uno REVENTÓ
  (`196-D2`) y otro PASÓ CUANDO NO DEBÍA (`196-D1`).**
- **Cero filas de ejemplo y cero relleno.** **111 filas de tabla nuevas, 19 cabeceras, 19 separadores
  inmediatos, 0 cabeceras dejadas como dato y 0 filas con forma de cabecera genérica** (verificado
  sobre el `git diff`, no a ojo).
- **+747 líneas / −0 en los ocho ficheros de contenido.** 🔑 **CERO deleciones en los ocho**, verificado
  con `git diff --numstat`.
- **Vocabulario de región cerrado:** cuatro `###`, **sin `### Global`** (`grep -c` → `0`, **y sale con
  código 1 al contar 0**, `89-D1`). **Contador ANCLADO: 68 por región, las cuatro iguales.** ⚠️ **La
  forma laxa da 88/89/89/89 porque admite la convención vieja: son dos unidades de conteo y se declara
  cuál se usa** (`Patrón 509`).
- **Los dos `trending.md` PREPUESTOS con el ancla verificada en código** antes de escribir (el
  instrumento aborta si la línea 17 / 16 no es el `##` de la 195). **Los otros seis APENDAN.**
- 🔴 **Límite de entorno, re-sondado hoy:** `gh api repos/{slug}` **403**; `curl -sI` →
  **`HTTP/1.1 200 Connection Established`** sobre un 404 conocido (**citado, no declarado como hallazgo:
  `139-P7` / `Patrón 305`, de hace 57 pasadas**). ✅ **Funcionan:** `gh api -X GET search/repositories`,
  `raw.githubusercontent.com` y **`git ls-remote`, que no gasta cuota de `gh`.**
  **NUEVO Y DISTINTO DE LA 195:** `www.wtm.com` y **`transition-pathways.europa.eu`** (institucional)
  fallan con **`ENOTFOUND` — están fuera de los dominios de red permitidos a la sesión**, no es un 403
  del proxy. **Hay que permitirlos en los ajustes de red de la sesión para poder citar fuente primaria
  europea.**
- 🔴 **Fuente europea, tercera pasada sin primaria, y se declara:** el techo `35 M€ / 7 %` y la fecha del
  `2 de agosto de 2027` aparecen hoy en una **segunda fuente secundaria**, **y no se ascienden: una
  segunda secundaria no es una primaria.**
