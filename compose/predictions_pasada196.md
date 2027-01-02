# Sobre sellado — pasada 196 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> HEAD -- compose/predictions_pasada196.md` = vacío.
> **Serie de ruido #495.**

Regla de sellado heredada (acumulada hasta la 195): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **auditar todo extremo antes del titular** (`184-D3`),
**comprobar con `ls` toda ruta declarada** (`184-D1`), **declarar la métrica y comprobar que no esté
jubilada** (`185-D3`), **leer toda cifra de control corriendo el instrumento viejo** (`185-D2`),
**re-correr todo instrumento que cite `fichero:línea`** (`186-D3`), **una cota nombra UN SOLO número
medible que puede salir del lado malo** (`187-D7`, `192-D3`), **toda sonda de red que alimente un
recuento se REPITE** (`187-D3`), **la PRIMERA PIERNA es el DENOMINADOR** (`Patrón 482`), **todo control
negativo va con un POSITIVO en la MISMA corrida** (`189-D1`), **se puntúa sobre disparos ADJUDICADOS A
MANO** (`190-P1`), **un control positivo se VERIFICA antes de usarlo** (`Patrón 488`), **todo patrón
lleva frontera derecha** (`190-D1`), **`pgrep -f` antes de cada barrido** (`191-D3`), **`</dev/null` en
todo comando de red dentro de un bucle** (`191-D4`), **`cd "$(git rev-parse --show-toplevel)"` en todo
instrumento** (`191-D5`), **un no-dato NO entra en un vocabulario de valores** (`191-P1`), **una
AUSENCIA no se clasifica como un VALOR** (`192-D2`), **el clasificador de la medida final es el MISMO
que el de la línea base, comparado LÍNEA A LÍNEA** (`192-D6`, `193-D5`), **el vocabulario del
instrumento se comprueba contra lo que el corpus ALMACENA** (`192-D1`), **el intervalo no se mueve por
costumbre** (`192-P1`), **`grep` la KB antes de escribir un defecto o un hallazgo** (`193-D3`), **toda
cota de recuento declara la distribución por miembro** (`193-D6`), **jamás re-correr un instrumento
heredado sobre el `OUT` de su dueño** (`193-D7`), **no consumir una salida sin `FIN` en su log**
(`193-D8`), **antes de nominar una CAPACIDAD, `grep` el árbol** (`Patrón 508`), **un contador nuevo se
compara con el de la línea base en sus CUATRO ejes** (`Patrón 509`), **todo des-duplicador lleva control
positivo Y negativo con casos escritos a mano y el arreglo se comprueba en la DIRECCIÓN POSIBLE**
(`194-D1`, `194-D4`), **y las tres cláusulas que compró la 195:**
- **`Patrón 516`:** 🔴 **auditar los dos extremos y todo `SIN ENTRADA`/`0`/`ninguno` ANTES de leer el
  veredicto, también —sobre todo— cuando el veredicto sale A FAVOR.** La v1 del consultor de `195-P1`
  daba **8 de 10** y **8 también era ACIERTO**: el marcador habría certificado una pieza rota.
- **`Patrón 517`:** **todo filtro anti-ruido se ancla por los DOS lados (`^…$`)** y va con su control de
  monotonía. `re.match(r'\d+')` sobre `0xszilard` casa, y **el descarte es indistinguible de «ese nombre
  no se cita nunca»**.
- **`195-D1`:** 🔴 **una regla de pertenencia sellada se prueba contra un POSITIVO antes de aplicarla al
  corpus.** La de la 195 decía *«otorga permisos a un tercero»* y **dejaba fuera la Unlicense**, que no
  concede: **renuncia.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

Commit medido: **`f366bea`** (`ls-remote origin refs/heads/main` == HEAD local, verificado).

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO** (el `last_status` de `rotation.json` lo sigue
   escribiendo `retail` en la pasada 89, en inglés, con unidad `pass NN`, ids `NN-Fn`/`NN-Rn` y targets
   `make gate`/`make accuse` **que aquí no existen**):
   - Unidad **`pasada NNN`**, máxima **195** ⇒ ésta es la **196**.
     `ls compose/predictions_pasada*.md | grep -oE '[0-9]+' | sort -n | tail -1` → `195`
   - Patrones: **secuencia GLOBAL**, máxima **517** ⇒ los nuevos son **518+**.
     `grep -rhoE 'Patrón [0-9]+' --include='*.md' . | grep -oE '[0-9]+' | sort -n | tail -1` → `517`
   - Ids: **`196-Pn`** (cotas), **`196-Dn`** (defectos), **`196-Gn`** (huecos).
   - **Seis ficheros de contenido APENDAN AL FINAL; los dos `trending.md` PREPENDEN** sobre el `##` más
     reciente: **línea 17** en `agents/trending.md`, **línea 16** en `repos/trending.md` (`head -20`
     verificado: el `## 2027-01-02 — pasada 195` está en esas líneas exactas).
   - **`intel/market.md`: CUATRO `###` de región, sin `### Global`.** `grep -c '^### Global$'` → `0`
     **y sale con código 1 al contar 0** (`89-D1`). Anclado: **67 apariciones EXACTAS por región, las
     cuatro iguales** (`grep -c '^### North America$'` → 67, idem EMEA/APAC/LATAM).
     ⚠️ **`Patrón 509` aplicado a este contador:** la forma **laxa** `^### .*<región>` da **88/89/89/89**
     porque admite la convención vieja `### Añadido pasada NN — <región>:`. **Son dos unidades de conteo
     y se declara cuál se usa: la ANCLADA.**
   - Estructura de `intel/market.md` por pasada, medida sobre la 195:
     `## Market size — addendum de la pasada NN` → `## Oportunidades por región` → los cuatro `###` →
     `## Pasada NN (fecha) — lectura entre regiones` → `### 🔧 Higiene de esta pasada`.
   - **NO hay `Makefile`** (`ls Makefile` → no existe): cualquier `make …` aquí es control fabricado.
   - **Serie de ruido: ancla a la ETIQUETA `Serie de ruido #N`** (`144-D6`). Máximo por etiqueta **#494**.
     🔴 **El campo `travel` de `rotation.json` dice `23` — 471 ids por debajo — y `noise_series_next`
     dice `515`, que es el contador de `retail`.** `noise_series_semantics` prohíbe leerlo como global.
     ⇒ esta pasada publica **#495–#502**, uno por fichero de contenido en el orden del prompt;
     **el sobre comparte id con `agents/top.md` (#495)**, como la 195 con el #487 y la 194 con el #479.
     **Undécima pasada que la trampa se evita por no leer el campo a secas.**

2. **Canales de entorno, re-sondados HOY, idénticos a los de la 195** (`139-P7` / `Patrón 305`: **no se
   declara como hallazgo, se cita**):
   ```
   curl -s -o /dev/null -w '%{http_code}'  <raw 200 conocida>   → 200   ✅ canal correcto
   curl -s -o /dev/null -w '%{http_code}'  <raw 404 conocida>   → 404   ✅
   curl -sI <la MISMA url 404> | head -1   → HTTP/1.1 200 Connection Established   🔴 inservible
   gh api -X GET search/repositories -f q="repo:valhalla/valhalla"  → total_count 1
   gh api repos/valhalla/valhalla          → 403 "GitHub access ... is not enabled for this session"
   git ls-remote https://github.com/valhalla/valhalla HEAD → 1a1a072e38e8…  ✅ y no gasta cuota de gh
   ```

3. **Poblaciones medidas antes de sellar** (`Patrón 443`), con el comando al lado (`183-D6`):
   - **Corpus de cuerpos: 17 directorios `cuerpos*`, 674 ficheros, 651 slugs distintos por nombre,
     425 contenidos distintos.** Reproducido HOY con `compose/code/p196-procedencia/poblacion196.py`,
     que es `poblacion195.py` **con la sola ruta de salida cambiada** (`diff` publicado, `193-D7`):
     **los cuatro números salen idénticos y `poblacion196.tsv` es byte a byte igual a `poblacion195.tsv`**
     (`diff -q` → sin diferencias).
   - **Denominador de `196-P1`: 8 nominaciones** — ver `196-G2`.
   - **Denominador de `196-P2`: 712 cifras**
     (`awk -F'\t' 'NR>1 && $1=="CIFRA"' compose/code/p195-indice/entidades195.tsv | wc -l` → `712`),
     sobre un índice de entidades de **5.081** filas (`SLUG` 4.337, `CIFRA` 712, `NORMA` 32).
   - **Denominador de `196-P3`: los 50 SLUG más citados** del índice de entidades.
   - **Denominador de `196-P4`: 651 slugs** del corpus de cuerpos (arriba).
   - **Denominador de `196-P5`: 571 repositorios** des-duplicados
     (`wc -l compose/code/p195-cuerpo/dedup651_195.tsv` → 572 − 1 cabecera).
   - **Línea base de `196-P3bis` (no puntúa): `verifica196.py`**, copia **LITERAL** de
     `verifica192.py` (`diff` vacío, publicado), corrido HOY: **142 filas de MAPA, 7 filas HUÉRFANAS,
     4 grupos, 5 filas con el mismo slug a ambos lados.** **`FIN` leído en el log** (`193-D8`).

4. 🔴🔴🔴 **`196-G1` — LA NOMINACIÓN 4 NO ESTÁ «YA CONTESTADA»: SU PREMISA ES FALSA, Y SU COTA TIENE
   TECHO 1 SOBRE UN MÍNIMO DE 2.** Medido HOY, **cero red**, antes de sellar.

   La nominación 4 pide *«barriendo las 20 grafías × 2 ramas sobre los 4 slugs AL NOMBRE VIVO
   (`alibaba-flyai/flyai`, no al retirado), entre 2 y 4 devuelven un cuerpo de concesión real»*, con la
   causa *«los 4 se descargaron por el nombre RETIRADO»*. **Los 4 son:**

   | Miembro del corpus | Qué es en realidad | Evidencia | ¿Sondeable «al nombre vivo»? |
   |---|---|---|---|
   | `t2` | **fichero de scratch del instrumento de la pasada 187** | `compose/code/p187-canales/cuerpos/t2` | 🔴 **NO es un repositorio** |
   | `tmp` | **fichero de scratch del instrumento de la pasada 187** | `compose/code/p187-canales/cuerpos/tmp` | 🔴 **NO es un repositorio** |
   | `yealexchen_flyai` | nombre que **NUNCA EXISTIÓ** | `agents/top.md:3405` *«NO EXISTE»*, `:3406` `422`, `:4635` control negativo declarado | 🔴 **no hay nombre vivo: no hay retirada** |
   | `Esri_public-transit-tools` | `Esri/public-transit-tools`, **repositorio real** | `agents/top.md:11654` | ✅ **sí, y es el único** |

   ⇒ **La causa declarada es falsa en 3 de los 4.** `t2` y `tmp` no se descargaron con un nombre
   retirado: **son ficheros temporales que el enumerador del corpus recogió porque viven dentro de un
   directorio `cuerpos*`**. Y `yealexchen/flyai` no es un nombre retirado: **es un nombre alucinado por
   un resumen de buscador que esta KB ya había refutado y conservado como CONTROL NEGATIVO**; su cuerpo
   `404: Not Found` **no es un fallo de descarga, es la respuesta correcta.**
   ⇒ **El techo de la cota es 1 y el mínimo que pide es 2: `[2,4]` es insatisfacible por construcción**,
   igual que `[7,10]` lo era en `195-P1` con techo 4. **Se declara antes de sellar y por eso la
   nominación 4 NO se sella con su intervalo**; su resto ejecutable (el único repositorio real) se corre
   como **medida lateral declarada que NO puntúa**, y su lección se generaliza en **`196-P4`**.
   🔑 **Y el filo, que es sobre la 195 y no sobre la 187:** la 195 **creó el índice** y **escribió la
   cláusula** (`Patrón 508`) y aun así **nominó una operación sobre cuatro «slugs» sin comprobar que
   fueran slugs** — le bastaba `grep yealexchen agents/top.md`, que es lo que ella misma hizo con sus
   hallazgos. ⚖️ **`195-G1` dijo que re-nominar una medida cuesta 3.160 sondas. Nominar sobre una
   población no verificada cuesta la cota entera.**

5. 🔴 **`196-G2` — la lista de la 195 dice «las 8 nominaciones de esta lista» y tiene NUEVE puntos
   numerados.** El punto **9** es **«REGLA DE SELLADO PARA LA 196»**, que no es una nominación sino una
   cláusula heredada. ⇒ **El denominador de `196-P1` es 8 = los puntos 1–8, y se declara antes de
   medir.** **No se puntúa** (defecto de la 195, no cota de la 196). **Segunda pasada seguida con una
   discrepancia de denominador en la propia lista de nominaciones** (`195-G2` fue la de la 194).

6. ⚠️ **Lo ya visto de la población de `196-P3`, declarado para que la cota NO se presente como ciega:**
   se leyeron **los 10 SLUG más citados** (`awk` sobre `entidades195.tsv`, ordenado por apariciones).
   Son: `search/repositories` (662), `main/license` (273), `yealexchen/flyai` (259),
   `alibaba-flyai/flyai-skill` (175), `apache/ofbiz` (166), `qloapps/qloapps` (162), `odoo/odoo` (156),
   `telivityai/otaip` (149), `master/license` (141), `gmilano/travel-kb` (139).
   🔴 **Tres de ellos —`search/repositories`, `main/license`, `master/license`— NO SON REPOSITORIOS:
   son un endpoint de API y dos fragmentos de URL `raw`, capturados POR LA FORMA `algo/algo`.** Es la
   familia de `89-D7` de `retail` (*«`owner/repo` y `dir/fichero.tsv` son LA MISMA FORMA»*), aquí sobre
   rutas de red. **Se declara: de los 50 que puntúan, 10 están leídos y 40 no.**
   🔑 **Y lo que hace falta decir junto al 259 de `yealexchen/flyai`: el índice de entidades NO TIENE
   POLARIDAD.** Cuenta igual una cita que dice *«esto existe y es MIT»* y una que dice *«esto NO
   EXISTE, lo comprobamos»*. El tercer slug más citado de esta KB **es un repositorio inexistente citado
   259 veces como advertencia**, y el real (`alibaba-flyai/flyai`) se cita **97**. **Eso es lo que
   `196-P3` mide, y por eso la mide sobre los 50 y no sobre los 10.**

7. 🔴 **`196-G3` — la rotación, DECIMOSEXTA pasada consecutiva de `travel`.** `next: 6`,
   `last_updated: 2026-12-28`, `last_industry: retail` — **sin cambio desde la 181**. La rama a la que
   esta sesión puede empujar es **`claude/ecstatic-mccarthy-mwg5lw`**, distinta de la `g3fsn0` de la
   195, la `z1gobw` de la 194, la `tzmu15` de la 193 y la `tm9heo` de la 192 ⇒ **quinta confirmación de
   que cada sesión recibe una rama nueva.** **No se puntúa** (observación de entorno, no falsable por
   esta pasada).

## Las cinco cotas

### `196-P1` — Las 8 nominaciones, auditadas contra el árbol (nominación 1) 🥇🥇🥇

**Operación:** pasar **las 8 nominaciones** (puntos 1–8 de `intel/trends.md:37180`) por
`compose/INDICE.md` **y** por un `ls compose/code/p*/`, y clasificar cada una.
**Número que puntúa (UNO): de las 8, cuántas están YA CONTESTADAS.**

🔴 **Definición sellada de «ya contestada», y es estricta a propósito:** existe en el árbol **un fichero
de salida** que responde a la operación que la nominación pide, como `grafias193.tsv` respondía a la
nominación 2 de la 194. **NO cuenta como «ya contestada»:**
- una nominación cuya **premisa es falsa** (no hay medida hecha; es que la medida no es ejecutable
  como está escrita) ⇒ **clase `PREMISA_FALSA`, se cuenta y se publica APARTE**;
- una nominación que sólo **cita** un hallazgo existente.
🔑 **La distinción es el aporte de esta cota y se sella antes de medir:** `195-G1` mezcló las dos bajo
*«ya contestada»*. **Son defectos distintos con remedios distintos:** una medida ya hecha se cita; una
premisa falsa hay que reescribirla.
- ✅ **ACIERTO si cae en `[0,1]`** — **el intervalo de la nominación, CONSERVADO** (`192-P1`).
- 🔴 **Perdible por arriba:** `> 1` ⇒ **el problema no es de disciplina de hallazgos sino de que la
  lista de nominaciones NUNCA se audita contra el árbol**, y hay que auditarla al escribirla.
- **Cero red.** **Adjudicado A MANO** (`190-P1`), nominación por nominación, **publicando la consulta al
  índice y el `ls` de cada una, incluidas las que salgan limpias** (`Patrón 516`).
- ⚠️ **NO ES CIEGA DEL TODO Y SE DICE:** **`196-G1` ya establece que la nominación 4 tiene la premisa
  falsa.** Eso la mete en `PREMISA_FALSA`, **que NO entra en el número que puntúa**. Si además
  resultara ya contestada, **el numerador empezaría en 1 y se diría.**
- **Distribución por miembro** (`193-D6`): el miembro es *una nominación* y cuenta **exactamente 1**;
  con denominador 8, un solo miembro es el 12,5 %. **Si sale 1 se publica como 1 y se dice.**
- **Denominador: 8, no 9** (ver `196-G2`).

### `196-P2` — El SUJETO de cada cifra (nominación 2) 🥇🥇🥇

**Operación:** por cada una de las **712** filas `CIFRA` de `entidades195.tsv`, ir a su `primer_locus`
(`fichero:línea`) y extraer el **sujeto**: si la línea empieza por `|`, **la primera celda de la fila**;
si no, **las 8 palabras anteriores a la cifra en la misma línea**.
**Número que puntúa (UNO): de las 712, cuántas quedan con sujeto NO VACÍO.**
- ✅ **ACIERTO si cae en `[400,700]`** — **el intervalo de la nominación, CONSERVADO** (`192-P1`).
- 🔴 **Perdible por abajo:** `< 400` ⇒ **la mayoría de las cifras de esta KB no están en tabla y el
  sujeto no es recuperable por posición**; habría que indexar por otra cosa que la vecindad.
- 🔴 **Perdible por arriba:** `> 700` (de 712) ⇒ **el sujeto es casi siempre recuperable y la cota era
  floja**; entonces lo que falta no es extraerlo sino **elegir cuál de los dos canales manda.**
- **Cero red.**
- **`184-D1`:** toda línea citada se comprueba con `sed -n` al extraer; **el instrumento aborta si un
  `primer_locus` no existe.**
- 🔴 **`Patrón 516`, declarado antes de medir:** se auditan **los dos extremos** — las filas con sujeto
  **vacío** Y las de sujeto **más largo** — **también si el veredicto sale a favor**, y se publican 5 de
  cada clase. **Un sujeto vacío y un sujeto de 300 caracteres son el mismo fallo de extracción.**
- 🔴 **`Patrón 517`:** el filtro que decida «vacío» se ancla por los **dos** lados y se acompaña de su
  **control de monotonía**: **ensanchar lo que cuenta como sujeto sólo puede SUBIR el número**, y el
  instrumento **aborta si la versión ensanchada devuelve MENOS.**
- **Controles en la misma corrida** (`189-D1`), **el positivo verificado antes de usarse**
  (`Patrón 488`): **positivo** una fila `CIFRA` cuyo locus es una fila de tabla con primera celda no
  vacía (debe dar sujeto); **negativo** una fila `CIFRA` cuyo locus es una línea que **empieza** por la
  cifra (debe dar sujeto VACÍO por el canal de prosa).
- **Distribución por miembro** (`193-D6`): el miembro es *una cifra* y cuenta 1. ⚠️ **Pero una misma
  cifra (`0 %`, `100 %`) puede dominar:** se publica **la cifra con más apariciones** y, si un solo
  valor aporta más del 10 % del numerador, **se dice en el titular.**

### `196-P3` — La POLARIDAD que al índice de entidades le falta 🥇🥇 (cota NUEVA, intervalo propio)

**Operación:** tomar los **50 SLUG más citados** de `entidades195.tsv` y adjudicar **a mano** cuáles
**no son entidades de dominio**.
🔴 **Regla de pertenencia, escrita ANTES de adjudicar y probada contra un POSITIVO** (`195-D1`): un
SLUG es **`NO_ENTIDAD_DE_DOMINIO`** si y sólo si se cumple alguna de:
> (a) **no es un nombre de repositorio**: es un endpoint de API, un fragmento de URL o un argumento de
> comando capturado por la forma `algo/algo` (`search/repositories`, `main/license`);
> (b) **esta KB declara que NO EXISTE** (422/404 en todos los canales, *«NO EXISTE»* en el texto);
> (c) **esta KB lo declara FUERA DEL DOMINIO** de viaje (`Quittio/quittio`, cerrado en la 194);
> (d) **es el propio repositorio de esta KB** (`gmilano/travel-kb`).
> **NO basta** que esté sin licencia, archivado, renombrado ni que sea un homónimo: **eso son entidades
> de dominio con un defecto, que es justo lo que la KB existe para registrar.**

**Número que puntúa (UNO): de los 50, cuántos son `NO_ENTIDAD_DE_DOMINIO`.**
- ✅ **ACIERTO si cae en `[8,28]`.**
- 🔴 **Perdible por abajo:** `< 8` ⇒ **el top-10 no era representativo, la cabeza del índice está más
  limpia de lo que parece** y la polaridad es un problema de cola, no de cabeza.
- 🔴 **Perdible por arriba:** `> 28` ⇒ **la MAYORÍA de las entidades más citadas de esta KB no son
  repositorios de dominio**, y entonces ningún recuento de «slugs» de esta KB significa lo que dice.
- **Cero red.** **Adjudicado A MANO**, los 50, **publicando la clase y la evidencia de cada uno.**
- ⚠️ **No es ciega en parte y se dice:** ver el punto 6 — **10 de los 50 están leídos, 40 no.**
- **Controles en la misma corrida** (`189-D1`), **el positivo verificado antes de usarse**
  (`Patrón 488`): **positivo** `odoo/odoo`, que esta KB cataloga como plataforma vertical real (debe
  salir **ENTIDAD DE DOMINIO**); **negativo** `search/repositories` (debe salir `NO_ENTIDAD`, causa (a)).
- **Distribución por clase, declarada de antemano** (`193-D6`): se publica el desglose por causa
  (a)/(b)/(c)/(d) **y si una causa pasa del 50 % se dice en el titular.**
- 🔴 **`Patrón 516`:** se auditan **los dos extremos de la lista** —el más citado y el nº 50— **y todo
  slug que salga limpio se publica igual**, no sólo los sucios.

### `196-P4` — PROCEDENCIA: cuántos de los 651 «slugs» del corpus no son repositorios 🥇🥇 (cota NUEVA)

**Operación:** clasificar los **651** miembros del corpus de cuerpos por **procedencia**, con la regla
de la convención de nombres del propio corpus (`owner_repo__rama__FICHERO`, `owner__repo__…`).
🔴 **Regla sellada, probada contra un POSITIVO antes de aplicarla** (`195-D1`): un miembro es
**`NO_REPOSITORIO`** si y sólo si **no se puede aplicar a un par `owner/repo`** por esa convención —
es decir, **no contiene separador que produzca dos componentes no vacíos** (`t2`, `tmp`) — **o** el par
que produce **está declarado inexistente por esta KB** (`yealexchen_flyai`).
**Número que puntúa (UNO): de los 651, cuántos son `NO_REPOSITORIO`.**
- ✅ **ACIERTO si cae en `[3,30]`.**
- 🔴 **Perdible por abajo:** `= 2` (sólo `t2` y `tmp`) ⇒ **los dos ficheros de scratch son un accidente
  aislado y no una clase**, y `196-G1` no generaliza: el remedio es borrar dos ficheros, no una regla
  de pertenencia.
- 🔴 **Perdible por arriba:** `> 30` ⇒ **el corpus de cuerpos está sustancialmente poblado por cosas
  que no son repositorios**, y **todo denominador de cuerpos de esta KB —los 651, los 571, los 35 de
  `195-P3`— está inflado por construcción.**
- **Cero red.**
- **COMPARATIVA SELLADA** (`Patrón 443`), **con los cuatro ejes de `Patrón 509` declarados antes de
  medir:** contra las **4** filas `404_ALMACENADO` de `195-P3`. **Alcance:** 651 slugs del corpus
  entero, frente a **35 filas `NINGUNO`** en la 195. **Unidad:** un miembro del corpus, igual.
  **Exclusiones:** ninguna, igual. **Fronteras:** la 195 clasificó por **CONTENIDO** (el cuerpo es
  `404: Not Found`); ésta clasifica por **PROCEDENCIA** (el nombre no es un repositorio). 🔴 **Son dos
  preguntas distintas y NO se publican como serie temporal:** un miembro puede ser `NO_REPOSITORIO` con
  un cuerpo perfectamente válido, y al revés.
- **Controles en la misma corrida** (`189-D1`), **el positivo verificado con `grep` sobre
  `poblacion196.tsv` antes de usarse** (`Patrón 488`): **positivos**
  `0chu0_Triply-travel-planner__master__pyproject.toml` y `Esri_public-transit-tools` (ambos deben dar
  **REPOSITORIO**: el segundo es `Esri/public-transit-tools`, real, citado en `agents/top.md:11654`);
  **negativos** `t2` y `tmp` (deben dar `NO_REPOSITORIO`).
- 🔴 **Ambigüedad declarada de antemano, familia de `89-D7`:** un repositorio cuyo **nombre propio
  contiene `_`** (`great_expectations`) es indistinguible por forma de un `owner_repo`. **El
  instrumento NO decide por forma en esos casos: los PUBLICA PARA AUDITORÍA** y **no entran en el
  numerador** (`191-P1`, `192-D2`: un no-dato no entra en un vocabulario de valores).
- **Distribución por causa** (`193-D6`): se publica el desglose (sin separador / par inexistente /
  ambiguo publicado aparte) **y si una causa pasa del 50 % se dice en el titular.**
- **Medida lateral declarada que NO PUNTÚA** (resto ejecutable de la nominación 4): barrido de **20
  grafías × 2 ramas** sobre **`Esri/public-transit-tools`**, el único de los cuatro que es un
  repositorio real. **Red: ≤ 40 sondas, con corte al primer `200`, `pgrep -f` antes** (`191-D3`),
  **`</dev/null` en el bucle** (`191-D4`), **cada `200` re-sondado** (`187-D3`), **`FIN` en el log**
  (`193-D8`), **controles `CTL+` 200 / `CTL-` 404 en la misma corrida** (`189-D1`). **Se publica el
  resultado gane lo que gane, y NO entra en ningún marcador.**

### `196-P5` — La franja SOURCE-AVAILABLE del catálogo (nominación 5) 🥇

**Operación:** barrer el texto de los **571** cuerpos des-duplicados
(`compose/code/p195-cuerpo/dedup651_195.tsv`) por las marcas **`Elastic License`**, **`Sustainable
Use`**, **`Business Source`**, **`Commons Clause`** y **`PolyForm`**.
**Número que puntúa (UNO): cuántos REPOSITORIOS resultan estar en la franja.**
- ✅ **ACIERTO si cae en `[3,20]`** — **el intervalo de la nominación, CONSERVADO** (`192-P1`).
- 🔴 **Perdible por abajo:** `< 3` ⇒ **las tres conocidas son todo lo que hay** y la franja no es una
  franja, es una anécdota; `Patrón 514` se queda sin población.
- 🔴 **Perdible por arriba:** `> 20` ⇒ **la franja *source-available* es una porción sustancial de lo
  que este catálogo ha estado llamando «abierto»**, y hay que marcarla fichero por fichero.
- **Cero red.**
- 🔴 **`196-D0` evitado por diseño — `195-D4` no se repite:** el barrido **NO usa `grep --include`
  detrás de directorios**. Se itera sobre las rutas que `poblacion196.tsv` ya resolvió, **una por
  línea**, y **el recuento de ficheros leídos se imprime y se compara con 571 antes de leer el
  veredicto.** Si no cuadra, **aborta.**
- **Controles en la misma corrida** (`189-D1`), **los positivos verificados con `grep` sobre
  `poblacion196.tsv` antes de usarse** (`Patrón 488`): **positivos** `SauloCruz_TipPool__LICENSE`
  (`compose/code/p183-oro/cuerpos/…`, **ELv2**), `cotletdev_omio-api-mcp-server`
  (`compose/code/p150-concesion/cuerpos/…`, **ELv2**) y `n8n-io_n8n__LICENSE.md`
  (`compose/code/p183-oro/cuerpos/…`, **SUL**) — **los tres localizados en el corpus HOY**, antes de
  sellar; **negativo** un cuerpo MIT del corpus (debe NO casar ninguna marca).
- **Distribución por marca** (`193-D6`): se publica cuántos repositorios aporta **cada una de las cinco
  marcas** **y si una marca pasa del 50 % se dice en el titular.**
- 🔴 **`Patrón 516`:** si alguna marca sale **0**, **se audita que la marca se buscaba bien** (con un
  positivo escrito a mano) **antes de publicar el cero.**

## Lo que esta pasada responde SIN cota (declarado para no contarlo como acierto)

- **Las ocho consultas mandadas por la rutina se corren enteras**, año **calculado** (`2027`), y se
  sirven como **INTELIGENCIA** por región. **Categórico, no numérico ⇒ no es cota** (`192-D3`).
- **El `grep` previo de cada hallazgo candidato contra `compose/INDICE.md`** se mantiene como **HÁBITO**
  (`194-P1`, `Patrón 508`). **Los descartes se publican con `fichero:línea`.**
- **El barrido de `Esri/public-transit-tools`** — resto ejecutable de la nominación 4, **declarado
  arriba dentro de `196-P4` y sin marcador.**

## Lo que esta pasada NO vuelve a medir (nominación 6 de la 195, respetada)

- **El canal mandado global como fuente de FILAS** — **0 de 17, sexta pasada**; como fuente de
  **HECHOS**, **1 de 14** (`Patrón 515`). Las consultas se corren porque la rutina las manda; **el cero,
  si sale, se escribe** en vez de rellenar hasta el mínimo de 5.
- **El ERP/CRM de viaje permisivo** — **séptima pasada**: no existe; el camino es ERP genérico permisivo
  + módulos.
- **El canal regional como fuente de REPOSITORIOS** — cerrado en la 192, confirmado en la 193, 194 y 195
  en siete lenguas. **Queda como canal de INTELIGENCIA.**
- **La firma de renombrado como método de DESCUBRIMIENTO** — cerrada en la 192.
- **Los 79 `SIN DATO`** — 🔴 **CERRADO DEFINITIVAMENTE en la 195: `0 de 79`, medido dos veces.**
- **`Quittio/quittio`** — cerrado en la 194: no es del dominio.
