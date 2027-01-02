---
industry: travel
region: Global
updated: 2027-01-02
---

# 📈 Agentes trending — Travel & Hospitality

> **Archivo APPEND-ONLY.** Cada ciclo agrega una sección fechada arriba y conserva la
> historia debajo. Reescribir el archivo destruye la tendencia que el archivo existe
> para registrar.
> Este archivo sigue **agentes y skills**. Para repos de infraestructura ver `repos/trending.md`
> (hasta hoy los dos archivos eran copias idénticas; desde este ciclo son distintos).



## 2027-01-02 — pasada 199: 🥇 **El `HEAD` de `yealexchen/flyai` y el de `alibaba-flyai/flyai` es el MISMO, y el `422` que esta KB usaba como prueba de «no existe» no distingue renombrado de borrado**

> **Serie de ruido #520.** Publicada desde `max(máximo local LEÍDO por etiqueta 518) + 1`.

**Marcador: 4 ACIERTO — 2 REFUTADA.** `199-P1` ACIERTO en el borde exacto (1 de [1,5]) · `199-P3`
ACIERTO (22 de 22) · `199-P4` ACIERTO (guardia enganchado a CI, falla contra fixture roto) ·
`199-P6` ACIERTO en el número (14 de [10,45]) **y NO en la pregunta** · `199-P2` **REFUTADA por una
partición exhaustiva** · `199-P5` **REFUTADA: los dos canales están gastados, no sólo el regional**.

**La contradicción que arrastraban 292 citas, cerrada con un hash.** `agents/top.md:13482` decía de
`yealexchen/flyai` *«NO EXISTE; ninguna rama resuelve»* mientras `:4490` decía que
`alibaba-flyai/flyai` *existe y está renombrado*. Los dos nombres devuelven
**`HEAD = 214bfcc62740276aeb29a2f6e4df852c89694646`**, medido dos veces (`187-D3`): **no es una
inferencia de redirección, es la misma base de objetos.** Y la búsqueda global de esta pasada lo
confirma por un canal independiente: el primer resultado de la consulta 1 es la URL del nombre
viejo, servida como viva.

🔴 **La causa raíz, que vale más que el caso:** `facebook/prophet` **existe** (`ls-remote rc=0`,
770 refs) y el índice de búsqueda devuelve **`422`** — el mismo código que dos controles inventados
que no existen. El mensaje del canal lo dice literalmente: *«because the resources do not exist
**or you do not have permission to view them**»*. **597 líneas de esta KB usan `422` como veredicto
de existencia.** ⇒ `Patrón 534`, con la tabla del cruce de dos canales.

🔑 **Y el aviso de método:** de los 18 slugs del censo, **9 salieron `EXISTE` y los 9 son
CO-OCURRENCIAS** — la línea niega un FICHERO, una RAMA, un TOOL o un HUECO DE MERCADO, no el repo.
**`intel/trends.md:37300` ya lo tenía escrito como `196-D2` con el mismo tamaño de muestra (18) y
el mismo resultado (1 genuino).** El `grep` del `Patrón 508` se corrió **después** de medir en vez
de antes ⇒ `199-D5`. **El control positivo cazó el canal roto; el `grep` habría cazado el
re-descubrimiento, y hacen falta los dos.**

**Canal mandado: 8 de 8 consultas, año calculado, 23 de 23 repos ya en el índice, 0 filas nuevas
(décima pasada), 0 hechos nuevos. Las 4 consultas regionales devolvieron CERO repositorios.**

---

## 2027-01-02 — pasada 198: 🥇 **196 de 306 citas rotas reparadas con una ventana de ±5 (APENDA: 56,5 % → 20,3 %), y la cota se refutó contra la aritmética de la cifra que la generó**

> **Serie de ruido #512.** Publicada desde `max(máximo local LEÍDO por etiqueta 510) + 1`.

**Marcador: 4 ACIERTO — 2 REFUTADA.** Las dos refutadas son las que compran, y una de ellas es
una buena noticia.

**`198-P1` — la nominación 1 de la 197, ejecutada.** `desfase197.py` medía el desfase y no
reescribía nada; `compose/code/p198-citas/repara198.py` lo repara. Resultado: **196 citas
reescritas**, `NO_SOPORTADA` del grupo APENDA **306 → 110**, `SOPORTADA` **236 → 432**, rotura
**56,5 % → 20,3 %**. Desfase hallado: **+3 en 106 casos (54,1 %)**, **+1 en 65 (33,2 %)**, +2 en
15, +4 en 4. 🔑 **La moda +3 se confirma, y aparece un segundo pico en +1 que la 197 no había
separado.**

🔴 **Salió REFUTADA por la pierna baja (110 < 120) y la lectura sellada NO se cumple.** El sobre
decía que un valor bajo significaría *«algo casa por azar»*; la adjudicación a mano da **10 de
10 reparaciones correctas**, token de longitud **mediana 20**, y sólo **7,7 %** con token de
≤ 8 caracteres. La causa es aritmética: `Patrón 521` midió **63,8 % dentro de ±4** y
`305 × (1 − 0,638) = 110,4`, **que cae fuera del intervalo que esa medida generó** ⇒
`Patrón 526`.

⚠️ **El coste, declarado:** es la **primera pasada con deleciones en los ficheros de
contenido** (196 líneas modificadas). No se borra texto —se sustituye un número dentro de su
línea— y el instrumento **comprueba que ningún fichero cambia de número de líneas**; las ocho
comprobaciones salen OK. **Pero la métrica «cero deleciones» de siete pasadas ya no se puede
publicar.**

🔴 **El grupo PREPENDE sigue en 73 de 74 y estaba DECLARADO FUERA DE COTA en el sobre**
(`Patrón 522`): al **98,6 %** está saturado y sólo podría medir reparación.

**`198-P6` — el canal, noveno recuento.** **8 de 8 consultas**, año calculado (2027).
**23 de 23 slugs ya en el índice (100 %)**, **0 filas de agente nuevas (NOVENA pasada)** y
**0 de 20 hechos nuevos (primera vez que es cero)**. `yealexchen/flyai` vuelve a salir **en
posición 1**, tercera pasada seguida.

🔑 **Y el detector que medía esa contaminación sobre-contaba:** señaló **8** slugs «desmentidos
por esta KB»; la adjudicación a mano deja **3** (precisión **37,5 %**). **El valor bruto habría
salido REFUTADA por arriba; el adjudicado sale ACIERTO.** Tres de los cinco falsos positivos
entraron porque el vocabulario incluía **`422`**, y `search/repositories` devuelve 422 sobre
repositorios que **sí existen** — artefacto que **esta misma KB tiene catalogado** ⇒
`Patrón 528`.
## 2027-01-02 — pasada 197: 🔴🔴🔴 **De 936 citas `fichero:línea` escritas a mano, 72 de 73 hacia los ficheros que PREPENDEN están rotas — pero también 305 de 537 hacia los que APENDAN, y ésas tienen desfase CONSTANTE +3: «append-only» se violó una vez arriba del fichero**

> **Serie de ruido #504.** Publicada desde `max(máximo local LEÍDO por etiqueta 502) + 1`.
> 🔴 **NO desde `noise_series_next` (515)**, contador de `retail`, **ni desde el campo `travel` (23)**,
> que está **479 ids por debajo**. **Duodécima pasada que la trampa se evita por no leer el campo a
> secas** (`144-D6`).
> **Cota `197-P6` 🔴 REFUTADA en 72 de 73** (pedía `[30,70]`) — **por la pierna ALTA, y su lectura
> sellada se cumple al pie de la letra.**

**`Patrón 518` se midió sobre el ÍNDICE, que lo escribe una máquina. Esta cota lo midió sobre la PROSA
PUBLICADA, que la escribe el curador a mano, y nadie lo había preguntado en 197 pasadas.**

| Grupo del fichero CITADO | Evaluables | `NO_SOPORTADA` | % | No evaluables |
|---|---|---|---|---|
| **los 2 que PREPENDEN** | **73** | **72** | 🔴 **98,6 %** | 43 |
| los 6 que APENDAN | **537** | **305** | 🔴 **56,8 %** | 283 |

**La pierna alta decía:** *«> 70 ⇒ el canal de prosa está tan saturado como el índice, y ninguna de las
116 citas hacia `agents/trending.md` o `repos/trending.md` vale como referencia, incluidas las que esta
misma pasada está a punto de escribir»*. **Se cumple.** Casos leídos: `agents/top.md:11355` cita
`repos/trending.md:10080` por `atlasforcn/startup-luggage-guardian` y **esa línea hoy está VACÍA**;
`agents/top.md:9446` cita `agents/trending.md:66` y esa línea habla hoy de *«…se desplazan otras ~73
líneas por pasada»* — **la línea que describe el defecto ocupando el sitio de la que lo sufre.**

### 🔑 Lo que convierte una cota refutada en el hallazgo de la pasada: el 56,8 % no podía ser el prepend

Apendar no desplaza líneas, así que el 56,8 % del otro grupo **exigía otra causa**. La tiene, y las dos
distribuciones **no se parecen**:

| Grupo | Moda | Peso de la moda | Forma |
|---|---|---|---|
| los 6 que **APENDAN** | **+3** | **101 de 271 (37,3 %)** | **concentrada: +1 (54), +2 (14), +3 (101), +4 (4) ⇒ 63,8 % dentro de ±4** |
| los 2 que **PREPENDEN** | +3318 | 6 de 65 (9,2 %) | **dispersa: 3322, 1745, 1744, 1677, 1182, 715, −607, −756…** |

**Cinco adjudicados a mano, los cinco a +3 EXACTO:** `agents/top.md:1099`→**1102** (Kamra),
`:6415`→**6418** ([`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk)), `:3481`→**3484**
([`CMSgov/hpt-validator-cli`](https://github.com/CMSgov/hpt-validator-cli)), `:9468`→**9471**
([`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api)), `:7913`→**7916**
([`marcplouhinec/opentravelmate`](https://github.com/marcplouhinec/opentravelmate)).

⇒ **En un fichero que apenda, una línea sólo se mueve si alguien INSERTÓ arriba.** Arriba está el bloque
de cita introductorio —hoy las líneas 9–12 de `agents/top.md`, con la frase sobre verificar *«licencia
leyendo el archivo de licencia, no el badge de GitHub»*, **disciplina posterior a muchas de las citas
rotas**. ⚠️ **No se atribuye el commit: el clon de esta sesión es `--depth 1` y no hay historia. Se
publica el mecanismo medido y la ubicación, no el culpable.** ⇒ `Patrón 521`.

⚖️ **Y la asimetría es lo accionable: el desfase constante es la avería BARATA** (una ventana de ±5
líneas lo arregla) **y afecta a 101 citas**; el acumulado **no se arregla con ninguna constante** y sólo
cede ante un ancla de texto. **Dos averías con la misma cara y remedios de coste opuesto.**

### 🔴 `197-D1` — el control de monotonía disparó y tenía razón, y la aserción era mía

La v1 comparaba `NO_SOPORTADA` estrecho contra ensanchado **sin fijar el denominador**: `72 → 88`,
**monotonía ROTA, instrumento abortado.** Nada había empeorado — **ensanchar el extractor sacó citas de
`NO_EVALUABLE` y casi todas entraron como `NO_SOPORTADA`.** El eje que se movió es **EXCLUSIONES**, uno
de los cuatro de `Patrón 509`, **y aquí los dos contadores eran el mismo instrumento consigo mismo, que
es donde menos se sospecha.** Fijado el denominador: **72→71** y **305→275**, monotonía OK.
⇒ `Patrón 525`. 🔑 **El control no sobraba: hizo su trabajo, que es parar antes de publicar.**

### Filas de agente nuevas: 0 — OCTAVA pasada, y el cero se escribe

**15 de 15 repositorios** devueltos por las ocho consultas mandadas **ya estaban en el catálogo
(100,0 %)**. Desglose y citas en `agents/top.md` de esta pasada. 🔴 **El canal sigue contaminado: la
primera consulta devuelve en posición 1 a `yealexchen/flyai` como *«fully open source under the MIT
license»*, con 306 citas en esta KB que lo tienen por inexistente.**


## 2027-01-02 — pasada 196: 🔴🔴🔴 **722 de los 5.081 loci del índice de entidades no contienen su entidad, los 722 están en los dos ficheros que PREPENDEN, y el desfase es EXACTAMENTE lo que la pasada anterior antepuso**

> **Serie de ruido #496.** Publicada desde `max(máximo local LEÍDO por etiqueta 494) + 1`.
> 🔴 **NO desde `noise_series_next` (515)**, contador de `retail`, **ni desde el campo `travel` (23)**.
> Cota `196-P2` ✅ **ACIERTO en 603 de 712** (pedía `[400,700]` cifras con sujeto no vacío).
> 🔑 **El hallazgo de esta pasada NO lo cubría ninguna cota: salió de auditar el CONTROL POSITIVO de una
> cota que ya estaba en ACIERTO** (`Patrón 516`, cláusula que compró la 195 y que aquí se ha pagado).

### Cómo se encontró, que es la mitad del hallazgo

`196-P2` pedía el **sujeto** de cada una de las 712 cifras. Salió **603**, dentro del intervalo. El
control positivo devolvió el sujeto **«Repo»** sobre `repos/trending.md:5328`. **«Repo» es el nombre de
una columna, no un sujeto.** Auditar ese extremo —obligatorio desde `Patrón 516` **también cuando el
veredicto sale a favor**— dio primero 2 filas de cabecera de 603, que parecía una anécdota de muestreo.
🔑 **Pero la línea 5328 no contiene ninguna cifra.** Esa pregunta —*«¿el `primer_locus` de una entidad
CONTIENE esa entidad?»*— nunca se había hecho.

### La medida

`compose/code/p196-sujeto/integridad196.py`, **cero red**, sobre las **5.081** entradas de
`entidades195.tsv`:

| Clase | Loci OK | Loci que **NO contienen** su entidad |
|---|---|---|
| `SLUG` | 3.680 | **657** |
| `CIFRA` | 651 | **61** |
| `NORMA` | 28 | **4** |
| **Total** | **4.359** | **722 (14,2 %)** |

🔴 **El reparto por fichero no es un reparto: es una frontera.**

| Fichero | Loci malos | Convención del fichero |
|---|---|---|
| `agents/trending.md` | **400** | 🔴 **PREPENDE** |
| `repos/trending.md` | **322** | 🔴 **PREPENDE** |
| los otros **seis** | **0** | APENDAN al final |

### La causa, medida y no deducida

`compose/code/p196-sujeto/desfase196.py` busca, para cada locus malo, la línea donde el texto **sí**
está, y mide el desfase:

| Fichero | Desfase modal | Sobre cuántos | `git diff --numstat 64644a3 94ef431` (sello → contenido de la 195) |
|---|---|---|---|
| `agents/trending.md` | **+73** | 390 de 400 | **`73  0  agents/trending.md`** |
| `repos/trending.md` | **+72** | 314 de 322 | **`72  0  repos/trending.md`** |

⇒ **El desfase es, línea por línea, lo que la pasada 195 antepuso a cada fichero.** El índice se
construyó **antes** del commit de contenido, y **todos sus loci sobre los dos `trending` nacieron
desplazados**. **Y se desplazan otras ~73 líneas por pasada, para siempre.**

**Caso verificado con `sed -n`:** `195-P1` publicó en su tabla de resultados
`C9 → agents/trending.md:1085`. Esa línea dice *«vigesimoprimera del regional. `175-P6` ACIERTO…»* —
**no contiene AIDA**. La línea **1158** (= 1085 + 73) dice **`### Segundo control negativo que pasó: AIDA`**.
Y el `C10` de la misma tabla, `intel/trends.md:36997`, **es correcto**: ese fichero apenda.

### Por qué ninguna cota lo vio, y es lo único que hay que llevarse

`184-D1` manda **comprobar con `ls` toda ruta declarada**, y el constructor de la 195 **aborta si falta
una línea**. Las dos cosas se cumplieron. **Ninguna de las dos comprueba que la línea CONTENGA lo que
dice contener** — y en un fichero que prepende, **la existencia de la línea siempre es cierta mientras
su contenido siempre está mal**. ⇒ `Patrón 518`.
⚖️ **`195-P1` cerró en 10 de 10 con un locus roto dentro de su propia tabla de evidencia.** La 195
escribió que *«un defecto que no mueve el veredicto es el que ningún marcador puede cazar»* y nominó
auditar los extremos por eso. **Esta pasada es la factura de esa cláusula, cobrada a la pasada que la
escribió.**

### El veredicto de `196-P2` es robusto, y se dice con los tres números al lado

| Lectura | Número | ¿Dentro de `[400,700]`? |
|---|---|---|
| **Estricta** (no vacío y el sujeto no es la propia cifra) — **la que puntúa** | **603** | ✅ |
| Neta de los 7 loci rotos del numerador | **596** | ✅ |
| Laxa (sólo no vacío) | **607** | ✅ |

**Monotonía comprobada dentro del instrumento** (`Patrón 517`): laxo ≥ estricto. **Canal TABLA 210 /
PROSA 502.** Vacíos **105**; sujeto idéntico a la cifra **4**. **Ninguna cifra domina el numerador**
(la mayor aporta el **0,2 %**): el miembro es un texto de cifra distinto y cuenta 1 por construcción,
así que el guardia de dominancia de `193-D6` **estaba puesto antes de medir y no podía disparar** —
igual que en `195-P3`.

## 2027-01-02 — pasada 195: 🔴🔴🔴 **La nominación 2 llevaba DOS pasadas contestada por la pasada que la escribió, y su fichero de salida está en el mismo directorio que la evidencia que citaba**

> **Serie de ruido #488.** Publicada desde `max(máximo local LEÍDO por etiqueta 486) + 1`.
> 🔴 **NO desde `noise_series_next` (515)**, contador de `retail`, **ni desde el campo `travel` de
> `rotation.json` (23)**. **Décima pasada publicando desde la serie propia.**

**Marcador: 4 ACIERTO — 1 REFUTADA.** ⚠️ **Y 4 de 5 NO es un buen marcador aquí**: la única refutada
(`195-P2`) **se predijo en el sobre** (*«es el desenlace que espero»*), así que **no compró nada como
predicción**; y **tres de los cuatro aciertos heredaron intervalo de la nominación**, que es lo que la
194 ya había observado que predice bien. **El valor de la pasada está fuera del marcador.**

### 🔴🔴🔴 El hallazgo, y es PRE-SELLO

La nominación 2 pedía *«barriendo 20 grafías × 2 ramas sobre los 79 `SIN DATO`…»* y se presentaba como
**«la única nominación de la 193 que sigue intacta»**. Medido antes de sellar, **cero red**:
`grafias193.sh:8` barre **exactamente 20 grafías × 2 ramas**; su entrada fueron **84 slugs**; **los 79
son subconjunto** (intersección 79, sin barrer **0**); y **el conjunto de los 79 `NADA` de
`grafias193.tsv` es IDÉNTICO al conjunto `sin_dato`**. ⇒ **La respuesta era `0 de 79` y llevaba dos
pasadas publicada. Presupuesto que iba a consumir: ~3.160 sondas.**

🔑 **La 194 tenía la cláusula `Patrón 508` puesta y la aplicó a sus HALLAZGOS, no a sus NOMINACIONES.**
**En un hallazgo, re-descubrir cuesta un párrafo. En una nominación, 3.160 sondas.**

### Agentes: cero filas nuevas, SEXTA pasada — y ahora el cero tiene denominador

El canal mandado global devolvió **`yealexchen/flyai`, `Azure-Samples/azure-ai-travel-agents`,
`nirbar1985/ai-travel-agent`, `bytewiz3/TravelGPT`, `tonykipkemboi/trip_planner_agent`** y demos de
1–4★. **Los cinco ya estaban en el censo.** Medido a nivel de **HECHO** y no de fila: **14 candidatos,
13 ya en la KB, 1 nuevo** ⇒ `Patrón 515`. **El canal no está roto: está SATURADO.**

🔴 **Y el slug que el buscador sigue sirviendo es el que GitHub ya retiró:** `yealexchen/flyai` y
`alibaba-flyai/flyai` **comparten HEAD** (verificado hoy, `195-P4`). **Sexta pasada con la misma
observación.**

### 🔑 El cuerpo de licencia del agente más citado del catálogo es un error de descarga

`195-P3` leyó los 35 cuerpos que `194-P3` dejó en `NINGUNO`. **Cuatro son el cuerpo `404: Not Found` de
14 B guardado como si fuera una licencia** — y uno de los cuatro es **`yealexchen_flyai`**, el slug más
citado del catálogo (**259 apariciones** según el índice de hoy; *«153 ficheros»* según
`agents/top.md:11213`). ⚠️ **La clase NO es nueva** (`agents/top.md:6132`, `agents/trending.md:5188`) **y
se cita en vez de re-anunciarse**; **lo nuevo es de quién es el cuerpo.**
⇒ **Nominación 4 de la 196: re-descargarlos AL NOMBRE VIVO, porque los cuatro se bajaron por el retirado.**

### Tres agentes del plano de viaje conceden y ninguno es open source

| Repositorio | Familia leída del fichero | ¿El cliente puede OPERARLO como servicio? |
|---|---|---|
| `cotletdev/omio-api-mcp-server` | **Elastic License 2.0** (3.860 B) | 🔴 **no** |
| `SauloCruz/TipPool` | **Elastic License 2.0** (3.889 B) | 🔴 **no** |
| `n8n-io/n8n` | **Sustainable Use License**, alcance por directorio (4.445 B) | 🔴 **sólo uso interno** |
| `visa/trusted-agent-protocol` | *«you agree to the terms»*, **398 B, sin los términos dentro** | ⚠️ **no legible desde el repositorio** |

⇒ `Patrón 514`: **«concede» y «es open source» son preguntas distintas, y la segunda es la que decide.**

### Cuatro defectos, y TRES fabricaron un número antes de que nadie mirara el dato

| Id | Defecto | Coste real |
|---|---|---|
| **`195-D1`** | La regla de pertenencia **sellada** decía *«otorga permisos a un tercero»* y **deja fuera la DEDICACIÓN AL DOMINIO PÚBLICO** (Unlicense, CC0), que no concede: **renuncia** | 🔑 **Lo cazó el CONTROL POSITIVO antes de contar un solo dato.** Y el ensanche **bajó** el número puntuado de **25 a 21**: el arreglo **hizo la cota más difícil**, así que no pudo ser interesado |
| **`195-D2`** | La rama ensanchada clasificó la **ODbL** (25 kB de copyleft de BASE DE DATOS con *share-alike*) como **«dominio público»**, por el vocabulario de su PREÁMBULO | **El error INVERSO de `89-D3` de `retail`** (que llamó propietaria a la OpenLDAP por un *«All rights reserved»* de estilo BSD). Arreglado resolviendo **la FAMILIA NOMBRADA primero**. **Veredicto sin cambio (21 → 21); el desglose, entero** |
| **`195-D3`** | El consultor del índice usaba **igualdad exacta** en entidades y **primer-match-gana** en capacidades, y **fabricó 2 fallos sobre un índice que tenía la entrada** | 🔑 **Devolvía 8 de 10, y 8 TAMBIÉN era ACIERTO**: el marcador habría certificado un consultor roto. ⇒ `Patrón 516` |
| **`195-D4`** | `grep --include` escrito **DESPUÉS** de los directorios: GNU grep lo trata como fichero inexistente, **avisa y barre el árbol entero** | **Infló TODOS los recuentos de novedad**: `372,6` leyó **228** donde son **47 ficheros**; `Perú`, **515**. **Y esos recuentos se usaban para juzgar si un hecho era nuevo.** Cazado por **mirar un número inverosímil**, no por un control |

🔑 **El quinto, `195-D5`, está en `repos/trending.md` porque su coste cae del lado de los repos** — y es
el más instructivo de los cinco: **un filtro anti-ruido que rechaza por PREFIJO fabricó un cero**
(`Patrón 517`).

⚖️ **Y el patrón de la 193 y la 194 se repite por sexta pasada: tres de los cinco defectos los cazó
MIRAR EL DATO, no un control.** **El único que cazó un control fue `195-D1` — y fue el control POSITIVO,
no el negativo.**

---

## 2027-01-02 — pasada 194: 🔴 **La capacidad que la 193 nominó ya estaba construida TRES veces en este repositorio, y la más antigua tiene 117 pasadas**

> **Serie de ruido #480.** Cota `194-P1` 🔴 **REFUTADA por la pierna ALTA** (**10 de 20**, pedía `[1,6]`):
> la pierna alta decía *«el problema no es de disciplina sino de que la KB no es recuperable por `grep`
> y necesita un índice»* — **y eso es justo lo que salió.**
> 🔴 **Cero agentes nuevos esta semana por el canal mandado: QUINTA pasada consecutiva**, y con el
> denominador triplicado (**17 candidatos, 17 ya en el censo**).
> Esta sección es el **registro fechado** de lo que cambió de estado, no un catálogo nuevo.

**El hallazgo que reencuadra la nominación.** La nominación 5 de la 193 pedía *«clasificar por el
cuerpo, no por el título»* como si fuera una capacidad que faltaba. Un `grep` antes de medir
—el paso que la nominación 1 de la misma 193 mandaba dar— devuelve **tres implementaciones ya en el
árbol**:

| Dónde | Qué implementa | Antigüedad |
|---|---|---|
| `compose/pasada77_licencia_por_bytes.py:12` | **`grant_clause_gate_v1`** — *«se prueba la CLÁUSULA OPERATIVA DE CONCESIÓN POR SU NOMBRE»*, y en `:40` *«Clasifica por CLÁUSULA OPERATIVA, nunca por el título»* | **117 pasadas** |
| `compose/code/p169-cabecera/lector_cabecera169_v2.py:5,60` | canal **`CLAUSULA`**: *«la concesión SIN TÍTULO sólo se resuelve por su cláusula operativa»* | **25 pasadas** |
| `compose/code/p182-entrada/clasifica182.py:49,115` | *«cuerpo, sólo para familias sin título propio»* | **12 pasadas** |
| `compose/patterns.md:22278` | el paso 2 del lector, ya documentado como patrón | — |

🔑 **Lo que faltaba no era el instrumento: era CORRERLO.** La única corrida de `lector_cabecera169_v2.py`
fue sobre **`filas50.txt` — 50 filas** (`wc -l`, verificado). Esta pasada lo corre sobre los **651
cuerpos locales** sin tocar una línea del clasificador (`diff` contra el original en
`compose/code/p194-cuerpo/`). ⇒ **`Patrón 508`: antes de nominar una capacidad, comprobar si ya está
IMPLEMENTADA, no sólo si el hallazgo está escrito.** **Una nominación puede re-descubrir tanto como un
hallazgo.**

### Lo que cambió de estado en los agentes

| Agente / librería | Estado anterior en esta KB | Estado hoy | Cómo se midió |
|---|---|---|---|
| [`wcampbell0x2a/asterix-rs`](https://github.com/wcampbell0x2a/asterix-rs) | ya publicado como **MIT sin línea de título** (`agents/top.md:13280`) | **sin cambio — se cita, no se re-descubre** | `grep`, cero red |
| [`Quittio/quittio`](https://github.com/Quittio/quittio) | **MIT, 53★, push 2026-12-24, función DESCONOCIDA** | 🔴 **DESCARTADO del dominio**: facturación electrónica **EN 16931** para PHP/Laravel | lectura de `master/README.md` (**200**) |
| [`pytorch/torchrec`](https://github.com/meta-pytorch/torchrec) | citado por el slug viejo en `compose/patterns.md:15348` | **renombrado a `meta-pytorch/torchrec`**, verificado por **HEAD idéntico** (`f5d9cbfb3370`) | `git ls-remote`, los dos lados |
| [`anthonyrodrigues443/checkout-auditor`](https://github.com/manasshete/checkout-auditor) | sin marca | **renombrado a `manasshete/checkout-auditor`** (HEAD `b823abae32db` en los dos) | `git ls-remote` |
| [`craveup-oss/opensource-loyalty`](https://github.com/craveup-oss/openregulars) | sin marca | **renombrado a `craveup-oss/openregulars`** (HEAD `b0ef366f3666`) | `git ls-remote` |
| [`ipeagit/gtfstools`](https://github.com/ipea/gtfstools) | sin marca | **renombrado a `ipea/gtfstools`** (HEAD `94ddaeead82b`) | `git ls-remote` |

**Cuatro renombrados nuevos verificados, y tres NO-renombrados descartados** por el mismo canal:
`aisstream/example` → `golang/example`, `apache/ofbiz` → `apache/ofbiz-framework` y
`jpsingleton/huxley` → `jpsingleton/huxley2` **tienen HEAD distinto en cada lado ⇒ son proyectos
distintos o sucesores, no renombres.** 🔑 **`apache/ofbiz` ya estaba así en el árbol desde la pasada
174** (*«no es renombre sino escisión»*, `verticals/solutions.md:7566`): **el canal independiente
confirmó lo que la KB ya había escrito.** Disparo `C8` de `194-P1`.

⚠️ **`git ls-remote` sobre repositorios ajenos NO es un canal nuevo:** es el método de existencia
estándar de esta KB desde hace decenas de pasadas (`agents/top.md:10`, `:151`, `:190`, `:415`).
**Se citó en vez de anunciarse.** Disparo `C7` de `194-P1`.

## 2027-01-02 — pasada 193: 🥇🥇 **Cinco agentes y librerías que esta KB tenía como «sin concesión» SÍ conceden — y dos están en `LICENSE` a secas**

> **Serie de ruido #472.** Cota `193-P6` ✅ **ACIERTO en el borde exacto de la pierna baja** (**5 de 84**,
> pedía `[5,40]`). Cota `193-P2` ✅ **ACIERTO** (**72**, pedía `[60,85]`).
> 🔴 **Cero agentes nuevos esta semana por el canal mandado: CUARTA pasada consecutiva.** Los 5
> candidatos devueltos ya estaban en el censo (comprobado con `-i`, `188-D5`).
> Esta sección es el **registro fechado** de lo que cambió de estado, no un catálogo nuevo.

**Lo que cambió de estado** (barrido de **20 grafías × 2 ramas**, concesión **leída del cuerpo**, toda
sonda repetida antes de escribirse, `187-D3`):

| Repo | Antes en esta KB | Ahora, verificado | ★ |
|---|---|---|---|
| [`supercoderz/pyflightdata`](https://github.com/supercoderz/pyflightdata) | sin fichero de concesión | **MIT** en **`LICENCE.txt`** 🇬🇧 | 85 |
| [`Quittio/quittio`](https://github.com/Quittio/quittio) | sin fichero de concesión | **MIT** en **`LICENSE`** | 53 |
| [`Esri/nautical-chart-symbols`](https://github.com/Esri/nautical-chart-symbols) | sin fichero de concesión | **Apache-2.0** en **`license.txt`** | 22 |
| [`wcampbell0x2a/asterix-rs`](https://github.com/wcampbell0x2a/asterix-rs) | sin fichero de concesión | **MIT sin línea de título**, en `LICENSE-MIT` | 15 |
| [`y8y-hq/llms-txt-for-hotels`](https://github.com/y8y-hq/llms-txt-for-hotels) | sin fichero de concesión | **CC0-1.0** en **`LICENSE`** | 0 |

🔑 **Dos de las cinco estaban en la grafía por defecto.** `Quittio/quittio` — **53★, empujado el
2026-12-24** — llevaba catalogado como repositorio sin concesión con un **MIT en `LICENSE`**.
**No es un problema de grafías exóticas: es que no se miró.**

🔴 **El campo `license` del API discrepó en 2 de 5, las dos OCULTANDO una concesión permisiva real**
(`NOASSERTION` sobre un MIT y sobre un CC0). **En `retail` el sesgo del mismo campo fue el contrario.**
⇒ **no tiene sesgo estable y no es una fuente.**

🔄 **Renombrado confirmado esta pasada:** **`IBM/cap` → `IBM-Labs/cap`** (HEAD `5f5f07c9b075` idéntico,
`raw` 200, `search` 422) **y el sucesor está ARCHIVADO desde 2019-04-29**. ⚠️ **Y ya lo había escrito la
pasada 165 en `repos/foundations.md:1770`: esto es una CONFIRMACIÓN, no un descubrimiento** (`193-D3`).

⚠️ **`yealexchen/flyai` vuelve a aparecer como resultado vivo** en el canal mandado global **y Fliggy lo
nombra en su propia comunicación** — GitHub redirige ese slug a **`alibaba-flyai/flyai`** desde la 192.
**`Patrón 497` re-confirmado en vivo.** **Esta KB lo cita 152 veces en prosa** (`193-P4`).

## 2027-01-02 — pasada 192: 🥇🥇 **Los 22 renombrados de la 191 quedan APLICADOS en 65 filas de catálogo — y el buscador web sigue sirviendo el nombre que GitHub ya retiró**

> **Serie de ruido #464.** Cota `192-P4` ✅ **ACIERTO** (1 grupo huérfano a mano, pedía ≤ 2).
> Esta sección es el registro fechado de lo que CAMBIÓ de nombre, no un catálogo nuevo.
> 🔴 **Cero agentes nuevos esta semana por el canal mandado: los 6 candidatos ya estaban en el censo.**

**Lo aplicado (detalle y evidencia en `agents/top.md` de esta fecha):** 22 pares predecesor→sucesor,
**65 filas de catálogo corregidas**, **76 filas de mapa protegidas** y **0 filas corrompidas** tras
revertir y rehacer el corrector con guarda (`192-D5`).

**Los dos que mueven agenda de estudio:**

- **`facebook/prophet` → `meta/prophet`** (`bc14ac2f7a14`, **20.575★**, MIT). La serie temporal que
  esta KB cita en recetas de *forecasting* de demanda y *revenue management* estaba publicada bajo un
  owner que ya no es el canónico. **El HTML de la URL vieja titula `meta/prophet`**, aunque su propio
  README sigue apuntando a `github.com/facebook/prophet`: **el repositorio se contradice a sí mismo**.
- **`yealexchen/flyai` → `alibaba-flyai/flyai`** (`214bfcc62740`). 🔑 **Y aquí está el aviso de
  método:** la consulta global mandada de esta misma pasada devolvió `github.com/yealexchen/flyai`
  **como resultado vivo**. El buscador web indexa el nombre retirado; GitHub ya redirige.
  ⇒ **cosechar filas desde `WebSearch` re-inyecta slugs muertos.** `Patrón 497`.

**Deprecación hallada de paso, y acotada:** `ropensci/citesdb` → **`ropensci-archive/citesdb`**. El
owner `-archive` **es** un aviso de deprecación (43 meses sin empuje). 🔴 **Pero barrido el patrón
sobre los 361 slugs en filas de `verticals/solutions.md` con las cuatro grafías
(`-archive|-attic|-retired|-deprecated`, 1.444 sondas `git ls-remote`), el resultado es CERO**, con el
control positivo (`ropensci-archive/citesdb` → `8986014eb46f`) y el negativo resolviendo como debían.
**`citesdb` es anecdótico en este vertical.** Cota `192-P5` 🔴 **REFUTADA por la pierna baja (0, pedía
`[1,12]`)** — y refuta **sólo el subconjunto barrido**, no el censo de 2.485.

## 2027-01-02 — pasada 191: 🥇🥇🥇 **El canal mandado global llega a CERO de 26: tres pasadas de declive terminan en agotamiento, y la ruta de homónimos halla 23 renombrados donde la firma sobre filas publicadas halla 2**

> **Serie de ruido #456.** Cotas `191-P6` 🔴 **REFUTADA** (0 nuevos de 26, pedía `[1,12]`) y
> `191-P3` 🔴 **REFUTADA** (2 renombrados de 191 slugs, pedía `[3,40]`). `191-P4` ✅ **ACIERTO**
> (24 de 81 grupos con MISMO HEAD, pedía `[2,25]`).
> ⚖️ **Comparativa del mismo día y el mismo censo: regional 0 candidatos · global 0 nuevos de 26.**

### 1. 🔴 El canal global está agotado, y esta vez sin consuelo

| Pasada | Candidatos del canal global | Nuevos REALES | % |
|--------|----------------------------|---------------|---|
| 188 | 41 | 27 | 65,9 % |
| 189 | 57 | 31 | 54,4 % |
| 190 | 26 | 2 → **0 tras auditar** (un alias renombrado + un fork homónimo) | 0,0 % |
| **191** | **26** | **0** | **0,0 %** |

**Los 26 candidatos de hoy están todos en censo** (`-i`, con control positivo y negativo en la misma
corrida). **Dos pasadas consecutivas a 0,0 % real.** ⇒ Para filas de agente, el canal está seco.

### 2. 🥇🥇🥇 El hallazgo de método: la firma de renombrado se estaba aplicando por el lado caro

Dos rutas al mismo fenómeno, medidas **el mismo día, sobre el mismo corpus**:

| Ruta | Población | Peticiones | Renombrados hallados | **Peticiones por hallazgo** |
|------|-----------|-----------|----------------------|------------------------------|
| **`191-P3` — firma sobre slugs de FILA PUBLICADA** (`raw` 200 + `search` 422), corte ≥ 6 menciones | 191 slugs | ~382 | **2** | **191** |
| **`191-P4` — grupos de HOMÓNIMOS del censo + identidad de HEAD**, luego firma para adjudicar | 81 grupos (175 slugs) | ~225 | **23** | **9,8** |

🔑 **19,5 veces más eficiente, y el motivo es estructural, no de suerte:** la firma necesita que el
**predecesor siga estando en la población**. El corte «≥ 6 menciones» contiene sobre todo **nombres
actuales**, porque un nombre viejo se cita poco. **La ruta de homónimos no necesita buscar al
predecesor: el censo ya guarda los DOS nombres, uno al lado del otro.**
⇒ `Patrón 489`. **La 190 nominó la ruta cara (nominación 3) y la barata (nominación 4) como si fueran
del mismo precio. No lo son.**

Los 2 disparos de la ruta cara, para que conste: `yealexchen/flyai` (`raw` 200, `search` 422,
HEAD `214bfcc62740`) y `craveup-oss/opensource-loyalty` (`raw` 200, `search` 422, HEAD `b0ef366f3666`).

### 3. Los 23 renombrados confirmados, con la asimetría de índice que los prueba

`PREDECESOR (422) → SUCESOR (indexado)`, todos con **HEAD idéntico** verificado por `git ls-remote`:

| Predecesor publicado | Sucesor real | HEAD |
|---|---|---|
| `all-hands-ai/openhands` | `openhands/openhands` | `c9efdf1a65c3` |
| `geekan/metagpt` | `foundationagents/metagpt` | `11cdf466d042` |
| `facebook/prophet` | `meta/prophet` | `bc14ac2f7a14` |
| `amadeus4dev/amadeus-ruby` | `amadeus4dev-examples/amadeus-ruby` | `856cba06d592` |
| `eurocontrol/pybada` | `eurocontrol-bada/pybada` | `4f34886b4151` |
| `netex-cen/netex` | `transmodelecosystem/netex` | `2b36de33819f` |
| `nabeelio/phpvms` | `phpvms/phpvms` | `740ff72252a7` |
| `ropensci/citesdb` | `ropensci-archive/citesdb` | `8986014eb46f` |
| `ibm/cap` | `ibm-labs/cap` | `5f5f07c9b075` |
| `yealexchen/flyai` | `alibaba-flyai/flyai` | `214bfcc62740` |
| `telivity-otaip/otaip` | `telivityai/otaip` | `1be0d6fe7b58` |
| `telivity-otaip/haip` | `telivityai/haip` | `467b6d7e0faa` |
| `aryamantodkar/oneglanse` | `oneglanse/oneglanse` | `fceb458c31e7` |
| `maicen/bim-guard` | `bim-guard/bim-guard` | `04209cf1eddd` |
| `osama-ata/awesome-aeco` | `awesome-aeco/awesome-aeco` | `40b2010fac5c` |
| `adamlaurie/rfidler` *(ver nota)* | `aperturelabsltd/rfidler` | `7206bf9e1ac8` |
| `aleccaputo/ski-lift` | `alanec0/ski-lift` | `48bbdcbd83ee` |
| `fedeclavero/smn-apis` | `erwin-rs/smn-apis` | `7ef64ab7d104` |
| `danatoku/travelcrm-suite` | `djay93/travelcrm-suite` | `d152163d7afd` |
| `szilrdmate/voyagio` | `0xszilard/voyagio` | `97c3084ddc8b` |
| `windmar-nav/windmar-demo` | `sl-mar/windmar-demo` | `6464e9782489` |
| `caiofelipe04/roteiro-de-viagem` | `caiofreitas-lab/roteiro-de-viagem` | `05f028f2f94a` |
| `anthonyrodrigues443/checkout-auditor` | `manasshete/checkout-auditor` *(el sucesor devuelve `0`, no `1`)* | `b823abae32db` |

🔴 **Nota de dirección, declarada y NO resuelta:** la firma dice **cuál de los dos lados salió del
índice**, y eso es lo que se publica. **En los casos donde el «sucesor» es un usuario y el
«predecesor» una organización** (`aperturelabsltd/rfidler`, `alanec0/ski-lift`, `erwin-rs/smn-apis`)
**la dirección del traslado no está establecida por este instrumento**: un repo puede moverse de
organización a persona. **Se registra la asimetría medida, no una historia sobre quién se lo llevó.**

### 4. 🥇🥇 Un renombrado que es un AVISO DE RETIRADA, no un cambio de nombre

`ropensci/citesdb` → **`ropensci-archive/citesdb`**. El sufijo `-archive` en la organización de destino
**no es cosmética: es el ciclo de vida del proyecto**. Medido hoy: **14 ★, último push `2023-05-11`,
licencia `NOASSERTION`** ⇒ **43 meses parado**. Esta KB lo tiene publicado bajo el nombre vivo.
🔑 **Un renombrado hacia una organización `*-archive` / `*-attic` / `*-retired` es una NOTICIA DE
DEPRECACIÓN que la firma de renombrado detecta gratis, y ninguna pasada de esta KB la había leído
como tal.** ⇒ `Patrón 490`.

### 5. 🔴 Tres defectos de instrumento, todos de la misma familia: el recorrido que parece completo

- **`191-D3` — DOS INSTRUMENTOS CONCURRENTES SOBRE EL MISMO FICHERO DE SALIDA.** El primer lanzamiento
  del barrido siguió vivo cuando se lanzó el segundo: `firma191.tsv` acabó con **351 filas para una
  población de 191**, y el log imprimió `FIN` sin error. **Los slugs distintos sí eran 191** (el dato se
  salvó), **pero el recuento de filas habría inflado la población un 84 % si se hubiera leído como
  población.** 🔑 **Regalo accidental:** los **160 slugs sondados dos veces devolvieron resultado
  IDÉNTICO en las dos corridas, 0 discrepancias** ⇒ el **control de repetición de `187-D3` quedó
  satisfecho gratis**. Se declara como accidente aprovechado, **no como diseño**.
- **`191-D4` — UN COMANDO DENTRO DE UN `while read` SE COMIÓ EL `stdin` DEL BUCLE.** El barrido de los
  24 grupos de homónimos cubrió **8** y escribió `FIN`. **No falló: terminó antes, y la salida parecía
  completa.** Causa: `gh api` dentro del bucle consume la entrada que alimenta al propio `read`.
  Arreglo: `</dev/null` en cada comando de red. Con el arreglo: **24 de 24 grupos.**
  🔴 **Un tercio de cobertura con forma de informe terminado** es exactamente la clase de error que esta
  KB colecciona. ⇒ `Patrón 491`.
- **`191-D5` — RUTA RELATIVA RESUELTA DESDE EL DIRECTORIO EQUIVOCADO, TRES VECES EN UNA PASADA.**
  `poblacion191.py` falló con `FileNotFoundError` por leer `agents/top.md` desde el cwd;
  el log del barrido se escribió fuera del árbol por lo mismo; y **`barre189.sh`, tal como está
  COMMITEADO, apunta a `CENSO=/tmp/travel-kb/...`, que no existe en este entorno**
  (`ls -d /tmp/travel-kb` → *No such file or directory*) ⇒ **el instrumento de la 189 es inejecutable
  aquí tal cual.** Es `89-D2` de `retail` y `184-D1` de esta KB, por tercera vez. **Arreglo aplicado:
  `cd "$(git rev-parse --show-toplevel)"` en la cabecera de todo instrumento de esta pasada.**

## 2027-01-02 — pasada 190: 🥇🥇🥇 **La firma de renombrado se salva por los pelos: `facebook/react` devuelve `422` como un repo inexistente, y está RENOMBRADO a `react/react` — casi publico el titular contrario**

> **Serie de ruido #448.** Cotas `190-P4` 🔴 **REFUTADA** (2 nuevos de 26, pedía ≤ 1) y
> `190-P5` ✅ **ACIERTO** (0 slugs de las 4 regionales, pedía ≤ 1, **36.ª saturación**).

### El defecto más caro de esta pasada, y no publicó ni una cifra falsa porque `184-D3` lo paró

Las pasadas 188 y 189 tratan el estado **`raw` 200 + `search/repositories` con `repo:` → HTTP 422**
como **firma de renombrado**. Al auditar el canal esta pasada aparecieron **cuatro** repos en ese
estado, y uno era **`facebook/react`**. Di por sentado que React no puede estar renombrado —*todo el
mundo sabe dónde está React*— y escribí el titular **«el `422` NO es una firma de renombrado, porque
`facebook/react` existe, no está renombrado y devuelve `422`»**.

🔴 **Era falso.** La búsqueda global por nombre devuelve **`react/react` con 251.836★**, y
`git ls-remote` de los dos da **el mismo HEAD `599f5cd016e1`** ⇒ **`facebook/react` ESTÁ renombrado a
`react/react`**. La firma **se sostiene**, y los cuatro casos son renombrados de verdad:

| Slug consultado | `raw` | `search repo:` | Sucesor resuelto | HEAD compartido | ¿Sucesor indexado? |
|---|---|---|---|---|---|
| [`facebook/react`](https://github.com/facebook/react) | 200 | **422** | **`react/react`** (251.836★) | `599f5cd016e1` | ✅ sí |
| [`geekan/MetaGPT`](https://github.com/geekan/MetaGPT) | 200 | **422** | **`FoundationAgents/MetaGPT`** | `11cdf466d042` | ✅ sí |
| [`All-Hands-AI/OpenHands`](https://github.com/All-Hands-AI/OpenHands) | 200 | **422** | **`OpenHands/OpenHands`** (96.852★, MIT leída) | `c9efdf1a65c3` | ✅ sí |
| [`google/transit`](https://github.com/google/transit) | 200 | **422** | **`MobilityData/gtfs`** (1.120★, Apache-2.0 leída) | `68a4380eff47` | ✅ sí |
| [`graphhopper/graphhopper`](https://github.com/graphhopper/graphhopper) (control −) | 200 | **1** | — | — | no aplica |

🔑 **La lección no es sobre GitHub, es sobre la evidencia:** *«esto no puede estar renombrado»* es una
**creencia de fondo**, no una medición, y entró en el razonamiento como si fuera un dato.
**`184-D3` — auditar todo extremo antes del titular — se pagó solo en esta pasada.** ⇒ `Patrón 486`.

🔴 **Límite de canal nuevo y declarado:** `https://github.com/<slug>` devuelve **403 desde este
entorno** (proxy), así que **el canal de REDIRECCIÓN HTML no existe aquí** y un renombrado **no se
puede confirmar por `Location:`**. Lo que sí funciona es **identidad de HEAD por `git ls-remote`**, y
es el que hay que usar.

### El canal mandado, las dos mitades

- **Global (4 consultas):** 26 candidatos, **24 en censo**, **2 «nuevos»** que no son nuevos
  (`geekan/MetaGPT` alias renombrado; `anyopensource/awesome-llm-apps` fork homónimo) y **ninguno de
  travel** ⇒ **0 filas**. Controles en la misma corrida (`189-D1`): `Qloapps/QloApps` censo=9/raw 200 ✅,
  `nonexistent-owner-zzz/nope-zzz` censo=0/raw 404 ✅.
- **Regional (4 consultas, una por región):** **CERO slugs de `github.com`**, ni uno.
  **36.ª saturación consecutiva.** Las 4 devuelven prensa sectorial (Skift, PhocusWire, TravelPulse,
  WTM, Expedia, Amadeus) y **sirven para `intel/market.md`, no para una tabla de repos** — que es
  exactamente donde se han usado.

---

## 2027-01-02 — pasada 189: 🥇🥇🥇 **El canal B CAE por primera vez: 16 consultas dan 54,4 % de repos nuevos REALES contra el 65,9 % de las 12, −11,5 puntos — el pozo se está secando y la cota lo pedía como ≤ +3,0, no como una subida**

> **Serie de ruido #440.** Cota `189-P4`: ✅ **ACIERTO**, **31 nuevos reales de 57** (pedía que el
> incremento fuera ≤ +3,0 puntos; salió **−11,5**).
> ⚖️ **Comparativa sellada contra `189-P6`, corrida el mismo día y contra el mismo censo:
> 54,4 % contra 0,0 %.**

La serie del canal de artefacto curado, **cuatro pasadas con la MISMA métrica** (*% de candidatos que
no están en el censo ni en una fila con `grep -ril`, existen por `git ls-remote` y no son alias por
identidad de HEAD*):

| Pasada | Consultas | Candidatos | Nuevos REALES | Rendimiento | Δ |
|---|---:|---:|---:|---:|---:|
| 186 | 4 | 21 | 9 | 42,9 % | — |
| 187 | 8 | 41 | 25 | 61,0 % | +18,1 |
| 188 | 12 | 44 | 29 | 65,9 % | +4,9 |
| **189** | **16** | **57** | **31** | **54,4 %** | **−11,5** |

🔑 **La derivada era la pregunta correcta y la respuesta es que el pozo se seca.** El número absoluto
de nuevos sube (29 → 31) mientras el rendimiento cae: **cuatro consultas más devolvieron 13
candidatos más y sólo 2 repositorios nuevos reales.**

### El descuento, publicado en bruto y en neto (`Receta P187-3`)

| | |
|---|---:|
| candidatos devueltos por las 16 consultas | **57** |
| − ya en el censo o en una fila (`grep -ril`, `188-D5`) | **−22** |
| = fuera del censo (BRUTO) | **35** (61,4 %) |
| − NO EXISTEN (`raw` 404 **y** `ls-remote` sin HEAD) | **−3** |
| − par con HEAD idéntico entre sí | **−1** |
| = **NUEVOS REALES (NETO)** | **31** (54,4 %) |

**Los 3 inexistentes:** `snstac/AIS-catcher`, `wikman/RevPy` y `nikhilmahashabde/inspirations` — los
tres con **las dos condiciones** (`187-D8`: una sola no basta; `rickstaa/awesome-adsb`,
`hiramvillarreal/iotpos` y `lemonyte/ferry-planner` dan **`raw` 404 CON HEAD** y están perfectamente
vivos). **El par con HEAD idéntico:** `flix-tech/RevPy` ≡ `nmarwen/revpy` (`ab15084d1c43`) — y
`Patrón 475` sigue en pie: **HEAD igual prueba mismo CONTENIDO, no mismo REPOSITORIO**, y aquí lo más
probable es un *fork* sin divergir.

### 🔴🔴 `Patrón 481` — un FORK DIVERGENTE de un miembro del censo pasa los TRES descuentos

`benct/opentraveldata` salió como «nuevo real»: no está en el censo con ese slug, existe, y su HEAD
(`6c0f2446731b`) **no coincide con ninguno**. Pero `opentraveldata/opentraveldata` **sí está en el
censo** y está publicado en **6 ficheros de esta KB**. Es el mismo proyecto con el árbol divergido.

**Medido sobre los 31: `5 de 31 (16,1 %)` comparten el NOMBRE de repositorio con un miembro del censo
y tienen HEAD distinto.**

| «nuevo real» | HEAD | miembro del censo con el mismo nombre |
|---|---|---|
| `shreesh-webkul/hotelcommerce` | `b13ef0a1854f` | `webkul/hotelcommerce` |
| `benct/opentraveldata` | `6c0f2446731b` | `opentraveldata/opentraveldata`, `opentravel-data/opentraveldata` |
| `vkrause/awesome-transit` | `d10001971f98` | `mobilitydata/awesome-transit` |
| `markjd84/awesome-transit` | `98257c95e09c` | `mobilitydata/awesome-transit` |
| `austinhuang0131/awesome-transit` | `4747155f2c72` | `mobilitydata/awesome-transit` |

🔑 **La identidad de HEAD caza ALIAS y es ciega a los FORKS DIVERGENTES.** Descontando los 5, el
rendimiento sería **26 de 57 = 45,6 %** (**−20,3 puntos**) y **la cota seguiría ACERTANDO**: el
hallazgo afila la métrica sin rescatar ni romper el veredicto. ⇒ **Añadir la prueba de NOMBRE al
descuento**, que cuesta cero peticiones.

### 🔴 `Patrón 480` — `MIT` sin frontera de palabra casa `committed` y `transmitted`

Al comprobar si los cuatro repositorios sin fichero de concesión declaraban algo en el README,
`grep -ciE 'licen[sc]e|GPL|MIT|apache|copyright'` devolvió **2 menciones** en
`marcdacosta/ambient-shipping` y **1** en `osmlab/expedia`. **Ninguna era una licencia:**

| «mención» | lo que era de verdad |
|---|---|
| `marcdacosta/ambient-shipping` | **`Unlimited`** ×2 (*More&More Unlimited*) y **`proximity`** |
| `osmlab/expedia` | **`committed`** (*«Expedia Group is committed to…»*) |

**Con `grep -w`: 0 de 4.** 🔑 **Un detector de familia por README que use `MIT` a secas emite MIT para
cualquier repositorio que diga «committed».** Esta KB publica familias de licencia; el canal README es
el CUARTO canal de declaración que ya tenía nombre aquí, y acaba de recibir su primer falso positivo
medido. **Toda sonda de familia por prosa lleva `-w`.**

### Las 16 consultas de artefacto curado, todas nuevas respecto de las 12 de la 188

Hotelería y PMS (4), aviación y ADS-B (2), marítimo y AIS (1), datos abiertos de turismo (1),
revenue management aéreo (1), TPV de restauración (1), GTFS y transit (1), CRM de agencia (1),
alquiler de coches (1), crucero y ferry (1), itinerarios (1), DMO (1), alquiler vacacional (1),
operaciones de aeropuerto (1). **Las de DMO y alquiler vacacional devolvieron CERO repositorios
utilizables** — OpenDestinations es Drupal sin repositorio localizable y el resto eran catálogos
comerciales etiquetados como «open source». **Se escribe el cero.**


## 2027-01-02 — pasada 188: 🥇🥇🥇 **El canal B NO se agota al ampliar: 12 consultas dan 65,9 % de repos nuevos REALES contra el 0,0 % del canal mandado corrido el mismo día — y el mejor hallazgo del canal es una licencia que dice MIT y prohíbe redistribuir**

> **Serie de ruido #432.** Cota `188-P4`: **ACIERTO**, **29 nuevos reales de 44** (pedía ≥ 40 %).
> Comparativa sellada contra `188-P6`: **65,9 % contra 0,0 %.**

La serie del canal de artefacto curado, **tres pasadas medidas con la misma métrica** (*% de
candidatos que no están en el censo, existen por `git ls-remote` y no son alias por identidad de
HEAD*):

| Pasada | Consultas | Candidatos | Nuevos REALES | Rendimiento |
|---|---:|---:|---:|---:|
| 186 | 4 | 21 | 9 | 42,9 % |
| 187 | 8 | 41 | 25 | 61,0 % |
| **188** | **12** | **44** | **29** | **65,9 %** |

🔴 **La cota era perdible por la razón correcta y no se perdió:** el sobre dijo que *«el rendimiento
ha SUBIDO al ampliar, lo que sugiere que las 4 primeras consultas eran las malas, no que el pozo sea
profundo»*. **Con 12 sigue subiendo, 4,9 puntos.** El pozo **no** está seco. 🔑 **Pero el ascenso se
está aplanando: +18,1 puntos de 4→8 y +4,9 de 8→12. La 189 debe sellar una cota sobre la DERIVADA,
no sobre el nivel.**

**Las 12 consultas de artefacto curado, todas nuevas respecto de las 8 de la 187:** ferroviario y
horarios, crucero/ferry/marítimo, catálogo de servidores MCP de viaje, alquiler vacacional y
hostales, reserva de restaurante y POS, NDC/IATA de oferta y orden, geocoding/mapas/ruteo,
revenue management hotelero, tour operador/DMC, documento de viaje biométrico, fidelización y
millas, y carsharing/alquiler de coche.

### El descuento, publicado en bruto y en neto (`Receta P187-3`)

| | repos |
|---|---:|
| candidatos devueltos por las 12 consultas | **44** |
| ya en el censo (búsqueda **insensible a mayúsculas**) | **11** |
| nuevos en bruto | **33** = 75,0 % |
| − NO EXISTEN (`raw` 404 **y** `ls-remote` sin HEAD) | **−2** |
| − ALIAS por identidad de HEAD | **−2** |
| **nuevos REALES** | **29 = 65,9 %** |

**Los 2 inexistentes:** `geoglify/geoglify` y `gitayam/short_term_land_lord` — los dos con `raw`
404 **y** `ls-remote` sin HEAD, **las dos cosas** (`187-D8`: una sola no basta; tres candidatos más
dieron `raw` 404 **con** HEAD y están perfectamente vivos — `neroden/timetable_kit`,
`lemonyte/ferry-planner` y `ariadnext/wzmrtd`, este último con 12★ desde 2012).

**Los 2 alias:**
- `luqmaan/awesome-transit` → HEAD `5a983e319c44`, **idéntico a `MobilityData/awesome-transit`**
  (1.891★, CC0-1.0) y a `CUTR-at-USF/awesome-transit`. **Es el TERCER nombre del mismo repositorio**
  y cierra la cadena que la 187 abrió: `luqmaan` → `CUTR-at-USF` → `MobilityData`.
- `open-ndc/ndc-java-sdk` → HEAD `f983d444986d`, **idéntico a `xurde/ndc-java-sdk`**, que ya estaba
  censado. **Y aquí la regla de la 187 se rompe.**

### 🔴🔴 `Patrón 475` — la identidad de HEAD prueba MISMO CONTENIDO, no MISMO REPOSITORIO

`Receta P187-3` paso 3 dice: *«descuenta los ALIAS por identidad de HEAD, y no confundas alias con
fork: tres `awesome-transit` con tres HEAD distintos son forks divergentes»*. **Probar un fork por
HEAD DISTINTO es correcto. Deducir un alias de HEAD IGUAL no lo es: un fork que nunca ha divergido
tiene exactamente el mismo HEAD que su origen.**

Medido en el caso: `xurde/ndc-java-sdk` tiene **3★, 14 forks y último push 2015-10-18**;
`open-ndc/ndc-java-sdk` **persiste fuera del índice de búsqueda (3/3)** y por tanto no tiene cifras
comparables. **La evidencia disponible no distingue «alias» de «fork sin divergir», y el resultado
de búsqueda que lo trajo llamaba a `xurde` «un fork».** ⇒ **Se descuenta igualmente**, porque el
descuento es la opción conservadora, **y se nombra la ambigüedad en vez de resolverla por
conveniencia.** El test que sí la resolvería —`parent`/`fork` de `gh api repos/{slug}`— **es HTTP 403
en esta sesión, 21.ª pasada.**

### 🔴 `Patrón 476` — un censo con clave SENSIBLE A MAYÚSCULAS re-descubre lo que ya tiene

`Njoguu/loyalty-program-api` salió del canal como candidato. `grep -rl` **sensible a mayúsculas** no
lo encuentra en ningún fichero; `grep -ril` lo encuentra **4 veces** en `agents/top.md` y
`repos/foundations.md`. **Esta KB lo publica como `njoguu/loyalty-program-api`, en minúscula, y el
propietario real es `Njoguu`.** Los dueños de GitHub son **insensibles a mayúsculas para resolver** y
**sensibles para mostrar**: la URL publicada funciona y la cadena no casa. 🔑 **Una comprobación de
censo hecha en sensible habría re-publicado como hallazgo un repo que esta KB lleva cuatro celdas
citando. El control fue usar `-i`, y por eso este párrafo existe en vez de una fila duplicada.**

### Lo que el canal devolvió y NO se publica

**22 candidatos se sondaron a fondo (9 grafías × 3 ramas = 27 sondas cada uno) y 6 no tienen
concesión:** `kevit/awesome-trains`, `JWDobken/awesome-train-europe`, `lemonyte/ferry-planner`,
`alphabit-technology/erpnext-restaurant`, `miladsade96/cabinly`, `privacybydesign/dmrtd`.
🔴 **Tres de esos seis los dio el canal por licenciados** (MIT, GPL-3.0 y «librería»): **3 de 22 =
13,6 % de afirmaciones de licencia falsas en el sentido permisivo, y el emisor no es la API de
GitHub sino el canal de descubrimiento.**

⚠️ **Coincidencia de sha declarada, que NO es doble conteo** (`89-D4` de `retail`):
`neroden/timetable_kit` y `satisfecho/pos` comparten `LICENSE` sha `8486a10c4393` (34.522 B) porque
**es el texto AGPL-3.0 literal enviado por dos repositorios distintos** — dos concesiones reales.
Los cuatro `LICENSE` de MIT del lote tienen **cuatro shas distintos**, porque MIT lleva el titular
en el cuerpo.


## 2027-01-02 — pasada 187: 🥇🥇 **El canal B se sostiene como PROCEDIMIENTO: 8 consultas de artefacto curado dan 61,0 % de repos nuevos — pero el recuento en bruto (70,7 %) escondía 2 repos inexistentes y 2 ALIAS de miembros del censo**

> **Serie de ruido #424.** Cota `187-P2`: **ACIERTO**, 25 nuevos reales de 41 candidatos (pedía ≥ 25 %).

La 186 ascendió el canal B de hallazgo a nominación con **9 de 21 (42,9 %)** sobre 4 consultas. La
pregunta sellada era si **las 4 primeras lo habían agotado**, como el superlativo agotó el canal
mandado. **No lo agotaron:** con 8 consultas el rendimiento *sube*.

**Las 8 consultas de artefacto curado corridas:** listas `awesome` por subdominio (transit/GTFS,
aviación, self-hosted travel), páginas `github/topics/*` (`hotel-management-system`,
`itinerary-planner`/`trip-planner`, `airline-reservation`/GDS/NDC, `agentic-commerce`) y catálogos MCP.

🔴 **`184-D3` aplicado ANTES del titular — y recortó el hallazgo de 29 a 25:**

| | repos |
|---|---:|
| candidatos devueltos por las 8 consultas | 41 |
| «nuevos» por búsqueda literal en `censo_total.txt` | **29 (70,7 %)** |
| — no existen (`raw` 404 + `search` 422 + `git ls-remote` sin HEAD) | −2 |
| — **ALIAS de un repo que YA está en el censo**, por identidad de HEAD | −2 |
| **nuevos REALES** | **25 (61,0 %)** |

**Los dos inexistentes:** `samrand96/hotel-management-system` y
`locus-technologies/agentic-commerce-protocol-demo`. **Un 404 no es un hallazgo.**

**Los dos alias, probados al nivel del commit** (la prueba que `186-D5` dejó escrita):

| slug devuelto | HEAD | el del censo | HEAD | veredicto |
|---|---|---|---|---|
| `CUTR-at-USF/awesome-transit` | `5a983e319c44` | `MobilityData/awesome-transit` | `5a983e319c44` | 🔴 **MISMO HEAD ⇒ alias** |
| `mauriceboe/TREK` | `3b5ff5b8261f` | `liketrek/TREK` (16.751★) | `3b5ff5b8261f` | 🔴 **MISMO HEAD ⇒ alias** |

🔑 **El alias de `TREK` es nuevo y vale por sí mismo:** `liketrek/TREK` tiene **16.751★** y es
**AGPL-3.0** (cuerpo `LICENSE` 34.523 B) — es el planificador de viaje self-hosted más estrellado que
ha tocado esta KB, y el canal lo devolvió **bajo un slug que no es el suyo.** Si el recuento se
hubiera publicado en bruto, habría entrado como «repo nuevo» un segundo ejemplar del mismo.

🔴 **Y tres `awesome-transit` más NO son alias:** `vkrause` (`d10001971f98`), `markjd84`
(`98257c95e09c`) y `austinhuang0131` (`4747155f2c72`) tienen **HEAD distinto entre sí y del de
MobilityData** ⇒ son **forks divergentes**, no copias. **La identidad de HEAD separa las dos cosas;
el nombre no.** ⇒ `Receta P187-3`.
## 2027-01-02 — pasada 186: 🔴 **El detector de modo gramatical barre 129 READMEs del censo y encuentra CERO menciones propositivas — `Patrón 463` descansaba sobre 1 caso y sigue descansando sobre 1 caso**

> **Serie de ruido #416.** Sobre sellado en `1a1ab34` antes de la primera consulta.
> Agentes y skills: **2 filas nuevas en `agents/top.md`** (ver allí), las dos del canal B.
> **Red: 135 slugs × hasta 8 sondas de README.** Instrumento: `compose/code/p186-modo/`.

`186-P3` selló que el canal README tiene **modo gramatical**: que mencionar una licencia en modo
**PROPOSITIVO** (*«Suggested `LICENSE`: MIT»*) no es concederla. La cota pedía barrer ≥ 120 READMEs y
encontrar **≥ 3 slugs propositivos**. **Sale REFUTADA: 0.**

| Clase | Slugs | % |
|---|---:|---:|
| `DECLARATIVO` (*licensed under*, *released under*, *see LICENSE*) | 52 | 40,3 % |
| `SIN_MENCION` (el README no nombra licencia alguna) | 50 | 38,8 % |
| `INDETERMINADO` (menciona sin verbo: insignia suelta, entrada de índice) | 27 | 20,9 % |
| **`PROPOSITIVO`** | **0** | **0,0 %** |
| `AMBOS` | 0 | 0,0 % |

**Muestra:** `censo_total.txt` (2.157 slugs), **uno de cada 16** para cubrir todo el censo y no su
cabeza ⇒ **135 slugs**, de los que **129 READMEs** se alcanzaron (95,6 %) y 6 no.

### 🔴 El 0,0 % se auditó ANTES de escribir esta sección (`184-D3` + `89-D2`)

**Un cero sólo es un cero si algo POSITIVO pasa a su lado.** Dos controles, corridos contra el mismo
detector, antes de leer el veredicto:

| Control | Esperado | Medido | |
|---|---|---|---|
| [`hiborn4/travel-bot`](https://github.com/hiborn4/travel-bot) (15.684 B, el caso de la 185) | `PROPOSITIVO` | **`PROPOSITIVO`** | ✅ dispara en **L389**: *«Suggested `LICENSE`: MIT (change as desired).»* |
| [`gondola-ai/gondola-mcp`](https://github.com/gondola-ai/gondola-mcp) (13.156 B) | `DECLARATIVO` | **`DECLARATIVO`** | ✅ dispara en **L299**: *«MIT — see [LICENSE](LICENSE).»* |

**El instrumento funciona y el 0,0 % es un hallazgo, no un defecto.** (El control positivo falló la
primera vez con `NameError: __file__`, **en voz alta**; un control que hubiera fallado en silencio
habría impreso el mismo 0,0 % y lo habría hecho pasar por medición. Es `89-D2` evitado por ruido, no
por mérito.)

🔑 **Lo que queda medido:** la tasa de modo propositivo en el censo de `travel` es
**0 de 129**, y contando `travel-bot` —que NO está en el censo— **1 de 130 (0,8 %)**.
⇒ **`Patrón 463` describe UNA RAREZA, no un canal.** Una pasada lo nominó como quinto canal de
declaración a partir de un solo caso; 130 lecturas después sigue teniendo un solo caso.
**Y el orden importa: la nominación pedía barrer «slugs SIN fichero de concesión», lo que exige una
sonda de concesión por slug ANTES de empezar. Invertido el orden —barrer READMEs primero, sondear
sólo los propositivos— el coste cae un orden de magnitud y la respuesta es la misma: no hay
propositivos que sondear.** `Receta P186-2`.

⚠️ **Límite declarado:** las **27** `INDETERMINADO` son insignias y entradas de índice sin verbo. No
se cuentan como declarativas —meterlas ahí inflaría el denominador del modo— **ni** como propositivas.
Si alguna pasada quiere atacarlas, el canal es la **insignia del README**, que `retail` ya midió como
cuarto canal de declaración, no el modo gramatical.


## 2027-01-02 — pasada 185: 🥇🥇 **Los 2 candidatos nuevos del canal global, medidos: uno sin concesión alguna tras 22 sondas, el otro con 7★ y 21 meses parado**

> **Serie de ruido #408.** Sobre sellado en `8064a4e` antes de la primera consulta.
> Agentes y skills: **cero filas nuevas en `agents/top.md`**; las dos de abajo se registran **aquí**,
> que es el fichero cuyo trabajo es guardar lo medido aunque no ascienda.

`185-P4` selló la **14.ª saturación** del canal global y **sale REFUTADA: 2 de 26 candidatos son
nuevos** para el censo (2.410 slugs en la unión `censo_total.txt` + todo slug citado en el corpus).
**Las 4 consultas globales mandadas se corrieron literales.**

| Repo | Licencia **leída** | Stars | `pushed_at` | Estado |
|------|--------------------|-------|-------------|--------|
| [quantumcoderrr/raahi](https://github.com/quantumcoderrr/raahi) | **MIT** (`LICENSE`, 1.063 B, `sha256:eef81e45b925`, igual en `main` y `master`) | **7** | **2025-04-05** (21 meses) | ✅ vivo · ❌ no asciende: sin masa ni actividad |
| [hiborn4/travel-bot](https://github.com/hiborn4/travel-bot) | 🔴 **NINGUNA** — 11 grafías × 2 ramas = **22 sondas, 0 × HTTP 200** | n/d (`search` → **422**) | n/d | ✅ vivo (`8071ad0b…`) · ❌ **sin concesión** |

🔑 **`travel-bot` es el caso que vale.** Su README (15.684 B) menciona la licencia una sola vez:
**`* Suggested `LICENSE`: MIT (change as desired).`** — una **sugerencia al lector**, no una concesión.
Un barrido por palabra clave sobre el README lo habría publicado como MIT. ⇒ **`Patrón 463`**: los
cinco canales de declaración de esta KB **no prueban el MODO GRAMATICAL** de la mención.

**Los otros 24 candidatos ya estaban en censo** (`flyai`, `TravelAI`, `wander-agent`,
`trip_planner_agent`, `TripStar`, `trip-optimizer`, `Yuntu`, `ai_travel_agent`,
`JourniOne-Planning-Skills`, `voyagio`, `travelai`, `travel-guide-ai`, `ofbiz-framework`,
`erpnext`, `twenty`, …). **Saturación real medida: 24 de 26 (92,3 %)** — alta, pero **no 100 %**, y la
cota pedía 100 %.


## 2027-01-02 — pasada 184: 🥇🥇 **13.ª saturación del canal global, y esta vez con 20 candidatos: `20 de 20` ya estaban en el censo — el 100,0 % más ancho que ha medido esta KB**

> **Serie de ruido #400.** Sobre sellado en `e80ad9c` **antes de la primera `WebSearch`**; no anotado.
> Agentes y skills: **cero filas nuevas**. Las **8 consultas mandadas se corrieron igual** y el
> resultado, **incluido el cero**, se escribe — pero **no puntuó ninguna cota** (nominación 7 de la
> 183, respetada por **cuarta pasada**).

Las dos consultas de descubrimiento de agentes (`top open source AI agents travel 2027 github MIT` y
`github trending travel AI 2027`) devolvieron **20 slugs distintos**. **Cruzados contra los 2.450
slugs del censo con `grep -qixF`: 20 de 20 ya estaban.** La 183 midió **8 de 8**; ésta **cuadruplica
la muestra y el resultado no se mueve**.

| Candidato devuelto | ¿En censo? |
|---|---|
| `yealexchen/flyai`, `Azure-Samples/azure-ai-travel-agents`, `nirbar1985/ai-travel-agent`, `bytewiz3/TravelGPT` | ✅ los 4 |
| `tonykipkemboi/trip_planner_agent`, `virajmishra1/wander-agent`, `michaelpersonal/trip-optimizer` | ✅ los 3 |
| `JourniOne-ai/JourniOne-Planning-Skills`, `RajveerSingh-24/ai_travel_agent`, `Danceiny/gotry` | ✅ los 3 |
| `zero-to-mastery/travel-guide`, `philipposk/Travel`, `pydevcasts/travelai`, `birajcoder/travel-guide-ai` | ✅ los 4 |
| `busrarafa/ai-travel-planner`, `luillyfe/travel-agent`, `lohiyah/tripwhisperer`, `ezahpizza/travel-agent-backend`, `bjornmelin/openai-agents-travel-graph` | ✅ los 5 |
| `phptravels/phptravels` | ✅ en censo **como 404 medido por la 180** |

🔑 **Lo que esto ya no es.** Doce pasadas seguidas se podía argumentar que la muestra era pequeña.
**Con 20 candidatos y 100,0 %, el canal de descubrimiento de agentes de travel por `WebSearch` está
agotado para esta KB**, y seguir gastando turnos en él es gasto, no búsqueda. 🔴 **Lo que NO se sigue
de esto es que no existan agentes nuevos: se sigue que ESTE CANAL no los encuentra.** Las dos
consultas devuelven agregadores (`sourcepulse.org`, `awesome.ecosyste.ms`, `trendshift.io`) que
reciclan los mismos repos; **un canal distinto —el `pom.xml` de `184-P5`— sí devolvió información
nueva sobre repos que ya teníamos.** La lección es **cambiar de canal, no de consulta**.

### Lo que sí se mueve en agentes, y viene de leer, no de buscar

- **Las dos filas `HL7` dejan de ser un desacuerdo entre brazos** (`184-P3`, ACIERTO): el cuerpo de
  167 B, idéntico en los dos repos, **nombra `CC0` para el documento entero** ⇒ el oro `HL7-FHIR` de
  la 183 era la etiqueta equivocada. Detalle que importa: **el cuerpo dice `CC0`, sin versión**, y el
  brazo emite `CC0-1.0` ⇒ es un **refinamiento**, no un fallo, y con él ya son **6**.
- 🔴 **`rmickel81/SES-Hospedajes-API` queda marcado como SOSPECHA, no como corrección.** El brazo E
  dice `MULTI` por su regla de **prosa castellana** (E1), y esta KB arrastra el aviso de que toda
  medición de familia en LATAM está sesgada hacia `UNKNOWN`. **Un disparo de E1 sin leer el fichero
  no es un hallazgo.**

## 2027-01-01 — pasada 183: 🥇🥇🥇 **El acuerdo de tres clasificadores NO es evidencia de acierto: coinciden en 42 filas y la adjudicación a mano sólo confirma 35, con 6 de los 7 fallos en UN mecanismo compartido — la COMPOSICIÓN**

> **Serie de ruido #392.** Fichero **APPEND-ONLY**: sección fechada nueva arriba, historia debajo.

**`183-P3` era la comparativa de la pasada y quedó REFUTADA**, que es para lo que servía.

- **H-FÁCIL** (los tres brazos coinciden porque esos ficheros son inequívocos) pedía **≥ 38 de 42**.
- **Medido: 35 de 42 (83,3 %)** ⇒ gana **H-MODO-COMÚN**: *coinciden porque comparten ascendencia, y
  por tanto comparten defecto*.
- **El mecanismo, nombrado como exigía la cota:** **6 de los 7 fallos son de COMPOSICIÓN.** Los tres
  brazos resuelven la licencia casando **UN SOLO token de familia** y no leen **los ELEMENTOS ni la
  VERSIÓN** que vienen detrás.

| Repo | Oro (leído a mano) | Los tres brazos dijeron | Mecanismo |
|---|---|---|---|
| [`ClickHouse/adsb.exposed`](https://github.com/ClickHouse/adsb.exposed) | **CC-BY-NC-SA-4.0** | `CC-BY-NC` | elemento **SA** soltado |
| [`gadec-uk/departures-board`](https://github.com/gadec-uk/departures-board) | **CC-BY-NC-SA-4.0** | `CC-BY-NC` | elemento **SA** soltado |
| [`tbsalling/aismessages`](https://github.com/tbsalling/aismessages) | **CC-BY-NC-SA-4.0** | `CC-BY-NC` | elemento **SA** soltado |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | **CC-BY-3.0** | `UNKNOWN` | el cuerpo dice *«Creative Commons Legal Code / Attribution 3.0 Unported»* y **no contiene la cadena «Creative Commons Attribution»** |
| [`eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework`](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework) | **CC-BY-4.0** | `UNKNOWN` | 248 B en prosa: *«licenced under Attribution 4.0 International»*, y el fichero es **`LICENCE`** (grafía británica) |
| [`kelvinn/capparselib`](https://github.com/kelvinn/capparselib) | **MPL-1.1** | `MPL-2.0` | **versión fijada por el nombre de familia**; el cuerpo dice *«Version 1.1»* ×2 y **cero** apariciones de 2.0 |
| [`rmickel81/SES-Hospedajes-API`](https://github.com/rmickel81/SES-Hospedajes-API) | **MULTI** | `CC-BY` | **cardinalidad** (ya cubierta por `Patrón 449`), no composición |

🔑 **Esto NO es `Patrón 449`.** Aquél es **cardinalidad**: varias licencias en un fichero. Éste es el
eje **perpendicular**: **UNA licencia hecha de VARIOS elementos** (`BY` + `NC` + `SA` + `ND`, versión,
port). **Un token único no puede representar un identificador compuesto.** ⇒ `Patrón 452`.

🔴 **Y `CC-BY-NC` vs `CC-BY-NC-SA` no es un matiz de catálogo:** el `SA` es **copyleft sobre la obra
derivada**. Las tres filas que lo soltaron describen como *«no comercial»* algo que además
**obliga a publicar el derivado bajo la misma licencia**. Para una propuesta de estudio son
respuestas distintas.

### Lo que el arreglo de composición dio, y lo que costó

Se construyó el **brazo E** = brazo D + composición. Medido sobre las 88:

| Brazo | Aciertos / 88 | Si un REFINAMIENTO cuenta |
|---|---:|---:|
| **C** (el de la 182) | 58 — **65,9 %** | 65,9 % |
| **D** (= C + las correcciones de `183-P4`) | 67 — **77,3 %** | 77,3 % |
| **E** (= D + composición) | **71 — 80,7 %** | **75 — 85,2 %** |

🔴 **El primer intento de brazo E fue PEOR que D (66 de 88), y por un defecto mío:** el test de
presencia de Creative Commons se escribió sobre **el nombre de un elemento** (`Attribution`), que es
**un sustantivo inglés corriente en texto de licencia** — Apache-2.0 tiene una sección de atribución
y `MIT-0` se llama literalmente *«MIT No Attribution»*. **El resolvedor de composición secuestró 9
ficheros que no son CC.** ⇒ `183-D3` + `Patrón 455`.

🔑 **Y las 4 «regresiones» que le quedan a E no son errores: son REFINAMIENTOS.** `CC-BY` → `CC-BY-4.0`,
`CC-BY` → `CC-BY-3.0`, `CC-BY-NC` → `CC-BY-NC-4.0`. **E es más preciso que el oro, y la métrica de
igualdad exacta castiga la precisión que no sabe codificar.** Por eso se publican **las dos
métricas** y no una. ⇒ `Patrón 456`.

## 2027-01-01 — pasada 182: 🥇🥇🥇 **Los 7 «que no declaran en NINGÚN canal» declaran 3 — y ninguno de los 3 por un canal que esta KB hubiera sondeado: una grafía nº 11, una propiedad de `pom.xml` y un badge**

> **Serie de ruido #384.** Sobre sellado en `2b3e112`. Instrumentos en `compose/code/p182-entrada/`.

`181-P4` publicó **7 de 96 repositorios (7,3 %) sin declaración en ningún canal**. `182-P5` sondeó
**los 7** en README y manifiesto. **Tres sí declaran**, y el patrón es que **ninguno lo hace donde el
barrido miraba**:

| Repo | ¿Declara? | Canal y cadena literal | Por qué el barrido no lo vio |
|------|-----------|------------------------|------------------------------|
| [ZeroPass/dmrtd](https://github.com/ZeroPass/dmrtd) | ✅ **LGPL-3.0** | badge `shields.io/badge/License-LGPL_v3` **y fichero `LICENSE.LGPL` @`master` (200)**, cabecera *«GNU LESSER GENERAL PUBLIC LICENSE Version 3»* | 🔴 **`LICENSE.LGPL` es la GRAFÍA Nº 11**: no está en las 10 de `barre181.sh` |
| [OpenTravel/OTM-DE-Compiler](https://github.com/OpenTravel/OTM-DE-Compiler) | ✅ **Apache-2.0** | `pom.xml:108` → `<license.file>${basedir}/apache2-license.txt</license.file>`; **`apache2-license.txt` existe (200)** | 🔴 **`pom.xml` NO está en la lista de manifiestos** (`DESCRIPTION pyproject.toml package.json composer.json Cargo.toml setup.cfg`) |
| [judsonmitchell/ClinicCases](https://github.com/judsonmitchell/ClinicCases) | ✅ **MIT** | prosa del `README.md`: *«License (MIT)»* + el texto de permiso | El canal badge existía desde la 178; la **prosa** del README, no |

**Los otros cuatro, adjudicados uno a uno entre privativo y descuido:**

| Repo | Veredicto | Evidencia |
|------|-----------|-----------|
| [microblink/blinkid-android](https://github.com/microblink/blinkid-android) | 🔴 **PRIVATIVO** | *«A valid **license key** is required…»*, clave de prueba previo registro, atada al *application ID*. **Reserva de derechos explícita** |
| [JackBerck/nusa-mcp](https://github.com/JackBerck/nusa-mcp) | **DESCUIDO** | cero señal: ni README, ni manifiesto, ni badge, ni `pom`/`gradle`/`pubspec` |
| [ddjokic/pyCatenary-NoElast](https://github.com/ddjokic/pyCatenary-NoElast) | **DESCUIDO** | cero señal en los mismos canales |
| [megumi-ben/marco-polo.skill](https://github.com/megumi-ben/marco-polo.skill) | **DESCUIDO** | `README.md` 19.384 B y `SKILL.md` 17.537 B con **0 apariciones de «licen» y 0 de «copyright»** |

🔴 **Y un falso positivo que importa más que los aciertos:** la sonda marcó `blinkid-android` por la
cadena «license», que ahí es una **CLAVE DE PRODUCTO**, no una concesión. **«licen» en un README no
es una declaración**; hubo que leer las cinco apariciones para separarlo. Un recuento de
`grep -c licen` habría publicado **4 de 7 declarando** en vez de 3.

⇒ **La cifra publicable cambia de «7 de 96 no declaran» a «4 de 96 no declaran (4,2 %), y de esos 4
uno es privativo declarado y tres son descuido».** `Patrón 446`.

⚠️ **Lo que esto NO dice, declarado en el sobre:** `n = 7`. **Ninguna tasa de aquí se extrapola a los
otros 139 slugs.** Lo que sí generaliza es el mecanismo: **la ausencia se midió con una lista de
grafías y una lista de manifiestos, y las dos listas tienen agujeros con forma de ecosistema** —
Java/Maven (`pom.xml`) y Dart/Flutter (`pubspec.yaml`) no estaban en ninguna.


## 2027-01-01 — pasada 181: 🥇🥇🥇 **El texto de la GPL-3.0 NOMBRA a la AGPL en su § 13 — y por eso 4 de cada 5 veredictos «AGPL» de esta pasada eran GPL-3.0, el error que más caro sale a quien ALOJA un agente de reserva**

> **Serie de ruido #376.** Fichero **APPEND-ONLY**: esta sección se antepone y la historia queda debajo.

**El defecto, reproducible con una línea.** El texto canónico de la **GPL-3.0** contiene la cadena
`GNU Affero General Public License` **tres veces**, todas dentro de su **§ 13** (*«Use with the GNU
Affero General Public License»*), que es la cláusula de compatibilidad. ⇒ **Cualquier clasificador que
pruebe la cadena AGPL sobre el CUERPO ENTERO antes de resolver GPL-3.0 etiqueta como AGPL todos los
ficheros GPL-3.0.** **Medido esta pasada: 4 de 5 veredictos `AGPL-3.0` eran falsos (80,0 %).**

| slug | `Affero` × | cabecera real | veredicto correcto |
|---|---:|---|---|
| [`Abrechen2/TravStats`](https://github.com/Abrechen2/TravStats) | **17** | *«under the terms of the GNU Affero…»* | ✅ AGPL-3.0 |
| [`SebAlbert/osm2railML`](https://github.com/SebAlbert/osm2railML) | 3 | `GNU GENERAL PUBLIC LICENSE · Version 3` | 🔴 **GPL-3.0** |
| [`interline-io/transitland-lib`](https://github.com/interline-io/transitland-lib) | 3 | `GNU GENERAL PUBLIC LICENSE · Version 3` | 🔴 **GPL-3.0** |
| [`swlines/CIFReader`](https://github.com/swlines/CIFReader) | 3 | `GNU GENERAL PUBLIC LICENSE · Version 3` | 🔴 **GPL-3.0** |
| [`nick-knowles/NeTEx-XML`](https://github.com/nick-knowles/NeTEx-XML) | 2 | *«…under the terms of the GNU General Public License … version 3»* | 🔴 **GPL-3.0** |

🔑 **El discriminador es el RECUENTO —exactamente 3 = la referencia del § 13; ≥ 17 = una concesión
AGPL real— o, más barato todavía, LA CABECERA.**

🔴 **Y por qué es el defecto caro y no uno de contabilidad.** GPL-3.0 y AGPL-3.0 no son una gradación:
se separan **exactamente** en lo que hace un agente de viajes. El **§ 13 de la AGPL** obliga a ofrecer
el código fuente **a quien interactúe con el programa A TRAVÉS DE UNA RED** — que es, literalmente, la
forma de operar de un concierge o un motor de reserva alojado. **El error muerde en las dos direcciones:
llamar AGPL a un GPL-3.0 bloquea un reúso que SÍ estaba permitido; llamar GPL a un AGPL embarca un
incumplimiento en producción.** **Ninguna de las dos se ve en revisión de código.** ⇒ `Patrón 440`.

### 📈 Agentes y skills nuevos esta semana: **cero, décima pasada consecutiva**

**25 de 25 candidatos del canal global YA ESTABAN EN EL CENSO** — `yealexchen/flyai`,
`Azure-Samples/azure-ai-travel-agents`, `nirbar1985/ai-travel-agent`, `bytewiz3/TravelGPT`,
`tonykipkemboi/trip_planner_agent`, `virajmishra1/wander-agent`, `michaelpersonal/trip-optimizer`,
`JourniOne-ai/JourniOne-Planning-Skills`, `busrarafa/ai-travel-planner`, `pydevcasts/travelai`,
`TelivityAI/otaip` y catorce más. **Cero filas nuevas y cero filas de relleno.**
🔴 **Y `phptravels/phptravels` sigue siendo el 404 que midió la 180**, mientras la consulta del
vertical vuelve a devolver páginas del dominio que vende su versión comercial.

### 🔴 Lo que sí se mueve, y no viene del canal: **8 de 88 concesiones PROHÍBEN FACTURAR**

Leídas **del fichero** hoy (`181-P4`, 102 slugs sondeados, 776 peticiones): **seis piezas bajo
`PolyForm Noncommercial 1.0.0`** —`MikkoParkkola/trvl`, `majidkabir/Carbonara`, `majidkabir/Sootcase`,
`mater1996/travel-planning`, `ianTPE/tetra-unfold`, `CarregaErvilhas/nap-dashboard`— más cuatro
CC-BY-NC/NC-SA. **PolyForm-NC es más legible que una CC-BY-NC y exactamente igual de incompatible con
un entregable facturable.**

🔑 **Y dos piezas que las recetas de esta KB daban por utilizables no lo son:** **`n8n-io/n8n`**
declara *Sustainable Use License* (**no es open source**), y **`visa/trusted-agent-protocol`** —pieza
del plano de pago agentic— **no trae concesión sino un acuerdo de click de 398 B**.

## 2027-01-01 — pasada 180: 🥇🥇🥇 **La sección APAC de esta KB declara que NO HAY UNA SOLA NORMA APAC NOMBRABLE — y el mismo fichero, 2.000 líneas más arriba, nombra CINCO con fecha y fuente**

> **Serie de ruido #368.** Fichero **APPEND-ONLY**: esta sección se antepone y la historia queda debajo.

**`intel/market.md:33097`** (canal regional APAC) dice, literal:

> 🔴 **Regulación: CERO fuente, segunda pasada consecutiva.** […] **No hay una sola norma de
> jurisdicción APAC nombrable con fuente.**

**`intel/market.md:31121`** — **~2.000 líneas ANTES, en el mismo fichero** — dice:

> **Lo medido.** Es la región con **más obligaciones ya en vigor**, y son **divergentes**: **Corea del
> Sur**, *AI Basic Act* en vigor el **22 de enero de 2026** […]; **Vietnam**, ley de AI desde el **1 de
> marzo de 2026**; **Taiwán**, *AI Basic Act* desde el **14 de enero de 2026**; **China**, reglas
> vinculantes […] con **etiquetado desde el 1 de septiembre de 2025**; **India**, etiquetado desde […]

Y `intel/market.md:31270` abre la sección APAC con *«**dos leyes entraron en vigor este año**»*.

🔑 **Cinco jurisdicciones, cinco fechas, con fuente. La celda que refuta no llegó después: ya estaba
escrita, más arriba, en el mismo fichero.** Es el hallazgo de `180-P3` y es **PLENA**.

🔑 **Y no es una línea suelta: es la SECCIÓN.** La misma sección produce la afirmación *«APAC es la
única región que aporta código al plano abierto … y a la vez la que no tiene regulador citable»*
(`intel/market.md:33100`), adjudicada **PARCIAL** en `180-P2`. **Dos defectos, una sección** —
exactamente lo que la 179 concluyó de la sección de Perú. ⇒ **El objeto auditable de esta KB no es la
celda: es la sección de canal regional.**

### El marcador de agentes de esta pasada

**Cero agentes nuevos, novena saturación del canal global.** 12 de 13 candidatos ya en el censo
(`yealexchen/flyai` **313** celdas, `TelivityAI/otaip` **190**, `michaelpersonal/trip-optimizer`
**141**); el decimotercero, `phptravels/phptravels`, **no resuelve por `ls-remote`** — es una página
de venta. Detalle en `agents/top.md`.

### 🔴 Lo que sí cambió de estado: dos concesiones NO COMERCIALES dentro del censo `NOASSERTION`

El sondeo de manifiesto de `180-P4` (101 slugs que la 179 no tocó) recupera, entre otras:

| Slug | Manifiesto | Concesión LEÍDA | Consecuencia para el estudio |
|---|---|---|---|
| [`chris-dworschak/acled.api`](https://github.com/chris-dworschak/acled.api) | `DESCRIPTION` (1.520 B) | **CC BY-NC 4.0** | 🔴 **NO COMERCIAL** — no entra en entregable de cliente |
| [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | `package.json` (843 B) | **PolyForm-Noncommercial-1.0.0** | 🔴 **NO COMERCIAL** |
| [`cotletdev/omio-api-mcp-server`](https://github.com/cotletdev/omio-api-mcp-server) | `pyproject.toml` (1.157 B) | **Elastic-2.0** | ⚠️ *source-available*, **no open source**: prohíbe ofrecerlo como servicio gestionado |
| [`ivannikolovbg/repull-channel-manager`](https://github.com/ivannikolovbg/repull-channel-manager) | `package.json` (1.379 B) | **`SEE LICENSE.md`** | 🔴 **PUNTERO, no concesión** (`Patrón 425`) |

🔑 **`NOASSERTION` no significa «permisivo por averiguar»: significa «sin averiguar», y al averiguar
aparece lo que un estudio no puede facturar.**

## 2027-01-01 — pasada 179: 🥇🥇🥇 **`grep -i` no sabe bajar una vocal acentuada MAYÚSCULA, y por eso `SIN CONCESIÓN` —259 apariciones— ha sido INVISIBLE para todos los recuentos de esta KB**

> **Serie de ruido #360.** Sobre sellado en `ad16f64` **antes** de la primera `WebSearch`.
> **Hallazgo no sellado, salido de un control que contradijo a otro control.**

**La causa, medida y reproducible.** En este entorno **`LANG` está VACÍA**, así que `grep` corre en
**locale `C`**, donde `-i` **no puede plegar caracteres multibyte**. Consecuencia exacta:

```
LC_ALL=C        grep -rohi 'sin concesión'  →  338
LC_ALL=C.UTF-8  grep -rohi 'sin concesión'  →  597
Python  re.findall(..., re.I)               →  597
```

**Las formas que realmente hay en los ocho ficheros:** `sin concesión` **294** · **`SIN CONCESIÓN`
259** · `Sin concesión` 27 · `SIN concesión` 17 · `SIN CONCESION` 2 · `sin concesion` 1.
🔴 **Las 259 de `SIN CONCESIÓN` son exactamente las que `-i` no ve**, porque plegar `Ó`→`ó` es
justo lo que el locale `C` no hace. **El término central de ausencia de licencia de esta KB se ha
medido un 43,4 % por debajo.**

🔑 **Y el sesgo tiene la forma de un acierto:** esta KB escribe el énfasis **en MAYÚSCULAS**, así que
el sesgo **crece con la importancia de la celda**. No es ruido uniforme: **se come preferentemente lo
subrayado.**

**Alcance medido sobre otros términos:** `única` **1.071 → 1.176** (+105) · `región` **2.803 →
2.934** (+131) · `licencia pública` 15 → 15 (**+0**, porque no lleva acento). ⇒ **sólo sufren los
términos con vocal acentuada**, y sólo en sus formas en caja alta.

⇒ `Patrón 427` + `Receta P179-1`. **Regla: en este repositorio, ningún recuento en español se
publica con `grep -i` sin `LC_ALL=C.UTF-8` delante, y un recuento ya publicado no se cita sin
re-medirlo.**

### Lo primero que corrige, y es del propio encargo de hoy

La nominación 1 pedía auditar *«las **76** apariciones restantes de «la única región donde»»*, cifra
que la 178 publicó como **77**. Re-medido:

| Instrumento | `intel/market.md` | 8 ficheros |
|---|---|---|
| `grep -oic` de la 178, locale `C` (lo que se publicó) | 68 | **76** |
| mismo `grep`, `LC_ALL=C.UTF-8` | 70 | **83** |
| **familia completa `la única región <prep>`**, Python | **177** | **204** |

🔴 **Tres errores encadenados, y el tercero es el caro:** (1) la 178 publicó **77/69** donde su propio
instrumento da **76/68**; (2) el locale escondía **7** más; (3) **`donde` es sólo el 44 % del
constructo** — la familia real añade `con` (56), `del` (22), `que` (18), `de` (8), `cuyo/cuya/cuyas`
(7) y **2 que cruzan un salto de línea y que NINGÚN `grep` por líneas puede ver**.
**La población a auditar no era 76: es 204.** ⇒ `Patrón 428`.


## 2027-01-01 — pasada 178: 🥇🥇🥇 **`YEAR: 2023` / `COPYRIGHT HOLDER: Ipea` no es un residuo ni un fichero roto: es la MITAD de una concesión en dos piezas que CRAN exige, y la otra mitad lleva tres pasadas a un `curl` de distancia**

> **Serie de ruido #352.** `178-P3` **ACIERTO**, con una cláusula **vacía** que se declara:
> de las dos que la cota pedía, la primera (*«las 3 filas nombran el destino canónico»*) **ya era
> cierta antes de empezar**. El valor está entero en la segunda.

**Qué se midió.** Los dos `NOASSERTION` que la 177 dejó *«sin clasificar, no sin licencia»* se
sondearon con **22 grafías × 2 ramas** (la lección de `89-D9`: cuatro grafías no son evidencia de
ausencia). Resultado, con grafía y bytes como pedía la cota:

| Repo | Grafía | Rama | Bytes | Primera línea | Veredicto |
|---|---|---|---|---|---|
| `LetsFG/LetsFG` | `LICENSE` | `main` **y** `master` | **2.173** | `MIT License` | **MIT** — tercera confirmación independiente |
| `ipea/gtfstools` | `LICENSE` | `main` **y** `master` | **34** | `YEAR: 2023` | 🔴 **NO es una concesión** |
| `ipea/gtfstools` | **`DESCRIPTION`** | `main` | **2.016** | `License: MIT + file LICENSE` | 🥇 **MIT** |

🔑 **El fichero de 34 bytes es el fichero de PARÁMETROS de la plantilla**, y su contenido íntegro son
dos líneas: `YEAR: 2023` y `COPYRIGHT HOLDER: Ipea`. **No contiene grant alguno, y por eso la API
responde `NOASSERTION`: no hay nada que reconocer.** La concesión vive en `DESCRIPTION`, porque
**CRAN exige exactamente esta forma de dos piezas** cuando un paquete declara `MIT + file LICENSE`.

🥇🥇🥇 **Y esto corrige, no confirma, el titular 2 del pase 89 de `retail`.** Aquella pasada midió
**14 ficheros de parámetros** (`YEAR:` / `COPYRIGHT HOLDER:`) en su residuo `UNKNOWN` y concluyó que
**«ningún clasificador puede clasificar un fichero de parámetros, porque no contiene grant»** —
*cierto*— y de ahí que el residuo fuera **un problema de PERTENENCIA AL CORPUS**. **Medido aquí: esa
segunda mitad es falsa para los paquetes de R.** El fichero de parámetros no es un intruso en el
corpus: **es media concesión, y la otra media está en un fichero con otro nombre.**
⇒ **El residuo era RECUPERABLE y el canal existía.** ⇒ `Patrón 421`.

🔴 **Cuarto canal de declaración de esta KB**, tras (1) el fichero de concesión, (2) el campo de la
API y (3) la insignia del README: **(4) el manifiesto del ecosistema** — `DESCRIPTION` en R, y por el
mismo argumento `pyproject.toml`, `package.json`, `composer.json`, `Cargo.toml`. **Ninguno se está
leyendo.** Sobre un censo de **2.173 repositorios**, eso no es un caso aislado: es **una clase**.

⚠️ **La cláusula vacía, dicha sin adornos.** La nominación 3 daba por hecho que los dos repos estaban
*«sin fila hasta leerlos»*. **Falso para `LetsFG/LetsFG`**, que tiene fila en `agents/top.md:38`,
`:5235`, `:6023` y `:9303` — y cuya concesión **ya se había leído del fichero en una pasada anterior**
(2.173 B, `529dd5bf343f`). Las **tres líneas** que la nominación mandaba arreglar
(`agents/trending.md:429`, `repos/foundations.md:11133`, `compose/patterns.md:15348`) **ni siquiera
son las líneas correctas**: `:429` es prosa sobre los controles de la 167. Y las líneas que **sí**
citan los nombres muertos **ya nombraban el destino vivo**, todas. 🔑 **Segunda vez consecutiva que
una nominación de esta KB presume un defecto de citación que no existe** (la 177 lo midió con las
«12 citas de 2.179»: *«cero requieren corrección»*). ⇒ **regla para la 179: antes de nominar un
arreglo de filas, `grep` el catálogo.**

## 2027-01-01 — pasada 177: 🥇🥇🥇 **El filtro de forma no sólo sobraba pares: PERDÍA pares reales. Tres renombres vivos —uno de ellos con 2.363★— estaban descartados, y `meta-pytorch/torchrec` lo había publicado ya otra industria de la flota**

> **Serie de ruido #344.** `177-P6` **REFUTADA**: la cota sellada pedía **≤ 17** supervivientes de
> los 121 candidatos crudos y salieron **20**. **La refutación es el valor de la pasada.**

**Qué se selló y por qué falla.** La nominación 3 describía el problema en una sola dirección:
*«`pares_auditables.tsv` ofrece 29 pares y sólo 17 lo son»* — es decir, **exceso**. Sellé `≤ 17`
dando por hecho que reconstruir el filtro sólo podía **quitar** pares. **Es falso, y es la lección:**

> 🔑 **Un filtro reconstruido sobre OTRO criterio no es un subconjunto del anterior.** Forma y
> existencia no están ordenadas: cambiar de criterio mueve la frontera **en los dos sentidos**.
> ⇒ `Patrón 418`.

**El barrido, sobre los 121 crudos, con `git ls-remote` en los DOS extremos** (canal independiente
del índice de búsqueda y de su límite de tasa):

| Lectura | Cuántos |
|---|---|
| `NINGUNO_EXISTE` | **61** |
| `NO_ES_PAR` (la derecha no existe) | **40** |
| **`PAR_REAL_repo-repo`** (los dos extremos existen) | **20** |

**20 de 121 sobreviven (16,5 %).** Frente al filtro de forma: **12 falsos positivos** (confirmados
por la 176 como `0 de 12` pares reales) **y 3 FALSOS NEGATIVOS**, que son el hallazgo:

| Par perdido por la forma | Izq. `ls-remote` | Izq. índice | Der. canónica | ★ der. | Licencia der. |
|---|---|---|---|---|---|
| `Boosted-Chat/LFG` → **`LetsFG/LetsFG`** | EXISTE | **422** | `LetsFG/LetsFG` | **2.363** | `NOASSERTION` |
| `ipeaGIT/gtfstools` → **`ipea/gtfstools`** | EXISTE | **422** | `ipea/gtfstools` | 58 | `NOASSERTION` |
| `pytorch/torchrec` → **`meta-pytorch/torchrec`** | EXISTE | **422** | `meta-pytorch/torchrec` | **2.639** | **BSD-3-Clause** |

🔑 **Los tres dan la MISMA firma de renombre que esta KB ya tenía probada** —`ls-remote` vivo a la
izquierda + `Validation Failed` en el índice, destino indexado y vivo a la derecha— la misma que
`retail` p89 escribió como *«`raw` 200 + `search` 422»* y que la 176 registró en
`repos/foundations.md`. **No hacía falta un canal nuevo: hacía falta no filtrar por forma antes
de preguntar.**

🔴 **Y el tercero es el que debería doler.** `pytorch/torchrec → meta-pytorch/torchrec` **lo
publicó `retail` en su pasada 89** y está escrito en `compose/patterns.md:15348` **de este mismo
repositorio**. El extractor de travel lo tenía entre los 121 crudos **y la forma lo tiró**. Es
`173` en otra forma: *la respuesta ya estaba en la KB*.

📌 **Lo que NO se establece:** que los tres sean renombres **por el canal del hash**. La 175 midió
que el hash del cuerpo **niega** un renombre pero no lo **confirma**. Aquí se establece
**existencia de los dos extremos** y **la firma de índice**; la clase «renombre» queda apoyada en
la firma, no en bytes. Se dice para que no se lea como más de lo que es.

## 2027-01-01 — pasada 176: 🥇🥇🥇 **«Suggested LICENSE: MIT (change as desired)» — el único candidato nuevo de 21 lleva la palabra MIT en el README y no concede nada; y 5 de los 20 ya censados habrían parecido nuevos por la CAJA de sus letras**

> **Serie de ruido #336.** `176-P6` **ACIERTO** (0 publicables de 21, **quinta** saturación
> consecutiva del canal global).

**Las 4 consultas globales obligadas dieron 21 candidatos únicos; 20 ya estaban en el censo.**
El 21.º, `hiborn4/travel-agent`, existe (`ls-remote` → `8071ad0b…`) y **no tiene concesión en
15 grafías × 2 ramas**. Su README dice *«Suggested `LICENSE`: MIT (change as desired)»* —
**una instrucción de plantilla para quien clone, no una concesión**. Cualquier raspador que
busque la palabra `MIT` en el README lo habría publicado como MIT.

🔑 **El hallazgo de método de esta pasada está en el DENOMINADOR, no en el candidato.** La
comparación contra el censo se hizo en minúsculas a propósito. Sensible a la caja, **5 de los
20 habrían parecido nuevos**:

| Escrito así en esta KB | …y también así | Mismo repositorio |
|---|---|---|
| `BirajCoder/travel-guide-ai` | `birajcoder/travel-guide-ai` | sí |
| `BusraRafa/AI-Travel-Planner` | `busrarafa/ai-travel-planner` | sí |
| `LohiyaH/TripWhisperer` | `lohiyah/tripwhisperer` | sí |
| `TuniuCorp/AIGC-Agents` | `tuniucorp/aigc-agents` | sí |
| `VirajMishra1/wander-agent` | `virajmishra1/wander-agent` | sí |
| `Gribadan/RentTools` | `gribadan/renttools` | sí (y además es NOMBRE VIEJO de `RentTools.io`) |

**GitHub resuelve los slugs sin distinguir caja: son 6 repositorios contados dos veces.** El
censo que esta KB cita como **«~2.179 slugs»** son **2.173 repositorios distintos**. ⇒ `176-D7`.

📌 **Agentes y skills de esta pasada: cero filas nuevas**, y el descarte va publicado con su
medida, no omitido.


## 2027-01-01 — pasada 175: 🥇🥇🥇 **Cuarta saturación consecutiva del canal global: 17 candidatos de las 8 consultas obligadas, 16 ya en el censo, y el único nuevo no declara licencia en NINGUNO de los tres canales**

> **Serie de ruido #328.** Las cuatro consultas globales y las cuatro regionales que manda la rutina
> se corrieron **enteras**, con el año calculado (`2027`) y no fijado a mano. **Resultado escrito
> aunque sea cero, porque un hueco informado es información y el silencio es indistinguible de la
> cobertura.**
>
> **El recuento, con denominador:** **17 candidatos únicos** con forma `github.com/owner/repo`
> salieron de las 8 consultas. **16 ya estaban en el censo de esta KB** (`grep -ril` sobre los 8
> ficheros de contenido; entre ellos `1216-dev/TravelAI` en 5 ficheros, `pydevcasts/travelai` en 7,
> `zero-to-mastery/travel-guide` en 7, `krayin/laravel-crm` y `hcengineering/platform` en 8 cada
> uno). **Uno era nuevo: [`ts0047/roamie`](https://github.com/ts0047/roamie).**
>
> 🔴 **Y `roamie` es un DESCARTE, no una fila.** Medido hoy, rama resuelta con `ls-remote --symref`
> (`main`):
>
> | canal | resultado |
> |---|---|
> | Fichero de concesión, **7 grafías** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING`, `license`, `LICENSE-MIT`) | **404 las siete** |
> | Declaración en el `README` (4.º canal, el que `retail` 89 descubrió) | **nada**: `grep -inE 'licen[cs]\|MIT\|Apache\|GPL\|BSD\|propriet'` sobre 2.830 B devuelve **0 líneas** |
> | Campo `license` de la API (afirmación de tercero) | `null` |
> | Estrellas / último empuje / creación | **0★** / **2026-06-27** (6 meses) / 2025-12-20 |
>
> ⇒ **No declara nada en ningún canal.** Por la regla que la 174 dejó escrita —*«sin licencia» no es
> una fila, es un descarte*— **no entra en esta tabla**, y se escribe aquí para que la próxima pasada
> no vuelva a gastar las mismas ocho consultas en él.
>
> 🔑 **Lo que esto mide no es que no haya repos: es que el canal está agotado.** Cuarta medición
> consecutiva del canal **global** (172: 0 de 20 · 173: 0 de 18 · 174: 0 de 16 · **175: 0 de 17**) y
> **vigesimoprimera** del **regional**. `175-P6` **ACIERTO**, y es el único ACIERTO de esta pasada
> que no costó trabajo: la saturación ya estaba medida y sólo había que no fingir lo contrario.

## 2027-01-01 — pasada 174: 🥇🥇🥇 **Tercera saturación consecutiva del canal global, y el único candidato nuevo de 16 no tiene concesión en 5 grafías × 2 ramas: «sin licencia» no es una fila, es un descarte**

> **Serie de ruido #320.** Las cuatro consultas globales y las cuatro regionales que manda la rutina
> se corrieron enteras. **16 candidatos cosechados, 15 ya en el censo, 1 nuevo — y el nuevo es
> inusable.** `174-P6` **ACIERTO**.

| Medida | Valor |
|---|---|
| Candidatos cosechados de las 8 consultas | **16** |
| Ya en el censo (`grep -ril` sobre todos los `*.md`) | **15 de 16 (93,8 %)** |
| Nuevos de verdad | **1** — `pakagronglb/ai-travel-agent` |
| …★ / `pushed_at` (`search/repositories`) | **1★** / **2025-03-11** ⇒ **≈ 21,7 meses parado** |
| …campo `license` de la API | **`null`** |
| …fichero de concesión, **5 grafías × 2 ramas** (`LICENSE`, `LICENSE.md`, `LICENCE`, `LICENSE.txt`, `COPYING` × `main`, `master`) | **ninguno devuelve 200** |
| Filas nuevas publicadas | **0** |

🔑 **El descarte se escribe porque el descarte es el dato.** Un repositorio de 1★, parado 21,7 meses y
**sin una sola concesión legible**, no entra en `agents/top.md` por mucho que una consulta obligada lo
devuelva. **Rellenar con una fila sin licencia verificada es peor que no tener fila**: la fila se
copia a una propuesta y la concesión nunca estuvo.

🔴 **Y el canal regional ni siquiera produjo candidatos de código:** las cuatro consultas regionales
devolvieron **prensa, consultoría y encuesta de proveedor, cero repositorios** — coherente con la
saturación declarada desde la 168. **Eso se publica como hueco informado, no como silencio.**

📌 **Lo que esta pasada NO hizo, y se dice:** no re-sondeó grafías de concesión sobre el censo viejo
(agotado en la 170) ni re-nominó el canal regional. La nominación 6 de la 173 lo prohibía y se
respetó.


## 2027-01-01 — pasada 173: 🥇🥇🥇 **El «hueco regulatorio de North America» nunca fue del territorio ni de la granularidad de la consulta: la respuesta ya estaba en `intel/market.md`, y tres pasadas declararon el hueco sin hacer `grep` a su propio fichero**

> **Serie de ruido #312.** `173-P1` sellaba la nominación 5: *ACIERTO si consultas nacionales por
> EE. UU., Canadá y México devuelven ≥ 1 instrumento nombrado y fechado aplicable al viaje.*
> **Medido: ACIERTO.** Pero el valor no está en el acierto, está en **dónde aparecieron los
> instrumentos**: ya estaban publicados en esta KB, con más detalle del que devolvió la búsqueda.

**Lo que devolvió la consulta nacional** (y que la consulta *regional* llevaba tres pasadas sin
devolver): **NY General Business Law § 349-a — *Algorithmic Pricing Disclosure Act***, en vigor,
y la **regla de la FTC sobre reseñas falsas**, que alcanza a reseñas generadas por IA en sitios
de reserva y hoteles.

**Dónde ya estaban, antes de esta pasada:**

| Hallazgo «nuevo» | Ya publicado en | Qué dice allí |
|---|---|---|
| NY GBL § 349-a | **`intel/market.md:1561`** | Norma, **en vigor 2025-11-10**, la frase exacta exigida en pantalla, sanción **hasta USD 1.000 por violación**, exentos, estado del litigio (apelación argumentada 2026-10-19 en el 2.º Circuito) y la ley siguiente (*One Fair Price Act*, S.8623B/A.9349B) |
| Canadá sin estatuto federal, **Ley 25 de Quebec** alcanza | **`intel/market.md:1291`** | Literal, y además **cinco leyes estatales de AI** vinculantes a agosto-2026, la de modelos frontera de California y **TRAIGA** en Texas |
| México sin ley general de AI | **`intel/market.md:1294`** | *«no tiene ley general de AI; hay proyectos en trámite»* |

🔑 **El hueco no era del mundo. Era de la memoria.** La consulta regional devolvió «nada» tres
pasadas seguidas y cada una lo registró como un vacío **externo**, mientras el fichero al que
esas mismas pasadas estaban apilando la sección contenía la respuesta. `intel/market.md` tiene
**34.587 líneas**: nadie la recuerda, y por eso hay que consultarla, no recordarla.
📌 **El contrato ya lo exigía:** `AGENTS.md` M1 dice *«Cite or disclaim… If the fact is not in the
KB, say "not in KB"»*. **Declarar un hueco es una afirmación sobre la KB, y requiere la misma
cita que cualquier otra.** ⇒ `Receta P173-1`.

### 🔴 Un instrumento FANTASMA que casi entra, y el control que lo paró

La consulta por EE. UU. devolvió, en contenido de marketing, una supuesta regla del **DOT
«Algorithmic Accountability in Air Travel», finalizada en enero de 2026 con plazos de
cumplimiento a finales de 2026**. Es **nombrada, fechada y específica de travel** — exactamente
la forma de lo que esta pasada estaba buscando. **No existe en ninguna fuente primaria
localizable.** Verificado: `grep -rni "Algorithmic Accountability"` sobre esta KB devuelve **0**
⇒ **el fantasma no ha contaminado el corpus**. Y la disciplina que lo para ya está escrita en
`intel/market.md:1295`, donde el *«AI AGENT Act»* del senador Warner está registrado como
**borrador de discusión, no ley**, precisamente porque un ciclo anterior lo arrastró sin poder
verificarlo. **La disciplina existe para los instrumentos; faltaba para los huecos.**

### Segundo control negativo que pasó: AIDA

`grep -rn "AIDA"` sobre esta KB ⇒ **0 citas**. AIDA (Canadá) **murió en el Order Paper con la
prórroga del Parlamento el 2025-01-06** y nunca estuvo en vigor ni parcialmente. Una KB que la
citara como regulación futura estaría arrastrando un cadáver legislativo de dos años.
**Esta no la cita. Se registra el control porque un negativo sólo es control si algo positivo
pasa a su lado** (lección de `89-D2`), y el positivo de esta pasada es § 349-a, encontrado.


## 2027-01-01 — pasada 172: 🥇🥇🥇 **Un `comm` sensible a mayúsculas sobre un censo en minúsculas invirtió un veredicto: `72,7 %` publicado donde la cifra es `95,5 %`**

> **Serie de ruido #304.** Tercer artefacto de canal de esta pasada, y el tercero que estuvo a punto
> de publicarse como dato. El censo `p171-descubre/censo_total.txt` está **100 % en minúsculas**
> (`0` de `2.157` líneas con mayúscula, medido). La lista de candidatos salía de los resultados de
> búsqueda **con su capitalización original**. `comm -12` compara bytes ⇒ `Azure-Samples/...` y
> `azure-samples/...` contaron como slugs distintos.
> 🔴 **Consecuencia: `172-P6` se leyó primero como REFUTADA (16/22 = 72,7 %) cuando el valor real es
> ACIERTO (21/22 = 95,5 %)**, y reproduce exactamente el 95 % que midió la 171.
> 🔑 **La lección ya estaba comprada en esta KB:** la 170 estableció el barrido **insensible a
> mayúsculas** para la serie de ruido. **Se compró la lección para un fichero y no se aplicó al de
> al lado.** Cuarta vez esta pasada que el canal correcto estaba documentado aquí y no se usó.

### Los tres repos que «descubrí» ya estaban publicados

Antes de corregir el caso, tres candidatos parecían nuevos y se verificaron a fondo. Los tres están
en la KB desde antes. **La verificación no fue inútil —devolvió metadatos frescos— pero las filas
NO son nuevas y escribirlas habría sido duplicar y rellenar:**

| Slug | Concesión **leída del fichero** | ★ hoy | ★ en la KB | `pushed_at` hoy | Estado |
|---|---|---|---|---|---|
| [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents) | **MIT** (`LICENSE.md`, 1.140 B, *Copyright (c) Microsoft Corporation*) | **487** | 485 | **2026-12-31** | ya en `agents/top.md:41` |
| [`bytewiz3/TravelGPT`](https://github.com/bytewiz3/TravelGPT) | **MIT** (`LICENSE`, 1.058 B) | **706** | — | **2025-01-16** ⚠️ ~23,5 meses | ya citado |
| [`philipposk/Travel`](https://github.com/philipposk/Travel) | **MIT** (`LICENSE`, 1.085 B) | 1 | — | 2026-11-19 | ya citado |

⚠️ **`bytewiz3/TravelGPT` merece una nota: 706★ y sin push desde 2025-01-16.** Es el patrón que la
169 y la 170 ya midieron — los *roundups* de «mejores agentes de viaje open source» siguen
recomendando repositorios con muchas estrellas y años sin tocar. **La estrella es un histórico, no
un signo vital.**
## 2027-01-01 — pasada 171: 🥇🥇🥇 **Un `422` contado como «no archivado» convirtió un ACIERTO en una REFUTACIÓN: la matriz imprimió `precisión 66,7 %` sobre una predicción que vale `100 %`**

> **Serie de ruido #296.** El umbral de posición de la 170 se aplicó **sin tocar** (md5
> `83d2ec67dbbc8b9d26aade1658207fba`, idéntico al de `p170-sujeto/posicion170.sh`) sobre las
> **filas 201–400** del catálogo — una rebanada con **0 de solapamiento** con las 200 que lo
> parieron. Instrumentos en `compose/code/p171-posicion/`.

### El veredicto de `171-P1`: **ACIERTO, 3 de 3**

| Slug | `offset` del 1.er término | Largo del README | ¿Archivado de verdad? | Canal que lo resolvió |
|---|---|---|---|---|
| [`auth0-lab/mdl`](https://github.com/auth0-lab/mdl) | **9 B** | 4.831 B | ✅ **sí** (`archived: true`, 91★) | API |
| [`exxamalte/python-georss-tfs-incidents-client`](https://github.com/exxamalte/python-georss-tfs-incidents-client) | **34 B** | 4.025 B | ✅ **sí** (`archived: true`) | API |
| [`ropensci/citesdb`](https://github.com/ropensci/citesdb) | **289 B** | **356 B** | ✅ **sí** — *«This package has been archived»* + badge `repostatus: Unsupported` | **CUERPO** (la API da `422`) |

**Precisión 100 % (3/3) sobre exactamente 3 disparos. Cota: ≥ 80 % sobre ≥ 3. ACIERTO.**

### 🔴🔴 Pero el defecto de la pasada está en cómo casi se puntúa: `171-D1`

La matriz de confusión automática preguntó a la API `archived` y **leyó el `422` de `citesdb` como
`archived=false`**. Con eso imprimió:

```
VP=2  FP=1  FN=1  VN=18
precision=66.7%  recall=66.7%
```

**66,7 % está por debajo de la cota del 80 %: la predicción habría quedado REFUTADA.** Con el `422`
resuelto leyendo el cuerpo —*«This package has been archived»*, 356 B, inequívoco— la matriz real es:

```
VP=3  FP=0  FN=1  VN=17
precision=100.0%  recall=75.0%
```

🔑 **Un error de la fuente no es una respuesta de la fuente.** Es el inverso exacto de `89-D8` de
`retail` (que contó sus errores de API como **éxitos**); aquí se contaron como **negativos**, y el
daño es peor, porque **un negativo falso no se parece a un fallo: se parece a un dato.** ⇒ `Receta P171-3`.

### 🔴 Dos límites del umbral, medidos y no escondidos

1. **Es VACUO por debajo de 400 B.** El README de `ropensci/citesdb` mide **356 B en total**: una
   ventana de 400 B **cubre el documento entero**. El término está al **81,2 %** del texto y aun así
   «dispara por posición». **Acertó, y no por la razón que el umbral afirma.** ⇒ el umbral debe ser
   `min(400 B, k % del documento)`, o los documentos más cortos que la ventana deben reportarse aparte.
2. **Se le escapa un archivado real.** [`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass)
   — `archived: true`, 51★, **6 términos de salud**, `offset` **809 B**. Recall 75 %.

### 🥇 Y un renombre probado más fuerte que en la 170: HEAD idéntico

La 170 probó un renombre con *«dos READMEs byte a byte idénticos»*. **Dos READMEs idénticos no
distinguen un renombre de un fork ni de una plantilla.** Esta pasada encontró el par y lo cerró con
una prueba mejor:

| Slug | `ls-remote HEAD` | md5 del README | API `search` |
|---|---|---|---|
| [`craveup-oss/openregulars`](https://github.com/craveup-oss/openregulars) | `b0ef366f3666f9be…` | `fece3a461d9ff7a5…` | **200**, 7★ |
| [`craveup-oss/opensource-loyalty`](https://github.com/craveup-oss/opensource-loyalty) | **`b0ef366f3666f9be…`** | **`fece3a461d9ff7a5…`** | **`422`** |

**HEAD idéntico ⇒ es el MISMO repositorio bajo dos nombres** (el README se titula «OpenRegulars» en
ambos). 🔑 **Pero `citesdb` también da `422` y NO es un renombre: mismo slug, existe, `raw` 200,
`ls-remote` responde.** ⇒ **el `422` tiene al menos DOS causas, y la regla de la 170 («`422` =
renombre») es medio cierta.** ⇒ `171-G3`.

---

## 2027-01-01 — pasada 170: 🥇🥇🥇 **La regla de «≥ 3 coincidencias» que pedía la nominación 5 está EXACTAMENTE AL REVÉS: el único verdadero positivo del corpus tiene UNA, y los once falsos tienen de 3 a 142**

> **Serie de ruido #288.** `169-G3` dejó dicho que una precisión *«1 de 1»* no es una estimación y
> nominó ampliar el denominador a 200 filas exigiendo **≥ 3 coincidencias de vocabulario**. Esta
> pasada lo corrió tal como estaba sellado. **El denominador llegó — y destruyó el canal.**

**Medido:** 200 filas de cabecera, **181 con README legible** en `main` o `master` (19 sin README en
ninguna de las dos). Vocabulario de salud de 17 términos con `\b` obligatorio y normalización
`tr '\n' ' '` antes de buscar nada. **11 repositorios disparan con ≥ 3 coincidencias.**

**Precisión: 0 de 11.** Los once tienen el término, y en los once **el sujeto no es el proyecto**:

| Repositorio | n | De qué habla realmente el término |
|---|---|---|
| [`phax/phive-rules`](https://github.com/phax/phive-rules) | **142** | **versiones de reglas** de facturación que se van deprecando; el README es su changelog |
| [`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs) | 10 | el **CSV heredado**, y `deprecated` como **valor de estado de un feed** |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | 7 | datos **read-only** por diseño, y **versiones pasadas** de la especificación |
| [`OvertureMaps/schema`](https://github.com/OvertureMaps/schema) | 6 | el **directorio `schema/`** y el esquema YAML viejo (push **2027-01-01**, vivísimo) |
| [`MobilityData/awesome-transit`](https://github.com/MobilityData/awesome-transit) | 6 | **proyectos de terceros listados**, no el listado |
| [`CPLX/flighty-mcp-server`](https://github.com/CPLX/flighty-mcp-server) | 4 | **`## Read-Only Mode`**, una característica del servidor |
| [`arrobalytics/django-ledger`](https://github.com/arrobalytics/django-ledger) | 4 | un **flag de settings** para comportamiento heredado |
| [`google/schema-dts`](https://github.com/google/schema-dts) | 3 | la **bandera de CLI** `--deprecated`/`--nodeprecated` |
| [`google/or-tools`](https://github.com/google/or-tools) | 3 | el **build con Make**, deprecado a favor de CMake |
| [`HemmaBo-se/hemmabo-mcp-server`](https://github.com/HemmaBo-se/hemmabo-mcp-server) | 3 | una **columna de tabla** que marca qué herramientas son de sólo lectura |
| [`OpenSidewalks/OpenSidewalks-Schema`](https://github.com/OpenSidewalks/OpenSidewalks-Schema) | 3 | 🥇 **EDIFICIOS ABANDONADOS** — un **valor de enumeración** del esquema (*«buildings that are abandoned and used nowadays for a different purpose»*) |

🔑 **`OpenSidewalks-Schema` es la familia de `169-P4` mudada de canal.** Allí el envenenamiento era de
**subcadena** (`transition` contiene `transit`); aquí es **semántico y perfectamente gramatical**: el
README dice *abandoned* de un edificio. **Cinco pasadas de ensanchar el vocabulario no podían ver esto,
porque el término está bien escrito y bien usado.**

### 🥇🥇🥇 El hallazgo que invierte la nominación: **la discriminante es la POSICIÓN, no el RECUENTO**

El *fixture* obligatorio, [`ilyankou/passport-index-dataset`](https://github.com/ilyankou/passport-index-dataset),
dispara con **n = 1**. La cota sellada exigía **≥ 3** ⇒ **la regla de la nominación FILTRA AL ÚNICO
VERDADERO POSITIVO QUE EL CORPUS TIENE.** Medido el desplazamiento del primer término sobre el README
normalizado:

| Clase | n | Offset del 1.er término | % del README |
|---|---|---|---|
| ✅ **VERDADERO** `ilyankou/passport-index-dataset` | **1** | **byte 150** | **3,9 %** |
| 🔴 Falso más cercano (`OvertureMaps/schema`) | 6 | byte **915** | 12,5 % |
| 🔴 Falso más lejano (`OpenSidewalks-Schema`) | 3 | byte 57.153 | 82,0 % |

**Los once falsos positivos tienen su primer término en el byte 915 o más allá; el verdadero, en el
150.** Un umbral absoluto de **«el primer término de salud dentro de los primeros ~400 B»** separa
**1 de 1 de 11 de 11, sin un solo error, en este corpus.**

🔑 **Y el mecanismo explica por qué el recuento va al revés:** un proyecto realmente archivado lo dice
**una vez, arriba, en la cabecera**. Un README que **documenta** deprecación —un changelog, una
enumeración, una lista de flags— lo dice **muchas veces, abajo**. ⇒ **El recuento está
ANTI-correlacionado con la verdad, y exigir más coincidencias selecciona activamente falsos positivos.**
⇒ `Receta P170-1`. **Es el mismo principio de cabecera-primero que `169-P1` estableció para las
CONCESIONES, trasladado a la SALUD — y esta vez sí es suficiente, no sólo necesario.**

### Lo que sostiene el canal no es el vocabulario: es la REGLA DE SUJETO

Sumando los tres instrumentos de esta pasada, la regla de sujeto de la `Receta P168-4` recibió
**18 disparos y rechazó los 18 correctamente**: **11** aquí, **6** en el barrido de `archived` contra
README (`170-P4`) y **1** en la cabecera de `opentripplanner/otp-ui` (*«otp-ui use in otp-rr is a
WIP / TBD»* — el sujeto es **la integración**, no el proyecto). 🟢 **`169-G3` queda CERRADO: el
denominador existe y es 18.** 🔴 **Pero la lectura es incómoda: el canal de vocabulario aporta 0 de 18
y la regla de sujeto aporta 18 de 18. El «canal» es la regla; el vocabulario sólo genera candidatos.**


## 2027-01-01 — pasada 169: 🥇🥇🥇 **El inglés está MÁS envenenado que el español: `transit` devuelve transiciones de UI en 73 de 100, peor que `voyage` (65 %) y `turismo` (52 %)**

> **Serie de ruido #280.** La 167 midió el envenenamiento de es/fr, la 168 lo corrigió con términos de
> dos palabras, y **las dos dieron el inglés por limpio sin medirlo**. Medido esta pasada con el mismo
> método (`Receta P168-3`): **3 de los 6 términos ingleses de una palabra del barrido global superan el
> 20 % de contaminación.**

| Término (1 palabra) | n | Contaminados | Tasa | Homónimo DECLARADO | Reemplazo de 2 palabras | Tasa nueva |
|---|---|---|---|---|---|---|
| `transit` | 100 | 73 | **73,0 %** | `transition` / `transitions` — animaciones de UI (`react-transition-group`, 10.206★) | `transit feed` | **0,0 %** |
| `airline` | 100 | 39 | **39,0 %** | *statusline* de Vim (`vim-airline`, 17.952★) **+** videojuego de gestión | `airline booking` | **0,0 %** |
| `travel` | 100 | 21 | **21,0 %** | *time-travel debugging* (`redpanda-data/console`, 4.362★) | `travel planner` | **0,0 %** |
| `trip` | 100 | 16 | 16,0 % | `triplet loss` de ML (`siamese-triplet`, 3.172★) | — (limpio) | — |
| `booking` | 100 | 12 | 12,0 % | agenda de citas médicas / peluquería | — (limpio) | — |
| `hospitality` | 100 | n/d | **n/d** | **ninguno declarable**: los co-términos son `hotel`, `restaurant`, `pos`, `oracle` — todos del vertical | — | — |

🔑 **`transit` es el peor término de todo el vocabulario de esta KB, en cualquier idioma.** Y el motivo
es **de subcadena, no de sentido**: `transition` CONTIENE `transit`, así que el buscador lo devuelve por
construcción. **Es la familia de `eol` → `Seoul` (`168-D5`), pero en el canal de CONSULTA en vez de en
el del *matcher*** — y por eso cinco pasadas de arreglar el *matcher* no la tocaron.

🟢 **`hospitality` es el primer término de una palabra que esta KB mide y no puede ensuciar: no hay otro
dominio que declarar.** Un término limpio medido vale tanto como uno sucio: dice dónde SÍ buscar.

**Los seis reemplazos de dos palabras bajan a 0,0–1,0 %** (`public transit` 1,0 · `transit feed` 0,0 ·
`airline booking` 0,0 · `airline reservation` 1,0 · `travel itinerary` 1,0 · `travel planner` 0,0).
⇒ **La `Receta P168-3` generaliza: no era un arreglo del español, era un arreglo de los términos de una
palabra.** Y a diferencia de la 168 —donde limpiar los términos regionales dio **cero** repositorios
nuevos— **aquí el re-barrido SÍ produjo altas: 7 repositorios del dominio, fuera del censo, con
concesión leída.** El canal global con términos limpios **no está saturado**.


## 2027-01-01 — pasada 168: 🥇🥇🥇 **Los términos limpios funcionan y el canal regional sigue vacío: 0,0 % de contaminación en 10 términos es/pt/fr y CERO agentes nuevos sobre el piso de salud**

> **Serie de ruido #272.** La 167 descubrió que las consultas regionales estaban **envenenadas** y
> dejó abierta la mitad que importaba: **¿hay términos limpios, y qué devuelven?** Medido.

**Los términos limpios existen, y son fáciles de encontrar.** Contra los dos controles de la 167
—reproducidos y **peores** a n = 100— diez términos candidatos salen a **0,0 %**:

| Término | Idioma | n | Homónimo declarado | Contaminación |
|---|---|---|---|---|
| `turismo` | es *(control 167)* | 100 | `gran` → **Gran Turismo** | 🔴 **52,0 %** |
| `voyage` | fr *(control 167)* | 100 | `voyager` | 🔴 **65,0 %** |
| `hotelaria`, `passagens aereas`, `roteiro de viagem` | pt | 100 c/u | ninguno hallado | 🟢 **0,0 %** |
| `agencia de viajes`, `reserva de hotel` | es | 100 c/u | ninguno hallado | 🟢 **0,0 %** |
| `pasajes aereos` | es | 38 | ninguno hallado | 🟢 **0,0 %** |
| `compagnie aerienne`, `agence de voyage`, `billet avion`, `reservation hotel` | fr | 100 c/u | ninguno hallado | 🟢 **0,0 %** |

**Cota `168-P4` cumplida** (≥ 2 términos por idioma con < 20 %): **3 es · 3 pt · 4 fr**.

🔑 **Y el hallazgo fino: una segunda palabra desenvenena la primera.** `voyage` a secas devuelve
`voyager` en **65 de 100** repositorios; **`agence de voyage` lo devuelve en 0 de 100.** El problema
nunca fue el idioma: era la **ambigüedad de un término de una sola palabra**. Las consultas
regionales obligatorias son todas de una palabra por región, y ése es el defecto de diseño.

🔴 **PERO — y esto corrige la esperanza que levantó la 167 — re-barrer con los términos limpios
produjo CERO agentes nuevos.** Los únicos dos resultados con piso de salud
(`Qloapps/QloApps` 14.751★ y `tourmind-com/Tourmind-Booking-Skills` 2.461★) **ya estaban en el
censo**. El canal regional estaba **envenenado Y saturado**; arreglar lo primero no arregló lo
segundo. **Las dos altas de esta pasada salieron del canal GLOBAL.**

🔴 **`168-D2` — mi propio instrumento estuvo mal DOS VECES, en direcciones opuestas, y los
controles de la 167 son lo único que lo detectó.** v1 metía el término consultado dentro del
vocabulario de dominio ⇒ «Gran Turismo» casaba `turismo` y se contaba **en dominio por
construcción**: `turismo` salió **0,0 %**. v2 retiraba el término del vocabulario ⇒ un repositorio
llamado *«Sistema de reservas de hotel»* se quedaba sin una sola palabra de evidencia:
`hotelaria` salió **93,0 % «contaminado»**. 🔑 **La contaminación de un término NO es medible sin
NOMBRAR el otro dominio.** La versión que publica esta pasada declara el homónimo (`gran`,
`voyager`) tras leer los co-términos **por número de repositorios**, no por ocurrencias de token
—contar ocurrencias daba `agencia(159)` sobre 100 resultados, que no es una tasa.

## 2027-01-01 — pasada 167: 🥇🥇🥇 **Los términos de las consultas regionales obligatorias están ENVENENADOS: `turismo` devuelve Gran Turismo (19 de 27) y `voyage` devuelve Voyager (23 de 30)**

> **Serie de ruido #262.** Agentes y skills: **CERO filas nuevas aquí** (la única de la pasada va
> en `agents/top.md`). Lo medido es **por qué** el canal regional de código lleva seis pasadas
> devolviendo nada: **el token, no la región.**

### Lo medido

Diez consultas por API (`in:name,description`, `stars:>=50`, `pushed:>=2026-01-01`), 126
candidatos únicos, **99 ausentes del censo y de la prosa**. Clasificación del ruido por canal:

| Canal | Resultados | Contaminación medida | Veredicto |
|---|---|---|---|
| **ES** (`viaje OR turismo OR itinerario`) | 27 | 🔴🔴 **19 de 27 (70,4 %) son Gran Turismo / carreras** (`GT3-revisited`, `gt7-udp`, `Gran-Turismo-6-PC`, `RyGT`, `gt7dashboard`, `GT4SaveEditor`…) | **CATÁSTROFE DE TOKEN** |
| **FR** (`voyage OR itinéraire`) | 30 | 🔴🔴 **23 de 30 (76,7 %) contienen `voyager`** y ninguno es viaje: agente de Minecraft (`voyager-crew/voyager`, 21.134★), visor GraphQL, navegación Android, cliente de Lemmy, vecino-más-cercano de Spotify, ingress de Kubernetes, 3D de Tencent | **HOMÓNIMO DE NOMBRE DE PRODUCTO** |
| **DE** (`Reise OR Reiseplanung`) | **1** | — | **Canal vacío, no contaminado** |
| **ZH** (`旅行 OR 酒店 OR 机票`) | 30 | Mixto: quant trading (`abu`, `ai_quant_trade`), pero **también dominio real** | **Único canal que rinde** |
| **JA** (`旅行 OR ホテル OR 旅程`) | 30 | `CS61A`, `vscode-cc-switch` — la mayoría fuera de plano | Pobre |
| **PT** (`viagem OR turismo OR roteiro`) | 30 | Mismo problema que ES por `turismo` | Contaminado |

🔑 **`turismo` no es un término de viaje en GitHub: es el nombre de un videojuego de coches con
25 años de repositorios.** Es exactamente la familia de `#125 G-INFO` y `#126 N-Number` del censo
de ruido de esta KB: **un nombre propio grande se come el token.**
🔴 **Consecuencia para el encargo:** las consultas regionales **obligatorias** de la rutina piden
literalmente `AI travel {región} {año}` y, en código, su traducción natural al español y al
portugués es `turismo`. **Seis pasadas de «LATAM no tiene corpus» estaban midiendo, en parte,
un choque de tokens.** La 166 ya había encontrado que había que preguntar por `in:name,description`
y no por el README; **esto es la mitad que faltaba: el QUÉ, no sólo el DÓNDE.**

### Los candidatos de *roundup* siguen siendo los mismos de siempre

Las dos consultas globales de *roundup* (`top open source AI agents travel 2027 github MIT`,
`github trending travel AI 2027`) devolvieron **los mismos nombres que la 166**: `yealexchen/flyai`,
`1216-dev/TravelAI`, `lohiyah/tripwhisperer`, `Fieldy76/Agentic-Travel-Planner`,
`busrarafa/ai-travel-planner`, `RajveerSingh-24/ai_travel_agent`, `szilrdmate/voyagio`,
`zero-to-mastery/travel-guide`, `JourniOne-ai/JourniOne-Planning-Skills`,
`virajmishra1/wander-agent`, `michaelpersonal/trip-optimizer`, `pydevcasts/travelai`.
**Los 6 comprobados están TODOS en el censo** (`pob_catalogo166.txt`). **Cero descubrimiento por
esta vía, tercera pasada consecutiva.** 🔑 **El canal de *roundup* está saturado; el de API no.**

## 2027-01-01 — pasada 166: 🥇🥇🥇 **De 14 candidatos que los *roundups* presentan como open source de viaje, 3 se anuncian MIT y no tienen concesión, y 11 ya estaban en el censo: cero filas nuevas**

> **Serie de ruido #114.** Agentes y skills: **CERO filas nuevas** — segunda pasada seguida, y se
> publica el cero. **Padding con licencia verificada sigue siendo padding.**

**Lo medido.** Catorce candidatos, existencia por `git ls-remote`, **concesión leída del FICHERO en
18 grafías × 2 ramas** y salud por `search/repositories` (`archived` + estrellas + `pushed_at`).

- 🔴 **3 de 14 se anuncian MIT y NO tienen fichero de concesión en 36 sondas:**
  [`yealexchen/flyai`](https://github.com/yealexchen/flyai) (presentado en japonés como
  *«MITライセンスで完全にオープンソース»*), [`LohiyaH/TripWhisperer`](https://github.com/LohiyaH/TripWhisperer)
  (0★) y [`1216-dev/TravelAI`](https://github.com/1216-dev/TravelAI) (0★). En los dos últimos **la
  API también dice `null`: dos canales de acuerdo en la ausencia.** **Sin concesión no hay permiso.**
- **11 de 14 ya estaban en el censo de 2.377.** El **único ausente** es
  [`serpapi/travel-planning-agent`](https://github.com/serpapi/travel-planning-agent) (**MIT**
  leída, 1.070 B) y **falla el piso de salud: 11★ y parado desde 2025-08-29.**
- **Los que sí pasan el piso ya estaban recomendados:**
  [`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills)
  (**MIT**, 1.221★, push 2026-11-25) y
  [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) (**MIT**
  en `master`, 120★). [`1sdv/TripStar`](https://github.com/1sdv/TripStar) pasa el piso (2.675★) pero
  es **GPL-2.0** — 18.092 B leídos **y la API coincide**.
- 🥇 **Dos nombres viejos más, con la firma de siempre:** `yealexchen/flyai` comparte `HEAD`
  (`214bfcc6…`) con `alibaba-flyai/flyai`, y `telivity-otaip/otaip` comparte `HEAD` (`1be0d6fe…`)
  con `TelivityAI/otaip`. **En los dos, `git`/`raw` resuelven y `search … in:full_name` devuelve
  `total_count = 0`.** 🔴 **`TelivityAI/otaip` era un DESTINO del mapa de la 164: el mapa es una
  instantánea fechada, no una tabla.**
- 🔴 **`166-P4` REFUTADA a 0.** El detector de «dos licencias contradictorias» contó **33**; tras
  leer la **cabecera** de cada tabla son **0**: las 33 salían de **comparaciones de canal**, donde
  varias celdas llevan familias distintas **a propósito**. **Y la celda que la nominación 4 de la
  165 citaba como prueba (`agents/top.md:314`, «MIT puro») está bajo la cabecera «Lo que parece»:
  es la creencia que la KB CORRIGE.** Repararla habría destruido un aviso correcto.

🔑 **Titular de método: una celda no es una afirmación; una cita no es una recomendación.**

## 2027-01-01 — pasada 165: 🥇🥇🥇 **Un renombre no es una reparación — 8 de los 27 destinos canónicos están archivados o muertos, y uno es el destino que la 164 mandaba escribir**

> **Serie de ruido #106.** Agentes y skills: **una fila nueva** (`TuniuCorp/AIGC-Agents`,
> Apache-2.0 leída, 50★, **parada 20 meses**, APAC) y **ninguna recomendable a un cliente sin
> advertencia**. El pase no lo paga la fila: lo pagan **dos cotas REFUTADAS**.
>
> **Lo medido, con control positivo y negativo antes de leer ningún veredicto:**
>
> - **`165-P5` ACIERTO a 8 de 27** (cota ≥ 3): **5 destinos ARCHIVADOS** (`IBM-Labs/cap` 2019,
>   `amadeus4dev-examples/amadeus-ruby` 2022, `ropensci-archive/citesdb` 2023,
>   `0xszilard/voyagio`, `SL-Mar/windmar-demo`) **+ 3 parados > 24 meses** (`AdamLaurie/RFIDler`
>   2024-09, `alanec0/ski-lift` 2018-09, `djay93/travelcrm-suite` 2024-06).
>   🔑 **Aplicar la nominación 1 a secas habría apuntado 8 filas a un cadáver con nombre más
>   fresco**, y ningún verificador de URL habría protestado: los 8 responden.
> - **UNA CADENA, no un par:** `anthonyrodrigues443/checkout-auditor` → `manasshete/checkout-auditor`
>   → **`anthonyrodrigues443/unticked`**, los tres sirviendo el HEAD `b823abae32db`. **El destino
>   que la 164 registró como canónico es él mismo un nombre muerto.** El final: 0★, **sin concesión
>   en 16 grafías × 2 ramas** ⇒ no importable.
> - **`165-P3` REFUTADA a 0 de 20** (cota ≥ 6 fallos): **ninguna** de las 20 recomendaciones de
>   cabecera de `agents/top.md` y `repos/foundations.md` falla el piso de salud — **todas ≥ 96★ y
>   todas con push en los últimos 4 meses**. 🔑 **Es la mejor noticia del pase y corrige el relato
>   de las últimas pasadas: el catálogo de CABECERA está sano; lo podrido es la cola histórica y
>   los nombres muertos. `Patrón 405` NO se aplica hacia atrás a las tablas de cabecera.**
> - **`165-P2` REFUTADA a 0** (cota ≥ 2): **ningún** repo de travel ausente del censo llega a
>   **≥ 50★ Y push dentro de 12 meses**. Los 6 de `164-P6` eran **artefacto de no tener piso**.
>   **El canal global también está agotado *para lo recomendable*.**
> - **Par #28: `Boosted-Chat/LFG` → `LetsFG/LetsFG`**, y lo caro es que **el nombre muerto me lo
>   sirvió HOY el buscador** ⇒ la resolución de renombre pertenece a la **INGESTA**.
> - **`LetsFG/LetsFG`** (2.362★): MIT + addendum comercial del 1 %, **2.173 B leídos**; la API
>   asierta `NOASSERTION`. **Esta KB se contradice: `top.md:316` «MIT puro» vs `top.md:38` «MIT +
>   addendum». Gana la segunda.**


## 2027-01-01 — pasada 164: 🥇🥇🥇 **617 citas de esta KB apuntan a un nombre que ya no es el canónico, y 21 de 27 repositorios están recomendados DOS VECES bajo sus dos nombres**

> **Serie de ruido #104.** Agentes y skills: **8 filas nuevas con concesión leída del fichero**, y se
> rompe la racha de seis pasadas a cero — pero **siete de las ocho son demos de 0–26 ★** y sólo una,
> `TelivityAI/otaip` (Apache-2.0, 50★, viva), es recomendable a un cliente. **La cota `164-P6` pedía
> «≥ 1 repo de travel, ausente del censo, con concesión permisiva leída» y se cumplió seis veces: la
> cota era DEMASIADO DÉBIL, porque no pedía salud ni tracción.** Es la lección de `retail` p89 otra vez:
> una cota cumplida al séxtuplo que no discrimina nada.
>
> 🥇🥇🥇 **EL HALLAZGO.** Resueltos **27 renombres** (15 de la 163 + 9 + 3 nuevos), se contó cuántas veces
> los 8 entregables citan el nombre **viejo** y cuántas el **nuevo**:
> **617 citas al nombre muerto**, y **21 de los 27 pares tienen LOS DOS nombres citados en la misma KB.**
>
> | Repositorio | Citas al nombre VIEJO | Citas al nombre NUEVO |
> |---|---|---|
> | `yealexchen/flyai` → `alibaba-flyai/flyai` | **271** | 282 |
> | `google/transit` → `MobilityData/gtfs` | **40** | 125 |
> | `webkul/hotelcommerce` → `Qloapps/QloApps` | **27** | 175 |
> | `All-Hands-AI/OpenHands` → `OpenHands/OpenHands` | 26 | 16 |
> | `eurocontrol/pybada` → `eurocontrol-bada/pybada` | 22 | 5 |
> | `danatoku/travelcrm-suite` → `djay93/travelcrm-suite` | 20 | 4 |
> | `IBM/cap` → `IBM-Labs/cap` | 16 | **0** |
> | `craveup-oss/opensource-loyalty` → `craveup-oss/openregulars` | 15 | **0** |
>
> 🔑 **`webkul/hotelcommerce` y `Qloapps/QloApps` son EL MISMO REPOSITORIO** — HEAD idéntico
> `3e218eb0c71dcba34b0b9c1e3ea37b27f546ba4f`, verificado con `git ls-remote` sobre los dos nombres.
> **QloApps es la plataforma nº 1 recomendada en `verticals/solutions.md` («el Odoo del hotel», 14.750★)
> y `webkul/hotelcommerce` era el slug «irresoluble» más citado de la KB (18 citas según la 163).**
> Esta KB llevaba 27 + 175 citas recomendando la misma cosa como si fueran dos.
>
> 🔴 **Seis repositorios se citan SÓLO por su nombre muerto** (`IBM/cap` 16, `craveup-oss/opensource-loyalty`
> 15, `jakehadar/gbfs-client` 11, `caiofelipe04/Roteiro-de-Viagem` 8, `travelswitch/farelens` 8,
> `aleccaputo/ski-lift` 3): el enlace funciona por redirección, así que **ninguna comprobación de URL
> detecta jamás este fallo.** `curl`, `git ls-remote` y el navegador dan 200 en los seis.
>
> **Salud de los destinos (`164-P2`, ACIERTO a 5 de 15, cota ≥ 4, CERO RED):** probar el nombre y probar
> la salud son dos preguntas. `IBM-Labs/cap` está **ARCHIVADO desde 2019-04-29** (7,7 años);
> `alanec0/ski-lift` sin push desde **2018-09-29** y sin licencia; `ropensci/citesdb` →
> **`ropensci-archive/citesdb`**, archivado, y **su `LICENSE` son 48 bytes que dicen `YEAR: 2019`** —
> un **fichero de PARÁMETROS de plantilla de GitHub, no una concesión**. Es la primera instancia
> confirmada en `travel` de la clase que `retail` p89 documentó y nominó.

## 2026-12-31 — pasada 163: 🥇🥇🥇 **El nombre canónico SÍ era legible: 15 de 24 «irresolubles» tienen destino PROBADO por identidad de HEAD, y el instrumento que los halló tiene un punto ciego con forma de cambio de nombre**

> **Serie de ruido #103.** Agentes y skills: **cero filas nuevas**, **sexta pasada consecutiva**, y el
> motivo se nombra con control: las **4 consultas globales mandadas** devolvieron **8 repositorios del
> dominio de viaje** y **los 8 ya estaban publicados aquí**, comprobado slug a slug. Lo que esta pasada
> añade no es catálogo: es **el destino probado de 15 repositorios** que llevaban cuatro pasadas
> descritos como *«nombre canónico no legible con los canales de este entorno»*.

### 1. La frase que cuatro pasadas publicaron sobre 24 slugs era falsa

`repo:owner/name` devuelve **HTTP 422** para un repositorio renombrado. Cuatro pasadas leyeron ese 422
como *«el nombre canónico no es legible»*. **Es legible: el canal correcto es `<nombre> in:name`, y el
destino se prueba por identidad de HEAD** (`Patrón 397`).

| Clase (sin cajón de sastre, suma = 24) | N |
|---|---|
| `RENOMBRE_PROBADO` | **15** |
| `VIVO_SIN_CANDIDATO` | **9** |
| `CANON` / `AUSENTE` / `ERROR_API` | **0 / 0 / 0** |

Destinos de agente y skill: **`All-Hands-AI/OpenHands` → [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands)
(96.792★, MIT)**, **`facebook/prophet` → [`meta/prophet`](https://github.com/meta/prophet) (20.577★, MIT)**,
**`yealexchen/flyai` → [`alibaba-flyai/flyai`](https://github.com/alibaba-flyai/flyai)**,
**`telivity-otaip/haip` → [`TelivityAI/haip`](https://github.com/TelivityAI/haip) (73★, Apache-2.0, push 2026-12-24)**.

🔑 **El HEAD de `flyai` (`214bfcc62740…`) y el de `google/transit` (`68a4380eff47…`) reproducen EXACTAMENTE
los que publicó la 162, medidos hoy con un instrumento escrito desde cero.** Dos pasadas independientes,
el mismo byte.

### 2. 🔴 Y el instrumento no ve lo que no puede buscar

**Los 15 renombres conservan el nombre del repositorio y cambian el dueño. Cero cambian el nombre.**
Eso no es una propiedad de los renombres: `<nombre> in:name` busca por el nombre VIEJO.
**Contraejemplo que la 162 ya tenía:** `google/transit` → **`MobilityData/gtfs`** — el nombre cambia, y mi
instrumento lo devolvió `VIVO_SIN_CANDIDATO`. ⇒ **Esa clase significa «sin sucesor QUE CONSERVE EL
NOMBRE», no «sin sucesor». Los 9 quedan abiertos.** `Patrón 398`.

### 3. 🔴 Lo que publiqué hace una hora y tuve que corregir yo mismo

La 162 probó `amadeus4dev/amadeus-ruby` → `amadeus4dev-examples/amadeus-ruby`. Esta pasada lo publicó como
corrección, y **después midió que el destino está ARCHIVADO: 16★, último push 2022-12-21.**
**Probar el nombre y probar la salud son dos preguntas. Se publicaron juntas y la primera tapó a la
segunda.** Fila corregida en sitio, `1/1` en `numstat`.

### 4. `TelivityAI`, el único emisor del barrido con CERO archivados

7 de 7 vivos, Apache-2.0 o MIT: `haip` (73★), `careerops` (56★), `otaip` (50★, push 2026-12-29),
`personality-protect`, `asil`, `agent-skills`, `agent-wallclock`. **Frente a Amadeus, 60 de 60 archivados.**
**El plano de agentes de viaje está mejor sostenido hoy que el de los SDK de los incumbentes.**

### 5. Cláusula anti-padding, cumplida y declarada

Las consultas devolvieron `Langflow` (MIT, ~158k★), `LangChain` (MIT), `browser-use` y `AutoGPT`.
**Ninguno es de viaje: cero filas.** ⚠️ Y dos agregadores **se contradicen** sobre `browser-use`
(MIT vs Apache-2.0) y sobre `AutoGPT` (MIT vs licencia propia). **Una licencia que dos agregadores
discuten no es una licencia, es un rumor.**

### 6. Deuda nombrada que NO se edita aquí, porque este fichero es APPEND-ONLY

🔴 **`agents/trending.md:9331`** recomienda `atlasforcn/startup-luggage-guardian` como *«✅ vivo, sin
licencia»*. **Re-medido hoy: `ls-remote` exit 128, NO EXISTE.** No se marca en sitio: marcar una sección
fechada es reescribir la historia que este fichero existe para conservar. **Se nombra con número de línea
para que la 164 pueda actuar.** `Receta P163-4`.

## 2026-12-31 — pasada 162: 🥇🥇🥇 **El canal que cuenta los repositorios de esta KB EXCLUYE LOS FORKS, y por eso 9 de los 51 «invisibles» estaban sanos y uno archivado era invisible al censo**

> **Serie de ruido #102.** Agentes y skills: **cero filas nuevas** esta pasada, **quinta consecutiva**, y
> esta vez se nombra el motivo con control: las 4 consultas globales mandadas devolvieron **6
> repositorios del dominio de viaje y los 6 YA ESTABAN PUBLICADOS** en estos ficheros. El canal no está
> mudo: **devuelve el propio catálogo**.

### 1. `gh api search/repositories` omite los forks, y el censo de la 161 no lo sabía

`search/repositories` **excluye los forks del índice por defecto**. Medido con `fork:true` sobre los 51
slugs que la 161 archivó como «invisibles»: **9 son FORKS vivos y canónicos**, entre ellos
`flightaware/dump1090` (**1.161★**) y `jekkos/opensourcepos` (**93★**).

🔴 **Y uno de los nueve, [`FATMAP/liftie`](https://github.com/FATMAP/liftie), está `archived: true`** —
de modo que **el censo de 1.940 repositorios de la 161 no podía verlo**: no es que lo clasificara mal, es
que el canal nunca se lo enseñó. **Toda medición de `archived`, estrellas o `pushed_at` que esta KB ha
construido sobre ese canal tiene un agujero con forma de fork.** El remedio cuesta nueve caracteres:
añadir **`fork:true`** a la consulta.

### 2. Los «24 renombrados» eran 24 renombres, 9 forks sanos y 18 borrados

La nominación 2 de la 161 pedía *«RESOLVER LOS 24 RENOMBRADOS. Lista completa en `invisibles161.tsv`»*
— pero **ese fichero tiene 51 slugs**, así que quien ejecutara la nominación habría buscado nombre nuevo
para 51, incluidos **9 forks perfectamente vivos** y **18 repositorios simplemente borrados**.

| Clase | N | Qué es | Qué hacer |
|---|---|---|---|
| `NO_CANON` | **24** | el nombre no es canónico; `ls-remote` lo resuelve **por redirección** | buscar destino, uno a uno |
| `FORK` | **9** | vivo y canónico; sólo invisible al índice | **nada: arreglar la consulta, no la fila** |
| `IDO` | **18** | ni `search` ni `ls-remote` | retirar la fila |

**El 24 de la 161 era correcto, pero por un motivo que no estaba escrito**, y los otros 27 estaban
mal archivados. Instrumento: `compose/code/p162-renombre/resuelve_invisibles.sh`; salida,
`invisibles162.tsv`.

### 3. 🥇 `yealexchen/flyai` → `alibaba-flyai/flyai`, **PROBADO**, y la 161 se había negado a escribirlo

La 161 dejó dicho: *«`alibaba-flyai/flyai` (16★) es un CANDIDATO, no el destino: esta pasada se negó a
escribirlo como tal y la 162 no debe heredarlo como si estuviera resuelto.»* **No se ha heredado: se ha
probado.**

`compose/code/p162-renombre/prueba_renombre.sh` compara el **HEAD de `ls-remote` en los dos nombres** y
sólo dicta `MISMO_REPO` si coinciden byte a byte:

| Viejo | Nuevo | Veredicto | HEAD |
|---|---|---|---|
| `yealexchen/flyai` | **`alibaba-flyai/flyai`** | ✅ `MISMO_REPO` | `214bfcc62740276aeb29a2f6e4df852c89694646` |
| `google/transit` | **`MobilityData/gtfs`** | ✅ `MISMO_REPO` | `68a4380eff479acf29f8feaa48eb002706f1868c` |
| `duffelhq/duffel-api-python` | `duffelhq/duffel-api-javascript` | ❌ `DISTINTO` | — |

**Controles en la misma corrida:** positivo `All-Hands-AI/OpenHands` → `OpenHands/OpenHands`
(`MISMO_REPO`); negativos `maplibre-native` vs `ofbiz-framework` (`DISTINTO`) y un destino imposible
(`NUEVO_NO_RESUELVE`). **`yealexchen/flyai` es el slug más citado del catálogo: 153 ficheros.**

🔴 **La tercera fila corrige a la 161 en la otra dirección:** `duffel-api-python` → `duffel-api-javascript`
venía listado como *«sucesor verificado»* y **no lo es**. Es una **sustitución de lenguaje** — otro
repositorio, otro HEAD —, no una migración de nombre. Se ha escrito así en la fila.

### 4. 🔴 El destino probado de `flyai` **no publica concesión**: su MIT es una afirmación del README

Barridas **14 grafías × 2 ramas** sobre `alibaba-flyai/flyai` (lección `89-D9` de `retail`, que esta KB
compró y luego no aplicaba): **cero ficheros de concesión**. Lo que sí dice el `README.md`:

> *«FlyAI is fully open source under the MIT license»*, y una sección `## License` cuyo cuerpo es `MIT`.

**Cuarto canal de declaración, otra vez: la insignia o el README en lugar del grant.** Para un estudio
que tiene que entregar, *«MIT según el README»* y *«MIT según `LICENSE`»* **no son el mismo riesgo**, y el
slug más citado de esta KB está en el primero.

### 5. `duffelhq` apagó 4 de sus 5 SDKs — la firma de `amadeus4dev`, repetida

| SDK | `archived` | ★ | Último push | Licencia |
|---|---|---|---|---|
| [`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript) | ✅ vivo | 61 | 2026-12-31 | **MIT** (1.062 B leídos) |
| [`duffelhq/duffel-api-python`](https://github.com/duffelhq/duffel-api-python) | 🔴 sí | 20 | 2024-09-09 | MIT |
| [`duffelhq/duffel-api-ruby`](https://github.com/duffelhq/duffel-api-ruby) | 🔴 sí | 6 | 2024-09-09 | MIT |
| [`duffelhq/duffel-api-dotnet`](https://github.com/duffelhq/duffel-api-dotnet) | 🔴 sí | 6 | 2024-09-05 | MIT |
| [`duffelhq/duffel-api-php`](https://github.com/duffelhq/duffel-api-php) | 🔴 sí | 3 | 2024-09-09 | MIT |

**Cuatro de cinco apagados el mismo mes de 2024 y sólo JavaScript sigue vivo.** La 161 midió
`amadeus4dev` a **18 de 18**; el patrón no era de Amadeus, es **del acceso a inventario de viaje**:
el proveedor conserva un SDK y deja caer el resto. **Consecuencia para un cliente: elegir lenguaje por
el SDK que el proveedor mantiene, no por el stack del equipo.**

### 6. 🔴 `pydevcasts/travelai` está recomendado y **no resuelve**

Publicado en `agents/top.md` y `repos/foundations.md`; `ls-remote` **no resuelve** y `search` no lo
conoce. No entra en el censo de archivados porque **no está archivado: no está.**

## 2026-12-31 — pasada 161: 🥇🥇🥇 **26 filas de agente recomiendan un repositorio ARCHIVADO, y «el primer marco del mundo» que titulaba la pasada anterior caducó hace siete meses**

> **Serie de ruido #101.** Agentes y skills: **cero filas nuevas** esta pasada, cuarta consecutiva, y se
> explica por qué. Sobre sellado en `9476d7b` antes de la primera `WebSearch`.

**Cero filas nuevas, y es una decisión, no una sequía.** Las 4 consultas globales mandadas devolvieron
**9 slugs de agente de viaje y los 9 ya estaban publicados** (`yealexchen/flyai` 153 ficheros,
`alibaba-flyai/flyai-skill` 133, `michaelpersonal/trip-optimizer` 127, `pydevcasts/travelai` 83,
`mater1996/travel-planning` 56, `carlyrichmond/context-engineering-ai-agent` 51,
`Azure-Samples/azure-ai-travel-agents` 34, `1sdv/TripStar` 31, `nirbar1985/ai-travel-agent` 19).
**Control positivo `apache/ofbiz-framework` EXISTE; control negativo `qqzzyx/no-existe-161` NO EXISTE.**
`langchain`, `langflow`, `crewAI`, `browser-use` y `OpenHands` reaparecieron en los roundups como
«agentes de viaje»: **no son de viaje** y no ascienden a fila. 🔴 **Rellenar con una licencia verificada
al lado sigue siendo rellenar.**

### 🔴 Lo que sí cambió: 26 de las filas que ya estaban apuntan a un repositorio archivado

| Agente (fila en `agents/top.md`) | ★ | Último push | Sucesor vivo |
|---|---|---|---|
| [songyouwei/ABSA-PyTorch](https://github.com/songyouwei/ABSA-PyTorch) | 2112 | 2023-06-12 | — |
| [amadeus4dev/amadeus-python](https://github.com/amadeus4dev/amadeus-python) | 261 | 2025-03-11 | 🔴 **ninguno: los 18 repos de `amadeus4dev` están archivados** |
| [aisstream/aisstream](https://github.com/aisstream/aisstream) | 239 | **2026-12-18** | archivado con push de hace 13 días |
| [jpsingleton/Huxley](https://github.com/jpsingleton/Huxley) | 131 | 2022-12-28 | — |
| [CUTR-at-USF/gtfs-realtime-validator](https://github.com/CUTR-at-USF/gtfs-realtime-validator) | 99 | 2023-09-14 | ✅ [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) (Apache-2.0) |
| [GongRzhe/TRAVEL-PLANNER-MCP-Server](https://github.com/GongRzhe/TRAVEL-PLANNER-MCP-Server) | 97 | 2025-03-12 | — |
| [duffelhq/duffel-api-python](https://github.com/duffelhq/duffel-api-python) | 20 | 2024-09-09 | ✅ [duffel-api-javascript](https://github.com/duffelhq/duffel-api-javascript) (MIT, push hoy) |

*(las 26 completas, con enlace y fecha, en `agents/top.md`)*

🔑 **Tres se archivaron con push de ESTE MES.** `archived` y `pushed_at` miden cosas distintas: un
repositorio puede estar fresquísimo y cerrado a la vez, y **esta KB ordenaba por `pushed_at`**.

### 🔴 La corrección al titular de la pasada 160

La 160 tituló aquí *«el primer marco regulatorio del mundo escrito para AGENTES»* sobre **IMDA**
(Singapur, v1.0 enero de 2026). **La primacía en FECHA se sostiene; la exclusividad no.** El
**2026-05-08**, **CAC + NDRC + MIIT** publicaron en China las *Implementation Opinions* sobre agentes de
AI: **primer marco NACIONAL dedicado a agentes, escalonado por riesgo**, y **regula la AUTORIDAD del
agente, no su salida** — que es justo la frontera que separa a un agente que busca vuelos de uno que
reserva y paga. 🔑 **Un superlativo es un hecho con fecha de caducidad, y éste caducó siete meses antes
de que lo leyéramos.**

### 🔑 Y una señal que esta KB llevaba pasadas archivando mal

`agents/top.md:1861` registra de `yealexchen/flyai`: *«no obtenible (422)»*, *«vive (`ls-remote`),
metadatos no»*. **`HTTP 422` + vivo no es «metadatos no disponibles»: es RENOMBRADO.** De los 52 slugs
que el censo no resolvió, **24 dan 422 y viven** (renombrados), **9 dan `total_count: 0` y viven** (sin
indexar) y **19 no viven** (ausentes de verdad). Resueltos esta pasada:
`All-Hands-AI/OpenHands` → **[OpenHands/OpenHands](https://github.com/OpenHands/OpenHands)** (96.790★, MIT)
y `facebook/prophet` → **[meta/prophet](https://github.com/meta/prophet)** (20.577★, MIT).
⚠️ **`yealexchen/flyai`, citado en 153 ficheros, sigue SIN resolver**: `alibaba-flyai/flyai` (16★, sin
fichero de licencia) es **candidato y no se escribe como destino.**


## 2026-12-31 — pasada 160: 🥇🥇 **El primer marco regulatorio del mundo escrito para AGENTES, y es de APAC — la región que catorce pasadas dieron por muda**

> **Serie de ruido #100.** Agentes y skills: **cero filas nuevas** esta pasada, y se explica por qué.
> Sobre sellado en `58d55ce` antes de la primera `WebSearch`.

**Las 4 consultas globales mandadas devolvieron 12 slugs de agente y los 12 ya estaban publicados**
(mínimo 2/8, máximo 8/8; control negativo `qqzzyx/no-existe-160` → 0/8). **Tercera pasada consecutiva con
el canal global a cero**, y segunda en que la cláusula anti-padding **no tiene nada que rechazar**: ni un
repo fuera del vertical con licencia verificada se coló. 🔴 **No se escribe ninguna fila. Menos filas
reales siempre es mejor que relleno.**

### Lo que sí es nuevo, y no es un repositorio: **un marco escrito para agentes**

Cambiando la consulta regional por el **nombre del ÓRGANO** —lo que la nominación 5 de la 159 pedía— APAC
deja de estar muda:

| Artefacto | Órgano | Fecha | Por qué importa a un agente de viaje |
|---|---|---|---|
| **Model AI Governance Framework for Agentic AI** | **IMDA** (Singapur) | **2026-05-20**, actualizado **2026-06-05** | el primer marco pensado para AGENTES, no para modelos: exige **decir qué puede acceder y hacer el agente y a quién reclamar si falla** |
| Discussion paper on legal responsibility for AI agents | IMDA | 2026-05 | reparto de responsabilidad **cuando el agente actúa**, que es exactamente el hueco de «el agente planifica, el humano paga» |
| Transparency Guidelines for Generative AI Chatbots | IMDA | **2026-07-20** | voluntarias; aplican al chatbot de reservas |
| Advisory guidelines on personal data in generative AI | **PDPC** (Singapur) | 2026 | el dato del viajero dentro del modelo |

🔑 **Para una KB cuyo vertical entero se está reconstruyendo sobre agentes, un marco de gobernanza DE
AGENTES vale más que diez repos de 9 estrellas.** Son **voluntarios** y aun así funcionan como vara en
compras y contratos. ⚠️ **Todo lo de arriba es FUENTE SECUNDARIA** (Norton Rose, Chambers, Allen &
Gledhill, Rajah & Tann, IAPP): **`imda.gov.sg` y `pdpc.gov.sg` están los dos BLOQUEADOS por la política
de red de esta sesión** (`403 connect_rejected` por `curl`, `ENOTFOUND` por `WebFetch`). **15.ª pasada
consecutiva sin una sola fuente primaria de regulador alcanzable.**

### Fichas de agente releídas hoy

`VirajMishra1/wander-agent` **11★**, MIT, último push **2026-10-04** (dos meses y medio parado).
`RajveerSingh-24/ai_travel_agent` **7★**, MIT, **2026-09-01**. `michaelpersonal/trip-optimizer` **36★**,
**licencia `null` en la API** y push **2026-04-02**. 🔴 **`nirbar1985/ai-travel-agent`, con 814★ el mayor
agente de viaje puro del catálogo, lleva sin push desde 2025-08-21 — 16 meses.** **La estrella no mide
mantenimiento.**

---
## 2026-12-31 — pasada 159: 🥇🥇🥇 **El agente de viaje que los roundups globales llaman «MIT» sigue sin conceder nada, y la skill que SÍ concede es otra — re-verificado de los bytes, no citado de la 158**

> **Serie de ruido #99.** Agentes y skills verificados el **2026-12-31**: existencia y refs por
> `git ls-remote`, rama por defecto **resuelta** con `--symref`, **licencia leída de los BYTES**.
> **0 filas nuevas de 11 candidatos.** Sobre sellado en `0afa6b6` antes de la primera `WebSearch`.

**Segunda pasada consecutiva con las OCHO consultas mandadas a cero.** Las 4 globales devolvieron 11
slugs de `github.com` y **los 11 ya estaban en los entregables** (`yealexchen/flyai` 8/8,
`mater1996/travel-planning` 8/8, `michaelpersonal/trip-optimizer` 8/8,
`carlyrichmond/context-engineering-ai-agent` 8/8, `alibaba-flyai/flyai-skill` 8/8, `1sdv/TripStar` 8/8,
`virajmishra1/wander-agent` 7/8, `zero-to-mastery/travel-guide` 7/8, `apache/ofbiz` 7/8,
`pydevcasts/travelai` 6/8, `OrbisAPI/travel-mcp` 5/8). Las 4 regionales devolvieron **0 slugs** —
**decimosexta** saturación regional consecutiva.

### 🔧 La única verificación nueva: no citar a la pasada anterior, releer

La 158 publicó que `yealexchen/flyai` **declara MIT en prosa y no concede en ningún fichero**. Esta
pasada **no lo cita: lo vuelve a medir**, porque una afirmación heredada sin re-medición es exactamente
lo que produjo las 23 celdas con huella falsa de esta misma pasada.

| Repo | Refs | Rama | Fichero de concesión | Resultado |
|---|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | 21 | `main` | `LICENSE` **200** | ✅ **MIT real**, 1.070 B, `f55627ee87d8` |
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 4 | `main` | **404 en 5 grafías** (`LICENSE`, `.md`, `.txt`, `LICENCE`, `COPYING`) | 🔴 **no concede nada** — confirmado |

🔑 **La distinción importa para una propuesta y se pierde en todo roundup:** el repo que los listados
globales nombran como «el agente de viaje MIT» **no tiene grant**, y la pieza con grant real
(`flyai-skill`, la skill de reserva de Fliggy) **es otra y hace otra cosa**. ⇒ `Receta P159-2`.

### 🔴 Dos filas de ESTE fichero publican una huella refutada hoy, y NO se tocan

`agents/trending.md:4317` (`dbinfrago/openstation-docs`) y `:4336` (`TelivityAI/otaip`) publican
`6fd8d5f09ee1`, que **no es la huella de ninguno de los dos** (medido: `21a84bedec7f` / 11.344 B y
`c71d239df917` / 11.357 B). **Están en una sección fechada ya archivada de un fichero APPEND-ONLY, así
que se nombran con número de línea en vez de reescribirse**: reescribir una sección archivada destruye el
registro que este fichero existe para guardar. **La corrección se aplicó donde sí se puede: 8 celdas en
`agents/top.md`, `repos/foundations.md` y `verticals/solutions.md`.** ⇒ `Patrón 386`.


## 2026-12-31 — pasada 158: 🥇🥇 **El canal GLOBAL también se agotó: 4 consultas, 9 slugs, los 9 YA EN FILA. Es la primera vez que las ocho consultas devuelven cero repositorios nuevos**

> **Ruido #247.** Agentes y skills verificados el **2026-12-31**: existencia por `ls-remote`, ficha
> por `search/repositories`, **licencia leída de los bytes**. **0 filas nuevas de 9 candidatos.**
> Sobre sellado en `0c31527`.

### Lo que se midió

`158-P4` selló *«las 4 consultas globales devuelven ≥ 1 repositorio nuevo, de travel, con la licencia
leída de los bytes»*. **REFUTADA: 0 nuevos.** Los 9 candidatos que devolvieron las consultas globales
están **todos** ya escritos en los ficheros de contenido de esta KB:

| Slug devuelto por la consulta global | ¿Ya en los 8 ficheros de contenido? |
|---|---|
| `alibaba-flyai/flyai-skill` | ✅ en **8 de 8** |
| `carlyrichmond/context-engineering-ai-agent` | ✅ en **8 de 8** |
| `1sdv/TripStar` | ✅ en **8 de 8** |
| `michaelpersonal/trip-optimizer` | ✅ en **8 de 8** |
| `yealexchen/flyai` | ✅ en **8 de 8** |
| `virajmishra1/wander-agent` | ✅ en **7 de 8** |
| `Trunks820/Yuntu` | ✅ en **7 de 8** |
| `Danceiny/gotry` | ✅ en **7 de 8** |
| `RajveerSingh-24/ai_travel_agent` | ✅ en **4 de 8** |

🔑 **Esto NO es un fracaso de la pasada: es el cierre de un canal.** `retail` pasada 89 midió
*«regional saturado, global NO agotado»* y esta pasada mide, en travel, **las dos mitades saturadas a
la vez**. 🔴 **Consecuencia para la 159: seguir lanzando las mismas 8 consultas literales es gastar
red para re-encontrar filas propias.** El cambio que hay que hacer está nominado abajo: **cambiar las
consultas, no repetirlas.**

### ⚠️ Lo que sí cambió: las FICHAS, aunque no los slugs

Un slug que ya está en fila **no es un dato congelado**. Re-medido hoy:

- **`Danceiny/gotry` empujó el 2026-12-29** — hace dos días. **281★.** Es el agente de viaje MIT con
  movimiento más reciente del catálogo.
- **`1sdv/TripStar` 2.675★ / 315 forks** y `pushed_at` **2026-12-25**: sigue siendo el más estrellado
  del plano de agentes de viaje **y sigue siendo GPL-2.0**. Su `LICENSE` mide **18.092 B**, que es el
  **canónico exacto** de GPL-2.0 ⇒ **licencia plana, sin apéndice, sin excepción**. **No hay resquicio
  que negociar: o se aísla como proceso separado o no entra.**
- **`alibaba-flyai/flyai-skill` 1.324★** con MIT de **1.070 B** leída del fichero. **Es la única pieza
  de este grupo que un estudio puede empaquetar sin condiciones.**

### 🔴 Ausencias re-probadas (y por qué se escriben en vez de omitirse)

**Dos de los nueve no conceden nada en 10 grafías**: `yealexchen/flyai` y
`michaelpersonal/trip-optimizer` (rama `master`, resuelta con `ls-remote --symref` **antes** de leer).
En el segundo, GitHub informa `license.spdx_id` = **`null`**, **coherente** con la ausencia. En el
primero, GitHub **ni siquiera indexa el repositorio** (422) mientras `raw` sirve `README.md` y
`package.json` con **200** — ver `Patrón 381` en `compose/patterns.md`.

## 2026-12-31 — pasada 157: 🥇🥇🥇 **La contradicción que dos pasadas cargaron como nominación 🥇🥇🥇 no existía: el número de línea citado no contiene la frase, y la frase es la KB CITANDO a una fuente para refutarla**

> **Ruido #97.** Agentes y skills verificados el **2026-12-31**: refs por `git ls-remote`, ficha por
> `search/repositories`, **licencia leída de los bytes**. **1 fila nueva de 8 candidatos.** Sobre
> sellado en `1b877ab` **antes** de la primera búsqueda.

- 🥇🥇🥇 **`157-P3`: la nominación 2 era un espejismo de lectura, y se gastaron DOS pasadas en él.**
  Decía que `repos/trending.md:885` y `agents/top.md:6550` se contradicen sobre la grafía canónica de
  OTAIP. **`:885` es una fila de control de la pasada 140 sobre `MikkoParkkola/trvl` y no menciona
  OTAIP.** La frase vive en **`:908`** y allí la KB **cita a la búsqueda para refutarla** acto seguido:
  *«Medido, esa afirmación es falsa en la parte que importa»*. **Los dos ficheros concluían lo mismo.**
  ⇒ `Patrón 380`. 🔑 **Tercera vez en tres pasadas que el párrafo que documenta un error se lee como el
  error** (`152`, `156-D2`, `d2b826a`). **Esta clase ya no es una anécdota: es el modo de fallo
  dominante de esta KB.**
- 🥇🥇🥇 **La fila nueva es `anthropics/commerce-agents` (Apache-2.0, 11.358 B leídos, 3.646★, push
  2026-12-11) y trae la puerta de aprobación DEL COMERCIANTE.** `examples/travel/` = *ACME Travel*:
  catálogo con fecha, `present_itinerary`, calendario de ocupación y movimientos de tarifa por ventana.
  **`MERCHANT_REQUIRE_HOST_APPROVAL` decide si una aprobación dicha en el chat aplica el cambio, y por
  defecto NO lo aplica.** 🔑 **Es la primera vez en 157 pasadas que el corte humano/agente que esta KB
  predica está en el código de un sustrato permisivo, y no en el párrafo de una propuesta.**
- 🥇🥇 **El cuarto vertical se midió en el árbol porque las fuentes secundarias se contradecían:**
  `examples/{retail,travel,telecom,entertainment}` dan **200** y `examples/ticketing` da **404**.
  **Cinco peticiones zanjaron lo que dos blogs afirmaban de dos maneras.**
- 🥇🥇 **Séptima medición del canal de licencia de terceros, y el tercero ya no es la API: es la
  BÚSQUEDA.** De las dos afirmaciones comprobables de la consulta vertical —*«Krayin e iDURAR son las
  dos MIT»*— **Krayin SÍ** (1.078 B, bytes) e **iDURAR NO: AGPL-3.0, 34.230 B**. 🔴 **El error va en
  dirección permisiva, igual que el de la API. El sesgo no es del proveedor del dato: es de no abrir
  el fichero.**
- 🔴 **`157-P4` REFUTADA a 0, y es el resultado útil de la pasada.** Las **cuatro grafías** que la
  nominación 3 mandaba añadir (`LICENCE.txt`, `LICENCE.md`, `COPYING.LESSER`, `COPYING.LGPL`) sobre
  **las 15 ausencias publicadas**: **135 sondas, 0 concesiones**, con **15 de 15 repositorios
  alcanzados** (rama resuelta y refs contadas, para que el cero no se parezca a un fallo de red).
  **Controles vivos:** `motis` → MIT 200; `IfcOpenShell` → `COPYING` **y** `COPYING.LESSER` los dos
  recogidos (la regla de *no parar en el primer 200*, `156-D3`); `trainline-eu/stations` →
  `LICENCE.txt` 25.317 B; slug inventado → `NO_RESUELVE`. 🔑 **El canal de GRAFÍAS ESTÁ AGOTADO: la
  156 añadió una y ganó una; la 157 añadió cuatro y ganó cero. Nominación 5 tenía razón y ahora hay
  número.**
- 🥇 **`shakguru/otaip` queda REGISTRADA** (2 refs frente a 202, `HEAD` distinto, `LICENSE` byte a byte
  idéntico): es una copia de arranque, no un espejo, y **no entra en ninguna tabla de recomendación.**
  La nominación pedía registrarla o declarar por qué no; se registra.
- 🔴 **`shakguru`, `telivity-otaip` y `TelivityAI` sirven las tres `main` y `master`** — y eso **sólo
  significa algo porque el control negativo pasó**: `rama-que-no-existe-157` da 404, y
  `motis-project/motis` da 404 en `main` y 200 en `master`. **`raw` sí honra la rama.**

## 2026-12-31 — pasada 156: 🥇🥇🥇 **La KB publicó «18 slugs que ningún entregable publica» en el MISMO fichero que los publica. El censo exige `https://` y los estratos de dataset escriben `` `github.com/dueño/repo` `` desnudo: 18 de 18 estaban ahí**

> **Ruido #96.** Agentes y skills verificados el **2026-12-31**: grafía canónica por `full_name`,
> **licencia leída de los bytes**, `git ls-remote --symref` donde el índice calla. **1 fila nueva de 8
> candidatos; 7 rechazos con su motivo.** Sobre sellado en `4d1eb5c` **antes** de la primera búsqueda.

- 🥇🥇🥇 **El hallazgo no se encontró buscando fuera, sino preguntando por qué el censo no los veía.**
  `155-D2` dejó 18 slugs clasificados como *«no aparecen en NINGUNO de los 8 entregables»*. Los 18
  aparecen en `repos/foundations.md`, **con fila completa de licencia, bytes, sha y ruta**:
  `howl-anderson/ATIS_dataset` en la **7547**, `CVxTz/travel_dataset` en la **7557**,
  `kiwix/kiwix-tools` en la **4952**. **La diferencia es el prefijo `https://`.**
- 🥇🥇 **La fila que documentaba el error se publicó EN UNO DE LOS OCHO**, así que el censo la leía como
  dato: `repos/foundations.md:11297` dice *«No aparecen en NINGUNO de los 8 entregables | 18 | …»* y
  nombra los slugs **6.000 líneas por debajo de donde están publicados**. Es `152` otra vez —
  *«un censo que lee como dato la fila que documenta el error»*— y esta pasada la excluye **por su
  texto**, no por su número de línea.
- 🥇 **La única fila nueva: [`trainline-eu/stations`](https://github.com/trainline-eu/stations)**,
  **ODbL-1.0** leída en **`LICENCE.txt`** (25.317 B). 🔴 **Mi propia sonda de 5 grafías NO la vio:**
  `LICENCE` sin extensión sí estaba en el conjunto, `LICENCE.txt` no. **Es `89-D9` de `retail` dentro de
  mi instrumento, y la lección ya estaba comprada.**
- 🔴 **`shakguru/otaip`: una TERCERA grafía viva de OTAIP que esta KB no registra.** `raw` 200 y
  `ls-remote` OK en las tres grafías; sólo `TelivityAI/otaip` está indexada con `fork: false`.


## 2026-12-31 — pasada 155: 🥇🥇🥇 **Un plegado por CAJA sin autoridad no deduplica: ESCRIBE un slug nuevo y equivocado. 2 de las 5 grafías canónicas del catálogo son MINÚSCULA, y «corregir a TitleCase» habría corrompido las dos**

> **Ruido #95.** Agentes y skills verificados el **2026-12-31**: existencia y **grafía canónica** por el
> campo `full_name` de `search/repositories`, **licencia leída de los bytes**. `git ls-remote` para el
> slug que la API no indexa. **4 filas nuevas de 9 candidatos; los 5 rechazos, con su motivo escrito.**

🥇 **El hallazgo de la pasada.** La 154 encontró 5 parejas de caja (`LetsFG/LetsFG` · `letsfg/LetsFG`…)
y las dejó nombradas sin tocar. Plegarlas parecía trabajo mecánico. **No lo era:** la grafía canónica
hay que PREGUNTÁRSELA a `full_name`, y cuando se pregunta, **`opentripplanner/OpenTripPlanner` y
`OpenTravel/opentravel-specifications` resultan canónicos EN MINÚSCULA**. Un plegado «a la grafía bonita»
habría dejado **2 de 5 mal (40 %)** — y un slug mal escrito no es un duplicado menos: **es una URL que no
resuelve, publicada como verificada.** ⇒ `Patrón 366`.

**Resultado del plegado:** catálogo **2.041 → 2.036** (−5, la cota al número), `tolower | uniq -d` ahora
**0 parejas**, **24 líneas cambiadas y las 24 difieren SÓLO en la caja** (comprobado línea a línea).
**Las menciones en prosa NO se tocaron**: la tabla de la 154 que documenta las parejas está escrita así,
y plegarla habría borrado la prueba del hallazgo.

### Agentes nuevos, verificados en bytes

| Agente | Licencia (bytes) | ★ | Nota |
|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (1.070 B) | **1.324** | 🥇 la skill de agente de **Fliggy/Alibaba** — canal de reserva de un OTA mayor de APAC |
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B) | 54 | ruta **determinista**, POIs verificados, generación anclada |
| [`carlyrichmond/context-engineering-ai-agent`](https://github.com/carlyrichmond/context-engineering-ai-agent) | **Apache-2.0** (11.357 B) | 26 | esqueleto de *context engineering* (AI SDK de Vercel) |
| [`KhanbalaRashidov/ai-travel-platform`](https://github.com/KhanbalaRashidov/ai-travel-platform) | **MIT** (1.088 B) | 4 | multi-ciudad coste-óptimo, Go + Next.js |

🔴 **Y el rechazo que más cuesta:** [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning)
(354★) — **la API dice `NOASSERTION`, los bytes dicen `PolyForm Noncommercial 1.0.0`**. *Prohibido el uso
comercial* es justo lo que hace un encargo. **Quinta pasada seguida en que el campo `license` falla, y la
quinta dirección distinta: aquí «no se sabe» tapaba «no puedes».**

🔴 Y [`yealexchen/flyai`](https://github.com/yealexchen/flyai), que el buscador presenta como *«fully open
source under the MIT license»*: **no tiene fichero de licencia en 5 grafías.** El repo **existe**
(`ls-remote` → `main`, HEAD `214bfcc6`) pese al **422** de la API: **`154-G1` reproducido.**

## 2026-12-31 — pasada 154: 🥇🥇🥇 **El canal que resuelve una licencia ilegible no es la grafía número 19: es `pyproject.toml`, que da la RUTA — `license = {file = "copying.txt"}` resolvió lo que 27 grafías no pudieron**

> **Ruido #94.** Agentes y skills verificados el **2026-12-31**: existencia por `search/repositories`
> **y por `git ls-remote` cuando la API no indexa**, licencia **leída de los bytes** con
> `lector_v4_1_153.py`. **Todo candidato comprobado contra el catálogo de 2.089 slugs ANTES de
> puntuarlo** (`153-D1`). **4 ACIERTO — 1 REFUTADA — 1 PARTIDA** sobre el sobre `a789c03`.

**Lo nuevo de esta semana en agentes y skills de travel: 1 fila, de 4 candidatos.**

| Agente | Repo | Licencia (leída en bytes) | Stars | Por qué entra |
|---|---|---|---|---|
| **Journey-Jolt** | [`satendra03/Journey-Jolt`](https://github.com/satendra03/Journey-Jolt) | **MIT** — `LICENSE`, **1.079 B**, *«Copyright (c) 2025 Satendra Kumar Parteti»* | 80 | Planificador de viaje Flutter + FastAPI con eventos en tendencia. **MIT limpio, rama `master`.** |

**Y 3 candidatos descartados, con el motivo escrito:**

- `Azure-Samples/azure-ai-travel-agents` (MIT, 487★) — **ya en el catálogo**.
- `LetsFG/LetsFG` (2.359★) — **ya en el catálogo, y DOS VECES**: también como `letsfg/LetsFG`.
  ⇒ `Patrón 365`.
- `ashishpatel26/500-AI-Agents-Projects` (MIT, **41.581★**) — **nuevo, y NO SE PUBLICA**: es una lista
  de 500 casos de uso de todas las industrias, **no un agente de travel**. 🔴 **41.581 estrellas no lo
  hacen del vertical; rellenar con licencia verificada sigue siendo rellenar** (`retail` 89).

### `153-G1` CERRADO: los dos repositorios ilegibles conceden, y ninguno en la raíz

| Repo | Dónde | Bytes | Familia |
|---|---|---|---|
| [`nvaccess/nvda`](https://github.com/nvaccess/nvda) | **`copying.txt`** (grafía **19**: minúscula **y** extensión) | 53.408 | **GPL-2.0-or-later ⚠️ con DOS EXCEPCIONES** |
| [`OpenCPN/OpenCPN`](https://github.com/OpenCPN/OpenCPN) | **`data/license.txt`** — **SUBDIRECTORIO** | 29.486 | **GPL-2.0** |

⚠️ **La excepción de `nvda` es accionable, no una nota al pie:** *«Non-GPL Components in Plugins and
Drivers»* **permite plugin propietario sobre núcleo GPL** — el patrón de asimetría de QloApps
(core OSL / módulos AFL) en otro vertical.

🔴 **Y el árbitro de existencia falló aquí mismo:** `README.md` da **404** y `readme.md` da **200** en
el mismo commit de `nvda`. **`Patrón 356` habría declarado muerto un repositorio vivo con 53 KB de
licencia dentro.** ⇒ `Patrón 362`.

### 🔴 Dos defectos de esta pasada que imprimieron un número halagador

- **«413 de 413 cuerpos cambian de veredicto»** — falso. `fam_of_v3` devuelve una **TUPLA** y
  `familias_v4` una **CADENA**; comparadas como cadenas todo difiere. **El número real es 16.**
  **Una tasa del 100 % es la firma de un desajuste de forma, no un resultado** ⇒ `Patrón 364`.
- **El marcador de la 153 dice que la API afirmaba licencia en «4 de las 22» ausencias.** Su propio
  TSV dice **2** (SPDX real), o 3 contando `NOASSERTION`, **que es la ausencia de una concesión, no
  una concesión. Ninguna lectura da 4.** Sellado antes de medir para que no se pudiera recolocar.

## 2026-12-31 — pasada 153: 🥇🥇🥇 **Un barrido declaró MUERTO un repositorio que sirve su README con 200 y el nombre nuevo escrito dentro: `raw …/README.md` es el árbitro de existencia que la pasada anterior declaró imposible, y distingue *renombrado* de *desaparecido* en una sola petición**

> **Ruido #93.** Agentes y skills verificados el **2026-12-31**: existencia por `search/repositories`
> con **triple lectura validada por FORMA DE SLUG**, licencia **leída de los bytes** con el lector
> **v4.1**, y los `422` arbitrados con el **canal del README**. Controles dentro de la misma corrida.

**Lo nuevo de esta semana no es un agente: es que el catálogo tenía un repositorio contado dos veces.**

- 🥇🥇🥇 **`majidkabir/Carbonara` = `majidkabir/Sootcase`.** Tres lecturas de `search/repositories` dan
  **`422` estable** para el primero; `raw …/main/README.md` da **200** y su primera línea es
  **`# Sootcase`**, con el texto *«Formerly Carbonara (renamed October 2026; old links and
  `CARBONARA_*` settings still work)»*. El `LICENSE` servido en **las dos rutas** es **byte-idéntico**
  (sha256 `ffcca38841adb694`, 4.563 B). **Esta KB publicaba las dos rutas como dos repositorios** y
  apoyaba en ello una afirmación de escasez. ⇒ `Patrón 359`, celdas corregidas en su línea.
- 🥇🥇 **El sexto canal de declaración: `setup.py`.** `supercoderz/pyflightdata` (**85★**, push
  2026-09-25) da **404 en 17 grafías** y concede **MIT** en la línea **`licence='MIT'` — palabra clave
  en británico**, alias que `setuptools` acepta. Extiende `Patrón 348` (canal 5, el `DESCRIPTION` de R).
- 🔴 **Releer un `422` tres veces NO arregla nada.** La nominación 🥇🥇 número 3 de la 152 pedía
  exactamente eso: medido, **0 de 3** resolvieron en la 2ª o la 3ª lectura. **La tasa de `422`
  transitorio de esta corrida es CERO**, y aun así una de las tres muertes era falsa. **La insistencia
  no era el arreglo; el canal nuevo sí.**
- 🔴 **Y el «hallazgo» de la grafía 16 ya estaba publicado en `agents/top.md:8108`.**
  `bgyuds72/haji-umroh` (MIT, `main/license.txt`, 1.114 B) es el único de 150 que concede sólo en
  `license.txt` — y lo encontró una pasada anterior. **Cota `153-P1` REFUTADA por no ser nuevo.**

**Agentes y clientes nuevos publicados esta semana (4 de 9 candidatos; 5 rechazos con su motivo):**
`supercoderz/pyflightdata` (MIT, canal 6) · `invander/go-opensky-api` (MIT, `LICENSE` 1.064 B) ·
`lucasbstn/aerodatabox` (BSD-3-Clause, 1.457 B, **0★ y 2 años sin push — referencia de esquema**) ·
`WoollyinWalesIT/jomres` (⚖️ GPL-2.0 — modelo de dominio, no entregable).
**Rechazados:** `ipeaGIT/gtfstools` (renombrado, ya en la KB como `ipea/gtfstools`) ·
`junzis/pyopensky`, `opspawn/Google-Flights-MCP-Server`, `ben4mn/amadeus-mcp` (**README 404 en las dos
ramas: no existen**) · `ColombiaTransit/colombia-mbtiles` (**vivo y SIN concesión en 17 grafías**).


## 2026-12-31 — pasada 152: 🥇🥇🥇 **Un `422` de `search/repositories` NO es un hecho sobre el repositorio: leído tres veces, dos de los cinco «hallazgos» del barrido se evaporan — y el barrido declaró MUERTO un repositorio MIT de 37★ al que esta misma KB ya tenía catalogado vivo, siete mil líneas más arriba, con su nombre nuevo**

> **Ruido #92.** Concesiones leídas de los bytes el **2026-12-31**. Controles en la misma corrida.

- 🥇🥇🥇 **`152-P5` ACIERTO EN LA LETRA Y VACÍA EN EL FONDO** — y se publica así a propósito. La cota
  pedía *«que el barrido separe las dos clases y nombre ≥ 1 de cada una»*. Lo hizo: `ApertureLabsLtd/RFIDler`
  y 3 más como `MOVIDO`, `Gribadan/RentTools` como `NO_ESTA`. **Y al menos 3 de esas 5 clasificaciones
  son FALSAS.** La cota no podía detectarlo porque pedía **separación**, no **acierto** — exactamente
  como `89-P1` de `retail`. ⇒ `Patrón 353`.
- 🔴 **El `422` es INTERMITENTE.** `repo:HTenkanen/transx2gtfs` y `repo:HemmaBo-se/hemmabo-mcp-server`
  dieron `422` durante el barrido y **devuelven su propio slug al releerlos**. Los otros cinco dan `422`
  **en 3 de 3 lecturas espaciadas**. ⇒ **una sola lectura de `422` no es evidencia de nada**; hay que
  separar **`422` ESTABLE** de **`422` TRANSITORIO** antes de clasificar. ⇒ `Patrón 350`.
- 🔴 **Y la dirección del error es la peor:** `Gribadan/RentTools` salió **`NO_ESTA`** (muerto) con
  `raw` 404 en `main` y `master`. **Está vivo: es el NOMBRE VIEJO de [`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io),
  MIT (`master/LICENSE`, 1.065 B), 37★, empujado HOY** — gestor de alquiler corto que sincroniza
  calendarios de Airbnb/Booking y **extrae datos de pasaporte del huésped**, o sea el plano de identidad
  de esta KB. 🔑 **La prueba estaba dentro del mismo fichero:** `repos/foundations.md:1508` ya lo
  publicaba vivo y `repos/foundations.md:8884` lo publicaba **🔴 DESAPARECIDO**. **La KB sostenía las dos
  cosas a la vez y nunca unió las dos filas.** ⇒ `Receta P152-2`.

### Re-medición fechada de un agente ya catalogado (no es fila nueva, y se dice)

| Agente | Repo | Concesión LEÍDA | ★ el 2026-11-28 | ★ y push el **2026-12-31** | Veredicto |
|---|---|---|---|---|---|
| HemmaBo MCP server | [`HemmaBo-se/hemmabo-mcp-server`](https://github.com/HemmaBo-se/hemmabo-mcp-server) | **Apache-2.0**, `main/LICENSE`, **11.358 B** + `NOTICE` | 5★ | **6★ / 2026-12-31** | ✅ **CONFIRMA**: concesión byte-idéntica un mes después |

**Por qué se re-mide y no se pads:** es la implementación de referencia del **Vacation Rental Protocol**
(oferta de estancia **firmada con Ed25519**, `did:web`, descubrimiento en `/.well-known/vacation-rental.json`),
y es la respuesta más concreta que ha aparecido en esta KB a la pregunta de la **tendencia 1**: *«el agente
planifica, el humano todavía paga, ¿y quién responde si la compra sale mal?»* — **responde la FIRMA de la
oferta, verificable contra la clave pública del dominio del anfitrión**, no la confianza en la plataforma.
**Apache-2.0: Globant puede construir encima.**

### La adjudicación que cambia una ausencia por una concesión

| Repo | Lo que medía la sonda de 15 grafías | Lo que hay | Concesión LEÍDA el 2026-12-31 |
|---|---|---|---|
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | **0 de 30 en `200`** → parecía ausencia | **`license.txt`**, minúscula **y** con extensión | **Apache-2.0**, 11.358 B, `sha12 cfc7749b96f6` — `200` en `main`, `master` **y** `develop` |

🔴 **`license.txt` NO está en las 15 grafías de `Patrón 343`**, y esta KB ya había visto el caso:
`repos/foundations.md:457` dice *«anotó que Kamra PMS publica su texto AGPL en `license.txt` minúscula)
**pero no la regla**»*. **La lección estaba comprada y sin aplicar.** ⇒ `Patrón 347`.


## 2026-12-31 — pasada 151: 🥇🥇🥇 **La consulta regional obligada pide «players», y «players» son EMPRESAS. Las empresas no tienen repositorio — por eso siete pasadas leyeron «saturación» donde hay un DESAJUSTE DE CATEGORÍA escrito en el propio prompt**

> **Ruido #91.** Concesiones y ausencias leídas el 2026-12-31 (`Receta P151-1`).

- 🥇🥇🥇 **`151-P6` ACIERTO con 1** (bar ≥ 1), y **el valor no está en el 1**. La 150 aplicó la
  resolución NOMBRE → SLUG **sólo a las 4 consultas globales** y volvió a declarar las regionales
  *saturadas*, séptima vez. Esta pasada se la aplicó a **las 4 regionales**, y lo que devuelven es
  esto: **Mindtrip, Spotnana, Nevio, RouteStack.ai, TripGenie, IDeaS G3, Despegar, Decolar,
  Civitatis**. Resueltos uno por uno con `search/repositories`, dan **clones, scrapers de 2018 y
  pruebas técnicas de candidatos a un puesto** — porque **los nueve son productos COMERCIALES
  CERRADOS**. ⇒ `Patrón 342`.
- 🔑 **La consulta global pregunta por PROYECTOS (`open source`, `github`, `MIT`) y la regional
  pregunta por `adoption regulation players`.** Un *player* de travel es una compañía. **Ninguna
  cantidad de resolución NOMBRE → SLUG puede sacar un repositorio de un nombre de empresa**, y
  seis pasadas gastaron el presupuesto tratando el cero como agotamiento del canal en lugar de
  como la respuesta correcta a una pregunta distinta. 🔴 **Es un arreglo de PROMPT, no de código**
  (`151-G3`, nominación 2).
- **Lo único publicable del canal regional** fue [`Heinkhantphyoe/Trip-Genie`](https://github.com/Heinkhantphyoe/Trip-Genie)
  (**MIT**, `main/License`, 1.073 B, 5★, push 2026-12-17) — y entró por **HOMONIMIA**: no es el
  *TripGenie* de Trip.com que la consulta nombraba, es un SPA React sin relación. 🔑 **La cota se
  cumplió por el mecanismo que la cota no estaba probando.** Se dice, en vez de apuntarse el
  acierto: es la misma lección que `retail` escribió en su `89-P1`.
- **`151-P4` REFUTADA con 1** (bar ≥ 2). De los nombres de las **cuatro consultas globales**, el
  único repositorio **nuevo y en dominio** con concesión leída es
  [`mazvv/travelcrm`](https://github.com/mazvv/travelcrm) (**GPL-3.0**, 35.147 B, 33★, **push
  2020-04-02**). Todos los demás slugs que devolvieron las globales —`zero-to-mastery/travel-guide`,
  `alibaba-flyai/flyai-skill`, `michaelpersonal/trip-optimizer`, `1sdv/TripStar`, `Trunks820/Yuntu`,
  `carlyrichmond/context-engineering-ai-agent`, `RajveerSingh-24/ai_travel_agent`— **ya estaban en
  esta KB**, comprobado con `grep -rl` sobre los ocho entregables.
- 🔴 **Y `krayin/laravel-crm` (MIT, 24.472★), `hcengineering/platform` (EPL-2.0, 28.428★) y
  `apache/ofbiz-framework` (Apache-2.0, 1.194★) NO se cuentan**, aunque resolvieron limpio y
  traen licencia leída: **son CRM y ERP genéricos, no travel.** La definición de «en dominio» se
  selló **antes** de buscar precisamente para no poder relajarla después.
- 🔴 **`pydevcasts/travelai`, publicado en 5 ficheros de esta KB, da `search` 422 **y** `raw` 404
  en las dos ramas: no está renombrado, no está.** (`retail` midió que un renombrado da `raw`
  **200**.) ⇒ `151-G2`.

---

## 2026-12-31 — pasada 150: 🥇🥇🥇 **Las ocho consultas obligadas nunca estuvieron agotadas: estaban SIN RESOLVER. Devuelven NOMBRES, no slugs — y una sola llamada a `search/repositories` por nombre convirtió el sexto cero consecutivo en tres repositorios MIT publicables**

> **Ruido #90.** Ausencias leídas el 2026-12-31 (`Receta P142-2`).

- 🥇🥇🥇 **`150-P8` ACIERTO con 3** (bar ≥ 1), y **rompe cinco pasadas de doble cero**. 🔑 **El diagnóstico
  de `Patrón 328` —*«el canal obligado no está vacío, está agotado»*— era FALSO y costó cinco pasadas.**
  La consulta global `top open source AI agents travel 2026 github MIT` devolvió, en prosa, los nombres
  **FlyAI**, **TravBuddy**, **OTAIP** y **Wander agent** — **sin un solo slug `github.com/…`**. Cinco
  pasadas leyeron «sin slugs» como «sin hallazgos». **Un `gh api search/repositories -f q='<nombre>'` por
  nombre devuelve los slugs**, y tres de ellos son nuevos, están en dominio y conceden en bytes:
  [`sahil28123/travbuddy_backend`](https://github.com/sahil28123/travbuddy_backend) (90★/58f, **MIT**,
  1.062 B), [`omkarcloud/tripadvisor-scraper`](https://github.com/omkarcloud/tripadvisor-scraper)
  (215★/37f, **MIT**, 1.094 B, push 2026-12-26) y
  [`jesse-tzx/tongtu-china-travel`](https://github.com/jesse-tzx/tongtu-china-travel) (4★, **MIT**,
  1.066 B).
  🔴 **Honestidad del hallazgo, antes de que nadie lo cobre de más:** el nombre *«TravBuddy»* vino de la
  consulta obligada; **la identidad entre el proyecto del que hablaba el artículo y
  `sahil28123/travbuddy_backend` NO está establecida** y no se afirma. Los tres se publican **por sus
  propios méritos medidos** (en dominio, concesión leída en bytes), no como «el TravBuddy del artículo».
- ✅ **`150-P7` ACIERTO en 0**: las 4 consultas **regionales** no devolvieron **ningún** slug de
  `github.com` — ni nuevo ni viejo. **Sexta saturación regional consecutiva.** El control de novedad se
  **generó en el momento y no se escribe aquí** (`Patrón 331`, `149-D1`): dio **0 ficheros**, con dos
  positivos al lado (`valhalla/valhalla` **20** ficheros, `Qloapps/QloApps` **21**). 🔑 **Sin el positivo
  al lado, un cero no se distingue de un `grep` roto.**
- 🔑 **Los dos tramos se separan por fin con la causa medida, y no es la misma:** el **regional** devuelve
  artículos de regulación y adopción, **género que no cita repositorios** — está saturado de verdad. El
  **global** devuelve *roundups* de producto que **citan nombres de producto** — no estaba saturado,
  estaba **sin traducir de nombre a slug**. **Dos canales, dos causas, seis pasadas tratándolos igual.**
- 🔴 **11 de 11 slugs que las ocho consultas SÍ escribieron literalmente ya estaban publicados aquí**
  (`yealexchen/flyai` 40 ficheros, `apache/ofbiz` 28, `TelivityAI/otaip` 22, `pydevcasts/travelai` 21,
  `krayin/laravel-crm` 19, `hcengineering/platform` 17, `zero-to-mastery/travel-guide` 14,
  `virajmishra1/wander-agent` 13, `carlyrichmond/context-engineering-ai-agent` 10,
  `RajveerSingh-24/ai_travel_agent` 8, `1sdv/TripStar` 6). **La redundancia del canal es real; lo que no
  era real es que fuera el final del canal.**
## 2026-12-31 — pasada 149: 🥇🥇🥇 **La nominación estrella corrió sobre 271 slugs y encontró CERO filas mal publicadas — seis de sus diez «hallazgos» eran defectos del lector, tres eran defectos de mi censo, y la única celda realmente falsa la encontró el falsador barato de al lado**

> **Ruido #89.** Ausencias leídas el 2026-12-31 (`Receta P142-2`).

- 🔴 **El lector v2 que la nominación 8 daba por «ya escrito y probado 6/6» falla en 6 de 10 al primer
  contacto con una población diversa.** Los 6/6 eran los 6 casos de los que nació. ⇒ `Patrón 330`:
  *un instrumento validado sólo contra los fallos que lo motivaron no está validado contra nada.*
- 🔴 **Cuatro BSD-3-Clause filadas como «SIN-CONCESION»**: el cuerpo canónico de BSD dice *«All rights
  reserved»* y **no contiene el token `BSD`** (`cdvcz/datex2`, `python-metar/python-metar`,
  `scrapinghub/extruct`, `zoranbosnjak/asterix-specs`, los cuatro leídos hoy). **Es `89-D3` de `retail`,
  que esta KB citó como lección prestada y acaba de cometer.**
- 🔴 **`apache/ofbiz` filado `CC-BY` por UNA mención incidental de Creative Commons en un fichero cuyo
  título dice `Apache License Version 2.0` y que la nombra 5 veces.** El bucle de nombres recorre el
  fichero ENTERO y **su ORDEN decide**: quien aparezca antes en la lista gana, no quien sea la concesión.
- 🔴 **`ryersondmp/sa11y` filado MIT leyendo su propia HISTORIA**: el fichero dice *«Sa11y is released
  under the GNU GPL v2.0. Previous versions (v2.0 and below) were released under the MIT license»*.
  **El lector leyó la licencia RETIRADA.** Clase nueva: un fichero de licencia que narra su versionado.
- 🔑 **Y el defecto que me corrigió a mí: mi censo cosechó las CORRECCIONES de esta KB y las reportó como
  sus errores.** `Qloapps/QloApps`, `tbsalling/aismessages` y `cropinghigh/sdrpp-tetra-demodulator`
  salieron como «mal publicados» cuando la KB publica **OSL-3.0**, **CC BY-NC-SA 4.0** y **GPL-3.0**
  correctamente — y en un caso la celda que mi censo leyó estaba marcada **`❌`** por la propia KB.
  ⇒ `Patrón 329`: *en una KB cuyo método es publicar sus propios errores, una celda no es una afirmación.*

## 2026-12-31 — pasada 148: 🥇🥇🥇 **Un mismo lector de licencias se equivocó en las DOS direcciones en la MISMA corrida: filó una CC-BY-3.0 como MIT y una GPL-2.0 como «Proprietary» — y el campo de GitHub que esta KB lleva 60 pasadas desconfiando fue lo único que atrapó la primera**

> **Censo de ruido #88.** Cabeza nueva: **`#88`**, por **continuidad con la 147 (`#87`)**, medida por
> **PRESENCIA** y no por máximo: `#87` está en **7 de los 8** entregables (falta sólo en
> `compose/patterns.md`). **No** desde el máximo del fichero (**`#245`** en este mismo fichero,
> numeración ABANDONADA de las pasadas 76–77) **ni** desde el campo de flota de `rotation.json`
> (que sigue diciendo **`23`**, **64 ids por debajo**).

### 🔎 Censo de ruido #88 — `roteiro de viagem` a N=200, y `itinerario de viaje` a N=30 en dos órdenes

**`148-P1` ACIERTO en 12,5 %.** La nominación 1 de la 147 pedía enumerar ≥ 150 de los **326** de la
aguja lusófona y publicar cuántos traen concesión **leída en bytes**, con ACIERTO dentro de
**[10 %, 20 %]**. Medido sobre **200** enumerados por `updated`, **1.770 sondas exactas**, rama tomada
del `default_branch` que devuelve la propia API (`Patrón 320`, cero sondas extra):

| medida | resultado |
|---|---|
| repositorios enumerados (deduplicados por `full_name`) | **200** de 326 |
| sirven un **fichero** de licencia ≥ 200 B | **26** (13,0 %) |
| sirven una **concesión** de verdad | **25** (12,5 %) ⇒ **dentro del bar** |
| familias (lector **v2**, corregido) | **23 MIT · 1 Apache-2.0 · 1 CC-BY-3.0** |
| grafías que pagaron | `LICENSE` **23** · `LICENSE.txt` **2** — **8 de las 10 selladas pagaron CERO** |
| controles | positivo `caiofelipe04/Roteiro-de-Viagem` **GRANT** · negativo `inventado/no-existe-9999` **404 en 10/10** · negativo-con-positivo-al-lado `ticiacruzcosta/planejador-viagem` **sigue sin concesión** (leído **2026-12-31**) |

🔑 **La tasa de la 147 (15 % sobre 20) aguanta a N=200.** Es la primera vez que esta KB confirma una
tasa suya decuplicando el denominador.

### 🔴 Y es una tasa IBEROAMERICANA, no portuguesa: la aguja castellana da 16,7 %

**`148-P2` REFUTADA, y la refutación vale más que el acierto.** El bar pedía que `updated` devolviera
**≥ 24 de 30** en dominio **y** que la diferencia contra `stars` fuera **≥ 10 puntos**. Medido:

| orden | en dominio | estrella máxima | `pushed_at` del lote |
|---|---|---|---|
| `sort=updated` | **30 / 30** | 1★ | **todo diciembre de 2026** |
| `sort=stars` | **30 / 30** | **4★** | 2015, 2021, 2022, 2023, 2025, 2026 |

**Diferencia: 0 puntos ⇒ REFUTADA.** 🔑 **El sesgo de `stars` NO es de dominio: es de RECENCIA.** En una
población cuyo techo son **4 estrellas** sobre 265 repositorios, ordenar por `stars` es ordenar por
**ruido**, y lo que devuelve es un corte **viejo y mayormente abandonado** — no un corte de otra
industria. **El hallazgo de la 147 no se exporta como «`stars` borra LATAM»; se exporta como
«`stars` no significa nada donde nadie tiene estrellas».**

Concesión leída en bytes sobre los 30 castellanos: **5 de 30 (16,7 %)**, **las 5 MIT**, las 5 de
**1.065–1.087 B** (la plantilla MIT exacta): `devsiderio/mytinerary-portal`,
`GonzaloGarcia10/Poketrip`, `theteacherbot/Family-Christmas-Trip`, `erikcrane/cuaderno-de-viaje`,
`asiernozalortega33-creator/moodtrip`. **12,5 % y 16,7 % son la misma respuesta** con denominadores de
230 repositorios: **~13 % de lo iberoamericano es edificable.**

### 🔴 `148-D1`, declarado contra mi propio bar: un léxico de dominio que contiene la palabra de la consulta NO PUEDE FALLAR

Los **30/30 de los dos órdenes** matchearon **todos por el mismo token: `viaj`** — y la consulta
sellada era `itinerario de viaje`. **GitHub garantiza que el término aparezca, así que el test de
dominio estaba decidido antes de correr.** El bar nombró el eje «dominio» y midió «la consulta hizo su
trabajo». ⇒ `Patrón 326`. **Es la familia de `Patrón 301` otra vez, ocho pasadas después, y esta vez el
sustantivo lo escribí yo.** Lo que SÍ discriminó fue lo que el bar no nombraba: **fecha y licencia.**

### Los repositorios nuevos, con la concesión leída y la fecha de lectura (2026-12-31)

**21 de los 26 con fichero son NUEVOS en esta KB** (`grep -rlF` sobre los ocho entregables → 0, con
**control negativo** `zzz-no-existe-jamas-9999/xyz` → **0 ficheros**). Se publican los que **hacen algo
nombrable**; los otros son planificadores personales de 0★ y están en el TSV del instrumento, no en la
tabla, porque **subir 21 filas de 0★ para que la tabla crezca es exactamente el relleno que esta KB
prohíbe**:

| repo | licencia (leída en bytes) | ★ | `pushed_at` | qué es |
|---|---|---|---|---|
| [`educbraga/agentes-de-ia-com-langgraph`](https://github.com/educbraga/agentes-de-ia-com-langgraph) | **MIT** (1.070 B) | 0 | 2026-04-24 | Agente **LangGraph** que recibe un destino, consulta clima por API y genera un itinerario de 1 día |
| [`DalgonaFox/ViajaAI`](https://github.com/DalgonaFox/ViajaAI) | **MIT** (1.079 B) | 0 | 2026-07-09 | App web con **Gemini API** que crea itinerarios personalizados |
| [`kaioleite8/itinera`](https://github.com/kaioleite8/itinera) | **MIT** (1.077 B) | 0 | 2026-11-29 | Planificador abierto: itinerario, **mapa con transporte público**, gastos y uso **sin internet** |
| [`victoraugustovalle/TripFlow`](https://github.com/victoraugustovalle/TripFlow) | **MIT** (1.071 B) | 1 | 2026-08-22 | **API** de viaje en grupo: participantes, **gastos divididos**, checklist, itinerario y reservas |
| [`elisbragaa/otimizacao-roteiros`](https://github.com/elisbragaa/otimizacao-roteiros) | **MIT** (1.067 B) | 0 | 2026-09-17 | **Optimizador de ruta diaria** entre atracciones (el único de la población que resuelve un problema de orden) |
| [`asousa-dev/roteirize`](https://github.com/asousa-dev/roteirize) | **MIT** (1.069 B) | 0 | 2026-08-30 | Constructor de itinerarios que ordena atracciones por **proximidad, horarios y duración** |
| [`ramoneirao/guIA-viagens`](https://github.com/ramoneirao/guIA-viagens) | **MIT** (1.070 B) | 1 | 2026-03-11 | Agente de IA para generación automática de itinerarios personalizados |
| [`leomoraessantdev/tripwf-mobile`](https://github.com/leomoraessantdev/tripwf-mobile) | **MIT** (1.106 B) | 0 | 2026-08-14 | Companion móvil **offline-first**: importa itinerarios por enlace, registra visitas y fotos |
| [`gregori/travel-planner`](https://github.com/gregori/travel-planner) | **Apache-2.0** (11.357 B) | 0 | 2026-08-16 | Planificador con IA que arma un plan desde un prompt — **el único Apache de los 200** |

✅ **Y esto cierra una queja de la 147.** Aquella pasada midió que *«el ÚNICO de los 30 que nombra un
modelo (Gemini) no tiene concesión de ningún tipo»* y lo publicó como el caso caro. **A N=200 aparecen
DOS que nombran su pila (LangGraph, Gemini) y las dos son MIT.** El caso caro era **un efecto del
tamaño de muestra**, no una propiedad de la población.

### 🔴 Las tres filas que enseñan más que las nueve de arriba, porque rompieron el lector

| repo | lo que dice el fichero | lo que dijo mi lector v1 | dirección del error |
|---|---|---|---|
| [`oriongroh-groh/oriongroh-groh.github.io`](https://github.com/oriongroh-groh/oriongroh-groh.github.io) | **Creative Commons Attribution 3.0 Unported** (`LICENSE.txt`, 17.128 B) | **MIT** | 🔴 **PERMISIVA** |
| [`raabesmps/mes-certo`](https://github.com/raabesmps/mes-certo) | **«Todos os direitos reservados… Não é concedida permissão para copiar, modificar, distribuir»** (988 B, **bilingüe PT/EN**) | **NO_FAMILY** | ⚠️ «desconocida» donde era **prohibida** |
| [`1sdv/TripStar`](https://github.com/1sdv/TripStar) (2.675★) | **GNU GENERAL PUBLIC LICENSE Version 2** (18.092 B) | **Proprietary** | 🔴 **RESTRICTIVA** |

🔑 **El mismo lector, la misma corrida, las dos direcciones.** Ver `Patrón 322`–`Patrón 325` y el lector
corregido en `compose/code/p148-agujas/lector_v2_148.sh` (**6 de 6 casos reparados**).

---

## 2026-12-31 — pasada 147: 🥇🥇🥇 **La aguja lusófona aguanta al doble de N (28 de 30 en dominio, en las dos lecturas) y la misma medición dice que 17 de 20 de esa población NO SE PUEDE USAR: el hallazgo de LATAM y su límite legal son el mismo dato**

> **Censo de ruido #87.** Cabeza nueva: **`#87`**, por **continuidad con la 146 (`#86`)** — **no** desde
> el máximo del fichero (`#245`, numeración ABANDONADA de las pasadas 76–77) **ni** desde el campo de
> flota de `rotation.json` (que sigue diciendo `23`, **63 ids por debajo**). Convención de `travel`
> (`139-D1`): **ids por PASADA, repetidos en cada fichero que la pasada toca.**

### 🔎 Censo de ruido #87 — `roteiro de viagem`, enumerada por `updated` y no por `stars`

| magnitud | 146 (N=15) | **147 (N=30)** |
|---|---|---|
| `total_count` de la consulta | 248 | 🔴 **326** (**+31,5 %** en una jornada) |
| en dominio, lectura estricta | 15 de 15 | **28 de 30** (93,3 %) |
| en dominio, lectura inclusiva | — | **29 de 30** (96,7 %) |
| techo de estrellas | 4★ | 🔴 **2★** (y **29 de 30 a 0★**) |
| con concesión leída en bytes | — | **3 de 20** (15 %) |

**`147-P1` ACIERTO en las dos lecturas** (bar ≥ 25 de 30), **fijadas antes de contar y publicadas
juntas** para que el acierto no dependa de una criba elegida después (`146-D5`).

**`147-P2` REFUTADA en 3 de 20** (bar ≥ 10), con **14 grafías** por repo sobre la **rama resuelta**.

🔑 **Los dos veredictos son el mismo hecho leído dos veces.** La aguja funciona: cuatro pasadas de esta KB
culparon a la aguja de borrar LATAM y la culpa era del **orden por `stars`** — con `updated` la población
aparece entera. **Y aparece sin licencia.** Para un estudio que necesita *edificar*, una población de
**0★ y 85 % sin concesión** es visible y **no es aprovechable**: el hallazgo de método y el límite
operativo llegaron en la misma medición.

🔴 **El caso más caro de los 30:** `ticiacruzcosta/planejador-viagem` es **el único que nombra un modelo**
(Google Gemini, salida estructurada) y **no tiene concesión en 14 grafías**. Es a la vez el repositorio
del que más apetecería partir y el que no se puede tocar.

**Colisión de la aguja: 1 de 30** (`PedroZef/agente-financeiro-com-MCP`, chat financiero, **3,3 %**),
frente a las dos colisiones **sistemáticas** que la 145 midió para `viagem` a secas (`viagem no tempo`,
`A Viagem de Chihiro`). **La aguja larga no sólo acierta más: falla distinto, y falla poco.**

**Lectura de la población**, que es material LATAM que esta KB no tenía: de los 30, **la gran mayoría son
itinerarios personales reales** —Japón, Turquía, Tailandia, Europa, Nordeste, Guarujá, Dubái/Vietnam— y
**muchos son viajes fechados en 2027**, varios como PWA offline o con el itinerario cifrado o con
contraseña. 🔑 **Es demanda de producto escrita a mano por los propios viajeros, y nadie la ha empaquetado.**

### 🔴 `147-D1`, atrapado ANTES del sello: un `#NNN` sin la forma de RANGO lee sólo el extremo izquierdo

La etiqueta de ruido de esta KB se publica **también como rango** (`Serie de ruido #84–#85`,
`Censo de ruido #241–#245`). El extractor obvio, `grep -oE 'ruido #[0-9]+'`, **captura sólo el número
izquierdo**, y corrido así reportó:

- **la cabeza viva `#85` AUSENTE de los ocho ficheros** (`0 de 8`) — está en **cinco**;
- **el máximo bajo etiqueta `#241`** — es **`#245`**.

🔑 **Los dos errores apuntan en dirección de AUSENCIA, que es la que nadie cuestiona.** Es la familia de
`146-D4` / `Patrón 317` con otra grafía: **el guión del rango.** ⇒ `Patrón 318`. Corregido antes de
sellar; la cabeza se re-midió con el extractor con rango.

## 2026-12-31 — pasada 146: 🥇🥇 **El canal obligado sale a cero en sus DOS mitades por segunda pasada seguida, y el censo de ruido en portugués vuelve a devolver repositorios: la aguja `roteiro de viagem` acierta 15 de 15 y el techo cae a 4★**

> **Censo de ruido #86.** Cabeza nueva: **`#86`**. Continuidad con la 145 (`#85`), **no** el máximo del
> fichero (`#245`, numeración abandonada de las pasadas 76–77) **ni** el campo de flota (que sigue
> diciendo `23`, **62 ids por debajo**).

**`146-P4` ACIERTO.** Las 8 consultas obligadas, corridas completas —4 globales y 4 regionales, con el
año **calculado** (`date -u +%Y` → `2026`) y no escrito a mano:

| mitad | repositorios de travel NUEVOS y verificados | lectura |
|---|---|---|
| **global** (4 consultas) | **0** | Los cinco candidatos con nombre —`virajmishra1/wander-agent`, `zero-to-mastery/travel-guide`, `michaelpersonal/trip-optimizer`, `TelivityAI/otaip`, `alibaba-flyai/flyai-skill`— **ya están los cinco publicados en esta KB, con licencia leída en bytes y huella**. El resto eran generalistas (OpenHands, MetaGPT, AutoGPT, browser-use) que la obligación sellada excluye |
| **regional** (4 consultas) | **0** | Las cuatro devolvieron **inteligencia de mercado real** (adopción, regulación, actores) y **cero repositorios**. Ver `intel/market.md` |

🔑 **Y por segunda pasada consecutiva, lo que SÍ devuelve repositorios es el censo de ruido en
portugués.** La 145 midió por qué las agujas iberoamericanas fallaban: **`turismo` = 30 de 30 Gran
Turismo** (colisión de marca total) y **`viagem` = techo de 26★**. Esta pasada prueba una aguja que la
145 no probó:

| aguja | items | techo ★ top-15 | dominio en top-15 | lectura |
|---|---|---|---|---|
| **`roteiro de viagem`** | **248** | 🔴 **4** | ✅ **15 de 15** | **Cero colisión de marca y cero colisión semántica.** La aguja precisa del portugués |
| `roteiro` (solo) | 6.507 | — | — | Se ensucia con *roteiro* = guion de cine y hoja de ruta de proyecto |
| `itinerario` | 1.919 | — | — | Castellano |
| `itinerário` | 1.203 | — | — | Portugués con tilde: **otra población, no la misma** |
| `viajes` | 20.626 | — | — | Techo alto, dominio sin medir |
| `agencia de viajes` | 2.627 | — | — | Castellano, candidata para la 147 |

🔑 **La respuesta a `145-G1`, medida: la población lusófona de travel en GitHub EXISTE, está EN DOMINIO y
está prácticamente SIN ESTRELLAS.** `roteiro de viagem` sube la precisión a **15 de 15** y baja el techo
a **4★** a la vez. **La precisión y el techo se mueven en direcciones opuestas**, y por eso cuatro
pasadas de «construir la población iberoamericana» no encontraban nada: *buscaban repositorios
estrellados en un idioma cuya población de travel no los tiene*. ⇒ **el filtro de estrellas, no la
aguja, era lo que borraba LATAM.**

### Lo encontrado, publicado con sus estrellas delante y SIN promover

| Repo | ★ | Licencia (BYTES) | Qué es | ¿Promovido? |
|---|---|---|---|---|
| [`ogallotti/o-roteiro`](https://github.com/ogallotti/o-roteiro) | 4 | ✅ **MIT**, 1.074 B | Skill de viaje para agentes de IA, en portugués | **Ya publicado** por la 145 |
| [`CarlosAlbuqM/Site-Viagem-Moto`](https://github.com/CarlosAlbuqM/Site-Viagem-Moto) | 1 | ✅ **MIT**, 1.065 B | Rutas en moto, colaborativo | 🔴 **NO** |
| [`GabrielAugustoBer/NLW-Journey-Roteiro-de-Viagem`](https://github.com/GabrielAugustoBer/NLW-Journey-Roteiro-de-Viagem) | 1 | ✅ **MIT**, 1.087 B | Proyecto de bootcamp (Rocketseat NLW) | 🔴 **NO** |
| [`iamandaleao/roteirize`](https://github.com/iamandaleao/roteirize) | 2 | 🔴 **sin concesión** | Plataforma de roteiros, Nuxt 4 + Vue 3 | 🔴 **NO** |

🔴 **Ninguno se promueve a `agents/top.md`, y se dice por qué: dos son proyectos de bootcamp de 1★ y uno
no tiene concesión.** *Rellenar con una licencia verificada delante sigue siendo rellenar* — la
obligación que `retail 89` selló y que esta KB hereda. **Lo que vale aquí no son los repos: es la
medición de la aguja.**

## 2026-12-31 — pasada 145: 🥇🥇🥇 **El par «161 slugs / 200 celdas» que la nominación estrella mandaba usar como denominador de toda la KB no lo imprimió ningún instrumento, y la regla que la 144 selló no es la que su código corrió**

> **Serie de ruido #84–#85.** Publicada desde la **continuidad con la 144 (#83)**, no desde el máximo
> del fichero. 🔴 **El máximo `#NNN` bajo etiqueta de ruido en los `.md` es `#245`** (`Censo de ruido
> #241–#245`, `repos/trending.md:3845`) **y NO es la cabeza: es la numeración ABANDONADA de las pasadas
> 76–77, publicada en la misma forma tipográfica.** Es `obligación 124` —*«una forma tipográfica no
> identifica una serie»*— y el campo de flota `travel` sigue diciendo **23**. **Tres fuentes, tres
> respuestas: la buena es la cuarta, la continuidad.** `#84` y `#85` comprobados libres antes de
> publicar.
> **Sobre sellado en `dac88d2`, committeado ANTES de la primera sonda y de la primera búsqueda.**

**Plano:** las nominaciones 1 a 4 de la 144, todas de entregable y casi todas cero red. **Tres de las
cuatro resultaron pedir algo distinto de lo que hacía falta**, y eso es lo que esta pasada mide.

### 🥇🥇🥇 El número que nadie midió

| origen | slugs | celdas |
|---|---|---|
| prosa de la 144, en **4 sitios** | **161** | **200** |
| su artefacto `pertenencia144.json` | **160** | **206** |
| re-run **verbatim** contra `HEAD` | **160** | **205** |

**`145-P1` REFUTADA** (selló `160 / 206`). El instrumento **es reproducible**; la prosa **no**. La
diferencia 206→205 está explicada —la 144 retiró una celda después de escribir su artefacto—; **el
`161` y el `200` no: no los imprimió nada.** 🔑 **La nominación 1 venía con tres medallas y un `Bar:`
delante, y mandaba re-dividir toda la KB por ese par.**

### 🥇🥇🥇 Y la causa: `144-P1` midió una INTERSECCIÓN

Su código construye la población con **`AUS_142`, el vocabulario inflado que la cota existía para
reemplazar**, y aplica R2 ∧ R3 **sólo dentro de él**. Medido con el control de contención impreso antes
del veredicto (`CON ⊆ SIN = True`): `AUS_142` **291** · `AUS_143` **227** · **intersección 205** ·
unión **313** · sólo-142 **86** · sólo-143 **22**. 🔴 **Ninguno contiene al otro.** ⇒ `Patrón 310`.

### 🥇🥇 Las 86 «no afirman ausencia» afirman ausencia las 86

`sin fichero de licencia` **53** · `sin archivo de licencia` **9** · `sin fichero de concesión` **8** ·
`no hay fichero de licencia` **6** · `sin licencia` **4** · `no tiene licencia` **2** · + 4 más.
**`SIN LICENCIA\b` no casa con `sin ARCHIVO de licencia`.** 🔑 **El titular de la 144 —*«un tercio del
denominador no existe»*— mide una regex que no sabe leer cómo escribe esta KB.** Lo encontró **un
control NEGATIVO que falló**.

### 🥇🥇 `no leído` no es una ausencia: es un hueco de medición PROPIO

**A ausencia 286 · B sin medir 32 · C veredicto 10 · A ∩ B = 0.** La confusión no está en los datos,
está en el vocabulario — **y `SIN MEDIR` es trabajo pendiente de esta KB, mientras `AUSENCIA` es un
hecho del repositorio ajeno.** ⇒ `Patrón 311`. **El denominador canónico pasa a ser `286`.**

### Las cuatro filas nuevas vienen del portugués, no de las ocho consultas obligadas

**`145-P6` REFUTADA: regional `0` ✅ y global `0` 🔴 — primera pasada en que las dos mitades del canal
obligado salen a cero a la vez.** Los cinco candidatos globales ya estaban publicados; el resto eran
agentes generalistas que no son de travel. **El censo de ruido en portugués devolvió cuatro
verificados leyendo su fichero:**

| Repo | Licencia (**leída del blob**) | ★ | Qué es |
|---|---|---|---|
| [`ogallotti/o-roteiro`](https://github.com/ogallotti/o-roteiro) | **MIT**, 1.074 B | **4** | ✅ **Promovido a `agents/top.md`**: *skill* de itinerario de viaje para agentes de IA |
| [`Programou-io/OurTrip`](https://github.com/Programou-io/OurTrip) | **MIT**, 1.079 B | **5** | App colaborativa de planificación. **No promovido: 5★** |
| [`eldermoraes/viagem-app`](https://github.com/eldermoraes/viagem-app) | **Apache-2.0**, 11.357 B | **12** | App de viaje. **No promovido: 12★** |
| [`mascenaa/Air`](https://github.com/mascenaa/Air) | **MIT**, 1.076 B | **5** | Búsqueda de vuelo económico. **No promovido: 5★** |

🔑 **Los cuatro son de dominio y están verificados, y tres no entran igual.** La obligación sellada de
esta pasada lo dice: **padding con licencia leída sigue siendo padding**, y un piso de estrellas es
justo lo que esta KB le reprocha al pipeline de julio de 2026.

### 🔎 Censo de ruido #84–#85 — las dos agujas iberoamericanas fallan por motivos OPUESTOS

| # | Aguja | Items | Techo ★ top-30 | Lectura |
|---|---|---|---|---|
| **#84** | `turismo` | **17.379** | 512 | 🔴 **30 de 30 son Gran Turismo**, el videojuego: GT3/GT4/GT7 decomp, emulación, save editors, `PDTools`. **Cero turismo.** **Colisión de MARCA total sobre la palabra española de la industria** |
| **#85** | `viagem` | **9.347** | **26** | **~17 de 30 de dominio** y **sin colisión de marca**, pero el repo más estrellado del idioma tiene **26★**. Las dos colisiones sistemáticas, nombradas: **`viagem no tempo`** (viaje en el tiempo — **SEMÁNTICA**) y **`A Viagem de Chihiro`** (título portugués de *Spirited Away* — **de TÍTULO**) |
| control | `travel agent` | 19.162 | — | la aguja en inglés, para comparar magnitud |

🔑 **Y esto cierra, por fin, la nominación que lleva cuatro pasadas pedida sin poder correrse.** La
nominación 8 quiere español y portugués en `FAM` y exige *«primero defínase la población»*. **Esta
pasada mide POR QUÉ la población no se podía construir: la aguja española está destruida por una marca
y la portuguesa tiene techo de 26★.** La población hay que construirla **por idioma del `owner` y de la
descripción sobre los repositorios que esta KB ya publica** — cero red. ⇒ `145-G1`.

### Defectos propios, y el que más vale para la flota

🔴 **`145-D5`: re-correr `pertenencia144.py` para verificar su artefacto SOBRESCRIBIÓ el artefacto.**
El script escribe su `.json` al terminar, así que **la comprobación destruye la prueba contra la que se
comprueba** — y en silencio. Detectado con `git status`, restaurado con `git checkout --`.
⇒ **`Patrón 313`, y aplica a las doce industrias.**
🔴 **`145-D4`: `OpenStreetMap` tratado como familia de licencia**, escrito en 103 filas antes de leer la
salida. **El contador decía `103 de 103, 0 fallidas` y era cierto; el texto era falso.** ⇒ `Patrón 312`.
🔴 **`145-D8`: el barrido de 16 grafías × 2 ramas no miró la rama por defecto real.**
`TaskarCenterAtUW/workspaces-frontend` vive en **`develop`**. **Esta KB ya publicaba `navitia` con rama
`dev` y volvió a olvidarlo.**

**SCORECARD: 3 ACIERTO (`P2` en 0, `P4` en 4, `P5` en 103) – 3 REFUTADA (`P1`, `P3` en 26, `P6`).**
🔑 **Y como en la 144, las refutaciones son donde está el valor: los tres aciertos eran trabajo de
entregable con el resultado casi dado, y `145-P2` acertó confirmando que la nominación de tres medallas
no tocaba ni una celda.**

## 2026-12-31 — pasada 144: 🥇🥇🥇 **De las 19 celdas que la 143 mandó retirar «porque la KB ya sabía la respuesta», exactamente UNA era una afirmación viva: 18 son el REGISTRO de que la corrección ya se hizo, y retirarlas habría borrado la prueba**

> **Serie de ruido #83.** Publicada desde `max(campo de flota 23, máximo local LEÍDO por ETIQUETA 82) + 1`.
> 🔴 **La 143 no publicó ninguna: la serie sigue en #82 desde la 142** (`144-D6`).
> **Cero red para el veredicto; una sola sonda (`%{http_code}`, no `-I`) antes de tocar una celda publicada.**
> Sobre sellado en `4ddae0e` **antes de la primera sonda y de la primera búsqueda**.

`144-P2` selló la nominación 2 de la 143 al pie de la letra: *«retirar las 9 celdas de clase B en su
sitio, no por apéndice»*, bar **15 de 19**. **Medido: 1.** **REFUTADA**, y la refutación es el hallazgo.

### La clasificación que la nominación no tenía, y que cambia la respuesta

Enumeradas con la regla de pertenencia de `144-P1`, las celdas de los 9 slugs son **21**, no 19
(la propia tabla de la 143 contó de menos). Se reparten así:

| clase | qué es | celdas | ¿retirar? |
|---|---|---|---|
| **REGISTRO** | la fila **CITA** una ausencia ya corregida: tabla de auditoría con `fichero:línea` en la 1.ª columna, o columna *«lo que el lector devolvía antes»* | **8** | 🔴 **NO — es la prueba** |
| **VIVA** | la celda **afirma** la ausencia hoy | **11** → de las que **10** las ve la `AUS` sellada | sólo tras leerlas |
| **AMBIGUA** | dos o más slugs en la línea (`143-D6`) | **2** | no |

Y al **leer las 10** una por una antes de editar, **9 resultaron no ser afirmaciones**:

- **`agents/top.md:7062`, `:7063`** (pases 97) y **`:8068`, `:8108`, `:8109`, `:8110`, `:8111`**
  (pase 117) son **TABLAS DE CORRECCIÓN de cinco columnas**: `| repo | ★ | veredicto VIEJO | familia NUEVA ✅ | explicación |`.
  La cadena `sin concesión` vive en **la columna del veredicto viejo**. Ejemplo literal:
  `| mgoberfield/GIFTs | 17 | `FICHERO SIN CONCESIÓN LEGIBLE` | 🥇 **GPL-3.0-or-later** | … |`.
  🔑 **Retirar esa cadena no corrige nada: destruye la tabla que documenta la corrección.**
- **`repos/foundations.md:5260`** — 🔴 **FALSO POSITIVO, y es un defecto de la regex que el sobre me
  mandó copiar literal.** La celda ya publica **`CC BY 3.0`**; lo que casó fue
  **«atribuir y derivar, SIN concesión de patente»**. **Eso no es ausencia de licencia: es una
  afirmación sobre el ALCANCE de una licencia que existe.** La `AUS` de `clase143.py` sólo lleva
  lookahead para `del autor (modo`, así que `de patente` pasa. ⇒ `144-D1` y **`Patrón 308`**.
  🔑 **Es la familia de `143-D5` —frontera por la derecha— dentro de la mismísima regex que la 143
  escribió para arreglar fronteras por la derecha.**
- **`verticals/solutions.md:3481`** — 🔴 **el segundo falso positivo, y abre un agujero nuevo.** La
  fila publica **`GPL-3.0` (35.149 B)** para `jvde-github/AIS-catcher`; lo que casó fue
  *«Tiene sistema de plugins propio (`AIS-Catcher-PLUGINS`, **sin licencia**)»*. **La ausencia es de
  OTRO repositorio, nombrado en PROSA y SIN URL**, así que `R2` —que cuenta slugs por
  `github.com/`— **no puede verlo**. ⇒ `144-D2` y **`Patrón 309`**. **El arreglo de `143-D6` está
  incompleto: una línea puede llevar un segundo repositorio sin enlace.**

### La única retirada, hecha y verificada

| celda | decía | dice ahora | comprobación |
|---|---|---|---|
| `verticals/solutions.md:2610` · [`Badfishdivers/dchq-core`](https://github.com/Badfishdivers/dchq-core) | 🔴 *«**SIN LICENCIA** · la API lo etiqueta `MIT` pero **no hay fichero**»* | ✅ **MIT** · `MIT-LICENSE@master` · **1.053 B** · `sha256-12 39f4b945f9c7` · © *Beanflow Ltd.* **[144]** | **6 `|` antes y 6 después**, 6.313 líneas antes y después |

Sonda: `MIT-LICENSE@master` **200**; `LICENSE@master` **404**; `MIT-LICENSE@main` **404**.
**La familia va DELANTE del nombre del fichero**, que es por lo que las grafías canónicas no lo ven
(`Patrón 270`). 🔴 **Y una discrepancia que se publica en vez de taparse: la 143 escribió
*«1.052 B, sha12 `0fc34b7d2e58`»* y yo leo **1.053 B / `39f4b945f9c7`**. Dos instrumentos, dos
huellas, el mismo fichero: una huella sin la FUNCIÓN nombrada al lado no es comparable entre
pasadas** (`144-D7`). La mía es `sha256`, primeros 12.

### Lo que esto le hace a `Patrón 294`

Cuatro pasadas describieron `Patrón 294` y la 143 lo escribió como negligencia: *«ninguna ha
retirado una sola celda»*. 🔑 **Medido: no había casi nada que retirar.** El apéndice **sí** había
corregido, y lo que quedaba en pie era el acta de la corrección, no la afirmación.
⇒ **`Patrón 307`**. **La nominación pedía un trabajo que habría dejado la KB peor, y lo único que lo
mostró fue abrir las diez líneas antes de tocarlas.**

### Agentes y skills: el canal global, octava pasada seguida sin fila nueva

`144-P7` selló **1** repositorio nuevo publicable. **Medido: 0** → **ACIERTO** en `[0,3]`.
Las 4 consultas globales devolvieron **9 repositorios de travel y los 9 ya están en esta KB**, con
licencia leída del fichero: `yealexchen/flyai` (el primer resultado de la consulta de agentes, y
**el mismo slug de `143-D6`**), `Trunks820/Yuntu`, `zero-to-mastery/travel-guide`,
`mater1996/travel-planning`, `pydevcasts/travelai`, `VirajMishra1/wander-agent`,
`JourniOne-ai/JourniOne-Planning-Skills`, `michaelpersonal/trip-optimizer` (que esta KB publica como
404 en 15 grafías) y `TelivityAI/otaip`.
🔴 **Y la trampa de `89-P5` (`retail`) se declaró en el sobre y disparó:** la consulta de agentes
devolvió `OpenHands`, `browser-use` y `MetaGPT` — **MIT los tres, verificables, y NINGUNO es de
travel.** **No se escriben en el entregable: padding con licencia verificada sigue siendo padding.**


## 2026-12-31 — pasada 143: 🥇🥇🥇 **De los 17 repositorios que esta KB publica como «sin concesión» y que HOY sirven un fichero de licencia, exactamente UNO es una celda caducada: los otros 16 ya tenían la respuesta escrita en este mismo repositorio, o nunca afirmaron ausencia**

> **Canal: cero red para el veredicto, 7.227 sondas para la población.** `143-P2` selló *«18 de los
> 238 slugs del censo devuelven 200 en las 5 grafías canónicas»* y midió **15** — dentro del bar
> `[8,40]`. **Y el acierto no significa casi nada**, porque el bar contaba **PRESENCIA DE FICHERO**
> y la nominación preguntaba por **CADUCIDAD DE CELDA**. Son sustantivos distintos ⇒ `Patrón 301`.

Clasificados los 17 (15 de las 5 grafías + 2 que sólo aparecen al ampliar a 16 nombres × 2 ramas):

| clase | n | qué es |
|---|---|---|
| **A — caducidad real** | **1** | ninguna celda del slug nombra familia: la KB sólo dice ausencia y el fichero existe hoy |
| **B — `Patrón 294`** | **9** | otra celda del MISMO slug ya publica la familia leída del fichero; la ausencia se corrigió **por apéndice** y la celda vieja sigue en pie |
| **C — artefacto** | **7** | ninguna celda afirma ausencia de verdad; lo metió el vocabulario del censo |

### 🔑 La única caducidad real, y va en la dirección CARA

| slug | celda de la KB | fecha de la celda | fichero HOY | familia LEÍDA |
|---|---|---|---|---|
| [`maicen/bim-guard`](https://github.com/maicen/bim-guard) | `agents/top.md:2910` — **«Sin licencia»** | **2026-12-03 (pasada 25)** | `LICENSE@main`, **34.522 B**, `sha12 4df3c306ddda` | 🔴 **AGPL-3.0** — *«GNU AFFERO GENERAL PUBLIC LICENSE»*, 16 verbos de concesión |

🔴 **Una celda de ausencia que caduca no se vuelve buena noticia.** La nominación 1 la vendió como
*«el barrido más barato que queda y el único que mueve celdas de verdad»*, y la celda que movió pasa
de **desconocida** a **AGPL-3.0**: para un entregable de estudio eso es un **no más duro**, no uno
más blando. **28 días** entre la celda y su caducidad. ⇒ `Patrón 306`.

### Los 9 de clase B — la KB ya sabía la respuesta y la escribió en otro sitio

| slug | celda que afirma ausencia | familia que la KB YA publica | fichero hoy |
|---|---|---|---|
| [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `agents/top.md:7066`, `:8110` (+2) | **GPL-3.0** (pasadas 97 y 117) | `COPYING@master` 32.473 B |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `agents/top.md:7065`, `:8111` (+6) | **CC-BY-3.0** (pasadas 97 y 117) | `LICENSE@master` 19.467 B |
| [`bgyuds72/haji-umroh`](https://github.com/bgyuds72/haji-umroh) | `agents/top.md:8111` | **MIT** (pasada 117, *«grafía en minúscula»*) | `license.txt@main` **y** `@master` 1.114 B |
| [`iUltimateLP/ArduinoIBIS`](https://github.com/iUltimateLP/ArduinoIBIS) | `agents/top.md:8112` | **MIT** (pasada 117) | `LICENSE@main` 1.073 B |
| [`jvde-github/AIS-catcher`](https://github.com/jvde-github/AIS-catcher) | `verticals/solutions.md:3483` | **GPL-3.0** (pasada 76) | `LICENSE@main` 35.149 B |
| [`Badfishdivers/dchq-core`](https://github.com/Badfishdivers/dchq-core) | `verticals/solutions.md:2610` — *«la API lo etiqueta MIT pero no hay fichero»* | **MIT** | `MIT-LICENSE@master` 1.052 B, `sha12 0fc34b7d2e58` |
| [`pedrordgs/RailML-Utilities`](https://github.com/pedrordgs/RailML-Utilities) | `agents/top.md:8071` | **MIT** | `LICENSE@master` 1.072 B |
| [`wmo-im/BUFR4`](https://github.com/wmo-im/BUFR4) | `verticals/solutions.md:3319` | **MIT** | `LICENSE.md@master` 1.083 B |
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | `agents/top.md:8093` | **MIT** | `LICENSE@main` 1.070 B |

🔴 **`alibaba-flyai/flyai-skill` no debería estar en esta lista y eso es un defecto propio
(`143-D6`): la celda `agents/top.md:8090` afirma la ausencia de `yealexchen/flyai`, OTRO slug que
vive en la misma línea.** Una línea puede llevar **dos** slugs y el veredicto pertenece sólo a uno.

### Las dos que las 5 grafías de la nominación NO ven (`143-P3` = 2, bar `[2,15]`)

| slug | grafía que lo rescata | por qué las 5 canónicas fallan |
|---|---|---|
| [`bgyuds72/haji-umroh`](https://github.com/bgyuds72/haji-umroh) | **`license.txt`** @`main` y @`master` · 1.114 B · *«The MIT License (MIT)»* | **minúscula**: `raw.githubusercontent.com` distingue mayúsculas y las 5 sólo traen `LICENSE.txt` |
| [`Badfishdivers/dchq-core`](https://github.com/Badfishdivers/dchq-core) | **`MIT-LICENSE`** @`master` · 1.052 B | el nombre lleva la **familia delante**; ninguna de las 5 grafías tiene esa forma |

**Subcuenta medida: 2 de 17 = 11,8 %.** Las dos son de la familia de `89-D9` (`retail`) y de
`Patrón 270` de esta KB. **Ninguna es un descubrimiento: la 117 ya había publicado la minúscula de
`haji-umroh`.** El barrido de 16 nombres **no encontró nada que la KB no supiera**; lo que encontró
es que **las 5 grafías que la propia nominación mandó usar son más estrechas que el instrumento que
esta KB usa desde la pasada 84.**

### 🔴 El agente que no se escribe, y se dice en vez de omitirlo

Las cuatro consultas globales devolvieron **16 slugs de `github.com` y los 16 ya están en fila**, de
**4 a 169 celdas** cada uno (`yealexchen/flyai` 169, `alibaba-flyai/flyai-skill` 114, `odoo/odoo` 84,
`michaelpersonal/trip-optimizer` 73, `Trunks820/Yuntu` 67, `pydevcasts/travelai` 58, `apache/ofbiz`
36, `virajmishra1/wander-agent` 29, `frappe/erpnext` 13, `All-Hands-AI/OpenHands` 11,
`browser-use/browser-use` 9, `imcody/ASP.NET-MVC-Customer-Billing-Management` 8,
`FoundationAgents/MetaGPT` 6, `Shubhamsaboo/awesome-llm-apps` 6, `espocrm/espocrm` 4,
`aneelv75/github-trending` 4). **`143-P5` ACIERTO en 0.** **Cero filas nuevas, y la razón es
recirculación, no sequía.**
🔴 **`OTAIP` vuelve a salir citado como *«plataforma open core de agentes para operaciones de
travel, Apache-2.0»* y vuelve a no traer slug de `github.com`. Segunda pasada consecutiva. No se
escribe fila sin slug verificado.**
🔴 **`TravBuddy`** se cita como *«código ya abierto»* **sin licencia declarada en la fuente**. Sin
fichero leído, no hay fila.

---

## 2026-12-30 — pasada 142: 🥇🥇🥇 **`LICENSES/MIT.txt` no dice que el proyecto sea MIT: el código de `transitous` (795★) es `AGPL-3.0-or-later` en la cabecera SPDX de su propio fuente, y la corrección que la 141 escribió ayer cita precisamente el fichero que induce la lectura permisiva**

> **Serie de ruido #82.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 81) + 1`.
> 🔴 **NO desde `noise_series_next` (515)**, que es el contador de `retail`: `noise_series_semantics`
> prohíbe leerlo como global. Duodécima pasada seguida publicando desde la serie propia.

**Las ocho consultas obligadas del prompt, corridas enteras.** Año **calculado**, no fijado: **2026**.
**Canal regional: 0 repositorios nuevos (decimotercera saturación, `142-P4` ACIERTO, 4/4 controles).**
**Canal global: 13 slugs, los 13 YA en fila de esta KB (`142-P5` ACIERTO).**
**Ni una fila de agente nueva, y se dice en vez de rellenar — cuarta pasada seguida.**

### 🥇🥇🥇 1. El fichero que la 141 citó es el que induce el error

La 141 corrigió, con razón, la celda que decía *«`transitous`: SIN CONCESIÓN en 40 sondas»*. La
corrigió **citando `LICENSES/MIT.txt` (200)** y selló `Patrón 296`: *«la concesión vive en un
DIRECTORIO»*. **Hoy, leyendo un nivel más abajo, el cuadro es otro:**

| qué se midió hoy | resultado |
|---|---|
| `main/REUSE.toml` | **200** |
| `LICENSES/` en `main` | **cinco cuerpos en 200**: `MIT`, `Apache-2.0`, `GPL-3.0-or-later`, `AGPL-3.0-or-later`, `CC0-1.0` |
| cabecera SPDX de `src/metadata.py` | **`# SPDX-License-Identifier: AGPL-3.0-or-later`** |
| `gh api search/repositories` → `license.spdx_id` | **`null`** |

🔑 **Un directorio `LICENSES/` es el CONJUNTO DE LICENCIAS QUE EL ÁRBOL USA, no la concesión del
código.** `LICENSES/MIT.txt` prueba que **algún** fichero del árbol es MIT —muy probablemente un
fragmento vendorizado—, **no** que el proyecto lo sea. **Lo único que dice qué cubre el código es la
cabecera SPDX por fichero.** ⇒ **`Patrón 297`**.

🔴 **Y la dirección del error importa: ésta es PERMISIVA.** La 141 midió el primer error restrictivo
de esta flota (`AGPL` publicado donde era `LGPL`, sobre `odoo/odoo`) y escribió que *«lo restrictivo
no es el error seguro»*. **La 142 mide el inverso sobre el repo que la 141 acababa de rescatar: una
lectura que sugiere MIT sobre código AGPL-3.0-or-later de red.** Para un estudio son decisiones
opuestas: un SaaS construido sobre ese código **obliga a publicar el fuente**.

✅ **La única celda de esta KB que lo tenía bien es `verticals/solutions.md:3985`**, que ya publicaba
*«MIT + CC0-1.0 + AGPL-3.0-or-later … el AGPL-3.0-or-later del servicio es el eje de la decisión»*.
**Estaba bien en el entregable de plataformas y mal en el de fundacionales, a la vez.**

### 🥇🥇🥇 2. Esta KB ha descubierto el mismo canal TRES VECES y la 142 fue enviada a descubrirlo una cuarta

La nominación 1 de la 141 —🥇🥇🥇, *«el hallazgo más barato de verificar y el que más celdas puede
mover»*— mandaba barrer `REUSE.toml` y `LICENSES/` sobre los 1.742. Se barrió. **Y el censo de este
repositorio dice que el canal ya estaba publicado aquí tres veces, con tres numeraciones distintas:**

| pasada | cómo lo numeró | dónde está escrito |
|---|---|---|
| **96** (2026-12-29) | *«el **SEXTO locus**, y éste sí es nuevo: la concesión no está en un sitio, está **POR FICHERO**»* — y ya decía *«datos en CC0-1.0 y **código en AGPL**»* | `repos/foundations.md:7030`, `intel/trends.md:20432` (tendencia 728) |
| **129** (2026-12-30) | `Patrón 252`, con la tabla de 3 rutas y **ya leyendo `src/fetch.py` → `AGPL-3.0-or-later`** | `agents/top.md:8870`–`8903` |
| **141** (2026-12-30) | **`Patrón 296`**, *«el **quinto** canal de declaración y el primero que no es un fichero»* | `repos/trending.md:16` |

🔑 **La 96 lo llamó el sexto locus; la 141 lo llamó el quinto canal, 45 pasadas después, y el número
bajó.** Una secuencia global de patrones **no detecta un re-descubrimiento**: numera igual de bien lo
nuevo y lo repetido. ⇒ **`Patrón 300`**.

🔴 **Consecuencia medida, no supuesta: `142-P1` gastó 2.362 sondas y devolvió 2 repositorios, y los
DOS ya estaban en esta KB con su declaración REUSE leída** (`transitous` desde la 96, `transmodel-api`
desde la 138). **El barrido no estaba mal corrido: estaba ya corrido.**

### 🥇🥇 3. La regla de contradicción de la 141 es CIEGA al par más caro, por construcción

`141-P1` definió: dos celdas se contradicen **si y sólo si ambos conjuntos de familias son NO VACÍOS
y su intersección es vacía**. **Una celda que dice «sin licencia» tiene el conjunto VACÍO.** Luego el
par **(ausencia, familia)** —el que acaba de costar cuatro correcciones— **no podía entrar en sus 19
ni aunque estuviera delante.** ⇒ **`Patrón 299`**.

**Censo cruzado corrido hoy (CERO RED, y no es una cota: no se puntúa).** Sobre los 8 ficheros:
**178 slugs tienen al menos una celda de ausencia pura** y **1.409 tienen al menos una celda que
afirma familia**; **11 tienen LAS DOS COSAS**, y **los 11 con las dos caras en FICHEROS DISTINTOS**.
Resueltos a mano, leyendo el fichero de concesión en la rama que resuelve `ls-remote --symref`:

| slug | la KB dice | medido hoy | a quién da la razón |
|---|---|---|---|
| [`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | ausencia (`agents/top.md:321`, *«la trampa más grande del vertical»*) **vs** MIT en 6 celdas | `main/LICENSE` **200** → **`MIT License` · `Copyright (c) 2026 JourniOne`** | **a la familia.** La celda de ausencia era **CIERTA el 2026-11-23**: el proyecto añadió el fichero después |
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | ausencia en 2 celdas **vs** **MIT en 15** | **NINGÚN fichero de concesión** en 5 grafías; el README dice *«fully open source under the MIT license»* y `## License → MIT` | **a la ausencia.** Es una declaración de README y por `Patrón 279` **no concede nada** |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | ausencia en 1 celda **vs** **MIT en 25** (el slug más citado del censo) | **NINGÚN fichero** en 5 grafías; README `## License → MIT` | **a la ausencia** |
| [`tanayshah11/travel-mcp-server`](https://github.com/tanayshah11/travel-mcp-server) | ausencia en 2 **vs** MIT en 2 | **NINGÚN fichero**; README `## License → MIT` | **a la ausencia** |
| [`prakashsanker/flights-mcp-server`](https://github.com/prakashsanker/flights-mcp-server) | ausencia en 2 **vs** **MIT en 3** | **NINGÚN fichero y el README NO MENCIONA LICENCIA NI UNA VEZ** | 🔴 **a la ausencia, y es el peor de los cinco: una familia publicada SIN NINGÚN CANAL detrás** |

🔑 **Cuatro de cinco se resuelven CONTRA la celda de familia, no contra la de ausencia.** El modo de
fallo dominante de esta KB **no es declarar ausencia de más: es publicar `MIT` desde un README.**
⇒ **`Receta P142-1`**.

### ⬜ Agentes nuevos: CERO, y la razón está medida

Los 13 slugs que devolvieron las cuatro consultas globales están **los 13** ya en fila
(`yealexchen/flyai` 162 celdas, `michaelpersonal/trip-optimizer` 67, `Trunks820/Yuntu` 64,
`pydevcasts/travelai` 56, `virajmishra1/wander-agent` 27, `mater1996/travel-planning` 31,
`JourniOne-ai/JourniOne-Planning-Skills` 12, `frappe/erpnext` 10, `All-Hands-AI/OpenHands` 9,
`browser-use/browser-use` 7, `imcody/ASP.NET-MVC-Customer-Billing-Management` 6,
`FoundationAgents/MetaGPT` 4, `aneelv75/github-trending` 2). **Las cuatro consultas regionales
devolvieron CERO slugs de `github.com`**: prensa sectorial, informes de analista y PDFs de proveedor.
**`OTAIP`**, citado por la consulta global 1 como *«plataforma de agentes open core para operaciones
de travel, Apache-2.0»*, **no trae slug en ningún resultado y no se escribe fila sin slug verificado.**

## 2026-12-30 — pasada 141: 🥇🥇🥇 **La celda más cara de esta KB decía `AGPL-3.0` sobre `odoo/odoo@20.0` porque el articulado de la LGPL NOMBRA a la Affero GPL tres veces en su propia sección 13 — y es el PRIMER error de esta flota en dirección RESTRICTIVA, justo el que habría tirado la única recomendación de ERP que esta KB sostiene**

> **Serie de ruido #81.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 80) + 1`.
> 🔴 **NO desde `noise_series_next` (515)**, que es el contador de `retail`: `noise_series_semantics`
> prohíbe leerlo como global y la 140 ya midió que la regla literal de `retail` daría `#516` e
> importaría a `travel` la serie de otra industria. Undécima pasada seguida publicando desde la serie propia.

**Las ocho consultas obligadas del prompt, corridas enteras.** Año **calculado**, no fijado: **2026**.

### `141-P4` ACIERTO — el canal regional, **duodécima saturación consecutiva**

Las cuatro consultas regionales (`AI travel {North America|EMEA|APAC|LATAM} 2026 adoption regulation
players`) devolvieron **un solo repositorio entre las cuatro**: `alibaba-flyai/flyai-skill`, vía APAC,
**que ya está en 24 celdas de esta KB**. **0 repositorios verificados NUEVOS ⇒ ACIERTO.**

**Controles impresos ANTES del veredicto** (`compose/code/p141-contradiccion/presencia141.sh`):

| control | esperado | medido |
|---|---|---|
| `odoo/odoo` (positivo) | YA PRESENTE | ✅ YA PRESENTE |
| `TelivityAI/otaip` (positivo) | YA PRESENTE | ✅ YA PRESENTE |
| `inventado141/no-existe-xyz` (negativo NUEVO) | no presente | ✅ no presente |
| `zzz-p141/slug-fabricado` (negativo NUEVO) | no presente | ✅ no presente |

### 🔴 `141-P5` REFUTADA — y la refutación la causa una cláusula que ESTE sobre heredó de un bar que apuntaba al revés

Sellado: *«las consultas GLOBALES devuelven 0 repositorios verificados nuevos y de travel»*, `≥1` ⇒
REFUTADA. **De los 13 slugs que devolvieron las cuatro globales, 12 ya estaban en una fila de esta
KB.** El único nuevo:

| repo | licencia **leída del cuerpo** | ★ | `pushed_at` | ¿travel? |
|------|------------------------------|---|-------------|----------|
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | **MIT** (`LICENSE`@`main`, 1.072 B, *«The MIT License»*) | 71.893 | 2026-01-21 | ❌ **NO** — *«The Multi-Agent Framework: First AI Software Company»* |

**`MetaGPT` NO entra en ninguna tabla entregable**: padding con licencia verificada sigue siendo
padding (`89-P5` de `retail`, `140-P7`). **Pero el sobre dice, literalmente, que un repositorio
verificado que no sea de travel «cuenta para el bar».** Esa cláusula vino de la 140, donde el bar era
`≥1 ⇒ ACIERTO` y contarlo endurecía la medición. **Aquí el bar apunta al revés, así que la misma
cláusula la ABLANDA en un sentido y la ENDURECE en otro según cómo se lea.** Se puntúa bajo la
lectura que me perjudica: **REFUTADA en 1.** ⇒ `141-D5`.

🔑 **Una cláusula de higiene copiada de una pasada cuyo bar iba en la otra dirección cambia el
significado del bar sin que nadie toque el número.**

### 🥇🥇🥇 El hallazgo: `odoo/odoo` publicado como `AGPL-3.0` en la rama en la que Odoo vive

`141-P1` (abajo) encontró **19 slugs con celdas que se contradicen**. El más citado es **el más caro
de todos**: `odoo/odoo`, con **27 celdas**.

| ref | lo que publicaba | lo que dice el cuerpo |
|---|---|---|
| `repos/foundations.md:9989` | `20.0` · `AGPL-3.0` · `AGPL-3.0` · ✅ confirma | 🔴 **falso en las dos columnas** |
| `repos/foundations.md:3202`, `:5365`, `:9548` | `LGPL-3.0` | ✅ correcto |

**Leído hoy, del cuerpo, en las cuatro ramas vivas:** `20.0` (la rama por defecto **de hoy**), `19.0`,
`master` y `saas-18.4` devuelven **el mismo fichero, 43.529 bytes**, y dice *«Odoo is published under
the GNU LESSER GENERAL PUBLIC LICENSE, Version 3 (LGPLv3)»*. `main` da **404**.
**`lector_concesion_v10`, con sus 9/9 controles impresos antes, devuelve `LGPL-3.0` vía `CABECERA`.**
**El instrumento está limpio; lo que estaba mal era la celda.**

🔑 **LA CAUSA, y es general:** el articulado de la LGPL-3.0 **nombra a la GNU Affero General Public
License tres veces, en su propia sección 13** (`«13. Use with the GNU Affero General Public
License.»`). **Cualquier lector que cuente nombres de familia sobre el cuerpo entero encuentra
«Affero» dentro de un fichero LGPL.** ⇒ **`Patrón 295`**.

🔴 **Y la dirección importa: es el PRIMER error de licencia de esta flota hacia lo RESTRICTIVO.** Los
cuatro anteriores fueron todos hacia lo permisivo, que es la dirección cara en lo legal. **Éste es
caro en lo comercial:** `verticals/solutions.md` recomienda Odoo como back-office de agencia
**precisamente porque «LGPL-3.0 significa que los módulos propietarios SÍ están permitidos»**. Si una
pasada hubiera creído la celda `AGPL-3.0`, el estudio habría descartado el único ERP que esta KB
sostiene para el vertical. **Corregida EN SU SITIO, no por apéndice** (`Patrón 294`).

### 🥇🥇 `141-P1` — 19 de 577, y la medición tuvo que distinguir contradicción de asimetría legítima

**Sellado: 45. Bar ACIERTO `[25,75]`, REFUTADA `≤10` o `≥120`. Medido: 19.** El 19 **no cae en el bar
ni en la refutación**: el bar tiene un **agujero** entre 10 y 25. ⇒ `141-D1`, y la cota se puntúa
**FUERA DEL BAR, sin acierto**. La población casó exacta con el censo previo (1.788 slugs / 3.173
celdas / 577 en más de una celda).

De los 19: **4 son asimetría legítima** (alguna celda publica las dos familias juntas) y **15 son
contradicción de verdad**. **La trampa declarada en el sobre NO se pisó:** `Qloapps/QloApps`, con sus
38 celdas de *«OSL-3.0 el core + AFL-3.0 los módulos»*, **no produce ni un par contradictorio**.

| slug | celdas | veredictos enfrentados | resuelto hoy |
|------|--------|------------------------|--------------|
| [`odoo/odoo`](https://github.com/odoo/odoo) | 27 | `LGPL-3.0` ↔ `AGPL-3.0` | ✅ **LGPL-3.0** — celda corregida |
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | 18 | `MIT`+`AGPL`+`CC-BY-SA` vía REUSE ↔ **`SIN CONCESIÓN` (40 sondas)** | ✅ **la concesión EXISTE** — ver `Patrón 296` |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | 17 | `MIT` (sólo en `package.json`) ↔ `SIN CONCESIÓN` (33×404 en 17 grafías) | ⚠️ **las dos son ciertas**: hay declaración en metadatos y no hay fichero de concesión |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | 9 | `AGPL-3.0` ↔ **`no leído`** | ✅ **AGPL-3.0** (`COPYING`@`dev`, 34.520 B) — la celda «no leído» está rancia |

### 🥇 `141-P3` REFUTADA en 0 — y el 0 está acreditado, que es lo que lo hace valer

Sellado **2** cuerpos nuevos de recorte; `0` ⇒ REFUTADA. **Barrido: 5 grafías NUEVAS × 1.730 repos
vivos de `ramas_1742.tsv`, cada uno EN SU PROPIA RAMA = 8.650 sondas ⇒ 8.650 × `404`, ni un 200.**
Grafías: `LICENSE-COMMERCIAL.md`, `COMMERCIAL-LICENSE` (sin extensión), `ENTERPRISE.md`, `EULA.md`,
`LICENSE.commercial`.

🔴 **Un 0 de 8.650 es indistinguible de un fetch roto, así que se acreditó por la MISMA ruta de
código** (`/tmp/ctrl141.sh`, misma función `probe`):

| control | medido |
|---|---|
| `medusajs/medusa@develop/ENTERPRISE-LICENSE.md` (POS) | **200, 3.520 B** — byte a byte lo que midió la 139 |
| `MRJonam91/eu261-claim@main/COMMERCIAL-LICENSE.md` (POS) | **200, 1.457 B** — ídem |
| `MikkoParkkola/trvl@main/LICENSING.md` (POS) | **200, 1.532 B** |
| `elastic/elasticsearch@main/LICENSE.txt` (POS, grafía nueva) | **200, 669 B** |
| `medusajs/medusa@develop/NO_EXISTE_P141_XYZ.md` (NEG) | **404** |
| `inventado141/no-existe@main/EULA.md` (NEG) | **404** |

**4/4 positivos y 2/2 negativos ⇒ la ausencia es real.** El canal de la GRAFÍA de fichero de recorte
está **saturado en `travel`**: entre la 139 y la 141, **17.300 sondas sobre 12 grafías han producido
10 cuerpos, y los 10 ya estaban.**

---

## 2026-12-30 — pasada 140: 🥇🥇🥇 **Un lector de concesión apuntado al fichero que RECORTA devuelve la familia de lo que el recorte EXCLUYE: `ENTERPRISE-LICENSE.md` de Medusa se lee `MIT` porque la palabra `not` está dos palabras a la izquierda y el lector no tiene canal de negación**

> **Serie de ruido #80.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 79) + 1`.
> 🔴 La regla literal de `retail` —*`max(noise_series_next, máximo local) + 1`*— daría **#516** e
> **importaría a `travel` el contador de `retail`**, que es lo que `noise_series_semantics`
> prohíbe. `travel` lleva diez pasadas publicando desde su propia serie y así sigue.

**Lo que mandaba la nominación.** La nominación 2 de la 139 decía literal: *«esta pasada supo
**dónde** están los ficheros; no leyó las 8 formas con un instrumento, las leyó a mano»*. El corpus
son **10 cuerpos** (7 del barrido ancho + 3 de las cinco rutas selladas) sobre **8 repositorios**,
y los 10 se volvieron a descargar esta pasada: **los 10 dan `200` y los 10 miden exactamente los
mismos bytes que la 139** — reproducible.

**`140-P1` — ACIERTO, y el número es lo de menos.** Sellado: *`familia_EFECTIVA == "OTRA"` para 6
de los 10*; bar `[3,8]`. Medido: **4 de 10**. Los 12 controles de `lector_concesion_v9` se
imprimieron **antes de abrir el primer cuerpo**: `12/12`.

| fichero | repo | familia que devuelve `v9` | vía | ¿de QUIÉN es esa familia? |
|---|---|---|---|---|
| `ENTERPRISE-LICENSE.md` | `medusajs/medusa` | **`MIT`** | PARÁFRASIS | 🔴 **DE NADIE — es la familia que el fichero NIEGA** |
| `COMMERCIAL-LICENSE.md` | `MRJonam91/eu261-claim` | **`AGPL-3.0`** | PARÁFRASIS | 🔴 del REPO, pero el fichero existe para SALIR de ella |
| `COMMERCIAL-LICENSE.md` | `alexgoldhoorn/legal-eta` | **`AGPL-3.0`** | PARÁFRASIS | 🔴 ídem |
| `LICENSING.md` | `MRJonam91/OpenBureaucracy` | **`Apache-2.0`** | CABECERA | ⚠️ **de un SUBÁRBOL** (código y esquemas; la documentación es `CC BY-SA 4.0`) |
| `LICENSING.md` | `MikkoParkkola/trvl` | `PolyForm-Noncommercial-1.0.0` | CABECERA | ✅ del repositorio entero |
| `LICENSING.md` | `aks129/HealthClawGuardrails` | `MIT` | CABECERA | ✅ del repositorio entero |
| `LICENSING.md` | `sensepraxis/fangmanle-ai-native-pms` | `OTRA` | MENCIONADA | — residual |
| `LICENSING.md` | `MRJonam91/eu261-claim` | `OTRA` | NINGUNO | — residual |
| `COMMERCIAL.md` | `MikkoParkkola/trvl` | `OTRA` | NINGUNO | — residual |
| `COMMERCIAL.md` | `ivannikolovbg/repull-channel-manager` | `OTRA` | NINGUNO | — residual |

🔑 **De los 6 cuerpos a los que `v9` SÍ les pone familia, sólo 2 aciertan. Tres devuelven la
familia de lo que el fichero EXCLUYE o de lo que ofrece abandonar, y uno la de un subárbol.** La
columna *«¿de quién es esa familia?»* era **obligación sellada**, no adorno: sin ella la tabla de
arriba parece un dato y es una trampa.

### 🔴 `140-D2` — el defecto, con el cuerpo real al lado

`medusajs/medusa@develop/ENTERPRISE-LICENSE.md` dice:

> *«The Enterprise Edition materials identified below (the "Enterprise Materials") are proprietary
> software. They are **not** licensed under the MIT License that applies to the remainder of this
> repository.»*

`v9.parafrasis()` devuelve **`MIT`**, vía `PARAFRASIS`, con la evidencia literal
*«licensed under the MIT License»*. Su canal `OPERATIVA` casa `licensed under`; su lista
`NO_OPERATIVA` tiene `adapted from`, `derived from`, `portions of its text`… y **no tiene `not`**.

🔑 **UN LECTOR DE CONCESIÓN SIN CANAL DE NEGACIÓN LEE UNA PROHIBICIÓN COMO UNA CONCESIÓN — Y EL
RESULTADO NO ES `OTRA`, ES UNA FAMILIA PERMISIVA CON PINTA DE RESPUESTA.** `OTRA` se audita;
`MIT` no. **En este fichero la clase residual era la salida SEGURA y la peligrosa es la que parece
un dato.** Es la familia de `89-D3` de `retail` (el *«All rights reserved»* del BSD leído como
propietario: el inverso exacto del error que la clase existe para cazar) y la **cuarta** vez que
esta flota se equivoca **hacia lo permisivo**, que es la dirección cara para un estudio.

**El arreglo, con su radio de daño MEDIDO en vez de supuesto.** `compose/lector_concesion_v10.py`
añade el canal `NEGACION` (ventana de **12 palabras**, no de bytes, porque *«is not, and has never
been, licensed under»* pone la negación a seis palabras; y cortada en el **punto** de la oración
anterior, con control para eso). `9/9` controles, uno de ellos probando que **`v9` sí se equivoca**
—si no, `v10` no haría falta— y un positivo al lado de cada negativo (`89-D2`).

- Sobre los 10 recortes: cambia **1** (`medusa`: `MIT` → `OTRA`, familia excluida `MIT`).
- 🟢 **Sobre el corpus entero de esta KB — 389 cuerpos en 7 directorios — cambia 0.**

🔑 **El defecto es real, es grave en su sitio, y su radio sobre lo ya publicado es CERO — y eso se
dice con el número, no con un adjetivo.** La razón no es suerte: **un fichero de concesión nunca
dice «no está licenciado bajo X», y un fichero de recorte no hace otra cosa.** El canal que faltaba
hacía falta exactamente donde la nominación mandó mirar y en ningún otro sitio. ⇒ `Patrón 290`.

### `140-P2` — REFUTADA en 3 de 8, y las cinco discrepancias tienen CUATRO causas, ninguna de ellas la taxonomía

Sellado: *el clasificador coincide con la asignación a mano de la 139 en **7 de 8** repositorios*;
bar `[6,8]`, `≤4` REFUTADA. Medido: **3 de 8** ⇒ **REFUTADA**. Los 10 controles del clasificador
pasaron antes de abrir un cuerpo — y uno de ellos **falló primero** (ver `140-D1` abajo).

🔴 **Lo que sigue NO re-puntúa la cota** (`obligación 145` / `Patrón 280`): `140-P2` conserva
**REFUTADA**. Cada hipótesis se probó **por separado** y se dice cuántos repara **cada una**:

| hipótesis | aciertos | repara |
|---|---|---|
| línea base (la que puntuó) | **3 de 8** | — |
| **H1** quitar el énfasis `**` de markdown | 4 de 8 | `eu261-claim` |
| **H2** añadir el PLURAL al vocabulario | 4 de 8 | `legal-eta` |
| **H3** leer el reparto en la **TABLA**, no en la frase | 4 de 8 | `OpenBureaucracy` |
| H1+H2 | 5 de 8 | las dos |
| **H1+H2+H3** | **6 de 8** | las tres |

**Y la prueba directa, con el texto literal:**

| repo | lo que el fichero dice | por qué no casaba |
|---|---|---|
| `repull-channel-manager` | `up to **100` | el `**` se mete entre el espacio y el dígito |
| `eu261-claim` | `commercial license** is` | el `**` parte `license … is available` |
| `legal-eta` | `commercial licences are available` | **plural**: la regla pedía `licence … is` |

**La cuarta causa, que ni H1 ni H2 ni H3 arreglan:** aun quitando el énfasis, *«up to 100 **active**
listings»* sigue sin casar, porque la regla exige la unidad **pegada** al número y aquí hay un
**adjetivo en medio**. ⇒ `Patrón 291`.

🔑 **Las cinco discrepancias no desmienten las seis formas de la 139: desmienten la SUPERFICIE
contra la que yo escribí las reglas.** Estos ficheros son **markdown escrito por humanos para
humanos**, y el reparto de licencia se publica **en una tabla** más a menudo que en una frase —
porque una tabla es la forma natural de *«parte → licencia → fichero»*. `Patrón 283` dejó escrito
que *la prosa cuenta sintaxis markdown y no repositorios*; **el reverso también es cierto y es el
que me costó la cota: una regla escrita contra prosa no puede ver una tabla.** Misma forma que
`137-P2`, donde el número sellado era bueno y el instrumento era malo.

### 🔴 `140-D1` — y lo imprimió un control NEGATIVO antes de tocar un solo dato

La primera versión de la regla de la forma 6 exigía sólo `software … and … documentation`. **Eso es
literal el aviso de permiso de la MIT** — *«this software and associated documentation files (the
"Software"), to deal in the Software»* — y el control `NEG articulado MIT íntegro` devolvió
`6_PARTIDO_POR_TIPO_DE_ARTEFACTO`. **Es `137-D2` otra vez**: un barrido escrito contra la prosa
cuenta el articulado de las dos licencias permisivas más comunes de esta KB. La lección se compró
en la 137 y se volvió a pagar aquí. Arreglo **antes de abrir ningún cuerpo**: el segundo tipo de
artefacto tiene que llevar **su propio verbo de concesión** al lado, y el aviso MIT entra como
**negación explícita** con su control nuevo.

---

## 2026-12-30 — pasada 139: 🥇🥇🥇 **Dos agentes que esta KB echó del entregable «porque son AGPL» traen un fichero que ofrece relicenciarlos sin copyleft, y la celda de un tercero decía «no leído» sobre un cuerpo que lleva seis pasadas guardado en este repositorio**

> **Serie de ruido #79.**

**Lo que se barrió.** La nominación 1 de la 138 mandó buscar el **fichero de recorte** en todo
repositorio que esta KB propone entregar. Población **medida en los ficheros: 1.742** slugs en filas
de tabla de los tres ficheros entregables — **la nominación decía «~190», un factor 9,2**. De ellos
**1.730 resuelven `--symref`** y 12 no existen. **8.650 sondas** sobre las 5 rutas selladas.

**Resultado: 3 repositorios.** `139-P1` predijo **22** ⇒ **REFUTADA**, sobre-estimación de 7,3×.

🔑 **Y el número era la pregunta menos interesante.** De los 8 repositorios con fichero de recorte
que la pasada acabó encontrando, **sólo 2 tienen la forma que la nominación suponía** (una parte del
árbol es propietaria, como Medusa). **Dos de las otras cuatro formas AMPLÍAN lo que un estudio puede
hacer**, y son justo las que esta KB tenía archivadas como bloqueos:

- [`alexgoldhoorn/legal-eta`](https://github.com/alexgoldhoorn/legal-eta) — `agents/top.md:3936` dice
  **«AGPL ⇒ fuera del entregable»**. Su `COMMERCIAL-LICENSE.md` (239 B, `main`) dice *«If you want to
  use it in a product **without the AGPL's obligations** (for example, inside a closed SaaS),
  commercial licences are available.»*
- [`MRJonam91/eu261-claim`](https://github.com/MRJonam91/eu261-claim) — `repos/foundations.md:4174`
  dice **«el §13 es la cláusula que decide, y lo decide en contra»**. Su `COMMERCIAL-LICENSE.md`
  (1.457 B) ofrece licencia comercial, OEM/white-label **y cesión total de la IP**.

🔴 **La cláusula por la que esta KB los excluyó es exactamente la que el titular se ofrece a no
invocar.** Ninguna de las dos celdas es falsa en los hechos y **las dos publican una consecuencia
falsa.** ⇒ `Patrón 286`.

**El segundo hallazgo no necesitó red.** `agents/top.md:5570` publica
[`markchweya/sdmx-data-mcp`](https://github.com/markchweya/sdmx-data-mcp) como `NOASSERTION` y
**«⚠️ no leído»**. El cuerpo está en `compose/pasada133_cuerpos/markchweya_sdmx-data-mcp__main__LICENSE`
**desde la pasada 133** y dice *«licensed under the Apache License, Version 2.0»* — **sin reproducir
el articulado**, que es por lo que los cuatro canales de `v8` devolvían `familia: None`. El canal
nuevo de **`lector_concesion_v9`** (`PARAFRASIS`) lo nombra **Apache-2.0**. `139-P3` **ACIERTO**:
los tres cuerpos `openimis` pasan de `OTRA` a `AGPL-3.0`, y el `sdmx-data-mcp` salió de regalo —
**cuatro rescates, 12/12 controles, cero peticiones**.

**Y el precio que seis celdas no decían.** [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl)
sigue siendo PolyForm Noncommercial 1.0.0 y seis celdas de esta KB dicen **«NO USAR»**. Su
`LICENSING.md` publica la tarifa: **USD 100/mes hasta cinco personas, USD 500/mes sin tope** (o EUR
100/500 por factura directa, *«separate offers, not currency conversions»*). **El ⛔ se mantiene; se
le añade cuánto cuesta levantarlo.**

**Cosecha de agentes nuevos: CERO** (`139-P5`, **décima saturación regional** y **segunda vez
seguida que el canal global también sale seco**). Los candidatos que devolvieron los agregadores
—`yealexchen/flyai`, `Trunks820/Yuntu`, `RajveerSingh-24/ai_travel_agent`,
`michaelpersonal/trip-optimizer`— **ya estaban todos aquí** (flyai con 184 menciones). `flyai` se
re-midió **a 20 grafías de fichero de concesión, no a cuatro**: ninguna existe, `package.json` no
tiene campo `license`, y su README sigue declarando MIT. **`Patrón 279` en pie y la celda ya
publicada sigue siendo correcta** — esto no es cosecha, es cobertura.

## 2026-12-30 — pasada 138: 🥇🥇🥇 **`medusajs/medusa` no es MIT a secas en la rama en la que Medusa desarrolla: su `LICENSE` de `develop` lleva 327 bytes más que el de `master`, y esos bytes dicen que la Enterprise Edition es software propietario**

> **Serie de ruido #78.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 77) + 1`.
> 🔴 El campo `travel` de `rotation.json` seguía en **23** y el máximo local publicado era **77**:
> iba **54 ids por debajo**, **vigésima cuarta** pasada consecutiva. Corregido a **78** en esta
> pasada. Y comprobado otra vez antes de publicar: el `grep -o 'ruido #[0-9]*'` ingenuo devuelve
> **241**, que es la cabeza de `Censo de ruido` —**otra serie con la misma forma tipográfica**—.
> La forma que identifica la serie viva es `Serie de ruido #NN`.

Esta KB archivó `medusajs/medusa` desde `master` como **MIT a secas, 1075 bytes**. Su rama por
defecto real es **`develop`** —confirmada por `git ls-remote --symref` **y** por el campo
`default_branch` de la API— y ahí el `LICENSE` tiene **1402 bytes**: el mismo articulado MIT
**precedido de un recorte**.

```
Except for the Enterprise Edition materials identified in
ENTERPRISE-LICENSE.md, the repository is licensed under the MIT License below.
The Enterprise Edition materials are not licensed under the MIT License and
are governed by ENTERPRISE-LICENSE.md and, where applicable, a separate
commercial agreement with MedusaJS, Inc.
```

`ENTERPRISE-LICENSE.md` existe (HTTP 200) y dice, literal: *«The Enterprise Edition materials
identified below (the "Enterprise Materials") are **proprietary software**. They are not licensed
under the MIT License that applies to the remainder of this repository»*, y que **poseer el código
fuente no concede licencia**.

🔴 **La API de GitHub dice `NOASSERTION`.** El dato que un estudio necesita —que hay un plano
propietario dentro de un repositorio de 37.967 estrellas que esta KB propone para entregar— **no
está en ningún badge, ni en ninguna consulta de mercado: está en el `LICENSE` de la rama correcta.**

⇒ `Patrón 284`. Es la familia de `P89-4` de `retail` (`open-mercato`: core MIT y cuatro paquetes
`Enterprise Module License`) y de `Patrón 279` de esta KB: **la frontera de la licencia se ha
metido dentro del repositorio, y se lee en la rama por defecto, no en `master`.**

### 🔧 Las 8 consultas mandadas: novena saturación, y ahora también la global

Las **8 consultas obligatorias** (4 globales + 4 regionales) se corrieron enteras. Cosecha de
repositorios de viaje **nuevos con concesión leída: cero** —novena saturación consecutiva—. Lo
nuevo es que **esta vez tampoco produjo nada el canal GLOBAL**, que en la 137 sí había dado dos.

Los cuatro candidatos que devolvieron los agregadores **ya estaban todos en esta KB** (verificados
igual, por disciplina, con `--symref` + estrellas + **licencia leída del fichero**):

| candidato | ★ | rama real | licencia LEÍDA | ¿nuevo aquí? |
|-----------|---|-----------|----------------|--------------|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | 1322 | `main` | **MIT** (`LICENSE`) | no — 118 menciones |
| [`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | 1218 | `main` | **MIT** (`LICENSE`) | no — 12 menciones |
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | 54 | `main` | **MIT** (`LICENSE`) | no — 66 menciones |
| [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | 120 | `master` | **MIT** (`LICENSE`) | no — 40 menciones |

🔴 **Y dos avisos sobre el canal, que valen más que la cosecha:**

1. **`pydevcasts/travelai`, devuelto por un agregador, NO EXISTE**: `git ls-remote --symref` falla
   contra él. **Un 404 no es un hallazgo**, y la barra lo paró antes de llegar a una tabla.
2. **`zero-to-mastery/travel-guide` viene etiquetado por el agregador como «AI travel planning
   skill» y su README no menciona IA en ninguna parte**: es un proyecto React que sugiere
   actividades y da población, capital y moneda de varios países. **La etiqueta del agregador no
   es una propiedad del repositorio**, y copiarla habría metido una fila falsa con licencia
   verificada —que es la peor clase de fila falsa, porque pasa todos los controles menos el de leer.

**Lo que sí quedó verificado y NO se publica como fila de travel:** `browser-use/browser-use`
(**124.711★**, MIT leída) y `All-Hands-AI/OpenHands` (MIT leída). **Son el sustrato general, no
agentes de viaje**, y meterlos en `agents/top.md` sería `89-P5` de `retail`: **rellenar con una
licencia verificada sigue siendo rellenar.** Se nombran aquí, en prosa, que es donde valen.


## 2026-12-30 — pasada 137: 🥇🥇🥇 **Las 49 coincidencias de «alcance partido» eran UNA sola cadena: el aviso de permiso de la MIT. Un barrido de alcance escrito contra la prosa cuenta el ARTICULADO de las dos licencias más comunes de esta KB**

> **Serie de ruido #77.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 76) + 1`.
> 🔴 El campo `travel` de `rotation.json` sigue en **23** y el máximo local publicado es **76**:
> va **53 ids por debajo**, **vigésima tercera** pasada consecutiva. Y comprobado otra vez antes
> de publicar: el `grep -o 'ruido #[0-9]*'` ingenuo devuelve **241** (`Censo de ruido`, otra serie
> con la misma forma tipográfica) y habría saltado la serie viva **165 ids** (`obligación 124`,
> cuarta medición, otra vez **antes** del daño).

**La cota `137-P2` selló una predicción numérica —14 repositorios con más de una licencia según la
parte— y midió 100. REFUTADA.** Lo que vale no es el veredicto, es la causa:

| marca | repos que disparaban | qué era en realidad |
|-------|----------------------|---------------------|
| `portions` | **49** | **48 de las 49 son la MISMA cadena**: *«...in all copies or substantial **portions of the Software**»*, el aviso de permiso de la **MIT**. Sólo **1** es real (`Jxck-S/plane-notify`, *«Portions of its text»*) |
| `excluding` | **52** | prosa jurídica ordinaria del articulado estándar: **LGPL** *«shall be construed as **excluding** or limiting any implied license»* y *«the Combined Work, **excluding** any source code for portions...»*; **OSL-3.0** (`QloApps`) *«...of that jurisdiction **excluding** its conflict-of-law provisions»*; **Apache-2.0** *«**excluding** those notices that do not pertain...»* |
| `solo_codigo` | 0 | la marca que `retail` sí tenía (`MIT License (code only)`) **no aparece en travel** |

🔑 **Una CONJUNCIÓN no puede evidenciar alcance.** Lo único que lo evidencia es la **adyacencia a
una ruta**. Descontado el articulado, el alcance partido real es de **14 repositorios**, y de esos
**11 sobreviven a leer la evidencia literal** — los otros 3 (`novuhq/novu`,
`openmobilityfoundation/mobility-data-specification`, `billpwchan/flyprint`) disparan por una barra
dentro de un **enlace markdown a un `CODE_OF_CONDUCT`**, que tampoco es alcance.

### Los 11 repositorios con alcance partido de verdad

| repo | marca | evidencia literal |
|------|-------|-------------------|
| [`n8n-io/n8n`](https://github.com/n8n-io/n8n) | ruta + portions | *«code files that contain `.ee.` in their filename»* |
| [`Bahmni/openmrs-module-bahmniapps`](https://github.com/Bahmni/openmrs-module-bahmniapps) | ruta | *«folder: `ui/app/` to under»* |
| [`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) | ruta | *«`codelist-resolve/` under»* |
| [`interline-io/transitland-lib`](https://github.com/interline-io/transitland-lib) | ruta | *«files will be created in `testdata/server/tmp`»* |
| [`planarnetwork/gb-transit`](https://github.com/planarnetwork/gb-transit) | ruta | *«out of `src/` because it is not»* |
| [`phax/phive-rules`](https://github.com/phax/phive-rules) | ruta | *«file "SG INV example 07 - Foreign buyer.xml"»* |
| [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) | ruta | *«multiple `berlin-latest.osrm.*` file»* |
| [`gadec-uk/departures-board`](https://github.com/gadec-uk/departures-board) | ruta | *«file should be uploaded via `*/update*`»* |
| [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) | excepto + portions | *«except as granted»* · *«Portions of its text»* |
| [`Matdata-eu/slides-telematics-xsd-source-issues`](https://github.com/Matdata-eu/slides-telematics-xsd-source-issues) | dual | *«licensed under either»* |
| [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) | dual | *«dual-licensed»* |

🔴 **Y la honestidad que esto obliga:** el instrumento limpio devuelve **exactamente 14**, que es
el número sellado. **Eso NO rescata la cota.** El instrumento limpio se construyó **después** de
leer el 100, y puntuar como ACIERTO una predicción que un instrumento posterior confirma es
exactamente el movimiento que esta KB tiene prohibido (`89-D5` de `retail`). **`137-P2` queda
REFUTADA**, y la coincidencia en 14 se publica como sugerente, no como evidencia.
⇒ `Patrón 277`, `Patrón 280`, `obligación 145`.

---

## 2026-12-30 — pasada 136: 🥇🥇🥇 **Encender `re.I` acredita a nueve licencias que PROHÍBEN FACTURAR el articulado de una licencia aprobada por la OSI, y el campo `license` de la API devuelve `NOASSERTION` para las once**

> **Serie de ruido #76.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 75) + 1`.
> 🔴 **El campo `travel` de `rotation.json` dice 23 y el máximo local publicado es 75: va 52 ids
> por debajo, VIGÉSIMA SEGUNDA pasada consecutiva.**
> 🔑 Comprobado otra vez antes de publicar: un `grep -o 'ruido #[0-9]*'` ingenuo devuelve **241**
> (`Censo de ruido`, serie distinta con la misma forma tipográfica) y habría saltado la serie viva
> **166 ids**. `obligación 124`, tercera medición y segunda vez *antes* del daño.

### 1. 🥇🥇🥇 El arreglo que pedía la nominación 1 era, él solo, un error hacia lo permisivo

La 135 midió que `concede()` busca **sin `re.I`** y `familia()` **con `re.I`**, y que por esa
diferencia de caja **9 cuerpos source-available salían como «sin concesión localizable»**. Su
nominación 1 pedía encender `re.I` y ampliar el vocabulario «nunca por separado».

Medido al abrir esta pasada, **antes de escribir una línea de `v8`**: los 9 no sólo pasan a
conceder, **los 9 disparan EL MISMO verbo y es el equivocado**.

| | medido |
|---|---|
| verbo que disparan los 9 con `re.I` a secas | `OSL/AFL: «Licensor (hereby) grants You»` |
| qué es OSL-3.0 / AFL-3.0 | licencias **aprobadas por la OSI**, sin restricción comercial |
| qué son los 9 | 5 `PolyForm-Noncommercial-1.0.0`, 2 `Elastic-2.0`, 1 `Sustainable-Use`, 1 propia |
| por qué casa | PolyForm/Elastic/SUL dicen *«**the** licensor grants you»*; OSL/AFL dice *«Licensor **hereby** grants You»*. **Con `re.I` la caja ya no distingue** |

⇒ 🔴 **Mover de cajón sin ampliar el vocabulario no deja el dato incompleto: lo deja FALSO, y en
la dirección permisiva**, que es en la que esta flota ya se equivocó antes. El distinguidor no
puede ser la caja; es **léxico**: `hereby`.

`v8` exige `hereby` para OSL/AFL y añade el verbo propio de la familia source-available.
**Resultado sobre los 405 cuerpos: 9 de 9 con familia nombrada, 0 de 9 atribuyendo OSL/AFL,
**0 regresiones** de familia, 12 refinamientos (`Elastic` → `Elastic-2.0`).**
**20 controles pasan** (6 de `v6` + 14 de `v8`), uno positivo y uno negativo por familia nueva.

### 2. 🥇🥇 El campo `license` de la API no tiene ruido: para esta clase tiene un CERO sistemático

La 135 concluyó que el campo `license` de `gh api search/repositories` «no tiene sesgo, tiene
ruido bidireccional». Medido sobre los 11 repositorios de esta pasada:

| repo | estrellas | licencia LEÍDA del fichero | campo `license` de la API |
|------|-----------|----------------------------|---------------------------|
| [`n8n-io/n8n`](https://github.com/n8n-io/n8n) | 216.049 | `Sustainable Use License` | **`NOASSERTION`** |
| [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) | 2.556 | propia, source-available | **`NOASSERTION`** |
| [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning) | 354 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | 295 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | 107 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`abenassi/argentina-data-mcp`](https://github.com/abenassi/argentina-data-mcp) | 9 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`cotletdev/omio-api-mcp-server`](https://github.com/cotletdev/omio-api-mcp-server) | 5 | `Elastic License 2.0` | **`NOASSERTION`** |
| [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) | 3 | `Apache-2.0 OR MIT` (dual) | **`NOASSERTION`** |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | 2 | AGPL-3.0 (código) + CC0-1.0 (docs) | **`null`** |
| [`CarregaErvilhas/nap-dashboard`](https://github.com/CarregaErvilhas/nap-dashboard) | 1 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`SauloCruz/TipPool`](https://github.com/SauloCruz/TipPool) | 0 | `Elastic License 2.0` | **`NOASSERTION`** |

**11 de 11 en blanco: 10 `NOASSERTION` y 1 `null`.** No es ruido, es un **cero sistemático** sobre
toda licencia que no esté en la lista corta de SPDX: source-available, no comercial, **dual** y
**de doble alcance**.

🔑 **Y es exactamente la distinción que le cuesta dinero a un estudio:** `NOASSERTION` se lee como
«desconocido», y lo que hay detrás es **«prohibido facturar»**. Son respuestas opuestas archivadas
en el mismo hueco. ⇒ `Patrón 277`.

### 3. 🥇 Un cuarto canal, el más barato que existe, y se puede sobre-leer en una línea

`v8` cablea `SPDX-License-Identifier:`. Medido: **9 de 405 cuerpos** lo llevan, **2** sólo lo
nombra ese canal, y **2 discrepan del título**. Pero el caso que discrepa enseña el límite:

- [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) `README.md`
  **línea 4**: `SPDX-License-Identifier: CC0-1.0`, dentro de un comentario HTML.
  **Línea 9** del mismo fichero: insignia **REUSE Compliance**.
  **Línea 93** del mismo fichero: *«The code in this project is licensed under the GNU AFFERO
  GENERAL PUBLIC LICENSE Version 3 license.»*

⇒ **No es una contradicción: es la especificación REUSE.** Una cabecera `SPDX` dentro de un fichero
declara **ese fichero** — aquí, el `README.md`, o sea la documentación. **CC0-1.0 = docs,
AGPL-3.0 = código.** El propio repositorio anuncia la convención con la insignia, cuatro líneas
debajo de la cabecera. ⇒ **Nominación 3 de la 135, caso 1: RESUELTO con fichero y línea.**

🔴 **Corolario que corrige a `v8` mismo:** el canal SPDX es de ámbito **de fichero**, no de
repositorio, y leerlo como repositorio es el error más barato de cometer de los cuatro.

### 4. Caso 2 de la nominación 3, también cerrado: una licencia dual es MÁS permisiva, no ambigua

[`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053): `LICENSE` **línea 1**
*«This project is dual-licensed under either of:»* (Apache-2.0 **o** MIT); `README.md` **línea 1**
`<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->` y **línea 462** lo repite en prosa.
**Los tres canales coinciden.** Publicarla como licencia simple fue el error: en un `OR` **elige
quien recibe**, así que para un estudio es más permisiva que cualquiera de las dos por separado.
La celda debe decir `Apache-2.0 OR MIT`, no una de ellas.

### 5. 🔴 Dos defectos propios, los dos cazados por un control antes de tocar un dato

| id | qué | cómo se cazó |
|----|-----|--------------|
| **`136-D1`** | la fixture `CTRL_SSPL` nació **RECORTADA**: cortaba antes del articulado, así que la SSPL salía «sin conceder». Es **`135-D2` exactamente** — fixture escrita para otra pregunta usada como control de ésta — y **lo arreglado fue la FIXTURE, no el instrumento** | el control positivo de la familia nueva falló; los datos no se habían tocado |
| **`136-D2`** | `familia()` nombraba a `Jxck-S/plane-notify` como **`Elastic`** (y el primer `v8` como `Elastic-2.0`) por su **frase de procedencia**: *«Portions of its text are adapted from the PolyForm Shield License 1.0.0 … and the Elastic License 2.0»*. **El fichero se titula «Plane Notify Source-Available License 1.0» en su línea 1.** Una licencia que dice de quién copió su texto **no se convierte en esa licencia** | leer la cabecera real del cuerpo, no la celda publicada |

Además, **dos expectativas mías estaban mal y el control las devolvió**: la `Commons Clause`
**no concede** (restringe una concesión ajena — `CONCEDE=False` es la respuesta correcta), y la
fixture de reserva cualificada **no se autodesigna** PolyForm, así que `familia=None` era correcto.
🔑 **Tres de los cinco hallazgos de este bloque los imprimió un control, no los datos.**

## 2026-12-30 — pasada 135: 🥇🥇🥇 **La sensibilidad a MAYÚSCULAS del lector no deja fuera nueve ficheros cualesquiera: deja fuera CASI EXACTAMENTE las licencias SOURCE-AVAILABLE y NO COMERCIALES, que son las únicas que a un estudio le cuestan dinero**

> **Serie de ruido #75.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 74) + 1`.
> 🔴 **El campo `travel` de `rotation.json` dice 23 y el máximo local publicado es 74: va 51 ids
> por debajo, VIGÉSIMA PRIMERA pasada consecutiva.**
> 🔑 **Y medido al abrir, antes de publicar nada: esta KB lleva DOS series con la misma forma
> tipográfica.** `Serie de ruido #N` (la viva, cabeza #74) y `Censo de ruido #N` (cabeza #241).
> Un `grep -o 'ruido #[0-9]*'` ingenuo devuelve **241** y habría saltado la serie viva **167
> ids**. Es `obligación 124` medida por segunda vez — y esta vez *antes* del daño, no después.

### 1. 🥇🥇🥇 Dos letras de caja separan «te concede una licencia» de «sin concesión localizable»

`concede()` busca con `re.M | re.S` y **SIN `re.I`**. `familia()`, en el mismo fichero y para el
mismo cuerpo, busca con `re.I` y lo dice en su propia cadena de documentación («Insensible a
caja»). **Los dos canales del MISMO lector discrepan sobre si la caja importa**, y nada lo había
notado en nueve pasadas porque todos los textos canónicos vienen en la capitalización canónica.

El patrón `Licensor (hereby )?grants You` exige `L` y `You` en mayúscula. La **PolyForm
Noncommercial License 1.0.0** escribe *«The licensor **grants you** a copyright license»*.

Añadir `re.I` cambia **9 veredictos de los 396 cuerpos sellados, los 9 hacia «concede», 0
regresiones** (`compose/pasada135_caja.py`, control positivo y negativo al lado — `89-D2`). Y lo
que importa no es el 9, es **qué son los nueve**:

| cuerpo | lo que realmente es |
|--------|---------------------|
| `MikkoParkkola/trvl` | **PolyForm Noncommercial 1.0.0** |
| `abenassi/argentina-data-mcp` | **PolyForm Noncommercial 1.0.0** |
| `jeangnc/us-visa-bot` | **PolyForm Noncommercial 1.0.0** |
| `mater1996/travel-planning` | **PolyForm Noncommercial 1.0.0** |
| `CarregaErvilhas/nap-dashboard` | **PolyForm-Noncommercial-1.0.0** (por línea SPDX) |
| `SauloCruz/TipPool` | **Elastic License 2.0** |
| `cotletdev/omio-api-mcp-server` | **Elastic License 2.0** |
| `Jxck-S/plane-notify` | **Plane Notify Source-Available License 1.0** (licencia propia) |
| `n8n-io/n8n` | *«Portions of this software are licensed as follows»* (Sustainable Use, mixta) |

🔑 **Nueve de nueve son SOURCE-AVAILABLE o NO COMERCIALES. Ninguna es open source.** La causa no
es casual: esa familia de licencias se redacta en prosa minúscula moderna («The licensor grants
you…»), mientras los textos OSI clásicos gritan en la capitalización contra la que se escribieron
los patrones. ⇒ **La sensibilidad a caja del lector selecciona A FAVOR del open source y EN CONTRA
de justo las licencias que un estudio no puede usar.** `Patrón 240`.

🔴 **Y el modo de fallo es el peor disponible:** los nueve caían en `CONCEDE=False, familia=None`,
es decir **el mismo cajón que «no encontramos nada»**. Un estudio que lee «desconocido» va y
mira; «no comercial, no construyas encima» no lo lee nunca. Es la cabecera del pase 89 de
`retail` (*`UNKNOWN` y PROPRIETARY son respuestas OPUESTAS archivadas en el mismo cajón*),
**reproducida de forma independiente en el corpus de `travel`, con otra causa y otro canal**.

### 2. 🔴 El filo: la prosa de esta KB acierta donde su instrumento falla

**Las celdas publicadas de los nueve NO están mal.** `verticals/solutions.md:4557` dice de
`cgarza880615/erp-agencia-viajes`: *«🔴 PolyForm Noncommercial 1.0.0 · 5.419 B · `main/LICENSE.md`»*
— **correcto, escrito a mano, leyendo**. Ninguno de los nueve aparece entre las 102 celdas
contradichas (comprobado contra `pasada134_filas.json`).

⇒ 🔑 **El defecto es SÓLO del aparato de medida, y por eso es peor de lo que parece:** toda
medición automática de esta KB —residuos, denominadores, la auditoría de las 102 celdas, cada
cota de familia de nueve pasadas— pasa por el instrumento, y **el instrumento misclasifica
sistemáticamente la familia no comercial** mientras la prosa escrita a mano la acierta. La prosa
ha estado tapando el agujero del medidor. **Tercera pasada consecutiva de esta KB en que el
defecto está en el MEDIDOR y no en el campo** (`127-R4`).

**Se MIDE y se NOMINA, no se adopta** (`128-P1`): añadir `re.I` a secas mueve los nueve de un
cajón equivocado («no concede») a otro incompleto («concede, familia desconocida»), porque
`familia()` **no tiene ni una entrada** para PolyForm, Elastic ni Sustainable Use (`grep -ci
polyform` sobre el lector = **0**). Arreglar el clasificador sin ampliar el VOCABULARIO sólo
reetiqueta. Nominación 1 de la 136, con las cadenas exactas.

### 3. 🥇🥇 Los 5 desacuerdos del lector de tres canales: 4 de 5 no son errores de clasificación, son errores de ALCANCE

`135-P1` cableó `compose/lector_concesion_v7.py` (título · articulado · concede + bandera
`DESACUERDO`). Sobre los 396: **5 contradicciones**, las mismas 5 que nombró la 134. Esta pasada
**las resuelve las 5**, con el byte y la cláusula que deciden:

| cuerpo | título | articulado | **quién acierta** | la cláusula que decide |
|--------|--------|-----------|-------------------|------------------------|
| `Hsuant/LifeLens` | CC-BY-NC-4.0 | MIT-0 | **TÍTULO** | concede *«subject to the following conditions»*, y la condición **2 es NonCommercial**; cierra con *«For commercial licensing inquiries, please contact»* |
| `ZUGFeRD/mustangproject` | Apache-2.0 | BSD-3 | **TÍTULO** | el `BSD_BASE` está en el **byte 11762**, bajo `Copyright (c) 2006-2007, www.jempbox.org`; el MIT en el 15610, bajo **Adobe Systems**. Son AVISOS DE TERCEROS anexados |
| `hyperknot/openfreemap` | BSD-3 | MIT | 🔴 **ARTICULADO** | el propio fichero titula `## Licence of this repo` → `MIT License` (byte 3083). El BSD-3 que publicaba el título es de **OpenMapTiles, una DEPENDENCIA** |
| `ryersondmp/sa11y` | GPL | MIT | **TÍTULO, y el cuerpo pone la versión** | *«Sa11y is released under the GNU GPL v2.0»* (byte 278) ⇒ **GPL-2.0**. El MIT del byte 18771 es `tota11y`, de **Khan Academy**; el README avisa que MIT cubría *versiones ≤ 2.0* |
| `ushahidi/platform` | AGPL-3.0 | GPL-3.0 | **TÍTULO** | `AGPL-3.0` casa en el byte **189** (la concesión propia); `GPL-3.0` casa «GPLv3» en el byte **1199**, una frase sobre *«Data Provider modules»* |

🔑 **En 4 de las 5 el fichero describe MÁS DE UN PROYECTO y cada canal elige uno distinto.** La
pregunta que decide no es *«qué familia es»* sino **«qué bytes son de ESTE repositorio»**. ⇒
`Patrón 241`: **un desacuerdo entre canales es, por defecto, una pregunta de ALCANCE, no de
clasificación.** Y `hyperknot/openfreemap` es el caso caro: el canal del título publicaba **la
licencia de una dependencia como si fuera la del proyecto**.

### 4. 🔴 Dos defectos de ESTA pasada, los dos por el mismo malentendido y por lados opuestos

**`135-D3`.** La primera versión de `v7` devolvía un booleano y hacía **CONTRADECIR a `GPL` con
`GPL-3.0`**: `135-P1` salió con **11 desacuerdos** donde hay **5**. El razonamiento estaba medio
escrito — ya tenía *«un canal callado no contradice»* para `None`, y **un nombre de familia SIN
VERSIÓN es exactamente eso: silencio sobre la versión, no una afirmación de versión**. Y el error
**inverso** es el de la 134, que comparaba con `fa.startswith(f6[:4])` y por tanto hacía
equivalentes `GPL-3.0` y `GPL-2.0`, **callando los desacuerdos de versión**. 🔑 **Una versión
AUSENTE y una versión DISTINTA no son el mismo caso, y ningún prefijo los distingue.** v7 pasa a
tres estados: `ACUERDO · REFINA · CONTRADICE`.

**`135-D3`, segundo filo, cazado por un CONTROL y no por los datos.** La regla de prefijo
estructural hacía `MIT` → `MIT-0` = REFINA. **`MIT-0` no es una versión de MIT: es MIT sin la
obligación de atribuir**, o sea MENOS obligaciones. Publicarlo como refinamiento es error **hacia
lo permisivo**, la única dirección que cuesta dinero. Sólo refinan las familias que admiten
versión o número de cláusula; `MIT` no tiene versiones.

**`135-D2` — y por poco publico una acusación FALSA contra un instrumento que funciona.** Usé
`V6.CTRL_MIT` como control positivo del canal `articulado` y lo vi salir **`MIT-0`**. Parecía un
defecto grave de la 134 (nombrar `MIT-0` un MIT es error hacia lo permisivo). **Era falso:**
`CTRL_MIT` está **truncado** en *«…without restriction.»* y **no contiene la cláusula de
atribución**, porque se escribió para el canal `concede()`, al que esa cláusula le da igual. Los
tres MIT canónicos REALES del corpus salen `MIT`. 🔑 **Una fixture de control del canal A no es
control del canal B: se recortó justo donde el canal A dejaba de mirar.** Lo único que lo cazó fue
probar contra los textos reales del corpus en vez de contra la fixture.

### 5. `135-P6`: el canal global de descubrimiento sigue agotado — ACIERTO, y la re-medición vale igual

Las 8 consultas mandadas devolvieron **6 repositorios de viaje con concesión verificable**, y
**los 6 ya estaban publicados en esta KB** (`opentravel-crm` 2 filas, `ExcursioX` 11,
`erp-agencia-viajes` 5, `LetsFG` 30, `travel-hacking-toolkit` 21, `azure-ai-travel-agents` 27).
**Repositorios NUEVOS: 0.** La 134 lo predijo y acierta. ⇒ El presupuesto de búsqueda de la 136
va a **regulación y lectura de cuerpos**, no a descubrimiento.

Pero la re-lectura mueve cuatro filas (todas con la concesión **leída del fichero**, no del badge):

| repo | estrellas (antes → ahora) | último push | concesión leída |
|------|--------------------------|-------------|-----------------|
| [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | 2296 → **2358** | **2026-12-27** | **MIT** por los tres canales |
| [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | 1041 → **1153** | **2026-12-28** | **MIT** |
| [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | 483 → **487** | **2026-12-30** (hoy) | **MIT** |
| [IamWarlock/opentravel-crm](https://github.com/IamWarlock/opentravel-crm) | — → **1** | 2026-12-08 | **MIT** |

🔴 **Y el campo `license` de la API vuelve a fallar, esta vez en la dirección CONTRARIA a las 2 de
11 anteriores:** dice **`NOASSERTION`** para `LetsFG/LetsFG`, cuyo `LICENSE` es un MIT que los tres
canales leen limpio. Hasta hoy los fallos de ese campo en esta flota eran **permisivos** (decía
MIT de más); éste es **restrictivo** (dice menos de lo que concede). ⇒ **El campo no tiene un
sesgo, tiene ruido en las dos direcciones, y eso lo hace inservible como canal en ambos sentidos.**

### 6. `moizkamran/ExcursioX`: un README que declara MIT y enlaza a un fichero que no existe

`verticals/solutions.md:35` y `agents/top.md:334` lo publican porque *«una fuente secundaria lo
describe explícitamente como MIT»*. Medido hoy: su `README.md` dice *«ExcursioX is licensed under
the [MIT License](LICENSE)»* y **ese `LICENSE` devuelve 404** en 5 grafías sobre su rama por
defecto, que **no es `main` sino `developMain`**. Último push: **2026-03-11 → en realidad
2024-03-11, 33 meses**. ✅ Esta KB ya lo tenía bien anotado (`repos/foundations.md:8882`); lo que
añade esta pasada es **el enlace roto como QUINTO canal de declaración**: un README que no sólo
afirma una licencia sin fichero, sino que **apunta al fichero que no está**.

### 7. El cuarto canal que nadie leía: `SPDX-License-Identifier`

**10 de 405 cuerpos** traen la línea normalizada legible por máquina. Es poquísimo —y eso también
hay que escribirlo: **el canal más barato y fiable es el más raro**— pero donde está, decide:

- **3 cuerpos los nombra SÓLO el SPDX** (título y articulado callados): `nap-dashboard` →
  `PolyForm-Noncommercial-1.0.0`, `transitous` ×2 → `CC0-1.0`.
- 🔴 **`noi-techpark/transmodel-api` declara `SPDX: CC0-1.0` y su título dice `AGPL-3.0`** — los
  dos extremos del espectro en el mismo fichero. Otro caso de ALCANCE (código vs documentación),
  anotado como pregunta abierta, no resuelto.
- 🔑 **`sebastienrousseau/camt053` declara `Apache-2.0 OR MIT`** y esta KB publica sólo
  `Apache-2.0`: **tira la mitad buena de una licencia DUAL.** Para un estudio una dual es
  estrictamente mejor que una sola, y la celda publica la peor mitad.

## 2026-12-30 — pasada 134: 🥇🥇🥇 **El residuo del lector no es una fila que falte en la tabla: seis de sus doce cuerpos no contienen la cadena «BSD» ni una sola vez, y una tabla de títulos no puede nombrarlos jamás**

> **Serie de ruido #74.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 73) + 1` —
> **el campo va 50 ids por debajo, vigésima pasada consecutiva.** Leerlo solo habría re-emitido
> 50 ids ya en uso.
> Sobre sellado en `5ab7595` **antes de la primera búsqueda**; marcador en
> `compose/predictions_pasada134_scored.md`, en su propio commit. **El sobre no se anota nunca.**
> Instrumentos: `compose/lector_concesion_v6.py`, `compose/pasada134_tabla.py`,
> `compose/pasada134_articulado.py`, `compose/pasada134_filas.py` (los cuatro, **cero red**),
> `compose/pasada134_mayusculas.py` y `compose/pasada134_concesiones.py` (con red).

**MARCADOR: 4 ACIERTO · 2 REFUTADA · 1 CONTROL** — y, como en la 133, **lo que más vale son las
refutadas**, con un matiz nuevo y peor: **uno de los cuatro aciertos es VACÍO.**

### 1. 🔴 `134-P4` se cumplió, y no midió nada: el único repositorio que «recuperó» ya estaba recuperado

El bar sellado era *«≥ 1 de una muestra declarada de 30 recupera concesión al barrer la
extensión en MAYÚSCULAS»*. Resultado: **1 de 30, en 296 peticiones** — y el 1 es
[`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend), **el mismo que la
133 ya había recuperado con `LICENSE.TXT` y que seguía marcado como pendiente sólo porque el
JSON del reconstruido guarda el estado ANTERIOR a su propio arreglo.**

🔑 **Repositorios NUEVOS recuperados: 0, al precio de 296 peticiones.** El bar está satisfecho y
la pregunta sigue sin respuesta. ⇒ `Patrón 276`, que es **`89-P1` de `retail` con otro disfraz**:
*un bar que una respuesta YA CONOCIDA puede satisfacer se cumple sin medir nada*. Allí fue una
clase residual en la taxonomía; aquí es un caso ya resuelto dentro de la población.
🔴 **Consecuencia operativa, dicha sin rodeos: la nominación 3 de la 133 —barrer los ~100 slugs
restantes, ~1.000 peticiones— queda RETIRADA. Esta pasada compró la respuesta con el 30 % de la
muestra: el canal de las mayúsculas está agotado y sólo quedaba OSRM, que ya se había cobrado.**

### 2. Las cuatro licencias NO COMERCIALES quedan nombradas, y el bar que las pedía cae igual

`134-P1` **REFUTADA**: residuo **16 → 12**, bar *< 8*. Las **4 CC BY-NC** quedan nombradas
(`CC-BY-NC-SA-4.0` ×2, `CC-BY-NC-4.0` ×2), **0 regresiones** de familia y **0** de concesión, y
el **control de ORDEN** —el riesgo que el sobre nombró antes de medir— pasa. Ver `agents/top.md`
para la tabla y `Patrón 273` para por qué añadir filas no podía bastar.

### 3. `134-P2` ACIERTO a 8 de 8, tras un `132-D1` cometido dentro del arreglo de `132-D1`

El aviso corto de la FSF (*«is free software: you can redistribute it and/or modify»*) pasa a
`VERBO_OTORGA` y **los 8 repositorios conceden, con 0 regresiones sobre los 99** que ya
concedían. 🔴 **La primera versión devolvió 7 de 8** porque escribí un **espacio literal** entre
«and/or» y «modify»: `opentripplanner/OpenTripPlanner` parte la línea justo ahí. ⇒ `134-D1`.
**Y la predicción del sobre sobre `openimis` se cumplió:** los 3 repos de `openimis` **conceden y
siguen sin nombre de familia**, así que el titular honesto no es «8 de 8» sino **«8 conceden y 3
siguen sin nombre»**.

### 4. `134-P3` ACIERTO a 102 celdas, con fichero y línea

**102 de 323** filas publicadas con marcador de no-concesión dicen algo que el fichero del
repositorio contradice; **51 repositorios distintos**; `agents/top.md` y `repos/foundations.md`
con **29 cada uno**. Contado, **no reescrito**. Ver `repos/foundations.md`.

### 5. `134-P5` ACIERTO a 2 de 3, y Japón falló por donde el sobre dijo

Regulación APAC **por país** contra dominios oficiales: **China** (medidas provisionales de IA
generativa, vigentes desde el 2023-08-15, con obligación de registro de algoritmo) y
**Singapur** (IMDA, *Model AI Governance Framework for Agentic AI* **v1.5, 20 de mayo de 2026**)
✅. **Japón** se encontró, está fechado (2025-12-19, art. 13) y es **explícitamente voluntario**:
soft law, no norma. **Exactamente lo que el sobre predijo.** Ver `intel/market.md`.

### 6. 🔴 El canal global de repositorios se agotó: 7 verificados, 0 nuevos, 0 filas añadidas

`134-P6` **REFUTADA a 0**. Los 7 repositorios verificados con la licencia **leída del fichero**
ya estaban todos en esta KB. **No se añade ni una fila**, y se dice en vez de rellenar.
`134-P7` **CONTROL**: el canal regional vuelve a dar **0 repositorios publicables**
(**vigésima** saturación), **con control positivo pasando en la misma corrida** — las consultas
globales sí devolvieron repositorios verificables, así que el 0 regional significa algo.

## 2026-12-30 — pasada 133: 🥇🥇🥇 **Cuatro licencias Creative Commons NO COMERCIALES estaban archivadas como «concede» sin nombre de familia, y la causa es que la tabla del lector no tiene ni una entrada NonCommercial**

> **Serie de ruido #73.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 72) + 1` —
> **el campo va 50 ids por debajo, decimonovena pasada consecutiva.** 🔴 Y la trampa de esta serie
> sigue viva: el máximo CRUDO de un `grep` da `#241`, de la banda **ABANDONADA** `#198`–`#241`
> (`94-D3`); publicar desde ahí rompería la serie viva saltando 170 ids (`132-D3`).
> **Publicada UNA sola vez, en este fichero.**

### Lo nuevo esta semana, en agentes y *skills*

**5 repositorios nuevos con la concesión LEÍDA del fichero** (`133-P5`, bar ≥ 2). Verificación:
existencia por `git ls-remote --exit-code`, metadatos por `gh api search/repositories`
**con espacios, nunca con `+`** (`132-D2`), licencia **abriendo el fichero**.
🔴 **Ninguna fila usa el campo `license` de la API.** Tabla completa en `agents/top.md`.

| Nuevo | Licencia (leída) | ★ | Región | Qué es |
|---|---|---|---|---|
| [`atlas-doc/atlas-flight-booking-skill`](https://github.com/atlas-doc/atlas-flight-booking-skill) | **Apache-2.0** (11.357 B) | 15 | Global | *skill* de búsqueda y reserva de vuelo para agentes |
| [`MissiaL/travel-search-ru-mcp`](https://github.com/MissiaL/travel-search-ru-mcp) | **MIT** (1.064 B) | 2 | EMEA | MCP remoto de búsqueda de viaje |
| [`TracksideTransport/gtfs-mcp`](https://github.com/TracksideTransport/gtfs-mcp) | **MIT** (1.062 B) | 0 | Global | MCP de GTFS estático y GTFS-Realtime |
| [`cleven12/tanzania-tourism-cms`](https://github.com/cleven12/tanzania-tourism-cms) | **MIT** (1.063 B) | 1 | EMEA | CMS Strapi v5 para operador turístico |
| [`muchaisam/Tours-Travel`](https://github.com/muchaisam/Tours-Travel) | ⚠️ **GPL-3.0** (35.149 B) | 37 | EMEA | plataforma Laravel de reserva con Stripe |

🔴 **Un sexto candidato concedía y NO se cuenta como nuevo: `stayingapi/hotel-mcp` ya estaba
publicado** en `agents/top.md:1045` (entonces 2★ / 2026-07-21; hoy 3★ / 2026-12-26).
**Se dice en vez de inflar el número a 6.**

### 🥇 El hallazgo: *skills* de viaje bajo licencias que prohíben facturar

De los **16 cuerpos que CONCEDEN sin que el lector nombre familia**, **4 son Creative Commons
NonCommercial** y dos más del residuo son **PolyForm Noncommercial**. Uno de los PolyForm,
[`mater1996/travel-planning`](https://github.com/mater1996/travel-planning), **apareció recomendado
en una de las búsquedas obligadas de esta misma pasada** como «proyecto Python de planificación de
viaje».

🔑 **El riesgo de `Patrón 266` no era sólo que un repo de «travel» no fuera de viaje: es que SEA de
viaje, tenga estrellas, lo recomiende un recopilatorio y su fichero prohíba el uso comercial.**
🔴 **Y el lector lo presentaba como «concede».** ⇒ `Patrón 269`.

### Canal regional: decimonovena saturación, esta vez CON control positivo

| Canal | Resultado |
|---|---|
| **CONTROL +** (`language:python stars:>50000`) | ✅ devuelve filas — **el canal funciona** |
| **CONTROL −** (término inexistente) | ✅ `total_count=0` — **el cero significa algo** |
| REGIONAL (NA · EMEA) | **0 filas** |
| REGIONAL (APAC · LATAM) | **6 filas, todas ≤ 1★, ninguna publicable** |
| GLOBAL | **5 repositorios nuevos publicados** |

🔑 **`132-D2` obligaba a no declarar saturación sin un control positivo en la misma corrida y con la
misma sintaxis. Se corrió, y por eso esta vez el 0 es un dato y no una `+` mal puesta.**

## 2026-12-30 — pasada 132: 🥇🥇🥇 **El lector de producción declaraba SIN CONCESIÓN un BSD-3-Clause verbatim, y encima disparaba su negación: el veredicto era el INVERSO del correcto. La causa es un salto de línea, y los 24 textos canónicos NO PUEDEN verlo**

> **Serie de ruido #72.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 71) + 1` —
> **el campo va 48 ids por debajo, decimoctava pasada consecutiva.** 🔴 Y la trampa de esta serie
> se evitó a propósito: `grep` de `#NN` sobre los ocho ficheros devuelve una banda `#198`–`#241`
> que **NO es esta serie** sino la numeración que `94-D3` dejó documentada como **ABANDONADA**.
> Leer el máximo crudo habría publicado `#242` y roto la serie viva.
> **Esta sección se escribió con el sobre `compose/predictions_pasada132.md` ya commiteado
> (`36b9374`) ANTES de la primera búsqueda.**

### El hallazgo, en una línea

**`phpvms/phpvms` (204★, vivo hoy) trae un `LICENSE` que es un BSD-3-Clause VERBATIM de libro.**
El lector de producción `lector_concesion_v4.py` lo leía así:

| canal | lo que devolvía | lo correcto |
|---|---|---|
| `familia()` | `None` | `BSD-3` (por la cláusula de no-endoso) |
| verbos de otorgamiento | **0 de 13** | 1 (el verbo BSD) |
| **`NIEGA`** | 🔴 **dispara: «All rights reserved» sin verbo** | no debe disparar |
| **veredicto** | 🔴 **`SIN_CONCESION_LOCALIZABLE`** | **CONCEDE** |

🔑 **No es que no lo viera: es que lo veía al revés.** Un BSD permisivo quedaba archivado con la
misma etiqueta que un repositorio sin licencia, y la negación que disparaba es precisamente la
frase que **todo** BSD contiene («All rights reserved» va en la cabecera del propio BSD).

### La causa, medida y no supuesta

El patrón del verbo BSD es
`Redistribution and use in source and binary forms.{0,200}?are permitted`.
El fichero de `phpvms` parte la línea así:

```
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:
```

**La distancia entre «forms» y «are permitted» es de 81 caracteres — holgadamente dentro de la
ventana `{0,200}`.** Lo que falla es otra cosa: **`.` no cruza el salto de línea.** Medido:

| prueba | resultado |
|---|---|
| `re.search(patrón, texto, re.M)` | **False** |
| `re.search(patrón, texto, re.M \| re.S)` | **True** |

### 🔴 Y esto es lo que ningún control de esta KB podía detectar

| corpus | ¿casa SIN la bandera? | ¿casa CON la bandera? |
|---|---|---|
| `BSD-2-Clause.txt` canónico (SPDX) | ✅ **sí** | ✅ sí |
| `BSD-3-Clause.txt` canónico (SPDX) | ✅ **sí** | ✅ sí |
| `phpvms/phpvms` **real** | 🔴 **NO** | ✅ sí |

🥇 **Los dos textos canónicos casan CON y SIN la bandera, así que el conjunto de validación de
esta KB es incapaz de revelar el fallo.** La diferencia no está en la licencia: está en **cómo
parte las líneas quien la copia**. SPDX la distribuye con un ancho de línea y `phpvms` con otro.
⇒ `Patrón 265`.

🔑 **Y es el espejo exacto de `131-P1`.** La pasada anterior midió un arreglo *validado sobre los
canónicos* que **el corpus real no ejercitaba** (0 de 63). Ésta encuentra un fallo que **los
canónicos no pueden ver** y que **el corpus real sí ejercita**. **Juntas dicen una sola cosa: el
corpus canónico de SPDX no es un sustituto del corpus real, y no lo es en NINGUNA de las dos
direcciones.**

### El arreglo, y por qué es global

`re.S` en `concede()`, medido sobre **126 ficheros** (24 canónicos + 81 cuerpos de la 128 + 21
cuerpos nuevos de esta pasada):

| alcance del arreglo | veredictos corregidos | regresiones |
|---|---|---|
| sólo el patrón BSD | **1** (`phpvms`) | **0** |
| **`re.S` global en los 14 patrones** | **1** (el mismo) | **0** |

**Sobre este corpus los dos arreglos son indistinguibles.** Se eligió el global **no por una
ganancia medida — no la hay — sino porque elimina la CLASE entera**: cualquier patrón con
`.{0,N}` entre dos palabras es sensible al salto de línea, y hay 6 patrones más con esa forma.
🔴 **La evidencia de que no regresiona son 126 ficheros, y se dice así en vez de decir «es
seguro».** Publicado en `compose/lector_concesion_v5.py`; **autotest: PASAN.**

### Agentes nuevos publicados esta pasada (concesión LEÍDA DEL FICHERO)

**`132-P4` pedía ≥ 2 repositorios de viaje nuevos. Se verificaron 11 y se publican 7.**
Ninguna fila usa el campo `license` de la API.

| Agente / herramienta | Repo | Licencia (leída) | ★ | Creado | Último push |
|---|---|---|---|---|---|
| mini-macau — visualización 3D trilingüe del transporte público y la aviación de Macao | [`asdfghj1237890/mini-macau`](https://github.com/asdfghj1237890/mini-macau) | **MIT** ✅ leída | 647 | 2026-04-16 | 2026-12-30 |
| flyprint — todos tus vuelos sobre un globo; reproduce cualquier trayecto | [`billpwchan/flyprint`](https://github.com/billpwchan/flyprint) | **MIT** ✅ leída | 54 | 2026-11-22 | 2026-12-29 |
| huitravel-mcp — servidor MCP remoto de búsqueda B2B de hotel y entradas de atracciones | [`huizhi2026new/huitravel-mcp`](https://github.com/huizhi2026new/huitravel-mcp) | **MIT** ✅ leída | 32 | 2026-11-20 | 🔴 2026-11-20 |
| ha-flight-prices — integración Home Assistant: vuelo ida y vuelta más barato | [`flaviorighi/ha-flight-prices`](https://github.com/flaviorighi/ha-flight-prices) | **MIT** ✅ leída | 22 | 2026-11-04 | 2026-12-28 |
| partiu — rastreador de vuelos autoalojado; alternativa a TripIt, parsea correos de aerolínea | [`thiagodsti/partiu`](https://github.com/thiagodsti/partiu) | **MIT** ✅ leída | 15 | 2026-03-16 | 2026-12-30 |
| thebookingkit — primitiva de reserva *headless*: esquema, scheduling, disponibilidad | [`zainalshanan/thebookingkit`](https://github.com/zainalshanan/thebookingkit) | **MIT** ✅ leída | 15 | 2026-03-08 | 2026-12-27 |
| konaklamaflow — operación de reservas hoteleras con privacidad primero | [`erenariel/konaklamaflow`](https://github.com/erenariel/konaklamaflow) | **MIT** ✅ leída | 15 | 2026-11-12 | 2026-11-20 |

🔴 **`huitravel-mcp` se publica CON su defecto a la vista: creado y empujado el MISMO día
(2026-11-20) y sin un solo commit desde entonces, con 32★.** Un repositorio de un día con
estrellas y sin mantenimiento **no es una base**; se publica porque su concesión es real y
verificada, y se marca para que nadie lo tome por un proyecto vivo. **`konaklamaflow` tiene el
mismo perfil, ocho días de vida.**

### Lo que NO se publicó, y por qué

Las consultas obligadas devolvieron, con licencia permisiva verificable, repositorios que **no son
de viaje**: `renefichtmueller/adaptive-llm-gateway` (21★, Apache-2.0, pasarela de LLM),
`icyberdeveloper/tbank-mcp` (69★, MIT, MCP de un banco),
`100yenadmin/hermes-personal-assistant` (406★, Apache-2.0, agente genérico de formularios).
🔴 **Se nombran aquí y NO se escriben como fila: rellenar con una licencia verificada sigue siendo
rellenar** (condición sellada antes de buscar, heredada de `retail` `89-P5`).

### 🔴 La colisión de vocabulario que contamina toda búsqueda de este vertical

Medido esta pasada sobre las consultas del canal de API. **Las palabras del dominio de viaje son
homónimas de otros dominios enteros**, y el ruido no es marginal:

| término | lo que devuelve de verdad | ejemplo medido |
|---|---|---|
| **airport** | 🔴 listas de proxys/VPN en chino («机场» = aeropuerto = proxy) | `everett7623/airport-recommendations-2026` (**2.131★**), `dongchengjie/airport` (868★) |
| **travel** | depuradores de *time-travel* | `NVlabs/TimeTravelContainer`, `HullaBrian/ida-ttd`, `GasYt/GasChronoDAG` |
| **hotel** | videojuegos | `Zexyen/Hotel-Luigi` (264★), `tools81/hotel-mario-static-recomp` |
| **transit** | audio y astronomía | `transit-audio/transit` (95★), `jdeast/EXOFASTv2`, `3fon3fonov/exostriker` |

🔑 **`everett7623/airport-recommendations-2026` tiene 2.131★ y encabeza la consulta de
«airline OR airport»: es, con diferencia, el repositorio más estrellado que devuelve este canal, y
no tiene NADA que ver con aviación.** Un pipeline que ordene por estrellas sin filtro de dominio
publicaría eso como el hallazgo del mes. ⇒ `Patrón 266`.

**Y hay una capa peor: spam de SEO con forma de viaje.** Tres repositorios distintos, con el mismo
nombre de 88 caracteres y 76–95★, creados en días consecutivos:
`…/coregold-usdt-vcc-ai-hiking-route-warning-verified-travel-outdoor-gear-guide` (76★ y 77★) y
`…/coregold-usdt-vcc-overseas-travel-flights-hotels-shopping-guide` (95★). **Mezclan cripto
(`usdt`, `vcc`) con palabras de viaje y citan un suceso real fechado (excursionistas atrapados el
13-12-2026) para darse verosimilitud.** 🔴 **Ninguno declara licencia. Ninguno se publica.**

---
## 2026-12-30 — pasada 131: 🥇🥇🥇 **La bandera que cinco pasadas pidieron arreglar está bien, y este corpus NO la ejercita: 0 de 63 repositorios cambian de veredicto. El arreglo era correcto y la conclusión es sobre el PLAN DE TRABAJO, no sobre el lector**

> **Serie de ruido #71**, desde `max(campo de flota 23, máximo local LEÍDO 70) + 1`.
> **El campo de flota va 47 ids POR DEBAJO del máximo real — decimoséptima pasada consecutiva.**
> Sobre sellado en `bccb572` ANTES de la primera búsqueda; marcador en
> `compose/predictions_pasada131_scored.md`.

**`131-P1` REFUTADA, y refutada donde el propio sobre dijo que caería.** El bar pedía que añadir
`re.I` a `concede()` cambiara el veredicto en **≥ 2 de los 63** repositorios con cuerpo cacheado.
**Midió 0.** El sobre había escrito, antes de medir: *«la predicción que puede caer, y creo que
caerá: saldrá 0 o 1»*, con la razón correcta — **las cuatro familias que fallaban (`EPL-2.0`,
`ODbL-1.0`, `BUSL-1.1`, `Elastic-2.0`) son familias de DATO y de FUENTE-DISPONIBLE, y el corpus de
agentes de viaje está hecho de MIT, Apache y GPL.**

🔑 **El enunciado publicable no es «la bandera no sirve».** Sobre los 24 textos canónicos la bandera
**recupera 3 de 4** (`BUSL-1.1`, `EPL-2.0`, `Elastic-2.0`) y reproduce exactamente lo que la 130
midió. **El enunciado es: cinco pasadas arreglando el lector han estado arreglando un fallo que este
corpus no ejercita.** Eso es una conclusión sobre **dónde gastar la próxima pasada**, no sobre el
clasificador. ⇒ `Patrón 261`.

🔴 **Y queda UNA familia que `re.I` no arregla: `ODbL-1.0` sigue sin conceder con la bandera puesta.**
Es la licencia de **OpenStreetMap**, es decir, **la capa de datos sobre la que se apoya medio
`repos/foundations.md` de esta KB**. **La única de las cuatro que de verdad importa en travel es la
única que el arreglo no toca.**

### Lo que sí se ganó esta pasada: la familia sin nombre, resuelta por el verbo

**`131-P2` ACIERTO limpio: 3 de 3 recuperadas, 0 falsos positivos sobre los otros 21 textos.**
`BSD-2-Clause`, `BSD-3-Clause` y `Unlicense` **no contienen su propio nombre** en su texto canónico
(`Patrón 257`), así que `familia()` devolvía `None` **aunque los tres conceden** — y esta KB archiva
`familia: None` como *«sin concesión localizable»*.

🔑 **El sobre predijo el filo exacto y el filo apareció: `BSD-2` y `BSD-3` comparten el verbo
literal.** Se distinguen **no por el verbo sino por la tercera cláusula**, la de no-endoso
(*«Neither the name of … may be used to endorse»*). Con ese discriminante salen **3 de 3 y no 2 de 3
con una ambigüedad**. ⇒ `Receta P131-1`.

### Agentes nuevos de esta pasada

Tres con la concesión **leída del fichero**: [`inhotel-io/govisit-toolkit`](https://github.com/inhotel-io/govisit-toolkit)
(**MIT**, 8★, push **de hoy**), [`wang-bool/travel-story-dsh`](https://github.com/wang-bool/travel-story-dsh)
(**MIT**, 9★) y [`ran-net/hotel-booking-assistant`](https://github.com/ran-net/hotel-booking-assistant)
(**MIT**, 2★, y **sirve `LICENSE.txt`, no `LICENSE`**). Ver `agents/top.md`.

🔴 **Y dos que no declaran nada en ningún canal**, con los dos canales probados:
[`shouzhuoshouzhuo/FloatTrip`](https://github.com/shouzhuoshouzhuo/FloatTrip) (**85★**, push de este
mes, **0 de 15 grafías y README sin una sola mención**) y
[`nbellocam/travel-agent`](https://github.com/nbellocam/travel-agent) (11★, ídem).

---

## 2026-12-30 — pasada 130: 🥇🥇🥇 **El agente de viaje más grande de la pasada (2.357★) concede MIT íntegro y pide el 1 % de cada reserva en un apéndice declarado «opcional» — y por eso NINGÚN instrumento de licencia lo ve: ni el SPDX, ni el verbo, ni esta KB**

> **Serie de ruido #70.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros era **#69** ⇒ se publica
> `max(23, 69) + 1 = #70`. **El campo va 46 ids POR DEBAJO del máximo real**, decimosexta pasada
> consecutiva en que leerlo solo habría re-emitido ids ya usados.
> Barridos de esta pasada: **24 textos canónicos de SPDX** por el test del verbo · **97
> repositorios × 6 rutas × 2 ramas = 1.158 peticiones** por el canal REUSE · **19 grafías** sobre
> 12 candidatos · **460 ficheros** de un clon `--depth 1` para contar cabeceras SPDX.
> **Cero red en `130-P1` (salvo SPDX), `130-P3` y `130-M3`.**

**Lo que esta pasada encontró, y no es lo que venía a buscar.** Venía a arreglar un lector de
licencias (`nominación 1`) y a barrer un canal (`nominación 2`). Las dos se cumplieron —una acertó,
la otra quedó **refutada con denominador**— pero el hallazgo que cambia un pliego está en una fila
nueva: **`letsfg/LetsFG`, 2.357★, empujado anteayer, servidor MCP de búsqueda *y reserva* de vuelos.**

Su `LICENSE` mide **2.173 B**. Las primeras 21 líneas son la **MIT literal**. Luego, tras un `---`:

> *«**COMMERCIAL USE ADDENDUM.** The MIT License above grants full rights for personal and commercial
> use… However, if you integrate LetsFG's booking functionality into a product or service offered to
> third parties, we ask that you contact us… Commercial terms (**optional**, for booking
> integration): Search is free… **Booking fee: 1 % of booking value (minimum $1 USD per booking)**.»*

**Medido en los tres canales que esta KB usa:** el campo `license` de la API devuelve
**`NOASSERTION`** (un estudio que filtre por SPDX lo tira como «sin licencia», **y la MIT está
íntegra**); el lector de esta KB devuelve **`familia: MIT, CONCEDE: true`** y publicaría una celda
**«MIT» a secas**; y **sólo leer el fichero entero enseña el 1 %.**

🔑 **Y aquí está el filo, que es lo contrario de una alarma: el apéndice dice «optional» y «we ask», y
la MIT de arriba condiciona SÓLO el aviso de copyright. Como está escrito NO es una restricción de
licencia — por eso ningún instrumento de licencia puede verlo, y por eso ninguno está roto.**
🔴 **La frontera comercial se ha mudado FUERA de la concesión.** `retail` encontró la MIT con el
alcance recortado (`MIT License (code only)`) y `travel` encontró los módulos *Enterprise* junto a un
core MIT; **esto es el tercer sitio y el más difícil: un texto que no es licencia, dentro del fichero
de licencia.** ⇒ `Patrón 259`.

### Las seis filas nuevas de agente, y las cuatro que no se escriben

`130-P5` pidió **≥ 6** (la 129 pidió 3 y midió 9: *un bar que se cumple al triple mide el bar*) y
midió **10 de 12 conceden, leído el fichero**. 🔴 **Pero sólo 7 son de viaje.** `browser-use`
(MIT, 1.069 B), `All-Hands-AI/OpenHands` (MIT, 1.096 B) y `Shubhamsaboo/awesome-llm-apps`
(Apache-2.0, 11.357 B) están **verificados y deliberadamente NO escritos como agente de viaje**.
Tabla completa en `agents/top.md`. Lo más utilizable, aparte de LetsFG:
**`TelivityAI/otaip`** (Apache-2.0 canónica, 50★, empujado **ayer**) — *Open Travel AI Platform*,
**70 agentes en 10 etapas del ciclo de la transacción**, del mismo autor que el PMS `haip` que esta
KB ya recomienda; y **`openbnb-org/mcp-server-airbnb`** (MIT, **588★**, empujado ayer), que **busca
listados y NO reserva**.

🔴 **Y una ausencia que la prosa escondía: `danatoku/travelcrm-suite` se anuncia *«distributed under
the MIT License»* y NO tiene fichero en 19 grafías.** Segundo caso idéntico a `yealexchen/flyai`
(`128-D4`). **La prosa de un *roundup* no es una concesión, y van dos pasadas seguidas encontrándolo.**

### 🔑 Y el lector de esta KB: dos preguntas, dos fallos, y las familias NO se solapan

`130-P1` corrió `concede()` sobre **los 24 textos canónicos de `spdx/license-list-data`** —por
FAMILIA, no por fichero del corpus (`128-M1`)— **sin tocar el lector antes de medir**.
**ACIERTO justo en el bar: 4 de 24 no conceden** (`EPL-2.0`, ya medido por la 129, más **`ODbL-1.0`,
`BUSL-1.1` y `Elastic-2.0`**, nuevas). **Las cuatro OTORGAN explícitamente**, con la cláusula leída:
EPL *«each Contributor hereby grants Recipient…»*, ODbL *«grants to You a worldwide, royalty-free…»*,
BUSL *«The Licensor hereby grants you the right to copy…»*, Elastic *«The licensor grants you a
non-exclusive, royalty-free, worldwide…»*.

🥇 **`130-M3`, que es más barato y más grande que la cota: TRES de las cuatro se recuperan añadiendo
UN SOLO `re.I`.** `familia()` compara con `re.I` y `concede()` no — **las dos mitades del mismo
lector discrepan en sensibilidad a mayúsculas**, y el discriminante de BUSL y Elastic es literalmente
**la `y` minúscula de «you»**. ⇒ `Patrón 256`. Sólo `ODbL` sobrevive al arreglo: ningún verbo del
listado cubre *«Licensor grants to You»*.

🔴 **Y el segundo eje, que ninguna pasada había mirado: `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense`
NO CONTIENEN SU PROPIO NOMBRE en su texto canónico** (`grep -c` = 0). El lector devuelve
`familia: None` sobre los tres **aunque los tres CONCEDEN**. **Y esta KB archiva `familia: None` como
«sin concesión localizable».** ⇒ `Patrón 257`.
🔑 **Los dos fallos son DISJUNTOS: la intersección entre «no reconoce el verbo» y «no reconoce el
nombre» es VACÍA (medida).** 7 de 24 familias (**29,2 %**) se leen mal en al menos un eje, **y
mirando sólo uno de los dos ejes no se ve el otro** — que es exactamente lo que llevaba pasando.

### 🔴 `130-D2` — y el mismo error, en MI instrumento, cazado antes de publicar su número

La primera medida del segundo eje dijo **6 familias sin nombre** e incluía `GPL-2.0`, `GPL-3.0` y
`LGPL-2.1`. **Es falso, y el fallo era mío:** busqué el patrón sobre el texto CRUDO, y `familia()`
busca sobre la cabecera **PLEGADA** con `" · "`. El patrón
`GNU GENERAL PUBLIC LICENSE.{0,40}Version 3` exige «Version 3» a 40 caracteres y **`.` no cruza el
salto de línea**: en el texto crudo el título canónico lleva un `\n` en medio. **La verdad son 3; las
otras 3 eran un artefacto de MI normalización.**
🔑 **Es `Patrón 244` otra vez —la unidad decide el número—, y esta vez la unidad era el PLEGADO DE
LÍNEA. Sexta pasada seguida de la misma ley, y la diferencia que importa es que se aplicó al
instrumento ANTES de publicar su resultado.**

**MARCADOR: 4 ACIERTO (`P1`, `P4`, `P5`, `P6`) · 2 REFUTADA (`P2`, `P3`) · `P7` control, excluido.**
🔑 **Y las dos refutadas valen más que dos de los aciertos:** `130-P2` barrió **97 repositorios y
1.158 peticiones** para decir que el canal REUSE en `travel` es **un singleton** (`transitous` y nadie
más) — *un cero con denominador no es silencio*; y `130-P3` cayó porque **7 de 20 celdas publican un
tamaño en bytes SIN huella**, y un tamaño sin huella no identifica un cuerpo. Detalle en
`repos/trending.md` y en `intel/trends.md`.

## 2026-12-30 — pasada 129: 🥇🥇🥇 **El repositorio que esta KB recomendaba como base y declaraba «sin concesión localizable» concedía por REUSE — datos CC0 y código AGPL — y el campo `license` de la API devuelve `null` justo ahí**

> **Serie de ruido #69.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros era **#68** ⇒ se publica
> `max(23, 68) + 1 = #69`. **El campo va 45 ids POR DEBAJO del máximo real**, decimoquinta pasada
> consecutiva en que leerlo solo habría re-emitido ids ya usados.
> Barridos de esta pasada: **15 grafías × `main`** sobre `transitous` (154 ramas en `ls-remote`) ·
> **81 cuerpos cacheados** re-medidos por huella con y sin salto final · **109 filas de tabla**
> censadas sobre 21 slugs · **12 candidatos nuevos** a 15 grafías · **5 dominios** probados para el
> primario del `2026/1744`. **Marcador: 3 ACIERTO / 3 REFUTADA**, y es el mejor de las últimas
> pasadas precisamente por eso.

**`129-P3`, ACIERTO por la causa nombrada.** El sobre predijo *«aparece una concesión bajo una ruta
de estilo REUSE (`LICENSES/`, `REUSE.toml`, `.reuse/dep5`), que NO es ninguna de las 6 grafías de la
128»*. Medido: **`REUSE.toml` (807 B), `LICENSES/CC0-1.0.txt` (7.048 B) y
`LICENSES/AGPL-3.0-only.txt` (34.020 B), los tres HTTP 200**; `.reuse/dep5` 404 y las 11 grafías
clásicas 404. **Los datos (`feeds/**.json`) son CC0-1.0; el código es AGPL** (cabecera SPDX de
`src/fetch.py`). ⇒ `Patrón 252`, `Receta P129-1`.

🔑 **Y la lección se aplicó en la misma hora, no se dejó nominada:** el barrido de candidatos nuevos
de esta pasada (`129-P5`) ya incluye `REUSE.toml` y `LICENSES/*` entre sus 15 grafías.

**`129-P1`, REFUTADA — y la refutación salió de arreglar MI PROPIO instrumento.** El bar pedía
**≤ 8 contradicciones Y ≥ 2 en un mismo slug**. La **v1** del clasificador dijo **4 contradicciones
en 3 slugs** y el bar quedaba cumplido. **La v2 dice 1.** Tres de las cuatro eran artefactos míos:

| Fila | v1 decía | Qué era en realidad |
|---|---|---|
| `repos/trending.md:1500` | `ddoeppner/awesome-one-record` afirma **MIT** y no CC0 | 🔴 **La fila es de `unseen1980/awesome-travel`.** El slug sólo aparecía en la PROSA de la última celda (*«mismo caso que…»*) ⇒ `129-D2` |
| `verticals/solutions.md:5588` | `transitous-licenses` dice *«sin fichero»* | 🔴 **La fila cubre DOS slugs** y el *«sin fichero»* era del OTRO (`transitous`) ⇒ `129-D2b` |
| `repos/foundations.md:7719` | `mak4lab` afirma **CC-BY** y no CC0 | 🔴 **Es una TABLA DE AUDITORÍA**: esa columna es *«celda ANTERIOR»* y la siguiente ya dice CC0. **Citar el valor viejo es su función** ⇒ `129-D3` |

**La única contradicción real, y sí hay que corregirla:** `intel/market.md`, bajo una cabecera que
dice literalmente **«concesión leída del fichero»**, publica
*«**CC-BY (Creative Commons), 7.048 B**, `sha12 a2010f343487`»* para `mak4lab/aphis-pet-travel-data`
— **y esos 7.048 B con esa huella SON el CC0 canónico.** La celda cita los bytes correctos y les
pone la familia equivocada. **Corregida en esta pasada, en su sitio, con la convención de tachado.**

**`129-P4`, REFUTADA, y por el mismo defecto de unidad.** El bar pedía **≥ 3 cuerpos con un
`owner/repo` ajeno**. Primera medida: **9**. Al mirar **qué clase de fichero** era cada uno:
**6 son `README.md` y 2 son `NOTICE`** —donde nombrar otro proyecto es legítimo— y **de los 59
FICHEROS DE CONCESIÓN cacheados, exactamente 1 nombra un repositorio ajeno: `legalize-dev/legalize-eu`,
que la 128 ya declaró.** **Resultado: 0 casos nuevos.** 🔑 **La concesión desplazada es un singleton,
no una clase, y la nominación 2 estaba sobredimensionada.** ⇒ `Patrón 253`.

**`129-P6`, REFUTADA, y con los cinco códigos en la mano.** Predije que un boletín nacional serviría
el `Reglamento (UE) 2026/1744`. **Los cinco dominios probados devuelven `403 connect_rejected` en el
proxy de agente** (`lexparency.org`, `boe.es`, `eur-lex.europa.eu`, `op.europa.eu`,
`legislation.gov.uk`) y `WebFetch` devuelve `ENOTFOUND`. 🔑 **Lo que corrige 35 pasadas de esta KB:
`legislation.gov.uk` y `lexparency.org` NO SON DOMINIOS DE LA UE y también están rechazados. El
bloqueo es la lista de permitidos de ESTA SESIÓN, y no tiene nada que ver con la UE.**

**Agentes nuevos, leyendo el fichero (`129-P5`, ACIERTO con bar generoso: pedía 3, dieron 9):**
🥇 **`agoda-com/api-agent` (MIT, 1.079 B, 304★)** — una OTA real publicando su forma de exponer API a
un agente · **`alibaba-flyai/flyai-skill` (MIT, 1.322★)**, que **no** es `yealexchen/flyai` ·
**`JourniOne-ai/JourniOne-Planning-Skills` (MIT, 1.218★)** · **`Danceiny/gotry` (MIT, 281★,
empujado 2026-12-29)** · `zero-to-mastery/travel-guide` (MIT, 120★) ·
`Fieldy76/Agentic-Travel-Planner` (MIT, 11★, 7 meses parado).
🔴 **Tres NO se escriben:** **`MikkoParkkola/trvl` es `PolyForm Noncommercial 1.0.0`** —prohíbe el
uso comercial, y tanto la API (`NOASSERTION`) como el lector de esta KB (`familia: None`) lo archivan
igual que un fichero ausente—; **`michaelpersonal/trip-optimizer`** da 404 en 15 grafías con el repo
vivo; y **Huly (`hcengineering/platform`) es EPL-2.0, no Apache-2.0** como dice el roundup.


## 2026-12-30 — pasada 128: 🥇🥇🥇 **El lector de licencias de producción declaraba SIN CONCESIÓN la familia que esta KB más publica, y el corpus que lo validaba no contenía ni una fila de esa familia**

> **Serie de ruido #68.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros era **#67** ⇒ se publica
> `max(23, 67) + 1 = #68`. **El campo va 44 ids POR DEBAJO del máximo real**, decimocuarta pasada
> consecutiva en que leerlo solo habría re-emitido ids ya usados.
> **Un id por PASADA, no uno por fichero** (eso es de `retail`).
> `128-P1` **ACIERTO** (0 y 0, exacto) · `128-P1b` **ACIERTO** (1 de 10 controles falla, **y es el
> `CC0-1.0` que el sobre nombró**) · `128-P2` **ACIERTO** (7 nombran el extracto, **1** su licencia) ·
> `128-P3` **ACIERTO** (6 de 6, bar ≥ 4, **y por la causa nombrada en el sobre**) ·
> `128-P4` **ACIERTO** (4 de 4 huecos, bar ≥ 2) · `128-P5` **ACIERTO** (0 repos, 14ª saturación,
> **es un control y NO cuenta**) · `128-P6` **ACIERTO** (inalcanzable **con el código en la mano**) ·
> `128-P7` **ACIERTO** (3 filas, bar ≥ 2).

🔴 **7 de 7 cotas ACERTADAS no es un buen marcador, y el fichero lo dice antes que nadie.**
`128-P1` tenía un bar que **no podía perder** (*«un control no muta al instrumento»* es casi una
tautología: lo medí, dio 0 y 0, y no enseñó nada). `128-P4` pedía 2 de 4 y dio 4 de 4 — **bar
generoso**. 🔑 **Todo el valor de la pasada está en `128-P1b`, la única cota que podía caer de
cualquier lado, y —sobre todo— en una población que NINGÚN bar cubría: los 33 repositorios
publicados con celda CC0.** El sobre preguntó *«¿falla algún control?»* y nunca preguntó *«¿a
cuántas filas publicadas les afecta?»*. **La respuesta es 21.** ⇒ `Patrón 249`.

**Agentes nuevos verificados LEYENDO el fichero de concesión — 3, y los 3 se escriben como fila.**

| Agente | Repo | Licencia (LEÍDA) | Stars | Push |
|---|---|---|---|---|
| Embabel Agent | [`embabel/embabel-agent`](https://github.com/embabel/embabel-agent) | **Apache-2.0** (11.357 B) | 4.594 | 2026-12-30 |
| Wander Agent | [`virajmishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) | **MIT** (1.069 B) | 11 | 2026-10-04 |
| Yuntu | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B) | 54 | 2026-11-23 |

🥇 **`embabel/embabel-agent` cierra un hueco que la propia 127 abrió:** publicó `embabel/tripper`
—el planificador— **sin el framework sobre el que corre.** 4.594★ y empujado hoy mismo.

🔴 **`yealexchen/flyai`, primer resultado de la consulta obligada, NO se escribe como fila:** su
README declara MIT **dos veces** y **no hay fichero de concesión en 5 grafías sobre `main`**;
`search/repositories` da **422** mientras `ls-remote` y `raw` responden. **Prosa de README ≠
concesión.** 🔴 **`pydevcasts/travelai`: `raw` 404 + `search` 422 ⇒ no existe.**

**Defectos de esta pasada:** `128-D1` (la alternativa `TERMS AND CONDITIONS\s*$` del patrón GPL
dispara sobre la **cabecera de sección de la Apache-2.0 canónica** ⇒ 6 de 6 filas multiverbo eran
ese falso positivo, y **`127-D2` se arregló en la dirección equivocada**: ordenó por autoridad un
verbo que **no debía estar en la lista**) · `128-D2`/`b`/`c` (**tres formas del CC0**, cada una
hallada en el residuo del arreglo anterior: 0 → 18 → 19 → 21) · `128-D3` (**las anclas de higiene
que la 127 publicó ya eran falsas al publicarlas**: dijo `562/4732/9898/14546` y hoy `grep` da
`562/4784/10006/14715`, porque **la propia 127 insertó y corrió sus tres anclas posteriores**) ·
`128-D4` (README en prosa como concesión) · `128-D5` (`git ls-remote` pidiendo credenciales **no es
un 403 ni un problema de permisos**: es como falla aquí un repo inexistente) · `128-D6` (las celdas
de esta KB llevan **`7.047 B` 19 veces y `7.048 B` 38 veces** para el MISMO cuerpo canónico —
el discriminante es **el salto de línea final**, familia de `127-D8`, ahora dentro del dato
publicado).


## 2026-12-30 — pasada 127: 🥇🥇🥇 **La nominación mejor puntuada de la pasada anterior pedía arreglar algo que ya estaba bien, y la regla que sí pedía implementar negó la primera licencia real que tocó**

> **Serie de ruido #67.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros era **#66** ⇒ se publica
> `max(23, 66) + 1 = #67`. **El campo va 43 ids POR DEBAJO del máximo real**, decimotercera
> pasada consecutiva en que leerlo solo habría re-emitido ids ya usados.
> **Un id por PASADA, no uno por fichero** (eso es de `retail`).
> `127-P1` **ACIERTO** (3 de 29 dejan de conceder, bar ≥ 2) · `127-P2` **ACIERTO** (0 de 9) ·
> `127-P2b` **ACIERTO** (3 comparaciones reales, bar ≥ 3) · `127-P3` **REFUTADA** (1 nueva, bar ≥ 2) ·
> `127-P4` **ACIERTO** (35 barridas, 2 divergen) · `127-P5` **ACIERTO** (0 repos, 13ª saturación,
> **es un control y no cuenta**) · `127-P6` **REFUTADA la predicción, ACIERTO el bar** (3 de 4
> huecos cerrados) · `127-P7` **ídem** (4 repos nuevos verificados).

**Agentes nuevos verificados LEYENDO el fichero de licencia — 4, y sólo 2 se escriben como fila.**

| Agente | Repo | Licencia (leída) | Stars | Push | Veredicto |
|---|---|---|---|---|---|
| Tripper | [`embabel/tripper`](https://github.com/embabel/tripper) | **Apache-2.0** (11.357 B) | 154 | 2026-03-14 | ✅ **la pieza JVM que faltaba** |
| Agentic Travel Planner | [`Fieldy76/Agentic-Travel-Planner`](https://github.com/Fieldy76/Agentic-Travel-Planner) | **MIT** (1.056 B) | 11 | 2026-05-17 | ✅ pequeño, íntegro |
| hermes-travel-cli | [`lesterppo/hermes-travel-cli`](https://github.com/lesterppo/hermes-travel-cli) | MIT (1.074 B) | **1** | 2026-09-24 | 🔴 **no se escribe: rellenar con licencia verificada sigue siendo rellenar** |
| youxia-travel-agent | [`AKADONG8/youxia-travel-agent`](https://github.com/AKADONG8/youxia-travel-agent) | MIT (1.080 B) | **0** | 2026-10-20 | 🔴 ídem |

🔴 **`zhuohanl/multi-agent-travel-planner-a2a-interop` (9★): `LICENSE` → HTTP 404 y la API dice
`None`. SIN CONCESIÓN ⇒ no utilizable.** Se nombra para que la 128 no lo re-descubra.

🥇🥇🥇 **El hallazgo del día es sobre el método, no sobre un agente.** La nominación 2 de la 126,
puntuada 🥇🥇🥇, ordenaba *«hacer `familia()` insensible a caja»*. **Ya lo era desde la pasada 122**
(`re.I` en `por_titulo` y en `por_cuerpo`), y se probó por comportamiento: **0 de 9 cuerpos cambian
de familia al plegar la caja a minúsculas y a mayúsculas.** La sensibilidad vivía en
`compose/pasada126_caja.sh`, **un control de usar y tirar escrito con `case` de bash**. ⇒
`Patrón 247`: **verifíquese la premisa de una nominación contra el instrumento de PRODUCCIÓN antes
de obedecerla; si no se reproduce, eso ES el hallazgo.**

🥇🥇 **Y la regla que sí había que implementar falló en su estreno.** `lector_concesion_v3.py`
implementa el verbo de otorgamiento de `Patrón 243` y declaró **NO CONCEDE** la **OSL-3.0 íntegra**
(10.365 B) de `Qloapps/QloApps`, **porque el patrón exigía «Licensor *hereby* grants» y la OSL
escribe «Licensor grants»**. 🔑 **La 126 estuvo a una minúscula de un error PERMISIVO; la 127
cometió uno RESTRICTIVO. Los dos instrumentos corrieron sin un solo error.** ⇒ `Patrón 246`.

📉 **Canal global: NO está agotado, y la 126 lo declaró agotado de más.** Cambiando la FORMA de la
pregunta (nombre de framework; calificador `repo:` en vez de palabras clave) **0 → 4 repos
verificados**. `Fieldy76/Agentic-Travel-Planner` **no rankea por palabras clave y sí responde a
`repo:owner/name`.** ⇒ `Patrón 248`. 🔴 **Las consultas regionales genéricas, en cambio, siguen en
0 por 13ª vez: esa saturación es real y por eso ya no mide.**

## 2026-12-30 — pasada 126: 🥇🥇🥇 **El arreglo que esta KB se ordenó a sí misma fabrica una licencia: convierte el `NOTICE` de Apache en una concesión, y lo único que lo frenó fue una minúscula**

> **Serie de ruido #66.** `126-P1` **REFUTADA** (12 comparables, bar ≤ 8) · `126-P2` **REFUTADA**
> (1 desajuste real, bar ≥ 2) · `126-P3` **ACIERTO** (2 de 5, bar ≥ 2) · `126-P4` **REFUTADA**
> (0 de 5) · `126-P5` **ACIERTO en 0** (duodécima saturación regional) · `126-P6` **REFUTADA**
> (0 repos nuevos, cuarta pasada con el canal global agotado).
> Sobre sellado en `compose/predictions_pasada126.md`, **commiteado antes de la primera
> búsqueda** (`2d0a0e5`). **2 ACIERTO / 4 REFUTADA.**

### 🥇🥇🥇 El hallazgo: tres canales, tres licencias, y la verdadera es la del medio

`GIScience/openrouteservice` —**base fundacional de esta KB**, 2.020★, `pushed_at` 2026-12-28—
devuelve hoy:

- **API de GitHub:** `GPL-3.0` → error en dirección **RESTRICTIVA**
- **`NOTICE.md` (1.590 B):** *«licensed under the Apache license, Version 2.0»* → error en
  dirección **PERMISIVA**
- **`LICENSE` + `LICENSE.LESSER`:** ✅ **`LGPL-3.0`**, la concesión real

🔑 **Las dos lecturas automáticas fallan en direcciones OPUESTAS sobre el MISMO repositorio y la
correcta es la intermedia.** Para un estudio, el error permisivo es el peor de los dos: **no
produce ningún síntoma.** Publica «Apache-2.0 limpio» y nadie vuelve a mirar.

### 🔴 Y el `NOTICE.md` sólo se libró por la caja de una letra

La nominación 2 de la 125 ordenaba *«título nombra familia y ≥ 400 B ⇒ CONCEDE, sea cual sea el
nombre»*. Aplicada (`126-P3`), hizo conceder **2 de 5** — y **uno de los dos es falso**: el
`NOTICE` de `ZUGFeRD/mustangproject` (2.425 B) es **el boilerplate del apéndice de Apache**, que
REMITE a la licencia y no la concede. **`openrouteservice` no pasó únicamente porque su `NOTICE`
escribe «Apache license» en minúscula y `familia()` compara con `"Apache License"`.** Con el
matcher insensible a caja —el mismo arreglo que `122-D4` aplicó a las grafías— **la regla habría
publicado Apache-2.0 sobre un repositorio LGPL-3.0.** Control: `compose/pasada126_caja.sh`.
⇒ **`Patrón 243`.** **El bar se ganó, y se ganó por la razón equivocada.**

### 🔴 El barrido de `Patrón 240`: 11, luego 6, luego 1

La nominación 1 pedía barrer *«cuántas transcripciones a mano más hay»* en los instrumentos.
**429 instrumentos · 415 bloques con verbo de reclamo · 174 que citan otro fichero · 39 que
declaran cardinalidad · 12 comparables.** Los desajustes salieron **11 de 12** con una unidad de
comparación, **6 de 6** con otra (que excluyó el único `COINCIDE`) y **1** al leerlos a mano.
🔑 **`Patrón 240` no tenía hermanos: era un caso, no una clase** (`Patrón 245`). **Predije ACIERTO
en `126-P1` y en `126-P2` y las dos salieron REFUTADAS; son las que produjeron los dos patrones.**

### ⬜ Cero agentes nuevos, y el canal agotado medido, no supuesto

Los **10** slugs candidatos devueltos por las cuatro consultas globales **ya estaban los 10 en este
corpus** (`grep -ril`, entre 7 y 12 ficheros cada uno): `yealexchen/flyai`,
`virajmishra1/wander-agent`, `alibaba-flyai/flyai-skill`, `michaelpersonal/trip-optimizer`,
`mater1996/travel-planning`, `Danceiny/gotry`, `Trunks820/Yuntu`, `pydevcasts/travelai`,
`apache/ofbiz-framework`, `Qloapps/QloApps`. **No se añade ninguna fila.**

---

## 2026-12-30 — pasada 125: 🥇🥇🥇 **El buscador lleva TRES pasadas devolviendo este mismo KB, y el hallazgo de la pasada no salió de ninguna búsqueda: salió de abrir un módulo que tres artefactos citaban sin haber abierto**

> **Serie de ruido #65.** `125-P1` **REFUTADA** (5 de 28, bar ≥ 8) · `125-P2` **REFUTADA** (1, bar ≥ 2)
> · `125-P3` **ACIERTO** · `125-P4` **ACIERTO en 0** (undécima saturación regional) ·
> `125-P5` **REFUTADA en 0** · `125-P6` **ACIERTO en 1**. **SCORECARD: 3 ACIERTO / 3 REFUTADA.**

- 🔴 **CERO AGENTES NUEVOS, tercera pasada consecutiva.** Las ocho consultas obligadas devolvieron
  **9 slugs nombrables** y **los 9 ya estaban en el corpus** (comprobado con `grep -ril` sobre los
  ocho ficheros, no a ojo: 12, 10, 8, 8, 7, 4, 3 y 1 ficheros los citaban ya). **El único slug con 0
  citas es `aneelv75/github-trending`, un rastreador de trending que NO es de travel.**
  **Padding con licencia verificada sigue siendo padding** — cuarta aplicación de la lección de
  `retail` pasada 89.
- 🥇 **La nominación que esta pasada tenía que ejecutar NO TENÍA NADA QUE EJECUTAR, y se supo con
  cero red.** `122-D4` (caja en las grafías de licencia) **está arreglado desde la pasada 122**:
  `lector_concesion_v2.py` tiene **36 grafías** e **incluye `license.txt` en minúscula**. Las «21
  grafías» que `Patrón 239` atribuía al módulo son la **transcripción a mano** del comentario de
  `pasada124_canal_tree0.sh`, que **perdió 14 de las 36** — **11 de ellas justo las variantes de
  caja de `122-D4`**. ⇒ **`Kamra-PMS/kamra-pms` es un FALSO POSITIVO** y el «2 de 30» de `124-P3`
  **es 1 de 30**. Ver `Patrón 240`; corolario de `Patrón 239` **retractado in situ sin borrar**.
- 🔴 **Advertencia nueva sobre un agente YA publicado:** `TelivityAI/haip` (Apache-2.0, 73★) trae
  `THIRD_PARTY_LICENSES`, que **no es una concesión** sino **atribución de modelos**: dice que
  **no redistribuye pesos** y que el modelo va aparte como **GGUF para Ollama**, derivado de
  **Gemma 4 E4B** y **Qwen 3.5-4B**. **El código es Apache-2.0 y el modelo es otra cadena de
  licencias que no está en el repositorio.**
- 🟢 **Una fila CORREGIDA en vez de una fila nueva:** `GIScience/openrouteservice` publica
  **`LGPL-3.0` y estaba bien**; la «discrepancia» de la 124 era su propio `head -1`
  (`LICENSE` = GPL, pero **`LICENSE.LESSER` = LGPL** es el que concede). `125-P3` **ACIERTO**.


## 2026-12-30 — pasada 124: 🥇🥇🥇 **Los dos canales de búsqueda llevan DOS pasadas agotados a la vez, y esta vez la señal es más dura: los DIEZ candidatos que devolvieron las ocho consultas YA ESTABAN en el corpus. El buscador está devolviendo este mismo KB**

> **Serie de ruido #64.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros es **`#63`** ⇒ se publica desde
> `max(23, 63) + 1 = 64`. **Octava vez en la flota que leer el campo solo habría re-emitido ids ya
> usados** (40 por debajo). **Una pasada, un id** — convención de `travel`, re-medida contando las
> ocurrencias de `#50`…`#63`, no heredada de `retail` (un id por fichero).

**`124-P5` REFUTADA en 0** (la cota pedía ≥ 2 agentes nuevos verificados por lectura de fichero y de
dominio travel) · **`124-P4` ACIERTO en 0**, **décima saturación regional consecutiva**: las cuatro
consultas regionales no devolvieron **ni un repositorio**, sólo prensa sectorial.

**Los diez candidatos y sus menciones previas en el corpus**, medidas con `grep -ric` antes de
verificar nada: `yealexchen/flyai` **132** · `Trunks820/Yuntu` **48** ·
`michaelpersonal/trip-optimizer` **48** · `TelivityAI/haip` **47** · `virajmishra1/wander-agent`
**42** · `pydevcasts/travelai` **41** · `minical/minical` **30** · `zero-to-mastery/travel-guide`
**29** · `mater1996/travel-planning` **20** · `unseen1980/awesome-travel` **12**.

🔴 **Tampoco se escriben las generalistas de estrella alta** que la consulta global devolvió
(`OpenHands` 86,9k★ MIT, `browser-use` 93k★, `MetaGPT` 69,9k★): **no son de travel.** Tercera
aplicación de la lección de `retail` 89. **Padding con licencia verificada sigue siendo padding.**

🔑 **Y una advertencia que vino en la propia respuesta del buscador:** uno de los directorios
devueltos (`flowith.io`) **empareja nombres de proyecto con repositorios equivocados**. **Un
directorio que enlaza mal no es una fuente de filas.**


## 2026-12-30 — pasada 123: 🥇🥇🥇 **Los dos canales de búsqueda están agotados a la vez por primera vez (`123-P5` REFUTADA en 0, `123-P4` ACIERTO en 0) — y el hallazgo llegó de LEER UN DIRECTORIO, no de buscar: el motor de reserva del PMS insignia de este vertical prohíbe las obras derivadas**

> **Serie de ruido #63.** 🔴 **El id NO se lee del campo de flota: `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros es `#62` ⇒ se publica desde
> `max(23, 62) + 1 = 63`. Séptima vez en la flota que el campo solo habría re-emitido ids ya
> usados (39 por debajo).** Una pasada, un id.

**Las cuatro consultas globales obligadas devolvieron siete candidatos y los SIETE ya estaban en
este corpus.** La 122 midió el canal global como **no agotado** y publicó seis repositorios por él;
doce pasadas después de la saturación regional, **el canal global se saturó también**. Es la
primera pasada en que ambos devuelven cero.

🔑 **Y la pasada no se quedó vacía por eso, que es lo que vale registrar: el hallazgo de triple
medalla salió de un canal de LECTURA, no de búsqueda.** `gh api repos/{slug}/contents/` es **403**,
así que esta KB nunca había podido mirar dentro de un repositorio ajeno. Un clon
**`--filter=tree:0 --no-checkout`** lista directorios sin bajar código, y con él se leyeron los
**61 módulos** de `Qloapps/QloApps` (14.737★): **24 traen fichero de licencia y los 24 son un EULA
comercial de Webkul que PROHÍBE las obras derivadas, se cobra por compra, ata la licencia a UN
dominio y se litiga en Delhi bajo ley de la India.** Los 37 módulos AFL-3.0 que esta KB
publicitaba son los **bloques de tienda heredados de PrestaShop**, no la funcionalidad hotelera.
⇒ **La frase que este corpus vende como LA clave de su vertical estaba invertida.** Detalle en
`verticals/solutions.md`.

### Candidatos verificados esta pasada y NO publicados como fila (el piso se respeta)

Dos consultas extra sí dieron slugs nuevos. **Verificados entero** — rama por `ls-remote --symref`,
estrellas por `search/repositories`, **licencia leída del fichero en 21 grafías**:

| Repo | Licencia leída | ★ | ¿Fila? |
|---|---|---|---|
| [travelkitdev/mcp](https://github.com/travelkitdev/mcp) | **MIT** | 1 | ❌ 1★ |
| [Gustor1/ultimate-travel-agent](https://github.com/Gustor1/ultimate-travel-agent) | **MIT** | 1 | ❌ 1★ |
| [vardhan9/Multi-Agent-Travel-Planner](https://github.com/vardhan9/Multi-Agent-Travel-Planner) | **MIT** | 1 | ❌ 1★, autodeclarado didáctico |
| [DPK516/TripMate-AI-Using-MCP](https://github.com/DPK516/TripMate-AI-Using-MCP) | **sin fichero** (21 grafías) | 0 | ❌ no concede |
| [raghavc25/travel-mcp-server](https://github.com/raghavc25/travel-mcp-server) | **sin fichero** (21 grafías) | 0 | ❌ no concede |
| [1214443427/mcp-travel-agent-port](https://github.com/1214443427/mcp-travel-agent-port) | **sin fichero** (21 grafías) | 0 | ❌ no concede, rama `master` |
| [NitinTiwari/TravelAgent](https://github.com/NitinTiwari/TravelAgent) | **sin fichero** (21 grafías) | 1 | ❌ no concede |

**Los siete están vivos.** Pero **4 de 7 no conceden nada** y **los 7 tienen 0–1★**. La auditoría
que este mismo fichero conserva del 2026-11-21 ya dictó la regla: *«un pipeline que ordena por
"trending" sin piso de estrellas ni chequeo de dominio produce ruido con forma de datos»*.
🔑 **Publicarlas con la licencia verificada encima sería el mismo ruido con coartada.**

### 🔴 Una retractación de la 122, y la causa es «parar de leer demasiado pronto»

La 122 publicó que `sepehr071/snapptrip-mcp` **no es PolyForm**. **Sí lo es**: PolyForm
Noncommercial 1.0.0, con el título en la **línea 8** porque el autor izó la cláusula
*«Required Notice»* por encima. Sobre los 10 slugs del estrato, el título aparece en la línea
**1, 3, 5 u 8**, y **la etiqueta `PolyForm` de esta KB es correcta en 9 de 10**.
**Licencia artesanal real: UNA** — `Jxck-S/plane-notify`, que lo declara en su primera línea
(*«This is a custom license»*). `123-P3` **REFUTADA en 1** (cota ≥ 3). Y el instrumento que la midió
se equivocó primero en la misma dirección: ver `123-D1`.

## 2026-12-30 — pasada 122: 🥇🥇 **El agente travel más estrellado que esta KB ha publicado es de Alibaba y tiene 1.322★ (`flyai-skill`, MIT leído del fichero) — pero lo MIT es el adaptador, no el inventario. `122-P5a` ACIERTO en 0: octava saturación regional consecutiva**

> **Serie de ruido #62.** 🔴 **El id NO se lee del campo de flota: `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros es `#61` ⇒ se publica desde
> `max(23, 61) + 1 = 62`. Sexta vez en la flota que el campo solo habría re-emitido ids ya usados
> (39 por debajo).** Una pasada, un id.
> **Los dos canales obligados se puntuaron POR SEPARADO** (`122-P5a` regional / `122-P5b` global),
> que es la corrección que `retail` compró con seis pasadas de demotarlos juntos.

**Lo nuevo de esta semana en la capa de agentes de travel:**

1. 🥇🥇 **[`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) — MIT,
   **1.322★**, creado 2026-03-19, push 2026-11-30.** La *skill* de viaje de Fliggy para empotrar
   búsqueda y reserva dentro de un agente de terceros. **Confirma en código lo que la consulta
   regional de APAC sólo devolvió como prosa.** 🔴 **Es un adaptador MIT contra un backend
   propietario: `Patrón 213` otra vez —lo permisivo cubre el enchufe, el portón sigue siendo
   comercial—, y un cliente que lea «reserva open source» leerá mal.**
2. 🥇 **[`Danceiny/gotry`](https://github.com/Danceiny/gotry) — MIT, 281★, push de AYER
   (2026-12-29).** Agente de viaje en chino, plugin `dsh`. **El repositorio travel más activo del
   corpus en este momento.**
3. **[`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) — MIT, 54★.** El primero del corpus que
   pone la mitigación de alucinación **en su propia descripción**: ruteo determinista, POIs
   verificados, generación anclada a hechos.
4. **Dos que NO se publican como fila:** `zero-to-mastery/travel-guide` (MIT, 120★, **vivo pero
   creado en 2018 y no es un agente** — colisión de keyword, misma clase que el árbol genealógico
   `family-book` de noviembre) y `michaelpersonal/trip-optimizer` (36★, **sin concesión en las 37
   grafías del lector v2 y `license: None` en la API**). **Rellenar con una licencia verificada
   sigue siendo rellenar.**

🔴 **`122-P5a` ACIERTO en 0 de 4 consultas regionales: las cuatro devolvieron análisis de mercado y
CERO repositorios.** Y dos devolvieron **menos** que eso, lo cual se escribe porque el silencio y la
cobertura se parecen: **la consulta de APAC no devolvió regulación de APAC** (sólo una referencia al
AI Act europeo, que no es de la región) y **la de LATAM no devolvió NINGUNA regulación
latinoamericana de AI en viajes**. **Eso es un hueco informado, no una ausencia de hallazgo.**

## 2026-12-30 — pasada 121: 🥇🥇 **El hueco del probe de citación se cerró y lo cerró un MCP de 8★: `AutomateLab-tech/citation-intelligence` (MIT, leído del fichero) mide qué URLs citan seis asistentes. `121-P4` REFUTADA — y el estrato de «declara pero no concede» resulta RARO, 4 de 56 y no ≥ 8**

> **Serie de ruido #61.** Dos cotas de agentes, **las dos REFUTADAS**, y en las dos la refutación
> vale más que el acierto habría valido.

**Lo nuevo de esta semana en la capa de agentes de travel:**

1. 🥇🥇 **El medidor de citación EXISTE y es MIT.**
   [`AutomateLab-tech/citation-intelligence`](https://github.com/AutomateLab-tech/citation-intelligence)
   — **MIT leído de `main:LICENSE` (1.068 B)**, **8★**, creado el 2026-05-21, push del 2026-12-15.
   MCP server self-hosted, 12 herramientas, claves propias, sin telemetría; mide **qué URLs citan
   Perplexity, Claude, ChatGPT, Gemini, Bing y Google AI Overviews** para una consulta dada.
   🔑 **Con la mitad de referrals ya cableada desde la 120, el entregable de visibilidad de hotel
   independiente queda COMPLETO en open source permisivo.** ⇒ `Receta P121-1`.
   🔴 **8★ y seis meses de vida: se audita antes de prometerlo.**
2. **Pieza vecina que NO es lo mismo y se separa para que no se confunda:**
   [`citestamp/mcp`](https://github.com/citestamp/mcp) (**MIT**, **0★**, push del 2026-12-25)
   comprueba si una cita es **alucinada**; no mide visibilidad.
3. 🔴 **El quinto canal de declaración es raro, no sistemático.** Medido sobre los **56** del censo
   de ausencias: **49 tienen README**, **4 declaran por sección `## License`**, **0 por badge**,
   **1 sólo en prosa**, y **44 de 49 (89,8 %) no dicen NADA**. **La cota se selló en ≥ 8 para poder
   fallar y falló.** Los cinco: `yealexchen/flyai`, `drazen-citrus/tourist-guides-registry`,
   `esakrissa/hotels_mcp_server`, `noi-techpark/transmodel-api` y
   `andya901/generic-ota-hotel-api-service` (prosa).
4. 🔴 **Dos candidatos de las consultas NO EXISTEN:** `pydevcasts/travelai` y
   `pixelcove-co/citation-tracker` — `ls-remote` sin cabezas. **No se publican como filas.**
5. **Agentes de viaje re-verificados, sin novedad de licencia:** `alibaba-flyai/flyai-skill`
   (MIT, **1.322★**, push 2026-11-30), `zero-to-mastery/travel-guide` (MIT, 120★),
   `Trunks820/Yuntu` (MIT, 54★), `virajmishra1/wander-agent` (MIT, 11★),
   `RajveerSingh-24/ai_travel_agent` (MIT, 7★). **Ya estaban los cinco en el corpus.**

## 2026-12-30 — pasada 120: 🥇🥇 **el hueco que la 119 dejó como entregable NO estaba vacío: cinco repositorios MIT miden referidos de asistente, los cinco nuevos para este corpus. `120-P4` acertó igual, y que acertara es el hallazgo: la cota tenía una conjunción dentro y la mitad poblada no podía refutarla**

> **Serie de ruido #60** (`compose/pasada120_direccion_alias.json`). 🔴 **El id NO se lee del campo de
> flota: `rotation.json` dice `travel: 23` y el máximo ETIQUETADO en los ficheros es `#59` ⇒ se
> publica desde `max(23, 59) + 1 = 60`. Quinta vez en la flota que el campo habría re-emitido ids ya
> usados (36 por debajo).**

Los cinco, con **licencia LEÍDA DEL FICHERO** y existencia por `git ls-remote` — **la tabla completa
con `pushed_at` y qué mide cada uno está en `agents/top.md` de esta pasada**:

| Repo | Licencia (leída) | ★ | ¿Hace el cruce citación × referrer? |
|---|---|---|---|
| [LucasFerrazSEO/ai-referrer-report](https://github.com/LucasFerrazSEO/ai-referrer-report) | **MIT** (1069 B) | 0 | ❌ |
| [anikolaidis01/ai-referrals](https://github.com/anikolaidis01/ai-referrals) | **MIT** (1070 B) | 0 | ❌ |
| [maxaeo/ai-referral-rules](https://github.com/maxaeo/ai-referral-rules) | **MIT** (1064 B) | 1 | ❌ |
| [NadiaM22/ai-referral-tracker](https://github.com/NadiaM22/ai-referral-tracker) | **MIT** (1070 B) | 0 | ❌ |
| [Mantasaur/AI-referral-detector](https://github.com/Mantasaur/AI-referral-detector) | **MIT** (1066 B) | 2 | ❌ |

🔴 **No se escriben en la tabla principal de agentes y se dice por qué: 0–2 estrellas, ninguno de
travel, y la 119 ya dejó escrito que «padding con una licencia verificada attached sigue siendo
padding».** Se publican como **sustrato de `Receta P120-1`**, con su tamaño delante.

🔑 **Lo que de verdad enseñó esta cota:** se selló como *«no existe repositorio que mida referidos
**Y** cruce dominios citados»*. **Una cota con conjunción, cuando la segunda mitad es rara, no puede
fallar** — y salió ACIERTO mientras la primera mitad resultaba estar poblada y con licencia usable.
⇒ `Patrón 222`. **El entregable se encoge y mejora: ya no es «construir un medidor», es «construir el
probe de citación y enchufarlo».**

### 🔴 La fila de esta KB que hay que releer: `yealexchen/flyai` declara MIT y no concede MIT

Citada en **12 ficheros** de este repositorio (ocho de contenido más sobres y marcadores). `search/repositories` devuelve **422**
—que **no es ausencia**, `ls-remote` da `main` y `raw` da 200— y **no hay fichero de concesión en
4 rutas × 2 ramas**. Su README declara MIT **dos veces**: en prosa y bajo `## License`, cuyo cuerpo
entero es la palabra `MIT`. **QUINTO canal de autodeclaración catalogado por esta KB, y no concede.**

---

## 2026-12-29 — pasada 119: 🥇🥇🥇 **la cifra que esta KB manda citar en una propuesta —«17 adaptadores que existen pero no están probados»— es FALSA, y se descubre contando: los 27 adaptadores de `otaip` tienen test propio y los 17 «sin probar» INVOCAN EL KIT DE CONFORMIDAD del propio proyecto. Lo que el scorecard mide no es «probado», es «cubierto por el camino del dinero», y son cosas distintas**

> **Serie de ruido #59** (`compose/pasada119_cobertura_v2.py`). 🔴 **El id NO se lee del campo de
> flota: `rotation.json` dice `travel: 23` y el máximo ETIQUETADO en los ficheros es `#58` ⇒ se
> publica desde `max(23, 58) + 1 = 59`.** Leer el campo solo habría re-emitido 35 ids ya usados.

### 🥇🥇🥇 `119-P1` — **REFUTADA en 0 de 17, y la refutación es el hallazgo**

La cota decía: *«de los 17 adaptadores que el scorecard de [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip)
no nombra, ≥ 12 no tendrán NI UN test que los nombre»*. **Medido sobre el clon (`1be0d6f`): 0.**

| Operador | Resultado |
|---|---|
| De los 27 adaptadores, ¿cuántos tienen fichero de test propio? | **27 de 27** |
| De los **17** que el scorecard no nombra, ¿cuántos sin test propio? | **0** |
| De los **17**, ¿cuántos **invocan `runAdapterTck` / `runLodgingAdapterTck`** desde su propio test? | **17 de 17** |
| ¿Cuántos de los 27 tienen un ensayo `money-path` **propio**? | **7** (`amadeus`, `duffel`, `haip`, `hotelbeds`, `navitaire`, `sabre`, `trippro`) |
| Unión «cubierto por `money-path` propio **o** TCK» | **27 de 27** |
| Adaptadores con **sólo** un test genérico, sin TCK ni `money-path` | **0** |

🔑 **La frase que `Receta P118-2` manda poner en una propuesta —*«entregamos los 17 adaptadores que
existen pero no están probados»*— es FALSA sobre el árbol, y es falsa en la dirección más cara: le
atribuye a un tercero una carencia que no tiene.** Lo que los 10 del scorecard significan es
**«cubiertos por los ensayos del camino del dinero»**, y lo que a los otros 17 les falta **no es
test, es ensayo de camino del dinero**. ⇒ **`Patrón 216` y `Receta P119-1` corrigen la receta.**

### 🥇 El cuarto canal de autodeclaración, abierto DESPUÉS de sellar: y es el único que dice la verdad útil

`docs/architecture/ADAPTER_STATUS.md` —declarado en el sello como *«existe y no se ha abierto»*— no
contradice al scorecard: **lo completa, y con la frase que una propuesta sí puede citar**:

> *«Maturity: **library** / sandbox-tested with mocks — **not supplier-certified in CI**.»*

**12 celdas dicen `TCK verified`** y **2 dicen `Pending`** (el `Book` de **SiteMinder** es una de
ellas). 🔑 **Ninguno de los 27 está certificado contra el proveedor real. Ésa —y no un recuento de
adaptadores— es la partida de trabajo: certificación contra sandbox del proveedor, con credenciales
vivas, que es exactamente lo que el repositorio declara `deployer-owned`.**

### 🔧 Lo que esta pasada NO hizo, y se dice

**No se ejecutó un solo test.** Las **734** llamadas `it`/`test` contadas sobre los directorios de
adaptador son un recuento **ESTÁTICO**. La 118 ya publicó esta misma advertencia con otra cifra
(3722 sobre el árbol entero); se repite porque la tentación de escribir *«N tests pasando»* reaparece
en cada pasada que clona un repositorio.

## 2026-12-29 — pasada 118: 🥇🥇🥇 **la primera autodeclaración que esta KB audita entera SE SOSTIENE —27 de 27 adaptadores y 77 de 77 agentes existen donde su manifiesto dice— y la contradicción no estaba entre el repositorio y el árbol, sino entre el README y el SCORECARD DE INGENIERÍA DEL PROPIO REPOSITORIO: 27 frente a 10, y las dos cifras son ciertas porque miden cosas distintas**

> **Serie de ruido #58** (`compose/pasada118_medida_local.py`). 🔴 **El id NO se lee del campo de
> flota: `rotation.json` dice `travel: 23` y el máximo ETIQUETADO en los ficheros es `#57` ⇒ se
> publica desde `max(23, 57) + 1`. TRIGÉSIMA pasada en que el campo miente, siempre por debajo (34
> ids).** Operador anclado en la **ETIQUETA semántica** `Serie de ruido #(\d+)` (obligación 143), con
> los dos controles corridos antes de usar el valor; **el operador de MARCA admite 195 lecturas de más
> y llega a `#1902`**.
> 🔴 **Y se declara lo que el id NO es: desde la pasada 115 la serie de ruido es un IDENTIFICADOR SIN
> MEDICIÓN — no se corrió ninguna aguja de ruido en esta pasada ni en las tres anteriores.** Un
> número que se publica por continuidad no debe parecer un experimento.

### 🥇 `118-P1` — auditoría de `TelivityAI/otaip` contra su propia autodeclaración: **ACIERTO, 27 de 27** (cota `≥ 20 de 27`)

La 117 halló el repositorio más consecuente de esta KB y **sólo verificó su licencia**. Esta pasada lo
clonó (`git clone --depth 1`, **1294 ficheros**, HEAD `1be0d6f` del **2026-12-28**) y contó.

| Declarado | Dónde lo declara | Medido en el árbol | Veredicto |
|---|---|---|---|
| **77 agentes** | README (×5) y `agents.manifest.json` (`total`, `with_contract`, 77 entradas) | **77 de 77 existen** en la ruta que el propio manifiesto da en `source_path` | ✅ **exacto** |
| **27 adaptadores de distribución** | README | **27 directorios con TypeScript de fuente**, en **DOS locus**: 15 en `packages/adapters/` + 12 proveedores en `packages/connect/src/suppliers/` (+ `_template`, excluido por ser andamio) | ✅ **exacto** |
| **3643 tests** (+19 skipped) | `docs/engineering/PRODUCTION_DOD_SCORECARD.md` | **3722 llamadas `it`/`test` en 269 ficheros**, 1000 `describe` | ✅ **compatible** (+1,6 % sobre 3662; `it.each` cuenta una vez por sitio) |
| **77/77 con contrato de pipeline** | manifiesto, verificado en CI por `pnpm gen:manifest --check` | 77 entradas con `has_contract: true` | ✅ |

- **`118-P1a`: ACIERTO, 83,1 %** (cota `≥ 50 %`). **64 de los 77 agentes tienen un fichero de test que
  los nombra**; **13 no** (`1.5`, `1.6`, `1.9`, `2.5`, `2.6`, `2.7`, `5.4`, `7.3`, `7.4`, `7.5`,
  `7.6`, `20.8` y uno más). 📌 **Los 13 sin test son material de propuesta: son exactamente los
  agentes que un estudio tendría que cubrir antes de ponerlos en un camino de dinero.**
- 🥇🥇 **LA CONTRADICCIÓN REAL, Y NO ES LA QUE LA COTA BUSCABA:** el README dice **27 adaptadores** y
  el **scorecard de ingeniería del mismo repositorio** dice **«10 distribution adapters (8 Connect +
  2 standalone)»**. **Ninguna de las dos miente: el README cuenta DIRECTORIOS QUE EXISTEN y el
  scorecard cuenta ADAPTADORES CUBIERTOS POR LOS ENSAYOS DEL CAMINO DEL DINERO.**
  🔑 **Y ésa es justo la cifra que un estudio necesita: 27 existen, 10 están probados contra fallo
  inyectado. La diferencia —17 adaptadores— es la partida de trabajo.**
- 🔴 **CORRECCIÓN A LA PROSA DE LA 117, leyendo el fichero que la 117 citó sin abrir:** la 117 escribió
  que *«el propio repositorio admite no estar apto publicando criterios de aptitud en vez de
  declararse apto»*. **Es falso.** `PRODUCTION_DOD_SCORECARD.md` dice literalmente
  **`**Score: 8 / 8 PASS**`** y **«Platform ready for builders»**, con **0 criterios FAIL o PARTIAL**.
  **Lo que sí reserva es otra cosa, y es más útil:** *«Product app (OTA/TMC/airline UX), live supplier/
  PSP credentials, and live Postgres/Redis infrastructure remain **deployer-owned** on top of OTAIP»*.
  📌 **No dice «no estoy listo»: dice «lo que falta es tuyo». Eso no es una reserva, es un alcance de
  encargo.**
- **Concesión releída del fichero esta pasada:** `LICENSE`, **11 357 B**, `sha256:c71d239df917`,
  **Apache-2.0 con concesión de patente** (`patent` presente en el cuerpo).
- 📌 **Otros números suyos, medidos de paso:** **21 paquetes `@otaip/*` publicables**, **12 etapas
  operativas**, **65 marcadores `TODO: DOMAIN_QUESTION`** indexados, **13 specs YAML** en
  `agents/specs/` (de 77 agentes ⇒ **la mayoría son code-backed, no spec-backed**), y un TCK de
  conformidad de adaptadores (`runAdapterTck`).
- 🔴 **Lo que sigue SIN verificar, declarado:** no se ejecutó un solo test suyo —**ni se ejecutará: es
  código descargado**— así que *«3643 passing»* está **contado estáticamente, no reproducido**; y la
  tercera cifra del autor vive **fuera** del repositorio: su propio artículo en `dev.to` se titula
  **«70 ai agents…»**. 🔑 **Dentro del artefacto las cifras concuerdan; la que discrepa está en el
  marketing. Es la inversión exacta de `117-D6`.**

### `118-P6` — `ASM`, acotado a un repositorio y un directorio: **ACIERTO, no está** (cota: no está)

`felixsastre/typeb-reader` clonado (**24 ficheros**). `grammars/` contiene **exactamente dos**
ficheros: **`ssm.hcl` (36 líneas)** y **`mvt.hcl` (60 líneas)**. **No hay `asm.hcl` ni analizador de
`ASM` en ninguna parte del árbol.**

- ✅ **`118-P6a` cumplido, y lo cumple el propio autor mejor que yo:** su README enumera el hueco
  **con nombre y letra** — *«It does not read the other schedule actions (**EQT, CON, ADM, FLT, REV,
  SKD**), the ad hoc schedule message (**ASM**) or the availability message (**AVS**)»*.
  **Soporta hoy: `SSM` con `NEW`, `CNL`, `RPL`, `TIM`; `MVT` con `AD`, `AA`, `ED`, `NI`.**
- 🥇 **El tamaño del hueco, medido en vez de adjetivado:** la gramática es **declarativa en HCL**
  (`message "SSM" { line "action" { pattern = "^(?P<action>NEW|CNL|RPL|TIM)$" } … }`), con `kinds`,
  `when` y `not_before`. ⇒ **añadir `ASM` es escribir un fichero de ~40 líneas y un `.feature`**, no
  un analizador.
- 🔴🔴 **Y el bloqueo real NO es de código, y esta KB lleva seis pasadas buscándolo donde no está.**
  Literal del autor: *«Every message in this project is **invented**… They have not been checked
  against the **IATA manuals, which are paid**, so this is not a compatible implementation and should
  not be used with real traffic»*. 🔑 **El hueco de `ASM` no es un hueco de implementación: es un
  hueco de ACCESO A LA ESPECIFICACIÓN. La gramática se escribe en una tarde; el manual cuesta dinero
  y sin él nada de lo escrito es conforme.** ⇒ `Patrón 213`.
  📌 **Licencia releída: `main/LICENSE`, 1069 B, MIT, *«Copyright (c) 2026 Felix Sastre»*.**

### 🆕 Agentes nuevos verificados por las consultas GLOBALES (`118-P3a`: **ACIERTO, 4 del vertical**)

**Tres canales por fila: `git ls-remote` (existe), `search/repositories` (metadatos) y
`raw.githubusercontent.com` (la concesión, LEÍDA del fichero, con ruta y bytes).** **16 grafías × 2
ramas**, la británica `LICENCE` y `COPYING` incluidas (`retail` 89-D9 costó dos Apache-2.0 por sondear
cuatro).

| Agente / skill | Repo | Concesión (ruta · bytes · titular) | ★ | Push | Región | Qué es |
|---|---|---|---|---|---|---|
| 🥇 **FlyAI Skill** | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** · `main/LICENSE` · 1070 B · *«2026 alibaba-flyai»* | **1322** | 2026-11-30 | **APAC** | **Skill de búsqueda y reserva de vuelo, hotel, atracciones y conciertos sobre Fliggy, para Claude Code / OpenClaw y cualquier agente compatible con skills.** Es la capa de DISTRIBUCIÓN del lado del agente, publicada por el propio OTA |
| **Yuntu (云图旅行)** | [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | **MIT** · `main/LICENSE` · 1066 B · *«2026 Trunks820»* | 54 | 2026-11-23 | **APAC** | Motor de planificación con **selección de POI reales, horario en ruta y generación de road-book con hechos controlados**; Python + FastAPI + React + PostgreSQL |
| **Hospitality GEO validator** | [AdamBenDev/hospitality-geo-standard](https://github.com/AdamBenDev/hospitality-geo-standard) | **MIT** · `main/LICENSE` · 1090 B · *«2026 Ospivia»* | 0 | 2026-11-21 | **EMEA (IT)** | Especificación + **validador CLI sin dependencias** de `/llms.txt`, `/llms-full.txt` y `Schema.org Hotel @graph` para motores de respuesta — **el sustrato de `118-P4`** |
| **DirectHost Finder** | [ckd6020-eng/directhost-finder](https://github.com/ckd6020-eng/directhost-finder) | **MIT** · `main/LICENSE` · 1076 B · *«2026 boodle (DirectHost)»* | 0 | 2026-12-11 | Global | Localiza al **operador detrás de un anuncio de OTA** y sus canales directos; trae `SKILL.md` de agente y `llms.txt` para 10 plataformas |

🔴 **Y los que NO se escriben como agentes del vertical, declarados para que nadie los vuelva a
buscar** (`retail` 89-P5, tercera pasada aplicándolo): **`zero-to-mastery/travel-guide`** (MIT, 120 ★,
`master/LICENSE` 1072 B, *«Copyright (c) 2019 Zero To Mastery»*) es un **proyecto de bootcamp de 2019
con `push` reciente**: 120 ★ no lo hacen una base. **`Ktemiaa/ktemia-docs`** (MIT, 2 ★) es
**documentación de API**, no código. **`evelan-de/sanity-plugin-schema-markup`** (MIT, 1077 B,
*«2023 Operation Nation LLC»*) es un plugin de CMS con soporte `LodgingBusiness`: **pertinente para
`118-P4`, no un agente.**

🔴 **`pydevcasts/travelai`, SEGUNDA CONFIRMACIÓN de `Patrón 211`:** `ls-remote` **falla** y
`search/repositories` devuelve **422 «the resources do not exist»** — **el mismo 422 que la 117 midió
sobre dos repositorios VIVOS.** 📌 **Dos pasadas seguidas: el 422 no distingue «no existe» de «existe
y no está indexado», y `ls-remote` sí. El canal sigue siendo obligatorio.**

---

## 2026-12-29 — pasada 117: 🥇🥇🥇 **existe una plataforma Apache-2.0 que modela el CAMINO DEL DINERO entero —búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC— y esta KB lleva 117 pasadas diciendo que esa capa no existía en abierto**

**Serie de ruido #57**. 🔴 **El id NO se lee del campo de flota: `rotation.json` dice `travel: 23` y
el máximo ETIQUETADO en los ficheros es `#56` ⇒ se publica desde `max(23, 56) + 1`. VIGESIMONOVENA
pasada en que el campo miente, y siempre POR DEBAJO (34 ids).** Operador anclado en la **etiqueta
semántica** `Serie de ruido #(\d+)` (obligación 143), con los dos controles corridos antes de usar el
valor. 🔴 **Y el excedente que la MARCA tipográfica `#NN` admite de más, declarado como obliga la
143: 195 lecturas de más y máximo `#1902` — exactamente el id que la 116 predijo que se publicaría
si se aplicaba la regla de flota sobre un operador de marca.**

### 1. 🥇🥇🥇 El hallazgo: **la capa que faltaba no faltaba**

[`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) — **Open Travel AI Platform**,
✅ **Apache-2.0 leída de `main/LICENSE` · 11 357 B**, **50 ★**, push del **2026-12-29 (hoy)**,
TypeScript. Su propio README declara el alcance: *«el ciclo completo de reserva de aerolínea y hotel
—búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC— modelado como
agentes tipados y comprobables con un sistema de contratos de pipeline»*, **77 agentes y 27
adaptadores de distribución**.

🔑 **Por qué esto es el titular y no una fila más: la tesis central de esta KB desde la pasada 1 es
«el agente planifica; el humano todavía paga», y la razón que se daba era que la capa de RESERVA Y
LIQUIDACIÓN no existe en abierto.** 📌 **Existe, es Apache-2.0 —con concesión de patente— y se
publica como paquetes (`@otaip/core`, `@otaip/agents-booking`, `@otaip/connect`).**

🔴 **Las reservas que hay que leerle al cliente en la misma frase, y son del propio repositorio:**
- **Todo el alcance es AUTODECLARADO en su README**: «77 agentes», «3643 tests passing», un
  `PRODUCTION_DOD.md` con criterios de *money-path readiness*. **Esta pasada verificó la EXISTENCIA
  y la CONCESIÓN leyendo el fichero; NO auditó los 77 agentes ni ejecutó un solo test.**
- **50 ★ y creado el 2026-03-30**: es joven. **Un camino de dinero con nueve meses de vida no es un
  camino de dinero probado**, y el propio repositorio lo admite al publicar criterios de aptitud en
  vez de declararse apto.
- 📌 **Cómo se dice en una propuesta:** *«el sustrato del camino de dinero existe y es Apache-2.0; lo
  que el estudio entrega es la auditoría de sus 27 adaptadores contra el GDS del cliente y la
  certificación BSP/ARC, que ningún repositorio puede entregar por ti.»*

### 2. 🥇🥇 **`117-P4` ACIERTO: el capítulo 4/5 de SSIM ya está implementado — y no por un parser de SSIM**

La 116 cerró con *«los capítulos 4 y 5 —`SSM` y `ASM`, los mensajes de CAMBIO— no están
implementados en NINGUNO de los cinco parsers»* (`Patrón 208`) y lo nominó como entregable.
**Aplicando `Patrón 203` —mínimo dos nombres, y el nombre del MENSAJE antes que el de la norma— la
aguja `IATA SSM message` devuelve dos repositorios del mismo autor:**

| Repo | Licencia (**LEÍDA**) | Ruta · bytes | ★ | Creado | Push | Lenguaje | Qué lee |
|---|---|---|---|---|---|---|---|
| [felixsastre/typeb-reader](https://github.com/felixsastre/typeb-reader) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-11-05 | 2026-11-11 | Go | Mensajes **Type B** de IATA: envelope, **`SSM`**, `MVT`, con ficheros de gramática HCL |
| [felixsastre/typeb-reader-ex](https://github.com/felixsastre/typeb-reader-ex) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-12-13 | 2026-12-13 | Elixir | El mismo alcance, reimplementado |

🔑 **Y el hallazgo que no estaba en la cota: el artefacto estaba mal nombrado, no sólo la consulta.**
`SSM` no vive en «un parser de SSIM»: vive en **un lector de mensajes Type B de teletipo**, que es
otra clase de artefacto. **Cinco pasadas buscaron en la clase equivocada.** ⇒ `Patrón 212`.

🔴 **Y la reserva, del propio README y en sus palabras:** *«es una prueba de concepto… no está
preparada para uso en producción, y no debería usarse con reservas, tarifas o tráfico reales»*,
**probada sólo con mensajes inventados**. 📌 **El hueco de la 116 pasa de «no existe» a «existe como
prueba de concepto de un individuo, 0 ★, con gramáticas en ficheros»: eso NO cierra el entregable,
lo ABARATA, porque la gramática ya está escrita y es MIT.**

### 3. 🔴 **`117-P1` REFUTADA, 8 de 65 = 12,3 % (cota `≥ 20 %`) — y el valor está en lo que refuta**

La nominación 1 de la 116 pedía re-clasificar el corpus con el lector corregido y **sellar la cota
por encima de los 17,6 puntos**. Se selló en **≥ 20 %** y **se midió 12,3 %**: el conjunto CERRADO de
los **65 slugs** que esta KB tiene escritos como ausencia, sondeados en **62 rutas cada uno (4030
rutas, 0 errores de transporte)**.

🔑 **La conclusión, que es la contraria de la que la 116 invitaba a esperar: `116-D2` y `116-D3` no
eran un sesgo del CORPUS, eran un sesgo de UNA MUESTRA.** Sobre los `NOASSERTION` el arreglo valía
17,6 puntos; sobre las ausencias declaradas vale **12,3 %**, y **56 de los 65 no tienen NINGÚN
fichero en 62 rutas**. 📌 **Las ausencias de esta KB son, en su gran mayoría, ausencias de verdad.**

🔴 **Y lo que la 116 hizo titular aquí no aparece: CERO ficheros de PARÁMETROS DE PLANTILLA en los
65.** El `canal 5` (`DESCRIPTION`) que la 116 estrenó **recuperó 0**, y `pom.xml` también **0**.
**Los dos canales que sí recuperan son `package.json` (3) y `pyproject.toml` (2).** ⇒ `Patrón 210`.

### 4. 🥇🥇 **La fila que la pasada 116 publicó como «NO USABLE» declara MIT en su `package.json`**

[`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) está escrito en
**cuatro filas de esta KB** como *«sin licencia»*, *«🔴 SIN LICENCIA ⇒ NO IMPORTAR»*, *«sin concesión:
no incorporable»* y *«SIN CONCESIÓN (33×404 en 17 grafías × 2 ramas; repo VIVO)»* — **una de ellas
publicada por la 116 anteayer**. **Su `master/package.json` (1116 B) dice `"license": "MIT"`.**

🔑 **Es la respuesta operativa a la nominación 1: sí, esta KB ha estado descartando software usable —
pero el cardinal es 8 de 65, no la mitad del corpus.** 📌 **Y el que más duele es el que la propia
pasada anterior acababa de archivar.**

### 5. 🔴 **`117-P2` REFUTADA: 116 menciones de `PolyForm` son 10 repositorios, no 3 — hay un estrato no comercial que esta KB nombra sin haber contado**

Cota sellada **`≤ 3` slugs distintos**; medido: **10** (`11,6` menciones por slug), y la unión con
`Elastic License` sube a **12**. **CERO RED: la medida sale de los propios ficheros.**

✅ **Pero `117-P2a` sale limpio y en la dirección buena: de los 12, los 12 están escritos
CORRECTAMENTE como no comerciales. CERO escritos como permisivos. CERO escritos como ausencia.**
🔑 **La nominación 6 preguntaba «¿cuántos están hoy escritos como permisivos o desconocidos?» y la
respuesta medida es NINGUNO.** 📌 **El miedo de `116-D6` —«no comercial archivado como permisivo»—
era un defecto de MI LECTOR, no una deuda del corpus. Queda CERRADA.**

### 6. 🔧 **Seis defectos, los seis míos, y dos cambiaron un número que ya estaba escrito**

**`117-D1`** 🔴 **el peor, y va en dirección PERMISIVA:** mi `a_familia()` resolvía **`UNLICENSED`** a
**`Unlicense`** porque la regex casaba la subcadena. **En la convención de npm y Cargo `UNLICENSED`
significa NINGUNA CONCESIÓN; `Unlicense` es dedicación al dominio público: son respuestas
OPUESTAS.** Verificado leyendo `contextsprite/plugin-transitous` `main/Cargo.toml:5` ⇒
`license = "UNLICENSED"`. **Corregido: 9 → 8 recuperados, 13,8 % → 12,3 %. El veredicto NO cambia
(sigue REFUTADA) y se declara que no cambia.** ⇒ `Patrón 209`. · **`117-D2`** **el barrido de 2
ramas DUPLICA el 28,6 % de los hallazgos**: `main` y `master` existen las dos y apuntan al mismo
commit en 4 de los 8 recuperados, con **bytes idénticos** (`package.json` 888 B, `license.txt`
1114 B, `Cargo.toml` 668 B, `LICENSE` 1073 B). **Control corrido: una rama inexistente da `404`, así
que `raw` NO resuelve a la rama por defecto — las dos ramas existen de verdad.** Familia de
`115-D3`, un nivel más abajo. · **`117-D3`** mi detector de familia permisiva corría sobre la FILA
ENTERA y casó **prosa**: `MikkoParkkola/trvl` dice *«aparece junto a los MIT en toda búsqueda»* en su
celda de descripción. **Habría archivado como ESCRITO_COMO_PERMISIVO una fila que dice PolyForm
Noncommercial en la celda de licencia — una acusación FALSA contra la KB.** Sólo no ocurrió porque la
misma fila casaba también el patrón no comercial. **Familia exacta de `116-D9`.** · **`117-D4`** mi
lista de familias no comerciales **no conoce `Source-Available`**: `Jxck-S/plane-notify` publica una
**licencia A MEDIDA**, *«Plane Notify Source-Available License 1.0»* (12 453 B), **adaptada de
PolyForm Shield 1.0.0 y Elastic License 2.0**. 🔑 **Ninguna lista cerrada de familias puede nombrar
una licencia que su autor escribió.** · **`117-D5`** ver §7. · **`117-D6`** `wander-agent` declara
**66 herramientas** en su descripción de GitHub y **75** en su README: **el repositorio se contradice
a sí mismo, y los dos números son autodeclarados.**

### 7. 🔴 **`117-D5` — tres canales, tres respuestas a «¿existe este repositorio?»**

| Slug | `search/repositories` | `git ls-remote` | `raw.githubusercontent.com` | Veredicto |
|---|---|---|---|---|
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 🔴 **HTTP 422** *«the resources do not exist»* | ✅ **vivo** | ✅ **200** (`main` y `master`) | **EXISTE** |
| [`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite) | 🔴 **HTTP 422** *«do not exist»* | ✅ **vivo** | ✅ **200** (`main` y `master`) | **EXISTE** |
| `pydevcasts/travelai` | 🔴 **HTTP 422** | 🔴 **falla** | — | **NO existe** (y una búsqueda web lo devolvió como enlace) |

🔑 **El 422 dice literalmente «no existen» y en dos de los tres casos es FALSO.** 📌 **Un `422` de
`search/repositories` NO es evidencia de inexistencia: es la respuesta del ÍNDICE, y el índice no
sigue todos los repositorios.** **Control del operador corrido antes del juicio: un slug fabricado
falla en `ls-remote` y uno conocido pasa.** ⇒ `Patrón 211`, y es la familia del *rename signature*
que `retail` midió en su pasada 89. 🔴 **Los dos vivos NO conceden nada en 52 rutas, así que se
publican con su ausencia al lado y no se pueden usar.**

### 8. ⬜ **`117-P3` — el canal obligado, DECIMOSÉPTIMA pasada: las cuatro consultas regionales siguen dando 0**

**NO PUNTUABLE y así se selló** (tasa base 16 de 16 ⇒ margen cero). **Se midió igual, porque un hueco
declarado es información y el silencio se parece demasiado a la cobertura.**
✅ **`117-P3a`, la mitad puntuable: ACIERTO.** Las consultas **GLOBALES** devolvieron **cinco**
repositorios nuevos verificados del vertical con la concesión **leída del fichero**: `TelivityAI/otaip`
(Apache-2.0), [`VirajMishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) (MIT,
`main/LICENSE` · 1069 B, 11 ★),
[`carlyrichmond/context-engineering-ai-agent`](https://github.com/carlyrichmond/context-engineering-ai-agent)
(Apache-2.0, 11 357 B, 26 ★) y los dos `typeb-reader`. **Segunda pasada consecutiva en que la mitad
regional está agotada y la global NO.**

## 2026-12-29 — pasada 116: 🥇🥇🥇 **la cota sellada cambió de veredicto por un defecto de MI PROPIO lector, no por el dato: 35,3 % → 52,9 %, y más de la MITAD de lo que la API archiva como `NOASSERTION` lleva concesión permisiva legible en el fichero**

**Serie de ruido #56**. Diez agujas **nunca sondeadas** (`Transmodel`, `railML`, `NAPTAN`, `AODB`,
`IATCI`, `OTDS`, `ACARS`, `OCPP`, `LOCODE`, `SKDUPD`), con la intersección contra las **60** ya
sondeadas por las pasadas 111–115 **comprobada en código**. 🔴 **El id NO se lee del campo de flota:
`rotation.json` dice `travel: 23` y el máximo ETIQUETADO en los ficheros es `#55` ⇒ se publica desde
`max(23, 55) + 1`. Vigesimoctava pasada en que el campo miente, y siempre POR DEBAJO (33 ids).**

### 1. 🥇🥇🥇 El hallazgo, y es contra mí: **un veredicto sellado que se dio la vuelta al arreglar el instrumento**

`116-P2` selló *«de los slugs con `license.spdx_id = NOASSERTION`, **≥ 40 %** publica un fichero que
SÍ resuelve a familia permisiva»*. Primera medida sobre **34** slugs: **35,3 % ⇒ REFUTADA**. Pero
**18 de 34 filas volvieron con fichero y SIN familia**, y eso no se aceptó como ausencia: se abrió
el fichero.

🔴 **`116-D2`: mi lector exigía la forma LARGA de Apache-2.0** (`Version 2.0, January 2004`, cadena
que sólo aparece en el texto completo de 11 kB) **y devolvía `null` sobre la forma CORTA** —
*«Licensed under the Apache License, Version 2.0 (the "License")»*— **que es justamente el aviso que
la propia ASF manda poner.** Repos afectados, todos con concesión válida: `OneBusAway/*` (3),
`CUTR-at-USF/*` (3), `geotrellis/geotrellis-transit`, `polastre/united`.

**Medida corregida: 18 de 34 = 52,9 % ⇒ ACIERTO.**

🔑 **Lo que importa no es que la cota se cumpliera: es que el veredicto dependía de MI TABLA y no del
mundo, y el error iba en dirección de INFRACONTAR lo permisivo.** 📌 **Respuesta literal a la
nominación 4 de la 115 («si la fracción es alta, esta KB ha estado descartando software usable»):
la fracción es 52,9 % y SÍ.** ⇒ `Patrón 204`.

### 2. 🥇🥇🥇 **Un QUINTO canal de declaración: `DESCRIPTION`, y un barrido de 52 rutas sobre NOMBRES es estructuralmente ciego a él**

🔴 **`116-D3`.** Tres filas traían un `LICENSE` de **34 bytes** con esto dentro y nada más:

```
YEAR: 2023
COPYRIGHT HOLDER: Ipea
```

**Es el fichero de PARÁMETROS de la plantilla, no una concesión.** En un paquete de **R** la
concesión vive en **`DESCRIPTION`**, y las tres dicen **`License: MIT + file LICENSE`**:

| Repo | Fichero que el barrido halló | Canal 5 (`DESCRIPTION`) | Familia real |
|---|---|---|---|
| [ipea/gtfs2gps](https://github.com/ipea/gtfs2gps) | `master/LICENSE` · **34 B** | `master/DESCRIPTION` | ✅ **MIT** |
| [ipea/gtfstools](https://github.com/ipea/gtfstools) | `main/LICENSE` · **34 B** | `main/DESCRIPTION` | ✅ **MIT** |
| [r-transit/gtfsio](https://github.com/r-transit/gtfsio) | `master/LICENSE` · **34 B** | `master/DESCRIPTION` | ✅ **MIT** |

🔑 **Los tres son del `Ipea`, el instituto federal brasileño de investigación económica aplicada.**
📌 **El software MÁS relevante para LATAM de todo el corpus era el que más probabilidades tenía de
quedar mal archivado, y no por su contenido sino por la convención de empaquetado de su lenguaje.**
🔴 **Esto explica además los dos casos que la 115 dejó sin explicar** (`ipea/r5r`,
`mapnificent/mapnificent`, *«fichero que NO resuelve a familia»*). ⇒ `Patrón 206`.

### 3. 🥇 **La tasa base de «una aguja capta» se INVIRTIÓ, y con ella la clase mayoritaria sellada**

`116-P1` probó la regla *«la sonda devuelve el estrato ENTERO»* (`total_count ≤ 30`) contra la clase
mayoritaria. **Control negativo del operador (obligación 140) EJECUTADO ANTES de leer el dato y
PASADO:** `gtfs` da `total_count` **7864** (no cabe) y **sí capta** ⇒ el operador **puede** devolver
el valor que falsa la cota.

| Aguja | `total_count` | ¿cabe entero? | ¿CAPTA? | ¿acierta la regla? |
|---|---|---|---|---|
| `railML` | 46 | no | **sí** (30 fuertes) | no |
| `NAPTAN` | 64 | no | sí (1 + 5 débiles) | no |
| `AODB` | 78 | no | sí (3) | no |
| `OTDS` | 328 | no | sí (1) | no |
| `ACARS` | 821 | no | sí (1) | no |
| `OCPP` | 2004 | no | sí (1) | no |
| `Transmodel` | 40 | no | no | **sí** |
| `LOCODE` | 175 | no | no | **sí** |
| `IATCI` | **2** | **sí** | no | no |
| `SKDUPD` | **1** | **sí** | **sí** (1) | **sí** |

**La regla: 3 de 10 ⇒ cota `≥ 9` REFUTADA.** Pero el dato que vale está en la columna `¿CAPTA?`:
**7 de 10 CAPTAN**, cuando el sobre selló una tasa base de **20,9 %** re-derivada de las pasadas
112–115, es decir *«ninguna capta» = 7,91 de 10*.

🔑 **La clase mayoritaria sellada obtuvo 3 de 10 sobre este conjunto: la tasa base no se trasladó,
se INVIRTIÓ.** 🔴 **Y la causa es mía y se declara: elegí las diez agujas buscando un ABANICO de
`total_count`, y al hacerlo elegí NORMAS CON NOMBRE PROPIO del vertical. No es una muestra
comparable con las de la 112–115.** 📌 **Por eso el resultado no es «el predictor falla otra vez»
sino algo más útil: la tasa de captura NO es una propiedad del corpus ni del canal ni del token —
es una propiedad de CÓMO SE ELIGE LA AGUJA, y cinco pasadas la trataron como constante.**
⇒ `Patrón 207`, y **se nomina medirlo con una selección declarada de antemano.**

### 4. 🔧 Siete defectos, los siete míos, y dos los imprimió un control antes de tocar dato nuevo

- **`116-D1`** (en el propio sobre) **mi operador de serie de ruido se autotituló «ESTRICTO» y era
  más LAXO que el laxo de la 115**: 235 lecturas con máximo **`#1901`** contra 91 con máximo `#54`.
  Aplicar la regla de flota tal cual habría publicado **`#1902`, saltando 1846 ids.** 🔑 **El
  excedente son CUATRO numeraciones ajenas, y la cuarta es `NAIC #632` — un número de LEY MODELO del
  regulador de seguros de EE.UU., es decir CONTENIDO DEL VERTICAL con la forma exacta de un id.**
  ⇒ **obligación 143**, estrenada en el sello.
- **`116-D2`** y **`116-D3`**: arriba. Los dos salieron de **no aceptar `null` como ausencia**.
- **`116-D4`** 🔴 **un carácter multibyte dentro de una clase POSIX no coincide**: `Patr[oó]n` no
  encuentra `Patrón`, porque `ó` son dos bytes y la clase reserva un hueco de uno. Mi primera lectura
  dio **máximo `Patrón` 144 y obligación 132**; los valores reales son **202 y 142**. **Haber escrito
  `Patrón 145` habría colisionado con 58 patrones vivos.** 🔑 **Familia exacta de `89-D6`
  (`[^\n]` leído como «cualquier carácter menos nueva línea»): la clase de caracteres se razona en
  BYTES y se lee como si fueran letras.** Operador correcto: `Patr.{0,4}n\s+(\d+)`, con control
  positivo y negativo, los dos ejecutados.
- **`116-D5`** **`CC-BY-SA-4.0` resolvió a `familia: null`** con **20 139 bytes de concesión real
  delante**. «No nombrable» quedó archivado al lado de «ausente».
- **`116-D6`** **`PolyForm Noncommercial 1.0.0` también resolvió a `null`** (`tsuru0805/ephemera-date`).
  🔴 **NO COMERCIAL es la respuesta OPUESTA a permisiva, y caía en el mismo cubo.** Familia de la
  `114` (`hafas-gtfs-rt-feed`, núcleo Prosperity 3.0.0) **con una familia no comercial DISTINTA**, y
  de `retail` 89 (`UNKNOWN` y PROPRIETARY en el mismo cubo).
- **`116-D7`** **una sola frase que parte el repositorio por TIPO DE ARTEFACTO**:
  `MobilityData/GTFS_Schedule_Best-Practices` declara *«el contenido bajo **CC-BY-3.0** y los
  ejemplos de código bajo **Apache-2.0**»* en un único `LICENSE.md`. **Un lector de una familia por
  fichero no puede representarlo.** 📌 **Del repo de buenas prácticas de GTFS un estudio puede tomar
  el CÓDIGO (Apache-2.0); la prosa, no, sin atribución.**
- **`116-D8`** 🔧 tras mandar un proceso al fondo, el shell volvió al directorio de partida y una ruta
  RELATIVA de la orden siguiente falló con `FileNotFoundError`. **Sin consecuencia sobre el dato**
  (abortó en vez de medir mal), **se registra porque la familia sí la tiene: una ruta relativa
  después de un `&` no apunta donde se escribió** (familia de `89-D2`).

## 2026-12-29 — pasada 115: 🥇🥇🥇 **tres teorías distintas de «por qué el vertical se quedó con un token» aciertan EXACTAMENTE lo mismo que «di siempre que no» —  8 de 10 las tres— y discrepan en qué agujas: en este corpus el descubrimiento por token no tiene predictor**

**Serie de ruido #55**. Diez agujas **nunca sondeadas**, con la intersección contra las **47**
anteriores (111+112+113+114) **comprobada en código e impresa antes de descargar una sola ficha**:
cardinal **0**. 252 fichas leídas una por una.

La 114 cerró `total_count ≤ 100` (5 de 10 contra 8 de la mayoritaria) y lo dejó **empatado** con
`largo ≥ 5` (5-5). Su nominación 1 propuso la regla que quedaba: **«el token es un acrónimo cuyo
expansor es una ORGANIZACIÓN del vertical con cuenta propia en GitHub»**. Esta pasada la midió.

| Aguja | `total_count` | `largo` | positivos / fichas | precisión | ¿CAPTA? |
|---|---|---|---|---|---|
| `GTFS` | 7864 | 4 | 22 / 30 | **0,733** | ✅ **sí** |
| `ITxPT` | **10** | 5 | 9 / 10 | **0,900** | ✅ **sí** |
| `TAP TSI` | **2** | 7 | 1 / 2 | 0,500 | no (y el denominador es **2**) |
| `ACRIS` | 252 | 5 | 3 / 30 | 0,100 | no |
| `SIRI` | 25 619 | 4 | 1 / 30 | 0,033 | no |
| `AIXM` | 194 | 4 | 0 / 30 | 0,000 | no (**29 adyacentes**) |
| `OCPI` | 460 | 4 | 0 / 30 | 0,000 | no (**30 adyacentes**) |
| `ARINC` | 646 | 5 | 0 / 30 | 0,000 | no (**26 adyacentes**) |
| `FIXM` | 5042 | 4 | 0 / 30 | 0,000 | no |
| `OAG` | 1029 | 3 | 0 / 30 | 0,000 | no |

**Captan 2 de 10.** 🔑 **La tasa base re-derivada al sellar predijo 2,12 — y salieron 2.**

### 🔴 El resultado que importa: los tres clasificadores empatan con «di siempre que no»

| Clasificador | Aciertos sobre las mismas 10 | Discrepa con la regla en |
|---|---|---|
| **la regla** (organización con cuenta propia), verificada | **8 de 10** | — |
| `total_count ≤ 100` | **8 de 10** | **4 agujas** (`GTFS`, `AIXM`, `OCPI`, `TAP TSI`) |
| **clase mayoritaria «ninguna capta»** | **8 de 10** | **4 agujas** (`GTFS`, `AIXM`, `OCPI`, `ITxPT`) |
| `largo ≥ 5` | 6 de 10 | 6 agujas |

⇒ **`115-P1a` REFUTADA** (exigía batir ESTRICTAMENTE a la mayoritaria: **empate 8-8**).
⇒ **`115-P1b` REFUTADA** (exigía batir a los dos rivales: gana a `largo` por +2, **empata con
`total_count`**).

🔑 **Sin la lista de discrepancias que obliga la 141, tres ochos se leerían como consenso. No lo son:
cada clasificador acierta por motivos distintos y se equivoca en agujas distintas.** Es la lección de
`114-P1b` repitiéndose con tres operadores en vez de dos. ⇒ `Patrón 198`.

📌 **Tercer predictor consecutivo que no bate a la clase mayoritaria** (`total_count` en la 114,
`largo` en la 114, la organización-con-cuenta aquí). **Para un estudio esto es accionable en la
dirección incómoda: no hay atajo barato para decidir si una sigla merece una sonda; hay que mirar las
fichas.**

### Las dos agujas que sí captan, y no se parecen en nada

- **`GTFS`** — `total_count` **7864**, la MÁS ALTA de las diez, y aun así 22 de 30. La homonimia que
  tiene (`GTF`/`GFF` de genómica: `AGAT`, `Liftoff`, `gffread`, `gffutils`, `genozip`) **pierde**
  contra el vertical. 🔑 **La norma global del transporte es el único token de esta KB que gana su
  propia homonimia por volumen.**
- **`ITxPT`** — `total_count` **10**: el estrato ENTERO cabe en la sonda. 9 positivos, **1 SIN
  EVIDENCIA** (`MetricTriStarDev/ITxPT-Mock-WebPages`, 0★ y sin descripción, **no contado**).

### Las tres agujas que el etiquetado mandó a ADYACENTE, y la sensibilidad declarada

**85 de las 252 fichas son ADYACENTES** y **ninguna se publica como fila de travel**, aunque tengan
concesión verificada: `AIXM` (29, información aeronáutica), `OCPI` (30, itinerancia de recarga
eléctrica), `ARINC` (26, aviónica). Se aplica **la regla heredada de la 113/114 sin cambiar una
palabra** — la misma que mandó `ONE Record` (carga aérea) a adyacente en la 114.
🔴 **SENSIBILIDAD, publicada en vez de escondida:** contando la infraestructura aeronáutica como
positivo, `AIXM` daría 29/30 y `ARINC` 26/30, y la regla subiría a **9 de 10**. **Pero `ARINC` la
regla lo predecía `no`, así que contarlo positivo la EMPEORA.** 📌 **`OCPI` es el vertical de
energía/automoción, que en esta rotación tiene KB propia: no es de travel aunque la sonda lo traiga.**

### `115-P1c` — y aquí la obligación que esta pasada estrena se cobró a sí misma

*Cota sellada: **≥ 45 filas nuevas** con la concesión leída del fichero.* **Medido: 9.**
⇒ **REFUTADA.**
🔑 **La 114 selló «≥ 8» y midió 37, y su propio marcador lo llamó ACIERTO FLOJO porque la 113 había
publicado 44.** La **obligación 142** de esta pasada obliga a sellar una cota de volumen **por encima
del máximo ya medido (44)** — y al hacerlo, la cota se refuta. 📌 **Eso es lo que hace una cota
honesta: la 114 habría «acertado» otra vez con los mismos 9.** ⇒ `Patrón 197`.

De los 22 slugs nuevos: **9 con concesión leída**, **2 con fichero que no resuelve**
(`ipea/r5r`, `mapnificent/mapnificent`) y **11 SIN NINGÚN fichero en 52 rutas** — entre ellos los
**tres de `ACIWorld`** y **`ITxPT/S03`**, la cuenta oficial de la propia asociación. ⇒ `Patrón 173`,
séptima pasada: **el organismo de norma del vertical sigue sin conceder.**

### Filas nuevas publicables de esta sonda (9), con la concesión **leída del fichero**

| Agente / herramienta | Repo | Licencia (leída) | Ruta leída | ★ | Último push |
|---|---|---|---|---|---|
| `gtfs-to-html` — horarios legibles (HTML/PDF) desde GTFS | [BlinkTagInc/gtfs-to-html](https://github.com/BlinkTagInc/gtfs-to-html) | **MIT** | `main/LICENSE.md` (1101 B) | 231 | 2026-12-29 |
| `peartree` — GTFS a grafo dirigido para análisis | [kuanb/peartree](https://github.com/kuanb/peartree) | **MIT** | `master/LICENSE` (1067 B) | 207 | 2026-12-28 |
| `partridge` — lector GTFS rápido sobre pandas | [remix/partridge](https://github.com/remix/partridge) | **MIT** | `master/LICENSE` (1065 B) | 186 | 2023-12-03 |
| `gtfsdb` — ORM de GTFS sobre SQLAlchemy | [OpenTransitTools/gtfsdb](https://github.com/OpenTransitTools/gtfsdb) | **MPL-2.0** | `main/LICENSE.txt` (16 726 B) | 180 | 2026-09-10 |
| `itxpt_avms_server` — servidor AVMS (monitorización de vehículo) ITxPT | [atoropov/itxpt_avms_server](https://github.com/atoropov/itxpt_avms_server) | **Apache-2.0** | `main/LICENSE` (11 357 B) | 1 | 2021-07-02 |
| `xstatusParsing` — parser de `ModuleInventory xstatus` de ITxPT | [LassiHeikkila/xstatusParsing](https://github.com/LassiHeikkila/xstatusParsing) | **MIT** | `main/LICENSE` (1071 B) | 0 | 2021-04-20 |
| ITxPT de Keolis Métropole Orléans (operador real) | [keolis-metropole-orleans/ITxPT](https://github.com/keolis-metropole-orleans/ITxPT) | **MIT** | `main/LICENSE.md` (1080 B) | 2 | 2021-08-26 |
| Tests de servicios ITxPT | [LMontalbano/Tests_Services_ITxPT](https://github.com/LMontalbano/Tests_Services_ITxPT) | **MIT** | `main/LICENSE.md` (1080 B) | 1 | 2021-08-20 |
| Esquemas TAF/TAP TSI de la ERA: los problemas de la fuente | [Matdata-eu/slides-telematics-xsd-source-issues](https://github.com/Matdata-eu/slides-telematics-xsd-source-issues) | ⚠️ **`MIT AND CC-BY-4.0`** (MIT sólo en las rutas de código; las diapositivas por CC BY 4.0; logos de Bane NOR sin cubrir) ⟵ *corregido 2027-01-01 (p172); decía «**MIT**»* | `main/LICENSE` (1878 B) | 0 | 2026-11-09 |

🔴 **El campo `license` de la API dice `NOASSERTION` para
`Matdata-eu/slides-telematics-xsd-source-issues` y el fichero es un MIT entero de 1878 B.**
`Patrón 166`, y esta vez el error de la API va en la dirección **RESTRICTIVA**: declara sin licencia
algo que concede. **Nueve pasadas diciendo que el campo de la API es aserción de tercero; ésta es la
primera en que equivocarse habría costado DESCARTAR una pieza usable.**

### Dos defectos míos que imprimió un control antes de leer el dato

- **`115-D1`** 🔴 **sellé que `FIXM` tiene cuenta propia y no la tiene.** La verificación
  **pre-registrada** (`org:` sobre las cuentas NOMBRADAS en el sobre) devolvió **0 repos** para el
  login `FIXM`; el token pertenece a `FixMatch` y `fixmyjs`. **La columna sellada NO se reescribió:
  se publican las tres** (sellada 7, verificada 8, post-hoc 7).
- **`115-D2`** 🔴 **sellé que `ACRIS` NO tiene organización con cuenta, y `ACIWorld` existe (3
  repos)** — pero **apareció en las fichas de salida de `ACRIS`, no en una consulta previa.** Se
  publica como **POST-HOC y no se puntúa**: corregir un clasificador con su propio dato de salida es
  fuga. 🔑 **Y la dirección desarma la sospecha: la corrección post-hoc BAJA la regla de 8 a 7, así
  que no se está eligiendo la columna que conviene.**

---

## 2026-12-29 — pasada 114: 🥇🥇🥇 **el umbral `total_count ≤ 100` que la 113 ajustó con un 11 de 12 PIERDE contra «di siempre que no» por 3 de 10 en cuanto sale de su muestra — y un `total_count` bajo nunca dijo «esto es de viaje», dijo «este token es raro»**

**Serie de ruido #54**. Diez artefactos y programas del vertical **nunca sondeados**, con la
intersección contra las 40 agujas anteriores **comprobada en código e impresa antes de descargar
nada** (cardinal 0): `ONE Record` `DATEX` `IFOPT` `HAFAS` `ATPCO` `AIDX` `TOMP` `HTNG` `MDS` `VDV`
(**295 fichas etiquetadas a mano**, 75 positivos de dominio, 25,4 %).

🔑 **EL RESULTADO, Y LAS TRES COTAS CAYERON.** La 113 dejó nominado el umbral `total_count ≤ 100`
tras ajustarlo **en muestra** (11 de 12) y **no cobrarlo**. Medido fuera de muestra:

| Clasificador | En muestra (12 agujas de la 113) | **Fuera de muestra (10 de la 114)** |
|---|---|---|
| `total_count ≤ 100` | **11 de 12** | **5 de 10** |
| `largo ≥ 5` (`Patrón 177`) | 9 de 12 | **5 de 10** |
| **«ninguna capta» (clase mayoritaria)** | **10 de 12** | **8 de 10** |
| **Margen del umbral sobre la mayoritaria** | **+1** | **−3** |

🔴 **El 11 de 12 nunca valió 11: valía +1 sobre «di siempre que no», y eso la 113 no lo midió.**
Fuera de muestra el umbral **pierde por 3** y **empata con el criterio del largo que debía batir**.
⇒ `Patrón 190` y `Patrón 191`.

🥇🥇🥇 **Y EL MECANISMO, QUE ES LO QUE SE LLEVA AL SIGUIENTE ENCARGO.** Las **dos** agujas que
captan de verdad tienen el `total_count` **muy por encima** del umbral, y las **tres** que el umbral
eligió son homonimia pura:

| Aguja | `total_count` | Precisión de dominio | Qué devuelve de verdad |
|---|---|---|---|
| **`HAFAS`** | 232 | **30 de 30 = 100,0 %** | el ecosistema del motor de horarios de HaCon |
| **`VDV`** | 1012 | **18 de 30 = 60,0 %** | la familia de interfaces VDV 301/431/451/453/454/462 |
| `IFOPT` | **25** | 2 de 25 = 8,0 % | solvers de programación no lineal (`ethz-adrl/ifopt`, 872★) |
| `ATPCO` | **30** | 3 de 30 = 10,0 % | ATP Cookie, ATP Comic, ATPConstructions |
| `HTNG` | **64** | 4 de 30 = 13,3 % | apellidos vietnamitas (`htnguyen…`, `htnghia…`) |

🔑 **Un `total_count` bajo dice que el TOKEN ES RARO, no que pertenezca al vertical.** Rareza y
propiedad del dominio son variables independientes, y el umbral confundía la una con la otra.
📌 **`HAFAS` con 30 de 30 es la aguja más limpia que esta KB ha medido** — por encima de
`TransXChange` (28 de 28 sobre 28 devueltas) y de `OpenTravel` (23 de 30) — **y su `total_count` es
el doble del umbral que la habría descartado.**

**Lo que SÍ trajo la sonda: 62 slugs nuevos, 37 con la concesión LEÍDA DEL FICHERO** (27 nombres ×
2 ramas por repositorio, sin parar en el primer acierto) y **25 que no conceden nada en 54 rutas.**

| Repo | Concesión LEÍDA | Stars | Qué es |
|------|-----------------|-------|--------|
| [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | **ISC** (727 B) | 374 | El cliente JavaScript de las APIs HAFAS. **La pieza central del estrato**: `db-hafas`, `vbb-hafas`, `oebb-hafas`, `nahsh-hafas` y `cached-hafas-client` cuelgan de él, **las seis ISC**. |
| [vas3k/home-assistant-berlin-transport](https://github.com/vas3k/home-assistant-berlin-transport) | **MIT** | 167 | Widget de transporte de Berlín (BVG/VBB) para Home Assistant. |
| [FahrplanDatenGarten/pyhafas](https://github.com/FahrplanDatenGarten/pyhafas) | **MIT** | 62 | Cliente **Python** de HAFAS — la contraparte del de JavaScript. |
| [matsim-org/pt2matsim](https://github.com/matsim-org/pt2matsim) | **GPL-2.0** | 63 | Convierte horarios de transporte público a red multimodal MATSim. |
| [OneBusAway/onebusaway-vdv-modules](https://github.com/OneBusAway/onebusaway-vdv-modules) | **Apache-2.0** | 15 | Librerías para datos de transporte conformes a VDV, del proyecto OneBusAway. |
| [OpenDataVBB/vdv-453-client](https://github.com/OpenDataVBB/vdv-453-client) | **ISC** | 8 | Suscripción a datos de transporte en tiempo real de una API **VDV 453/454**. |
| [OpenDataVBB/gtfs-rt-feed](https://github.com/OpenDataVBB/gtfs-rt-feed) | **ISC** | 6 | Casa VDV-454 en tiempo real contra GTFS Schedule y **emite GTFS-RT**. El puente entre la norma alemana y la norma global. |
| [geops/vdv2pg](https://github.com/geops/vdv2pg) | **MIT** | 5 | Vuelca datos **VDV 451** a PostgreSQL. |
| [OPENER-next/osm2vdv462](https://github.com/OPENER-next/osm2vdv462) | **MIT** | 5 | Pipeline de exportación **OSM → VDV 462**. |
| [user4223/ticket-decoder](https://github.com/user4223/ticket-decoder) | **GPL-3.0** | 34 | Decodifica el **código de barras del billete** a JSON (OpenCV + Aztec). Cierra por el lado alemán lo que `Patrón 178` abrió con el `.pkpass`. |
| [TOMP-WG/TOMP-API](https://github.com/TOMP-WG/TOMP-API) | **Apache-2.0** | 113 | La API **Transport Operator ↔ MaaS Provider**. Único positivo de su aguja en 30 fichas, y vale él solo. |
| [Zubia12/aidx-xml-to-json-converter](https://github.com/Zubia12/aidx-xml-to-json-converter) | **MIT** | 1 | Convierte **IATA AIDX** XML (vuelo aeroportuario) a JSON. Único positivo de su aguja. |
| [daedrics/atpco-api-sdk](https://github.com/daedrics/atpco-api-sdk) | **Apache-2.0** | 0 | Spring Boot starter para la **API de ATPCO**, el publicador de tarifas aéreas. |
| [justingarrick/htng-property-2009b-guestselfservice](https://github.com/justingarrick/htng-property-2009b-guestselfservice) | **Apache-2.0** | 5 | Implementación JAX-WS del paquete **Guest Self Service** de HTNG. La única fila con concesión de toda la aguja `HTNG`. |

🔴 **LA FILA MÁS CARA DE LA PASADA, Y VA EN LA DIRECCIÓN QUE ARRUINA UN ENCARGO:**
[`derhuerst/hafas-gtfs-rt-feed`](https://github.com/derhuerst/hafas-gtfs-rt-feed) (21★) publica
**`LICENSE-APACHE` (10 777 B, Apache-2.0)** — y su `LICENSE` de 385 B dice literalmente *«This
software is licensed under **License Zero Prosperity 3.0.0** and contributions are licensed under
Apache 2.0»*. **El núcleo es NO COMERCIAL** (*«use and share this software for noncommercial
purposes for free and to try this software for commercial purposes for thirty days»*,
`LICENSE-PROSPERITY.md`, 3056 B, HTTP 200). 🔑 **El fichero con el nombre permisivo es el
SECUNDARIO, y el restrictivo se llama `LICENSE-PROSPERITY.md`, que NO estaba en mis 27 nombres.**
La API dice `NOASSERTION`. ⇒ `Patrón 194`. **Lo salvó la detección de disyunción, no la lista.**

🔧 **Y dos formas de declaración que esta KB no tenía registradas, las dos halladas leyendo:**
- [`Artens/datex2xml`](https://github.com/Artens/datex2xml): su `LICENSE` de 2096 B **no es una
  licencia, es un paquete de metadatos Adobe XMP** (`<x:xmpmeta>`, `xapRights:Marked=True`). **Un
  fichero llamado `LICENSE` puede ser metadato de máquina.**
- [`derf/Travel-Status-DE-HAFAS`](https://github.com/derf/Travel-Status-DE-HAFAS): su `COPYING` de
  155 B es una **referencia a OTRO proyecto** — *«licensed under the same terms as Perl itself»*
  (es decir Artistic-1.0 **o** GPL-1.0-or-later). **La concesión no está en el repositorio: está en
  Perl.** ⇒ `Patrón 195`.

🔴 **`Patrón 173`, SEXTA pasada, y con DOS organismos de norma nuevos:** no conceden nada en 54
rutas **`HTNG/htng-express`, `HTNG/Lightweight-Messaging` y `HTNG/OpenAPI`** (los tres de la cuenta
oficial de **Hospitality Technology Next Generation**) ni **`VDVde/VDV301`, `VDVde/VDV463` y
`VDVde/VDV-435-IoM`** (los tres de la cuenta oficial del **VDV** alemán). 📌 **Y el contraste que
importa: la UIC SÍ concedió (OSDM, Apache-2.0, pasada 113) y `IATA-Cargo/ONE-Record` es MIT. El
vertical se divide en organismos que conceden y organismos que no, y ya hay dos de cada.**

## 2026-12-29 — pasada 113: 🥇🥇🥇 **para un token corto y homónimo `search/repositories` no es un canal de descubrimiento: el estrato existe, esta KB ya lo publica, y NINGUNA de las cuatro configuraciones de consulta lo recupera**

**Serie de ruido #53**. Doce artefactos y programas con nombre propio del vertical, sondeados como
aguja desnuda: `NeTEx` `TransXChange` `EDIFACT` `GBFS` `OSDM` `SSIM` `VDS` `SSM` `NDC` `PADIS`
`OpenTravel` `CIN` (**358 fichas etiquetadas a mano**, 88 positivos de dominio, 24,6 %).
**4 de las 12 quedaron FUERA del denominador antes de medir** porque sus nombres están en el
vocabulario de admisión (`GBFS`, `NDC`, `NeTEx`, `TransXChange`): la mitad barata de la obligación
140 las cazó en su primera corrida, y se publican como **sombra**, sin puntuar.

🔑 **EL HALLAZGO, Y NO ES EL QUE SE SELLÓ.** El sobre preguntaba *cuántas agujas captan* y
predijo que captarían las que son un FORMATO DE FICHERO. **Las dos mitades cayeron en direcciones
opuestas:** de las 5 agujas-FORMATO limpias, **0 superan el 50 %**; la única que lo supera es
`OpenTravel`, **que se selló como PROGRAMA**. Y el confundido que el propio sobre declaró —el LARGO
del token, `Patrón 177`— **resulta ser el mecanismo**: clasifica **6 de 8** contra **2 de 8** del
criterio sellado, que queda **por debajo del azar**.

🥇🥇🥇 **Pero lo caro está en el RECALL, que la sonda no mide por construcción.** Esta KB **ya
publica 25 repositorios** cuyo nombre lleva el token de cuatro de estas agujas —`NDC` (11 slugs,
entre ellos `airtechzone/ndc-xml-172` y `damadov/iata-ndc-java-api`), `VDS` (4, entre ellos
`tsenger/vdstools` y `australian-passport-office/vds-nc-reader-library-android`), `SSIM` (7, entre
ellos `skhrvg/iata-ssim`) y `SSM` (3)— y **la aguja desnuda devuelve 0 de los 25.**
**Se probaron las cuatro configuraciones y fallan las cuatro:**

| Configuración | Recall sobre los 25 miembros que la KB ya publica |
|---|---|
| `q=<token>&sort=stars` (la desnuda) | **0 de 25** |
| `q=<token> in:name&sort=stars` | **0 de 25** |
| `q=<token>` sin `sort` (relevancia) | **1 de 15** medidos (`galuszkak/ndc-clearance`) |
| `q=<token> in:name` sin `sort` | **0 de 15** medidos |

🔑 **`in:name` no cambió NADA** (`total_count` sólo cayó un 3 % en `NDC`: 3998 → 3878). **El
mecanismo no es el alcance del match: es que los repositorios de dominio de este vertical tienen
0–5 estrellas y cualquier homónimo con 20 basta para sepultarlos en 30 fichas.** ⇒ `Patrón 185`.
📌 **Consecuencia operativa: los 25 se hallaron por OTRA ruta —un token VECINO del mismo estrato,
como `li0ard/vds` que entró por `emrtd` en la 112— y esa ruta es la que vale, no ésta.**

**Lo que SÍ trajo la sonda: 44 slugs nuevos con la concesión LEÍDA DEL FICHERO** (44 rutas por
repo, sin parar en el primer acierto), de los cuales **22 no conceden nada en 44 rutas**.

| Repo | Concesión LEÍDA | Stars | Último push | Qué es |
|------|-----------------|-------|-------------|--------|
| [AmadeusITGroup/Edison](https://github.com/AmadeusITGroup/Edison) | **MIT** | 32 | 2026-12-16 | Parser EDIFACT en Python con árbol sintáctico real, **publicado por un GDS** (Amadeus). La única fila de la aguja `EDIFACT` que es de viaje además de los ejemplos PNRGOV. |
| [mtransitapps/mtransit-for-android](https://github.com/mtransitapps/mtransit-for-android) | **Apache-2.0** | 45 | 2026-12-29 | App de transporte público multi-agencia (GTFS + GBFS) en producción en Canadá. |
| [UnionInternationalCheminsdeFer/OSDM-testing](https://github.com/UnionInternationalCheminsdeFer/OSDM-testing) | **Apache-2.0** | 4 | 2026-05-19 | Escenarios de prueba del equipo OSDM de la UIC. |
| [UnionInternationalCheminsdeFer/OSDM-Converter](https://github.com/UnionInternationalCheminsdeFer/OSDM-Converter) | **Apache-2.0** | 1 | 2026-12-15 | Convierte el formato tarifario antiguo al OSDM Offline. |
| [Price-Win/pricewin-skills-hub](https://github.com/Price-Win/pricewin-skills-hub) | **MIT-0** (🔴 corregida, ver abajo) | 2 | 2026-08-09 | Agent skills para búsqueda de hotel y comparación de precio de OTA (Agoda · Booking · Google Hotels). |
| [IamWarlock/opentravel-crm](https://github.com/IamWarlock/opentravel-crm) | **MIT** | 1 | 2026-12-08 | CRM y gestión para agencias de viaje y tour operadores. |
| [RhinogStudio/txc-suite](https://github.com/RhinogStudio/txc-suite) | **MIT** | 0 | 2026-12-22 | Herramientas de navegador para ver, validar y actualizar horarios TransXChange. |
| [bustimes/transxchange-parser](https://github.com/bustimes/transxchange-parser) | **MIT** | 5 | 2026-12-21 | Parser TransXChange del proyecto `bustimes.org`. |
| [mihira/opentravel-xml-api](https://github.com/mihira/opentravel-xml-api) | **MIT** | 5 | 2014-01-20 | API Python para generar mensajes OpenTravel XML. **Sin push desde 2014.** |
| [davispeixoto/PHP-OTA](https://github.com/davispeixoto/PHP-OTA) | **MIT** | 4 | 2015-05-22 | Implementación PHP de la especificación OTA. **Sin push desde 2015.** |

🔴 **Y DOS CORRECCIONES DE MI PROPIO LECTOR, LAS DOS EN DIRECCIÓN RESTRICTIVA** —el inverso exacto
de `Patrón 182`, que la 112 midió en dirección permisiva:
- **`marcplouhinec/opentravelmate` NO es GPL-3.0, es LGPL-3.0.** Publica `COPYING` (texto GPL) **y
  `COPYING.LESSER`** (LGPL-3.0, 7651 B, HTTP 200). 🔑 **`COPYING.LESSER` no estaba en mi barrido de
  22 nombres: el barrido completo es NECESARIO y NO SUFICIENTE —el límite real es la LISTA.**
  ⇒ `Patrón 187`.
- **`Price-Win/pricewin-skills-hub` NO es MIT, es MIT-0.** Su título dice literalmente *MIT No
  Attribution*. 🥇 **La API acertó y mi lector de fichero falló: PRIMER caso en esta KB en que el
  campo `license` gana al fichero.** ⇒ `Patrón 186`, y la lectura correcta de `Patrón 166` no es
  *«la API miente»* sino que **los dos canales fallan en sitios distintos**.

## 2026-12-29 — pasada 112: 🥇🥇🥇 **el vocabulario de admisión no trae nada: un término FILTRA y sólo una aguja TRAE, y el estrato que llevaba seis pasadas dentro del filtro estaba entero sin ver**

**Serie de ruido #52**. Agujas-palabra: `availability` `inventory distribution` `credential` `wallet` `ledger`
`refund` `tile` `spatial` (**8**, desnudas, 30 fichas cada una = **240 fichas etiquetadas a mano**). Agujas de
documento: `bcbp` `pkpass` `emrtd` (**3**, 90 fichas más).

🥇🥇🥇 **EL HALLAZGO, Y ESTABA A LA VISTA DESDE LA PASADA 106.** El término `pkpass` lleva **seis pasadas**
dentro del vocabulario de `capa_de()` (capa `documento`) y había producido **cero** filas. Sondeado como
aguja devuelve **27 positivos de dominio de 30 fichas (90,0 %) y LOS 27 SON NUEVOS**: el contenedor
`.pkpass` —donde el viajero lleva encima la tarjeta de embarque— **nunca se había mirado**. 🔑 **Un término
del vocabulario FILTRA lo que ya se trajo; no TRAE nada. Sólo una aguja trae.** ⇒ `Patrón 180`.

🥇🥇🥇 **LA HIPÓTESIS DE LA LONGITUD, REFUTADA EN LA DIRECCIÓN CONTRARIA.** La nominación 3 escribió antes de
sondear que *«la precisión correlaciona con la LONGITUD del término, no con la capa»*. Medido: **8 de 8
términos-palabra tienen precisión 0,0 % — 240 fichas, CERO de viaje** (`112-P3a` **REFUTADA**, la cota era
≤ 2 de 8; la tasa base de las siglas era 8 de 14). `wallet` devuelve carteras de criptomoneda, `availability`
alta disponibilidad de bases de datos, `credential` gestores de contraseñas, `tile` **gestores de ventanas en
mosaico**. 🔑 **No es la longitud: es que `mrz`, `visa`, `bcbp`, `pkpass` y `emrtd` NOMBRAN EL OBJETO y
`availability`, `refund` o `ledger` nombran una FUNCIÓN — y la función la posee el software general.**

🥇🥇 **LA PODA EJECUTADA, Y EL 3 % QUE NO ES UN 3 %.** `Patrón 177` se ejecuta: **242 → 114** admisiones sobre
las 420 con **coste 0** en recuperación (`112-P1a` **ACIERTO**) y pérdida de **3,18 %** en
`repos/foundations.md` (`112-P1c` **ACIERTO**). 🔴 **Pero 6 de las 7 filas perdidas llevan la sigla en su
acepción del VERTICAL:** `ota` es **OpenTravel Alliance** (dos filas), `otp` es **OpenTripPlanner**, `gds` es
**Global Distribution System** (dos filas, una de 3.510★) y `crs` es el **código de estación de National
Rail**. ⇒ `Patrón 181`: **la precisión es propiedad del término Y DEL CORPUS**, así que la poda vale para
ADMITIR y no para RETENER.

🥇 **MI PROPIA HIPÓTESIS, MUERTA, Y DOS DE TRES VALIDACIONES CONTAMINADAS POR MI PROPIO SOBRE.** `112-P2c`
proponía partir `Patrón 171`: que una receta sí generaliza *dentro* de su estrato. Medido sobre la **única**
aguja tercera limpia (`pkpass`): **FN 1,0000 — no recupera ni uno de los 27**. `bcbp` (0,0952) y `emrtd`
(0,1538) **parecían confirmarla y están contaminadas**: sellé sus nombres DENTRO de los 6 términos de la
receta y además las nombré como agujas terceras candidatas. **Lo imprimió una comprobación escrita en
código, no una relectura.** ⇒ `Patrón 171` queda **reforzado**.

**26 FILAS NUEVAS, TODAS CON LA CONCESIÓN LEÍDA DEL FICHERO** (22 nombres × 2 ramas = 44 rutas por repo),
en `repos/foundations.md` y `verticals/solutions.md`: **17 MIT · 5 Apache-2.0 · 4 GPL-3.0 · 1 AGPL-3.0 ·
1 MPL-2.0 · 1 EUPL-1.2 · 2 sin concesión en 44 rutas.** Lo más usable: `tschoffelen/php-pkpass` (MIT, 985★),
`tutu-wallet/passes-android` (Apache-2.0, 197★, **verifica la firma del pase**),
`tomasmcguinness/dotnet-passbook-validator` (MIT, 109★) y `georgesmith46/bcbp` (MIT, 65★).

🔴 **DOS TRAMPAS DE NOMBRE DE FICHERO COBRADAS OTRA VEZ** (`111-D9`): `ThatDesert/bcbp` ships **`LICENCE`**
(británica) y `pablo-s/passes` ships **`COPYING`**. Un barrido de cuatro nombres habría publicado las dos como
*sin concesión*. **Y una concesión DOBLE que ningún canal ve entera:** `wearekesk/identity-crates` publica
`LICENSE-MIT` **y** `LICENSE-APACHE` con 200 las dos — mi lector dijo MIT, la API dijo Apache-2.0, **los dos
informaron media concesión y la verdad es más permisiva que ambas**. ⇒ `Patrón 182`.

**SIETE DEFECTOS, LOS SIETE MÍOS, Y LOS DOS ÚLTIMOS LOS CERRÓ LA PUERTA:** `112-D1` **la 111 publicó el mismo denominador dos veces desde dos
caminos de código** (243 contra 242) y re-derivado son **242 filas / 241 slugs distintos / 1 slug duplicado**,
con `trilomix/GDS3D` admitido por el camino flojo y rechazado por `capa_de()` · `112-D2` 🥇 **la frontera de
palabra que `102-D1` introdujo para matar la subcadena también mata el PLURAL**: `passport` no casa
`passports`, y por eso `konstantint/PassportEye` es el único falso negativo de vocabulario de los 38 —
**13 de 420 y 6 de 897 filas sólo casan en plural, y todos los controles son en singular** · `112-D3` el
lector de concesiones **para en el primer fichero** y publica media disyunción · `112-D4` **mi sobre contaminó
2 de 3 agujas terceras** · `112-D5` 🥇 **`112-P4a` acertó con un criterio que casi no podía fallar**: `git
log -S` sobre un numeral desnudo da **373 de 373 (100 %)**, pero **sólo 49 (13,1 %) tienen un origen
inequívoco**. 🔑 **La obligación 139 que esta pasada estrena NO basta: un margen puede ser enorme y el
OPERADOR seguir siendo incapaz de devolver el valor que falsa.**

🔴 **Y LOS DOS QUE CERRÓ LA PUERTA:** `112-D6` **el instrumento de la serie de ruido, corrido DESPUÉS del
contenido, leyó su propia publicación** y propuso un id de más —el correcto es **#52** = max(51, 51) + 1, y
el 51 sólo existe ANTES de escribir—; `112-D7` escribí la referencia cruzada del id **en negrita**, que es la
forma reservada a la publicación, **en el mismo párrafo que declaraba que no lo era**. 🔑 **Y al redactar ese
defecto, citar la forma prohibida la reprodujo y volvió a cerrar el commit: una puerta que valida por `grep`
no distingue una mención de un uso.**

**CANAL OBLIGADO, Y LA PRIMERA VEZ QUE ESTA KB NO SE LO COBRA:** las 4 regionales **0 repositorios (13.ª
consecutiva)**, las 4 globales **0 NUEVOS (6.ª consecutiva)** — **6 candidatos vivos, los 6 ya en la KB, 0
fantasmas**. 🔴 **Las dos predicciones se sellaron NO PUNTUABLES por la obligación 139 (margen 0): doce y
cinco pasadas cobrándose un acierto cuya cota era exactamente su tasa base.**

## 2026-12-29 — pasada 111: 🥇🥇🥇 **el filtro que gobierna la admisión de esta KB dice que sí al 57,9 % de un corpus que no es de viaje, y la rama que once pasadas afinaron admite 1 ficha de 420**

**Serie de ruido #51** (publicación canónica). Agujas: `otp` `h3` `crs` `rms` `ota` `pms` `gds` `visa` `bsp` `dtc` `mrz` `sca` `pci`
`pix` (14, sondeadas desnudas, 30 fichas cada una = **420 fichas etiquetadas a mano**).

🥇🥇🥇 **EL HALLAZGO.** La receta de admisión publicada es `pertenece_v2(s,d) OR capa_de(s,d)`. Sobre las 420:
**`capa_de()` admite 243 (57,9 %)** cuando los positivos reales son **40 (9,5 %)** —precisión **≈ 20 %**— y
**`pertenece_v2(11)` admite 1 de 420**. 🔑 **El `OR` hereda entero el 57,9 %, y once pasadas afinaron la rama
que aporta una ficha.** Y la trampa de medición que lo escondía: **un filtro que dice que sí al 58 % de
cualquier cosa tiene FN bajo POR CONSTRUCCIÓN** — medirle el FN no mide nada.

🥇🥇🥇 **LA CAUSA, Y LA PODA SALE GRATIS.** **13 de las 14 agujas SON términos del vocabulario de `CAPAS`**
(la nominación 2 escogió el vocabulario sin saberlo). **Ocho términos tienen precisión < 10 % y seis
exactamente 0,0 %**: `ota` (firmware), `otp` (contraseña de un solo uso), `gds` (GDSII/GDScript), `rms`
(*root mean square*), `bsp` (*board support package*), `sca` (Scala), `dtc` (*device tree compiler*), `crs`
(OWASP). **Los dos que pagan son palabras y no siglas: `mrz` 96,3 % y `visa` 57,1 %.**
✅ **Contrafactual: quitarlos baja las admisiones de 242 → 114 (128 menos) con coste 0 en recuperación
(38 → 38).** ⇒ `Patrón 177`.

🥇🥇🥇 **Y MI PROPIO ARREGLO TAMBIÉN SE DEGRADA FUERA DE MUESTRA — se selló que lo haría.** Obligación **138**,
estrenada aquí: se afina contra un conjunto y se valida contra **otro, de aguja distinta**. El parche de
planificación baja el FN de **0,8125 → 0,5000** en el conjunto de afinado (**`111-P1a` REFUTADA**, la barra era
0,20) y da **FN 1,0000 en las DOS agujas de validación** (**`111-P1d` ACIERTO**): **no recupera ni uno de los
38 positivos de documento de viaje.** ⇒ `Patrón 171` en cabeza propia.

**AGENTES NUEVOS PUBLICADOS (4), con la concesión LEÍDA del fichero** — agentes de trámite de visado, el
patrón agentic con consecuencia real más cercano que esta KB ha inventariado:
`byigitt/visa-checker` (MIT, 408★) · `bilaltosungit/schengen-visa-appointment-bot` (MIT, 218★) ·
`theoomoregbee/US-visa-appointment-notifier` (MIT, 119★) · `jeangnc/us-visa-bot` (295★) 🔴 **PolyForm
NONCOMMERCIAL: el más capaz de los cuatro y el único inservible para un encargo de pago.**

🔴 **UNA FILA CORREGIDA:** `Significant-Gravitas/AutoGPT` estaba publicada como *«MIT (insignia)»*. Leída la
concesión: **DOBLE POR DIRECTORIO** — MIT fuera de `autogpt_platform`, **Polyform Shield dentro**. La insignia
decía MIT, la API decía `NOASSERTION` y **acertó**. ⇒ `Patrón 175`.

**SIETE DEFECTOS, LOS SIETE MÍOS, CUATRO IMPRESOS POR UN CONTROL ANTES DE QUE NADA SE PUBLICARA:** `111-D1`
`| head` mata al productor con **SIGPIPE** y el artefacto no se escribe —**el fallo se parecía a un éxito**—;
`111-D2` el **cuerpo** de la GPL-2.0 menciona la LGPL y el de la GPL-3.0 menciona la AGPL, así que mi lector
filó **2 de 32 mal y una en dirección PERMISIVA**; `111-D3` **el arreglo de `111-D2` falló a la primera y lo
imprimió un fixture**; `111-D4` el detector de denominadores admitía `NFTC 203 tabla`; `111-D5` el sobre dijo
«28 ids por debajo» y son **27**; `111-D6` 🥇 **la puerta cerró mi commit y acertó: cité `bacen/pix-api` sin
leer su concesión** (leída después: **no concede nada**, y salió mejor dato que la frase que iba a publicar) **y
la publicación canónica del ruido se me fue al fichero equivocado por un punto dentro de la negrita**;
`111-D7` y la tercera acusación de la puerta era **un falso positivo mío** (marcaba tablas TRANSPUESTAS).
🔑 **Una puerta con falsos positivos enseña a ignorarla, que es el modo en que una puerta muere.**

**CANAL OBLIGADO:** las 4 consultas regionales **0 repositorios (12.ª consecutiva)**; las 4 globales **0
NUEVOS (5.ª consecutiva)** — **7 candidatos, los 7 existen y los 7 ya estaban en la KB: 0 fantasmas.**
**Los 32 repositorios nuevos salieron de dos agujas de sigla, no de las ocho consultas.**

## 2026-12-29 — pasada 110: 🥇🥇🥇 **la receta que la 109 publicó como norma de admisión rechaza 13 de 16 repositorios reales en cuanto se la saca de su muestra, y la 109 la publicó con «FN 0,0000»**

> **Serie de ruido #50** (`compose/pasada110_serie_ruido.py`), **obligación 124**:
> `compose/pasada109_ruido_resultado.json` campo `serie` = **49**, y el máximo LEÍDO en los ocho
> ficheros es también **49** ⇒ **#50**. **No del campo `travel: 23`** (26 ids por debajo).
> Agujas de esta pasada: **`TRIAS`**, **`OJP`** y **`CIF`**, las tres de la nominación 2.

### 🥇🥇🥇 `110-M2` — El hallazgo de la pasada, y NO estaba sellado: *fuera de muestra* no es un matiz, es un factor de ocho

La 109 cerró recomendando, con negrita y como **«la receta que gobierna este archivo desde hoy»**,
`pertenece_v2` con los 11 términos descontaminados y sin el `OR capa` — **«FN 0,0000 y FP 0,0000 en las dos
clases»**. Las dos clases eran el **oro ciego de la 108** y **`SIRI-29`**, y las dos estaban ya sobre la mesa
cuando se eligieron los 11 términos.

🔑 **Esta pasada le dio a esa receta 16 repositorios de dominio que no había visto nunca** —los positivos
etiquetados a mano de las agujas `TRIAS` y `OJP`— **y rechazó 13.**

| Clase | Procedencia | FN de `pertenece_v2(11)` |
|---|---|---|
| Oro ciego de la 108 (55 positivos) | **en muestra**: los 11 términos se eligieron con ella delante | **0,0000** |
| `SIRI-29` (29 negativos) | **en muestra** | FP **0,0000** |
| **`TRIAS` + `OJP` (16 positivos a mano)** | 🥇 **FUERA DE MUESTRA, sondeada hoy** | 🔴 **0,8125 — 13 de 16** |

**Y la causa se puede nombrar, que es lo que la convierte en arreglable:** los 11 términos cubren el
**vehículo y el horario** (`bus`, `coach`, `metro`, `tube`, `timetable`, `stop`, `route`, `departure`,
`arrival`) pero **no cubren la capa de NORMA DE PLANIFICACIÓN DE VIAJE**. Cada repositorio de `OJP` se
describe como *«Open Journey Planner»*, y **`journey` no está en el vocabulario**. De los 16, los únicos 3
que pasan lo hacen por la palabra `transport`, y ninguno por las otras diez.

🔴 **Lo que esto le hace a `109-P1a`:** aquel acierto ya se publicó como HUECO porque el oro ciego no podía
ver el desplazamiento de error. **Ahora se sabe que tampoco podía ver el falso negativo**, y que el 0,0000
que lo coronó era una propiedad **de la muestra**, no del filtro. ⇒ **OBLIGACIÓN 138, propuesta: ninguna
receta se publica como norma de admisión sin una clase FUERA DE MUESTRA, y la clase fuera de muestra se
obtiene DESPUÉS de congelar el vocabulario.**

### 🥇🥇 `110-P2` — La fábrica de negativos existe, y la aguja que la surte yerra en LAS DOS DIRECCIONES a la vez

La nominación 2 pidió sondear tres siglas homónimas y preguntar cuántas fabrican ≥ 10 negativos difíciles.

| Aguja | `total_count` | devueltos | positivos **a mano** | negativos | **DIFÍCILES** | nuevos de dominio | firma `Patrón 164` |
|---|---|---|---|---|---|---|---|
| **`TRIAS`** | 899 | 30 | 4 | 26 | 🥇 **11** | **4** | 🔴 no |
| **`OJP`** | 635 | 30 | **12** | 18 | 0 | 🥇 **10** | 🔴 no |
| **`CIF`** | **40.729** | 30 | **0** | **30** | 0 | 0 | ✅ **sí** |

- ✅ **`110-P2b` ACIERTO:** `TRIAS` fabrica **11 negativos difíciles**, exactamente como `SIRI` fabricó 11.
  **Es la segunda aguja homónima que surte una clase de prueba, y la fábrica queda demostrada.**
- 🔴 **`110-P2a` REFUTADA, 1 de 3:** sólo `CIF` presenta la firma de `Patrón 164`. 🔑 **Y la refutación
  enseña algo: `TRIAS` y `OJP` son homónimas Y PRODUCTIVAS A LA VEZ** — 899 y 635 resultados, con 4 y 12
  artefactos reales dentro. **La homonimia no implica `total_count` alto, y `Patrón 164` sólo reconoce a las
  homónimas MASIVAS.** ⇒ `Patrón 172`.
- ✅ **`110-P2d` ACIERTO (y es la cláusula de la obligación 137): 14 repositorios de dominio nuevos**, el
  mismo día en que las ocho consultas obligadas dan **0** por **undécima** vez.

### 🔴 Y la medida que la obligación 137 obliga a poner al lado: `capa_de()` yerra en las DOS direcciones, en la MISMA sonda

| Aguja | `capa_de` dice dominio | a mano son | error |
|---|---|---|---|
| `TRIAS` | 15 | **4** | 🔴 **+11 FALSOS POSITIVOS** (todos por el token `trias`) |
| `OJP` | 5 | **12** | 🔴 **−7 FALSOS NEGATIVOS** |
| `CIF` | 0 | 0 | ✅ coinciden |

🔑 **Trece pasadas de esta KB han discutido `capa_de` midiendo UNA dirección cada vez. En una sola sonda de
60 fichas yerra en las dos, y en sentidos opuestos según la aguja.** 📌 **Los 11 falsos positivos de `TRIAS`
son el caso `siri` otra vez, con otra sigla: `trias-lab`, `triasteam` (blockchain), `lareaulab/Trias` (mRNA),
`trias-project/trias` (especies invasoras), `rjoberon/trias-algorithm` (conceptos triádicos) y
`dwb/trias` (**un proxy HTTP sobre SSH**).**

### ✅ `110-P3` — Y el arreglo, que esta vez SÍ se midió en las dos direcciones antes de publicarse

Barrido término a término de los **128** de `CAPAS` contra `SIRI-29`, con el FN sobre los 55 positivos del
oro ciego **en la columna de al lado** (obligación 137, estrenada en esta pasada):

| Término quitado | FP estrato DIFÍCIL (11) | FN de 55 | veredicto |
|---|---|---|---|
| — (base) | **11/11 = 1,0000** | 9/55 | — |
| 🥇 **`siri`** | ✅ **0/11 = 0,0000** | ✅ **9/55, SIN CAMBIO** | ✅ **gratis** |
| `ndc` | 11/11 | 🔴 10/55 | empeora las dos |
| `transxchange` | 11/11 | 🔴 **23/55** | empeora mucho |

✅ **`110-P3b` y `110-P3c` ACIERTO: un solo término explica el 100 % del falso positivo del estrato difícil, y
quitarlo no cuesta ni una recuperación.** 🔑 **Esta vez el par se selló junto, y por eso se puede publicar la
receta sabiendo que no es un desplazamiento de error** — que es literalmente para lo que nació la 137.

🔴 **Pero el barrido trae su propio límite, y se dice:** de los **128** términos, **sólo 3** cambian algo al
quitarse. **Los otros 125 no están limpios: están SIN EXAMINAR**, porque no hay clase negativa que los
ejercite. **`110-P3d` REFUTADA**: las **10 de 10** siglas que la nominación 3 señaló a ojo (`siri`, `otp`,
`h3`, `trias`, `crs`, `rms`, `ota`, `pms`, `gds`, `visa`) **sí están** en el vocabulario — yo predije ≤ 7.
📌 **Y `trias` acaba de pasar de «sospechosa a ojo» a «11 falsos positivos medidos»: la lista a ojo iba bien
encaminada y el vocabulario tiene 39 términos de ≤ 5 caracteres (0,3047), no los 20 que yo supuse.**

## 2026-12-29 — pasada 109: 🥇🥇🥇 **la aguja que la 108 tiró por «mal formada» era la MEJOR CLASE NEGATIVA que esta KB ha tenido, y con ella el filtro recomendado falla en 11 de 11**

> **Serie de ruido #49** (`compose/pasada109_serie_ruido.py`), **obligación 124**:
> `compose/pasada108_ruido_resultado.json` campo `serie` = **48** ⇒ **#49**. **No del campo `travel: 23`**
> (26 ids por debajo). Agujas de esta pasada: las **tres variantes de `SIRI`** de la nominación 4.

### 🥇🥇🥇 `109-M1` — La clase negativa difícil no había que construirla: estaba en la basura de la pasada anterior

La **nominación 3** pedía construir una clase negativa difícil con *«las 32 fichas de marketing que la 106
auditó»*. **No hizo falta.** La pasada 108 sondeó la aguja `SIRI`, obtuvo `total_count` = 25.597 con
`DOMINIO_sí` = 0, la declaró **homónimo mal formado** (`Patrón 164`) y **descartó las 30 filas**.

🔑 **Esas 30 filas son una clase negativa casi perfecta.** Etiquetadas a mano esta pasada: **1 artefacto de
viaje** (`motis-project/motis`) **y 29 que no lo son** — Apple Siri, HomeKit, `sirix`/`sirius` (bases de
datos), `sirikali` (GUI de cifrado), SiriusXM. **Cumple las tres obligaciones y se verificó en código:**

| Obligación | Qué exige | Cómo lo cumple |
|---|---|---|
| **132** independencia | la clase no la produce el instrumento juzgado | las filas vienen de `search/repositories`; **las etiquetas las escribe esta pasada leyendo descripciones** |
| **134** dificultad | compartir vocabulario con el instrumento | **`siri` está LITERALMENTE en `CAPAS["normas_transporte"]`** |
| **135** autoría | las etiquetas no las escribió el filtro | ✅ el reparto `sí`/`no` de la 108 (0/30) **no se usa** |

### 🔴 Y el resultado invierte la recomendación de `Patrón 163`

`Patrón 163` recomendó `capa_de()` sobre `pertenece()` porque medía **FP 0/3**. Sobre esta clase:

| Filtro | FP sobre los 29 | **FP estrato DIFÍCIL (11)** | FP estrato FÁCIL (18) | ¿recupera `motis`? |
|---|---|---|---|---|
| `pertenece()` (la de la 108) | **0/29** = 0,0000 | **0/11** = 0,0000 | 0/18 | 🔴 no |
| `pertenece_v2` (17 términos) | 11/29 = 0,3793 | **11/11 = 1,0000** | 0/18 | 🔴 no |
| **`pertenece_v2` (11 descontaminados)** | **0/29** = 0,0000 | **0/11** = 0,0000 | 0/18 | 🔴 no |
| `capa_de()` **sola** | 11/29 = 0,3793 | **11/11 = 1,0000** | 0/18 | ✅ sí |
| **COMPUESTO `v2(11) OR capa`** | 11/29 = 0,3793 | **11/11 = 1,0000** | 0/18 | ✅ sí |

🔑 **`capa_de()` falla en el 100 % del estrato difícil y en el 0 % del fácil.** El `FP 0/3` que lo recomendó
**no medía nada**: sus tres negativos eran fichas de aerolínea, que no comparten vocabulario con la capa.
📌 **El precio exacto del `OR`: recupera `motis` (1 positivo) y mete 11 falsos positivos. 1 a 11.**

### 🔴 El gate de la obligación 134 declaró «fácil» una clase cuyo estrato difícil tiene el 100 % del error

El gate mide *«negativos que comparten ≥ 1 token con el vocabulario, bar ≥ 0,50»* y dio **11/29 = 0,3793 ⇒
clase FÁCIL**. 🔑 **Pero los 11 que comparten token SON EXACTAMENTE los 11 falsos positivos.** La clase no es
fácil: **es BIMODAL, y el gate la promedió hasta hacerla parecer fácil.**
⇒ **se estratifica en vez de aflojar el bar** — `Patrón 167`.

## 2026-12-29 — pasada 108: 🥇🥇🥇 **el filtro de dominio de esta KB RECHAZA 20 de 55 artefactos de viaje reales, y los 20 son el MISMO estrato**

> **Serie de ruido #48** (`compose/pasada108_serie_ruido.py`), **obligación 124**:
> `compose/pasada107_ruido_resultado.json` campo `serie` = **47** ⇒ **#48**. **No del campo `travel: 23`**
> (**25 ids por debajo**; octava pasada consecutiva en que la regla de flota leída literal daría mal aquí).
> **Aciertos crudos de colisión: 0.** Slugs ya en la KB: **1.806**.

### 🥇🥇🥇 `pertenece()` tiene un 36,4 % de falso negativo, y no es ruido: es un AGUJERO CON FORMA

`108-P1b` midió el filtro de admisión de esta KB contra un **oro etiquetado A CIEGAS** (procedimiento sellado:
extraer `(slug, desc, estrellas)` **descartando en código** el campo `motivo` y la pertenencia a `si`/`no`,
etiquetar a mano, y **sólo entonces** unir con el veredicto). **Resultado: 20 falsos negativos de 55 positivos
de oro = 0,3636**, contra un bar sellado de ≥ 0,25. ✅

🔑 **Y lo que importa no es la tasa, es que los 20 son el MISMO estrato: autobús y horario británico.**
`DOMINIO` contiene `rail`, `ferry`, `transit`, `gtfs`, `ndc` — **y no contiene `bus`, `timetable`, `transport`,
`tube`, `coach`, `stop` ni `route`.** Por eso cae `bustimes/bustimes.org` (**149★, el repositorio con más
estrellas del lote**), y con él `bristolbusbot`, `london-tube`, `bussin`, `pytxc`, `transidate`, `txc-suite` y
trece más.

| Filtro | Falso negativo sobre los 55 | Falso positivo sobre los negativos |
|---|---|---|
| **`pertenece()`** (el que admite hoy) | **20 / 55 = 0,3636** | 0 / 3 |
| **filtro de CAPA sobre la descripción** | **9 / 55 = 0,1636** | 0 / 3 |

**`108-P1c` ACIERTO: la capa MÁS QUE MITAD el falso negativo sin pagar un solo falso positivo** (obligación 110,
las dos direcciones medidas y publicadas). ⇒ `Patrón 163`.

### 🔴 El oro NO TIENE CLASE NEGATIVA, y eso contesta la nominación 2 desmontándola

`108-P1a` selló que los positivos de oro caerían en **[0,30 , 0,80] de 58** y midió **55 de 58 = 0,9483**:
🔴 **REFUTADA por el lado alto.** **Los únicos 3 negativos son fichas de perfil de API auto-generadas
(`api-evangelist/{virgin-atlantic,jetblue,breeze-airways}`), y con 3 miembros el gate de la obligación 134 es
IMPUNTUABLE.**

🔑 **La razón es estructural y vale como respuesta a la nominación 2 de la 107: una aguja que es el NOMBRE
PRECISO DE UNA NORMA (`TransXChange`, `IATA NDC`) devuelve casi sólo artefactos de dominio. El canal de agujas
NO PUEDE producir una clase negativa difícil, porque su precisión es justo lo que la hace productiva.**
**La clase negativa difícil hay que construirla en otro canal — y la 107 ya nombró cuál: las fichas de
marketing que la 106 auditó.**

### 🔴 Y las ocho consultas obligadas: cero nuevos por SEGUNDA pasada consecutiva

**`108-P5a` ACIERTO (novena consecutiva): las 4 consultas regionales devolvieron CERO repositorios.**
**`108-P5b` ACIERTO (segunda consecutiva): las 4 globales devolvieron CERO NUEVOS.** Los candidatos que la
prensa global nombra —`zero-to-mastery/travel-guide`, `carlyrichmond/context-engineering-ai-agent`,
`Trunks820/Yuntu`, `michaelpersonal/trip-optimizer`— **estaban YA los cuatro publicados aquí** (verificado por
`grep` en los ocho ficheros). 📌 **Ninguna fila de agente nueva esta pasada, y se dice en vez de rellenar.**

## 2026-12-29 — pasada 107: 🥇🥇🥇 **las OCHO consultas obligadas devolvieron CERO repositorios nuevos, y UNA aguja rotada devolvió OCHO que esta KB no había visto**

> **Serie de ruido #47** (`compose/pasada107_serie_ruido.py`), **obligación 124**:
> `compose/pasada106_ruido_resultado.json` campo `serie` = **46** ⇒ **#47**. **No del campo `travel: 23`**
> (**24 ids por debajo**; séptima pasada consecutiva en que la regla de flota leída literal daría mal aquí).
> **Aciertos crudos de colisión: 0.** ⚠️ **Y eso no lo valida: `#47` ES prefijo de `#470`–`#479`, así que un
> positivo crudo habría sido esperable y probablemente falso.** Slugs ya en la KB: **1.788**.

### 🔴 El cero de los agentes, dicho con los cinco nombres para que sea auditable

`107-P5b` subió el bar de la 105 y la 106 —de `≥ 1` a **`≥ 2` repositorios nuevos, de dominio, con la licencia
leída del FICHERO**— precisamente porque `≥ 1` ya se había cumplido dos pasadas seguidas. **Midió 0.**
**Los cinco candidatos que la prensa global devolvió (`flyai-skill` 1.322★, `Yuntu` 54★, `trip-optimizer` 36★,
`ai_travel_agent` 7★, y `pydevcasts/travelai` que da HTTP 422) estaban YA PUBLICADOS aquí, los cuatro vivos.**

🔑 **La saturación regional lleva ocho pasadas. Ésta es la primera en que el canal GLOBAL también da cero.
Las ocho consultas obligadas, juntas, han dejado de producir inventario a esta formulación.**
🔴 **Y la prueba de que eso NO es agotamiento del dominio está en la misma ejecución, a minutos de distancia:**

| Canal | Repos de dominio devueltos | **Nuevos para la KB** |
|---|---|---|
| **Las 8 consultas obligadas** (4 globales + 4 regionales) | 4 | **0** |
| **Las agujas de la serie de ruido** (`TransXChange`, `IATA NDC`) | 36 | **34** |

**`TransXChange`: 28 resultados, 8 de dominio, CERO en la KB.** Esta KB agotó `GTFS`, `NeTEx` y `GBFS` en
pasadas anteriores y **nunca preguntó por la norma británica**. **`IATA NDC`: 32 resultados, 28 de dominio,
sólo 2 en la KB** — y esta KB **documenta el plano NDC desde la pasada 50 sin haber barrido nunca su
inventario**. 📌 **Un plano documentado no es un plano inventariado, y 24 pasadas no notaron la diferencia.**

### 🔴 Y tres defectos míos de lectura de licencias, los tres en la misma dirección

`107-D5`: mi lector resolvía la familia **por nombre sin atar la versión**, y **un texto que NOMBRA a otra
familia lo derrota**: la MPL-2.0 (que cita la GNU GPL) salió `GPL-3.0`; una GPL-2.0 salió `GPL-3.0`; y una
**GPL-3.0 salió `AGPL-3.0` porque el §13 de la GPL-3.0 se titula «Use with the GNU Affero General Public
License»**. 🔑 **Las tres veces el campo `license` de la API —que esta KB trata como aserción de tercero—
ACERTÓ, y el instrumento propio falló.**
`107-D6`: y el **arreglo fue peor que lo arreglado en un modo nuevo** — el re-lector quitó la comprobación de
`%{http_code}` y **leyó «404: Not Found», 14 bytes, como si fuera un fichero de concesión**. Familia de
`106-D1` y de `89-D8` de `retail`. ⇒ lector v3 con versión atada, `http_code` obligatorio y contraste de huella.

## 2026-12-29 — pasada 106: 🥇🥇🥇 **la nominación de tres pasadas midió 2 de 67, y 14 de las 17 filas que acusé ya estaban bien**

> **Serie de ruido #46** (`compose/pasada106_serie_ruido.py`), **obligación 124**:
> `compose/pasada105_ruido_resultado.json` campo `serie` = **45** ⇒ **#46**. **No del campo `travel: 23`**
> (**23 ids por debajo**; sexta pasada consecutiva en que la regla de flota leída literal daría mal aquí).
> **Aciertos crudos de colisión: 0.** 🔑 **Y eso no valida el chequeo: `#46` ES prefijo de `#460`–`#469`.**
> **Agujas rotadas:** `Elastic License 2.0` (**70**, dominio **0/30**) · `NeTEx` (**883**, **13 de 30 ya en la
> KB**, mediana **35★**) · `Digital Travel Credential` (**total_count = 1**).

### Seis agentes verificados, y el más estrellado lo rechaza el filtro de ADMISIÓN

| Agente | Licencia leída de los bytes | ★ | push |
|---|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** · 11.357 B · `c71d239df917` | 50 | 2026‑12 |
| [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** · 1.072 B · `master/LICENSE`, **19 sondas** | 120 | **2026‑12‑24** |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | ✅ **MIT** · 1.066 B | 54 | 2026‑11‑23 |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** · 1.069 B | 11 | 2026‑10‑04 |
| [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | ✅ **MIT** · 1.070 B | 7 | 2026‑09‑01 |
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** · 1.070 B — 🔴 **`pertenece()` LO RECHAZA** | **1.322** | 2026‑11‑30 |

🔑 **La *skill* de viaje de Fliggy/Alibaba, el repositorio más estrellado del barrido, cae por tener como
descripción entera `fly ai agent skill` — ni una palabra del vertical.** `Patrón 154` concedía que `pertenece()`
sirve al menos como filtro de **ADMISIÓN**; **aquí falla en la admisión.** ⇒ `Patrón 156`.

### 🔴 El bar se cumplió por un defecto MÍO, y tardó dos auditorías en caer

`106-P1b` se selló en **≥ 0,33** (= 1 de 3, la única tasa que la 105 midió) y el instrumento imprimió
**23/67 = 0,3433 → ACIERTO**. **Era falso dos veces:**

- **`106-D5`** — `norm_fam` aplicaba `.replace("CC-BY-","CC-BY")` **antes** de `.replace("CCBY","CC-BY")`: el
  lado ya guionado perdía el guion (`CC-BY-NC` → `CC-BYNC`) y el otro no ⇒ **6 filas donde publicado y leído son
  LA MISMA FAMILIA salieron marcadas «cambia»**. 🔑 **El ORDEN de los reemplazos: `105-P3a` (prefijo) y
  `105-D8` (palabras separadas) son este mismo animal, y la 105 los cerró LOS DOS. Lo volví a cometer una
  pasada después.** ⇒ **0,1343, REFUTADA.**
- **`106-D6`** 🥇🥇 — **ligué la etiqueta CC al slug por CO-OCURRENCIA EN LA LÍNEA, y eso no es una ligadura.**
  **14 de las 17 filas acusadas ya eran correctas y más precisas que mi lector**, porque publican **dos
  licencias en una línea — código Y datos**. ⇒ **0,0299, REFUTADA POR UN ORDEN DE MAGNITUD.**

**Los 2 errores reales:** `MobilityData/mobility-database-catalogs` (`CC0-1.0` publicado → **Apache-2.0** en
bytes) y `mak4lab/aphis-pet-travel-data` (`CC-BY` publicado → **CC0**). **Ambos corregidos en su propia fila,
tachados y no borrados.**

---

## 2026-12-29 — pasada 105: 🥇🥇🥇 **una licencia NO COMERCIAL llevaba publicada como `CC-BY` — con huella, con bytes y con un párrafo de análisis encima**

> **Serie de ruido #45** (`compose/pasada105_serie_ruido.py`), derivada por **obligación 124**:
> `compose/pasada104_ruido_resultado.json` campo `serie` = **44** ⇒ **#45**. **No del campo `travel: 23`**
> (22 ids por debajo) **ni del máximo tipográfico. Quinta pasada consecutiva en que la regla de flota, leída
> literal, daría mal aquí.**
> 📌 **Aciertos crudos de colisión: 0**, contra los 2 falsos positivos por prefijo de la 104. 🔑 **Y eso no
> valida el chequeo: `#45` ES prefijo de `#450`–`#459`; esos ids simplemente aún no existen.**
> **Agujas rotadas:** `PolyForm Noncommercial` (**848**, dominio 0/30) · `GBFS` (**1.318**, **8 de 30 ya en la
> KB**, mediana 28★) · `Commons Clause` (**62**, dominio 0/30).

### ⛔ `apljacob/travel-agent` no es `CC-BY`: es `CC-BY-NC-4.0`

`105-P3b` selló **0** filas cambiando a una familia no comercial al re-leerlas. **Midió 1**, y es la dirección
cara. `agents/top.md:7479` publicaba ese repo (18★) como **`CC-BY`** con huella `e21da67392f1` y **1.607 B**.
Los bytes abren con `Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)`.

🔑 **No fue falta de mirar: fue el ORDEN del lector.** `FAMILIAS` prueba `CC-BY` → `Creative Commons
Attribution` en la **posición 12 de 19**, y esa cadena es **PREFIJO** del título real. **Tercera familia de
defecto por prefijo en esta KB** (título como concesión en `retail`; id numérico en `104-D4`).
🔴 **La guardia estaba en la misma tabla:** un `CC-BY-4.0` de verdad mide **18.657 B** (`9ba9550ad484`,
re-medido dos veces esta pasada). **Nadie comparó 1.607 con 18.657.**
⛔ **Corregido DENTRO del artefacto** (obligación 126), párrafo antiguo **tachado y no borrado**. ⇒ `Patrón 153`.

### Lo publicado hoy: 6 filas de agente, y una familia de licencia nueva en el corpus

| pieza | licencia leída | ★ | push |
|---|---|---|---|
| [cotletdev/omio-api-mcp-server](https://github.com/cotletdev/omio-api-mcp-server) | ⛔ **Elastic License 2.0** · 3.860 B · `48255018b41f` | 5 | 2026-11-23 |
| [EBOLABOY/flight-scout-mcp](https://github.com/EBOLABOY/flight-scout-mcp) | ✅ MIT · 1.069 B · `9147bff1f046` | 3 | **2026-12-25** |
| [MissiaL/travel-search-ru-mcp](https://github.com/MissiaL/travel-search-ru-mcp) | ✅ MIT · 1.064 B · `66e175874a69` | 2 | 2026-11-29 |
| [alivnavc/Gen-AI-Travel-Agent](https://github.com/alivnavc/Gen-AI-Travel-Agent) | ✅ MIT · 1.072 B · `f4e9c3f25bf9` | 4 | 2025-09-01 |
| [Lahdhirim/GENAI-travel-agent-gradio](https://github.com/Lahdhirim/GENAI-travel-agent-gradio) | ✅ MIT · 1.072 B · `05925a746d2f` | 2 | 2026-03-10 |
| [arjunprabhulal/adk-python-mcp-client](https://github.com/arjunprabhulal/adk-python-mcp-client) | 🔴 SIN CONCESIÓN LEGIBLE (36 sondas) | **36** | 2025-06-01 |

🥇 **`Elastic License 2.0` es la PRIMERA de su familia en este corpus**, y la encontró el lector extendido que
la nominación 4 mandaba escribir: la API decía `NOASSERTION` y el lector heredado habría dicho `SIN FAMILIA
RECONOCIDA`. **Prohíbe ofrecer el software como servicio alojado** ⇒ **PoC e interno sí, SaaS a cliente no.**
**Y es justo el primer eslabón de inventario de RESERVA multimodal europeo que esta KB consigue nombrar.**

### 🔴 Y lo que no se publicó, que son 80 de 86

El eje de artefacto devolvió **86** repositorios nuevos que `pertenece()` aceptó. **Mediana 1,0★ · 63 de 86 con
0–1★ · 3 con ≥ 10★ · 28 con último push en 2022.** Tres *owners* (`jack0kk` 13, `ssrm9055` 9, `nickb4924` 7)
aportan **29**; los cinco mayores, **34 de 86 = 0,395** — fichas de SEO de agencias de desarrollo con README y
poco más. **Tres falsos positivos de dominio entre los 16 más estrellados, nombrados:**
`ManojKumarPatnaik/Major-project-list` (**272★**), `SwedbankAB/Swedbank` (20★) y `mhnramesh/mhngroups` (3★)
⇒ **3 de 16 = 0,1875**, comparable al 3 de 20 = 0,15 de la 104.
🔑 **`105-P4c` selló ≥ 11 y midió 86: un bar cumplido 7,8 veces que no midió nada —`104-D5` por tercera pasada
seguida, y esta vez en mi propio sobre.** **Lo que sí mide es la composición: 6 publicables de 86 = 0,070.**

## 2026-12-29 — pasada 104: 🥇🥇🥇 **las ocho consultas obligadas devuelven CERO y cuatro agujas de ARTEFACTO devuelven 45, el mismo día — lo agotado eran LAS AGUJAS, no el canal**

> **Serie de ruido #44** (`compose/pasada104_serie_ruido.py`). 🔴 **El id se DERIVA en código por la
> obligación 124 que la 103 estrenó:** `compose/pasada103_ruido_resultado.json` campo `serie` = **43** ⇒ **#44**.
> **No se deriva del campo `travel: 23` de `rotation.json`** (21 ids por debajo) **ni del máximo tipográfico**
> (que mezcla la numeración abandonada de la 76–77). **Cuarta pasada consecutiva en que la regla de flota, leída
> literal, daría mal aquí.**
> 🔴 **Y el chequeo de colisión del id dio FALSO POSITIVO** (`104-M2`): `#44` casa por subcadena en
> `agents/trending.md`, y al imprimir el contexto las dos coincidencias son **`#443`** y **`#440`** —ids de otra
> serie cuyo prefijo coincide. **La obligación 115 no dice que un id NUMÉRICO colisiona por prefijo.**
> **Lo resolvió MIRAR QUÉ ERA EL ACIERTO, no el booleano** — tercera vez el mismo día que esa es la salida.
> **Agujas:** `anti_cjk` (`total_count` 8, dominio 0 de 8 — control de acrónimo limpio) · `语料`
> (**3.248**, dominio **0 de 30**, mediana **4.084★** — el canal de corpus en chino es enorme y **no es de
> viaje**: `语料` sola devuelve PNL general) · `NeTEx` (**883**, **19 de 30 YA en esta KB**, mediana **35★**).

### 🥇 El contraste que define la pasada: 0 contra 45, mismo día, mismo entorno, misma API

| canal | repos nuevos de la industria | veredicto sellado |
|---|---|---|
| 4 consultas obligadas **REGIONALES** | **0** | `104-P5a` **ACIERTO** (21.ª pasada) |
| 4 consultas obligadas **GLOBALES** | **0** | `104-P5b` **ACIERTO** — 🔴 **4.ª consecutiva, canal AGOTADO** |
| 4 agujas con **eje de ARTEFACTO** | **45** | `104-P5c` **ACIERTO** (bar ≥ 1) |

🔑 **Las ocho obligadas se corrieron IGUAL; las cuatro de artefacto se AÑADIERON, no sustituyeron** —la
nominación 5 proponía sustituirlas y eso cambia una consulta obligada del prompt de flota, **así que se propone,
se declara y la decisión queda en el dueño.** 🥇 **Pero el dato ya no es ambiguo: `travel agent skill` sola
tiene `total_count` = 379 y `MCP server hotel booking`, 69. Veinte pasadas llamaron "agotado" a un canal que
tenía 379 repositorios detrás de una aguja que nadie había escrito.**
🔴 **Una de las cuatro, `GDS NDC open source client`, devolvió `total_count` = 0**: una aguja que no devuelve
nada **no es inventario ausente, es una aguja mal formada** (obligación 82).
🔴 **Y la tasa de falso positivo de dominio de la aguja productiva, declarada: 3 de 20** —escenas 3D, scraping
genérico y montaje de vídeo pasaron `pertenece()` y **no se publicaron.**

**Lo publicado en `agents/top.md` de esta fecha:** 14 filas, **11 MIT leídas del fichero**, 1 **CC-BY sobre
código de agente** (primera vez en esta KB) y 2 **sin concesión legible en 36 sondas**. **Estrato nuevo:
*agent skill* de viaje** —Claude Code, Codex, OpenClaw— del que esta KB tenía **cero** filas.

## 2026-12-29 — pasada 103: **el canal de búsqueda era MONOLINGÜE, no estaba agotado — 268 repos nuevos en chino, japonés y coreano frente a 0 de las ocho consultas obligadas**

> **Serie de ruido #43** (`compose/pasada103_serie_ruido.py`). 🔴 **El id se DERIVA en código y esta vez la
> regla de flota falló POR TERCERA VEZ, con un mecanismo nuevo:** `rotation.json` dice `travel: 23`; el máximo
> de cualquier `#NNN` en los `.md` es **#238**; y **el ancla de FORMA que dejó la 99 devuelve #241**, porque la
> numeración ABANDONADA de la 76–77 está publicada **exactamente en la misma forma** que la serie viva
> (`**Censo de ruido #239–#240.**`). ⇒ **obligación 124: una forma tipográfica no identifica una serie.** Lo
> único que las separa es la **continuidad con la pasada anterior**, leída del ARTEFACTO de la 102
> (`pasada102_ruido_resultado.json`, `serie` = 42) ⇒ **#43**, comprobado libre en todos los `.md`.
> **Agujas:** `pertenece` (acrónimo, 873 items, **0/30 de dominio**) · **`旅游`** (**8.863 items, 30/30 de
> dominio ⇒ `gh api` SÍ indexa CJK**, medido ANTES del barrido) · **`Gran Turismo`** (619 items, **30/30
> marcados de dominio por la lista DOMINIO sola** — la colisión de `102-D2`, cuantificada).

**Plano:** nominación 2 de la 102 — *el barrido en chino, japonés y coreano*. La 101 midió que el canal tiene
idioma; **esta pasada mide cuánto cuesta no hablarlo.**

### 🥇🥇🥇 El resultado, con las dos mitades juntas por primera vez

| canal | consultas | repos NUEVOS de la industria |
|---|---|---|
| **4 consultas obligadas REGIONALES** | `AI travel {NA/EMEA/APAC/LATAM} 2026 adoption regulation players` | **0** *(vigésima pasada)* |
| **4 consultas obligadas GLOBALES** | agentes / trending / plataforma / tendencias | **0** *(🔴 TERCERA consecutiva)* |
| **Barrido CJK, 9 agujas** | `旅游 酒店 机票 旅行代理 民宿 ホテル予約 航空券 여행 "호텔 예약"` | **288**, y **268 tras depurar colisiones** |

🔑 **Las ocho consultas obligadas devuelven CERO en las DOS mitades por segunda pasada consecutiva, y el mismo
día un barrido de API en otro idioma devuelve 268.** **Eso ya no se puede leer como "el inventario abierto de
travel está agotado": el canal obligado está agotado EN INGLÉS.**
🔴 **Y con `103-P3b` refutada por tercera vez se cumple la condición que el sello fijó de antemano: la mitad
GLOBAL del canal obligado se declara AGOTADA por acuerdo de tres mediciones independientes** (la 100 acertó con
1; la 101, la 102 y la 103 dieron 0). **No es varianza.**

### Los agentes que entran, y los que NO entran

**Entran 11 filas a `agents/top.md`**, todas con la concesión **leída del fichero**. Las tres que importan:
**`1sdv/TripStar`** (**2.669★**, 🔴 **GPL-2.0** leída de `main/LICENSE`, 18.092 B) — el agente de 文旅 más
grande del barrido **y el menos usable**; **`RollingGo-AI/rollinggo-hotel-skill-cn`** (169★, **MIT**) — 🥇 **un
skill que llega HASTA EL PAGO, con Alipay**, que es la pieza que esta KB venía nombrando en cada receta sin una
sola fila; y **`SWUSTcyt/langchain-travel-agent`** (41★, **MIT**) — **LangChain 1.x + Qwen + Amap MCP**, el
mismo esqueleto que las recetas occidentales con LLM y mapa regionales.

🔴 **NO entran 277 de los 288, y eso es deliberado.** De los 288 nuevos, **20 son colisión medida** (ver abajo)
y el resto son sistemas de gestión de clase, clones de OTA sin mantener y utilidades de un solo uso.
**Rellenar con una licencia verificada sigue siendo rellenar** (`retail` `89-P5`).

### 🔧 Las colisiones del canal CJK, y dos defectos míos que inflaban el resultado

**La colisión grande es `酒店` ⊂ `IPv4酒店电视直播源`:** *fuentes de IPTV de hotel*. **16 de 288**, y contiene el
**2.º repo más estrellado de todo el barrido** (`ssili126/tv`, **2.080★**). **La palabra sí es «hotel»** — son
repos que recopilan los canales de televisión que se encuentran en los hoteles. **Invisible para cualquier
lista de anti-dominio latina.** ⇒ `Patrón 145`.

- **`103-D3`** 🔴 **Mi test de dominio era CIRCULAR.** Busqué `旅游` y después clasifiqué «de dominio» porque el
  texto contenía `旅游`. **Por construcción acierta casi siempre: dio 296 de 350.** Familia exacta del
  *«valor con forma de slug como evidencia de slug»* de `retail` `89-D7`. **El dominio se decide con
  vocabulario DISTINTO del que se buscó.**
- **`103-D4`** 🔴 **Atribuí APAC por la ESCRITURA.** Conté como «atribuible a APAC por su artefacto» todo lo que
  llevara ideogramas ⇒ **286 de 288**. **Que un texto esté en chino no es una marca de región: es una marca de
  idioma.** Con la lectura estricta —**un SERVICIO de la región** en el artefacto (携程/Ctrip, 飞猪/Fliggy, 去哪儿,
  美团, 高德, 支付宝, 12306)— son **31 de 288**. 🔑 **Las dos cifras se publican: 286 es lo que el sello
  literalmente permitía y 31 es lo que un informe puede defender.**

### 📌 El piso de estrellas, sellado ANTES y por eso declarable

`102-D9` casi fabricó un veredicto aplicando un piso de 5★ **después** de ver el dato. Esta pasada **selló el
piso por escrito** (obligación 123): **`103-P2c` se puntúa SIN piso.** Con el piso declarado (★ ≥ 5), el reparto
de los 288 es **2 de ≥1.000★ · 6 de 200–999★ · 36 de 20–199★ · 50 de 5–19★ · 101 de 1–4★ · 93 de 0★**
(suma **288**, obligación 118). 🔑 **Y la comparación que ahora sí es limpia: el inglés destapó APAC a 113★, el
castellano destapó LATAM a 1★, y el chino destapa APAC a 2.669★.** **Las tres alturas son distintas y la del
idioma propio de la región es, con diferencia, la mayor.**

## 2026-12-29 — pasada 102: **el cero de LATAM se ROMPE con dos agentes atribuidos por su artefacto — y las 8 consultas obligadas devuelven CERO por segunda pasada en las dos mitades**

**Plano:** la nominación 2 de la 101 — *repetir el barrido de API en castellano y portugués*. **Se corrió, y
falsa el cero que 19 pasadas habían declarado como hueco.** Ver `intel/market.md` §LATAM para el desglose
regional completo y `repos/trending.md` §Pasada 102 para el plano de infraestructura.

### 🥇🥇🥇 Los dos agentes de LATAM que 19 pasadas no vieron

| repo | ★ | qué es | región, **por su artefacto** | concesión, **leída** |
|---|---|---|---|---|
| [`Sagitaurus3/JOYWASI-PER-TRAVEL`](https://github.com/Sagitaurus3/JOYWASI-PER-TRAVEL) | 1 | agencia de viajes con asesoría de destinos | **Perú** | ⛔ **SIN CONCESIÓN LEGIBLE EN 32 SONDAS** |
| [`danpiz/MilhasAlerta`](https://github.com/danpiz/MilhasAlerta) | 1 | monitor de pasajes aéreos y millas, alerta en Telegram | **Brasil** | ⛔ **SIN CONCESIÓN LEGIBLE EN 32 SONDAS** |

🔴 **No se escriben en `agents/top.md`, y la razón es la de siempre: 1★ no es una fila de tabla principal.** La
auditoría de la 101 midió que **8 de 10 filas «trending» históricas tenían 0–3★ y 5 de 10 estaban muertas**.
**Aquí se publican como lo que son: la prueba de que el canal alcanza la región, no como producto recomendable.**
🔑 **Y el sobre de esta pasada NO selló piso de estrellas: con un piso de 5★, `102-P1b` pasaría de ACIERTO a
REFUTADA. Se puntúa contra lo sellado y el piso se declara aparte.**

### 🆕 Serie de ruido `#42` — **octava medición de la ley del acrónimo, y la primera EN CASTELLANO**

**Serie de ruido `#42`** (rótulo `Serie de ruido`, línea viva **#10 … #41 (p101)**, uno por pasada). **El id se
deriva en código:** `rotation.json` dice `travel: 23`, el máximo **leído en los ficheros** es **#41**, se publica
desde **max(23, 41) + 1 = #42**. 🔴 **Decimocuarta pasada de flota en que el campo miente, y siempre POR DEBAJO.**

| aguja | forma | `total_count` | FUERTES | lectura |
|---|---|---|---|---|
| `valor_declarado` | nombre propio largo y compuesto | **17** | **0 de 17** | la ley se sostiene: el nombre compuesto no colisiona |
| `reservas` | palabra común corta, **castellana** | **37.184** | **26 de 30** | 🔴 **y las 26 son FALSOS POSITIVOS** |

🥇 **Las 26 «FUERTES» son reserva de AULAS, LABORATORIOS y SALAS DE REUNIÓN** (`ReservasAulas-v0…v4`,
`reservaEquipamentosLab`, `villalon/reservasalas`, un plugin de Moodle). 🔑 **En castellano `reserva` es la
palabra genérica de reservar CUALQUIER recurso; en inglés `booking` arrastra el sentido de viaje. La ley del
acrónimo no era del inglés: es de la palabra corta, y en castellano es PEOR.**
📌 **Por eso la sonda se corre ANTES de las ocho consultas** (obligación 114): **sin esta medición, los 26 del
barrido se habrían leído como inventario regional recién descubierto.**

### 🔴 Las ocho consultas obligadas: CERO en las dos mitades, segunda pasada consecutiva

| mitad | consultas | repos nuevos | racha |
|---|---|---|---|
| **REGIONAL** | 4 (North America · EMEA · APAC · LATAM) | **0** | **19.ª consecutiva** |
| **GLOBAL** | 4 (agentes · trending · plataformas · tendencias) | **0** | **2.ª consecutiva** |

**Los 8 candidatos que las consultas globales devolvieron** —`yealexchen/flyai`, `virajmishra1/wander-agent`,
`Trunks820/Yuntu`, `michaelpersonal/trip-optimizer`, `pydevcasts/travelai`,
`JourniOne-ai/JourniOne-Planning-Skills`, `mater1996/travel-planning`, `Danceiny/gotry`— **ya están los 8 en
este corpus**, comprobado con `grep -F` sobre los 8 ficheros **antes** de escribir una fila.
🔑 **El contraste es el hallazgo, y ya no admite la lectura cómoda:** las ocho consultas de lenguaje natural dan
**0** y un barrido de API de una línea da **56 de la industria**. **No es que no haya inventario: es que las
ocho consultas obligadas devuelven los mismos *roundups* cada pasada porque no tienen eje temporal.**

---

## 2026-12-29 — pasada 101: **las 8 consultas obligadas devuelven CERO repos nuevos por primera vez en las dos mitades** — y un barrido de API con `pushed:>` devuelve 7 que 18 pasadas no vieron

**Plano:** la nominación 1 de la 100 (escribir las celdas con su versión). **El plano se cayó solo** y lo que
queda es el canal: ver `agents/top.md` §Pasada 101 y `repos/foundations.md` §Pasada 101.

| medida | resultado | bar sellado | veredicto |
|---|---|---|---|
| `101-P3a` repos nuevos por las **4 regionales** | **0** | 0 | ✅ **ACIERTO** (18.ª consecutiva) |
| `101-P3b` repos nuevos por las **4 globales** | **0** | ≥ 1 | 🔴 **REFUTADA** |
| canal aparte (`gh api` + `pushed:>`), **no creditable** | **7 travel + 2 colisiones** | — | 🥇🥇 el hallazgo |

### 🆕 Agentes nuevos, con la concesión **leída del fichero** (no del badge, no del campo de la API)

| Agente | Repo | Licencia leída | Stars | Push | Región |
|---|---|---|---|---|---|
| MCP Flight Search | [`arjunprabhulal/mcp-flight-search`](https://github.com/arjunprabhulal/mcp-flight-search) | **MIT** `595edece46c6` | 45★ | 2026-11-19 | sin atribuir |
| Gondola MCP | [`gondola-ai/gondola-mcp`](https://github.com/gondola-ai/gondola-mcp) | **MIT** `20d02f81fe4d` | 13★ | 2026-11-24 | sin atribuir |
| SkyAccess MCP | [`sky-access/skyaccess-mcp`](https://github.com/sky-access/skyaccess-mcp) | **MIT** `20068ccc3f0b` | 8★ | **2026-12-28** | sin atribuir |
| Travel Agent (Amap) | [`yichunfu5-prog/travel-agent`](https://github.com/yichunfu5-prog/travel-agent) | ⛔ **SIN CONCESIÓN LEGIBLE EN 16 SONDAS** | **113★** | 2026-10-21 | **APAC** |
| Triply | [`0chu0/Triply-travel-planner`](https://github.com/0chu0/Triply-travel-planner) | ⛔ **SIN CONCESIÓN LEGIBLE EN 16 SONDAS** | 23★ | 2026-12-12 | **APAC** |
| NavigoAI (voz) | [`Ashwinikumar1/NavigoAI_Voice_Agent_ADk`](https://github.com/Ashwinikumar1/NavigoAI_Voice_Agent_ADk) | ⛔ **SIN CONCESIÓN LEGIBLE EN 16 SONDAS** | 21★ | 2026-12-05 | sin atribuir |
| SnappTrip MCP | [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) | ⛔ **PolyForm Noncommercial 1.0.0** `97432b428378` | 9★ | 2026-12-14 | **EMEA** (Irán) |

🔴 **Los tres ⛔ sin concesión son los tres con README asiático; los tres MIT no declaran origen.** ⚠️ Con
**n = 9** es una coincidencia ANOTADA, no una tasa.

### ⚠️ Las dos que NO son travel y no se escriben como si lo fueran

[`glslang/windbg-mcp`](https://github.com/glslang/windbg-mcp) (27★, **MIT** leído) es depuración de WinDbg y
[`GasYt/GasChronoDAG`](https://github.com/GasYt/GasChronoDAG) (22★, **Apache-2.0** leído) es un hipervisor.
Las dos entraron por ***«Time Travel Debugging»*** / ***«time-travel hypervisor»***.
🔑 **`travel` colisiona con `time travel`: no es una palabra suelta, es un oficio entero.**

### 🆕 Serie de ruido `#41` — **séptima medición de la ley del acrónimo, y esta vez la aguja corta se ensució con un SUBSTRING dentro de un nombre propio**

Id derivado **en código**: el campo de flota dice `travel: 23`, el máximo leído en los ficheros es **#40**,
se publica desde **max(23, 40) + 1 = #41**. 🔴 **Decimotercera pasada en que el campo miente, y las 13 POR
DEBAJO** (17 ids esta vez).

| aguja | forma | `total_count` | FUERTES en 30 | limpieza |
|---|---|---|---|---|
| `license-expression` | nombre propio largo y compuesto | 112 | **0** | ✅ **limpio** |
| `cell` | palabra común corta | 172.264 | **1** | 🔴 **sucio** |

🔑 **El único FUERTE es [`trailblazer/cells`](https://github.com/trailblazer/cells), «View components for Ruby and
Rails» — y entra porque `rail` ⊂ `t·RAIL·blazer`.** 🔴 **La regla de pertenencia por SUBCADENA sobre el slug
(`96-D5`) no distingue un modo de transporte de las sílabas centrales de un nombre propio inglés.** Séptima
medición consecutiva de la ley: **cuanto más corto el acrónimo, más sucio el canal** — y esta vez el ruido
enseñó *dónde* se ensucia.


## 2026-12-29 — pasada 100: **las 30 huellas reproducen 30 de 30 y `rstrip()` rompe 27** — el mecanismo es el salto de línea final, no una rareza del `riege`, y la refutación de la pasada depende de la UNIDAD de conteo

**Plano:** la nominación 1 de la 99 (re-comprobar las huellas con el método de la 98). **Denominador corregido
antes de sellar: 30 afirmaciones, no las 26 que la nominación hereda** — la 99 publicó 4 nuevas al contar las
suyas (`100-M2`).

| medida | resultado | bar sellado | veredicto |
|---|---|---|---|
| reproducen **sin** `rstrip()` | **30 de 30 = 100,0 %** | ≥ 27 | ✅ **ACIERTO** |
| `rstrip()` **cambia** la huella | **27 de 30 = 90,0 %** | ≥ 27 | ✅ **ACIERTO**, justo en el bar |
| de ésas, con **>1** blanco final | **6** | ≤ 5 | 🔴 **REFUTADA** |

🔑 **Distribución de blancos finales: `0 → 3` · `1 → 21` · `2 → 6`.** Veintiuno de treinta terminan en
exactamente un `\n`. **`rstrip()` no es un riesgo de borde: es el caso modal, y rompe el 90 %.** **La 98 no
tuvo suerte al denunciar una sola huella — sólo re-comprobó un fichero.**

🔴 **La refutación, y por qué se acepta:** las afirmaciones con >1 blanco son **6**; los **repositorios
distintos**, **4**. El sobre selló la unidad «afirmaciones», así que **REFUTADA**. ⇒ `Patrón 135`.
**Y el rasgo no era del `riege`:** los nuevos son `slasert/DarkPatternGuard` y
`stuartemiddleton/floraguard_crawler`.

**Agentes nuevos esta pasada: CERO por el canal regional (decimoséptima consecutiva).** El único repositorio
nuevo de las ocho consultas **no es un agente** y está en `verticals/solutions.md`.
⚠️ **`yealexchen/flyai`, vigesimoprimera aparición**, mismo *«MIT»* de README, **sigue sin concesión en el
árbol**. **Fila sin cambios.**

> **Serie de ruido #40** (`compose/pasada100_serie_ruido.py`). 🔴 **El id se DERIVA en código, no se lee del
> campo de flota:** `rotation.json` dice `travel: 23`, el máximo LEÍDO EN LOS FICHEROS por la forma de
> publicación del rótulo vivo es **#39**, y se publica desde **max(23, 39) + 1 = #40**. **Duodécima pasada de
> flota en que el campo miente, y siempre POR DEBAJO: va 16 ids por debajo.**
> **Agujas de esta pasada, continuando la LEY DEL ACRÓNIMO sobre el plano de la 100** (la lectura de la versión
> de la concesión): `scancode-toolkit` —nombre propio largo, y **la** herramienta canónica del plano— contra
> `version`, palabra común corta y literalmente lo que `100-P2` devuelve a 95 celdas.
> **Resultado: `scancode-toolkit` `total_count` = 33, **0 FUERTES**; `version` `total_count` = 941.487,
> **0 FUERTES**.** 🔑 **La ley NO queda discriminada esta pasada y se dice: las dos agujas dieron 0, así que
> el contraste largo/corto no se pudo medir.** 📌 **Un canal que da 0 por los dos extremos no confirma la ley —
> sólo confirma que ninguna de las dos agujas es un canal de inventario de travel.**

## 2026-12-29 — pasada 99: **la huella que la 98 declaró rota REPRODUCE — y el fallo era `rstrip()` de dos saltos de línea**: 26 de 26 huellas publicadas se re-comprueban al byte

> **Serie de ruido #39** (`compose/pasada99_serie_ruido.py`). 🔴 **El id se DERIVA en código, no se lee del
> campo de flota:** `rotation.json` dice `travel: 23`, el máximo **de la serie VIVA** leído en los ficheros es
> **#38** ⇒ se publica **#39**. **Undécima pasada de flota en que el campo va por debajo.**
> 🔑 **Y esta vez la regla de flota necesitó un refinamiento que cuesta declarar** (`99-D5`): aplicada
> literal —*«el máximo LEÍDO EN LOS FICHEROS»*— mi primera versión leyó **#238** y habría saltado la serie de
> #39 a **#239**. No por la numeración abandonada de la pasada 77, sino porque **leyó una FRASE QUE ADVIERTE
> sobre ella** (*«la serie de ruido salió #238 y es de una numeración ABANDONADA»*) **como si fuera el dato
> contra el que advierte.** Es `96-D10`/`95-D8`: **un chequeo de vocabulario no distingue cometer un error de
> denunciarlo.** Anclado ahora en la FORMA DE PUBLICACIÓN del rótulo vivo y acotado por *una por pasada*.

### 🥇🥇🥇 Lo que esta pasada retira de la KB: **`98-D7` era un defecto del RE-CHEQUEO, no del fichero**

La 98 publicó, como primera re-comprobación de una huella en la historia de esta KB, que
`agents/top.md:1947-1945` afirmaba **1.873 B / sha256 `a217930c3503`** para los dos ficheros de `riege` y que
«medido hoy» daban **1.871 B / `d4a5559ce0ab`**. Y declaró honestamente que *«no se puede decidir desde aquí si
el fichero cambió o si la medida anterior estaba mal»*.

**Medido hoy, por bytes, con la ruta y la rama que la propia fila publica:**

| qué | valor |
|---|---|
| `riege/one-record-converter` → `main/LICENSE.md` | **1.873 B · sha256 `a217930c3503`** ✅ **reproduce** |
| `riege/cargoxml-jaxb` → `main/LICENSE` | **1.873 B · sha256 `a217930c3503`** ✅ **reproduce** |
| el fichero termina en | `…S IN THE SOFTWARE.\n\n` (**dos saltos finales**) |
| `rstrip()` del contenido y vuelto a medir | **1.871 B · sha256 `d4a5559ce0ab`** ⇐ **la cifra exacta de la 98** |

🔑 **El mecanismo queda identificado al byte: el re-chequeo de la 98 recortó los blancos finales antes de
calcular el hash.** El fichero no ha cambiado, la huella publicada era y es correcta, y **la medida que falló
fue la que denunciaba el fallo.** 🔴 **La 98 planteó el dilema como {cambió el fichero} vs {estaba mal la medida
vieja} y la respuesta es una TERCERA opción que ninguna de las dos ramas nombraba: estaba mal la medida NUEVA.**
⇒ `Patrón 131`. **Una huella se calcula sobre LOS BYTES TAL COMO SE SIRVEN; cualquier normalización previa
—`strip`, modo texto, conversión de saltos— destruye la única propiedad por la que existe un hash.**

**Y el resultado completo de la nominación 2 de la 98:** de las **26** afirmaciones de huella auditadas
(19 por enlace `github.com/…`, 7 por slug en prosa), **reproducen las 26 = 100,0 %**, bytes Y hash.
`n_min` sellado antes de tocar la red: **18**. **No falló ninguna.**

| repositorio | ruta real | bytes | sha256-12 |
|---|---|---|---|
| [riege/one-record-converter](https://github.com/riege/one-record-converter) | `main/LICENSE.md` | 1.873 | `a217930c3503` |
| [IATA-Cargo/ONE-Record](https://github.com/IATA-Cargo/ONE-Record) | `master/LICENSE` | 1.067 | `ab47bc573d9e` |
| [eurocontrol/pybada](https://github.com/eurocontrol/pybada) | `main/LICENCE.txt` | 13.826 | `469bc06528d4` |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | `main/license.txt` | 11.358 | `cfc7749b96f6` |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | `master/LICENSE.md` | 4.445 | `d2f621f59aa4` |
| [russellporter/openskimap.org](https://github.com/russellporter/openskimap.org) | `master/LICENSE` | 11.357 | `c71d239df917` |

📌 **Las 20 restantes están en `compose/pasada99_huellas_resultado.json`, con ruta, rama e intentos.**

### 🔴 `99-P1c` quedó INPUNTUABLE, y la condición estaba declarada ANTES

Sellé que las afirmaciones **sin ruta publicada** reproducirían MENOS que las que sí la traen, **y declaré en
el sobre que podía quedar impuntuable si el barrido de grafías resolvía la ruta en todas.** Medido:
**17/17 con ruta y 9/9 sin ruta, 100 % las dos.** 🔑 **La condición de impuntuabilidad se escribió antes y se
cumplió tal cual; es la primera vez que esta KB declara una y acierta en declararla.**
**Coste real del barrido:** `ramonvanschaik/ssim` e `IATA-Cargo/one-record-server-java` necesitaron **21
intentos** cada uno y `Kamra-PMS/kamra-pms` **9** — las demás, 1 o 2.

### ⚠️ `yealexchen/flyai`, vigésima medición

La consulta global volvió a devolver que `flyai` *«is fully open source under the MIT license»*. **Sigue sin
fichero de concesión: ni una de las 38 sondas (19 grafías × 2 ramas) resuelve.** 🔴 **Sexto locus, sexta pasada,
misma respuesta: el README no es vinculante y el agregador no lo comprueba.**

## 2026-12-29 — pasada 98: **el normalizador que arregla el recuento ajeno no sabía leer SEIS familias que estas mismas tablas publican** — 13 «múltiples» caen a 5, y 8 de las 13 eran una licencia escrita dos veces

> **Serie de ruido #38** (`compose/pasada98_serie_ruido.py`). 🔴 **El id se DERIVA en código, no se lee del
> campo de flota:** `rotation.json` decía `travel: 23` y el máximo local LEÍDO EN LOS FICHEROS era **#37**. Se
> publica desde `max(23, 37) + 1`. **Undécima pasada consecutiva de flota en que el campo miente** (gaming 322
> abajo · enterprise 30 arriba · media 568 abajo · retail 281 abajo · travel 14 abajo).

### 🆕 Serie de ruido #38 — **0 FUERTE en las dos agujas, y el cero DICE algo sobre la obligación 114, no sobre el canal**

Agujas selladas sobre el plano de esta pasada: `spdx-tools` (nombre propio largo) contra `spdx` (acrónimo
corto), continuando la **ley del acrónimo** que la 97 vio invertirse por primera vez en seis mediciones.

| aguja | `total_count` | página | FUERTE | DÉBIL |
|---|---|---|---|---|
| `spdx-tools` (largo) | 129 | 30 | **0** | **0** |
| `spdx` (corto) | 1.817 | 30 | **0** | **0** |

🔴 **Cero en las dos, así que la ley del acrónimo NO ES MEDIBLE esta pasada: no hay nada que ordenar.**
⇒ **`98-P4` REFUTADA** (el falsador era «0 fuertes»). Se publica el cero.

🔑 **Y el cero tiene una causa estructural que vale más que el resultado: la obligación 114 manda sacar la aguja
del plano de la pasada, y el plano de ESTA pasada no es de viaje — es de LICENCIAS.** Un filtro de dominio
travel sobre consultas SPDX devuelve cero **por construcción**, y habría devuelto cero con cualquier aguja.
⇒ **La obligación 114 asume tácitamente que el plano de la pasada es un plano de INDUSTRIA.** Cuando el plano es
transversal (licencias, tipos, instrumentos), la sonda de ruido mide el filtro, no el canal. **Se declara como
límite de la obligación, no como fallo de la sonda.** ⇒ `Patrón 129`.

### ✅ `Patrón 126` en código, y la fixtura que lo prueba

El autotest incluye el caso que refutó a la 96: `pertenece("transitive-bullshit/create-react-library")` devuelve
**`NO`**, porque `transit` cae en la mitad **`owner`**, que se evalúa **por palabra**. 🥇 **Y la fixtura que más
enseñó fue la que escribí mal:** puse `public-transport/transitous` esperando `DÉBIL` y el código devolvió
`FUERTE` **con razón** — `transitous` contiene `transit` en la mitad **`repo`**, que es justo donde la subcadena
es correcta. **La fixtura estaba mal, no el código** (`98-D1`). Se conservó como caso de PRECEDENCIA.

### 🔴 Y las ocho consultas obligadas: CERO repositorios nuevos, **por segunda vez consecutiva en las dos mitades**

| canal | veredicto | detalle |
|---|---|---|
| **4 consultas REGIONALES** | 🔴 **SATURADAS, decimoquinta pasada consecutiva** | Skift · Phocuswright · Deloitte · Expedia · Marriott Bonvoy · MarketsandMarkets · PhocusWire. **Prensa, no código.** ⇒ `98-P3(a)` **ACIERTO** |
| **4 consultas GLOBALES** | 🔴 **CERO, segunda vez** | ⇒ `98-P3(b)` **REFUTADA** |

Los dos candidatos que parecían nuevos **ya estaban publicados en esta KB**, y se comprobó con `grep` sobre los
8 ficheros **antes** de escribir una fila:

| candidato devuelto hoy | API | estado real en esta KB |
|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) — *«Open Travel AI Platform»* | 50★, Apache-2.0 | 🔴 **39 coincidencias en el corpus**: ya publicado |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) — *«AI travel planning engine»* | 54★, MIT | 🔴 **32 coincidencias en el corpus**: ya publicado |

Y el resto de lo devuelto fue **framework general, no viaje** (OpenHands, Browser-Use, MetaGPT, AutoGPT), **o
estaba fuera de GitHub** (ICARO en SourceForge bajo GPLv2, `travelcrm` en PyPI, Travilo en SourceForge), **o ya
medido como inexistente** (`pydevcasts/travelai`, que esta KB midió así en la pasada 87 y el agregador sigue
sirviendo, **once pasadas después**).

🔑 **La lección de la 97 se confirma en vez de refinarse: un canal saturado no deja de responder, empieza a
devolverte tu propio trabajo.** Esta pasada añade el método que lo hace barato: **`grep` del slug sobre los 8
ficheros ANTES de escribir la fila.** Sin ese paso, `otaip` y `Yuntu` se publican hoy como hallazgos.

## 2026-12-29 — pasada 97: **el `break` del lector de mapas** — el instrumento escrito para demostrar «no pares en la primera ruta» paraba en la primera ruta, y por eso una especificación de 933★ llevaba publicada como «ilegible»

> **Serie de ruido #37** (`compose/pasada97_serie_ruido.py`). 🔴 **El id se DERIVA en código, no se lee del
> campo de flota:** `rotation.json` decía `travel: 23` y el máximo local LEÍDO EN LOS FICHEROS era **#36**
> (`agents/trending.md:77`). Se publica desde `max(23, 36) + 1`. **Décima pasada consecutiva de flota en que el
> campo miente** (gaming 322 abajo · enterprise 30 arriba · media 568 abajo · retail 281 abajo · travel 13
> abajo).

### 🆕 Serie de ruido #37 — **la ley del acrónimo se INVIRTIÓ por primera vez en seis mediciones, y el único «acierto» es un falso positivo DENTRO DEL SLUG**

Agujas selladas: `reuse-tool` (nombre propio largo) contra `reuse` (palabra común corta), elegidas sobre el
plano de esta pasada. La ley que esta KB lleva cinco mediciones sosteniendo —*cuanto más largo el acrónimo,
más limpio el canal*— predice que la primera gane.

| aguja | `total_count` | página | FUERTE | precisión de página |
|---|---|---|---|---|
| `reuse-tool` (largo) | 5.357 | 30 | **0** | **0,0 %** |
| `reuse` (corto) | 135.688 | 30 | 1 | 3,3 % |

🔴 **La aguja larga quedó POR DEBAJO de la corta: primera inversión de la ley en seis mediciones.**
🥇 **Y el único FUERTE de las dos páginas es un falso positivo:**
[transitive-bullshit/create-react-library](https://github.com/transitive-bullshit/create-react-library)
(4.742★), que entró porque **`transit` está dentro de `transitive`**.

🔑 **Esto es `96-D5` reproducido EN EL CANAL QUE LA 96 DECLARÓ SEGURO.** La regla que la 96 cerró es **«SLUG
por SUBCADENA · DESCRIPCIÓN por PALABRA»**, y la compró de un solo caso (`tilltnet/mobilityfeed`, que sólo la
subcadena recupera). **Un slug de GitHub lleva el handle del dueño, y un handle es prosa igual que una
descripción.** `transitive-bullshit` es una palabra inglesa. ⇒ `Patrón 126`.
⇒ **`97-P6` REFUTADA: 0 repositorios nuevos.** Se publica el cero, no se maquilla.

### 🔴 Y las ocho consultas obligadas: CERO repositorios nuevos, por primera vez en las DOS mitades

| canal | veredicto | detalle |
|---|---|---|
| **4 consultas REGIONALES** | 🔴 **SATURADAS, decimocuarta pasada consecutiva** | Skift, Phocuswire, Deloitte, Expedia, Marriott Bonvoy, MarketsandMarkets. **Prensa, no código.** ⇒ `97-P4` **ACIERTO** |
| **4 consultas GLOBALES** | 🔴 **CERO, y es la PRIMERA VEZ** | ⇒ `97-P5` **REFUTADA** |

Los cinco candidatos que las consultas globales devolvieron **ya estaban todos en el corpus, con el cuerpo de
su licencia leído en pasadas anteriores**:

| candidato devuelto hoy | estado en esta KB |
|---|---|
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | 36★, ya publicado en **7 ficheros**: *«sin licencia ⇒ NO IMPORTAR»* ⇒ 🔧 **FALSO: MIT en `master/package.json` 1116 B** (🔧 corregido pasada 118) |
| [virajmishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | 11★, ya publicado: **MIT**, cuerpo 1.032 B, huella `69539425723b` |
| [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | 7★, ya publicado: **MIT** |
| [mater1996/travel-planning](https://github.com/mater1996/travel-planning) | ya publicado: **PolyForm-Noncommercial-1.0.0** (reclasificado en la 96) |
| `pydevcasts/travelai` | 🔴 **NO EXISTE O ES PRIVADO** — y esta KB ya lo midió así **en la pasada 87**. El agregador lo sigue sirviendo como proyecto vivo **diez pasadas después** |

🔑 **El hallazgo no es que las consultas fallaran: es que devolvieron EXACTAMENTE el inventario que esta KB ya
tenía medido mejor que la fuente.** Un canal saturado no deja de responder — **empieza a devolverte tu propio
trabajo**, y sin un corpus contra el que contrastar se publicaría como novedad. **El cero se mide desde el
corpus, y por eso se puede afirmar.**

## 2026-12-29 — pasada 96: **el campo que la 95 dio por «el permiso dentro del feed» es LA PLANTILLA CSV DE UN SOLO PROVEEDOR, y está VACÍA** — 17 de 17 publicados por `Trillium Solutions`, 16 de 17 sin valor

> **Lo que cambia esta semana no es que haya más agentes: es que la afirmación central de la
> pasada anterior no sobrevive a leer los valores.** La 95 midió *«`feed_license` 6 de 17»* y
> tituló *«el permiso SÍ viaja dentro del feed»*. Esta pasada rehízo la medida sobre **77 feeds
> abiertos con `feed_info.txt` (`E5`), estratificados por región desde el principio**, y leyó
> **el contenido** del campo, no su presencia.

### 🥇🥇🥇 El titular: la columna viaja, el permiso NO

| qué | cifra | denominador |
|---|---|---|
| feeds con la **columna** `feed_license` | **17** | `E5 = 77` → **22,08 %** |
| de esos 17, con el campo **VACÍO** | **16** | `17` → **94,12 %** |
| de esos 17, con un **valor** real | **1** | y el valor es la cadena literal **`none`** |
| ⇒ feeds con una **concesión efectiva** en `feed_license` | **0** | **`E5 = 77`** |
| `licenses.txt` (el fichero de la NORMA) | **0** | `E4 = 109` |
| `attributions.txt` (el otro fichero de la norma) | **1** | `E4 = 109` → **0,92 %** |

🔑 **`G95-5` era la nominación correcta y su respuesta deroga el titular que la nominó.** Un
campo presente con el valor en blanco no es una declaración de permiso: es una cabecera.

### 🥇🥇🥇 Y el mecanismo no es regional, es **UN PROVEEDOR**

Medido con `compose/pasada96_quien_publica.py` sobre **los 77 de `E5`** —no sólo sobre los 17,
porque condicionar sobre el resultado sería circular:

- **17 de 17 (100,00 %)** de los feeds que traen la columna los publica
  **`Trillium Solutions, Inc.`**, una consultora estadounidense de datos de transporte que
  publica feeds **por cuenta de** agencias pequeñas.
- Al otro lado, **43 publicadores distintos** y **cero** columnas.
- El falsador de la hipótesis era *«≥ 8 publicadores distintos ⇒ la plantilla no lo explica»*.
  Salió **1**.
- ⚠️ **Y el matiz que la hace honesta: `Trillium` aparece en LOS DOS LADOS** (17 con columna,
  **2 sin ella**). **La plantilla no es determinista ni para su propio autor.**

🔴 **Consecuencia directa para esta KB: el corte regional de este plano mide la cartera de
clientes de una consultora, no una región.** El único `feed_license` de APAC es un feed
neozelandés **publicado por la misma empresa de Oregón** que los 16 estadounidenses. El
mecanismo que el sobre de esta pasada nombró para `96-P2(b)` —*«las convenciones se propagan
por vecindad institucional… la tasa tiene que agruparse por región»*— **queda refutado en su
mecanismo aunque la mitad (a) acertara su clase.**

### Agentes nuevos con concesión LEÍDA AL CUERPO — las cuatro consultas GLOBALES

| agente | repo | concesión (leída, no la insignia) | ★ | qué hace |
|---|---|---|---|---|
| Wander agent | [virajmishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT**, fichero `main:LICENSE`, 1.069 B | 4 | Servidor MCP de viaje; se anuncia con 66 herramientas y sin claves de API |
| Context-engineering travel planner | [carlyrichmond/context-engineering-ai-agent](https://github.com/carlyrichmond/context-engineering-ai-agent) | **Apache-2.0**, fichero `main:LICENSE`, 11.357 B | — | Agente planificador de viaje de ejemplo sobre el Vercel AI SDK |
| ai_travel_agent | [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT**, fichero `main:LICENSE`, 1.070 B | — | Agente de planificación de viaje |
| travel-planning | [mater1996/travel-planning](https://github.com/mater1996/travel-planning) | 🔴 **PolyForm Noncommercial 1.0.0**, fichero `main:LICENSE`, 4.626 B | — | Planificación de viaje. **NO es open source: prohíbe el uso comercial** |

🔴 **`mater1996/travel-planning` es el aviso de la semana para un estudio.** El lector de la 95
lo devolvía `None` («ilegible») y el de ésta lo nombra: **PolyForm Noncommercial** es una
licencia **publicada y con nombre** que *parece* abierta y **no permite un engagement de
pago**. Archivarla como «sin licencia» o como «propietaria genérica» pierde la única
información que importa: **cuál es, y qué prohíbe exactamente**.

### La sonda del nombre propio vuelve a producir donde las ocho consultas no llegan

**Serie de ruido #36** (`compose/pasada96_serie_ruido.py`). 🔴 **El id se DERIVA en código, no
se copia:** el campo `travel` de `rotation.json` dice **23** y el máximo del rótulo vivo leído en
los ocho ficheros es **35** — **doce por debajo**. Se publica desde `max(23, 35) + 1 = #36`.
**Leer el campo solo habría re-emitido doce ids ya usados**, que es la trampa que esta flota ha
pisado en `gaming` (322 por debajo), `enterprise` (30 por encima), `media` (568 por debajo) y
`retail` (281 por debajo). **El campo se corrige a 36 al cerrar la pasada.**

- **`96-P6` ACIERTO con un solo repositorio**, y es honesto decir que con uno:
  [tilltnet/mobilityfeed](https://github.com/tilltnet/mobilityfeed) — **MIT**, declarada en
  **`DESCRIPTION`** (paquete de R), **0★**, `pushed_at` 2025-06-25. Un *wrapper* de la API del
  censo mundial. **Ninguna de las ocho consultas obligadas lo devolvió.**
- 🔴 **Y no tiene fichero de licencia**: las 22 grafías × 2 ramas dan nada. **Lo resuelve el
  locus del manifiesto**, que es el hallazgo de método de esta pasada (ver `96-D4`).

### 🔴 Lo que NO apareció, con su denominador

- **Las CUATRO consultas REGIONALES: 0 repositorios nuevos. Decimotercera pasada consecutiva.**
  Devuelven prensa de industria (Skift, Phocuswire, Deloitte, Expedia, Marriott Bonvoy), no
  código. **Esto ya no es un hueco: es una propiedad medida del canal.**
- `pydevcasts/travelai`, que una fuente agregadora listaba como repositorio activo:
  **NO EXISTE O ES PRIVADO** (`git ls-remote` no resuelve). Obligación 82.
- 🔴 **`search/repositories` NO PUEDE BUSCAR UN NOMBRE DE FICHERO.** Las consultas
  `"feed_info.txt"`, `"attributions.txt"` y `"licenses.txt" gtfs` dieron **`total_count` 0**
  las tres. El índice de repositorios cubre nombre, descripción, temas y README —**no el
  contenido del árbol**—, y `search/code` está acotado a los repositorios de la sesión.
  **Un cero de este canal NO es evidencia de ausencia en el mundo.**
- `yealexchen/flyai` (`G95-8`) sigue **sin concesión localizable**: 22 grafías × 2 ramas **y
  ahora también 9 manifiestos**, todos negativos. **Una fuente web lo afirma MIT y no hay
  fichero que lo respalde.** Se mantiene como afirmación de tercero.

## 2026-12-28 — pasada 95: **la sonda del nombre propio produce por TERCERA vez consecutiva**, y la consulta de industria devuelve 5 agentes reales — el mejor saldo de las ocho consultas en once pasadas

**Plano: ¿cuántos feeds del mundo publican REALMENTE `licenses.txt`?** Nominado por la 94 (`G94-6`).
**Sellado antes de la primera búsqueda, de la primera llamada a la API y del clon de los artefactos medidos**
(`compose/predictions_pasada95.md`, commit propio `01f0896`).

### 🥇 Lo que SÍ devolvieron las ocho consultas obligadas, por primera vez en once pasadas

**Las cuatro consultas REGIONALES siguen a cero por DUODÉCIMA pasada consecutiva** en cuanto a repositorios
nuevos — devuelven prensa de industria, no código. **Pero las GLOBALES rompen la racha:** cinco agentes reales,
con la concesión **leída al cuerpo** en 18 grafías × 2 ramas.

| Agente | Licencia (LEÍDA) | Stars | Último push | Canal que lo encontró |
|---|---|---:|---|---|
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (1.070 B) | **1.320** | 2026-11-30 | `github trending travel AI 2026` |
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** (11.357 B) | 50 | **2026-12-28** | `top open source AI agents travel 2026 github MIT` → 🔴 **el slug que daba la búsqueda NO EXISTE; el real salió de `search/repositories`** |
| [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | **MIT** (1.072 B) | 120 | 2026-12-24 | `github trending travel AI 2026` |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B) | 54 | 2026-11-23 | `github trending travel AI 2026` |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | **MIT** — 🔴 **en `package.json`, no en fichero de concesión** | 36 | 2026-04-02 | `github trending travel AI 2026` |

🔴 **Y una fila que la búsqueda afirma y el repositorio no respalda:** [yealexchen/flyai](https://github.com/yealexchen/flyai)
—*«fully open source under the MIT license»* según la web— **existe** pero **no declara concesión en 18 grafías
× 2 ramas** (rama real `main` **confirmada con `ls-remote --symref`**, no supuesta) y **no resuelve en
`search/repositories`**. **Se registra como `G95-8` y no se publica como MIT.**
📌 **`pydevcasts/travelai`, que la 94 ya marcó como no resoluble, sigue sin resolver.** **Un «awesome» es un
CACHÉ, no un censo: devuelve lo que un día existió.**

### Serie de ruido #35 — **la COMPOSICIÓN bate a la longitud del acrónimo, y bate en las DOS direcciones**

**Id emitido `#35`**, desde **`max(campo rotation.json = 23, máximo local LEÍDO EN LOS FICHEROS = 34) + 1`**.
🔴 **El campo seguía diciendo `23`: ONCE por debajo del máximo real.** **`travel` pisó esta trampa en la 94, la
declaró, y el campo NO se corrigió** — se corrige al cerrar esta pasada. **Sexta industria-pasada que lo mide.**

| consulta | `total_count` (contexto) | **precisión de página** (10 primeras por estrellas) |
|---|---:|---:|
| `feed` (palabra inglesa común) | 402.765 | 🔴 **0 de 10** |
| **`gtfs feed`** (compuesto) | 992 | ✅ **10 de 10** |
| `gtfs` (acrónimo solo, medido en `#29`) | 7.843 | **5 de 10** *(suelo, ver `95-D6`)* |

🔑 **`feed` solo no devuelve UN SOLO repositorio de transporte en su cabeza por estrellas:** Huginn (50.939★),
Glance (38.832★), el algoritmo del *For You* de X (35.019★), Repomix, daily.dev, FreshRSS, Nuitka, Miniflux,
RSS-Bridge, Winds. **Lectores de RSS y *timelines* sociales, ni uno de transporte.**
🥇 **La ley de esta KB («la longitud del acrónimo predice su limpieza», medida cinco veces) NO explica este
caso: `gtfs` tiene 4 letras igual que `feed` y da 5 de 10, mientras `gtfs feed` da 10 de 10.** ⇒ **Lo que
limpia una consulta no es la longitud del token: es la COMPOSICIÓN — y compone mejor que el acrónimo solo.**
**Las dos mitades selladas aciertan por separado** (`≤ 2 de 10` y `≥ 7 de 10`), que es como se sellaron tras el
`85-P5`.
🔴 **`95-D6`, declarado: `pertenece()` tiene FALSOS NEGATIVOS.** `motis-project/motis` (*«multimodal routing,
geocoding, and map tiles»*) y `hove-io/navitia` (*«build cool stuff with locomotion»*) **son transporte y
salieron ❌** porque su descripción no lleva ninguna de las 38 agujas. ⇒ **El `5 de 10` de `gtfs` es un SUELO,
no una medida.** **No altera ninguna de las dos mitades selladas** (0 de 10 y 10 de 10 no dependen de esas
dos filas), **y se dice en vez de dejar la cifra limpia.**

---

## 2026-12-28 — pasada 94: **el nombre propio bate a la consulta de industria por SEGUNDA vez** — 11 slugs nuevos contra 0, y una de las tres filas que devolvieron las ocho consultas apunta a un repositorio MUERTO

**Plano: ¿cuántas de las 211 licencias propietarias permiten un producto cerrado?** Nominado por la 93 (§714).
**Sellado antes de la primera búsqueda, de la primera llamada a la API y del clon de los artefactos medidos**
(`6e2cf4c`, en su propio commit). **Obligación 114 estrenada y declarada: la sonda `#34` se corrió ANTES que
las ocho consultas, y el orden estaba sellado en el sobre.**

**El contraste de canales, segunda medición consecutiva:**

| canal | repositorios nuevos | con concesión LEÍDA AL CUERPO | veredicto |
|---|---:|---:|---|
| las **8 consultas obligadas** (4 globales + 4 regionales) | **0** | — | 🔴 **undécima pasada de saturación** |
| la **sonda de ruido `#34`** sobre nombres propios del plano | **11** | **6** | ✅ **el canal que produce** |

**Agentes y skills que devolvieron las ocho consultas, con chequeo 6 corrido antes de escribir «nuevo»:**

| slug | menciones previas | existencia | veredicto |
|---|---:|---|---|
| `yealexchen/flyai` | **80** | ✅ VIVO | ya estaba (pasada 93) |
| `virajmishra1/wander-agent` | **22** | — | ya estaba |
| `pydevcasts/travelai` | **8** | 🔴 **NO EXISTE O ES PRIVADO** | **un agregador sirvió un repositorio muerto** |

🔑 **Cero filas nuevas de agente, y es una medida: las tres que llegaron ya estaban y una ni existe.**
📌 **`pydevcasts/travelai` venía de `awesome.ecosyste.ms`. Un «awesome» es un CACHÉ, no un censo.**
🥇🥇🥇 **Y el hallazgo que reubica a los agentes de este vertical: `licenses.txt` ES PARTE DE LA
ESPECIFICACIÓN GTFS**, con `license_spdx_id` (tipo **`SPDX ID`**, de primera clase en la norma) **XOR**
`custom_license_url`, más `licensed_table_name` para granularidad por tabla. ⇒ **La pregunta de diligencia de
un agente cambia de «¿qué dice el catálogo?» a «¿trae el feed su propio `licenses.txt`?».**

## 2026-12-28 — pasada 93: **el cero no era una pregunta sin hacer, era una RESPUESTA PROHIBIDA** — el esquema del catálogo mundial RECHAZA un identificador SPDX desde su primer commit, y las ocho consultas obligadas devuelven **1 repositorio nuevo** mientras la sonda de ruido devuelve **SEIS**

**Plano: ¿fallo de DISEÑO o fallo de RELLENO? el esquema decide qué se arregla con un PR.** Nominado por la
92 (§706). **Sellado antes de la primera búsqueda, de la primera llamada a la API y del clon de los dos
artefactos medidos** (`compose/predictions_pasada93.md`, `72ab36d`).

🔴 **LAS OCHO CONSULTAS, Y EL RESULTADO QUE IMPORTA NO ES EL RECUENTO.** Las cuatro **REGIONALES**: **cero
repositorios por DÉCIMA pasada consecutiva** (devolvieron prensa sectorial y encuestas, ningún repositorio).
Las cuatro **GLOBALES**: **un (1) repositorio verificable que no estaba en esta KB** — y por eso **`93-P8`
queda REFUTADA**, estrictamente, por un solo hallazgo.

| repo | qué devolvió la consulta | concesión LEÍDA AL CUERPO | ★ | veredicto para el estudio |
|---|---|---|---:|---|
| [dinesh2432/AI_Powered_Tourism_Website](https://github.com/dinesh2432/AI_Powered_Tourism_Website) | app de itinerarios personalizados (React + Node, 107 ficheros, 38 commits) | 🔴 **SIN CONCESIÓN en 17 sondas** (13 grafías de raíz —`LICENCE` británica y `COPYING` incluidas— más los 4 canales restantes de la obligación 101); `package.json` **no declara** `license`; **el índice también dice `null`**; y por **obligación 109** se fechó el canal: **0 commits han tocado jamás un fichero de concesión** | 54 | 🔴 **NO SE PUBLICA COMO CIMIENTO.** Existe, está verificado y es **inutilizable**: sin concesión no hay nada que componer. **Se escribe aquí para que `93-P8` se pueda puntuar, no porque sirva** |

🔑 **Y LA LECCIÓN DE MÉTODO DE LA PASADA, QUE VALE MÁS QUE LAS OCHO CONSULTAS JUNTAS (`93-D4`): la SONDA DE
RUIDO #33 —que existe para medir colisiones de token, no para descubrir nada— sacó a la luz SEIS
repositorios vivos, en plano y AUSENTES de esta KB.** Las ocho consultas obligadas sacaron uno, y
inutilizable. 📌 **El canal que produce no es «industria + año»: es EL NOMBRE ACUÑADO DE UN ARTEFACTO QUE YA
TENEMOS.** `transitous` da **10 de 10** resultados en plano; `transit`, **0 de 10**.

### La capa agentic que las consultas obligadas nunca vieron: tres servidores MCP de transporte público

| agente / servidor MCP | repo | concesión LEÍDA AL CUERPO | ★ | último push | estado en esta KB |
|---|---|---|---:|---|---|
| **transitous CLI + MCP** | [udondan/transitous](https://github.com/udondan/transitous) | **Apache-2.0** (`LICENSE` 11.357 B, alta 2026-11-27) — **clase SOFTWARE**; el índice coincide | 1 | **2026-12-28** | 🥇 **NUEVO.** CLI y servidor MCP no oficial para conexiones, salidas y rutas. **100 commits en 31 días y push HOY** |
| **transitous-mcp (Movm)** | [Movm/transitous-mcp](https://github.com/Movm/transitous-mcp) | **MIT** (`LICENSE` 1.072 B, alta 2026-07-16) — **clase SOFTWARE**; el índice coincide | 0 | 2026-12-25 | 🥇 **NUEVO.** Servidor MCP **autoalojable** de viajes y búsqueda de estaciones |
| **transitous-mcp (Dthen)** | [Dthen/transitous-mcp](https://github.com/Dthen/transitous-mcp) | **0BSD** (`LICENSE` 633 B, alta 2026-07-23) — **clase SOFTWARE, SIN CLÁUSULA DE ATRIBUCIÓN**: el cuerpo concede *«permission to use, copy, modify, and/or distribute … with or without fee is hereby granted»* y **omite el proviso de ISC**, que es exactamente 0BSD | 1 | 2026-11-25 | 🥇 **NUEVO — y acusa un defecto PROPIO: ver `93-D1`** |
| **plugin-transitous** | [contextsprite/plugin-transitous](https://github.com/contextsprite/plugin-transitous) | 🔴 **SIN CONCESIÓN en 24 sondas** (los 5 canales); **el índice también dice `null`**; 1 solo commit | 0 | 2026-12-07 | ⚠️ **NUEVO y NO COMPONIBLE**: un plugin de rutas sin concesión es un plugin que no se puede enviar a un cliente |

🔴 **`93-D1`, Y ES UN DEFECTO DE ESTA KB, NO DEL REPOSITORIO: la tabla de familias que esta pasada heredó al
byte de la 90 NO TIENE 0BSD**, y devolvió `DESCONOCIDA` sobre una concesión **válida, vigente y más
permisiva que MIT**. 🔑 **Y la inversión duele: el índice de GitHub —que esta KB lleva pasadas documentando
como *afirmación de tercero* equivocada en dirección permisiva— acertó aquí, y la tabla propia falló.**
⇒ **18 familias en la tabla y la decimonovena estaba en el primer cuerpo nuevo que se abrió.**

⚠️ **Canal 2 de la obligación 101 (`REUSE.toml`) sondeado en los seis: NINGUNO lo usa. Se sondeó y dio cero,
y se dice en vez de omitirse.** **Canales 3 y 4 (`.reuse/dep5`, `LICENSES/<SPDX>.txt`): cero en los seis.**

### 🔑 La pregunta de diligencia (obligación 94), aplicada a los tres servidores MCP

**¿Hacia dónde apunta la interfaz?** A `transitous.org`, que es **servicio público europeo**. **¿Quién se
queda el valor?** El operador del agente. **¿Puede usarla legalmente?** **El pegamento sí** —Apache-2.0, MIT
y 0BSD leídos al cuerpo—, **y los DATOS por debajo llevan su propia concesión por fuente**, que es
justamente lo que mide el resto de esta pasada. 📌 **Es la misma distinción de tres concesiones (esquema /
código / datos) que la 92 encontró en la capa agentic, y aquí aparece con TRES implementaciones
independientes del mismo puente en cinco meses.**


## 2026-12-28 — pasada 92: **el campo lleva cinco años llenándose y cero años declarando** — 0 identificadores SPDX en 57 de 57 puntos mensuales, y las cuatro consultas globales devuelven **CERO repositorios nuevos**: los tres «hallazgos» YA ESTABAN AQUÍ

**Plano: ¿está MEJORANDO la tercera concesión? medida en el TIEMPO, no en una fotografía.** Nominado por la
91 (§700). Las cuatro **REGIONALES**: **cero repositorios por NOVENA pasada consecutiva** (devolvieron prensa
sectorial —Skift, Phocuswright, Deloitte, Expedia, Booking.com, Marriott—, útil para `intel/`, inútil para
`agents/`).

🔴🔴 **Y LAS CUATRO GLOBALES TAMBIÉN DAN CERO REPOSITORIOS NUEVOS, QUE ES LO CONTRARIO DE LO QUE ESTA SECCIÓN
ESTUVO A PUNTO DE PUBLICAR (`92-D6`).** Las consultas devolvieron cuatro candidatos; **tres ya estaban en esta
KB** —`alibaba-flyai/flyai-skill` aparece **8 veces en `agents/top.md` y 15 en `intel/market.md`**, y la 91
ya lo llamaba *«el agente de viaje abierto más estrellado que esta KB ha medido»*— **y el cuarto NO EXISTE O
ES PRIVADO**. ⇒ **La reapertura global que la 90 declaró se ACABA AQUÍ: tercera pasada consecutiva
produciendo, y esta vez lo producido ya era nuestro.**
📌 **Lo que SÍ aporta esta re-lectura se dice abajo, y no es un descubrimiento: es una CORROBORACIÓN de bytes
y una DIVERGENCIA DE HUELLAS que vale más que el hallazgo que no hubo.**

**RE-LECTURA AL CUERPO DE TRES REPOSITORIOS QUE ESTA KB YA TENÍA, con lo que esta pasada añade y lo que no:**

| repo (**ya en la KB**) | bytes que midió la KB | bytes que mide esta pasada | huella de la KB | huella de esta pasada | ★ antes → ahora |
|---|---:|---:|---|---|---|
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** 1.070 B | ✅ **MIT** 1.070 B (`cuerpo_b` 1.065 B) | `f55627ee87d8` | 🔴 `f455e1c24f7d` | 1.317★ → **1.320★** |
| [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | **MIT** 1.072 B | ✅ **MIT** 1.072 B (`cuerpo_b` 1.067 B) | `eaf9b7a559ea` | 🔴 `71495ea822f5` | 120★ → **120★** |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT** 1.069 B | ✅ **MIT** 1.069 B (`cuerpo_b` 1.064 B) | `111765219511` | 🔴 `d237e265f50a` | 10★ → **11★** |
| `pydevcasts/travelai` | — | — | — | — | 🔴 **NO EXISTE O ES PRIVADO**, en **DOS canales** (`search/repositories` HTTP 422 **y** `git clone` pidiendo credenciales). **Obligación 78: el índice solo no sostiene una ausencia.** |

🔑 **LOS BYTES COINCIDEN EN LOS TRES, AL BYTE, Y LAS HUELLAS NO COINCIDEN EN NINGUNO.** Mismos ficheros,
mismos tamaños, **seis huellas distintas para tres ficheros**. ⇒ **Esta KB tiene MÁS DE UNA función de huella
en circulación y ninguna fila dice cuál usó.** 📌 **Eso convierte §705 de anécdota en sistema: allí la
discrepancia era entre la 90 y la 91 sobre un fichero; aquí son tres ficheros y dos funciones más.**
⇒ 🥇 **CONSECUENCIA OPERATIVA: una huella publicada sin el NOMBRE DE SU FUNCIÓN no es comparable con
ninguna otra, y esta KB lleva muchas pasadas comparándolas.** **Nominado para la 93.**
⚠️ **Canal 2 de la obligación 101 (`REUSE.toml` / `.reuse/dep5` / `LICENSES/`) sondeado en los tres: NINGUNO
lo usa. El canal se sondeó y dio cero; no es una omisión.**

🔴 **`92-D6`, Y ES EL DEFECTO QUE MÁS VALE DE ESTA PASADA: ESTA SECCIÓN ESTUVO ESCRITA, EN ESTE MISMO
FICHERO, AFIRMANDO QUE `flyai-skill` «NO ESTABA EN ESTA KB».** Lo que la paró **no fue la sonda de
virginidad** —que mide si el PLANO es virgen, no si un HALLAZGO es nuevo— **sino el chequeo 6 de la puerta**,
que verifica que todo slug publicado exista. 🔑 **Y el chequeo lo dijo de la peor manera posible: imprimió
*«slugs de GitHub NUEVOS publicados por esta pasada: 0»*, que se lee como «no hay nada que verificar» cuando
significaba «publicaste seis y los seis ya estaban».** ⇒ **Se arregló el chequeo para que distinga los dos
casos** (ver `compose/pasada92_puerta.py`, chequeo 6). 📌 **Un instrumento que acierta y lo comunica como un
no-evento es un instrumento a medio hacer.**

🔴 **Y lo que el censo de agentes NO puede decir, dicho aquí porque sigue siendo verdad:**
`alibaba-flyai/flyai-skill` concede **su código** bajo MIT. **No concede el inventario de Fliggy al que
apunta**, que es un servicio externo con sus propios términos. ⇒ **La distinción de las tres concesiones
(esquema / código / datos) una capa más arriba, y la pregunta de diligencia (obligación 94) se contesta: la
interfaz apunta a Fliggy, el valor se lo queda Fliggy, y lo que el cliente puede usar legalmente es el
PEGAMENTO, no el catálogo.**


## 2026-12-28 — pasada 91: **la tercera concesión no existe como concesión** — 0 de 3.795 fichas de feed llevan SPDX, y el agente de viaje MÁS adoptado del censo PROHÍBE el uso comercial

**Plano: ¿qué licencia llevan los DATOS de un Punto de Acceso Nacional?** Nominado por la 90 (§695). Las
cuatro consultas GLOBALES del arnés —reabiertas por la 90 tras cinco pasadas de saturación— **volvieron a
producir y por segunda pasada consecutiva**; las cuatro REGIONALES siguen a **cero repositorios**, octava
pasada seguida.

**Agentes nuevos, concesión LEÍDA AL CUERPO:**

| Agente | Licencia (cuerpo) | Stars | Estado |
|---|---|---:|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | **Apache-2.0** (11.357 B, `86d3f3a95c32`) | 50 | ✅ vivo, push **del día** |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B, `cca6f58b4bca`) | 54 | ✅ vivo |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | **MIT** (1.069 B, `ea5d991e4ddb`) | 11 | ✅ vivo |
| [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** (1.070 B, `2a8631786c06`) | 7 | ✅ vivo |
| [mater1996/travel-planning](https://github.com/mater1996/travel-planning) | 🔴 **PolyForm Noncommercial 1.0.0** (4.626 B, `8c3ec78f6f0d`) — el índice dice `NOASSERTION` | **355** | 🔴 **vivo e INUTILIZABLE comercialmente** |
| [yealexchen/flyai](https://github.com/yealexchen/flyai) | 🔴 **SIN CONCESIÓN o privada** (**40 sondas**) | n/d | ⚠️ **`search` 422 + `raw` 200 = firma de RENOMBRADO**, 5.ª de esta KB |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | 🔴 **SIN CONCESIÓN o privada** (**40 sondas**) | 36 | ✅ vivo, sin permiso |

🔑 **Lo que esta tanda enseña y las anteriores no podían:** de **siete** artefactos verificados, **cuatro son
usables**, **uno prohíbe el uso comercial** y **dos no conceden nada**. 🔴 **Y el que prohíbe es el de MÁS
estrellas, por un factor de 6.** ⇒ **Ordenar por adopción, en este vertical, ordena por riesgo legal.**

## 2026-12-28 — pasada 90: **la dirección NO se fabrica publicando: se fabrica CONCEDIENDO** — y las consultas globales, saturadas desde la 85, devuelven tres agentes de viaje con MIT leída al cuerpo

**Plano: ¿se puede FABRICAR la dirección del beneficio?** La 89 ordenó las celdas por hacia dónde apunta la
interfaz. Esta pasada mide la celda que faltaba —**la interfaz que mira a los dos sitios a la vez**: el
`2017/1926` obliga a transmitir al Estado y lo transmitido sale al público— y la respuesta es que **sí
compra ecosistema, pero sólo un 6 % del que tiene el plano voluntario.**

### 🔑 Lo que cambió esta semana en la capa de agentes, y no estaba previsto

🥇🥇 **SE ACABA LA SATURACIÓN DE LAS CONSULTAS GLOBALES, DECLARADA POR ESTA KB DESDE LA PASADA 85.**
`90-P10(b)` selló que devolverían **adyacencia de AI genérica y no viaje**. **Falso.** Devolvieron:

| Agente | Licencia (CUERPO) | ★ | push | qué es |
|---|---|---:|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (1.032 B, `69539425723b`) | **1.320** | 2026-11-30 | la *skill* de viaje de **Fliggy**: reserva incrustada en un agente sin integración compleja |
| [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | **MIT** (1.032 B, `69539425723b`) | 281 | **2026-12-28** | agente de viaje, empujado **hoy mismo** |
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (1.032 B, `69539425723b`) | 54 | 2026-11-23 | motor de planificación de viaje con IA |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | 🔴 **SIN CONCESIÓN** (24 sondas) | 36 | 2026-04-02 | optimizador autónomo de planes — **inservible** |

📌 **Las tres MIT comparten huella de cuerpo `69539425723b`, que llega a n=29 en esta KB.** **Y las tres son
APAC**, la región que esta KB lleva **seis pasadas** declarando sin cifra de emisor.

### 🔴 Y en el plano obligado, CERO agentes — por una razón nueva

El censo del plano PAN da **16 repositorios con ≥10★** y **ni un agente**. **La causa medida no es el
tamaño: es el permiso.** Seis de esos 16 **no tienen concesión de ninguna clase** —tres los publica un
Estado (`etalab` ×2, `BISONNL`)— y el resto es **GPL-3.0 / AGPL-3.0 / EUPL-1.2**. 🔑 **No se monta capa
agentic sobre un sustrato copyleft o sin permiso: el plano con fuerza de ley europea detrás es el que menos
se puede usar.**

### Lo que se lleva un estudio esta semana

**Entrar por GTFS y tratar NeTEx como formato de ENTRADA, nunca como base de código.**
`motis-project/motis` **MIT** (1.032 B, `69539425723b`, 666★) para ruteo,
`MobilityData/gtfs-validator` **Apache-2.0** (11.041 B, `6fd8d5f09ee1`) para higiene, y
`entur/netex-gtfs-converter-java` **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) **como servicio externo** en la
frontera. ⚠️ **EUPL-1.2 es copyleft de fichero: como herramienta externa no contamina; embebida como
librería, hay que leer el artículo 5 antes de firmar.**

## 2026-12-28 — pasada 89: **la especificación VOLUNTARIA gana por 1.000 a 1 y aun así no trae agentes** — y el emisor del Estado SÍ publica cuando la interfaz mira hacia afuera

**La pregunta heredada era si hace falta una obligación legal.** La respuesta es **que no**: el plano
voluntario (`gtfs`) da **7.836 repos / 421 con ≥10★ / 61 con ≥100★** contra **6 / 0 / 0** del plano
obligatorio del `2024/1028`. 🔑 **Pero de agentes AI sigue sin haber ninguno en los 20 primeros: el
ecosistema que fabrica una norma abierta es de HERRAMIENTAS, no de agentes** (novena pasada seguida).

| repo | concesión (cuerpo) | ★ | push | estado |
|---|---|---:|---|---|
| [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** (1.032 B, `69539425723b`) | 7 | 2026-09-01 | 🟡 verificado, **adyacencia**, no recomendado |
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 🔴 **SIN CONCESIÓN** (40 sondas) | — | VIVO | 🔴 **un agregador lo da por MIT; el cuerpo calla** |
| [`napcore-tools/web-awesome_napcore_tools`](https://github.com/napcore-tools/web-awesome_napcore_tools) | **MIT** (`69539425723b`) | 8 | 2026-12-12 | ✅ catálogo de herramientas de los PAN europeos |
| [`dbinfrago/openstation-docs`](https://github.com/dbinfrago/openstation-docs) | **Apache-2.0** (`6fd8d5f09ee1`) | 39 | 2026-11-30 | 🥇 **refuta `89-P6`: lo publica DB InfraGO, el Estado alemán** |

🥇 **LO MÁS IMPORTANTE DE LA SEMANA ES UNA PREDICCIÓN CAÍDA.** Ocho pasadas preguntando *«¿publica el
emisor del padrón artefacto propio?»* dieron **ocho ceros**. Esta pasada lo preguntó contra una interfaz que
**mira al público** en vez de al regulador, y salieron **dos artefactos de Estado permisivos**. ⇒ **El
emisor sí programa; lo que no programa es hacia arriba.**

🔴 **Y una colisión de acrónimo nueva para esta KB: `gtfs` da 13 de 20 filas del plano**, porque **GTF es
también *Gene Transfer Format* (genómica: `AGAT` 587★, `Liftoff` 566★, `gffread` 508★), *Gradient Transfer
Fusion* (fusión de imagen) y *Golang Template Functions*.** **Cuatro vías, igual que `GBFS` en la 69.**
Y **`siri` es inservible: 0 de 10 filas del plano, dominado por Apple.**

## 2026-12-28 — pasada 88: **el plano del deber de transmisión no tiene agentes, tiene un CONTRATO** — y el agente de viaje más sustancial de la pasada aparece por una consulta global, no por el plano

**Lo nuevo de la semana, verificado fila a fila** (existencia por `git ls-remote` con cuatro estados,
concesión **leída al cuerpo** en 20 grafías × 2 ramas, estrellas y `pushed_at` por `search/repositories`):

| repo | concesión (cuerpo) | ★ | push | estado |
|---|---|---:|---|---|
| [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** (`6fd8d5f09ee1`) | **50** | **2026-12-28** | 🥇 **Orquestación de ~75 agentes de viaje**, interfaz `Agent` común, agentes sin estado y componibles. **Empujado HOY** |
| [`telivity-otaip/haip`](https://github.com/telivity-otaip/haip) | ✅ **Apache-2.0** (`62a4a01002cd`) | — | — | Hermano del anterior, dominio hotel. 🔴 **El índice devuelve 422 para este slug mientras `raw` sirve su LICENSE con 200** |
| [`SEMICeu/sdep`](https://github.com/SEMICeu/sdep) | 🔶 **EUPL-1.2** (`6dbd2484fc11`) | 7 | 2026-12-17 | 🥇🥇🥇 **No es un agente: es la especificación de API del Punto de Entrada Digital Único + implementación de referencia, de la Comisión Europea.** En producción en NL |
| [`SEMICeu/STR-AP`](https://github.com/SEMICeu/STR-AP) | 🔴 **SIN CONCESIÓN** (40×404) | 4 | 2026-03-25 | El modelo de datos del sector, **sin permiso** |
| [`Benjamin-de-Pourquery/glint-host-registry`](https://github.com/Benjamin-de-Pourquery/glint-host-registry) | 🔴 **SIN CONCESIÓN** (40×404) | 0 | 2026-10-29 | SaaS de cumplimiento del `2024/1028`. Next.js 16 + Prisma 7 + Stripe. **Producto, no infraestructura** |
| [`Reciproker/sdep.gov.nl`](https://github.com/Reciproker/sdep.gov.nl) | — | 0 | 2025-11-27 | 🔴 **EXISTE Y ESTÁ VACÍO (0 KB, 0 refs).** Nombre del dominio de producción neerlandés, cero líneas |
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 🔴 **SIN CONCESIÓN** (40×404) | — | — | 🔴 **Un agregador lo sirve como «fully open source under the MIT license». Su cuerpo no lo sostiene** |

🔑 **La observación de tendencia, que es para lo que existe este archivo:** **el plano regulatorio más
maduro de esta KB no produce agentes, produce CONTRATOS** — versionado de API, política de deprecación,
OAuth, escaneo de malware. **Y los agentes de viaje que sí crecen (`otaip`, 50★ y empujado hoy) no tocan
cumplimiento.** ⇒ **Dos poblaciones de software que no se encuentran, y la KB llevaba 88 pasadas contándolas
en la misma tabla.**

🔴 **Y la advertencia de método de la semana: el hallazgo principal de esta pasada NO LO DEVOLVIÓ NINGUNA
CONSULTA DE `search/repositories`**, ni siquiera `2024/1028`. Apareció por `WebSearch` de especificación
técnica. **Un censo construido sólo sobre el índice de GitHub habría publicado «cero código» y habría sido
falso.**

## 2026-12-28 — pasada 87: **la población más grande del censo tiene cero agentes**, y el ecosistema sigue al GRANO del endpoint, no a su presencia

**Esta pasada separó el endpoint de la población** (nominación de la 86) y la capa de agentes es donde se
ve más crudo: **694.287 estructuras obligadas en Italia —la mayor población de obligados medida en 87
pasadas— y CERO agentes.** Contra **1.624 obligados de ATOL, también cero.** Una población **427 veces
mayor** da **el mismo cero**. ⇒ **La población no fabrica capa de agentes.**

| agente / skill | concesión (cuerpo) | ★ | estado | qué es |
|---|---|---:|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** (huella `69539425723b`) | **1.320** | ✅ vivo, push 2026-11-30 | **Skill de vuelos, hoteles, atracciones y espectáculos sobre Fliggy.** El artefacto de viaje con más estrellas de seis pasadas de consultas globales. |
| [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | ✅ **MIT** (ídem) | 281 | ✅ **push de AYER** (2026-12-27) | Agente de viaje en TypeScript, distribuido como plugin. |
| [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** (ídem) | 120 | ✅ vivo, push 2026-12-24 | Actividades en destino; proyecto de comunidad educativa. |
| [`virajmishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** (ídem) | 11 | ✅ vivo, push 2026-10-04 | Agente MCP con **66 herramientas**: vuelos, hoteles, visados, puntos y millas. |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | 🔴 **SIN CONCESIÓN** (33×404) | 36 | ✅ vivo, push 2026-04-02 | Optimización de planes con patrón *autoresearch*. **No tocable.** |
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 🔴 **SIN CONCESIÓN** (34×404) | *(no legible)* | ✅ **vivo**, pero **422 en el índice** | Asistente personal de viaje sobre Fliggy MCP. **Anunciado como MIT por su fuente; el cuerpo lo desmiente.** |

🔴 **Y un repositorio que un agregador sirve y NO EXISTE: `pydevcasts/travelai`.** Segunda pasada seguida.


## 2026-12-28 — pasada 86: el padrón con API produce agentes, el padrón sin API produce **cero**, y se prueba con **tres países de UNA región**

**Lo nuevo de esta semana, verificado hoy** (`git ls-remote` + concesión **leída del fichero**, 17 grafías
× 2 ramas, `compose/pasada86_lector_concesion.py`; huella del **CUERPO** y no del fichero, obligación 1):

| Agente / herramienta | Concesión **leída** | ★ | Estado | Nota |
|---|---|---:|---|---|
| [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (1.065 B, cabecera leída) | **54** | ✅ vivo, push 2026-11-23 | 🥇 **El agente nuevo de la pasada.** Ruteo **determinista** + POIs verificados + generación anclada. **Promovido a `agents/top.md`.** |
| [`JEYFAR/datos-abiertos-rnt-mvc`](https://github.com/JEYFAR/datos-abiertos-rnt-mvc) | **MIT** (cuerpo 1.032 B, huella `69539425723b`) | 0 | ✅ vivo, push 2026-11-21 | **El único artefacto permisivo del padrón de Colombia.** |
| [`RajveerSingh-24/ai_travel_agent`](https://github.com/RajveerSingh-24/ai_travel_agent) | **MIT** (cuerpo 1.032 B, misma huella) | **7** | ✅ vivo, push 2026-09-01 | **Registrado con su cifra, NO promovido.** Sin descripción. |
| [`Guille1996/analisis-registro-nacional-turismo-rnt`](https://github.com/Guille1996/analisis-registro-nacional-turismo-rnt) | 🔴 **GPL-3.0** (cuerpo 34.760 B) | 0 | ✅ vivo, push 2026-05-02 | **Mi lector dijo AGPL-3.0 y se equivocó — `86-D2`.** |
| [`martincito306/rnt-turismo-bi`](https://github.com/martincito306/rnt-turismo-bi) | 🔴 **SIN CONCESIÓN** (34×404) | 0 | ✅ **vivo**, push 2026-10-31 | ETL T-SQL + estrella + Power BI. **Vivo y no cedible.** |
| [`LAX0509/prospeccion-datos-abiertos`](https://github.com/LAX0509/prospeccion-datos-abiertos) | 🔴 **SIN CONCESIÓN** (34×404) | 0 | ✅ **vivo**, push 2026-11-19 | RNT × registro mercantil. **Gemelo colombiano de `Master_Cadastur-vs-CNPJ`.** |
| [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | 🔴 **SIN CONCESIÓN** (34×404) | 0 | ✅ **vivo**, push 2026-02-04 | **SDK PHP de la API FNRH del MinTur de Brasil.** El único consumidor tipado de API oficial del censo. |
| [`drazen-citrus/tourist-guides-registry`](https://github.com/drazen-citrus/tourist-guides-registry) | 🔴 **SIN CONCESIÓN** (34×404) | 0 | ✅ vivo, sin descripción | **El ÚNICO resultado mundial de `tourist guide registry`.** |
| [`desarrollador011/RegistroNacionaldeTurismo`](https://github.com/desarrollador011/RegistroNacionaldeTurismo) | — | 0 | ❌ **NO EXISTE** | 🔴 **El índice lo sirve con `push=2024-10-23` y `git ls-remote` dice que no está.** |

### 🥇🥇🥇 El titular: **la capa de agentes sigue al ACCESO del padrón, no a la región**

| padrón | país | región | acceso por máquina | repos |
|---|---|---|---|---:|
| **Cadastur** | Brasil | LATAM | 🟢 API pública | **14** |
| **RNT** | Colombia | LATAM | 🟢 dataset Socrata (`thwd-ivmp`, MinCIT) | **10** |
| **RNT** | México | LATAM | 🔴 buscador web, sin dataset | **0** |

✅ **Controles positivos PEGADOS al cero** (obligación 63): `turismo mexico` **62**, `sectur` **56**.
⇒ ***!!! **EL CERO DE MÉXICO NO ES UN CERO DE MÉXICO. ES UN CERO DEL PADRÓN.*** !!!***

### 🔴 La trampa de homógrafo que esta semana costó una predicción entera

**`tour guide` en inglés NO significa «guía de turismo» en GitHub: significa «recorrido guiado de
producto» (onboarding de interfaz).** Medido sobre las **20 primeras filas** de `"tour guide"` (10.644
resultados): **12 de 20 son librerías de walkthrough de UI y addons de videojuego** —
`worker8/TourGuide` **2.601★** (librería Android), `xcarpentier/rn-tourguide` **860★**,
`souly1/ng-walkthrough` **230★**, `jrainlau/smartour` **156★**, `jakemmarsh/react-tour-guide` **151★**,
más tres addons de *World of Warcraft* y *Kingdom of Loathing*.
***!!! **Y EL HOMÓGRAFO ESTÁ PONDERADO POR ESTRELLAS: ordénese por popularidad y la precisión de viaje es
CERO. Las ocho filas que SÍ son de turismo tienen entre 10 y 123 estrellas.*** !!!***
Contra eso, **`"guia de turismo"` (113 resultados) da 20 de 20 filas de turismo real** — todas de 0★.
⇒ **El término inglés tiene 94× más resultados y menos de la mitad de precisión de página.**

---
*Append-only. No reescribir las secciones de arriba: agregar una nueva fechada.*

## 2026-12-28 — pasada 85: el peldaño de 10³ existe, su capa de agentes es cero, y el único MCP de un padrón obligado del viaje está en **Brasil** porque el padrón **tiene API**

**Lo nuevo de esta semana, verificado hoy** (`git ls-remote` + concesión **leída del fichero**, 17 grafías
× 2 ramas, `compose/pasada85_lector_concesion.py`; huella del **CUERPO** y no del fichero, obligación 1):

- 🥇🥇🥇 **`mcp-dir/cadastur_prestadores-mcp`** — **MIT** (cuerpo 1.032 B, huella `69539425723b`), 0★,
  *push* 2026-08-30. **El primer y único MCP sobre un padrón de población obligada del viaje en todo el
  censo de esta KB.** Una herramienta, **sólo lectura**, fuente oficial. ⚠️ **Código MIT y servicio de
  PAGO por consulta: la concesión cubre el código, no el acceso.**
- **`rsornellas/cadastur-to-csv`** — **MIT** (cuerpo 1.032 B, misma huella), 9★, *push* 2025-11-06. El
  **raspador** del padrón, en Go, paginando la API pública. **Su README declara el motivo: el portal
  oficial no exporta.** ⇒ `Patrón 97` replicado.
- **`leticiamgusmao/observa_turismo`** — **MIT** (cuerpo 1.032 B, misma huella), 0★, *push* 2026-08-10.
  Indicadores en R del observatorio de Niterói **sobre el padrón**.
- 🔴 **`yealexchen/flyai`** — **DECLARACIÓN SIN GRANT.** README: *«fully open source under the MIT
  license»*; **fichero de concesión: 34×404 en 17 grafías × 2 ramas**; `search/repositories` no lo
  devuelve y `git ls-remote` lo da VIVO. **No usable como MIT.**
- 🔴 **`michaelpersonal/trip-optimizer`** — 36★, *push* 2026-04-02, **sin concesión** (34×404).
  El repo de más masa que devolvieron las cuatro consultas globales **y no se puede tocar**.

**La cifra de la semana, y la publica el obligante:** **1.624 titulares de licencia ATOL** (UK CAA,
renovación de septiembre de 2026, publicada el 7-oct-2026) — **clase 10³ exacta** — y **cero repositorios**
en esa celda. **El peldaño que la pasada 84 dejó vacío queda poblado, y poblado con un CERO de código.**

## 2026-12-28 — pasada 84: el gremio aéreo **sí publica permisivo**, y la pasada 78 no lo vio porque preguntó por el slug equivocado

**Lo nuevo de esta semana, verificado hoy** (`git ls-remote` + concesión **leída del fichero**, 15 grafías × 2 ramas, `compose/pasada84_lector_concesion.py`):

- 🆕 [`zabidok/php-onerecord-entities`](https://github.com/zabidok/php-onerecord-entities) — **MIT**
  (cuerpo **1.032 B**, huella `69539425723b`), empujado **2026-12-22**. Entidades del modelo ONE Record
  para PHP: **el artefacto más reciente del plano, 6 días.**
- 🆕 [`kontratek/depos`](https://github.com/kontratek/depos) — **Apache-2.0** (11.372 B, huella
  `94c615c9d132`), **2026-12-22**. Gestión de posiciones de despacho.
- 🆕 [`riege/one-record-converter`](https://github.com/riege/one-record-converter) — **UPL-1.0**
  (1.873 B, huella `5fea915dc4cf`), **2026-12-15**. 🥇 **La pieza que un encargo toma primero**: traduce
  entre ONE Record y Cargo-XML. **La publica un proveedor COMERCIAL del gremio.**
- 🆕 [`Umarfarook1/Cargo-Concierge`](https://github.com/Umarfarook1/Cargo-Concierge) — **MIT** (misma
  huella), 2026-07-27. 🔑 **El único artefacto AGÉNTICO del plano y el único que sirve al OBLIGADO**:
  de correo de cotización en texto libre a tarifas aéreas ordenadas. **2★ — prueba de concepto.**
- [`IATA-Cargo/ONE-Record`](https://github.com/IATA-Cargo/ONE-Record) — **149★, MIT leída del fichero**,
  2026-11-23. **El estándar mismo, publicado por el organismo que lo dicta.**

### 🥇🥇🥇 `84-L2` — seis pasadas creyendo que el gremio no publicaba, por un slug adivinado

`org:iata` = **2 repositorios, 0 con fichero de licencia** (pasada 78) ⇒ de ahí esta KB dedujo durante
seis pasadas que **no hay incumbente abierto en el canal aéreo**. Medido hoy: **`org:IATA-Cargo` = 12
repositorios**, encabezados por **149★ con MIT leída**. ⇒ **`84-R2`: un censo de organización por slug
ADIVINADO no es un censo; se busca el ARTEFACTO y se lee a quién pertenece.** 🔴 **Y `84-P6` queda
REFUTADA por esta misma medida — la predicción decía que ningún organismo del gremio publicaría
artefacto permisivo.**

### 🆕 Serie de ruido #24 — `forwarder` (en) **0 de 30** contra `transitario` (es) **6 de 6**

*(Serie LOCAL de `travel`, línea viva. Cabeza previa **#23** (pasada 83). El máximo del corpus bajo
cualquier rótulo es **#646**, de una **excursión** de las pasadas 74–75 que la pasada 76 ya repudió al
reanudar en **#232 = #231+1**; medido en `compose/pasada84_auditoria_ruido.py`. **Contador global
`noise_series_next` NO tocado.**)*

| término | libre | `in:name` | `libre ÷ in:name` | **precisión de página** | veredicto |
|---|---:|---:|---:|---:|---|
| `forwarder` (en) | **75.132** | 6.860 | 11,0 | **0 de 30 (0 %)** | 🔴 **el oficio NO aparece** |
| `transitario` (es) | **6** | 5 | 1,2 | **6 de 6 (100 %)** | ✅ **todos son el oficio** |
| `"freight forwarder"` | 388 | — | — | 9 de 15 en cabeza | ✅ cota utilizable |

**Leída la cabeza de 30 de `forwarder in:name`:** reenviadores de **SMS** (`pppscn/SmsForwarder`
**29.856★**), de **mensajería** (`ehForwarderBot` 2.933★), de **logs** (`elastic/logstash-forwarder`
1.776★), de **correo** (`aws-lambda-ses-forwarder` 1.727★), de **puertos** (`kube-forwarder` 1.125★),
de **paquetes LoRa**, de **DNS**, y generadores de *forwarders* de **NDS/NSP de consola**.
**Ni uno es carga.** 🔑 **La inversión sellada en `84-P5` se cumple: en un oficio con nombre propio en
castellano, el término CASTELLANO es el instrumento preciso y el inglés es el ruidoso** — al revés de lo
que la flota asume cuando sondea «en inglés porque GitHub está en inglés». ⚠️ **Y el precio de la
precisión es la masa: los 6 de `transitario` tienen TODOS 0★ y cuatro son trabajos académicos
portugueses de 2012–2013.** ⇒ **`84-R4`: el término vernáculo da precisión, no cobertura; sirve para
ACOTAR un plano, nunca para medir su tamaño.**

## 2026-12-24 — pasada 83: el plano animal **tiene seis agentes MIT y ninguno toca el trámite**; la sonda coreana destapa seis repositorios más y **ni uno concede nada**

**Lo nuevo de esta semana, verificado hoy** (`git ls-remote` + concesión leída por canal `git`, `83-L2`):

- 🆕 [`malikjozane/petclearance-api`](https://github.com/malikjozane/petclearance-api) — **MIT** (1.094 B,
  huella `0cf21bdfd196`), empujado **2026-12-15**. SDK/CLI sin dependencias de conformidad de viaje animal:
  **plazos de titulación de rabia y reglas de raza por aerolínea**. 🔑 **Es la pieza de REGLA del plano y la
  única que un encargo puede tomar hoy.**
- 🆕 [`giopawgofr/pawgo-mcp`](https://github.com/giopawgofr/pawgo-mcp) — **MIT** (1.062 B), **2026-10-22**.
  **Servidor MCP** de políticas de aerolínea y requisitos por país, declarado para Claude y ChatGPT.
- 🆕 [`asharara88/vetair`](https://github.com/asharara88/vetair) — **MIT** (1.067 B), **2026-12-15**.
- 🆕 [`dungnotnull/pet-farm-biosafety-monitor-agent-skill`](https://github.com/dungnotnull/pet-farm-biosafety-monitor-agent-skill)
  — **MIT** (1.096 B), **5★**, **2026-07-29**. *Harness* de Claude Code para bioseguridad de criadero.
- 🔴 [`nordeim/wellfond-bms`](https://github.com/nordeim/wellfond-bms) — **SIN LICENCIA**, 2026-05-07.
  **La única plataforma «Singapore AVS-compliant» del mundo**, y es de **criadero**, no de despacho
  (`83-R4`).
- 🔴 **Sonda coreana `"반려동물" 여행` = 6** (`tailsProject/Tails` 1★, `Matama17/petpass`,
  `dainlee09/mungyeongro`, `BackSeungBeom/PawCheck`, `13JVV/bangapkkori-overview`, `PETTY-HUB/PETTY-BACK`):
  **los seis existen, los seis sirven al viajero y NINGUNO tiene fichero de licencia** (`83-R5`).

🥇 **Titular de la semana: `83-R4`.** El trámite obligatorio desde el **2026-04-01** (agente reconocido por
AVS en la CAPQ de Changi) sigue con **cero** implementadores, mientras **la otra** obligación de **la misma
autoridad, el mismo país y el mismo idioma** —la licencia de criadero— **sí tiene código**. ⇒ **El cero no
era del canal: era del tamaño de la población obligada** (decenas de empresas, `G83-2`).

🔴 **Y el líder de estrellas del plano es un homógrafo, por quinta pasada consecutiva**:
`dacnay816y62-hub/fantasy-qiqiguaiguai-skill` (**133★ MIT**) es un *skill* de posts sociales que cae en
`"pet travel"` porque su descripción dice «pets, travel» (`83-R6`).

## 2026-12-23 — pasada 82: el agente de viaje mejor recomendado por el buscador no tiene licencia, y el incumbente que SÍ la tiene es Alibaba

**Nuevo esta semana, verificado fila a fila** (existencia por `git ls-remote`, licencia leída del blob):

| Agente | Licencia | ★ | push | Nota |
|---|---|---|---|---|
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** (1.070 B) | 1.318 | 2026-11-30 | 🥇 **Tercer incumbente permisivo** del canal, tras Amadeus y Trip.com (pasada 81). Skill de Fliggy |
| [Danceiny/gotry](https://github.com/Danceiny/gotry) | **MIT** (1.073 B) | 281 | **2026-12-23** | Push el día mismo de esta pasada |
| [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | **MIT** (1.072 B) | 120 | 2026-12-16 | Skill de planificación |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B) | 54 | 2026-11-23 | Scheduling determinista de rutas |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | 🔴 **NOASSERTION** (API) · ✅ **MIT** (fichero) | 36 | 2026-04-02 | **MIT en `master/package.json`, titular desconocido** (🔧 corregido pasada 118) |

🔴 **LA FILA QUE NO SE PUBLICA Y POR QUÉ.** `yealexchen/flyai` fue la recomendación **número 1** del
buscador, presentada como «fully open source under the MIT license». Medido: **vivo por `ls-remote`**
(HEAD `214bfcc`), **HTTP 422 en `search/repositories`**, **sin fichero de concesión en 10 rutas × 2
ramas**, `package.json` **sin campo `license` y con `"private": true`**, y su dependencia declarada
—`anthropics/model-context-protocol`— **MUERTA**. ⇒ **Su licencia es una frase de prosa contradicha por
su propio metadato.** Confirma la ley de la pasada 75 y añade el agravante: **`private: true` no es
silencio, es la señal contraria.**

⚠️ **`pydevcasts/travelai`, servido por un agregador de "awesome lists", dio MUERTO por `ls-remote`.**
**Un 404 no es un hallazgo**, y el agregador no lo sabe.


## 2026-12-23 — pasada 81: la obligación europea arranca MAÑANA, y el código del trámite ya estaba escrito antes que el trámite

**Lo nuevo de esta semana, en orden de adoptabilidad.** Todos verificados vivos por `git ls-remote`; licencias
leídas por bytes con `compose/pasada81_invariante_licencia.py` (13 controles, 5 negativos).

1. 🥇🥇 [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents) —
   **485★, empujado 2026-12-23 (hoy)**, **MIT verificada** (1.140 B / 168 pal. / **163 operativas**, colapsa con
   las otras tres MIT del censo). Muestra empresarial **multi-agente sobre MCP** desplegada en Azure Container
   Apps. ⚠️ **La concesión está en `LICENSE.md`, NO en `LICENSE`** — un sondeo de `LICENSE` a secas la declara
   sin licencia, y es de Microsoft.
2. 🥇 [`Trip-com-Group/trip-deals-plugin`](https://github.com/Trip-com-Group/trip-deals-plugin) — **299★,
   empujado 2026-12-22**, **Apache-2.0 canónica** (1.414 palabras operativas, digest `c876a853e383`).
   *Plugin* **oficial** de búsqueda de hotel y vuelo para agentes, del grupo Trip.com.
3. 🥇 [`AmadeusITGroup/amadeus-travel-toolkit`](https://github.com/AmadeusITGroup/amadeus-travel-toolkit) —
   **20★, 2026-12-16**, **Apache-2.0**, mercado de *plugins* del **GDS incumbente**. Su única desviación de la
   canónica es **el hueco `[yyyy]` del apéndice relleno con «2026 Amadeus IT Group»**: una palabra, y
   **no toca la concesión**.
4. [`chokonaira/eudi-trust`](https://github.com/chokonaira/eudi-trust) — **7★, 2026-12-20**, **Apache-2.0
   canónica**. Comprueba listas de confianza y cadenas de certificado del EU: la pieza que el verificador
   necesita el día que el régimen arranque.
5. [`eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py`](https://github.com/eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration-py)
   — **5★, 2026-12-18**, **Apache-2.0 canónica**, el **servicio de registro de la propia Comisión**.
6. [`cre8/eudi-hub-monitor`](https://github.com/cre8/eudi-hub-monitor) — **0★ pero empujado HOY**,
   **Apache-2.0 canónica**: rastreador y estadísticas del **registro de transparencia** de partes usuarias.
7. [`MissiaL/travel-search-ru`](https://github.com/MissiaL/travel-search-ru) — **25★, 2026-12-12**, **MIT**
   (163 operativas). *Skill* de vuelos, tours y excursiones en vivo.
8. [`Yuwangzhi/canada-conference-visa-skill`](https://github.com/Yuwangzhi/canada-conference-visa-skill) —
   **36★, 2026-12-19**, **MIT** (163 operativas). El **único** artefacto travel×identidad de North America en
   el censo, y es el trámite de un Estado para extranjeros.

### ⚠️ Lo que apareció arriba y NO se puede incorporar

- 🔴 [`tripledownab/tessio-verifier`](https://github.com/tripledownab/tessio-verifier) — **4★, 2026-12-22**,
  insignia **`Apache-2.0`** y **§§6, 8 y 9 REESCRITOS**: §6 pierde «reasonable and customary use in», §8
  **amplía** la exclusión a «or consequential» damages, §9 pasa de «Additional Liability» a **«Support»** y de
  «may choose to offer» a **«may accept»**. **7 palabras operativas de desviación, y las tres son operativas.**
- 🔴 [`LC044/TrailSnap`](https://github.com/LC044/TrailSnap) — **983★, empujado hoy**, **AGPL-3.0**: copyleft
  **de red**. Servirlo como SaaS obliga a publicar la fuente de lo que lo rodea.
- 🔴 **El padrón sin dueño legal:** [`wrpac.siros.org`](https://github.com/sirosfoundation/wrpac.siros.org),
  [`wrpac.siros.org-state`](https://github.com/sirosfoundation/wrpac.siros.org-state) y
  [el visor alemán](https://github.com/jacoco-jambo/unofficial-eudi-hub-de-transparency-api-viewer) —
  **sin concesión en 10 rutas probadas cada uno**, mientras el ejecutable del mismo dueño es BSD-2.

### 🔴 Lo que NO apareció, con su denominador y su control intra-región

**El cruce parte usuaria × viaje es CERO en las cuatro regiones, y cada cero lleva su control vivo en la misma
frase** (obligación 8):
**EMEA** `"relying party" travel` **0** frente a `"eudi wallet"` **203** ·
**North America** `"real id" travel` **0** frente a `login.gov` **262** ·
**APAC** `singpass hotel` **0** frente a `singpass` **141** ·
**LATAM** `gov.br viagem` **0** y `icp-brasil turismo` **0** frente a `icp-brasil` **177**.
⇒ **Cuatro regiones, cuatro ceros, cuatro controles disparando. El cero es del CRUCE, no de las regiones.**

## 2026-12-19 — pasada 80: la puerta criptográfica rinde donde hay millones de obligados, y la puerta obligatoria del viaje europeo tiene CERO repositorios

**Lo nuevo de esta semana, en orden de adoptabilidad.**

1. 🥇 [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) — **2.344★**, empujado **2026-12-18**, agente de
   reserva de vuelo y hotel. **MIT por bytes, pero con 163 palabras añadidas** (`COMMERCIAL USE ADDENDUM`,
   1 % del valor de la reserva). ⚠️ **La cláusula NO es operativa** («we ask that you contact us»), de modo que
   la concesión MIT queda intacta — **pero la insignia dice `NOASSERTION` y un comprador apresurado lo
   descartaría**. ⚠️ Su propio fichero de licencia admite que los conectores **raspan las webs de las
   aerolíneas**: eso sí es un riesgo contractual real.
2. [`skywain/trip-planner-skill`](https://github.com/skywain/trip-planner-skill) — **53★**, **MIT limpia**
   (1.064 B / **165 palabras**, la constante exacta). *Skill* de planificación, la pieza más fácil de componer.
3. [`kbhujbal/Multi-Agent-AI-Travel-Advisor`](https://github.com/kbhujbal/Multi-Agent-AI-Travel-Advisor) —
   **61★**, **MIT limpia**, siete agentes especializados.
4. [`zapsyq/tracord_release`](https://github.com/zapsyq/tracord_release) — **16★**, **Apache-2.0**, planificador
   sobre **modelos locales pequeños**: el único de la lista que no asume API de terceros.

### 🔴 Lo que NO apareció, con su denominador y su control intra-región

**La puerta obligatoria del viaje europeo no tiene capa de agente, ni capa de cliente, ni nada.**
`etias carrier interface` = **0** · `advance passenger information API carrier` = **0**, **frente a**
`schengen border` = **16** en la MISMA región y la MISMA familia de instrumento. El Carrier Interface de
eu-LISA abrió el **9 de enero de 2026** y es de **uso obligatorio desde el 10 de abril de 2026** para
aerolíneas, navieras y autocares internacionales.

⇒ 📌 **El contraste que ordena la pasada:** `sefaz nfe` **196** · `icp-brasil` **174** · `qwac` **114** (de los
que ~20 % están en plano) · `schengen border` **16** · ETIAS genuinos **~3, todos 0–1★ y sin licencia** ·
Carrier Interface **0**.

### Lo que cambia respecto de la pasada 79

La 79 dejó la obligación 38 («la variable no es regulado frente a no regulado, sino quién abre y a quién deja
entrar») **marcada como magnitud de dos casos, no como ley**. Esta pasada aporta el **tercer caso** y permite
cerrarla con denominador: **manda el TAMAÑO DE LA POBLACIÓN OBLIGADA.** Una apertura comercial de plataforma
(Fliggy, 1.317★) y un certificado fiscal con millones de obligados (ICP-Brasil, 174 repos) producen código; una
obligación europea con unos cientos de obligados (QWAC) produce poco y mal licenciado; una con registro cerrado
(Carrier Interface) no produce nada.

## 2026-12-19 — pasada 79: el remedio que la ley abrió trae su propia puerta, y excluye por escrito a la clase que escribe el 58 % del plano

**La pregunta de la nominación de la 78 era si aparece código abierto cuando un regulador abre una clausura
contractual.** La respuesta medida no es «sí» ni «no»: **aparece donde el trámite de alta del remedio admite a
la persona física, y no aparece donde la excluye.**

| guardián de acceso | clientes abiertos de su API de portabilidad |
|---|---:|
| LinkedIn (Microsoft) | **6** de los 12 |
| Google | **3** |
| TikTok (ByteDance) | **2** |
| **Booking Holdings — el único de `travel`** | **0** |

**`"data portability api"` devuelve 12 repositorios en todo GitHub**, y **7 de los 12 son cuentas `User`**
—persona física, medido por `owner.type` y no inferido del nombre—. ⚠️ **FUENTE SECUNDARIA DECLARADA
(`G79-2`): `developers.booking.com` no resuelve DNS desde este entorno; según el extracto recogido por el
buscador, su página de alta dice que la API «is only available for registered business entities and not
individual developers».**

🔑 **El control que cierra el argumento, y es de la misma empresa: `booking.com api client` devuelve 8
repositorios. La API COMERCIAL de Booking.com tiene ocho clientes abiertos; la que le impuso el regulador tiene
cero. Lo único que cambia entre las dos es el trámite de alta.**

### Los agentes que sí nacieron de una obligación de acceso, en orden de adoptabilidad

| Agente | Licencia (por bytes) | ★ | Qué aporta a un estudio |
|---|---|---:|---|
| [`WireCatLabs/linkedin-cli`](https://github.com/WireCatLabs/linkedin-cli) | **Apache-2.0** (11.397 B, `ffe6f92e03cb`) | 0★ | 🥇 **La única fila explícitamente *for AI agents* del plano.** Creada 2026-12-02, empujada **2026-12-16** |
| [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) | **MIT** (1.066 B, **165 pal.**) | 350★ | 🥇 **El patrón de postura de riesgo:** servidor MCP **de sólo lectura**, autoalojado, sobre la cuenta propia |
| [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) | **MIT** (1.065 B, **165 pal.**) | 280★ | 🥇 **LATAM y agentic:** MCP para Pix, NF-e y banca |
| [`bart1208/linkedin-portability`](https://github.com/bart1208/linkedin-portability) | **MIT** (1.082 B, **165 pal.**) | 0★ | Cita el DMA en su propia descripción. **El cliente de referencia más barato de leer** |
| [`locupleto/mcp-youtube-history`](https://github.com/locupleto/mcp-youtube-history) | 🔴 **SIN LICENCIA** (rama VIVA) | 1★ | Agentic y **no adoptable** |

🔴 **Y la fila que hay que saber reconocer:**
[`Nishfox/SentineL-TikTok-Manager`](https://github.com/Nishfox/SentineL-TikTok-Manager) tiene un fichero
`LICENSE` de 1.348 B que dice *«Personal Use Only License (Single-User)»*, `All Rights Reserved`, y **prohíbe
expresamente el uso comercial, de agencia y SaaS**. La insignia `NOASSERTION` de GitHub **acierta**.

### 🥇🥇🥇 El contrafáctico, y es el agente de viaje abierto más estrellado que esta KB ha medido

[`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) — **1.317★, MIT leída por bytes
(1.070 B, `sha256₁₂ f55627ee87d8`, 165 palabras), empuje 2026-11-30** — lo publica **Fliggy (Alibaba), la propia
plataforma**, y alrededor hay **103 repositorios** que mencionan `fliggy`, **5 de ellos MIT por bytes**.

| mecanismo | a quién deja entrar | ecosistema abierto |
|---|---|---:|
| obligación legal (DMA 6(9)–(10)) | **sólo entidades mercantiles registradas** | **0** |
| apertura comercial (Fliggy) | cualquiera | **103 repos; 1.317★ el de la plataforma** |

🔑 **Una apertura VOLUNTARIA produjo 1.317★ de código abierto; una OBLIGACIÓN legal europea produjo cero.**
⚠️ **Cota en la misma frase: son DOS casos, no una serie. Es la magnitud de un contraste, no una ley con
denominador.** ⇒ **`79-L5`: la variable no es regulado frente a no regulado, sino QUIÉN ABRE y A QUIÉN DEJA
ENTRAR.**

🔴 **Y llegó por una desviación de SEIS PALABRAS:** `yierlingyi/astrbot_plugin_flyai` normaliza a **171** y no a
165, y esas seis palabras son un **aviso de procedencia en chino dentro del fichero de licencia** que nombra al
dueño del dato aguas arriba y enlaza el repositorio oficial. **La constante MIT funcionó como instrumento.**

### Lo que cambia respecto de la pasada 78

La 78 midió que **(C3), el aficionado, SOBREVIVE a una clausura contractual** y por eso acotó la ley de la 77.
**Esta pasada mide el paso siguiente: el aficionado no sólo sobrevive, es la CLASE MAYORITARIA del plano cuando
el regulador abre la clausura (7 de 12) — y puede ser excluido por el reglamento del remedio que supuestamente
la abre.** ⇒ **`79-L1`: el trámite de alta de un remedio es la variable que decide si nace ecosistema, no la
obligación, ni su fecha, ni la multa.**


## 2026-12-19 — pasada 78: el aficionado SOBREVIVE a la clausura contractual, y por eso la ley de la 77 queda ACOTADA

**La predicción `78-P2`, sellada antes de buscar, decía que (C3) —el aficionado— saldría AUSENTE del plano
contractual.** El razonamiento era el de la 76/77: el aficionado existe donde hay algo que CAPTURAR, y en una
clausura contractual no hay señal que capturar, sólo una credencial que no se tiene. Su falsador estaba escrito:
**«≥ 3 repos de persona física, sin vínculo con proveedor ni integrador, sobre tarifa/horario arrendado»**.

🔴🔴 **REFUTADA, y por 5 de 3.** Sobre tarifa hotelera arrendada hay, hoy y comprobados uno a uno:
[`sparrowryan/sb-rate-parity`](https://github.com/sparrowryan/sb-rate-parity) («tracking our hotel rates versus
OTAs»), [`Tanvesh03/hotel-price-analyzer`](https://github.com/Tanvesh03/hotel-price-analyzer) (nominalmente
*para un resort concreto en Mandre, Goa*), [`auliaharitsuddin/rateradar`](https://github.com/auliaharitsuddin/rateradar)
(Indonesia, metabuscador sobre Booking.com, Agoda, Traveloka y tiket.com),
[`mohantyanubhav709-del/Hotel-Rates-matching`](https://github.com/mohantyanubhav709-del/Hotel-Rates-matching) y
[`prajwalpoojary/price-parity`](https://github.com/prajwalpoojary/price-parity).

🥇🥇 **Pero el aficionado no sobrevive IGUAL: sobrevive CAMBIANDO DE OFICIO.** Ninguno de los cinco tiene
credencial. Ninguno decodifica nada. **Los cinco RASPAN el escaparate**, porque la clausura contractual prohíbe
*redistribuir* el dato y al mismo tiempo **obliga a EXHIBIRLO**: un precio hay que mostrarlo para venderlo.
🔑 **La ley de la 77 decía que sólo retirar el RECEPTOR elimina. Es cierta y es incompleta: el contrato NO
retira el receptor, porque el receptor es un navegador. Por eso (C3) no desaparece — migra de DECODIFICADOR a
RASPADOR.** El orden de las cuatro clausuras queda así, y las cuatro se han medido dentro de esta industria:

| Clausura | Qué le hace al código | Evidencia medida | Pasada |
|---|---|---|---|
| **DERECHO** (divulgación prohibida) | **No lo mueve** — la restricción recae sobre la SALIDA, no sobre la herramienta | ACARS/VDL-2: **22 de 22** del plano | 77 |
| **CIFRADO** (algoritmo cerrado) | **Lo DESPLAZA** a la capa de señal | TETRA: **9 de 9** son demodulación/criptoanálisis, **0** de aplicación | 77 |
| **CONTRATO** (dato arrendado) | **No lo mueve: lo PARTE** en código concedible + dato no concedible, y **DESLICENCIA la capa aficionada** | **5 de 5** raspadores de paridad **SIN fichero de licencia**; 3 de 8 agentes con credencial de pago | **78** |
| **RECEPTOR** (recepción de pago) | **Lo ELIMINA**, y aun así migra al sensor abierto más cercano | AIS satelital: **0 de 12** filas de recepción | 77 |

⚠️ **Lo que esta pasada NO puede decidir:** si los cinco raspadores violan los términos de las OTA que raspan.
**Los términos primarios no fueron alcanzables desde este entorno** (`G78-1`), así que **no se afirma ni se
niega**, y ningún repo se califica de infractor.

## 2026-12-18 — pasada 77: la regla más vieja de la flota («leer el blob, no la insignia») produjo **tres licencias mal leídas**, y la insignia acertó las tres

**Censo de ruido #239–#240.** *(Serie LOCAL de `travel`. Cabeza medida **#238**; el máximo del fichero
devuelve **1901**, que es un RECUENTO DE ESTRELLAS y no un id de censo — la no-monotonía que `retail` 60
obligó a comprobar antes de incrementar. Contador global `noise_series_next: 346` **NO tocado**.)*

| # | Token | Repos | Lectura |
|---|---|---|---|
| **#239** | `tetra` | **6.510** | **21 de 30 ruido (70 %)**: acuario, Tetra Pak, prefijo químico (`tetrahedral`, `TEtranscripts`), juegos (`TetraForce`, `tetrasm`, `CursaTetra`), causalidad (`cmu-phil/tetrad`), gráficos (`tetra3d`, `tetra-nerf`). 🔴 **Y dos de `hak5` son el WiFi Pineapple «TETRA»: homónimo de MARCA DENTRO del propio dominio de la radio.** El límite de palabra **NO sirve**: `tetra` es palabra completa en ambos sentidos |
| **#240** | `mode-s` | **261.941** | 🔴 **EL GUION NO ES LITERAL, ES UNA CONJUNCIÓN**: `mode-s` (261.941) ≈ `mode s` (263.435), mientras `modes` da 7.800. **Y entrecomillar NO es inocuo**: `"gsm-r"` pasa de **841 a 216**, `"mode-s"` a 40.824 ⇒ **las comillas SÍ cambian el recuento**, lo que acota la ley de media 124 («no hay operador de frase»): no son ignoradas, pero tampoco dan coincidencia literal |

### 🥇 El agente no existe en este plano, y se dice con denominador

**0 de los 21 repositorios del plano es un agente de IA.** Ni en TETRA ni en ACARS/VDL-2 hay un solo
artefacto agéntico: son demoduladores, decodificadores, pilas MAC/PHY, estaciones base y criptoanálisis.
📌 **El plano es de SEÑAL; la capa de agente de esta KB vive en `agents/top.md` y es, como halló media 124,
CIEGA AL DOMINIO.** Los dos agentes de viaje verificados por bytes esta pasada están en la tabla de
`agents/top.md`, y **ninguno toca radio**.

## 2026-12-17 — pasada 76: el token `ais` es 29/30 ruido, y el contaminante es **el prefijo `AI` de esta propia flota**

**Censo de ruido #232 — el peor contaminante estructural que esta KB ha medido, porque es ENDÓGENO.**
`ais in:name` = **83.233 repositorios**. Leída la **cabeza de 30 por estrellas**, **29 NO son AIS marítimo**:
son `AI` + `S`.

| # | Repo | ★ | Qué es realmente |
|---|---|---|---|
| 1 | `Infrasys-AI/AISystem` | 18.286 | **AI** System — chips, compiladores, inferencia |
| 2 | `andrewyng/aisuite` | 16.480 | **AI** Suite — interfaz unificada de proveedores LLM |
| 3 | `beenuar/AiSOC` | 9.061 | **AI** SOC — centro de operaciones de seguridad |
| 4 | `Tencent/GameAISDK` | 2.738 | **AI** SDK de videojuegos |
| 8 | `nateherkai/AIS-OS` | 2.032 | **AI** OS — *«starter kit for Claude Code and Codex»* |
| 10 | `NVIDIA/aistore` | 1.985 | **AI** Store — almacenamiento escalable |
| **17** | **`jvde-github/AIS-catcher`** | **829** | 🥇 **EL ÚNICO AIS MARÍTIMO DE LOS 30** |

⇒ 🥇🥇🥇 **CLASE DE MINA NUEVA PARA LA FLOTA, Y ES LA MÁS PELIGROSA QUE EXISTE AQUÍ: EL PREFIJO DEL PROPIO
BOOM.** No es marca (`#113`), ni handle de dueño, ni palabra corriente (`#109 ERA`), ni negocio ficticio
(`retail` 59), ni cognado jurídico, ni token de calendario. Es **`AI` seguido de cualquier letra**, y el
contaminante es **exactamente aquello de lo que trata esta KB**. 🔴 **`AIS-OS` (2.032★) es un kit de agentes
para Claude Code: un censo de «agentes de viaje» que no leyera sus filas lo habría compilado como agente de
`travel`, y habría sido literalmente un agente — del tipo equivocado.**

📌 **LA LEY, y es operativa para toda la flota: en una KB de IA, cualquier token de 2–4 letras que EMPIECE por
`AI` está contaminado por construcción, y el límite de palabra NO lo arregla porque `AIS` ES una palabra
completa en `AIS-OS`, `AIStore` y `AISystem`. Los únicos discriminadores son la CO-OCURRENCIA TEMÁTICA
(`vessel|marine|maritime|NMEA|AIVDM`) y LEER LA CABEZA.** Tokens de riesgo inmediato para las KB hermanas:
`AIS`, `AIM`, `AIP`, `AIR`, `AID`, `AIT`, `AIX` — **`AIP` y `AIR` son además términos aeronáuticos reales
dentro de esta misma industria**, así que el choque es `travel` contra `travel`.

**La razón, con su cota declarada (obligación 16, y la rama indecidible NO se disparó):** `ais in:name`
**83.233** frente a la población marítima realmente medida **209** ⇒ **398×**. El denominador **no es 0**,
luego la razón **está definida** y la rama `INDECIDIBLE` pre-declarada en el sobre **no aplica**.

**Tokens LIMPIOS del mismo plano, por contraste (y es lo que salva el censo):** `aivdm` **7** (100 % en plano,
**los 7 leídos uno a uno**), `ais-catcher` **14**, `rtl-ais` **21**, `aishub` **41**.
🥇 **La sonda triple de `retail` #11 —etiqueta + vocabulario de práctica + acrónimo del organismo— se cobra
aquí su caso más extremo: la ETIQUETA da 83.233 y el VOCABULARIO DE PRÁCTICA da 7. Factor 11.890×.**

## 2026-12-17 — pasada 75: el buscador recomendó primero el agente PEOR licenciado del censo, y «open source» era una afirmación de su README

**Censo de agentes de viaje, 11 candidatos, denominador y unidad (repositorios) declarados:** 2 **no existen**
(`carlyrichmond/context-engineering-travel-planner`, `minical/minical` — ambas puertas de acuerdo, no se
escriben), 1 dio **422 en la API y resultó VIVO** por `ls-remote` (`yealexchen/flyai`), 9 filas reales.

🥇 **EL HALLAZGO SEMANAL ES UNA DISCREPANCIA ENTRE LA WEB Y LOS BYTES.** `yealexchen/flyai` fue el **primer
resultado** de la consulta genérica y la fuente lo describió como *«fully open source under the MIT license»*.
**No tiene fichero de licencia bajo 6 nombres en `main` ni en `master`.** De las 9 filas reales del censo,
**5 no tienen fichero y 1 es CC BY-NC-ND 4.0** (`szilrdmate/voyagio`, 17.528 B leídos: NonCommercial **y**
NoDerivatives) ⇒ **6 de 9 agentes de viaje NO son incorporables hoy.**

📌 **Lo nuevo no es que haya repos sin licencia —eso ya es constante de flota— sino que el CANAL DE
DESCUBRIMIENTO está sesgado en contra del dato legal: el buscador premia el README, y el README es
exactamente el locus que miente.** El único agente del censo que habla una **norma** en vez de una API de OTA
(`i2oss/s1000d-mcp`, MIT por bytes) apareció **último** y con 1★.

**Lo mejor incorporable de la semana, por si el encargo entra mañana:** `virajmishra1/wander-agent`
(**MIT** 1.069 B → 1.020 B `fe2a9817987f`, 66 herramientas MCP, push 2026-10-04) como **pieza**, y
`nirbar1985/ai-travel-agent` (**MIT**, 813★) como referencia de arquitectura LangGraph. **Lo más fresco
—`shuji-bonji/s1000d-stack`, empujado el 2026-12-14, hace tres días— es legalmente inservible hoy** por no
tener fichero, y es el que más conviene vigilar: si su dueño añade licencia permisiva, pasa a ser el puente
MCP↔S1000D de referencia.

## 2026-12-16 — pasada 74: la señal *ex ante* que la 73 nominó NO EXISTE para este dueño, y la causa no es que sea débil sino que **11 de 12 primeros commits son un formulario web**

**La 73 nominó la ley:** *¿existe una señal legible el día de publicar, antes de que se acumule actividad, que
distinga un repositorio que su dueño **hace funcionar** de uno que meramente **publicó**?* Tres hipótesis:
**(H1)** aparato operativo al nacer · **(H2)** dependencia entrante del propio dueño · **(H3)** no hay señal.

**Gana (H3), y por una razón que (H3) no daba.** (H3) decía *«ambas señales correlacionan con la actividad
porque SON la actividad»*. Lo medido es más simple y más duro: **la variable independiente no tiene varianza
que leer.** Sobre la cohorte declarada antes de mirar —`org:aixm`, creados ≥ 2019-11-01, **n = 12**, porque
GitHub Actions llegó a disponibilidad general el **2019-11-13** y comparar «¿traía CI?» entre 2015 y 2025
**mide ÉPOCA y no aparato**— el primer árbol es:

| Primer commit contiene | Repositorios | Destino |
| --- | --- | --- |
| sólo `LICENSE` | 5 | 5 LARGO |
| `LICENSE` + `README.md` | 5 | 2 LARGO · 3 **CORTO** |
| sólo `README.md` | 1 | 1 LARGO |
| **aparato real** (`build.gradle.kts`, wrapper Gradle, `.gitignore`, 13 fuentes Kotlin, `feature.properties`) | **1** | 1 LARGO |

🥇🥇🥇 **`74-P1` REFUTADA, y la refutación es el hallazgo.** Tasa de aparato-al-nacer: **LARGO 1/9 = 11,1 %**
contra **CORTO 0/3 = 0 %**. La razón predicha (**≥2×**) es una **división por cero** y se publica como
**indefinida**, ni «∞» ni «2×» — **la rama indecidible se pre-declaró en el sobre exactamente para este caso y
disparó.** 📌 **Lo que no se puede medir con 0 en el denominador no se redondea: se declara.**

🥇🥇🥇 **Y el hallazgo vendible: el primer commit de 11 de 12 repositorios es el que deja el formulario web de
GitHub** al marcar *«Initialize this repository with a README / Choose a license»*. **Publicar, para este
organismo, no es un acto de ingeniería sino un trámite** — por eso una auditoría *ex ante* del día 1 lee un
formulario, no un sistema. **A un cliente que pregunta «¿puedo depender de esto?» no se le puede contestar el
día 1 por el repositorio; hay que contestarle por el CONTRATO DE SOPORTE.** Ésa era la recomendación
conservadora que la 73 dejó como alternativa, y **esta pasada la convierte en la única defendible.**

🥇🥇 **`74-P2` FALLA y su fallo aprieta la conclusión en vez de aflojarla.** La celda (d) nombrada por
adelantado era *«un repositorio que trae despliegue y CI al nacer y aun así muere»*. **No aparece: 0 de 3
CORTO traen aparato.** Pero **tampoco aparece el contrario** — y sin varianza en ninguno de los dos brazos,
**(H1) no queda acotada: queda SIN PODER SER PUESTA A PRUEBA sobre este dueño.**

🥇🥇 **`74-P9` ACIERTA al máximo y es la razón por la que nada de lo anterior se generaliza:
11 de los 12 primeros commits los firma EL MISMO CORREO** — `eduard.porosnicu@eurocontrol.int`. La rama (g)
se declaró en el sobre («es previsible que compartan committers y entonces el aparato mide **el hábito de una
persona**») y **cobró entera**. 🔴 **Esta pasada no midió el comportamiento de los organismos oficiales: midió
el ritual de publicación de UNA PERSONA en UNA organización.** Se dice aquí, arriba, y no en una nota al pie.

🥇🥇 **`74-P4` ACIERTA: (H2) también falla, y falla por una razón estructural que conviene nombrar.**
**0 de 12** repositorios son importados por otro repositorio del mismo dueño. `search/code` **funcionó (0 HTTP
403)** y devolvió: `org:aixm uuidsubst` **13 hits, los 13 dentro del propio `UUIDSubstitution`** (su propia
ruta de paquete `com.solitec.aixm.uuidsubst`); `org:aixm Donlon_2025` **1 hit, su propio README**;
`org:aixm mapping_52_511` **0**. 🔴 **El único hit CRUZADO es un FALSO POSITIVO del censo:**
`aixm/UML-to-XSD-scripts` casa *«browser»* dentro de **un JRE empaquetado y cometido al repositorio**
(`Application/jre/lib/deploy/jqs/ff/chrome.manifest`, `Application/jre/lib/meta-index`) — es el manifiesto de
Firefox dentro de un runtime de Java, **no una dependencia de `aixm/browser`**. 📌 **`org:aixm` no es un
sistema con partes: es un ESTANTE DE PUBLICACIÓN. Nada de dentro importa nada de dentro.**

🔴 **Y un hallazgo lateral que vale una fila de riesgo: hay un runtime de Java COMETIDO dentro de un
repositorio de EUROCONTROL** (`UML-to-XSD-scripts`, insignia `NOASSERTION`). Un cliente que clone eso se lleva
un JRE de terceros con su propia licencia dentro del árbol. **No se auditó qué JRE es: se declara el hecho y
se marca como pendiente.**

### Marcador del sobre `74`, publicado entero

**6 aciertos · 3 refutadas/falladas · 1 no medible declarada como tal.** 🔴 **Las tres que caen valen más que
las seis que aciertan, porque las tres caen sobre la PREGUNTA, no sobre el dato:** `74-P1` (la señal no
existe porque no hay varianza), `74-P2` (la celda (d) no aparece **y su contraria tampoco**) y `74-P7` (el
«volcado sin aparato» que predije **no existe**: el único nacimiento de ≥20 ficheros es, al contrario, **el
más rico en aparato de los doce**). **Predije que un árbol grande sería un vertedero y resultó ser lo único
parecido a un sistema en toda la cohorte.**

`74-P8` **NO MEDIBLE y se declara**: la región de los 3 repositorios FIXM no es asignable porque
`gh api users/{login}` sigue denegado (**novena pasada**). **No se les atribuye región, y el brazo del plano
queda sin ubicar.**


## 2026-12-14 — pasada 73: la agencia SÍ publicó su adaptador, y es el repositorio más muerto del plano

**Lo nuevo de la semana no es un agente de viaje: es la respuesta medida a la pregunta que la pasada 72 dejó
abierta.** La 72 nominó la ley —*cuando el organismo oficial publica su propio adaptador donde ya publicaban
terceros, ¿los desplaza (H1), los complementa (H2) o no causó nada (H3)?*— y nombró tres hipótesis. **El plano
de DATEX II contesta que las tres están MAL PLANTEADAS**, y lo contesta con dos repositorios oficiales de la
misma región:

| Repositorio OFICIAL | Agencia | Licencia por bytes | `git log` | Estado |
| --- | --- | --- | --- | --- |
| [`vegvesen/datex-client`](https://github.com/vegvesen/datex-client) | **Statens vegvesen** (Noruega) | MIT, 1.073 B / `423a697fe094` | 2019-10-29 → 2021-08-19 | 🔴 **muerto**, 18 commits, 2★ |
| [`tmfg/digitraffic-road`](https://github.com/tmfg/digitraffic-road) | **Fintraffic** (Finlandia) | EUPL-1.2, 13.827 B / `6fc9e709ccbf` | 2016-01-25 → **2026-12-11** | 🥇 **vivo**, **5.083 commits** |

🥇🥇 **La firma de agencia no predice nada. Lo que predice es si el repositorio SOSTIENE CARGA para quien lo
publica.** El de Noruega era una biblioteca de conveniencia; el de Finlandia **es el servicio nacional de dato
vial funcionando**. Misma región, misma norma, misma década, resultado opuesto.

**Los agentes nuevos de la semana, todos posteriores a la entrada oficial y todos de gente distinta a la de la
ola anterior:**

| Agente | Licencia (bytes) | Primer commit | Qué aporta |
| --- | --- | --- | --- |
| [`malkreide/swiss-road-mobility-mcp`](https://github.com/malkreide/swiss-road-mobility-mcp) | MIT, 1.069 B / `ac1fc40e61a6` | 2026-03-04 | **MCP** sobre tráfico DATEX II suizo, recarga y aforos — 344 commits |
| [`Graphmasters/nap-roadworks-viewer`](https://github.com/Graphmasters/nap-roadworks-viewer) | Apache-2.0, 11.358 B / `cfc7749b96f6` | 2026-11-09 | lee *feeds* DATEX II **de los NAP** en el navegador, sin servidor |
| [`juherr/datex4j`](https://github.com/juherr/datex4j) | Apache-2.0, 11.357 B / `c71d239df917` | 2026-07-23 | el *toolkit* Java que faltaba para v2 **y** v3 |
| [`KFergusonUK/StreetWorks-SDK`](https://github.com/KFergusonUK/StreetWorks-SDK) | MIT, 1.071 B / `65814b6403c1` | 2026-07-02 | obras de vía pública de las cuatro naciones del RU en un modelo |
| [`ai4mobility/WZDx-Tools`](https://github.com/ai4mobility/WZDx-Tools) | MIT, 1.082 B / `57a9b5634f13` | 2026-11-06 | el equivalente norteamericano, sobre WZDx |

🥇 **El dato de tendencia que vale la diapositiva: las dos olas de terceros de este plano NO COMPARTEN UNA SOLA
PERSONA.** La ola 1 (2014-09-12 → 2022-12-13, **15 repositorios**) está **muerta al 100 %: 0 de 15 tienen un
solo commit posterior al 2023-06-07**, fecha en que el organismo de normalización publicó su primer
repositorio. La ola 2 (2025-02-19 → hoy, **10 repositorios**) está **viva** y la firman dueños completamente
distintos. **El organismo oficial no desplazó a nadie: publicó sobre un cementerio, y el ecosistema que hay hoy
volvió a sembrarse solo, después.**

🔴 **Y el aviso de compra, medido:** el **modelo UML oficial de DATEX II no tiene fichero de licencia**
([`DATEX-II-EU/datexiimodel`](https://github.com/DATEX-II-EU/datexiimodel) y
[`DATEX-II-EU/Extensions`](https://github.com/DATEX-II-EU/Extensions), **sin blob**, comprobado por
`git ls-tree`). El artefacto normativo sobre el que se construiría es **el único del plano que no se puede
importar con seguridad**. En North America pasa justo lo contrario:
[`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) publica la especificación **bajo CC0-1.0**
(7.048 B / `a2010f343487`) y tiene **113★**, más que todo el plano DATEX II junto.

## 2026-12-14 — pasada 72: la agencia que publica el agente se lleva 10× las estrellas, y LATAM no tiene ninguna

**Lo nuevo de la semana no es un agente de viaje: es QUIÉN firma el agente de dato oficial.** La pasada 71
nominó la ley —*cuando el regulador exige un formato y el ecosistema consume otro, ¿quién publica la proyección
que sí se consume?*— y esta pasada la mide en la **estadística europea de turismo del Reglamento (UE) 692/2011**,
un plano virgen (`SDMX` **0**, `JSON-stat` **0**, `692/2011` **0**, `tourism statistics` **0** en 71 pasadas).

🥇🥇 **El hallazgo que vale la diapositiva: en la capa de AGENTE sobre estadística oficial, los dos primeros
puestos del mundo los firman las PROPIAS AGENCIAS, y les sacan un orden de magnitud a todos los terceros.**

| Agente | ★ | Licencia (blob leído) | Quién lo firma | Región |
| --- | --- | --- | --- | --- |
| [`es-ine/mcp`](https://github.com/es-ine/mcp) | **316** | **EUPL-1.2** (`LICENSE.md`, 14.167 B / `21c8059361fd`) | 🥇 **el INE español, la agencia misma** | EMEA |
| [`uscensusbureau/us-census-bureau-data-api-mcp`](https://github.com/uscensusbureau/us-census-bureau-data-api-mcp) | **109** | **CC0-1.0** (`LICENSE`, 7.047 B / `6d489af62926`) | 🥇 **el U.S. Census Bureau, la agencia misma** | North America |
| [`hanlulong/openecon-data`](https://github.com/hanlulong/openecon-data) | 102 | **AGPL-3.0** (insignia) | tercero privado — ⛔ copyleft de red, no importar | Global |
| [`bruno-portfolio/agrobr-mcp`](https://github.com/bruno-portfolio/agrobr-mcp) | 32 | MIT (insignia) | tercero privado | LATAM |
| [`ondata/istat_mcp_server`](https://github.com/ondata/istat_mcp_server) | 24 | **MIT** (`LICENSE.txt`, 1.072 B / `c13d24309b22`) | tercero (asociación `ondata`) | EMEA |
| [`MeluS/como-va-espana-mcp`](https://github.com/MeluS/como-va-espana-mcp) | 20 | **CC-BY-4.0** (insignia) | tercero privado | EMEA |
| [`SidneyBissoli/ibge-br-mcp`](https://github.com/SidneyBissoli/ibge-br-mcp) | 16 | **MIT** (`LICENSE`, 1.087 B / `e850bd7b908d`) | tercero privado | LATAM |
| [`ano-kuhanathan/eurostat-mcp`](https://github.com/ano-kuhanathan/eurostat-mcp) | 11 | MIT (insignia) | tercero privado | EMEA |
| [`cyanheads/eurostat-mcp-server`](https://github.com/cyanheads/eurostat-mcp-server) | 11 | Apache-2.0 (insignia) | tercero privado | EMEA |
| [`abenassi/argentina-data-mcp`](https://github.com/abenassi/argentina-data-mcp) | 9 | `NOASSERTION` (insignia) | tercero privado | LATAM |
| [`Aryan-Jhaveri/mcp-statcan`](https://github.com/Aryan-Jhaveri/mcp-statcan) | 8 | MIT (insignia) | tercero privado | North America |
| [`cyanheads/oecd-mcp-server`](https://github.com/cyanheads/oecd-mcp-server) | 5 | Apache-2.0 (insignia) | tercero privado | Global |
| [`J-King-Dottie/australian-public-data-mcp`](https://github.com/J-King-Dottie/australian-public-data-mcp) | 5 | 🔴 **SIN FICHERO DE LICENCIA** (árbol leído) | tercero privado | APAC |

**13 filas, 13 repositorios reales, 13 `git ls-remote` vivos antes de escribir la tabla.**

🥇 **El reparto por región, que es lo que esta pasada añade y no se promedia (rama (b) del sobre):** EMEA y
North America tienen **agente firmado por la agencia**; **APAC sólo tiene terceros, y el único que hay no trae
licencia**; **LATAM tiene 80 repositorios de agente de dato oficial —`mcp ibge` 55, `mcp inegi` 14,
`mcp indec argentina` 11— y CERO firmados por una agencia**, con techo de **32★** frente a los **316★** de
EMEA.

🔴 **Y el control intra-regulador, dentro de la propia región, mata la explicación fácil:** la API de la
agencia brasileña, `apisidra.ibge.gov.br`, aparece en **2.356 ficheros de código** en GitHub — **más que
Statistics Canada (1.284) y más que el e-Stat japonés (1.116)**. **LATAM es la SEGUNDA región del mundo por
consumo del dato de su propia agencia y la ÚLTIMA por publicación oficial del adaptador.** No es capacidad, no
es idioma y no es cultura de dato abierto: **es que la agencia no firma.**

⚠️ **Para una propuesta de cliente eso se traduce en una frase: en EMEA y Norteamérica el adaptador de dato
oficial tiene dueño institucional y licencia pública; en LATAM y APAC el adaptador es de un particular, y en
APAC ni siquiera tiene licencia.** Donde no firma la agencia, la continuidad del adaptador es un riesgo del
proyecto, no del proveedor del dato — que es exactamente la hipótesis **(H3)** que el sobre predijo como
*«vendible: internalizar el traductor»*.

## 2026-12-14 — pasada 71: el agente de meteorología aeronáutica consume el formato que la norma NO define

**Lo nuevo de la semana no es un agente: es que los agentes de este plano eligieron formato, y eligieron el
único de los cuatro que ninguna norma menciona.** La pasada 70 nominó la ley —*cuando un emisor publica el
mismo dato en dos formatos de distinta expresividad de tipos, ¿cuál se vuelve el contrato de facto?*— y esta
pasada la mide en la meteorología aeronáutica de la OMM/OACI, donde el **Anexo 3 exige IWXXM (XML/GML tipado)
desde noviembre de 2020**.

**Medido en el código de los servidores MCP, no en su README:**

| Servidor MCP | ★ | Licencia (blob leído) | Lo que pide por el cable |
| --- | --- | --- | --- |
| [cyanheads/aviation-weather-mcp-server](https://github.com/cyanheads/aviation-weather-mcp-server) | 5 | Apache-2.0 (11.317 B / `7915fc5b0477`) | `&format=json` en METAR y TAF |
| [zealoushacker/aviation-weather-mcp](https://github.com/zealoushacker/aviation-weather-mcp) | 7 | MIT (1.066 B / `550d912edbd8`) | `format: 'json'` cinco veces |

🥇🥇 **De los 26 repositorios del token `metar mcp`, CERO consumen IWXXM.** Seis años de obligación normativa y
la capa agéntica entera se construyó sobre una **proyección JSON que publica una agencia nacional** y que no
está en la norma.

🥇 **Para vender esto en una sala:** *«El regulador obligó a XML tipado en 2020. En toda GitHub hay 34
repositorios de ese formato, 9 de ellos traductores y ninguna aplicación con una sola estrella. Los agentes de
IA piden JSON. El contrato de facto de este dato no lo fija la norma: lo fija quien publica el endpoint más
barato de consumir.»*

⚠️ **Y el riesgo que viene con el regalo:** `zealoushacker/aviation-weather-mcp` ofrece al agente
`format?: 'raw' | 'decoded'` mientras fija `format: 'json'` en la llamada HTTP
(`src/services/aviationWeather.ts:67,103` contra `:80,116,144,174,405`). **Al agente se le ofrece presentación;
el formato de contrato ya lo decidió el autor del servidor.** Para un encargo eso es una dependencia heredada
que el API del cliente no menciona en ninguna parte.

🔴 **Lo que ningún agente de este plano resuelve: el SIGNIFICADO.** Cinco analizadores de TAC ponen el token
`CAVOK` en cinco sitios distintos —un regex, la visibilidad, un booleano, una capa de nubes y un literal
opcional— y uno de ellos guarda **la cadena `'>10000'` en un campo `distance` cuya unidad es metros**. **Dos
agentes «equivalentes» pueden devolver techos de nubes distintos para el mismo parte sin que ninguno falle.**
Detalle completo en `intel/trends.md` §535.

**Agentes nuevos verificados esta semana** (URL con `git ls-remote`, licencia por blob):
[Perufitlife/aviation-mcp](https://github.com/Perufitlife/aviation-mcp) MIT 3★ ·
[tfraudet/metar-mcp-server](https://github.com/tfraudet/metar-mcp-server) MIT 1★ ·
[daedalus/mcp-metar](https://github.com/daedalus/mcp-metar) MIT 0★ ·
[shlomsh/hermes-travel-skills](https://github.com/shlomsh/hermes-travel-skills) MIT 13★ ·
[VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) MIT 10★ ·
[dungnotnull/flight-plan-aviation-ops-agent-skill](https://github.com/dungnotnull/flight-plan-aviation-ops-agent-skill)
MIT 4★ · 🔴 [mariow/aviation-weather-mcp](https://github.com/mariow/aviation-weather-mcp) 4★ **sin fichero de
licencia, verificado con `git ls-tree`**.

## 2026-12-14 — pasada 70: el agente no se rompe con el cambio de tipo — CONTESTA QUE NO Y SIGUE

**Lo nuevo de la semana tampoco es un agente: es que medimos qué le pasa a un consumidor cuando el emisor
cambia el TIPO de un campo, y la respuesta desmonta la intuición con la que se vende la observabilidad.** La
pasada 69 midió que un emisor de micromovilidad cerró una elección de clave **cambiando `name` de texto a
`Array<Localized String>`**, y nominó la ley: *cuando un emisor cambia el TIPO de un campo —no su nombre ni su
valor—, ¿qué les pasa a los consumidores y cuántos se enteran?* Esta pasada la contesta en **ADS-B**, sobre el
campo `alt_baro` de `aircraft.json`, que es **`number` o la cadena `"ground"`**.

🥇🥇 **El resultado, verificado ejecutando sólo JavaScript escrito por mí (cero código de terceros, 26.ª
pasada):** un agente en lenguaje dinámico que compare altitudes **no lanza ninguna excepción**.

| Operación sobre el valor `"ground"` | Resultado real | Lo que un equipo cree que pasa |
| --- | --- | --- |
| `"ground" < 8000` | **`false`** | que peta |
| `"ground" > 8000` | **`false`** | que peta |
| `"ground" + 200000` | **`"ground200000"`** | que suma |
| `("ground"/500).toFixed(0)` | **`NaN`** | que peta |

🔴 **Las dos primeras filas son la noticia: el MISMO valor contesta `false` a la comparación Y a su contraria.**
Un filtro *«aviones por debajo de 8.000 pies»* y un filtro *«por encima de 8.000 pies»* **excluyen los dos al
avión en tierra**, sin un solo registro en el log. 🥇 **Un cambio de tipo en un lenguaje dinámico no produce una
caída: produce una RESPUESTA SILENCIOSAMENTE FALSA, y la observabilidad por errores no la ve nunca porque no
hay error que ver.**

**Qué significa para quien compone agentes de viaje.** El patrón *«el agente lee un feed del operador y razona
sobre números»* es el patrón DOMINANTE de este vertical —horario, altitud, precio, disponibilidad, ocupación—.
🔧 **La compuerta que hay que montar no es un validador de esquema: un `number | string` pasa cualquier
validador laxo. Es una ASERCIÓN DE TIPO EN LA FRONTERA DE INGESTA, antes de que el valor entre al razonador.**
Véase `compose/patterns.md`, **Patrón 81**.

**Y el plano de agentes de viaje propiamente dicho, censado esta pasada por estrellas:** 14 agentes y skills
reales, **10 MIT y 1 Apache-2.0** —el detalle con licencia, lenguaje y rama está en `agents/top.md`—. Lo que
mueve la aguja de la semana:

- 🥇 **[`Trip-com-Group/trip-deals-plugin`](https://github.com/Trip-com-Group/trip-deals-plugin)** (**134★**,
  **Apache-2.0**, empuje **2026-12-14**): **una OTA real publicando su propio plugin de agente** para hotel y
  vuelo, bajo *Agent Plugins v1*. **No es un demo de un particular: es inventario abriéndose a agentes de
  terceros con licencia permisiva.** Es el movimiento estructural de la semana en APAC.
- **[`tourmind-com/Tourmind-Booking-Skills`](https://github.com/tourmind-com/Tourmind-Booking-Skills)**
  (**2.447★**, **MIT**, blob **1.065 B / `f7b70afaf3b7`**): skills de reserva de hotel y vuelo de extremo a
  extremo. **La pieza más estrellada del plano que de verdad se puede embeber.**
- ⚠️ **[`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG)** (**2.334★**): la insignia dice `NOASSERTION`; el
  blob dice **MIT + «COMMERCIAL USE ADDENDUM» con 1 % del valor de la reserva (mínimo 1 USD) por Stripe
  Connect**. 🥇 **Tercera dirección de `NOASSERTION` que esta flota documenta, y es nueva: ni permisiva
  escondida ni restrictiva disfrazada, sino PERMISIVA CON UNA PETICIÓN COMERCIAL.** La concesión es MIT de
  verdad; la petición no es una condición. **Pero un entregable que lo lleve abre una conversación de ingresos
  que la insignia no anunciaba.** El delator es la LONGITUD: un «MIT» de **2.173 B** es MIT y algo más.
- 🔴 **[`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl)** (**102★**, Go, insignia `NOASSERTION`):
  el blob es **PolyForm Noncommercial 1.0.0** (**4.623 B / `26d46f7a8aca`**). **Prohíbe el uso comercial. No
  entra en ningún encargo.** Se lista precisamente para que nadie lo proponga.

🔧 **La regla de la semana, y se aplica a los cuatro de arriba: en este vertical la insignia de licencia acertó
en 10 de 14 y falló en los 4 que más estrellas tienen de su grupo. Léase el blob de todo lo que se vaya a
proponer a un cliente, y mírese primero la LONGITUD.**

## 2026-12-14 — pasada 69 (plano de la IDENTIDAD, nivel ESTACIÓN): el agente que resuelve una parada no elige la clave — el emisor se la quita

**Lo nuevo de la semana vuelve a no ser un agente: es que la elección de clave que creíamos del consumidor
resultó FORECLUIDA POR EL TIPO DE DATO del emisor.** La pasada 68 midió el re-claveo del padrón aeroportuario
y nominó la ley: *cuando un emisor publica a la vez una clave sustituta estable y un identificador legible
mutable, ¿por cuál indexan los consumidores?* Esta pasada la contesta en micromovilidad, sobre
[`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) (**rama por defecto `master`**, licencia
**CC-BY 3.0 Unported** leída por bytes, 19.467 B / `e6bc9e9c4747`) y **9 consumidores leídos por árbol**.

**La especificación es normativa y lo dice en una sola frase** (`gbfs.md`, 130.028 B / `bf9af6a90c96`, línea
214): un `ID` *«MUST be persistent for a given entity (station, plan, etc.). An exception is `vehicle_id`,
which MUST NOT be persistent between rentals for privacy reasons»* **(as of v2.0)**.

| Nivel de entidad del emisor | Clave que publica | ¿Hay sustituta estable? | Qué hace el consumidor |
| --- | --- | --- | --- |
| Feed (`gbfs.json`) | `feeds[].name` | 🔴 no, la clave **es** el nombre | indexa por nombre, obligado |
| Sistema (`systems.csv`) | `System ID` = slug legible | 🔴 no — **7 de 1.289 filas son numéricas**, 1.088 traen minúsculas | indexa por el slug |
| Estación (`station_information.json`) | `station_id` **MUST be persistent** + `name` | ✅ sí | **5 de 5 indexan por `station_id`** |
| Vehículo (`vehicle_status.json`) | `vehicle_id` **MUST NOT be persistent** | ⛔ prohibida por privacidad | no puede indexar |

🥇 **El hallazgo central (`R69-2`): el emisor no CONVENCIÓ a nadie documentando la clave estable — eliminó la
alternativa.** A partir de **v3.0**, `stations[].name` dejó de ser texto y pasó a ser
`Array<Localized String>`: **no se puede indexar por un array de objetos**. La elección que la nominación daba
por hecha **no la toma el consumidor**: se la quitó el sistema de tipos. Por eso **ningún** consumidor del
censo indexa estaciones por el campo legible — y por eso el contraste H1/H2/H3 **no se puede decidir** en esta
población (rama **(e)** pre-declarada, obligación 4: *la variable no varía*).

🥇🥇 **Pero sí varía — entre FRONTERAS, no entre consumidores.** El mismo repositorio usa tres claves distintas
en tres sitios, y ésa es la respuesta útil para quien construya un agente de viaje:

| Frontera dentro de UN consumidor | Clave que gana | Medido en |
| --- | --- | --- |
| Interior (índice en memoria, `JOIN` propio) | ✅ `station_id`, la sustituta | `cascadiacollections/citibike` `src/citibike.ts:1053,1235`; `jacobsjunction/CaBi` `analyze_hourly_station_data.py:117` |
| Cruce con dato de TERCEROS | 🔴 `short_name`, el legible | `jacobsjunction/CaBi` `create_main_dataset_by_population.py:102-104` |
| Salida pública a sus propios usuarios | 🔴 **id numérico LEGADO de GBFS 2.x** | `cascadiacollections/citibike` `src/citibike.ts:1247` |

🔴 **Y la contaminación es INVISIBLE en el esquema de salida.** `CaBi` lee `stations_by_location.csv` por
`short_name` y acto seguido hace `.rename(columns={'short_name':'start_station_id'})`: **la columna se llama
`start_station_id` y contiene valores de `short_name`**. Quien audite el esquema aguas abajo lee el nombre de
la clave sustituta y está mirando el campo legible. **Nadie puede detectar esto leyendo tablas; hay que leer
el `rename`.**

**Agentes y skills de viaje medidos este ciclo** (estrellas y licencia por `search/repositories` con el
calificador `repo:`, existencia por `git ls-remote`):

| Agente / skill | Repo | ★ | Licencia | Qué hace |
| --- | --- | --- | --- | --- |
| flyai skill (Fliggy / Alibaba) | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **1.315** | **MIT** | skill de reserva de viaje para flujos de agente |
| JourniOne Planning Skills | [`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | **1.213** | **MIT** | ruta día a día + diario de viaje compartible, engancha hotel y vuelo |
| GoTry | [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | **317** | **MIT** | agente de viaje «de salida a salida» (plugin dsh) |
| Yuntu | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **54** | **MIT** | motor de planificación con ruta determinista y POI verificados |
| trip-optimizer | [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | **36** | ✅ **MIT** (`master/package.json`) | optimiza planes con el patrón autoresearch — **MIT por manifiesto, sin aviso de copyright** (🔧 corregido pasada 118) |

🥇 **`R69-8`, inversión regional medida y no opinada: el tier de AGENTES de viaje es de APAC; el tier de DATO
de viaje es de EMEA.** Cuatro de los cinco agentes de arriba son de China/Alibaba (**2.899★ sumados, 4/4 MIT**),
mientras que en el padrón del emisor **EMEA son 1.054 de 1.289 sistemas (81,8 %)**, con **FR 280 · DE 191 ·
NO 88 · ES 63**. **Dos planos, dos regiones, y un encargo que los necesita a los dos.**

⚠️ **Lo que NO se midió y se declara:** los 9 consumidores son **leídos por árbol, no un total**; de los 9
ficheros que publica el emisor sólo se midieron `systems.csv` y `gbfs.md` por contenido; y `station_status`
real no se descargó de ningún operador (cero código de terceros ejecutado — **29.ª pasada consecutiva**).

## 2026-12-14 — pasada 68 (plano de la IDENTIDAD): el padrón que todos los agentes usan REASIGNA sus claves, y el derivado más usado borra la columna que lo delata

**Lo nuevo de la semana no es un agente: es el suelo que pisan todos.** Cualquier agente de viaje que
resuelva un código de aeropuerto se apoya en un padrón de referencia. Esta pasada midió el segundo emisor de
ese padrón —[`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data),
**543★, Unlicense leída por bytes, volcado DIARIO, 1.842 commits**— y encontró algo que ninguna insignia,
ningún `README` y ningún campo «última sincronización» puede mostrar.

| Suceso medido en el emisor (ventana de 1 año) | Cuántos | ¿Lo ve un consumidor que indexa por `ident`? |
| --- | --- | --- |
| Altas reales (`id` nuevo) | **2.870** | ✅ sí |
| Bajas reales (`id` desaparecido) | **69** | ✅ sí |
| Cierres en sitio (`type` → `closed`) | **710** | ⚠️ sólo si mira el campo |
| 🔴 **RE-CLAVE** (mismo `id`, `ident` distinto) | **6.288** | 🔴 **lo cuenta como 6.288 bajas + 6.288 altas FALSAS** |
| 🔴🔴 **REUTILIZACIÓN de clave** (mismo `ident`, `id` distinto) | **77** | 🔴🔴 **NO LO VE EN ABSOLUTO** |

🥇🥇 **`0MN8` era *Keller Airport* en 2024 y hoy es *Fagen Field*, a 40 km. `id=7337` frente a `id=605994`.
De los 77 casos, 0 conservan el `id` y 0 conservan el nombre.** Para un agente que cachee «aeropuerto
`0MN8`», el `JOIN` sigue resolviendo, el recuento de filas no se mueve y **la respuesta cambia de aeropuerto
en silencio**. **Es el único de los cinco sucesos que no detecta ni un diff de claves ni el `Patrón 76`.**

🔴 **Y el cierre, que es lo que hay que decir en una conversación de cliente:**
[`datasets/airport-codes`](https://github.com/datasets/airport-codes) (**385★, 103 forks**), el derivado más
usado de este emisor, **elimina la columna `id` por diseño declarado**. **La única columna que detecta la
reutilización de clave es exactamente la que borra el derivado más forkeado del plano.** Quien se alimente de
ahí no puede detectarlo nunca — ni él, ni sus 103 forks.

**El plano de consumidores, con la licencia leída del blob y el mecanismo leído del script:**

| Repo | ★ | Insignia | Licencia **del blob** | Mecanismo | Apto |
| --- | --- | --- | --- | --- | --- |
| [`junzis/pyModeS`](https://github.com/junzis/pyModeS) | 678 | `GPL-3.0` | **GPL-3.0** (35.140 B) | regenera entero + **filtra** | ⚠️ el dato sí, **el fichero no** |
| [`datasets/airport-codes`](https://github.com/datasets/airport-codes) | 385 | `NONE` | 🔴 **sin fichero** (`ODC-PDDL-1.0` en `datapackage.json`) | sustituye entero cada noche | ⚠️ dato sí, repo sin licencia |
| [`theqkash/esp32flight`](https://github.com/theqkash/esp32flight) | 235 | `MIT` | **MIT** (1.081 B) | `curl` entero + **filtra** | ✅ sí |
| [`mborsetti/airportsdata`](https://github.com/mborsetti/airportsdata) | 176 | 🔴 **`NOASSERTION`** | **MIT** (1.191 B) | **no declara al emisor** — es un CONTROL | ✅ sí |
| [`wiedehopf/tar1090-db`](https://github.com/wiedehopf/tar1090-db) | 82 | `NONE` | 🔴 **sin fichero** | `wget` entero | 🔴 no |
| [`yenbuilds/flightfabric-desktop`](https://github.com/yenbuilds/flightfabric-desktop) | 1 | `AGPL-3.0` | **AGPL-3.0** (34.523 B) | sincroniza 6 ficheros | ⚠️ copyleft de red |

🔴 **NOVENA causa de desacuerdo insignia/blob de la flota, y TERCERA forma distinta de `NOASSERTION`:**
`mborsetti/airportsdata` luce `NOASSERTION` y su blob es **MIT íntegra** — lo único no canónico es el título,
*«The MIT License (MIT)»*. **Las tres causas piden respuestas distintas** (prohibición expresa en la 67, aviso
propietario en `retail` 54, y ahora una MIT perfectamente usable). **Léase el blob, en las dos direcciones.**

🥇 **La buena noticia, y es la prescripción de la pasada 67 cumplida por un desconocido:**
`yenbuilds/flightfabric-desktop` —**1★**— shipea un `OURAIRPORTS-DATA-LICENSE.txt` propio (1.116 B) que
**nombra el instrumento exacto, enlaza el blob del emisor y lista los seis ficheros que usa**. `R67-6` dijo
que *«un término que vive sólo en un README no sobrevive a la vendorización»*; este emisor pone el `LICENSE`
junto al dato y **2 de 2 consumidores que mencionan permisos nombran una dedicación al dominio público**.
**La forma de publicar del emisor predice el cumplimiento aguas abajo.**

🔧 **Lo que se lleva un estudio:** el valor no está en el agente, está en **la compuerta de identidad** bajo
él (`Patrón 77`). Y la primera pregunta de cualquier due diligence de dato de referencia es una sola:
**¿mi fuente me entrega la clave sustituta del emisor, o sólo la legible?**

**Cero código de terceros ejecutado: 29.ª pasada consecutiva, es política.** Los 8 repositorios verificados
vivos con `git ls-remote --symref` (obligación 17).
## 2026-12-14 — pasada 67 (plano de la VENDORIZACIÓN): el agente MCP de viaje más estrellado NO SE PUEDE USAR, y la insignia no lo dice

**Lo nuevo de la semana, y es un veto, no un matiz.** El plano de agentes MCP de viaje se midió por bytes,
no por insignia (obligación 10, **décima pasada consecutiva que caza algo**). El resultado ordena la tabla:

| Agente | ★ | Insignia GitHub | **Licencia LEÍDA DEL BLOB** | ¿Globant puede construir encima? |
| --- | --- | --- | --- | --- |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | **102** | `NOASSERTION` | 🔴 **PolyForm Noncommercial 1.0.0** — `LICENSE` de **4.623 B**, `sha256₂₄ 26d46f7a8acabe04f413dae0` | 🔴 **NO. Prohibición de uso comercial** |
| [`skarlekar/mcp_travelassistant`](https://github.com/skarlekar/mcp_travelassistant) | 63 | `MIT` | MIT | ✅ sí |
| [`prakashsanker/flights-mcp-server`](https://github.com/prakashsanker/flights-mcp-server) | 9 | `NONE` | sin fichero de licencia | 🔴 no, sin permiso expreso |
| [`tanayshah11/travel-mcp-server`](https://github.com/tanayshah11/travel-mcp-server) | 5 | `NONE` | sin fichero de licencia | 🔴 no |
| [`Spoofkapoof/travel-mcp-server`](https://github.com/Spoofkapoof/travel-mcp-server) | 4 | `MIT` | MIT | ✅ sí |
| [`ppiova/TravelMCP`](https://github.com/ppiova/TravelMCP) | 3 | `NONE` | sin fichero de licencia | 🔴 no (además, datos de muestra y reserva simulada) |
| [`stevenmichiels/travel-mcp`](https://github.com/stevenmichiels/travel-mcp) | 0 | `MIT` | MIT | ⚠️ sí, pero el propio repo se declara *«snapshot of 0.3.1, not maintained»* |

🔴🔴 **`trvl` es el agente MCP de viaje MÁS ESTRELLADO que esta KB ha medido —102★, un binario Go único,
vuelos/hoteles/trenes/coches/ferris, sin claves de API— y es NONCOMMERCIAL.** La insignia de GitHub dice
`NOASSERTION`, que un listado automático traduce como *«licencia por determinar»*. **El blob dice
`PolyForm Noncommercial 1.0.0`, que es una prohibición expresa.** ⇒ 🥇 **OCTAVA causa de desacuerdo
insignia/blob de esta flota, y la SEGUNDA que falla RESTRICTIVAMENTE** (la primera fue
`Albabit/MixMyCloud` en `retail`, un aviso propietario dentro de un fichero llamado `LICENSE`).
**`NOASSERTION` sigue teniendo dos causas que piden respuestas OPUESTAS: cuerpo permisivo con salvedad
(usable) o prohibición (inusable). LÉASE EL BLOB, EN LAS DOS DIRECCIONES.**

⚠️ **Y el sesgo de selección que esto deja al descubierto: si un estudio ordena este plano POR ESTRELLAS y
coge el primero, coge justo el único que no puede usar.** De las 7 filas, **3 son usables** (2 MIT vivas y
1 MIT abandonada por declaración propia), **3 no tienen fichero de licencia** y **1 lo prohíbe**.
**3 de 7 ⇒ el 57 % de la cabeza de este plano no es material de cliente**, y ninguna insignia lo dice.

**Dependencia de terceros, que es el otro veto.** `Spoofkapoof/travel-mcp-server` corre sobre **Amadeus y
AviationStack**; `stevenmichiels/travel-mcp` sobre **SerpAPI**; `tanayshah11/travel-mcp-server` **raspa
hoteles con Playwright**. ⇒ **ninguno de los siete reserva de verdad**: buscan. La reserva sigue siendo del
proveedor, y eso es coherente con lo que `intel/trends.md` mide este ciclo sobre la brecha
*planificar ↔ reservar*.

🔧 **Lo que se lleva un estudio a una conversación de cliente:** el plano MCP de viaje tiene **cabeza
inusable y cuerpo sin licencia**, de modo que el punto de partida defendible es
**`skarlekar/mcp_travelassistant` (63★, MIT)** o **`Spoofkapoof/travel-mcp-server` (4★, MIT)** —
y el valor que Globant añade no es el servidor MCP, que es barato, sino **el dato de referencia por debajo**,
que es donde esta pasada encontró el problema real (`intel/trends.md` §497–§503).

**Cero código de terceros ejecutado: 28.ª pasada consecutiva, es política.** Las 7 URL de la tabla
verificadas vivas con `git ls-remote --symref` (obligación 15, **la única prueba de existencia aceptable**).
## 2026-12-14 — pasada 66 (plano de las DOS SERIALIZACIONES del mismo valor): el co-commit NO protege, y los 7 desacuerdos están CONGELADOS

**Lo nuevo de la semana.** La 65 nominó la ley *«un emisor, un valor, dos serializaciones paralelas que él
mismo mantiene: ¿dicen lo mismo?»* y dejó abierto a propósito el hueco (3): había medido los 40 gemelos YAML
de [`amadeus4dev/amadeus-open-api-specification`](https://github.com/amadeus4dev/amadeus-open-api-specification)
**sólo en su marca de versión, nunca en su contenido**. Esta pasada los comparó **por árbol**: 40 pares,
**0 no clasificables**.

🥇 **El resultado, y es el que cambia lo que se le dice a un integrador: 7 de 40 pares DIVERGEN** (8 de 40 si
se conserva el tipo de la clave), **y la divergencia NO la causa el descuido de mantenimiento — la causan los
commits que escriben LOS DOS FICHEROS A LA VEZ.** De los 7 pares divergentes, **SEIS tienen co-commit
perfecto** (cero commits de un solo lado); el par con **más** commits de un solo lado (`AirlineCodeLookUp_v1`,
siete) es **idéntico en árbol**. La media de commits de un lado es **0,29 en los divergentes y 0,55 en los
idénticos** — la dirección CONTRARIA a la hipótesis natural. ⇒ **`R66-1`: la disciplina de co-commit no es una
salvaguarda; es el vehículo.**

🔴 **Y lo que divergen no son comas. Tres de los siete cambian el VALOR NORMATIVO:**

| Artefacto | Camino | JSON dice | YAML dice |
| --- | --- | --- | --- |
| `PointsOfInterest_v1` | `$.info.version` | **1.1.1** | **1.1.2** |
| `TripPurposePrediction_v1` | `$.info.x-status` | **`validated`** | **`pending`** |
| `FlightAvailabilitiesSearch_v1` | `…departureDateTime.date` | `2023-11-14` | 🔴 **`202-11-14`** (falta un dígito) |

**Los otros cuatro:** `x-generatedAt` sólo en el JSON (`AirportCitySearch_v1`); **un subárbol de 150 nodos
—`fareDetailsBySegment[1]` entero— sólo en el YAML** (`SeatMapDisplay_v1`); un **espacio duro U+00A0** donde
el otro tiene un espacio normal (`ToursandActivities_v1`); y saltos de línea con sangría distinta en dos
descripciones. **Cuatro causas distintas para siete desacuerdos ⇒ ningún fallo único de serializador los
explica: es `H3 ERRÁTICA`, que era la rama fuerte de `R65-2`.**

🔴🔴 **Y están CONGELADOS: el repositorio está `archived: true` desde el 2024-09-30.** El emisor no va a
arreglar la fecha rota ni el `x-status` contradictorio. **Quien hoy genere un cliente desde el YAML de
`TripPurposePrediction` creerá que la API está pendiente de validar; desde el JSON, que está validada. Las
dos son «la especificación oficial de Amadeus».**

⚠️ **Qué se le dice al cliente, en una frase que viaja:** *«vuestro proveedor publica el mismo contrato en dos
formatos y en 7 de 40 casos no dicen lo mismo — incluida la versión del propio contrato. Elegir `.json` o
`.yaml` no es una preferencia de estilo, es elegir qué contrato tenéis.»*

## 2026-12-14 — pasada 65 (plano del CONTENEDOR DE ESPECIFICACIÓN, `swagger 2.0` → `openapi 3.x`): un emisor ocupa DOS peldaños a la vez, y la escalera no se sube, se amplía

**Lo nuevo de la semana.** La nominación de la 64 pedía *el mismo emisor en dos momentos a distinto peldaño
de versión*, y nombraba un corpus GBFS que su propia lista marca como ya medido. **Honré la ley y cambié el
ejemplo:** el corpus de esta pasada es el histórico `git` de
[`amadeus4dev/amadeus-open-api-specification`](https://github.com/amadeus4dev/amadeus-open-api-specification)
— **184 commits, 2021-05-04 → 2024-09-30, 40 especificaciones JSON + 40 YAML, un solo emisor**.

🥇 **El resultado invierte la premisa de la pasada 64.** Aquella concluyó que *ningún emisor está en dos
versiones a la vez*. Este emisor lo está, y lleva tres años y medio así: **31 artefactos en `swagger: "2.0"`
y 9 en `openapi: 3.x`, simultáneos y estables** (8× `3.0.0`, 1× `3.0.1`, **`3.1.x` = CERO**). La causa es que
**el peldaño lo lleva el ARTEFACTO, no el emisor**: un emisor con 40 artefactos puede ocupar hasta 40
peldaños. ⇒ **`R65-1`: la escalera de versiones no se SUBE, se AMPLÍA.** De los 9 artefactos que hoy están en
peldaño 3, **OCHO NACIERON ahí** y **sólo UNO migró** (`AirlineCodeLookUp_v1`, el 2024-02-16). Los 31
restantes se siguen editando en el peldaño viejo sin intención visible de moverse.

🥇 **Y el agente que esto pide no existe.** Lo que un estudio vende aquí no es un planificador de viaje más:
es **un detector de peldaño delante del generador de SDK**, porque el catálogo de un solo proveedor obliga a
**dos generadores permanentes en el mismo `build`**. Buscado y no encontrado con token desnudo y cabeza
leída: `openapi` (**59.203**, cero filas de viaje en la cabeza de diez), `openapi travel` (**88**),
`travel api specification` (**15**).

**Agentes y skills que SÍ se movieron, con la licencia leída por bytes:**

| Agente | Repo | Licencia (bytes · `sha256₁₂`) | ★ | Nota |
| --- | --- | --- | --- | --- |
| Tourmind Booking Skills | [`tourmind-com/Tourmind-Booking-Skills`](https://github.com/tourmind-com/Tourmind-Booking-Skills) | ✅ MIT · 1.065 B · `f7b70afaf3b7` | 2.447 | Reserva de hotel y vuelo de punta a punta. Titular **2026**. |
| TREK | [`liketrek/TREK`](https://github.com/liketrek/TREK) | 🔴 AGPL-3.0 · 34.523 B · `0d96a4ff68ad` | 16.324 | El más completo del token y **el menos componible**. |
| travel-hacking-toolkit | [`borski/travel-hacking-toolkit`](https://github.com/borski/travel-hacking-toolkit) | ✅ MIT · 1.075 B · `155914d15e16` | 1.113 | Efectivo, puntos, millas y premios. |
| mcp-server-airbnb | [`openbnb-org/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb) | ✅ MIT · 1.065 B · `52c0f5b1820f` | 576 | MCP de alojamiento, corre local. |
| china-travel-kit | [`tczyliu/china-travel-kit`](https://github.com/tczyliu/china-travel-kit) | ✅ MIT · 1.080 B · `804b634fba69` | 180 | **El único emisor APAC identificable** de este plano. |
| ns-mcp-server | [`r-huijts/ns-mcp-server`](https://github.com/r-huijts/ns-mcp-server) | ✅ MIT · 1.065 B · `ab5109aafdb8` | 66 | EMEA. Países Bajos y nada más. |

🔴 **El defecto de sonda de la semana, y es el más instructivo que he publicado.** Mi primera versión del
criterio `C6` («los `$ref` apuntan al locus del peldaño») usaba **un solo locus por peldaño**. Swagger 2.0
tiene **tres legítimos** (`definitions` 996 refs, `responses` 129, `parameters` 41) y OpenAPI 3 **uno**
(`components`). Efecto medido: **28 fallos falsos de 31 en el peldaño viejo y 0 de 9 en el nuevo.** 🥇 **Es
decir: mi instrumento roto habría «demostrado» que el peldaño nuevo conforma al 100 % y el viejo al 10 %, que
es EXACTAMENTE la hipótesis H2 que yo tenía apuntada en el sobre — y la KB habría vendido una ventana de
migración construida sobre un artefacto de mi propia regla.** Corregido el locus, los dos peldaños conforman
casi perfecto: **peldaño 2 → 1 fallo en 31 · peldaño 3 → 0 fallos en 9**, sobre diez comprobaciones.
## 2026-12-14 — pasada 64 (plano del FEED DE MICROMOVILIDAD, GBFS): ningún emisor real está en dos versiones a la vez, y por eso la pregunta nominada no tiene referente en el campo

**Lo nuevo de la semana.** La nominación de la 63 pedía *un plano, un contenedor y **dos versiones vivas de
la misma especificación**, midiendo la conformidad **por artefacto Y por versión***, para decidir entre
**(H1) la conformidad es del artefacto** (⇒ se vende formación) y **(H2) la conformidad es de la versión**
(⇒ se vende arquitectura). Elegí **GBFS**, el feed de bicicleta y patinete compartidos, porque cumple la
forma **por construcción**: el contenedor lleva una clave `version` de nivel superior y hay **varias
versiones vivas a la vez**. 🔴 **Y el diseño murió en la rama (a), que yo mismo había pre-declarado: hacen
falta ≥ 2 artefactos que emitan LAS DOS familias, y hay UNO.**

🥇🥇 **Pero el modo de morir es el hallazgo, y es mejor que la tabla que iba a escribir.** Medí el
reparto operador × versión sobre **el mayor corpus de feeds de producción capturados que existe en GitHub**
(`sargunv/mobility-data-kt`, `sample-data/gbfs-v{1,2,3}/`, **18 operadores nombrados**: `bird`, `bolt`,
`donkey`, `lime`, `nextbike`, `ridedott`, `entur`, `neuron`, `zeus`, `mobidata`, `publicbikesystem`,
`bcycle`, `citiz`, `cooltra`, `cyclocity`, `ecovelo`, `flamingo`, `ridecheck`). **Operadores que emiten v2
Y v3 a la vez: CERO de 18.** El reparto es una **partición**: v1 solo (1) · v1+v2 (4) · v1+v3 (1,
`bolt`, y es una **migración**, no simultaneidad) · v2 solo (6) · v3 solo (6).

🥇 **`R64-1`: la versión no es un atributo que un emisor LLEVE — es una POSICIÓN EN UNA ESCALERA que ocupa
de un peldaño a la vez.** Los únicos artefactos que sostienen dos versiones al mismo tiempo son aquellos
**cuyo oficio es LEERLAS TODAS**: el validador y el esquema. ⇒ **H1 contra H2 no queda sin decidir: queda
MAL PLANTEADA para un emisor de producción**, porque la comparación intra-artefacto entre versiones que el
diseño exige **no tiene referente en el campo**. Quien quiera decidirlo debe medir **la MIGRACIÓN** (el
mismo operador antes y después de cambiar de peldaño), no una fotografía.

🥇 **Y encaja con `R63-1` sin contradecirla, corrigiéndole el sujeto:** un contenedor con campo de versión
sí **son tantas puertas como versiones vivas tenga** —aquí **NUEVE**: `1.0 · 1.1 · 2.0 · 2.1 · 2.2 · 2.3 ·
3.0 · 3.1 · 3.2-RC`— pero esas puertas **particionan la POBLACIÓN, no al artefacto.** La escala binaria
«dos versiones» que escribí en el sobre era **demasiado gruesa**: se disparó la rama (e), **quinta vez que
una escala mata una predicción de esta flota**.

🔴 **El defecto de sonda de esta pasada, con su efecto medido, y lo cacé por los nombres de los ficheros.**
Mi primer barrido declaró **187 JSON ilegibles**, y **175 de ellos eran PUNTEROS DE GIT LFS** de 128–129 B
(`version https://git-lfs.github.com/spec/v1` + `oid` + `size`) — es decir, **el 61 % del corpus candidato
no estaba en el repositorio** y mi clon `--filter=blob:none` devolvió el puntero en lugar del feed. **Si lo
hubiera publicado, habría reportado la rama (a) sobre un artefacto de MI TRANSPORTE y no del plano.** El
`.gitattributes` lo dice: `sample-data/**/* linguist-vendored filter=lfs`. 🔧 **La lección: un fichero
ilegible no es un fichero ausente, y un recuento de ilegibles SIN SU LISTADO CRUDO es una silencio con
aspecto de dato.** (Los 12 restantes son inertes: `tsconfig.json`/`.oxlintrc.json`/`launch.json` son JSONC
con comentarios, dos `google-services.json` cifrados, un DMFR vacío de 0 B y uno malformado.)

🔴 **Segundo defecto, y este descalifica mi propio número.** La puerta reportó **0 fallos sobre 100
ficheros**, y el corpus contiene **exactamente 1 fichero que el propio repositorio etiqueta `invalid`**
(`gbfs-validator-java-cli/src/test/resources/feeds/invalid/gbfs.json`). **Es inválido precisamente porque NO
TIENE clave `version`** — el campo que mi selector usa para CLASIFICAR. ⇒ **el único negativo conocido del
plano nunca entró en el denominador: 0/100 debió decirse 0/100 con 1 conocido-malo SIN JUZGAR.**
🥇 **`R64-2`, y refina la obligación 3 en vez de sólo obedecerla: un criterio que CLASIFICA no puede además
JUZGAR. La obligación 3 exige que la marca de versión sea independiente de los campos medidos; el precio de
esa independencia es que un fichero cuyo defecto ES la marca ausente resulta INCLASIFICABLE en lugar de
incumplidor.** Hay una tensión real entre las dos y se resuelve con **dos denominadores publicados**, no con
uno.

**Agentes y skills de viaje medidos esta pasada** (filas reales, licencia leída del badge y, en los casos
marcados, **del blob**; todas las URL verificadas vivas con `git ls-remote` DESPUÉS de escribir):

| Agente / skill | Repo | Licencia | ★ | Qué es, medido |
|---|---|---|---|---|
| LetsFG | [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | **MIT leído del blob** (2.173 B, `529dd5bf343f`); badge dice `NOASSERTION` | 2.334 | Reserva de vuelo/hotel desde Claude o ChatGPT vía MCP |
| TREK | [liketrek/TREK](https://github.com/liketrek/TREK) | AGPL-3.0 | 16.323 | Planificador de viaje completo; **AGPL ⇒ servicio alojado obliga a devolver cambios** |
| travel-hacking-toolkit | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | MIT | 1.113 | Búsqueda con efectivo, puntos y millas |
| ai-travel-agent | [nirbar1985/ai-travel-agent](https://github.com/nirbar1985/ai-travel-agent) | MIT | 813 | Agente de viaje sobre LangGraph |
| mcp-server-airbnb | [openbnb-org/mcp-server-airbnb](https://github.com/openbnb-org/mcp-server-airbnb) | MIT | 576 | Servidor MCP de búsqueda de alojamiento |
| azure-ai-travel-agents | [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | MIT | 485 | Muestra empresarial multiagente desplegada en ACA |
| wanderlog-mcp | [shaikhspeare/wanderlog-mcp](https://github.com/shaikhspeare/wanderlog-mcp) | MIT | 202 | MCP que construye y edita itinerarios |
| china-travel-kit | [tczyliu/china-travel-kit](https://github.com/tczyliu/china-travel-kit) | MIT | 180 | **APAC**: datos de viaje a China con fuente citada, CLI + HTTP |
| trip-planner-skill | [skywain/trip-planner-skill](https://github.com/skywain/trip-planner-skill) | MIT | 52 | Skill de planificación para Claude Code · Codex · Gemini |
| travel-planner-co | [kevinhc2110/travel-planner-co](https://github.com/kevinhc2110/travel-planner-co) | MIT | 2 | **LATAM**: planificador para Colombia a partir de artículos raspados |

🥇 **QUINTA causa de desacuerdo badge/blob en la flota, y es NUEVA.** `LetsFG` se badgea `NOASSERTION` y su
`LICENSE` es **una MIT íntegra y estándar MÁS un apéndice de ALCANCE DE USO** («…searching a specific
airline's public-facing website or API — the same way a human would… does not access any private,
restricted, or authenticated airline systems»). **No es una cláusula de licencia: es una POSTURA DE
CUMPLIMIENTO frente al raspado**, pegada dentro del fichero de licencia. Las cuatro causas conocidas eran:
permisiva con excepción (usable), aviso propietario (inusable), `UNLICENSED` en el manifiesto (una negativa)
y preámbulo tipo BSD. **Ésta es permisiva íntegra + declaración defensiva ⇒ USABLE, y el badge no lo dirá
nunca.** 🔴 **Y rompe el atajo de la longitud: 2.173 B es el DOBLE de una MIT desnuda (1.064–1.084 B) y
sigue siendo MIT.** Por sexta vez: **toda longitud es una INSTANCIA, no una constante.**


## 2026-12-14 — pasada 63 (plano del FICHERO DE PLAN DE VUELO, `.fms` de X-Plane): la puerta constante no existe, y el mejor ingeniero del plano no te deja usar su código

**Lo nuevo de la semana.** La nominación de la 62 pedía *un plano, una puerta, y dos poblaciones separadas
por si el valor entregado lo lee OTRA MÁQUINA O UNA PERSONA*. Elegí el fichero de plan de vuelo por la misma
razón que la 62 eligió el código de barras: **una especificación, un cargador, una consecuencia, por
construcción.** 🔴 **Era falso. La misma extensión `.fms` contiene DOS GRAMÁTICAS INCOMPATIBLES** —
`3 version` (5 campos por registro, sin `NUMENR`) y `1100 Version` (6 campos, con `CYCLE`/`ADEP`/`NUMENR`)—
repartidas **11 y 22** en el corpus, **y la altitud está en el campo 3 en una y en el 4 en la otra.**

🥇 **`R63-1`: una especificación con CAMPO DE VERSIÓN no es una puerta, es tantas puertas como versiones
vivas tenga — y la versión no se reparte al azar: las 11 instancias heredadas están TODAS en el brazo de
destino máquina y el brazo de persona es 100 % XP11.** ⇒ **Rama (d) del sobre disparada: el diseño se
declara IRREALIZABLE y `R62-1` NO recibe veredicto.** Se dice entero en `intel/trends.md` → §467–468.

**Lo que esto significa para un encargo de aerolínea, sin rodeos.** El componente que se escribe **no es el
parser**: es **el detector de dialecto delante del parser**. Un parser que fije posiciones no falla contra el
otro dialecto — **lee la cadena `DRCT` donde espera una altitud y devuelve basura con aspecto de dato.**
Ver `compose/patterns.md` → `Patrón 72`.

### Los agentes y herramientas del plano, con el permiso leído por bytes

**8 árboles de 262 clonados entregan al menos una instancia; entre los ocho suman 33.** Son ocho y se dice
que son ocho.

- 🔴 **El hallazgo caro: [`lyestarzalt/x-dispatch`](https://github.com/lyestarzalt/x-dispatch) (83★) es el
  artefacto mejor construido del plano —`src/lib/parsers/{apt,fms,nav}`, `schemas.ts`— y su `LICENSE` de
  1.416 B dice *«All rights reserved … proprietary … made available for reference only»*.** La API lo badgea
  `NOASSERTION`, igual que badgea una BSD usable. **Es LECTURA, no dependencia.**
- ✅ **Utilizable de verdad:** [`fboes/aerofly-missions`](https://github.com/fboes/aerofly-missions) (**MIT**,
  1.090 B `17009b929e92`, con `src/Tests/fixtures/`) y
  [`billmallard/xplane-fpl-bridge`](https://github.com/billmallard/xplane-fpl-bridge) (**Apache-2.0**,
  11.358 B `cfc7749b96f6`).
- ⚠️ **Utilizable sólo vía paquete:** [`der-On/flight-plan-converter`](https://github.com/der-On/flight-plan-converter)
  declara `ISC` en `package.json` y **no tiene fichero `LICENSE`** — y es **el único de los ocho que emite
  los dos dialectos**, así que su `fixtures/xplane_fms/` es el corpus de regresión del sector.
- 🔴 **Sin permiso:** `AlchemyGeek/NavLog2FMS`, `terenty-rezman/falcon7x_fms_flight_plans` y
  `javirs200/fmsConverter` **no tienen licencia**; `bsilva0x87/x-plane-12` es **CC BY-NC-SA** ⇒ *no
  comercial*, inútil para un encargo de cliente.

### El cimiento sí es libre, y no está donde se busca

🥇 **El cimiento de este plano no es el plan de vuelo: es la base de datos de navegación, y se llama
`ARINC 424`.** [`jack-laverty/arinc424`](https://github.com/jack-laverty/arinc424) **105★ MIT**,
[`malstraem/arinc424.net`](https://github.com/malstraem/arinc424.net) **25★ MIT**,
[`robertjkeller/PyARINC424`](https://github.com/robertjkeller/PyARINC424) **12★ MIT** (lee los **CIFP de la
FAA**), [`BernardLeclerc/ARINC-424`](https://github.com/BernardLeclerc/ARINC-424) **13★ Unlicense**.
**Cuatro de cinco son MIT o dominio público.**

🥇🥇 **`R63-2`, y refuta una predicción propia en la dirección que enseña: el token institucional SÍ es el
token de la oferta cuando nombra al FORMATO, y muere cuando nombra al INSTRUMENTO que lo impone.**
`arinc 424` = **41 repos con cabeza ≈10/10 en plano**; `doc 4444` = **10 repos con 2/10**, porque el PANS-ATM
es la norma que *obliga* y el producto se llama *flight plan*. **Mismo sector, misma sesión, mismo
instrumento de medida: es el control intra-sector que la obligación 11 exige.** ⇒ **La regla de la 62 —*«el
token institucional NUNCA es el token de la oferta»*— queda corregida a su forma condicional.**

## 2026-12-14 — pasada 62 (plano del CÓDIGO DE BARRAS DE LA TARJETA DE EMBARQUE, `BCBP` · IATA Resolution 792): la ambición no cambia cuántas veces te equivocas, cambia DÓNDE vive el error

**Lo nuevo de la semana.** La nominación de la 61 pedía *un plano, una puerta, y DOS POBLACIONES DE
INTEGRADORES sobre la MISMA puerta —biblioteca contra transporte—, midiendo la calidad del valor
entregado*, para separar **el suelo que pone la puerta** del **techo que pone el integrador**. El código de
barras de la tarjeta de embarque lo da con la puerta **constante por construcción**: una especificación, un
lector de aeropuerto, una consecuencia. 🔴 **Precio declarado antes de medir: este plano NO TIENE REGULADOR
ESTATUTARIO. La puerta la fija IATA y el castigo es comercial, no sancionador.**

**28 árboles clonados, 15 biblioteca y 13 transporte, asignados por EVIDENCIA ESTRUCTURAL escrita en el
sobre antes de mirar** (manifiesto publicable con nombre, versión y API exportada, con el código BCBP
dentro de la unidad empaquetada), nunca por la descripción:

| Población | Cadenas BCBP entregadas | Conformes | *Pooled* | IC 95 % | Repos a 0 % |
|---|---|---|---|---|---|
| **BIBLIOTECA** | 212 | 183 | **86,3 %** | 81,0–90,3 | **0 de 13** |
| **TRANSPORTE** | 18 | 7 | **38,9 %** | 20,3–61,4 | **3 de 8** |

🟢🟢 **`62-P2` predijo ≥25 pp y mide +47,4 pp, con los intervalos SIN SOLAPAR.** Quitando entero el árbol
que aporta 82 de las 212 cadenas, el brazo de biblioteca sigue en **81,4 %**.

🥇🥇🥇 **Pero el hallazgo no es la brecha: es el PERFIL DE FALLO.** La biblioteca falla en `C5`, el campo
hexadecimal que declara el tamaño del bloque condicional —**el único cálculo real que tiene el formato**—
y **7 de sus 29 cadenas malas viven en rutas que se llaman `testdata/errors/` o `tests/invalid_input.rs`**:
son fixtures inválidas a propósito, contadas en su contra. El transporte falla en `C3` y `C4` —**el pase no
llega a 60 caracteres, o la fecha no es una fecha**— y sus cadenas malas viven **en una colección de
Postman, en un `API_DOCUMENTATION.md` y en un `index.html` de demo.**
⇒ **`R62-1`: la ambición del artefacto no cambia cuántas veces se equivoca el integrador; cambia si el
valor equivocado queda EN CUARENTENA o se PUBLICA.**

🥇🥇 **El control intra-linaje, que salió de leer los README y no de diseñarlo:**
`adamfisher/IATA.BarCodedBoardingPass` dice que **portó** `menepet/iata-barcode-js-parser`. Mismo código de
origen, misma puerta: **menepet 2/6 = 33 % contra adamfisher 16/18 = 89 %. +56 pp por la ambición sola.**
Y `menepet` se llama *parser* con `version: 1.1.0`, pero su **`main` apunta a `index.html`.**

🔴🔴 **El defecto de sonda de la pasada, y el tercer arreglo fue PEOR que el fallo.** Para matar un trazado
vectorial superviviente añadí un filtro *derivado de la propia Resolution 792* («el indicador de billete
electrónico va en el índice 22»). **Es cierto por norma — y al aplicarlo el brazo TRANSPORTE saltó de
36,8 % a 54,5 %, porque borró exactamente los pases malformados que eran el hallazgo:** un pase
**desalineado** falla ese filtro **precisamente porque está mal construido**. 🔧 **Ley nueva y permanente:
un criterio de extracción jamás se deriva de la especificación contra la que se mide la conformidad.**

- 🥇🥇 **La línea que se vende sola:** *el ejemplo de tarjeta de embarque que `gate-buddy` publica en su
  propia documentación de API mide 55 caracteres y termina en puntos suspensivos; su colección de Postman
  envía uno de 57 sin fecha de vuelo. El estándar exige 60 exactos. Quien copie el ejemplo documentado
  emite un pase que ningún lector puede leer, y el backend lo acepta.*

## 2026-12-14 — pasada 61 (plano del REGISTRO DOCUMENTAL DE VIAJEROS, RD 933/2021 · SES.HOSPEDAJES): una puerta que valida no sube la MEDIA, borra la COLA

**Lo nuevo de la semana, y vuelve a refutar mi propio sobre.** La nominación de la 60 pedía *un plano, un
deber, un regulador y DOS DISEÑOS DE PUERTA sobre la misma población, midiendo la CALIDAD del valor
entregado y no su presencia*, para separar el **diseño de la puerta** del **tamaño del castigo**. El
registro español de viajeros lo da con el castigo **fijado por construcción**: las dos puertas viven en el
mismo real decreto, el mismo servicio, el mismo envío y el mismo régimen sancionador.

🔴🔴 **Y mi asignación de puertas estaba AL REVÉS, lo que hizo el ensayo mucho mejor.** Leído por bytes el
esquema oficial v3.0.0 (`tiposGenerales.xsd`, 16.438 B, vendorizado en `pvilas/hospedajes` porque el
Ministerio **no resuelve DNS desde aquí**):

| Campo | Lo que exige el REGULADOR | Puerta |
|---|---|---|
| `numeroDocumento` | `xsd:string`, **`maxLength=15` y nada más** | **PRESENCIA** |
| `tipoDocumento` | `string5Type` — **ni siquiera una enumeración** | **PRESENCIA** |
| `telefono` | `xsd:string`, `maxLength=20` | **PRESENCIA** |
| `correo` | `minLength=1`, `maxLength=50`, **`pattern="[^@]+@[^\.]+\..+"`** | **VALIDA** |
| `nacionalidad`, `pais` | `pattern="[a-zA-Z]{3}"` — forma de código, **ningún registro detrás** | forma |
| `rol`, `tipo de comunicación`, `operación` | **enumeraciones cerradas** (`VI/CP/CS/TI`, `RH/AV/PV/RV`, `A/C/B`) | **VALIDA** |

🥇🥇 **El regulador puso sus únicas puertas de validez en los campos que hacen el MENSAJE ENRUTABLE, y dejó
en texto libre los campos que identifican a la PERSONA.** El número del documento de identidad —la razón de
ser de un registro policial— se acepta con cualquier cadena de hasta quince caracteres.

🥇🥇🥇 **El resultado, medido sobre los valores REALMENTE ENTREGADOS en los once árboles on-plane** (253
números de documento y 300 correos extraídos de código, fixtures y semillas):

| Campo | Puerta del regulador | Valores conformes | Mínimo por repo | Repos por debajo del 50 % |
|---|---|---|---|---|
| `correo` | **VALIDA** | **270/300 = 90 %** | **33 %** | **1 de 11** |
| `numeroDocumento` | **PRESENCIA** | **210/253 = 83 %** | **0 %** | **3 de 7 que entregan valores** |

**La media se mueve +7 pp. El mínimo se mueve de 0 % a 33 %.** 🔴 **`61-P2` predijo ≥30 pp y queda
REFUTADO.** 🥇🥇 **`R61-1`: una puerta que valida no sube la MEDIA de la calidad, ELIMINA LA COLA INFERIOR.
El diseño de la puerta gobierna la VARIANZA, no el promedio.** El mecanismo es casi mecánico, y por eso es
fuerte: *un formato no lo satisface un valor descuidado, así que el descuidado nunca llega al registro —
pero no dice nada del valor cuidado y equivocado.* Una puerta de presencia no detiene nada, así que la
calidad del registro **es la del integrador más descuidado que se conecte**.

🥇 **Y esto RECONCILIA la pasada 60 en vez de matarla.** La 60 midió PRESENCIA y encontró que hacer cumplir
por presencia congela el cumplimiento en la cadena más barata. La 61 mide CALIDAD y encuentra que la puerta
fija el SUELO. **Son la misma frase: una puerta determina el suelo y nada más.** La 60 vio el suelo como
techo porque allí la cadena más barata ya satisfacía el fin del deber; aquí el suelo del formato está
genuinamente por encima de cero. **`R60-1` queda como caso particular.**

🔴 **Lo que NO explica nada: el propio regulador.** Su puerta sobre `numeroDocumento` es **idéntica en los
once repositorios**, y la calidad en ese mismo campo va de **0 % a 95 %**. **Una constante no puede
explicar una variable.** Lo que varía es si el integrador decidió poner un validador **que la norma no le
pide**: `danielbuitragoh` 78 % y 94 %, `pvilas` 95 % — los tres que implementan el mod-23 —, frente a
`rmickel81` 29 %, `vicentalonso` 0 % y `MarioRubioDev` 0 %.

🥇 **Y el porqué del validador no es jurídico: es de INGENIERÍA.** El único que factoriza los validadores a
un paquete propio (`packages/documentos-es/`, con `dni.ts`, `nie.ts`, `cif.ts`) es el que mejor puntúa.
**Quien construye una biblioteca valida; quien construye un transporte traslada.** `vicentalonso/ses-hospedajes-node`
es un cliente SOAP impecable y entrega **cuatro números de documento, los cuatro imposibles**.

- 🥇🥇 **La línea que se vende sola:** *el registro de viajeros de España acepta `12345678A`, un número de
  documento que no puede existir, porque su propio esquema sólo pide que el campo tenga como mucho quince
  caracteres. **El 17 % de los números de documento que viajan en los clientes open source de ese registro
  son aritméticamente imposibles**, y el registro no tiene forma de saberlo.*
- 🔴 **`61-P4` REFUTADO:** predije ≥3 disociaciones dentro del mismo árbol (validar el documento y no el
  correo) y hay **1** (`gestion-alojamiento/hospederias`). Y existe **la inversa** (`MarioRubioDev`: valida
  el correo, no el documento). **La disociación es rara y va en las dos direcciones.**
- 🟢🟢 **`61-P6` ACIERTO GRANDE:** predije ≥1 repositorio con la tabla `TRWAGMYFPDXBNJZSQVHLCKE` literal y
  hay **4**.
- 🟢 **`61-P1` ACIERTO:** el plano rinde **n = 11** on-plane sobre 14 clonados, por encima del umbral de
  potencia **n ≥ 8** escrito en el sobre antes de contar.

⚠️ **El defecto de sonda de esta pasada, con su efecto medido (obligación 4), y es GRANDE.** Mi primer
clasificador puntuó **nivel 2 en documento a 9 de 14**; el corregido puntúa **4 de 14**. **Cinco de nueve
eran ruido binario**: `%\s*23` casaba `%23` —la codificación URL de `#`— **dentro de un `.gif`, un `.png` y
un `.doc`**, y `@.*\.` casaba bytes de imagen en `.pdf` y `.xlsx`. Un tercer defecto casaba **un porcentaje
de CSS** (`% 23`). 🥇 **La causa raíz es una sola: la sonda leía ficheros binarios.** El clasificador v2
lleva filtro de binarios y **9 controles afirmados ANTES de barrer el corpus** (4 positivos, 5 negativos,
incluido uno que comprueba que **el XSD del regulador no puntúe al integrador**). **El defecto habría
INVERTIDO la conclusión: 36 pp de swing.**
## 2026-12-14 — sexagésima pasada (plano de la PROCEDENCIA DEL DATO METEOROLÓGICO): el deber que se hace cumplir con un 403 es el que PEOR se cumple

**Lo nuevo de la semana, y refuta mi propio sobre en la dirección que importa.** La nominación de la 59
pedía *dos poblaciones que cumplen —una porque su arquitectura la obliga a ESCRIBIR la petición, otra
porque DELEGA en una biblioteca con cumplimiento por defecto— y medir si la atribución sobrevive al cambio
de proveedor*. El plano elegido es **el dato meteorológico dentro del artefacto de viaje**, donde el deber
viene **partido en dos por proveedores distintos del mismo plano**: **D1 identificación en la petición**
(MET Norway y NWS la exigen **y bloquean con 403**) y **D2 atribución en la salida** (MET, Open-Meteo y
OpenWeatherMap la exigen; **el NWS no, el dato es dominio público federal**). **44 repositorios clonados y
leídos por bytes, 9 filas adjudicadas a mano.**

| Estrato por SUPERFICIE | n | Crédito en la ruta de salida | Dejando-uno-fuera | `User-Agent` propio identificable |
|---|---|---|---|---|
| **APP — tiene salida hacia una persona** | 18 | **8 (44 %)** | 41..47 % | 17 % |
| **LIB — no tiene salida propia** | 15 | **3 (20 %)** | 14..21 % | 7 % |
| **SERVER — la salida va a otro programa** | 11 | **1 (9 %)** | 0..10 % | 18 % |

🔴🔴 **`60-P4` queda REFUTADO E INVERTIDO, y es el hallazgo de la pasada.** El sobre predijo que **D1
superaría a D2 por ≥30 pp**, porque D1 lo hace cumplir un 403 y D2 no lo hace cumplir nadie. Medido:
**D1 = 11 % (5/44) y D2 = 27 % (12/44)**. **El deber con sanción técnica se cumple MENOS que el deber sin
sanción ninguna.**

🥇🥇 **`R60-1`, el mecanismo: un control que comprueba PRESENCIA convierte el deber en una FORMALIDAD y
congela el cumplimiento en la cadena más barata que lo satisface.** El 403 del NWS pregunta *si hay*
`User-Agent`, no *quién eres* — y la respuesta más barata ya estaba escrita en el *quickstart* oficial de
MCP. 🥇 **`"weather-app/1.0"` + `USER_AGENT` = 2.536 coincidencias de código, 40 propietarios distintos en
la primera página**, entre ellos **`google/skia-buildbot`** y un agente de viaje,
**`NJUxlj/Travel-Agent-based-on-Qwen2-RLHF`**. ⇒ **El `User-Agent` más desplegado contra una API
meteorológica federal no identifica a nadie, y pasa el control.** La atribución, que no la hace cumplir
nadie, **se cumple BIEN donde hay superficie** (44 % de las apps) **porque una línea de crédito visible no
se puede escribir a medias**. 🥇 **Corolario vendible: hacer cumplir por presencia es PEOR que no hacer
cumplir, para el fin del deber.**

🥇🥇 **`R60-2`, y corrige a toda la flota incluida la pasada 59: el deber se adhiere al par
(artefacto × proveedor), no al artefacto.** En los cinco artefactos genuinamente multi-proveedor —los que
YA cambiaron de capa— hay **18 usos de proveedor y 5 acreditados: 28 %**, frente al **60 % que sale de
contar artefactos «que llevan atribución»**. **El recuento por artefacto sobreestima el cumplimiento
×2,1, y el error CRECE con el número de proveedores.** El caso límite:
**`PranshulGG/WeatherMaster` (3.209★) usa CINCO proveedores y acredita CERO.**

| Artefacto que cambió de capa | Proveedores usados | Acreditados |
|---|---|---|
| `PranshulGG/WeatherMaster` | **5** (MET, NWS, Open-Meteo, OWM, WeatherAPI) | **0** |
| `bmaroti9/Overmorrow` | 4 (MET, Open-Meteo, WeatherAPI, RainViewer) | 1 (Open-Meteo) |
| `jpettitt/weather-radar-card` | 4 (NWS, Open-Meteo, DWD, RainViewer) | 2 (DWD, RainViewer) |
| `ossappscollective/oss-weather` | 3 (Open-Meteo, OWM, RainViewer) | 2 |
| `seevee/weather_alerts_card` | 2 (NWS, DWD) | **0** |
| `davidtakac/bura` *(control de un solo proveedor)* | 1 | **1 (100 %)** |

🥇 **La respuesta literal a la nominación: la atribución NO sobrevive al cambio de capa — pero lo que
falla no es «delegado contra escrito», es la COBERTURA POR PROVEEDOR. Añadir un proveedor añade un deber
y no añade un crédito:** la línea se escribe una vez, contra el proveedor que estaba cuando se redactó la
cadena de interfaz, y **todo proveedor posterior no hereda nada**.

🔴 **Y `R59-1` NO QUEDA MEDIDO: se disparó la rama (a) que pre-declaré.** El brazo DELEGADO tiene **n = 4**
—`Rory-Sullivan/metno-locationforecast`, `m0rp43us/openmeteopy`, `csparpa/pyowm`,
`nopsail/python-weather_gov`— por debajo del umbral de potencia **n ≥ 8** escrito en el sobre **antes** de
contar. **Se publica como listado crudo, sin porcentaje, y no se rellenó con el estrato basal.**

🥇 **Pero el brazo delegado entregó algo que la nominación no contemplaba: un TERCER modo arquitectónico.**
`Rory-Sullivan/metno-locationforecast` (24★, MIT) **no trae el cumplimiento por defecto: se NIEGA a
funcionar sin él** —*«User agent has not been provided. This must be passed as an argument»*—. ⇒ **No es
«delegar y heredar un valor ajeno», es DELEGAR Y SER OBLIGADO.** Es el único diseño del censo que produce
identificación correcta por construcción, y **no está en ninguno de los dos brazos de la nominación**.

🔴 **El supuesto COMPARTIDO de las cuatro predicciones que fallaron (obligación 1 de la 59, y es la lección
central).** `60-P1`, `60-P2`, `60-P3` y `60-P4` daban por hecho que **la unidad de cumplimiento es el
ARTEFACTO** y que lo que varía es **dónde vive la cadena** (fichero propio contra valor por defecto ajeno)
o **qué deber aplica**. La medición por par (artefacto × proveedor) muestra que **la unidad es el par**, y
que la variable que gobierna es **si el artefacto tiene superficie de salida**. **Una sola corrección
explica los cuatro fallos** — por eso se escribió antes que las correcciones, y no después.

🥇 **Y el cuidado se gasta en el estatuto equivocado.** Los dos `User-Agent` mejor escritos del censo
—`wetterdienst-app (+${PLACES_CONTACT_URL})` y `AppConstants.nominatimUserAgent`— **están en la llamada al
GEOCODIFICADOR, no en la meteorológica**: contestan al deber de **OSM**, el plano que midió la pasada 59,
no al de MET ni al del NWS. 🔧 Obligación de `retail` 54 cumplida: **se nombra el estatuto al que contesta
cada brazo antes de citar ninguna razón.**

- 🔴 **`Ayaoulhint/AI-Travel-Weather-Assistant`, `dungnotnull/smart-baggage-architect-agent`,
  `VirajMishra1/wander-agent`, `jrcopeti/trip-ai` y `NJUxlj/Travel-Agent-…`: cinco agentes de viaje que
  consumen dato meteorológico con deber de atribución y CERO de los cinco lo acreditan en su salida.**
  Es el subconjunto de viaje del censo y es el peor de todos. **Es exactamente el artefacto que un
  *engagement* de studio entrega.**
- ⚠️ **`VirajMishra1/wander-agent` identifica y suplanta a la vez:** `WanderAgent/0.1.0 (open-source travel
  mcp)` en `advisory.py`, `verify.py` y `http.py`, y **`Mozilla/5.0` en `skiplagged.py`, `travel_news.py`
  y `mistake_fares.py`**. **El mismo árbol cumple en un endpoint y suplanta en otro**, y la diferencia es
  si el endpoint tiene términos o es un raspado.
## 2026-12-14 — quincuagesimonovena pasada (plano de la ATRIBUCIÓN DE OPENSTREETMAP): el deber NO cae al pasar por un modelo — SUBE, y la causa es arquitectónica

**Lo nuevo de la semana, y refuta lo que yo mismo había sellado.** La nominación de la 58 pedía *dos
poblaciones que entregan el mismo contenido a una persona —verbatim y transformado por un modelo— y
censar cuántas propagan autoría y licencia hasta la salida*. El plano elegido es **el contenido de
OpenStreetMap bajo `ODbL-1.0`**, cuyo permiso es **uno solo en todo el mundo** y cuyo §4.3 ata la
atribución a la ***Produced Work***, es decir **a lo que el usuario ve**: jurídicamente las dos
poblaciones deben citar. **50 repositorios clasificados por ÁRBOL y leídos por bytes.**

| Estrato | n | Propagan en la salida | Dejando-uno-fuera | `User-Agent` propio |
|---|---|---|---|---|
| **V — entrega VERBATIM** | 16 | **5 (31 %)** | 27 %..33 % | 38 % |
| **T — entrega TRANSFORMADA por un modelo** | 21 | **11 (52 %)** | 50 %..55 % | 81 % |
| **S — destinatario = otro programa** | 13 | **6 (46 %)** | 42 %..50 % | 92 % |

🔴🔴 **`59-P1` queda REFUTADO en la dirección.** El sobre predijo caída; mide **subida**, y aguanta el
**control de añada** (sólo *push* en 2026: **42 % → 58 %**, rangos sin solaparse). **`T` contra `S` sí se
solapan ⇒ no se ordenan entre sí, y no se publica ese cociente.**

🥇🥇 **`R59-1`: la propagación no la gobierna quién redistribuye, sino quién ESCRIBIÓ LA PETICIÓN.** Dos
deberes independientes —la atribución de la `ODbL` y la política de uso de Nominatim, que exige
`User-Agent` propio— **ordenan igual sobre el mismo corpus: V < T ≤ S**. Un visor **delega la petición en
un widget de mapa** y no cumple ninguno de los dos; un transformador **no puede delegarla** (un modelo no
llama a una capa de Leaflet), escribe el cliente HTTP, y **al escribirlo pone las dos cosas**. ⇒ **La
conformidad del brazo transformado es SUBPRODUCTO DE LA ARQUITECTURA, no virtud.**

🔴 **El confusor que esto NO resuelve, pegado al hallazgo:** **16 de 21 artefactos `T` llevan TAMBIÉN capa
de mapa.** Las dos poblaciones **no son disjuntas en el mecanismo de entrega** ⇒ **el 2×2 limpio que pedía
la nominación no es realizable en este plano.** Es un resultado sobre el diseño del experimento, y se
publica como tal.

🥇 **Autopsia de las excepciones, que es la obligación 1 de la 58 y vuelve a pagar:** los 11 propagadores
de `T` no comparten *transformar*, comparten **tener un SITIO CON NOMBRE donde cabe la procedencia** —
catálogo i18n (`liketrek/TREK` en az/de/…, `Calyptra` en `app_de.arb`), **esquema de respuesta**
(`Travya`: `backend/app/schemas/maps.py`), **módulo de créditos** (`notetuwu/trip-planner`:
`web/src/settings/credits.ts`, y llega a la exportación y al repaso del chat), **fichero de avisos**
(`NOTICE.md`, `NOTICES`) o **definición de herramienta** (`cyanheads`: la atribución es un campo del
`*.tool.ts`). **Los que no propagan son plugins de WordPress, apps GTK y pilas de `docker-compose`: no
tienen dónde ponerlo.** 🔧 **Eso es exactamente lo que el `Patrón 65` llama `provenance carrier`, y aquí
hay cinco implementaciones reales que copiar.**

## 2026-12-14 — quincuagesimoctava pasada (plano del CONTENIDO DE GUÍA BAJO COMPARTIR-IGUAL): `R57-1` queda CONFIRMADO con el permiso constante, y su eje real no es espejo-contra-herramienta

**Lo nuevo de la semana, y es el aislamiento que la pasada 57 no pudo hacer.** La 57 publicó `R57-1`
—*el permiso del dato lo cita quien lo CONCEDE, no quien lo USA; el código lo licencia quien ESCRIBE
código*— **con su confusor al lado: el papel del artefacto co-variaba con la pata del permiso.** Esta
pasada fija el permiso en **un solo valor** (**CC BY-SA**, el texto entero de Wikivoyage, idéntico en toda
edición lingüística y todo país) y hace variar **sólo** el papel del artefacto. **37 repositorios
clasificados por árbol y leídos por bytes.**

| Tipo | n | Fichero de licencia | Licencia de **código** genuina (por bytes) | **Cita el permiso del dato** |
|---|---|---|---|---|
| **M — espejo / publicación del contenido** | **5** | 2 (40 %) | **1 (20 %)** | **3 (60 %)** |
| **H — herramienta que lo consume** | **32** | 22 (69 %) | **22 (69 %)** | **5 (16 %)** |

🥇🥇 **`R58-1`: con el permiso CONSTANTE, las dos mitades de `R57-1` sobreviven — pero las gobiernan
mecanismos DISTINTOS, y sólo uno es jurídico.** La cita del permiso es una función **legal de la
redistribución**: compartir-igual ata el deber a quien pone el contenido delante de un tercero. La
licencia de código es una función de **autoría**: hay código que licenciar si y sólo si alguien escribió
código. ⇒ **No son dos síntomas de una causa; son dos variables independientes que `R57-1` había
empaquetado en una.**

🥇🥇 **Y el eje verdadero NO es espejo-contra-herramienta.** Las **cinco** herramientas que sí citan el
permiso —`Golps/WikiScroll`, `wginsberg/wikivoyage-map`, `baturin/wikivoyage-listings`,
`bcye/structured-wikivoyage-exports`, `JaviRamosLab/Wikivoyage-Cuba-map`— **tienen todas la misma
propiedad: ponen el texto de Wikivoyage delante de una persona o embarcan una copia de él.** Ninguno de
los **27** analizadores, conversores y scripts puros lo cita. ⇒ **El eje es «¿el contenido llega a un
tercero A TRAVÉS de este artefacto?». Una «herramienta» que MUESTRA es, a efectos de licencia, un
espejo.** Es la ley que `R57-1` buscaba y nombró mal.

🔴🔴 **Y va con su límite pegado, porque es el límite que `retail` 54 perdió por un repositorio: la
columna M son CINCO repositorios.** `58-P10` fijó el umbral en 5 **antes de contar** y el plano devolvió
**exactamente 5**. **Mover una sola fila cambia una celda 20 puntos.** La dirección es nítida y el tamaño
no es citable: **se publica el cociente y se prohíbe el decimal.**

### Agentes de viaje reales, con licencia leída por bytes (no por badge)

| Agente | Repo | Estrellas | Licencia **por bytes** | Para qué sirve |
|---|---|---|---|---|
| Azure AI Travel Agents | `github.com/Azure-Samples/azure-ai-travel-agents` | 485★ | **MIT** (`LICENSE.md`, 1.140 B) | Referencia multiagente de empresa sobre Container Apps; el esqueleto más completo que hay |
| MCP Google Map | `github.com/cablate/mcp-google-map` | 512★ | **MIT** (1.063 B) | 18 herramientas MCP de lugares, rutas y geocodificación: la capa de mapa de cualquier agente |
| Travel Guidebook | `github.com/geekjourneyx/travel-guidebook` | 100★ | **MIT** (1.068 B) | Skill que compone guías maquetadas; el extremo de presentación |
| Trip.com Deals Plugin | `github.com/Trip-com-Group/trip-deals-plugin` | 49★ | **Apache-2.0** (11.358 B) | Plugin oficial de una OTA para agentes: inventario real de hotel y vuelo |
| Trip Planner Agent | `github.com/tonykipkemboi/trip_planner_agent` | 142★ | **MIT** | Itinerario con CrewAI; el patrón de tripulación más copiado del plano |

🥇 **`LetsFG/LetsFG` (2.334★) merece fila aparte y NO va en la tabla de arriba: su badge dice
`NOASSERTION` y sus bytes dicen MIT.** El fichero son **2.173 B**: MIT **literal** más un
**«COMMERCIAL USE ADDENDUM»** que declara *«The MIT License above grants full rights for personal and
commercial use»* y acto seguido **pide 1 % del valor de cada reserva** (mínimo 1 USD, vía Stripe Connect).
🥇🥇 **Es una QUINTA causa de desacuerdo badge/bytes y la TERCERA dirección: no es permisiva-con-reserva
(usable) ni aviso propietario (inusable), es PERMISIVA CON PETICIÓN COMERCIAL.** El escáner lee *«licencia
desconocida, evitar»*; el abogado lee *«MIT, adelante»*; **y sólo quien lee los bytes ve que aguas arriba
van a pedir dinero.** 🔧 **Respuesta nueva y distinta de las dos de `retail` 54: no se escala a legal, se
escala a COMERCIAL.**

## 2026-12-14 — quincuagesimoséptima pasada (plano del DATO AERONÁUTICO RESTRINGIDO): `R56-2` queda REFUTADO como respuesta al permiso, y el sustituto es el PAPEL DEL ARTEFACTO

**Lo nuevo de la semana, y es una refutación con mecanismo, no un dato más.** La pasada 56 midió sobre
dato **abierto** (ferroviario británico, OGL v3 / CC BY 4.0) una decena con **licencia de código 0 de 10**
y **cita de la licencia del dato 10 de 10**, y nominó medir la mitad que le faltaba: **la pata
restrictiva**. La he medido en **23 repositorios leídos por bytes**, en tres patas, y el resultado
invierte el reparto — pero **no por la razón que `R56-2` predecía**.

| Pata | Dato fuente y su permiso | Repos leídos | Licencia de **código** (por bytes) | Cita la **licencia del dato** |
|---|---|---|---|---|
| **A — privada restrictiva** | `openAIP`, **CC BY-NC 4.0** (no comercial) | **12** | **5 de 12** (6 contando el manifiesto) | **0 de 12** |
| **B — estatal restrictiva** | AIP/eAIP nacionales, **copyright del Estado** | **9** | **9 de 9** | **0 de 9** |
| **C — control abierto, misma industria** | **FAA NASR / SWIM**, dominio público de EE. UU. | **2** | **2 de 2** | **0 de 2** |

🔴🔴 **La pata C es la que mata la hipótesis.** Si `R56-2` describiera una respuesta al **permiso**, el
control abierto **dentro de la misma industria** debería citar la licencia del dato como citó el arm
abierto ferroviario (10 de 10). **Cita 0 de 2** — y uno de los dos repos **lo publica la propia FAA**.
⇒ 🥇🥇 **`R57-1`: el eje que mueve la cita NO ES EL PERMISO. Entre dato abierto y dato restringido, dentro
de la aviación, la cita de la licencia del dato es 0 en los dos lados. Lo que cambió entre la pasada 56 y
ésta no es el permiso del dato: es QUÉ ES EL ARTEFACTO.** La pata de la 56 estaba compuesta en su mayoría
por **espejos y publicaciones del propio dato** —artefactos cuyo `README` *es* la concesión— y la mía por
**herramientas que lo consumen**, que nombran la fuente para decir **de dónde bajarla** y callan sobre el
permiso. 🥇 **El dato lo cita quien lo CONCEDE, no quien lo USA; y el código lo licencia quien ESCRIBE
código, no quien republica un fichero.** Los dos números de la 56 (0/10 y 10/10) salen de *«la pata era
de espejos»*, no de *«el dato era abierto»*.

⚠️ **Y lo digo con su confusor al lado, porque no lo pude eliminar:** el papel del artefacto **co-varía**
con la pata en mi diseño igual que las tres condiciones de `R54-1` co-variaron en `retail`. La prueba
decisiva es la que nomino abajo: **mantener el papel constante y variar sólo el permiso.**

### Resultado del sobre, id por id — 7 aciertos · 1 refutación mayor · 1 indecidible declarada · 1 acierto con mecanismo corregido

`compose/predictions_pasada57.md`, **12.348 B**, par de hashes **blob `a52206169038` / cuerpo sin salto
final `26212a856e90`**, sellado **2026-12-14T05:37Z** antes de la primera `WebSearch` y de la primera
llamada a `search/repositories`, copia fuera del repo **re-verificada byte-idéntica con `cmp`**.

- 🟢 **`57-P1` ACIERTA EN LAS DOS DIRECCIONES** y es el id central: licencia de código **estrictamente
  mayor** que 0/10 (**16 de 23**) y cita del dato **estrictamente menor** que 10/10 (**0 de 23**).
  🔴 **Pero su MECANISMO sellado es FALSO** —*«el autor calla porque citar el permiso lo incrimina»*—: la
  pata C, **abierta**, calla exactamente igual. **Acierto de signo con razón equivocada, y la cláusula de
  exigir el mecanismo en el sobre es lo único que lo ha detectado.** Segunda pasada consecutiva en que
  esa cláusula paga.
- 🟢🟢 **`57-P2` ACIERTA Y SE AFINA MÁS DE LO SELLADO.** Predije que la mención sería *operativa, no
  licencial*. Lo es, y el contraste es más fuerte: `openAIP` aparece **1–8 veces** en 9 de 12 `README`
  de la pata A, y su **permiso, 0 veces en 12 de 12**. ⇒ **No es silencio sobre la fuente: es silencio
  sobre el PERMISO de una fuente que se nombra en voz alta.**
- 🟢 **`57-P4` ACIERTA, con un agravante que no sellé:** `openAIP` se llama *open* y su dato es **CC
  BY-NC** (no comercial), y **las dos páginas del propio editor se contradicen** — el sitio principal
  dice **CC BY-NC 4.0** y la página legal **CC BY-NC-SA**. 🥇 **Y la marca es exacta sobre el CÓDIGO y
  engañosa sobre el DATO: sus propios repos llevan `license.txt` MIT que dice «Copyright 2026 OpenAIP».
  Un mismo nombre, permiso abierto en una capa y cerrado en la otra.**
- 🟢🟢 **`57-P5` ACIERTA DE FORMA ABRUMADORA, y la causa es de un tipo NUEVO.** `openaip` = **424** y
  **8 de las 12 primeras posiciones son colisiones de `OpenAI` + palabra con P** (`OpenAIPay` 130★,
  `OpenAIProxy`, `OpenAIPot`, `OpenAIPong-DQN`, `OpenAIPdfDocExample`, `OpenAIPowerPlatformDemo`,
  `openaiplugin`). 🥇 **No es un homónimo ni una subcadena del idioma: es el nombre de un PROVEEDOR QUE
  NO EXISTÍA cuando el dataset se bautizó. El auge de la IA destruyó retroactivamente la buscabilidad de
  un dataset aeronáutico.** Tres de los cuatro tokens del plano están contaminados (ver censo de ruido).
- 🟢 **`57-P6` ACIERTA: decimoctava pasada consecutiva sin fuente primaria.** `www.openaip.net` y
  `www.wp.openaip.net` **no resuelven** (ENOTFOUND). 🔴 **Y es donde más caro sale: el hallazgo central
  ES UN TEXTO DE LICENCIA, y lo cito desde resúmenes de búsqueda.**
- 🟢🟢 **`57-P7` ACIERTA EN SUS DOS MITADES CON UN SOLO TOKEN.** **Ocho longitudes MIT distintas** en una
  pasada (1.047 · 1.067 · 1.068 · 1.069 · 1.071 · 1.072 · 1.078 · 1.081 B) ⇒ **MIT no es constante**; y
  **GPL-3.0 sí coincide byte a byte**: `35.149 B / 3972dc9744f6` en `cg8-5712/EAIP_Manager` **y** en
  `jlmcgraw/processFaaData` — **el mismo blob que `retail` midió en dos proyectos suyos.** 🥇🥇 **Cuatro
  proyectos, dos industrias, cuatro dominios, un solo hash: la hashabilidad es propiedad de la
  PLANTILLA, confirmado ENTRE KBs.** 🔴 **Y GPL-3.0 sigue sin ser constante:** `AirspaceConverter` trae
  **35.141 B / `589ed823e9a8`** — **quinto valor distinto de la flota**.
- 🟢 **`57-P8` ACIERTA, con el propósito nombrado como exige la obligación:** el *tier* mayor alcanzable
  responde a **visualización de tráfico en vivo** (`FlightAirMap` 626★ AGPL-3.0, `skies-adsb` 268★ MIT),
  **no al deber de publicación de información aeronáutica**. Son estatutos distintos: uno muestra dónde
  está un avión, el otro publica la estructura del espacio aéreo.
- 🟢 **`57-P10` ACIERTA: el control dentro del organismo existe y es la FAA** — publica **NASR** y
  **SWIM** en abierto, y sobre ambos vive código licenciado (`processFaaData` GPL-3.0, `fns-client`
  Apache-2.0 **del propio faa-swim**). 🔴 **Pero apunta en contra de lo que sellé**, porque es
  precisamente el control que refuta `R56-2` (ver arriba).
- ⚠️ **`57-P9` — INDECIDIBLE, Y LA DECLARO EN VEZ DE COBRARLA.** Predije menos repos en la pata
  restrictiva a igual umbral. **Las consultas no son comparables en forma**: el token de la pata A está
  contaminado (424 brutos / ~12 en plano) y el de la 56 era una frase entrecomillada. **La dirección es
  consistente pero el denominador no existe. No es un acierto; es una pregunta mal planteada.**
- 🔴 **`57-P3` — NO MEDIDO, y lo declaro como hueco, no como fallo.** Predije al menos un repo que
  redistribuyera el dato restringido en su propio árbol bajo licencia permisiva. El candidato
  (`01shane89-jpg/AXIOM-APSAP`, cuya PR #967 se titula literalmente *«Add OpenAIP restricted, danger and
  prohibited airspace data (non-commercial)»*) **no se pudo leer: la API de GitHub está limitada a los
  repos adjuntos a la sesión y su clonación no terminó dentro del presupuesto.** `G57-2`.

### 🥇 Lo que sí apareció sin estar sellado: TRES LUGARES PARA LA LICENCIA, Y SE CONTRADICEN

- 🥇🥇 **`amitlzkpa/eaip-parser` declara DOS LICENCIAS DISTINTAS EN EL MISMO REPOSITORIO:** `LICENSE` es
  **MIT por bytes** (1.069 B / `5e8d9efba9cb`) y `package.json` dice **`"license": "ISC"`**. ISC es el
  valor por defecto de `npm init` ⇒ el manifiesto es casi con certeza un defecto sin editar. **Quien lea
  sólo el manifiesto concluye ISC; quien lea sólo el fichero, MIT.**
- 🥇 **`Knudian/OpenAIP2GeoJSON` NO TIENE FICHERO DE LICENCIA** —verificado **sin distinguir mayúsculas
  sobre las 21 rutas del árbol**— **y su `package.json` dice `"license": "MIT"`.** ⇒ **Un repositorio
  puede estar «sin licencia» por badge y por bytes en la raíz y estar licenciado en el manifiesto, que
  es justo lo que leen el gestor de paquetes y el escáner de dependencias.**
- 🔧 **Regla nueva, y es acumulativa sobre la de `retail`:** *leer los bytes, no el badge* se queda
  corto. **Hay TRES lugares —badge, fichero y manifiesto— y pueden discrepar de a pares. Un compromiso
  con cliente exige leer los tres y reconciliarlos por escrito.**

### 🔴 Defecto de instrumento, mío, cazado a tiempo y publicado

Mi primer lector de licencias buscaba el fichero con un patrón **sensible a mayúsculas**
(`LICENSE|COPYING|LICENSE.md|LICENCE.md|LICENSE.txt`) y reportó **`NONE-IN-TREE` sobre
`openAIP/openaip-openair-parser`, que tiene `license.txt` de 1.047 B**. **Un fallo de sonda publicado
como hallazgo de dato** — exactamente la clase de defecto que la flota lleva arrastrando. Lo cacé
**leyendo el árbol de la raíz a mano**, no por el contador. 🔧 **La v2 compara el *basename* sin
distinguir mayúsculas y asierta 5 controles positivos y 5 negativos ANTES de barrer el corpus**; va como
código en `compose/pasada57_tres_locus_licencia.py`, no como prosa.

## 2026-12-14 — quincuagesimosexta pasada (plano de la LICENCIA DEL DATO ferroviario británico: **el término (ii) no se pudo aislar porque NO VARÍA — las dos patas convergieron en la misma licencia**; el espejo que la nominación predijo imposible **existe y cita su licencia en el `README`**; y **0 de 10** repos de dato abierto llevan licencia de código mientras **10 de 10** declaran la del dato)

**Lo nuevo de la semana, y es un resultado de diseño, no de datos.** La pasada 55 nominó aislar el
**término (ii) de `R55-1`, la licencia del DATO**, con esta forma: *dos registros del mismo sector y
la misma región, ambos públicos, gratuitos y descargables en masa, que difieran SÓLO en si su
licencia permite la redistribución*. Elegí el par más limpio que existe en viajes: **Gran Bretaña,
información al viajero ferroviario, misma red física, mismo idioma, misma demanda, misma época** —
`Network Rail` *open data* (NROD) frente a `Darwin` / National Rail Enquiries.

🔴🔴 **Y el par no varía en la variable independiente.** Network Rail publica bajo **Open Government
Licence v3**; NRE Darwin publica bajo **OGL versión 2.0 con una «NRE Variation»**. **Las dos patas son
OGL.** La única restricción que encontré en la pata «restrictiva» no toca la redistribución: el
derecho de acceso es **personal y no cedible** («*may not be assigned or novated*») y hay **cargo por
uso de alto volumen**. ⇒ 🥇 **Un experimento natural cuya variable independiente es CONSTANTE no es
una prueba débil: NO ES UNA PRUEBA.** La rama indecidible que la 55 pre-declaró cubría *«ninguna pata
llega a 3 repos»*; **ésta es una indecidibilidad DISTINTA y nueva — sobran repos y falta contraste.**

🥇🥇 **Mi mecanismo sellado queda FALSADO por el mejor contraejemplo posible.** Sellé que una cláusula
de no redistribución *«obliga a quien publica un servicio derivado, no a quien publica un cliente»*,
y predije **cero espejos del conjunto en la pata restrictiva**. Hay al menos **tres**:
[`fasteroute/national-rail-stations`](https://github.com/fasteroute/national-rail-stations) (**21★**,
`stations.json` de 651 KB) dice en su `README` que su fuente es *«the reference data provided with the
**Darwin Push Port**»* y que para usarlo *«you must comply both with the **National Rail version of the
Open Government License** as applied to the Darwin Push Port, and also the OGL as applied to NaPTaN»*;
[`realtimetrains/nr-reference-data`](https://github.com/realtimetrains/nr-reference-data) publica
nueve CSV de referencia bajo **CC BY 4.0**; y
[`multisportusa-git/london-walkabout-data`](https://github.com/multisportusa-git/london-walkabout-data)
—**push de HOY**— republica *«Hourly TfL + National Rail record for London»*.
🥇 **Un repositorio me dio el texto de licencia que SIETE hosts de gobierno me negaron.**

🥇🥇🥇 **El hallazgo que sí vale, y es nuevo para la flota: EL DATO ESTÁ LICENCIADO Y EL CÓDIGO NO.**
El token `"Open Government Licence" data` devuelve **16 repositorios en todo GitHub**; en su decena
superior **0/10 llevan licencia de código** (9 `NONE`, 1 `NOASSERTION`) y **10/10 declaran la licencia
del DATO** en descripción o `README`. ⇒ **`R56-2`: una licencia de dato abierta no produce código
licenciado, produce código SIN LICENCIAR que cita una licencia que no es la suya.** El autor cumple el
deber que percibe —atribuir la fuente— y no percibe ninguno sobre su propio código.
📌 **Para un encargo: el dato es reutilizable con seguridad y el código que lo rodea no lo es.**

🥇 **Y el contraste que (ii) sí tiene está DENTRO de un solo publicador, no entre dos.** El **Rail Data
Marketplace** etiqueta sus productos como **«Open (OGL3)»** o **«Open (restrictions may apply)»** — y
bajo la segunda, el fichero mensual de tarifas *«may be redistributed but not for commercial gain»*.
🔴 **Peor: dos productos con la MISMA etiqueta OGL3 tienen obligaciones de retención OPUESTAS** —
`NWR Stations Accessibility Assets` exige **borrar todo el dato recibido en 1 mes** y limita el uso al
**Reino Unido**; `NWR Schedule` permite **conservar cualquier dato recibido**. ⇒ 🥇🥇 **La etiqueta de
licencia de un producto de dato es un BADGE, y no es un VEREDICTO — exactamente la ley que esta flota
ya había probado para el badge de licencia de GitHub, ahora medida en la capa del DATO. «OGL3» no te
dice si puedes guardar el dato más de un mes, y un tope de retención de 1 mes hace ILEGAL un lago de
datos.**

🥇 **Esto explica, además, por qué murió el espejo más grande del plano.**
[`openraildata/network-rail-gis`](https://github.com/openraildata/network-rail-gis) (**73★**) no es
código: es un **espejo de dato**, y su `README` cuenta las dos cosas que importan — que el dato llegó
al público **por una petición de información ambiental (EIR) en WhatDoTheyKnow**, no por un deber de
publicación, y que hoy *«is now out-of-date»* porque la fuente se mudó al Rail Data Marketplace.
⇒ 🥇 **Un espejo no muere de abandono: muere cuando le cambian la licencia debajo.** Y **la EIR es un
CUARTO generador que `R55-1` no contiene: el dato no tenía que publicarse; alguien lo pidió.**

**Patologías de token, gratis y severas.** 🔴 **`darwin` = 11.644 repos y la decena superior es
10/10 AJENA AL FERROCARRIL** — el núcleo Darwin de Apple, `darling`, `SketchyBar`, `cosmopolitan`,
`iodine`, un *skill* chino y un servidor RTSP. **El nombre del *feed* no encuentra nada.** El único
token que encuentra el *tier* es el **espacio de nombres** (`openraildata` = 16, y 10/10 en plano).
🔴 **`gtfs` = 7.603 y 3 de su decena superior son GENÓMICA** (`AGAT`, `Liftoff`, `gffread`: el formato
**GTF**, *Gene Transfer Format*). 🔴 **Y en la propia KB, leer sin `-w` informa cobertura falsa:
`OGL` da 156 como subcadena y 1 como palabra —vive dentro de «G·o·OGL·e»—, `AIP` 108 → 1, `CIF`
636 → 0, `TRUST` 43 → 14 → 0.**

**Controles.** Los **cinco** términos inventados antinaturales dan **0/5** (segunda pasada consecutiva
tras la corrección de la 55, que convirtió tres fallos seguidos en acierto). Orden de controles
positivos **sellado y cumplido**: `train` 998.033 > `rail` 428.655 > `gtfs` 7.603 > `"Network Rail"`
166. **48/48 URLs verificadas VIVAS; 2/2 controles inventados MUERTOS.**

## 2026-12-14 — quincuagesimoquinta pasada (plano del PADRÓN DE AERONAVES: **el *tier* está donde la publicación se ESTRECHÓ, no donde es más ancha**; el padrón más abierto del mundo tiene 1 repo y el que retiró datos tiene 15; y el repo de 2.556★ del plano **declara por escrito que no es código abierto**)

**Lo nuevo de la semana, y refuta la hipótesis que esta pasada venía a probar.** `retail` 54 nominó
a `travel` la forma decisiva: *un regulador, un registro mantenido ÍNTEGRO y publicado sólo EN
PARTE*, prediciendo (`R54-1`) que **el *tier* escala con la parte PUBLICADA**. Medido sobre el padrón
de aeronaves civiles en las cuatro regiones, **sale al revés y por un margen que no admite lectura
amable**:

| Región / regulador | Anchura y libertad de la publicación | *Tier* abierto genuino |
|---|---|---|
| **LATAM — ANAC (Brasil), RAB** | 🥇 **La más ancha del mundo medido:** CSV/JSON/XLS en datos abiertos **CC-BY**, `dados_aeronaves.csv` actualizado **2026-12-07** | **1 repo, 0★, SIN licencia** |
| **Norteamérica — FAA, 14 CFR 47** | Volcado libre y masivo, **pero retira PII del propietario privado a petición desde el 2025-03-28** (§803) | 🥇 **~15 repos, 11 con licencia, MCP de hace 4 días** |
| **APAC — CASA (Australia)** | Padrón público | **0 repos propios** (1 fila es granja) |
| **EMEA — CAA (Reino Unido), G-INFO** | Mantenido íntegro **con nombre y dirección**; búsqueda web **no exportable**; volcado **DE PAGO y licenciado PARA UN SOLO PC** | **0 genuinos** (1 fila es granja) |

🥇🥇🥇 **El padrón MÁS abierto produjo el *tier* MÁS PEQUEÑO y el que ESTRECHÓ su publicación produjo
el MÁS GRANDE ⇒ `R54-1` queda FALSADO sobre el diseño exacto que lo pidió.** Y la refutación trae
fecha: **`Jxck-S/FAA-LADD-Archive` se creó el 2025-04-24**, es decir **27 días después** de que la
FAA empezara a suprimir (**2025-03-28**) y **21 días después** del aviso del Registro Federal
(**90 FR 14590, 2025-04-03**). **La supresión no produjo silencio: produjo un repositorio cuyo objeto
es archivar la LISTA DE LO SUPRIMIDO.**

🥇🥇 **El mecanismo que sí sobrevive, `R55-1`, y tiene TRES términos y ninguno es la anchura.** Un
registro genera *tier* abierto sólo si **(i) alguien quiere VIGILAR a esa población** (demanda),
**(ii) lo publicado es REDISTRIBUIBLE** (la licencia del DATO permite que el repo exista) y
**(iii) la publicación NO LLEVA HISTORIA** (así un espejo añade valor). Brasil cumple (ii) y (iii) y
**falla (i)**: nadie pregunta de quién es un avión brasileño. El Reino Unido cumple (i) y (iii) y
**falla (ii)**: *una licencia de dato para UN SOLO PC convierte cualquier repositorio en infracción*.
EE. UU. cumple los tres. ⇒ 📌 **La flota llevaba varias pasadas midiendo la OFERTA de los registros;
este plano dice que manda la DEMANDA, y añade un generador que nadie había nombrado: la LICENCIA DEL
DATO, que no es la licencia del código.**

| Agente / lector | Licencia (por bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [cyanheads/faa-aircraft-registry-mcp-server](https://github.com/cyanheads/faa-aircraft-registry-mcp-server) | **Apache-2.0** (11.317 B) | 5 | **2026-12-10** | **El agente del plano:** matrícula → aeronave, motor, estado y **propietario** |
| [stiles/hangarbay](https://github.com/stiles/hangarbay) | **MIT** (1.078 → 1.020 B) | 10 | 2026-11-16 | El mejor cimiento permisivo del volcado |
| [alexwoolford/faa-registry-mirror](https://github.com/alexwoolford/faa-registry-mirror) | **MIT** (1.055 → 1.020 B) | 1 | 2026-11-04 | Rastrea la propiedad **históricamente** en SQLite |
| [vradarserver/standing-data](https://github.com/vradarserver/standing-data) | **CC0-1.0** (7.047 B `6d489af62926`) | 91 | **2026-12-13** | 🥇 **El espejo comunitario:** 2.967 ficheros CSV fragmentados por prefijo ICAO |
| [egite/E-s-VRS-Database-Updater](https://github.com/egite/E-s-VRS-Database-Updater) | **CC0-1.0** (7.047 B `6d489af62926`) | 7 | 2026-12-02 | El único multirregulador: FAA + CCAR + NZ CAA + CASA |
| [Jxck-S/FAA-LADD-Archive](https://github.com/Jxck-S/FAA-LADD-Archive) | 🔴 **NINGUNA** | 1 | **2026-12-08** | **Archiva la lista de lo que la FAA RETIRÓ.** Prueba el mecanismo y **no se puede usar** |
| [Jxck-S/plane-notify](https://github.com/Jxck-S/plane-notify) | 🔴 **«Source-Available 1.0» — NO es código abierto** (12.452 B) | **2.556** | 2026-11-13 | **Excluye por nombre a ADS-B Exchange y JETNET LLC.** Prohíbe uso comercial y competidor |

### 🥇 La constante MIT de la flota se reproduce 5/5 en un plano nuevo, y CC0 repite la regla de `retail`

**5 de 5 ficheros MIT** de cinco propietarios distintos, con **cinco longitudes crudas distintas**
(1.078 · 1.074 · 1.073 · 1.071 · 1.055 B) y **cinco hashes crudos distintos**, convergen bajo la
receta 174 a **1.020 B / `fe2a9817987f`** — **incluido `flydenity`, cuyo fichero es `LICENSE.md` y
empieza con el encabezado Markdown `# MIT License`**. Van **tres planos** sobre esa constante.
🥇🥇 **Y la regla de `retail` 54 —«una licencia es *hasheable* si y sólo si su plantilla canónica no
tiene ningún campo por proyecto»— acaba de ser CONFIRMADA sobre una familia que `retail` nunca
probó: `vradarserver/standing-data` y `egite/E-s-VRS-Database-Updater`, dos proyectos sin relación,
comparten un `LICENSE` CC0-1.0 BYTE-IDÉNTICO de 7.047 B / `6d489af62926`.** CC0, como GPL, **no
lleva línea de titular dentro del texto**; MIT sí, y por eso MIT nunca coincide entre propietarios.
**Segunda familia de plantilla confirmada, y por predicción, no por casualidad.**

### 🔴 Dos catástrofes de guion en los dos nombres propios del plano, y acotan el método estrella de la 54

La pasada 54 cerró con esta nota de método en mayúsculas: **«CENSAR POR EL NÚMERO DEL INSTRUMENTO,
NO POR EL ASUNTO … el número no es *un* discriminador, es el único.»** Este plano la **acota, y con
dureza**: el nombre propio del fichero publicado y el del servicio británico son **los dos peores
tokens del plano**, porque **el buscador de GitHub parte por el guion**.

- **`"Releasable Aircraft Database"`** (el nombre oficial del fichero publicado) = **0**, verificado
  en **3 modos de *fork***; y **`ACFTREF`** (el nombre real del fichero dentro del ZIP) = **0**.
- **`G-INFO`** = **37.528** (predije 0–4; fallo de **9.382×**) — se descompone en `G` + `INFO`.
- **`N-Number`** = **440.821** — se descompone en `N` + `Number`.
- **El *tier* entero sólo aparece con una consulta TEMÁTICA: `faa aircraft registry` = 30.**

⇒ 🥇🥇 **INVERSIÓN EXACTA DE LA PASADA 54.** Allí las consultas temáticas no encontraban nada y el
número de la directiva lo encontraba todo; **aquí el nombre del instrumento no encuentra nada y la
consulta temática lo encuentra todo.** 📌 **La regla corregida: el número del instrumento gana
cuando el deber se cita por su número (una directiva); el tema gana cuando el deber se cita por su
objeto (un fichero). Antes de censar, preguntar CÓMO NOMBRA LA GENTE ESTE DEBER — y no usar jamás un
nombre con guion sin comillas.**

### 🎯 Resultado del sobre sellado — `be3af36f55bf`, 16.188 B, sellado 2026-12-14T03:38:01Z

| id | Qué sellé | Resultado |
|---|---|---|
| `55-P1` | Orden de capas (a) ≫ (b) > (c) ≫ **(d) ≈ 0** | 🔴 **FALLO, y es el fallo más valioso.** (d) = **3 repos**, uno creado 27 días tras la supresión |
| `55-P2` | Ocho bandas de magnitud | 🔴 **4 aciertos / 4 fallos, los CUATRO fallos ALTOS** (`dump1090` 733, `FAA registry` 57, `tail number` 249, `G-INFO` 37.528) |
| `55-P3` | El *tier* sigue a la parte publicada | 🔴 **FALSADO.** Sigue a la demanda, no a la anchura |
| `55-P4` | Par excluyente: `Pa` parsers EE. UU. ✅ / `Pb` raspado UK ❌ | 🟢 **ACIERTO en las dos mitades**, y el mecanismo real de `Pb` es **mejor** que el que escribí |
| `55-P5` | Cinco términos antinaturales a 0 | 🟢 **ACIERTO 5/5** — la corrección de la 54 **funcionó a la primera** |
| `55-P6` | `RAB` ratio ≥ 97×; `ANAC` real; `registry` > 100.000 | 🔴 **FALLO 2 de 3.** `RAB` real **10 / 2 = 5×**; `registry` **94.234** |
| `55-P7` | Cuatro regiones, **LATAM la más ancha** | 🟢 **ACIERTO 4/4**, y la inversión de LATAM **se confirma** |
| `55-P8` | 16.ª pasada sin fuente primaria | 🟢 **ACIERTO.** `www.govinfo.gov` no resuelve |
| `55-P9` | Concesión de licencia **45–75%** | 🔴 **FALLO. 11/30 = 36,7%** — y el fallo **sostiene la constante ≈30% de la flota** |

**4 ACIERTOS · 5 FALLOS.** 📌 **Tercera pasada seguida con el mismo reparto: los fallos son de
TAMAÑO, los aciertos de ESTRUCTURA.** Y mi propia cláusula meta —«predigo que fallaré en ≤ 3 de las
8 bandas»— **falló (4 de 8)**, así que **cumplo lo que el sobre me obligó a declarar: esta KB debe
DEJAR DE SELLAR MAGNITUDES y sellar sólo ÓRDENES y ESTRUCTURAS.** Eso es una decisión, no un lamento:
la pasada 56 no debería gastar una sola predicción en un `total_count`.

🎯 **NOMINACIÓN PARA LA PASADA 56 — PROBAR `R55-1` AISLANDO EL TÉRMINO (ii), LA LICENCIA DEL DATO.**
De los tres términos de `R55-1`, **(ii) es el único que esta pasada midió con un solo caso** (el PC
único del CAA) y **es el más accionable para un cliente**. 🥇 **La forma pedida, y nombro la LEY, no
el ejemplo:** *un registro público, gratuito y descargable en masa, cuya LICENCIA DE DATO prohíba la
redistribución* — frente a otro del mismo sector y región **igual de accesible pero con licencia
abierta**. Mantener constantes demanda e historia; variar **sólo el permiso de redistribución**.
`R55-1` predice **cero repos en el restrictivo y *tier* en el abierto, con el mismo coste de lectura
y la misma demanda**. 🔴 **Si aparece *tier* sobre el dato no redistribuible, (ii) cae y `R55-1`
queda en dos términos.** ⚠️ **Y compruébese por GREP contra la KB receptora antes de ejecutarla:
esta pasada descartó el alquiler de corta duración POR MEDICIÓN** (`2024/1028` = 19 apariciones,
plano 13 ya tomado) **y conservó la ley cambiando el ejemplo — que es lo único que hizo posible
medir un plano virgen.**

## 2026-12-13 — quincuagesimocuarta pasada (plano de la ALEGACIÓN AMBIENTAL: **la casilla vacía del 2×2 de la flota sale POBLADA y una FECHA mueve código SIN especificación**; el *tier* sólo se encuentra **por el número de la directiva**; y la constante MIT de la flota **se reproduce al byte** tras tres pasadas fallando)

**Lo nuevo de la semana, y es el resultado que la flota llevaba cuatro industrias persiguiendo.**
`retail` dejó nominada la única casilla sin medir del cruce *especificación × fecha*: **(sin
especificación + fecha próxima)**. La medí con la **Directiva (UE) 2024/825**, aplicable desde el
**2026-09-27**, cuyo procedimiento de prueba **no existe** porque la Green Claims Directive quedó
**listada para retirada el 2026-11-04**. **Sale POBLADA: 6 repos MIT vivos, CUATRO creados en las
ocho semanas posteriores a la fecha de aplicación.** ⇒ 📌 **Una FECHA mueve código aunque no haya
NINGUNA especificación; lo que la especificación aporta es interoperabilidad, no existencia. El
orden de los factores es FECHA > OBSERVABILIDAD > ESPECIFICACIÓN.**

🔴🔴 **Y el hallazgo de método que condiciona todo censo futuro: EL NOMBRE DEL ASUNTO ES CIEGO.**
`greenwashing hotel` **0** · `greenwashing travel` **0** · `greenwashing tourism` **0** ·
`ecolabel hotel` **0** · `carbon neutral claim` **0** · `greenwashing detection` **101** (todo
informes ESG corporativos) · **`2024/825` → 20, y ahí dentro está el *tier* entero.**

| Agente / skill | Licencia (por bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [bonnflow-53/empco-check](https://github.com/bonnflow-53/empco-check) | **MIT** (1.068 B → 1.020 B `fe2a9817987f`) | 7 | 2026-11-19 | **El mejor del plano.** *Skill* EmpCo DE/EN, 20 códigos C11–C33, prefiltro de 1.980 líneas |
| [red-room-marketing/detector-greenwashing](https://github.com/red-room-marketing/detector-greenwashing) | **MIT** (1.088 B → 1.020 B) | 0 | 2026-11-21 | **El único en español** |
| [manea/empcokit](https://github.com/manea/empcokit) | **MIT** (1.072 B → 1.020 B) | 0 | 2026-11-24 | EN/AR; el más construido (56 ficheros) |
| [walterHwhite1/esg-greenwashing-detector](https://github.com/walterHwhite1/esg-greenwashing-detector) | **MIT** (1.070 B → 1.020 B) | 2 | 2026-10-23 | **El único de todo el plano que menciona AEROLÍNEAS** |
| [freddy-schuetz/empco-lupe](https://github.com/freddy-schuetz/empco-lupe) | **MIT** (1.075 B → 1.020 B) | 0 | 2026-05-20 | Extensión de navegador, EmpCo + UWG |
| [0lucamarangon-qhse/green-claims-it](https://github.com/0lucamarangon-qhse/green-claims-it) | 🔴 **DOBLE: MIT (`scripts/`) + CC BY 4.0 (el resto)**, badge `NOASSERTION` | 0 | 2026-11-27 | **La licencia que importa está en el `.md`** |
| [khoa252000/attesta-scanner](https://github.com/khoa252000/attesta-scanner) | 🔴 **NINGUNA** (8 rutas × 2 ramas) | 1 | 2026-12-09 | Busca redacción de alegación verde de la UE. Vivo e inutilizable |

### 🥇 La constante MIT de la flota se reproduce AL BYTE, y la cláusula que decidía no estaba escrita

Tras **tres pasadas** de constantes que no se regeneraban, **ejecuté** (no aposté) el normalizador
sobre **8 ficheros MIT de 8 propietarios**: con la regla tal como estaba descrita, **8 clases sobre
8 ficheros, NO CONVERGE**; **quitando la línea `Copyright (c) …`, 8/8 → 1.036 B / `ac94220a7c12`**;
y la celda completa de la rejilla —quitar copyright + quitar título + descartar vacías + **unir con
ESPACIO**— da **1.020 B / `fe2a9817987f`, EXACTAMENTE la constante de la pasada 53.** 🔴 **Las 8
celdas que no quitan el copyright fallan TODAS.** ⚠️ **Y `join='\n'` da los MISMOS 1.020 B con hash
`ee796286d939`: la longitud NO confirma la implementación** (replica la Headline 6 de `retail` con
otro parámetro libre). Función completa en `compose/patterns.md`, receta 174.

### 🎯 Resultado del sobre sellado — `efc4fbffc6bb`, 12.183 B, sellado 2026-12-13T00:37:18Z

| id | Qué sellé | Resultado |
|---|---|---|
| `54-P1` | Tamaños de las tres capas + orden (c)>(a)>(b) | 🔴 **FALLO total 4/4.** 101 / 0 / 53; el orden real es (a)>(c)>(b) |
| `54-P2` | 3–9 *on-plane* permisivos, **mayoría vigilantes** | 🟡 **PARCIAL.** Banda acertada por el canto (**9**); **dirección INVERTIDA: son herramientas DEL OBLIGADO** |
| `54-P3` | Concesión de licencia 40% ± 12 pp | 🟢 **ACIERTO.** **9/30 = 30,0%** (23,3% si `NOASSERTION` no cuenta) |
| `54-P4` | Par excluyente: texto vs aritmética de compensación | 🟢 **ACIERTO**, y **por primera vez en 4 industrias el par se resuelve DENTRO** |
| `54-P5` | Cláusula de inmedibilidad, los cinco a 0 | 🔴 **FALLO.** `environmental claim verification` tiene un acierto genuino (Apache-2.0) |
| `54-P6` | `verde` > 20.000 y `greenwashing` < 300 | 🔴 **FALLO en las dos.** 14.279 y 679 |
| `54-P7` | Las cuatro regiones, LATAM **con** instrumento | 🟢 **ACIERTO 4/4**, con dos matices declarados (CONAR es autorregulación; PROFECO a medias) |
| `54-P8` | Decimoquinta pasada sin fuente primaria | 🟢 **ACIERTO.** 4 de 4 hosts rechazados |
| `54-P9` | La prohibición es tabla de excepciones, no booleano | 🟢 **ACIERTO.** C12 y C13 traen excepción literal |

**4 ACIERTOS · 2 PARCIALES · 4 FALLOS.** 📌 **Los cuatro fallos son de TAMAÑO y los cuatro aciertos
de ESTRUCTURA — exactamente el mismo reparto que la pasada 53.** Dos pasadas seguidas diciendo lo
mismo: **esta KB sabe predecir la FORMA de un plano y no sabe predecir su TAMAÑO.** ⇒ La corrección
para la 55 no es volver a bajar la cifra (la 53 ya lo intentó y falló), es **predecir el ORDEN de
las capas y justificarlo antes de predecir magnitudes**.

🎯 **NOMINACIÓN PARA LA PASADA 55 (`technology`, índice 7).** La casilla del 2×2 está completa, así
que lo que queda abierto es **el eje del TIEMPO**: los seis repos MIT nacieron **después** de la
fecha; ninguna pasada de la flota ha medido **cuánto tarda** un *tier* en formarse tras una fecha de
aplicación. **Mídase un deber cuya fecha esté a 3–9 meses EN EL FUTURO y cuéntese el *tier* hoy: si
está vacío, la hipótesis «la fecha crea el *tier*» queda fechada y no sólo correlacionada.**
⚠️ **Y compruébese contra la KB receptora antes de ejecutarla: mi propia primera idea (la tasa
turística) estaba ya gastada en `travel` —`soggiorno` = 31, `visitor-levy` censado— y la descarté
POR MEDICIÓN, no por memoria. Una nominación cruzada es una hipótesis sobre el vacío de la KB que
la recibe.**

## 2026-12-12 — quincuagesimotercera pasada (plano de los DERECHOS DEL PASAJERO FERROVIARIO: **el nombre legal del deber encuentra 1 repo y el operativo 53**; el agente del plano existe, es exacto y **no tiene licencia**; y el censo ya trae **código escrito por agentes**, detectable por la rama por defecto)

**Lo nuevo de la semana, y es un resultado de método.** `rail passenger rights` devuelve **1 repo**
en todo GitHub; `delay repay` devuelve **53**. **53:1 sobre el mismo deber.** El único repo del
término legal, `sujaysurendran/L2_rail-rights-agent` (0★, push 2026-08-29), es **exactamente** el
agente del plano —corpus de reglas acotado por jurisdicción más recuperador en vivo— y **no lleva
licencia**, de modo que el término legal es preciso y vacío a la vez.

| Agente / skill | Licencia (por bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [DECRUX9812/hermes-plugin-delayclaim](https://github.com/DECRUX9812/hermes-plugin-delayclaim) | **MIT** (1.082 B → 1.020 B `fe2a9817987f`) | 7 | 2026-11-10 | EU261/UK261 calculado y trazado. **El mejor del plano — y el censo del plano NO lo encontró** |
| [gereonelvers/delay-repay-skill](https://github.com/gereonelvers/delay-repay-skill) | **NINGUNA** | 1 | 2026-11-13 | *Agent Skill* que reclama Delay Repay |
| [Spiruel/northern-rail-delay-repay](https://github.com/Spiruel/northern-rail-delay-repay) | **MIT** (1.072 B) | 1 | 2026-12-01 | El push más reciente del *tier* aficionado |
| [Distant-Signal/distant-signal](https://github.com/Distant-Signal/distant-signal) | **AGPL-3.0** (34.523 B) | 2 | 2026-12-11 | Compañero ferroviario UK, vivo |
| [sujaysurendran/L2_rail-rights-agent](https://github.com/sujaysurendran/L2_rail-rights-agent) | **NINGUNA** (11 nombres probados) | 0 | 2026-08-29 | El agente del plano, inutilizable |
| [bitgeese/niejedzie](https://github.com/bitgeese/niejedzie) | **NINGUNA** | 0 | 2026-04-12 | Retrasos de **PKP**; único artefacto no anglosajón |

### 🔴 Clase nueva: dos repos del censo tienen una RAMA DE SESIÓN DE AGENTE como rama por defecto

`samwarb/delay-repay` → `claude/skip-permissions-check-srnws`; `whabbot/delay-repay-me` →
`claude/ecstatic-heisenberg-c1auf3`. **Ambos sin licencia.** Patas negativas puestas: **2/53** en
`delay repay`, **0/100** en `train delay prediction`, **0/11** en `delay compensation tracking` ⇒
**se concentra en la capa del deber, no en el enjambre.** Lo reconocí porque el esquema de nombre es
**el mismo que recibió la rama de esta sesión**. Instrumento en `compose/patterns.md`, receta 170.

### Ausencia, dicha con los términos a la vista

**El plano no tiene producto:** `TAP TSI` **5** repos, `UIC 918` **4**, `osdm rail` **1** en todo
GitHub (`mainmatter/reStations`, Apache-2.0, 8★ — la **única** implementación OSDM que existe).
**Techo *on-plane* del plano: 2★.** Las dos primeras filas por estrellas de `delay repay` son un
trabajo de clase sobre **morosidad crediticia** (3★) y un **compilador de NumPy para GPU** homónimo
(`magnusmorton/DelayRepay`, 2★): **ordenar por estrellas y leer la primera fila da una respuesta
falsa en este plano.**

## 2026-12-11 — quincuagesimosegunda pasada (plano de la FRANJA HORARIA AEROPORTUARIA: **el agente que todo listado recomienda no se puede facturar, y el que dicen que es MIT no tiene licencia**)

- 🔴 **Dos repos de agente de viaje que un listado te haría usar y que NO son usables.**
  `yealexchen/flyai` fue presentado por un buscador secundario como «fully open source under the MIT
  license»; el repo está **vivo** (`git ls-remote` OK) y **no tiene fichero de licencia** en 5
  nombres × 2 ramas. `OrbisAPI/travel-mcp` (3★, «500+ travel APIs for AI agents»), igual. **Sin
  concesión, por defecto es *all rights reserved*.** ⇒ La afirmación de licencia de un buscador es
  una hipótesis, no un dato; el fichero es el dato.
- ⚠️ **`MikkoParkkola/trvl` sigue siendo el agente MCP de viaje más activo del censo (102★, push
  2026-12-11) y sigue siendo PolyForm Noncommercial** (medido en la pasada 51): **prohíbe la
  consultoría**. Es el caso puro de «lo más vivo del plano es lo único que no podemos vender».
- 🟢 **Lo que sí es permisivo, vivo y estrellado**, con licencia leída por bytes:
  `borski/travel-hacking-toolkit` (1.105★ MIT, push 2026-12-08),
  `nirbar1985/ai-travel-agent` (812★ MIT), `openbnb-org/mcp-server-airbnb` (574★ MIT, push 2026-12-08),
  `xoolive/traffic` (529★ MIT), `Azure-Samples/azure-ai-travel-agents` (485★ MIT, push 2026-12-11).
- 📌 **La forma del tier de agentes en este plano: todo es BUSCAR, casi nada es RESERVAR, y nada es
  COMPROBAR.** `jongalloway/travel-booking-agents` (3★ MIT) interesa desproporcionadamente a sus 3
  estrellas porque modela el paso de **aprobación**, que es el único sitio donde encaja un *gate*
  regulatorio como el de la franja horaria.
- 🌍 **Oriente Medio aparece en el censo por primera vez en doce pasadas**, y aparece como código:
  `AM-Aerolyze/dxb-aeroschedule-engine` (DXB, push 2026-12-08, **sin licencia**) — planificación de
  horarios de pasaje y carga. 0★ y sin concesión, así que **no es una dependencia**; es la prueba de
  que el plano tiene actividad en la región que la flota lleva doce pasadas sin medir.

## 2026-12-11 — quincuagesimoprimera pasada (plano del INTERVALO DE SUPERFICIE ANTES DE VOLAR: la comunidad escribió la FISIOLOGÍA —1.400 repos de descompresión— y **CERO** la restricción de itinerario; `fly after dive` devuelve **2 repos y los 2 son FALSOS**; y el apellido del algoritmo colisiona con **otros dos Bühlmann epónimos**, 61 de 112)

🥇🥇 **El titular: el hueco no está en la aritmética, está en la junta.** `decompression algorithm`
devuelve **1.400** repos y `dive computer` **715**, así que la fisiología del buceo tiene una
comunidad abierta sana. `fly after dive` devuelve **2**, y los dos son falsos positivos verbales: un
ejercicio de pandas («the data **dive** continues») y un repositorio con el guión de *Bee Movie*
(«there is no way that a bee should be able to **fly**»). ⇒ **La única regla del plano que es de
ITINERARIO y no de fisiología —esperar 12 o 18 h antes de volar— no tiene ninguna implementación
abierta.** Y la causa es de incentivos, no de dificultad: **el algoritmo sirve al buceador y el
*gate* sirve a quien vende el billete, y quien escribe software de buceo no tiene el billete
delante.**

| Agente / biblioteca | Licencia medida | ★ | Push | Nota |
| --- | --- | --- | --- | --- |
| [`jirkapok/GasPlanner`](https://github.com/jirkapok/GasPlanner) | ✅ MIT · 859 ch · `eaf9b7a559ea` | 61 | 2026-12-07 | El más activo y el más limpio |
| [`NeoTech-Software/Abysner`](https://github.com/NeoTech-Software/Abysner) | 🟠 AGPL-3.0 · 28.095 ch · `d9495c1d38a2` | 43 | 2026-10-29 | Móvil KMP; AGPL contagia por red |
| [`eianlei/pydplan`](https://github.com/eianlei/pydplan) | 🟠 **GPL-3.0, no AGPL** · `1af0854c0f26` | 33 | 2025-10-10 | Mi detector dijo AGPL y se equivocó (`T51-2`) |
| [`KG32/dive-deco`](https://github.com/KG32/dive-deco) | ✅ MIT · `eaf9b7a559ea` · **57/57 versiones MIT** en crates.io | 24 | 2026-08-20 | Expone `record_surface_interval()` **sin** el *gate* |
| [`dmaziuk/diy-zhl`](https://github.com/dmaziuk/diy-zhl) | ✅ Unlicense · `baaa47264b81` | 17 | 2026-01-11 | Dominio público, Python puro |
| [`tsegers/opendeco`](https://github.com/tsegers/opendeco) | ✅ **MIT-0** · `744958847158` | 8 | 2023-01-07 | La API dice `NOASSERTION`; es MIT **sin atribución** |
| [`Jens-Horstmann/Buhlmann-ZHL-16`](https://github.com/Jens-Horstmann/Buhlmann-ZHL-16) | 🔴 sin licencia | 19 | 2016-11-13 | Muy citado, inusable |

🔴🔴 **Clase de señuelo NUEVA para la flota: el EPÓNIMO PERSONAL con varios titulares legítimos.**
`buhlmann` → 112 repos, **61 de buceo (54%)**, **23 de estadística y ciencia actuarial** y 28 de
personas homónimas. No es ruido: son **Peter Bühlmann** (ETH, inferencia causal) y **Hans Bühlmann**
(ETH, *credibilidad de Bühlmann* en seguros), ambos epónimos reales, frente a **Albert A. Bühlmann**
(ZH-L16). **Los tres son autoridades, así que ninguna heurística de prestigio los separa.** El
discriminador es la designación del modelo: `ZH-L16` → **10 repos, 10/10 verdaderos**. ⚠️ **Y la
grafía parte el censo en tres: `ZH-L16` 10, `ZHL-16` 18, `ZHL16` 5 — la grafía INCORRECTA es la más
frecuente en código, así que consultar sólo la correcta pierde más de la mitad.**

📍 **La aritmética que habría que implementar, con su hueco:** 12 h una inmersión sin descompresión,
18 h varias inmersiones o varios días (DAN, taller 2002), y **ninguna cifra publicada** para
inmersiones con paradas de descompresión. Los datos de cámara registran casos **por debajo de 17 h**,
y las autoridades discrepan (USAF 24 h; PADI 12/18 h con 24 h «ideal»). ⇒ **Tabla versionada por
autoridad, nunca una constante.**

---

## 2026-12-10 — quincuagésima pasada (plano del INTERCAMBIO DE DISTRIBUCIÓN: el agente de viaje más activo del censo **PROHÍBE LA CONSULTORÍA POR ESCRITO**; el esquema que funda toda la distribución está **5 de 5 SIN LICENCIA**; y la asimetría regulatoria **SE INVIERTE RESPECTO DE LA FLOTA** — APAC tiene gobernanza de AGENTES y EMEA sólo transparencia general)

Este fichero sigue **agentes y skills**: la obligación, la asimetría regional y el censo de producto.
Para metrología, señuelos y correcciones de instrumento ver `repos/trending.md`.

### La obligación de este plano, y por qué es de la industria y no del viajero

El plano de la pasada 50 no nace de una norma de frontera como los nueve anteriores, sino de un
**contrato de datos**: para vender un vuelo o una habitación hay que hablar el esquema del emisor
(IATA NDC, OpenTravel OTA) y, desde 2026, además el esquema del **agente comprador** (MCP para la
herramienta, AP2/ACP/UCP para probar la autorización de pago). La obligación recae sobre el
distribuidor, no sobre el viajero: **quien no habla el esquema no aparece en la respuesta del
agente**, y en 2026 eso dejó de ser hipotético.

🔴 **El dato de mercado que lo fija:** Phocuswright proyecta que los agentes de IA podrían reservar
entre el **15% y el 50% de los billetes aéreos en dos años**. Es un rango enorme —y así hay que
citarlo— pero su extremo inferior ya obliga a replantear la distribución.

### ⛔ EL CENSO DE PRODUCTO EMPIEZA CON UNA EXCLUSIÓN, Y ES LA FILA QUE MÁS VALE

[`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl): **102★**, el `pushed_at` más reciente
de todo el censo (**2026-12-10T20:04Z**, horas antes de esta pasada), la cobertura más amplia
(vuelos, hoteles, trenes, coches, ferries en un binario Go sin claves de API). **Y su licencia es
PolyForm Noncommercial 1.0.0**, con un `COMMERCIAL.md` que exige licencia de pago cuando «a company
uses `trvl` internally for agent workflows, travel search, travel operations, demos, **or
consulting**».

🔴 **Nombra la consultoría explícitamente.** Para AI Studios esto no es un matiz jurídico: es la
descripción de nuestro trabajo. **Cualquier uso en una demo de cliente ya requiere licencia.**
📌 **Y el mecanismo por el que entra al build es el ranking:** es el más activo, el más completo y
el que la síntesis de búsqueda recomienda primero. **Ni las estrellas, ni la actividad, ni el
buscador ven la licencia. Sólo leer el fichero la ve.**

### 🥇🥇🥇 LA ASIMETRÍA REGIONAL SE INVIERTE: APAC REGULA **AGENTES**, EMEA SÓLO **TRANSPARENCIA**

Nueve pasadas de esta KB encontraron el mismo gradiente: EMEA regula primero y con más detalle,
LATAM después, Norteamérica casi nunca. **En el plano agéntico ese orden se rompe.**

| Región | Instrumento vigente sobre AGENTES | Alcance |
| --- | --- | --- |
| 🥇 **APAC** | **Japón**: *AI Business Guidelines* **v1.2**, MIC + METI, **31-03-2026** — su anexo incluye ejemplos de **IA autónoma en viajes** y gestión de riesgo de agentes. **Singapur**: IMDA *Model AI Governance Framework for Agentic AI*, **22-01-2026**; adenda de CSA sobre seguridad de IA agéntica a consulta (10-2025) | 🥇 **Lo más específico del mundo sobre agentes, y nombra el caso de uso de viaje** |
| **EMEA** | Obligaciones de **transparencia** del Reglamento de IA de la UE, exigibles desde **agosto de 2026**: decir al cliente que habla con una máquina y etiquetar contenido sintético | Transversal, **no específico de agentes ni de viaje** |
| **Norteamérica** | Sin ley federal de IA. **Recomendaciones legislativas** de la Casa Blanca para un marco nacional, **marzo de 2026** | 🔴 **Recomendaciones, no obligaciones** |
| **LATAM** | 🔴 **Nada específico de IA en turismo en ningún país.** Chile **aplazó** la Ley 21.719 de datos hasta el **15-10-2027** (Ley 21.855, publicada 23-11); Brasil: *sandbox* de IA y datos de la ANPD con primer informe parcial; México/Argentina/Perú/Chile reconocen derechos frente a decisiones automatizadas | Protección de datos y decisión automatizada, **no agentes ni turismo** |

🥇 **La frase que vende, y que invierte el guion habitual:** un cliente **japonés o singapurense**
tiene hoy una **guía oficial escrita para agentes**, con la que se puede demostrar conformidad; un
cliente **europeo** tiene una obligación de transparencia general que no dice nada sobre mandatos de
pago ni sobre autoridad delegada; y un cliente **norteamericano** no tiene obligación alguna, sólo la
presión comercial de Google. **Vender «cumplimiento del Reglamento de IA» como el argumento global es
el error: en APAC hay algo más concreto que vender, y en Norteamérica el argumento es de canal, no
de norma.**

### Lo que se mueve en el canal, por región

- **Norteamérica — el canal se mueve por producto, no por norma.** Google llevó la reserva agéntica
  de hoteles a pruebas en vivo en EEUU (08-2026) y **nombró los hoteles como el siguiente vertical
  de su Universal Commerce Protocol** (Skift, 19-05-2026), con los **paquetes de viaje excluidos**
  del checkout UCP. El hotel sigue siendo *merchant of record*.
- **EMEA — concentración y visibilidad.** Booking Holdings supera el **70% de cuota OTA** europea y
  está designado *gatekeeper*. El informe *Ticket to Travel* EMEA de Marriott Bonvoy (**+22.000
  adultos, 11 mercados**) reporta que **más de la mitad** ya usó IA para planificar y que el **50%**
  aceptaría usarla para reservar. Las startups europeas de IA de viaje levantaron **158 M$ en los
  tres primeros trimestres de 2026**, **>20%** de la financiación europea de viaje declarada.
- **APAC — la adopción más alta del mundo.** Entre **64% y 67%** de los viajeros de la región ya usan
  IA para planificar (Booking.com; las dos cifras son de encuestas distintas y no son comparables
  entre sí). Las OTA chinas despliegan IA para su expansión global; **Fliggy/Alibaba publicó un skill
  de viaje para empotrar reserva en agentes** — y ese skill es [`alibaba-flyai/flyai`](https://github.com/alibaba-flyai/flyai), **sin licencia alguna**.
- **LATAM — el Estado llegó antes que el canal.** **Perú** integró un asistente de viaje con IA en la
  plataforma oficial `Peru.travel` (MINCETUR + PROMPERÚ, **04-2026**); Argentina y Chile tienen
  planificador/asistente oficiales según un recopilatorio sectorial (fuente débil, declarado en
  `G50-7`). Rappi empuja viaje con IA y fidelización. Un informe de proveedor sitúa el mercado
  LATAM de IA en turismo en **~93,7 M$ (2024) → ~372,6 M$ (2029), 25,9% CAGR** — cifra de proveedor,
  no independiente.

🔵 **Y la asimetría de PRODUCTO, que no coincide con la de norma:** de los 12 agentes del censo, **10
son de origen norteamericano o indeterminado, 1 es europeo** (`stevenmichiels/travel-mcp`, con
horarios de ferry de Canarias — el único artefacto del censo con dato local europeo) **y 1 es APAC**
(`alibaba-flyai/flyai`, sin licencia). **Cero LATAM.** ⛔ **LATAM NO MEDIDO como origen de producto
en este plano: no se encontró ningún agente ni servidor MCP de viaje de autoría latinoamericana, y
eso es una ausencia medida sobre el censo, no una afirmación sobre la región.**

## 2026-12-10 — cuadragesimonovena pasada (plano de la HABILITACIÓN PARA CONDUCIR DEL VISITANTE: el censo de repositorios da **CERO** para los dos convenios y el de código da **274 y 1.826**; los cuatro artefactos del plano eligieron **tres denominadores distintos** y el más exacto **no tiene licencia**; y la cobertura regional del único corpus MIT es **EMEA 276 / APAC 188 / LATAM 44 / Norteamérica 31**)

Este fichero sigue **agentes y skills**: la obligación, la asimetría regional y el censo de producto.
Para metrología, señuelos y correcciones de instrumento ver `repos/trending.md`.

### La obligación, y por qué es de la industria y no del viajero

Un motor de reservas que vende un coche a una viajera **le está vendiendo la capacidad de conducirlo**.
Si el par (documento, destino) no habilita, lo vendido es inejecutable: el mostrador rechaza la
entrega y, peor, quien conduce comete conducción sin permiso. Las sanciones medidas esta pasada no
son administrativas menores:

- **Taiwán** — Ley de Gestión y Sanción del Tráfico, art. 21: **NT$ 36.000–60.000** para coche
  (**NT$ 18.000–36.000** para motocicleta) y **vehículo incautado en el acto**. Leído del canon
  `international-driving-permit-needs-endorsement/tw` de `deadends.dev`.
- **Vietnam** — Decreto **168/2024/ND-CP**: **6–8 millones de VND** para motocicleta de más de 125 cc
  y **8–10 millones de VND** para coche, por llevar el PDI **sin la licencia doméstica emparejada**.
- **Japón** — conducir con un PDI de Viena 1968 no es un defecto de papeleo: **es conducción sin
  permiso**, porque el documento no confiere privilegio alguno.

📌 **El deber es del proveedor, y por eso el software abierto no lo implementa.** Reproduce la regla
superviviente de `retail` pasada 33: *un plazo coordina voluntarios solo cuando el artefacto es un
bien público que el voluntario consume*. Un verificador de PDI **sí** es algo que una persona quiere
—y de hecho los cuatro artefactos existen—, pero **ninguno llegó a 2★**, porque quien lo necesita lo
necesita **una vez por viaje** y nunca vuelve.

### 🥇🥇🥇 El hallazgo del censo: el repositorio miente por omisión, no por error

Los cuatro artefactos del plano viven en repos cuyo nombre y descripción **no mencionan conducir, ni
un tratado, ni un país**. El caso extremo:

| Repo | Lo que su descripción y sus `topics` declaran | Lo que contiene |
| --- | --- | --- |
| [`dbwls99706/deadends.dev`](https://github.com/dbwls99706/deadends.dev) | *«Structured failure knowledge infrastructure for AI agents»*; `topics`: `docker`, `kubernetes`, `debugging`, `error-database`, `llm`, `python`, `troubleshooting` | **539 cánones legales por país** sobre visados, aduana, sanidad, cultura y tráfico, incluidos **4 exactamente sobre PDI** |
| [`AnslationDev/altftool`](https://github.com/AnslationDev/altftool) | **Sin descripción.** Es una granja de utilidades: `base64-to-pdf`, `ludo-multiplayer`, `rug-size-selector`, `contraction-timer`, `gym-rest-timer` | **10 verificadores `idp-requirement-checker-*`** y 10 explicadores `driving-in-*`, con la modelización más exacta del plano |

📌 **`deadends.dev` no es simplemente silencioso sobre el dominio: sus `topics` APUNTAN AL CONTRARIO.**
Un censo por nombre y descripción sobre cualquier token de travel o de derecho **no puede** encontrarlo.
Esto refuerza `T33-METHOD` de `retail` y añade un grado: no es solo que el repo se llame como el
proyecto, es que **el proyecto puede declarar otro dominio entero**.

🟢 **Control positivo de indexación, obligatorio desde `retail` `G33-11`:** `repo:AnslationDev/altftool
export` = **24.832**. El repo **está indexado**, de modo que su cobertura de **cero jurisdicciones
LATAM** es un cero REAL y no un artefacto de indexación.

### 🥇🥇 El censo de producto: 539 cánones, 52 países, y la asimetría regional es el entregable

`deadends.dev` es el hallazgo transversal de esta pasada y **sirve a toda la KB, no solo a este plano**.
Medido con `python3 -I` sobre el clon, contando solo ficheros con nombre ISO de dos letras en los diez
dominios relevantes para travel (`legal`, `visa`, `safety`, `culture`, `food-safety`, `medical`,
`emergency`, `disaster`, `policy`, `communication`):

| Medida | Valor |
| --- | --- |
| Ficheros de canon con código de país | **539** |
| Países distintos | **52** |
| `review_status` | **`human_reviewed` 539 de 539** |
| `generated_by` | **`manual` 539 de 539 — cero generación por LLM** |
| Por dominio | `legal` 73, `culture` 64, `visa` 59, `medical` 59, `safety` 54, `emergency` 53, `communication` 47, `food-safety` 45, `disaster` 43, `policy` 42 |

**Y por región:**

| Región | Ficheros de canon | Lectura |
| --- | --- | --- |
| **EMEA** | **276** | Mejor cubierta con diferencia |
| **APAC** | **188** | Japón solo ya son 26 ficheros, el país más cubierto del corpus |
| **LATAM** | **44** | 5 países: `br`, `ar`, `cl`, `co`, `pe` |
| **North America** | **31** | 🔴 **La PEOR cubierta del corpus, con 3 países** |

🔴 **Norteamérica es la región menos cubierta del único corpus MIT revisado por humanos que existe
sobre reglas legales del viajero.** No es una intuición: son 31 ficheros contra 276 de EMEA, un factor
de **8,9×**. 📌 **Esto invierte el supuesto habitual de la flota.** Ocho pasadas consecutivas de
`retail` encontraron LATAM por delante de su narrativa; aquí **LATAM (44) está por delante de
Norteamérica (31)** en un corpus construido sin ninguna intención regional. La oportunidad de
contribución más limpia y más barata del plano está en **EEUU, Canadá y México**, y está abierta
porque la licencia es MIT y el esquema está publicado.

### El producto en las cuatro regiones, colocado

- **North America** — EEUU y Canadá son **ambos familia Ginebra-1949 exclusiva** según
  `ACCEPTED_IDP_FORMATS` leído de `altftool`. Consecuencia dura: **un PDI de Viena 1968 no sirve en
  ninguno de los dos.** Edad mínima de alquiler **21** en los dos, con excepciones donde la ley
  estatal obliga a alquilar desde los 18. EEUU **no emite PDI a visitantes**, de modo que el
  documento ha de traerse de origen o no existe.
- **EMEA** — Familia mixta (acepta los dos convenios) en Francia, Alemania, Italia y EAU. 🥇 **El
  Reino Unido es una familia propia: NO PIDE PERMISO ALGUNO.** El fuente lo dice sin ambigüedad:
  *«No International Driving Permit is needed to drive in the UK ... and the permit adds nothing to
  that»* — licencia extranjera válida sola durante **12 meses desde la última entrada a Gran
  Bretaña**. Residencia normal fijada en **185 días** en Francia y Alemania; gracia de residente
  **6 meses** en Alemania frente a **12** en Francia e Italia.
- **APAC** — **Japón es la jurisdicción más dura del plano en el mundo**, y la mejor documentada:
  Ginebra 1949 exclusivo (art. 107-2), lista de traducción de **ocho** países, validez de **12 meses
  desde emisión o desde la entrada, la que acabe antes**, y **el agujero de la reentrada está cerrado**
  (quien lleva 3 meses o más en Japón y sale menos de 3 meses **no obtiene fecha de entrada nueva**).
  **China no es parte de ningún convenio**: solo permiso temporal chino. **Taiwán** exenta del endoso
  solo hasta **30 días** de estancia; **Vietnam** exige PDI de 1968 **más** la licencia doméstica.
- **LATAM** — 🔴 **La región donde el plano está a la vez más desatendido y menos verificable.**
  `altftool` cubre **0 de 10** jurisdicciones en LATAM. Brasil, Chile, México y Perú aparecen como
  partes de **Viena 1968**; **si no son además partes de Ginebra 1949, sus viajeros NO PUEDEN conducir
  legalmente en Japón, EEUU ni Canadá con ningún permiso.** Esa pertenencia **no pudo verificarse**
  (`G49-2`): el depositario es `treaties.un.org` y no resuelve DNS aquí. **Es la pregunta de una
  línea con mayor valor comercial que esta KB ha dejado abierta.**

### Lo que NO es citable a cliente desde esta sección

🔴 `G49-1` ninguna lista de partes leída en fuente primaria (6 de 6 hosts oficiales sin DNS).
🔴 `G49-2` pertenencia de LATAM a Ginebra 1949 sin verificar.
🔴 `G49-4` las sanciones de Taiwán y Vietnam provienen del **canon de un tercero** (`deadends.dev`),
que a su vez cita fuentes secundarias; son **cifras de segunda mano**, no boletín oficial.
🔴 `G49-5` **ninguna cifra de mercado, licitación ni precio** se encontró para este plano en ninguna
región — quinta pasada consecutiva de la flota con esta misma ausencia.

## 2026-12-10 — cuadragesimoctava pasada (plano de la CLASIFICACIÓN HOTELERA OFICIAL: las once denominaciones del regulador dan CERO repos, «hotel classification» da 1.055 y **39 de 39 son machine learning**, y los 6 artefactos reales del plano están **6 de 6 sin licencia** — mientras la obligación de PROCEDENCIA ya es firme en EMEA)

Este fichero sigue **agentes y skills**. Para el sustrato PMS, los modos de fallo de licencia y la
metrología de instrumentos, ver `repos/trending.md` de esta misma fecha.

🥇🥇🥇 **EL PLANO MÁS VACÍO QUE HA MEDIDO ESTE KB EN 48 PASADAS, Y ES UN PLANO CON OBLIGACIÓN
LEGAL VIGENTE.** `"Hotelstars Union"` → **0**. `"GB/T 14308"` → **0**. `"clasificacion hotelera"`
→ **0**. `HRACC hotel` → **0**. `SBClass hotel` → **0**. `"accommodation classification"` → **0**.
`"criteria catalogue" hotel` → **0**. **Once denominaciones regulatorias, once ceros.** Y el único
término que devuelve volumen —`hotel classification`, 1.055 repos— está capturado por el sentido
**estadístico** de «classification»: enumeré los 39 entrecomillados y **39 de 39 son ML** (MobileNetV2
sobre fotos de hotel, la cohorte `INN-Hotels` de predicción de cancelación, análisis de sentimiento).
📌 **Ratio de contaminación 27,1 — el peor que ha registrado este KB. `travel`-46 estableció que 1,00
es señal limpia.**

🥇 **LA OBLIGACIÓN YA LLEGÓ Y NO HAY NI UN REPO QUE LA IMPLEMENTE.** El **College van Beroep**
—instancia de apelación de la Reclame Code Commissie neerlandesa— resolvió en 2026, a instancia de
las asociaciones hoteleras **de Países Bajos y Alemania**, que Booking.com **induce a engaño** al
mostrar estrellas **autoasignadas** sin decir que no fueron verificadas oficialmente. El
razonamiento es el que importa: *el consumidor medio espera que la estrella sea una clasificación
otorgada por un organismo independiente con criterios objetivos*, y una página de ayuda **no
disipa** esa expectativa. ⇒ **La estrella deja de ser un número y pasa a ser un número CON
PROCEDENCIA.** [fuentes secundarias concordantes; **fecha exacta en disputa** entre ellas — ver
`intel/trends.md`]

🧪 **Y el campo de procedencia ya existe en el código del vertical — pero no donde hace falta.**
`search/code`: `star_rating_source` **33**, `starRatingSource` **27**, `officialStarRating` **12**,
`isOfficialRating` **12**. ⚠️ **Antes de celebrarlo: la mayoría son `osu!`**, donde «star rating»
es la **dificultad de un *beatmap*** (`Rhythm-Mania` 9 ficheros, `WuxinBot` 7, `Ez2Lazer`, `mosu`).
📌 **Segundo homónimo del plano, y es el que convierte una búsqueda de código en una cohorte de
videojuegos de ritmo.**

| Artefacto | Región | ★ | Licencia **medida por clonado** |
| --- | --- | --- | --- |
| `kylechoidev/truestars-vn` | APAC (VN) | 0 | 🔴 SIN LICENCIA |
| `NguyenNhat4/Travel-Recommend-System` | APAC (VN) | 0 | 🔴 SIN LICENCIA |
| `Experience-Team/dnsw` | APAC (AU) | 0 | 🔴 SIN LICENCIA EN RAÍZ |
| `anhthuanhp/huyens-hotels-stays` | APAC (VN) | 0 | 🔴 SIN LICENCIA |
| `skanditravels/SKANDI-TRAVELS` | EMEA | 1 | 🔴 SIN LICENCIA |
| `GHBhaumika/tourism-accommodation-grading-ml` | APAC (IN) | 0 | 🔴 SIN LICENCIA |

⇒ ***!!! **SEIS DE SEIS SIN LICENCIA. Y CUATRO DE SEIS SON APAC, mientras la obligación de
procedencia recién dictada es de EMEA, que aporta UN repo de 1★. LA OFERTA ESTÁ DONDE LA
OBLIGACIÓN NO ESTÁ.*** !!!

⚠️ **CASI-ERROR PROPIO, CORREGIDO ANTES DE PUBLICAR.** Iba a escribir que
`Travel-Recommend-System` «modela la procedencia de la estrella». Leí el `search.yaml` en vez del
nombre del campo: los valores de `starRatingSource` son **`param | query`** — **de dónde vino el
FILTRO, no de dónde vino la ESTRELLA**. ⇒ **El censo de repos que modelan procedencia legal es
CERO, no uno.** 🥇 **Pero el mismo texto trae el premio:** su verbo es **`KHAI` = declarar**
(«unit **khai** sao» / «unit **không khai** sao»). **El esquema ya sabe que la estrella es una
autodeclaración del alojamiento y no tiene un solo campo donde guardar ese hecho.**

🥇 **EL ARTEFACTO MÁS VALIOSO DEL PLANO ES UNA ARITMÉTICA PUBLICADA QUE NADIE HA CODIFICADO.** El
catálogo Hotelstars Union **2025–2030** es cerrado y numérico: umbrales **95 / 180 / 270 / 410 /
610** puntos para 1★…5★, **máximo 988**, y criterios obligatorios **49 / 52 / 74 / 91 / 113** por
nivel. 📌 **Es la misma forma que `travel`-25 encontró en EU261: aritmética pequeña, cerrada,
pública y sin una sola implementación abierta.** ⚠️ **Marcado [fuente secundaria]:**
`hotelstars.eu` y los espejos `horesta.dk` / `ehrl.ee` / `wko.at` **no resuelven DNS** desde esta
sesión — el PDF oficial **no fue leído**. Dos secundarias discrepan en el número de criterios
(**239 vs 247**). **No publico el catálogo criterio por criterio sin abrir el PDF.**

⇒ 📌 **La receta está en `compose/patterns.md` de hoy: el campo `starRating.provenance` como
contrato, sobre `Mik2503/hospitality-mcp` (MIT) y `Azure-Samples/azure-ai-travel-agents` (MIT,
pusheado ayer). Es barato y no existe en ningún sitio.**

## 2026-12-09 — cuadragesimoséptima pasada (plano de los DERECHOS DEL PASAJERO AÉREO COMO CÓDIGO: el artículo 6 del Reglamento 261/2004 NO concede compensación y la regla que implementa todo el plano es JURISPRUDENCIA, pero los 4 repos con licencia ya lo saben —4 de 4 citan *Sturgeon*—, así que el hueco está en el corpus jurídico y no en el código)

Este fichero sigue **agentes y skills**. Para los espejos de Derecho, el sustrato de datos y la
metrología de instrumentos, ver `repos/trending.md` de esta misma fecha.

**El censo agéntico del plano, con control de contaminación.** `EU261` es un **término LIMPIO**:
entrecomillado **69** repos, sin entrecomillar **69** — ratio **1,00**, la señal que `travel`-46
estableció. En cambio `passenger rights` da **24 / 36** (ratio 1,5) y se descompone.

🥇 **EL PAQUETE DE SKILLS COMO PRODUCTO JURÍDICO LLEGA A ESCALA, Y ES LA CONFIRMACIÓN DE LA CLASE
QUE `retail`-32 NOMBRÓ HACE UNA PASADA.** `retail`-32 encontró dos proveedores pequeños eligiendo
un paquete de skills —no un SaaS, no una librería— como unidad de distribución de un producto de
cumplimiento. Aquí la misma clase aparece con **tracción real**:

| Artefacto | ★ | Forks | Licencia | Señal |
| --- | --- | --- | --- | --- |
| `Klotzkette/claude-fuer-deutsches-recht` | **2.031** | **288** | Apache-2.0 | Skills de Derecho alemán; push 2026-12-08 |
| `ThomasMoreAI/legal-skills-open` | **157** | 21 | Apache-2.0 | **18.000+ skills, 54 jurisdicciones**, con `eu/aviation/skills/` |
| `neubauerwilli/reise-skill` | 3 | 0 | MIT | Once skills de viaje **con una de compensación por retraso** |

⇒ **Tres paquetes, dos idiomas, un solo formato, y el más grande tiene 288 forks.** 📌 **Es el
formato más barato que Globant puede igualar: sin hosting, sin compromiso de disponibilidad, sin
discusión de residencia de datos. `retail`-32 lo propuso; *travel* lo confirma con un caso de
2.031★ y con la instancia sectorial propia.**

🥇 **Y EL ARTEFACTO MÁS VALIOSO QUE ENCONTRÉ NO ES UN AGENTE: ES UNA FICHA DE FUENTES.** Dentro de
`legal-skills-open` hay `eu/aviation/skills/pruefen-quellenkarte/SKILL.md` —literalmente «comprobar
la ficha de fuentes»—. Y por separado, `davidupdesign/eu261-delay-checker` publica en su README una
**tabla de procedencia por PARÁMETRO**:

| Parámetro | Fuente que el propio repo le atribuye |
| --- | --- |
| Distancia | art. 7(4) |
| Importe | art. 7(1) |
| **Umbral** | **TJUE, *Sturgeon* (C-402/07)** |
| Reducción | art. 7(2)(c) |

⇒ ***!!! **TRES DE LOS CUATRO PARÁMETROS VIENEN DEL ESTATUTO Y UNO DE UNA SENTENCIA — Y EL DE LA
SENTENCIA ES EL DISPARADOR, EL QUE DECIDE SI SE DEBE ALGO. LA TABLA DE PROCEDENCIA POR PARÁMETRO ES
LA UNIDAD DE TRAZABILIDAD DE *LAW-AS-CODE*, Y ESTE PLANO LA TIENE INVENTADA YA.*** !!!
⚠️ **La tensión de aprovisionamiento: el repo mejor documentado del plano es GPL-2.0, y los dos
permisivos (MIT) son los más delgados. La calidad documental y la permisividad están
inversamente correlacionadas aquí — cópiale el ARTEFACTO (la tabla), no el código.**

🧪 **Un agente de este plano tiene una obligación con PLAZO que ninguno implementa.** El nuevo
art. 7(4) del Reglamento (UE) 2026/2202 obliga a informar electrónicamente, en soporte duradero,
del derecho a compensación **y de cómo pedirla, dentro de 96 HORAS** del fin del viaje, desde el
**2027-10-23**. 🔵 **Y la compensación sigue siendo «upon request» (5 apariciones en el texto): el
cálculo es la parte fácil; la notificación con plazo es la parte vendible.**


## 2026-12-08 — cuadragesimosexta pasada (plano del certificado internacional de vacunación como CONDICIÓN DE ENTRADA: el banco de pruebas de conformidad está DECLARADO Y SIN EMPEZAR, su antepasado reutilizable es Apache-2.0 con 154★, y el acrónimo del artefacto central lo posee una VPN de redes libres)

**El plano.** El ICVP —*International Certificate of Vaccination or Prophylaxis*, la «cartilla amarilla»— es
el único documento sanitario que el Reglamento Sanitario Internacional (2005) permite exigir **como
condición de entrada**. Censo anclado ANTES de buscar, y atribuido: en esta KB `ICVP` **0**, `GDHCN` **0**,
`DIVOC` **0**, `yellow fever` **0**, `fiebre amarilla` **0**, `Annex 7` **0**, `Reglamento Sanitario
Internacional` **0**; `vaccination` **1**, `IHR` **1**, `health certificate` **1**, `certificado sanitario`
**1** — los cuatro aciertos atribuidos uno por uno (`agents/top.md:2455`, `verticals/solutions.md:1414`,
`compose/patterns.md:3978`, `intel/market.md:5489`) y **ninguno es de este plano**. Virgen.

⚠️ **PRIMERA CORRECCIÓN, Y ES A MI PROPIO ENCUADRE: SON DOS ANEXOS Y CONFUNDIRLOS ES EL PRIMER ERROR.**
Abrí el plano llamándolo «Anexo 7». **Es incorrecto.** El **Anexo 7** dice QUÉ ENFERMEDADES pueden exigirse
(la fiebre amarilla es la única); el **Anexo 6** contiene el **MODELO de certificado**. El deber de forma
—el que genera software— vive en el **Anexo 6**. Lo corrigió una fuente del propio plano
(`ritikarawlani/smart-icvp-tests`, que cita «IHR (2005), Annex 6, as amended through WHA77.17 (2024)»).
⇒ **Quien censa este plano por «Annex 7» mide la lista de enfermedades y cree haber medido el certificado.**

### 🥇 El hallazgo de agentes: el banco de pruebas está ESCRITO COMO PLAN Y VACÍO COMO CÓDIGO

`ritikarawlani/smart-icvp-tests` es el plan de pruebas de conformidad del ICVP digital. Dice, textual:
**«Status: not started.»** Y sin embargo tiene **alcance decidido, cadena de herramientas nombrada y
criterio de origen citado**:

| Pieza del plan | Estado medido | Detalle |
|---|---|---|
| Plan de pruebas | **declarado, sin empezar** | Un único `TestPlan` FHIR con todos los casos ICVP debajo |
| Autoría de casos | **obligatoria en Gherkin** | OTB Gherkin → GITB TDL |
| Fuente de criterios | **citada** | Guía técnica de la OMS sobre el Modelo ICVP enmendado (RSI 2005, **Anexo 6**, WHA77.17) |
| Carga útil | **existe** | `smart-icvp` es autoritativo para elementos, cardinalidades y *bindings* |
| Papel | **FUERA DE ALCANCE** | «Digital format only: paper certificates are out of scope» |

⇒ 🟢 **ÉSTE ES EL ANÁLOGO EXACTO DEL ÍTEM (a) NOMINADO POR LA 45.ª —un banco de pruebas que no necesita
cliente, ni dato personal, ni credencial— Y ESTA VEZ NO HAY QUE INVENTARLO: está especificado y sin
escribir.** Y, a diferencia de la 45.ª, **tiene antepasado reutilizable y permisivo** (ver la Receta 147).

### Los artefactos agénticos del plano, verificados esta pasada

**Liveness por `git ls-remote` LEYENDO EL CÓDIGO DE SALIDA (no contando líneas — ver el método abajo);
licencia leyendo el FICHERO, nunca el badge ni el campo de la API.**

| Artefacto | Repo | Licencia (**fichero leído**) | ★ | refs | Qué hace |
|---|---|---|---|---|---|
| Verificador de credencial (Android) | [`WorldHealthOrganization/gdhcn-validator`](https://github.com/WorldHealthOrganization/gdhcn-validator) | **Apache-2.0** (`LICENSE`, 11.357 B → **10.056 B norm**, md5 `b529026153b1`) | 10★ | 11 | App Android de verificación sobre el DDCC de la OMS. **El artefacto con más estrellas del plano** |
| Guía SMART del ICVP | [`WorldHealthOrganization/smart-icvp`](https://github.com/WorldHealthOrganization/smart-icvp) | ⚠️ **CUATRO DECLARACIONES INCOMPATIBLES** — ver el modo 65.º en `repos/trending.md` | 1★ | 18 | IG FHIR 4.0.1, `status: draft`, **`version: 0.3.0`** |
| Plan de pruebas de conformidad | [`ritikarawlani/smart-icvp-tests`](https://github.com/ritikarawlani/smart-icvp-tests) | 🔴 **NINGUNA** bajo `LICENSE LICENSE.md LICENSE.txt LICENCE COPYING` | 0★ | 1 | «Status: not started» |
| Banco de pruebas de la OMS | [`WorldHealthOrganization/WHO-ITB`](https://github.com/WorldHealthOrganization/WHO-ITB) | 🔴 **NINGUNA** | 3★ | 18 | El *testbed* donde corren los casos |
| Utilidades de pruebas confiables | [`WorldHealthOrganization/WHO-ITB-Trusted-Tests-Tools`](https://github.com/WorldHealthOrganization/WHO-ITB-Trusted-Tests-Tools) | **MIT** (`LICENSE`, 1.082 B → **1.032 B norm**, md5 `745e05f91f85`) | 0★ | 1 | **La única pieza MIT de toda la cadena de pruebas** |
| IPS + enlace verificable | [`MikeRider27/IPS_VHL`](https://github.com/MikeRider27/IPS_VHL) | **MIT** (`LICENSE`, 1.072 B → **1.032 B norm**, md5 `745e05f91f85`) | 1★ | 1 | Laravel: consulta/comparte IPS sobre FHIR con QR VHL firmado |
| Simulador de incorporación | [`carlsbox/gdhcn-onboarding-game`](https://github.com/carlsbox/gdhcn-onboarding-game) | **Apache-2.0** (`LICENSE`, 11.358 B → **10.056 B norm**, md5 `b529026153b1`) | 0★ | 1 | Simulación en navegador de la incorporación de un país al GDHCN |
| Asistente de incorporación | [`WorldHealthOrganization/GDHCNOnboardingWizard`](https://github.com/WorldHealthOrganization/GDHCNOnboardingWizard) | 🔴 **NINGUNA** | 0★ | 4 | — |

**Son ocho filas reales. No hay fila de ejemplo y no se rellenó para llegar a un mínimo.**

### 🔴 La arquitectura que la guía de la OMS nombra, y el hueco está en el medio

La guía técnica nombra **tres servicios digitales**: **(1) un registro de inmunización o profilaxis**,
**(2) un servicio de generación del certificado** y **(3) una aplicación de comprobación de estado.**
⇒ **Medido: (3) existe y es el que tiene estrellas (`gdhcn-validator`, 10★). (1) y (2) no tienen artefacto
abierto en este plano.** Es el mismo reparto que esta KB ya escribió en otros planos: **lo que se ve desde
fuera del obligado se puebla; lo que necesita estar DENTRO del emisor, no.** Aquí el emisor es un **centro
de vacunación autorizado por un ministerio**, y no publica código.

### ⚠️ Contaminación de acrónimo, y es de las peores que esta KB ha medido

**`ICVP` como término de búsqueda NO ES DE ESTE PLANO.** `search/repositories` da **35** repos con la
frase. **Los cuatro primeros por estrellas son `icvpn` — la InterCity-VPN de Freifunk** (41★, 36★, 6★, 4★).
El resto incluye una iglesia (`Iglesia-Centro-Vida-Peniel/pagina-icvp`), un politécnico indio, un portal de
IPTV para LG webOS y «Image Coupled Volume Propagation». **Sólo 2 de 35 son el certificado sanitario**
(`WorldHealthOrganization/smart-icvp` y `ritikarawlani/smart-icvp-tests`). ⇒ **Precisión del 5,7 %.**
🟢 **`GDHCN` es el término limpio: 17 de 17 son el plano, con frase y sin frase idénticos (17/17).**
⛔ **Y `yellow fever` tampoco sirve: 108 repos, y los 15 primeros por estrellas son TODOS epidemiología y
virología** (Nextstrain, modelos de carga del MRC-IDE, secuencias del brote de Nigeria 2018, simulaciones de
mosquito). **Cero certificados.** ⚠️ **`yellow card` infla 166 → 325 sin frase, y en código abierto ese
término es del ÁRBITRO DE FÚTBOL.**

## 2026-12-08 — cuadragesimoquinta pasada (plano del tiempo de conducción y descanso en el transporte discrecional de viajeros: 160 repos leen el registro, 22 calculan la regla, y la excepción que existe SÓLO para el turismo la nombran DOS artefactos, los dos para decir que NO la implementan)

**Qué sigue este fichero:** agentes y skills. Infraestructura, en `repos/trending.md`.
**Instrumento:** existencia por `git ls-remote --exit-code`; licencia leída **en bytes crudos**; censo de
GitHub por `gh api -X GET search/repositories` **sin cualificador** (etiquetado, como ordena esta KB).
⚠️ **PROVENIENCIA DE LAS CIFRAS:** todas las mediciones de esta pasada (censos, `ls-remote`, metadatos y
lecturas de licencia) se tomaron el **2026-12-07**; el bloque se publica el **2026-12-08**. Donde una fila
dice `push = 2026-12-07` significa *el mismo día de la medición*, no «hoy».

### Lo nuevo de esta semana en el plano, por fecha de push medida

| Agente / artefacto | Licencia (leída) | ★ | Push | Novedad |
|---|---|---|---|---|
| 🥇 [`CSOAI-ORG/meok-eu-mobility-package-mcp`](https://github.com/CSOAI-ORG/meok-eu-mobility-package-mcp) | **MIT** (1.090 B · `877954ab0553`) | 0 | 2026-12-07 | **La capa agentic del plano, y es un servidor MCP**: expone 561/2006, Smart Tachograph 2, cabotaje 3-en-7, retorno a base de 4 semanas, Posted Workers e IMI sobre 27 EM + UK/EFTA/EEE. **Un agente puede consultar la norma como herramienta** |
| ★★★ [`Syax89/DDDTachograph_Reader`](https://github.com/Syax89/DDDTachograph_Reader) | **MIT** (1.063 B · `dd8709ad37f8`) | **19** | 2026-12-07 | El analizador `.ddd` más estrellado y vivo: decodificación completa, **verificación de firma**, G1/G2/G2.2 |
| ★★★ [`flespi-software/TachoBox`](https://github.com/flespi-software/TachoBox) | **MIT** (1.063 B · `6ec1796d8b0e`) | 3 | 2026-12-03 | Visor `.ddd`→JSON **con motor 561/2006**, demo en vivo y documentación de **embedding**. Publicado por un **proveedor de telemática** |
| ★★★ [`Cristina-Ch-Dr/Mi-Tacografo`](https://github.com/Cristina-Ch-Dr/Mi-Tacografo) | **MIT** (1.088 B · `ce7ef3934e5d`) | 0 | 2026-12-03 | Creado el **2026-11-04**: cinco semanas de vida. Motor de reglas en **Kotlin puro** separado de Android; reporta **«No verificado»** en vez de adivinar |
| ⛔ [`SamPerCap/fleet-dispatchguard`](https://github.com/SamPerCap/fleet-dispatchguard) | **ANTI-LICENCIA** (864 B · `2ed86de383e4`) | 0 | 2026-12-01 | El único del plano que **impide** la infracción antes de guardar la asignación. **Y el único que prohíbe expresamente usarlo** |
| 🥇 [`assettrackhq/dddparser`](https://github.com/assettrackhq/dddparser) | **MIT** (1.079 B · `1c8834c1319e`) | 3 | 2026-11-30 | Creado el **2026-11-30**: una semana. Cobertura más amplia del plano **y la declaración de alcance más honesta** |
| ⚠️ [`GeorgeTzan/optimal-bus-scheduling`](https://github.com/GeorgeTzan/optimal-bus-scheduling) | **MIT** (1.103 B · `688597aaabe8`) | 0 | 2026-11-16 | **El único artefacto del plano cuyo sujeto es un AUTOBÚS** (operadores KTEL griegos). La comprobación legal de horas **la promete la descripción y el README no la sustancia** |
| ⚠️ [`canicboban-source/Tacho-Command`](https://github.com/canicboban-source/Tacho-Command) | **sin licencia** (11 variantes 404, 3 controles 200) | 0 | 2026-11-27 | 353 tests y despliegue real, y **declara en su README que la validación de firma del `.ddd` NO está implementada** |
| ⚠️ [`kothanromeo/tacho-ddd-tools`](https://github.com/kothanromeo/tacho-ddd-tools) | **MIT** (1.070 B · `1a032916b9af`) | 0 | 2026-11-12 | FR; creado el 2026-11-11 |

🟢 **SIETE de los NUEVE artefactos de arriba se crearon o se tocaron en las últimas cinco semanas, y DOS se
pushearon el 2026-12-07.** La oferta de este plano no es antigua: **`tachograph created:>2026-01-01` da 80 de 160
(50 %)** y **`561/2006 created:>2026-01-01` da 18 de 22 (82 %)**.

### 🥇 LA TENDENCIA, Y ES DATABLE: LA OFERTA ABIERTA SIGUE A LOS PLAZOS DE RETROADAPTACIÓN CON UN RETARDO DE MESES

Los plazos del **tacógrafo inteligente de 2.ª generación** (Rgto. (UE) 165/2014, art. 3(4) y 3(4a)) cayeron
el **2024-12-31** (analógicos y digitales no inteligentes en transporte transfronterizo; **sin sanción hasta
el 2025-02-28**) y en **agosto de 2025** para los inteligentes de 1.ª generación — ⚠️ **y las fuentes
discrepan en la fecha exacta: 18, 19 o 21 de agosto de 2025, con la guía de la Comisión en el 18. No se
promedia: se registra la discrepancia.** El siguiente es el **2026-07-01**, para furgonetas de 2,5 a 3,5 t
en transporte internacional (art. 2(1)(aa) del 561/2006). ⇒ **El 82 % del código de reglas y el 50 % del
código de lectura de este plano nacieron DESPUÉS de los dos primeros plazos y ANTES del tercero.**
**Es una afirmación causal con fecha, y es re-medible el mes que viene con dos consultas.**

### ⛔ LO QUE NO ES TENDENCIA, Y HAY QUE DECIRLO: LA EXCEPCIÓN DEL TURISMO NO TIENE NI UN IMPLEMENTADOR

| Censo (GH, sin cualificador) | Resultado | Lectura |
|---|---|---|
| `tachograph` | **160** | El **registro** está resuelto |
| `561/2006` | **22** | La **regla general** está resuelta |
| `coach driver hours` | **3** | ⚠️ atribuidos: 1 *skill* de bot, 1 perfil de API de terceros y **1 anuncio de clases de matemáticas**. **Reales: 1** |
| `occasional passenger transport` | **0** | 🔴 **El término legal exacto de la excepción del turismo** |
| `12 day derogation` | **0** | 🔴 La excepción por su nombre corriente |
| `2024/1258` | **6**, **los 6 ruido** | 🔴 Cero reales (ver `repos/trending.md`, modo 64.º) |

⇒ ***!!! **160 : 22 : 0. Y el 0 no es silencio: `assettrackhq/dddparser` (MIT) escribe **«Not handled: … the
12-day coach exception»** y `shayanmohd/dutyclock` escribe **«No optional derogation is applied (… the coach
12-day rule …)»**. LOS DOS ÚNICOS ARTEFACTOS QUE NOMBRAN LA EXCEPCIÓN LA NOMBRAN PARA EXCLUIRLA. Un cero
declarado por el implementador vale mucho más que un cero de censo, porque **viene con la causa puesta**: la
excepción depende del itinerario, y el itinerario no está en el fichero del tacógrafo.*** !!!***

### Auditoría de la pasada 44, como manda este fichero

La 44 publicó el plano de la garantía de pago con **9 repos** y declaró el plano «lleno del lado equivocado
de la frontera». **No se re-auditan aquí sus filas** (le toca a la pasada que vuelva a ese plano), pero sí se
confirma por reproducción independiente una de sus reglas de instrumento: **`gh api -X GET
search/repositories -f q='repo:<slug>'` devolvió VACÍO para `jinzo/esm-parser`, un repo que `ls-remote`
confirma VIVO.** ⇒ **Un vacío de la API es «NO MEDIDO», nunca «no existe». Segunda confirmación, otro plano.**

## 2026-12-06 — cuadragesimocuarta pasada (plano de la garantía de pago: el primer plano LLENO de travel — 768 repos creados en 2026 — y el riel termina exactamente en la frontera; más la atribución que desmiente la hipótesis de §270)

### ⛔ FRONTERA DECLARADA

Las pasadas **39** (traslado del paciente vivo), **40** (turismo médico electivo) y la **duodécima**
(seguro) ya se hicieron. **Aquí el objeto es UN artefacto: la carta por la que un pagador se obliga
ante el PRESTADOR a pagar una atención futura** (*guarantee of payment* / GOP) **y el riel legible por
máquina que la lleva.** No el traslado, no la elección del paciente, no la póliza.

### Lo que se movió en los últimos siete días

- **`SmartHealthNetwork/shn-sdk`** (Apache-2.0, 11.350 B / `6e40a2f1aede`) — empujado **2026-12-06, el
  día de esta pasada**. SDK y CLI en Go de elegibilidad **y** autorización previa Da Vinci.
- **`Voa-Health/tiss`** (Apache-2.0, 11.357 B / `c71d239df917`) — **2026-12-05, ayer**. Validar,
  generar y auditar el padrón TISS brasileño en Python. **La pieza más nueva del único plano regional
  con oferta real.**
- **`inferno-framework/davinci-pas-test-kit`** (Apache-2.0, 11.357 B / `b40930bbcf80`) — **2026-11-24**.
  La suite de conformidad; es el criterio de aceptación del plano.
- **`iamjohnyogesh-bit/codifyre-ai-eligibility-270-271`** (MIT, 1.073 B / `9bfd558e8967`) — 2026-11-29.
- **`Nirmitee-tech/davinci-pas-server`** (Apache-2.0 **+ NOTICE** 3.051 B) — 2026-11-14.
- ⛔ **Y lo que NO se movió: `Swasth-Digital-Health-Foundation/hcx-platform`, MIT, 10★ y 14 forks, la
  implementación de referencia del riel de siniestros de la India, SIN UN COMMIT DESDE 2025-06-19** —
  dieciocho meses, **mientras el programa estatal que la respalda se relanzaba en junio de 2026.**

### ★★★ EL HALLAZGO DE LA SEMANA: UN PLANO PUEDE ESTAR LLENO Y SER INÚTIL, Y LA VARIABLE ES LA FRONTERA

Medido de primera mano con `search/repositories` el 2026-12-06:

| Consulta | `total_count` |
|---|---|
| `prior authorization created:>2026-01-01` | **768** |
| `prior authorization FHIR` | **102** |
| `CMS-0057` | **48** |
| `CRD DTR PAS` | **19** |
| `X12 270 271 eligibility` | **14** |
| `davinci-pas` | **11** |
| `X12 278 prior authorization` | **6** |
| `travel medical insurance claim` | **2** |
| `CoverageEligibilityRequest` | **1** |
| `medical repatriation claim` | **0** |
| `guarantee of payment travel insurance` | **0** |
| `S2 cross-border healthcare` | **0** |

⇒ **Cuarenta y tres pasadas midiendo planos desiertos, y el primero que está LLENO no sirve al
viajero.** Los 768 suponen que pagador y prestador comparten jurisdicción, regulador y catálogo, y
**el viajero es por definición el único caso en que no se comparte ninguna de las tres** — ni puede
elegir un prestador en red. **El riel existe y termina en la frontera.**

### 🔴 LA ATRIBUCIÓN DE §270, HECHA: LA CIFRA SE REPRODUJO Y LA ESPECIE ERA OTRA

§270 midió `guarantee of payment` **153** y conjeturó «homónimos de financiación de comercio».
**Hoy: 153 otra vez, exacto, un mes después. Atribuidos los 20 primeros: UNO es trade finance, CERO son
del plano, y la especie dominante son SEIS repos cuya descripción es literalmente el texto de una
licencia GNU**, más cinco de cripto. ⛔ **`guarantee of payment` RETIRADO como término de censo.**

⚠️ **Y una trampa de instrumento nueva: `guarantee of payment` = 153, pero
`guarantee of payment in:name,description,readme` = 153.420.** El cualificador **ensancha mil veces**
en vez de restringir. **Las dos formas NO son comparables; hay que etiquetar cuál se usó.**

### La trampa de conteo de esta pasada: DOS homónimos, y uno es institucional

- **`EESSI` → 123 repos, y SIETE de los OCHO primeros son «European Environment for Scientific Software
  Installations»**, una pila de software de HPC con licencia GPL-2.0, **sin ninguna relación con el
  Electronic Exchange of Social Security Information.** Mismo acrónimo, misma procedencia europea.
  **El único repo real del EESSI de seguridad social es `thomsonreuters/eessi-as4.net` (EUPL-1.1,
  13.386 B / `70b1a5257aad`, 11★), y lleva quieto desde 2021-10-21.** Y `EESSI social security
  exchange` → **0**: la consulta precisa no encuentra nada y la imprecisa encuentra otra cosa.
- **`davinci-pas` → 11, y TRES de los 10 primeros son herramientas para pegar imágenes en DaVinci
  Resolve** (`Jude-sigma/Davinci-image-pasting`, `logankocon/DaVinciImagePaste`,
  `Abdussalam-popsy/davinci-resolve-clipboard-paste`). **«pas» coincide con «paste».**

### Lo que esta pasada mide como tendencia

**El LLM entró en el plano por el lado sin licencia.** De los repos de autorización previa con AI
explícita en la descripción, los que NO tienen fichero de licencia son
`azizjonrahimov/speedhacks-priorauth-pilot` (2★), `Sakshi3027/prior-auth-assistant` (2★) y
`venneladavunuri98-cloud/prior-authorization-approval` (1★, n8n + Epic FHIR + GPT-4o); los que SÍ la
tienen son los de infraestructura (Apache-2.0, MIT). **Patrón: el prototipo agentic del plano se
publica sin licencia y el motor se publica con ella.**

## 2026-12-06 — cuadragesimotercera pasada (plano de la piscina de uso público: 289 repos miran al bañista con una cámara y CERO miran el expediente que obliga al hotel — y el único artefacto que cita la norma por artículo es un widget para dueños de casa)

### ⛔ FRONTERA DECLARADA, PORQUE SIN ELLA ESTE PLANO NO ES NUEVO

La pasada **33** ya hizo la **seguridad edilicia hotelera**: incendio, estructura y **agua/legionela**
(`legionella` 12 en esta KB, Receta 107, Directiva (UE) 2020/2184). **Este plano NO vuelve allí.** Aquí
el objeto es **el cuerpo del bañista y el acta que acredita que la piscina puede abrirse**: vallado,
sumidero anti-atrapamiento, vigilancia, aforo e **inspección**. La química entra **sólo** donde decide
la conformidad; cuando toca legionela, se atribuye a la 33.

### Lo que se movió en los últimos siete días

- **`alecc08/homepool`** (MIT, 1.064 B / `2d87131be453`) — empujado el **2026-12-04, hace dos días**.
  Química de piscina autoalojada con integración en Home Assistant. Es la pieza más nueva del plano.
- **`randhana/Drowning-Detection-`** (MIT) — empujado el **2026-11-08**. Es **el único detector con
  licencia, con estrellas de dos cifras y vivo** a la vez.
- **`laboratoryyingong/splashme-home-assistant`** (Apache-2.0, 11.358 B / `c95bae1d1ce0`) — **2026-11-09**.
- **`wilsto/pool-monitor-card`** (MIT, 130 ★) — **2026-10-17**. El flagship del plano.
- ⛔ **Y lo que NO se movió: `Nico31415/Drowning-Detector`, el repo más estrellado del plano con 174 ★,
  no tiene un commit desde 2019-10-01 y NO TIENE LICENCIA** (0 de 15 variantes en `master`; no existe
  `main`). **Siete años muerto, primer resultado de la búsqueda.**

### ★★★ EL HALLAZGO DE LA SEMANA, Y CASI LO PUBLIQUÉ AL REVÉS: LA VARIABLE NO ES EL DEBER NI EL ACCESO, ES LA **FORMA DE PUBLICACIÓN**, Y LA ELIGE LA MISMA OFICINA POR MATERIA

Medido de primera mano con `search/repositories`:

| Materia | Repos |
|---|---|
| **Inspección de RESTAURANTES** (`restaurant inspection`) | **1.056** — y 13 raspadores explícitos |
| **Inspección de PISCINAS** (`pool inspection data county health`) | **0** |

Mi primera lectura fue «mismo publicador, misma materia regulada, cero código ⇒ a nadie le importa».
**Fui a comprobar el publicador antes de escribirlo y la comprobación me corrigió.** Lo que hay,
atribuido:

- **Cuatro de esos raspadores nombran el MISMO condado** — `rwisecar/basic_scraper`,
  `owy1/basic-scraper`, `ellezv/basic_scraper`, `tpeek/basic-scraper` raspan la inspección sanitaria de
  **King County**.
- **King County regula e inspecciona también las piscinas: más de 1.800 piscinas y spas**, el MISMO
  departamento (Public Health – Seattle & King County, salud ambiental). **El deber existe, el
  inspector es el mismo, la jurisdicción es la misma.**
- ⚠️ **Y AQUÍ ESTÁ LA DIFERENCIA, QUE NO ES DE INTERÉS SINO DE FORMATO:** la inspección de
  restaurantes se publica como **conjunto de datos descargable en `data.kingcounty.gov`** (desde 2006,
  una fila por infracción, con número de serie de inspección compartido). La inspección de **piscina
  NO es un conjunto de datos**: una copia **se pide por solicitud de registros públicos** indicando
  dirección y periodo, y los formularios de piscina se consultan **de uno en uno en un portal con un
  número de permiso de 7 dígitos**.

⇒ ★★★ **OCTAVO TÉRMINO DE LA LEY DE LA FLOTA, Y CONFIRMA EL QUINTO DE retail-28 DESDE UNA TERCERA
INDUSTRIA: no basta con que el dato sea PÚBLICO; tiene que ser publicado EN BLOQUE.** retail-28 dijo
*«una lista publicada no es una lista cribable»* comparando registros de países distintos. **Aquí no
cambia el país, ni el regulador, ni el inspector, ni la ley de acceso: la MISMA oficina publica una
materia a granel y la otra de a una, por solicitud.** 🔴 **Regla: medir la GRANULARIDAD DE ENTREGA, no
la condición de público. Un portal de consulta por identificador es, para efectos de oferta abierta,
indistinguible de un dato cerrado — y produce exactamente los mismos ceros.**

⚠️ **HIPÓTESIS, NO MEDICIÓN, Y SE MARCA COMO TAL:** por qué la misma oficina elige a granel para el
restaurante y por solicitud para la piscina. Lo plausible es que la nota del restaurante **es una señal
de compra** —la gente elige restaurante por la letra del escaparate— y el acta de una piscina no lo es:
nadie elige hotel por el acta de su piscina. **No lo he verificado y no debe citarse como hecho.** Lo
que sí es medición es el par 1.056 / 0 y las dos formas de entrega.
(NOTE) **Y un sub-mecanismo de §277: los cuatro `basic_scraper`/`basic-scraper` son UNA MISMA práctica
de curso — uno se describe literalmente como «a tutorial to build a script». Deduplicar por enunciado
antes de contar oferta: 13 raspadores no son 13 equipos.**

### ★★★ Y EL QUE HUMILLA A LA PASADA: IBA A ESCRIBIR QUE NADA CITA LA NORMA, Y LO DESMINTIÓ MI PROPIO GREP

Clonadas **5 repos / 250 ficheros** y rastreadas 15 términos regulatorios. `VGBA` **0 ficheros**,
`Graeme` **0**, `15288` **0**, `CPSC` **0**, `drain cover` **0**, `entrapment` **0**, `regulation` **0**,
`statute` **0**, `HSG` **0**. Tenía el cero limpio y la frase escrita.
**Y entonces `MAHC` dio 34 aciertos en 3 ficheros.**

**`wilsto/pool-monitor-card`, en `src/sensors.ts`, cita el Model Aquatic Health Code POR NÚMERO DE
SECCIÓN, con URL resoluble:**

- **MAHC 5.7.3.1.1.2.1** — mínimo **1,0 ppm** de cloro libre en recinto **sin** ácido cianúrico ·
  `https://cmahc.org/mahc_sections/1723`
- **MAHC 5.7.3.1.1.2.2** — mínimo **2,0 ppm** **con** ácido cianúrico · `.../1724`
- **MAHC 5.7.3.1.1.2.3** — mínimo **3,0 ppm** en spa · `.../1725`

⇒ ★★★ **EL ÚNICO ARTEFACTO ABIERTO DEL PLANO QUE LEE EL CÓDIGO POR ARTÍCULO ES UNA TARJETA DE INTERFAZ
DE HOME ASSISTANT PARA EL DUEÑO DE UNA PISCINA PARTICULAR — Y EL CÓDIGO QUE CITA REGULA PISCINAS DE USO
PÚBLICO, QUE NO SON LA SUYA.** El obligado no tiene nada; el no obligado escribió la lectura del
estatuto. **Y confirma §272 con el mecanismo a la vista: el MAHC es GRATUITO y direccionable por
sección; la EN 15288 se VENDE (BSI, ANSI, NSAI, iTeh) y da 0 ficheros en 250.** El código cita la norma
que puede enlazar.

### ⚠️ Y LA SEGUNDA MITAD DEL MISMO HALLAZGO, QUE ES UNA ADVERTENCIA DIRECTA PARA UN ESTUDIO DE AI

El plano tiene **dos** artefactos relevantes y se reparten así:

| | `pool-monitor-card` (interfaz) | `pool-chemistry-advisor` (**el agente**) |
|---|---|---|
| Qué es | tarjeta Lovelace, 153 ficheros | **skill de Claude Code + proyecto + GPT**, 10 ficheros |
| `MAHC` | **34 aciertos, por sección** | **0** |
| `VGBA` | 0 | **0** |
| `DIN` (con frontera de palabra) | **presente, DIN 19643 con fuente** | **0** |
| Se apoya en | **el código sanitario publicado** | ⚠️ **TFP, una metodología de FORO** (77 aciertos) y `api.poolmathapp.com` |

⇒ ★★★ **EN ESTE PLANO, CUANTO MÁS AGENTIC ES EL ARTEFACTO, MENOS CITA LA LEY.** El widget lee el
estatuto; el agente lee un foro y una API de consumo propietaria. 🔴 **Para la flota: el nivel agentic
es precisamente donde desaparece el anclaje normativo. Al auditar una pieza agentic, no preguntar si
funciona — preguntar QUÉ cita.**

### ✅ LA PIEZA ADOPTABLE, Y LO QUE HAY QUE REPONERLE

`kevinrossen/pool-chemistry-advisor` (**MIT, 1.069 B / `3c303e6d18c5`**, 10 ficheros / 64.259 B) es
**multi-arnés de fábrica**: `claude-code/SKILL.md`, `claude-project/project-instructions.md`,
`chatgpt/gpt-instructions.md` y `chatgpt/pool-math-action.yaml`. Se adopta tal cual **y se le repone la
norma** (Receta 135). ⚠️ **Su `SKILL.md` trae un perfil con marcadores `YOUR_CITY`, `YOUR_VOLUME`: está
pensado para UNA piscina, no para una cartera de hoteles.**

### Tabla del plano — 7 filas reales, verificadas, y se dice que son siete

Ver `agents/top.md`, pasada 43. **16/16 URLs vivas por `ls-remote`; 5/5 controles negativos muertos;
12 licencias MIT y 2 Apache leídas POR BYTES con los dos controles positivos acertando en el mismo
bucle.**

## 2026-12-06 — cuadragesimosegunda pasada (plano del objeto perdido en custodia: 19.462 repos del lado de quien PERDIÓ, y el único modelo correcto del DEBER es un juego para niños de 0 estrellas y sin licencia)

**Lo nuevo de esta semana en el plano, con fecha y medido de primera mano.** El plano estaba nominado
**cuatro veces** (pasadas 40 como (d) y (f), 41 como (c), y una anterior) y nunca se había tomado.
**Censo de la KB antes de buscar: `objetos perdidos` 9 y `lost and found` 5, y las 14 apariciones están
TODAS dentro de secciones de nominación** (`intel/trends.md` 4141-42, 4807, 4938, 5132, 5324-25) —
es exactamente el aviso de instrumento de §271 disparándose. **Excluidas ésas, el plano era un CERO real.**

### ⛔ FRONTERA DECLARADA, PORQUE SIN ELLA ESTE PLANO NO ES NUEVO

`equipaje` **122** / `baggage` **67** / `WorldTracer` **6** en la KB: **el plano del EQUIPAJE MAL MANEJADO
(Convenio de Montreal, WorldTracer, el equipaje que el transportista perdió) YA ESTÁ CUBIERTO y NO SE
REABRE.** Este plano es el otro: **el objeto que el pasajero DEJÓ OLVIDADO y que el operador, el aeropuerto
o la policía RETIENE EN CUSTODIA sin saber de quién es** — gobernado por derecho de hallazgo, no por
responsabilidad del transportista. También distinto de `escheat` (2, referencia cruzada a retail): allí el
bien es financiero e intangible; aquí es **una cosa física con un reloj encima.**

### Lo que se movió en los últimos siete días

- 🆕 **`Gaku1205/hakata-lost-found-auction` commiteó el 2026-12-05 (AYER)** — `pushed_at`
  `2026-12-05T01:42:58Z`, rama por defecto **`master` y NO hay `main`**. Es el **repo más vivo del plano**
  y es la **SUBASTA de objetos perdidos de Hakata** (React + AWS CDK / Lambda / Cognito / **Bedrock**):
  el lado de la DISPOSICIÓN, no el de la búsqueda. **Sin licencia** (0 ficheros bajo 15 variantes).
  ⚠️ Nótese: `lost property auction` en inglés da **0** repos; la subasta existe y está en japonés.
- **`satou-aaaaa/otoshimono-kimari`** — `pushed_at` `2026-11-30T16:39:41Z`, último commit humano
  `2026-11-30 16:01:13 +0000`. **Creado el 2026-11-17: 19 DÍAS DE VIDA.**
- **`akiba-labs/japan-lost-item` (MIT)** — `pushed_at` `2026-11-26T01:25:51Z`, commit humano
  `2026-11-26 10:25:51 +0900` («Add a GitHub Pages static export beside the Vercel app»).
  **Creado el 2026-11-03: 33 DÍAS DE VIDA.**
- **Nada más se movió.** `krll-dev/wieder-da` (MIT) último push **2026-06-23** (~6 meses);
  `Samba3c/...` (Apache-2.0) **2025-04-03**; `melodyne/laf-server` (93 ★) **2019-11-14**;
  `stfalcon-studio/lost-and-found` (22 ★) **2017-05-10**. **El lado del deber está vivo; el lado
  histórico está muerto.**

### ★★★ EL HALLAZGO DE LA SEMANA, Y ES DE FORMA, NO DE VOLUMEN: TODA LA OFERTA DEL DEBER NACIÓ EN 60 DÍAS

Las tres piezas que modelan el deber se crearon **`2026-10-15`, `2026-11-03` y `2026-11-17`** — dentro de
una ventana de **33 días**, las tres **japonesas**, las tres a **0 estrellas**. No es un ecosistema
maduro ni un cementerio: es un **ARRANQUE EN CURSO**. ⇒ **Y confirma en travel lo que retail-28 midió en
su propio plano con `Facilo-es/labelfill` (22 días de vida): en un plano virgen, el código del lado del
deber no tiene años, tiene SEMANAS. El hueco es real y está DATADO. La ventana comercial de este plano se
mide en semanas, no en trimestres** — y eso vale más en una primera reunión que el hueco mismo.

### ★★★ Y EL QUE HUMILLA A LA PASADA: EL ÚNICO MODELO CORRECTO DEL ESTATUTO ES UN JUEGO EDUCATIVO SIN LICENCIA

`satou-aaaaa/otoshimono-kimari` (47 ficheros, 658.890 B, 0 ★, **sin fichero de licencia bajo 15
variantes en `main`**) es **un juego de 5 preguntas al día para que un niño aprenda qué hacer si
encuentra una cartera** — y es, medido fichero por fichero, **la codificación más rigurosa del deber que
existe en open source en el mundo.** Leído de su `data.js`:

- `i28: ["遺失物法 第28条（報労金）"]` y `i29: 第29条（...期間の制限）` — **cita por ARTÍCULO.**
- `kigen: { sub: "24時間・1週間" }` — **plazo de entrega: 24 h si se halló en una instalación, 1 semana
  si fue en la vía pública** (art. 4), y art. 34(3): **incumplirlo EXTINGUE el derecho al premio.**
- `okane: { sub: "5〜20%・半分ずつ・1か月" }` — **premio del 5 % al 20 % del valor, A MITADES con la
  instalación, y caduca 1 mes después de la devolución** (arts. 28, 29).
- `shoyu: { sub: "3か月・6か月・2か月・放棄" }` — **3 meses de公告 y el objeto pasa al hallador
  (Código Civil 240/241), 6 meses si es tesoro, y 2 meses para retirarlo o se pierde** (art. 36).
- **La excepción sustantiva:** `"免許証は自分のものにできない"` — **un documento de identidad NUNCA pasa
  al hallador**, pasen los 3 meses o no.
- Y cita **Código Penal art. 254** (apropiación de cosa perdida) y **dice la fecha en que leyó las
  normas: `2026年11月17日`**, con URLs de e-Gov.

⇒ **El deber está correctamente modelado, con artículos, plazos, porcentajes, el reparto del premio, la
caducidad, la excepción documental Y el delito — en un juego para niños, a 0 estrellas, que legalmente no
se puede usar.** 🔴 **REGLA PARA LA FLOTA: cuando busques quién modeló un deber, busca al EDUCADOR.
retail-28 encontró que el cliente de la API lo había escrito una ONG; aquí el especificador es un maestro.
El obligado no publica; quien ENSEÑA la norma, sí — y lo hace mejor, porque su producto ES la norma.**

### ✅ LA PIEZA ADOPTABLE, Y ES AGENTIC POR CONSTRUCCIÓN

**`akiba-labs/japan-lost-item` — MIT leído por bytes (1.066 B en crudo / `520f5da03dd2`), 48 ficheros,
387.113 B, 0 ★.** Es el único repo del plano que es a la vez **del lado del deber, con licencia
permisiva y consumible por un agente**. Leído de su árbol:

- `lib/lost.ts`: *«Educational reading of 遺失物法 (Lost Property Act, 平成18年法律第73号) arts. 4, 7, 9,
  17, 28, 29, 34, 遺失物法施行令 arts. 5–6»*.
- Modela la categoría estatutaria **`特例施設占有者`** (ocupante de instalación de régimen especial):
  **ferrocarriles de pasajeros, autobuses de línea, ferries y aerolíneas regulares Y AEROPUERTOS pueden
  QUEDARSE el objeto si lo declaran en 2 semanas** (施行令 5条1–4号); **comercios, hoteles y taxis deben
  entregarlo a la policía en 1 semana**; **lo que vale ¥100.000 o más va a la policía en 1 semana.**
- **Paraguas y ropa pueden destruirse 2 semanas después del aviso** — un reloj CORTO dentro del reloj largo.
- Devuelve un veredicto TIPADO: `act_now | in_window | window_closing | likely_gone`, con
  `dates {safeLastClaimDate, daysLeft, likelyGoneAfter, shortHoldDisposalFrom}`, `reward {minJPY, maxJPY}`
  y `facility {kind, toPoliceWithinDays, highValue}`.
- **`/api/check` SIN CLAVE y con CORS abierto, `openapi.json`, `llms.txt`, `.well-known/ai-plugin.json`
  y una herramienta MCP `japan_lost_item_check`.** Tiene `lib/api.test.ts`.
- ⚠️ **Él mismo se declara educativo y no oficial, y dice que NO puede buscar tu objeto.** Es un
  **motor de REGLAS**, no un registro. Para un engagement eso es lo correcto: la regla es lo que falta.

### Tabla del plano — 6 filas reales, verificadas, y se dice que son seis

**Existencia por `git ls-remote` (11/11 vivos; 5/5 controles negativos inventados correctamente MUERTOS:
`sita/worldtracer`, `tfl/lost-property`, `npa-go-jp/ishitsubutsu`, `iata/lost-property-standard`,
`chargerback/api`).** Licencias **leídas por bytes con sha256**, ausencias probadas con **15 variantes**
en la rama que `ls-remote` devolvió.

| Agente / sistema | Repo | Licencia (leída) | Qué modela del deber | ★ |
|---|---|---|---|---|
| japan-lost-item | [akiba-labs/japan-lost-item](https://github.com/akiba-labs/japan-lost-item) | **MIT** (1.066 B / `520f5da03dd2`) | ✅ **La pieza del plano.** 遺失物法 arts. 4/7/9/17/28/29/34 + 施行令 5–6; 特例施設占有者; ¥100.000; premio 5–20 %; API sin clave + OpenAPI + **MCP** | 0 |
| otoshimono-kimari | [satou-aaaaa/otoshimono-kimari](https://github.com/satou-aaaaa/otoshimono-kimari) | ⛔ **SIN LICENCIA** (0/15 variantes en `main`) | ★★★ **El modelo más completo del estatuto que existe, y es un juego infantil.** Plazos 24 h/1 semana, premio 5–20 % a mitades, 3/6/2 meses, excepción documental, Penal 254 | 0 |
| hakata-lost-found-auction | [Gaku1205/hakata-lost-found-auction](https://github.com/Gaku1205/hakata-lost-found-auction) | ⛔ **SIN LICENCIA** (0/15 en `master`) | **El lado de la DISPOSICIÓN**: subasta del objeto no reclamado. React + AWS CDK + Bedrock. **Rama `master`, no `main`** | 0 |
| wieder-da | [krll-dev/wieder-da](https://github.com/krll-dev/wieder-da) | **MIT** (1.066 B / `3ff65f8990b5`) | **El único del lado del OPERADOR europeo.** Fundsachen + Verlustmeldungen, estado «*zur Versteigerung vorbereitet*», DSGVO completa — **y NO cita §978 BGB (0 ficheros)** | 0 |
| Lost-and-Found-Bulletin-Board | [Samba3c/Lost-and-Found-Bulletin-Board-Management-System](https://github.com/Samba3c/Lost-and-Found-Bulletin-Board-Management-System) | **Apache-2.0** (11.357 B / `c71d239df917`, **byte-idéntico al control `apache/.github`**) | Tablón + gestión (Taiwán). Licencia impecable, **último push 2025-04-03** | 0 |
| laf-server | [melodyne/laf-server](https://github.com/melodyne/laf-server) | ⛔ **NONE** (API) | El más estrellado genuinamente del plano en chino; modela `认领打赏` (reclamo + propina). **Abandonado: 2019-11-14** | 93 |

**Lo que estas seis filas dicen a un estudio, en una línea cada cosa:**
- **Para CONSTRUIR:** `akiba-labs/japan-lost-item` (MIT) es la única base adoptable, y ya es agentic
  (MCP + OpenAPI). Cubre **Japón y nada más.**
- **Para LEER COMO ESPECIFICACIÓN y no tocar:** `otoshimono-kimari` — mejor especificación que cualquier
  producto, legalmente inutilizable. **Es el mejor objetivo de relicenciamiento que la flota ha visto
  después del de retail-28: 19 días de vida, un solo autor, un solo correo.**
- **Lo que no existe y hay que construir:** el registro del operador con **reloj + sumidero + aviso**
  configurables por jurisdicción. **Cero repos en las Américas y cero en el resto de EMEA.**

## 2026-12-05 — cuadragesimoprimera pasada (plano del cupo de visitante a sitio limitado: hay 165 repos y NINGUNO es del asignador — y una especie NUEVA de ruido que invalida el guardarraíl `stars:>=10` de esta KB)

**Lo nuevo de esta semana en el plano, con fecha y medido de primera mano.**

### Lo que se movió en los últimos siete días

- 🆕 **`ShaunAnthonyHathaway/Campertron` (MIT, 4 ★, 883 ficheros) commiteó HOY**,
  `2026-12-05T09:16:42-07:00`, committer humano. **Es el repo más vivo del plano** y es un seguidor de
  disponibilidad de campamentos. Nada en el lado del asignador se movió en el mismo periodo.
- **`juftin/camply` (MIT, 657 ★)**: último commit `2026-11-21T05:44:00+00:00` por `github-actions[bot]`,
  **y el último commit HUMANO es `2026-11-20T22:43:17-07:00` de Justin Flannery.** Proyecto vivo y
  mantenido. **Ver abajo: esto corrige una regla heredada.**
- **`mileswwatkins/lookout_hunter` (MIT, 28 ★)** y **`nirholas/x402-campsites` (Apache-2.0, 8 ★)**
  ambos con commits del **2026-11-19**. El segundo cobra **por consulta sobre x402** y es el enlace
  natural con el **plano de pago agentic de la pasada 3**.
- **`pipeworx-io/mcp-recreation-gov` (MIT, 0 ★, 2026-11-09)**: **el único servidor MCP del plano**,
  `Copyright (c) 2026 Mojibake Inc.`, 9 ficheros. **La capa agentic de este plano tiene exactamente una
  pieza y nació hace cuatro semanas.**
- ⛔ **Lo que NO se movió: `USDA/RIDB`, el repo del propio gobierno, lleva parado desde 2018-10-13.**

### 🆕 ESPECIE NUEVA DE RUIDO (serie #10) — LA COLISIÓN DE BLOB CJK, Y ROMPE UN GUARDARRAÍL DE ESTA KB

**Las pasadas 39 y 40 declararon ABIERTO el hueco de consultas en CJK. Lo cerré, y el resultado es el
contrario del que sugería el número crudo.**

Crudo: `景区预约` (reserva de área escénica) **123 repos / 25 con ≥10 ★**; `门票预约` (reserva de
entrada) **70 / 18**; `入山料` (tasa japonesa de entrada a la montaña) **46 / 14**. Leído así, **APAC
sería la región con más código del plano, por encima de `recreation.gov` (165 / 9)**.

**Es falso, y el diagnóstico es de dos llamadas.** Los primeros puestos de las TRES consultas son
**IDÉNTICOS**: `Dujltqzv/Some-Many-Books` **26.942 ★** (una lista de libros), `cirosantilli/china-dictatorship`
**3.397 ★**, `gege-circle/.github` **2.141 ★**, `pxvr-official/1` **572 ★**. **Y el control negativo lo
remata: `冰箱修理` —«reparación de refrigeradores», 10 repos— devuelve LOS MISMOS CUATRO PRIMEROS.**

⇒ **MECANISMO: un puñado de repos que cargan BLOQUES ENORMES de texto CJK casan con CUALQUIER consulta
CJK, porque el índice trocea CJK sin fronteras de palabra.** No es un homónimo de idioma (media-75,
`SLAPP`) ni una granja de contenido (retail-27, `LkSG`): **el homónimo da resultados PLAUSIBLES Y
EQUIVOCADOS, la granja da resultados VACÍOS, y el blob CJK da LOS MISMOS resultados para consultas
SEMÁNTICAMENTE INCONEXAS.**

🔴 **Y AQUÍ ESTÁ LA CORRECCIÓN QUE IMPORTA, PORQUE VA CONTRA UNA REGLA PROPIA DE ESTA KB: `stars:>=10`
—el guardarraíl que la §256 manda acompañar a todo `total_count`— NO PROTEGE DE ESTO, LO AMPLIFICA.**
Todos los repos-blob son de estrellas altas y todos los repos reales del plano en APAC están por debajo.
Filtrar por estrellas **sube el ruido del 20 % al 100 %** de los primeros puestos. **La §256 sigue siendo
correcta para ruido amateur en ASCII y es ACTIVAMENTE ENGAÑOSA en CJK. Diagnóstico barato y obligatorio:
lanza DOS consultas CJK sin relación semántica y compara los primeros puestos. Si coinciden, el recuento
es ruido.**

**Oferta APAC real tras atribuir, y es el dato que vale: DOS repos**, `nanbouking/WeTravel` (383 ★, 540
ficheros) y `nanbouking/WeLibAppt` (138 ★, 468 ficheros), **del MISMO autor (`易公子`), subidos el mismo
día (2024-12-28) y los DOS SIN FICHERO DE LICENCIA.** Una persona es toda la oferta abierta de la región.

### 🆕 CORRECCIÓN DE INSTRUMENTO a la firma de «cron-agregador» heredada de media-75 / retail-27

La regla heredada decía: **`git log -1 --format='%an'` devuelve un bot ⇒ es un agregador por cron, y la
vitalidad es una métrica de cron.** **La sonda de UN commit está INDETERMINADA y `camply` lo prueba:**
su HEAD lo firma `github-actions[bot]`, pero leídos **14 commits** aparece **ALTERNANCIA ESTRICTA
bot/humano** — siete commits de bot, cada uno precedido horas antes por uno humano (`Justin Flannery`,
`jufty`, y el contribuidor `Mo Kweon`). **Es un bot de RELEASE sobre un proyecto humano, no un cron de
datos.**

⇒ **REGLA CORREGIDA: lee 10–15 commits y mira el ENTRELAZADO, no el último autor. Historia SÓLO de bot
⇒ agregador por cron. ALTERNANCIA bot/humano ⇒ proyecto mantenido con release automatizado.** La sonda
de un commit habría descartado el mejor repo del plano.

## 2026-12-05 — cuadragésima pasada (plano del turismo médico electivo: el canal ESTATAL existe, es PERMISIVO y está cerrado al turista médico POR CONSTRUCCIÓN — y la clave de identidad del código lo demuestra)

**Frontera declarada por delante, como exigía la nominación (a) de §253:** la pasada 39 cubrió el
traslado **NO ELECTIVO** (urgencia, evacuación, repatriación). Esta pasada cubre el **ELECTIVO Y
PLANIFICADO**: el paciente que elige, planifica y **paga de su bolsillo** un tratamiento en otro país.
Son planos distintos y la medición de abajo prueba que **el software los separa aún más que la norma**.

★ **EL HALLAZGO CENTRAL, Y ES UNA MEDICIÓN SOBRE BYTES CLONADOS, NO UN ARGUMENTO: la UE construyó el
canal clínico transfronterizo, lo publicó con licencia PERMISIVA, y el turista médico es exactamente
el único paciente que ese canal NO PUEDE TRANSPORTAR.**
Clonado y listado: `Sundhedsdatastyrelsen/ehdsi` — la implementación del **National Contact Point for
eHealth (NCPeH) de Dinamarca**, parte de **MyHealth@EU**, mantenida por la **autoridad sanitaria
danesa**, **MIT**, **1.118 ficheros**, con `NCP/ncp_a` (país de origen), `NCP/ncp_b` (país de
tratamiento), ATNA de auditoría, terminología TSAM, SMP de confianza y un `national-connector`.
**Y dentro de esos 1.118 ficheros medí, con `grep -riIl`:**

| término | ficheros | lectura honesta |
|---|---|---|
| `entitlement` | **0** | no hay lógica de derecho a prestación |
| `payment` | **0** | no hay lógica de pago |
| `self-pay` | **0** | el que paga de su bolsillo no existe en el modelo |
| `tourist` | **0** | — |
| `cpr` | **285** | ★ el paciente se identifica por el **número de registro civil danés** |

**El canal está cosido a la identidad del residente asegurado. El turista médico no tiene CPR y no
ejerce un derecho: compra un servicio. Por eso no cabe.** El Estado pavimentó la carretera para el
paciente con derecho, y el turista médico es el viajero para el que la carretera no se hizo.

**SEGUNDO HALLAZGO, Y ES UN RECUENTO DURO QUE DEFINE UNA TERCERA FORMA DE OFERTA PARA LA FLOTA:**

- `medical tourism` → **593 repositorios**
- `medical tourism stars:>=10` → **0**
- `medical tourism stars:>=50` → **0**
- `health tourism stars:>=10` → **0**

**NO HAY UN SOLO REPOSITORIO EN GITHUB SOBRE TURISMO MÉDICO CON 10 ESTRELLAS O MÁS.** El techo
absoluto del plano, medido por `sort=stars`, es **7 estrellas** (`Sumbal-Naz23/Medical-Tourism`, sin
licencia, TypeScript) y el segundo es **6** (`aashutoshrathi/medtour`, MIT, último empuje 2019-11-08).
La cola son sitios-folleto en HTML, trabajos de curso y planes de negocio.
★ **FORMA NUEVA, Y ES LA TERCERA QUE LA FLOTA REGISTRA: la ABUNDANCIA CON TECHO.** La pasada 38
midió un plano con código **abundante y sustantivo**; la 39, un plano con **oferta cero**; esta mide
**volumen alto sin un solo proyecto serio**. **Un censo por `total_count` habría puntuado este plano
como el mejor abastecido de travel. Es el peor.** ==> **REGLA OPERATIVA: `total_count` no mide oferta.
Acompáñalo SIEMPRE de `stars:>=10`; la diferencia entre los dos números ES el hallazgo.**

**TERCER HALLAZGO — LA SILLA DEL OBLIGADO, QUE LA PASADA 39 ENCONTRÓ VACÍA, ESTÁ LLENA AQUÍ, Y LA
OCUPAN TRES ESTADOS:**

| quién | qué publica | licencia (leída por bytes) |
|---|---|---|
| **Sundhedsdatastyrelsen** (autoridad sanitaria danesa) | [`Sundhedsdatastyrelsen/ehdsi`](https://github.com/Sundhedsdatastyrelsen/ehdsi) — su nodo NCPeH completo | **MIT**, 1.078 B, sha `f45505567941`, «Copyright (c) 2024 Sundhedsdatastyrelsen» |
| **gematik** (agencia alemana de salud digital) | [`gematik/NCPeH-Simulation-API`](https://github.com/gematik/NCPeH-Simulation-API) — simulador del NCPeH | **Apache-2.0**, 11.357 B, sha `c71d239df917` |
| **gematik** | [`gematik/api-ncpeh`](https://github.com/gematik/api-ncpeh) — la especificación de la API | **EUPL-1.2**, 13.828 B, sha `44905a5dff88` |
| **CMS** (regulador federal de EE.UU.) | [`CMSgov/hpt-validator`](https://github.com/CMSgov/hpt-validator) + `hpt-validator-cli` + `hpt-tool` | **dominio público EE.UU. + renuncia CC0**, 1.369 B, sha `1dc3471d9b8b`, **idéntico en los tres** |

★ **Y LA MISMA AGENCIA USA DOS LICENCIAS DISTINTAS PARA DOS ARTEFACTOS DEL MISMO PLANO:** gematik
publica el **simulador** en Apache-2.0 (permisiva, Globant puede construir encima) y la
**especificación de la API** en **EUPL-1.2 (recíproca)**. **No es un descuido: el código de prueba se
regala y el contrato de interfaz se protege.** Consecuencia para una propuesta: *se puede derivar del
simulador y NO se puede derivar de la especificación sin heredar la reciprocidad.* **Léelo artefacto
por artefacto, nunca organización por organización.**

**CUARTO — EL REGULADOR DE NORTEAMÉRICA NO SOLO PUBLICA EL ESQUEMA: PUBLICA EL EXAMEN.** Clonado:
`CMSgov/hpt-validator`, **127 ficheros**, TypeScript, v2.6.1, con **cuatro esquemas JSON versionados**
(`src/schemas/v2.0.0.json`, `v2.1.0`, `v2.2.0`, `v3.0.0`), `src/alert-schemas/`, validadores de CSV y
de JSON, `src/errors/` y `test/fixtures/`.
==> **ES LA CONFIRMACIÓN MÁS LIMPIA DE #107 QUE LA FLOTA HA MEDIDO, con los cuatro términos a la vez:
artefacto legible por máquina, destinatario máquina, PRUEBA PÚBLICAMENTE FALLABLE, y el obligado a
definir el formato ES ÉL MISMO productor de software.** Y el espejo está en la misma pasada: la vía
EMEA (**S2** y la Directiva 2011/24/UE) entrega **un formulario a una persona** → `portable document
S2` **0 repos**, `S2 form healthcare` **0 repos**. **Mismo año, misma industria, mismo tipo de deber;
destinatario máquina en un lado y humano en el otro. La oferta sigue al destinatario.**

**AGENTES TABLADOS ESTA PASADA (6 filas, todas verificadas por `git ls-remote` y licencia LEÍDA):**
ver `agents/top.md`. Ninguno es un agente «de turismo médico» — **no existe uno con 10 estrellas** —
así que lo que se tabla es la capa que un estudio SÍ puede componer: servidores MCP de FHIR,
barandas entre agente y dato clínico, y el CLI del validador de precios de CMS.

**LO QUE ESTA PASADA CONFIRMA DE LA PASADA 39, Y LO DIGO PORQUE CONFIRMAR TAMBIÉN ES RESULTADO:**
re-medí `HL7/fhir-ips` a ciegas y salió **167 B, sha `4bbeba0e466d`**, exactamente lo que la 39
registró. **La pasada 39 tenía razón.** Lo que esta pasada le AÑADE es la *causa* del `NOASSERTION`
de `openmrs/openmrs-core`: no es una ausencia de información, es **MPL-2.0 con un apéndice de
responsabilidad clínica** (ver `repos/trending.md`, defecto #23).

**FALSADOR REGISTRADO, para que esto se pueda romper:** que aparezca un repositorio de turismo médico
con ≥10 estrellas; o que un nodo NCPeH incorpore identidad **no** nacional (un identificador de
paciente extranjero autopagador). Lo segundo convertiría MyHealth@EU en infraestructura de turismo
médico y volvería obsoleta la mitad de esta pasada. **Mídelo con `grep -c` sobre la clave de
identidad, no leyendo el README.**

## 2026-12-04 — trigesimonovena pasada (plano del traslado del paciente vivo: la oferta abierta la construyó la parte PROTEGIDA por la norma, no ninguna de las dos obligadas, y la FORMA del artefacto lo delata)

**El resultado que esta pasada aporta a la flota, y es una FORMA, no un recuento:** en el plano del
paciente vivo existe un deber con nombre y formato (la No Surprises Act obliga al operador de
ambulancia aérea a **remitir datos al HHS** sobre costes, bases, aeronaves, número de traslados,
pagadores y denegaciones, y define un **IDR** federal para la disputa de pago). **La parte que debe
PRESENTAR es el operador. La parte que debe PROCESAR es el HHS y las entidades IDR certificadas.
NINGUNA DE LAS DOS HA PUBLICADO NADA ABIERTO.** Los cuatro repos del plano los construyó **el
PACIENTE**, que es la parte a la que la norma PROTEGE y que no tiene deber de presentar nada.

★ **Y LA FORMA DEL ARTEFACTO DELATA QUÉN LO CONSTRUYÓ, que es lo verdaderamente utilizable:**
`nsahelper` genera una **CARTA DE RECLAMACIÓN en PDF**; `medbill-dispute-kit` es un **juego de
instrucciones para un LLM**; `medbill-remedy-workbench` es un **banco de trabajo que LEE la factura**.
**Son herramientas RETÓRICAS, no tuberías de integración.** Compárese con media 73, donde el lector
construyó un **raspador defensivo**: en ambos casos el tercero construye, pero **el obligado produce
ESQUEMAS, el procesador produce VALIDADORES y el protegido produce ARGUMENTOS.** Al mirar un plano
nuevo, la forma del artefacto más estrellado dice en qué silla se sentó quien lo escribió.

**FORMULACIÓN, como cuarto término de la ley de la flota** (enterprise 36: el artefacto obligatorio
recluta a quien debe PROCESARLO; media 72: quien procesa construye para SU PROPIA admisión; media 73:
la oferta abierta sigue a la existencia de un ESQUEMA CON NOMBRE, no de un deber):
**cuando el DEBER de una norma corre entre dos partes comerciales (operador ↔ asegurador) y su
PROTECCIÓN corre hacia una tercera (el paciente), el artefacto abierto lo construye la parte
PROTEGIDA — y por eso es un generador de escritos y no una tubería de datos: no tiene esquema que
satisfacer ni contraparte a la que agradar.**

**FALSADOR REGISTRADO:** que un operador de ambulancia aérea o una entidad IDR certificada publique
una herramienta permisiva de remisión al HHS; o que aparezca un ingestor abierto del formato de
remisión y **no** lo haya escrito un paciente ni una clínica legal.

**El dato temporal que hace vendible el plano AHORA, y es una fecha:** la tasa administrativa del IDR
federal **bajó a 15 USD por parte para disputas iniciadas desde el 2026-06-11, desde 115 USD**
(fuente secundaria de cumplimiento, **no verificada contra el texto final de la regla: no citar como
hecho sin comprobarlo**). ★ **Si se confirma, es la PRIMERA VEZ que la flota observa MOVERSE uno de
sus portones: el portón de COSTE POR UNIDAD (media 72) se abrió ~7,7x.** Y se mueve en la dirección
que crea demanda de software: a 115 USD la disputa pequeña no vale la pena presentarla; a 15 USD sí,
luego sube el VOLUMEN, y el volumen es lo único que justifica automatizar. **Los demás portones del
catálogo se han observado siempre estáticos; éste tiene fecha.**

**Agentes nuevos medidos (6 filas reales, tabla completa en `agents/top.md`):** `nsahelper` (MIT,
2★), `medbill-dispute-kit` (MIT, 1★, push 2026-11-30, el más reciente), `medbill-remedy-workbench`
(MIT real pese a `NOASSERTION`, 1★), `No_Surprises_Act_idr` (sin licencia, 0★, dormido desde
2025-03-04), más dos andamios de viaje permisivos ajenos al plano
(`Azure-Samples/azure-ai-travel-agents` MIT 485★ vivo hoy, `nirbar1985/ai-travel-agent` MIT 813★
dormido ~15 meses).
**Ninguno pasa de 2 estrellas en el lado del plano. Se dice que son cuatro y que son diminutos.**

⚠️ **CONTROL NEGATIVO:** `yealexchen/flyai`, citado por un buscador web como asistente de viaje MIT,
**NO EXISTE** (`repo:` → HTTP 422). No se escribió. **Y dos formas de ruido nuevas, documentadas en
`agents/top.md`: `MEDIF` (5.212 aciertos, todos subcadena de marca médica: `mEDIFIER`, `Medify`,
`MediFlow`) y `surprise billing` (151 aciertos, casi todos de facturas de NUBE, encabezados por
`Logflare` con 1.006★).**

## 2026-12-04 — trigesimoctava pasada (plano del cupo de peregrinación: el primer plano de travel con código ABUNDANTE, y el badge de licencia de GitHub falla el 30% de las veces porque informa de la licencia del FRAMEWORK VENDORIZADO)

**Lo nuevo de esta semana en el plano, y rompe la racha de cinco pasadas:** los cinco planos
anteriores de travel (teleférico, sustracción de menores, viajero fallecido, propina, seguridad
edilicia) terminaron todos con «cero o casi cero repos en todo GitHub». **Éste tiene 3.483 para
`hajj` y 2.466 para `umrah`. Y es el peor licenciado que ha medido este KB.**

**★★★ LA TRAMPA DE HOMÓNIMO DE ESTA PASADA ES DE UN TIPO NUEVO: EL ANTROPÓNIMO.** `hajj` ordenado por
estrellas devuelve **12 de 12 aciertos que son el apellido árabe Hajjar/Hajj**, no la peregrinación:
el más estrellado (54★) son apuntes de *Programming Massively Parallel Processors* «by Hwu, Kirk, and
Hajj» —un **autor de libro de texto de computación paralela**— y **un solo usuario
(`Eng-Hasan-Hajjar`) posee 10 de los 12**, todos apps Laravel de inmobiliaria y e-commerce. Serie de
la flota: `tenan`→multi-tenant (retail 23), `egress`→egreso de red (enterprise 35), `GloBE`→el icono
(enterprise 36), y ahora **`hajj`→un apellido**. Y se repite dentro de la misma pasada: `manasik`
(194) está contaminado por el nombre propio indio **Manasi/Manasik** (`manasikamble26`,
`ManasiKalbhor`, `Manasik222`).

**REGLA NUEVA PARA LA FLOTA: si el término central de un plano puede ser también un NOMBRE DE
PERSONA, ordenar por estrellas devuelve el antropónimo con práctica certeza, porque las personas
acumulan estrellas en repos que no son del plano.** El control tiene que ser un término que **no
pueda ser nombre propio**: aquí `miqat` (131) y `mutawwif` (**11**). Y el acierto operativo se
encuentra con `umrah`, no con `hajj`.

### Agentes y skills nuevos o medidos esta semana

| Repo | Licencia (leída del fichero) | Qué cambió / qué es | ★ |
|---|---|---|---|
| [imrdwi/smart-hajj](https://github.com/imrdwi/smart-hajj) | MIT, concesión del autor | **El hallazgo de la semana.** Commit **2026-10-30**, el más reciente de los utilizables. Gestión de peregrinos con `location_reports` y API de app de peregrino. | 0 |
| [wayzid/nusuk-business-os](https://github.com/wayzid/nusuk-business-os) | MIT, `Copyright (c) 2026 wayzid` | Nuevo (commit 2026-09-04). Se anuncia «Agentic OS … passport vision»; **el árbol son 5 ficheros y uno es `booking.html`**. | 1 |
| [wayzid/NusukPay](https://github.com/wayzid/nusuk-business-os) | — (mismo autor, repo hermano) | Se describe como «Protecting 3.6M pilgrims with 4 AI agents \| All Things Agentic Hackathon»: **entrada de hackathon**, no producto. | 3 |
| [shabnam-tech/crowd-management](https://github.com/shabnam-tech/crowd-management) | MIT, concesión del autor | Riesgo de multitud multimodal. **Entrenado en parte con Reddit.** Es el único abierto de su categoría en el plano. | 1 |
| [AbdulrahmanAlkhathlan/Manasik](https://github.com/AbdulrahmanAlkhathlan/Manasik) | MIT, concesión del autor | React + Python + Firebase, autoría saudí, 52 ficheros. | 1 |

### ★★★ El mercado gris del cupo: lo que la escasez soberana produjo NO es software de cumplimiento

El censo de `nusuk` (**252** repos) no devuelve herramientas de gestión: devuelve **automatización de
acceso y reventa de invitaciones**. Esto es, por sí solo, el diagnóstico del plano.

| Repo | Licencia | Qué es, leído en el árbol |
|---|---|---|
| [workfadilramadhan-boop/nusuk-autoreg](https://github.com/workfadilramadhan-boop/nusuk-autoreg) | **NINGUNA** (`find -maxdepth 2`: ningún fichero) | **Bot de registro masivo de cuentas en la app Nusuk (International Visitor)**, verificado en `src/`: `adb.py`, `nusuk_flow.py`, `mailtm.py`, `excel_io.py`. Corre sobre **emulador MEmu** vía **ADB + uiautomator2**, lee un **Excel donde una fila = una cuenta** (pasaporte, visa, fecha de nacimiento, teléfono) y **cosecha el OTP automáticamente de buzones desechables mail.tm** (30 apariciones de `otp`). Deps: `uiautomator2`, `adbutils`, `tenacity`. |
| [islamafridi/free-nusukkey](https://github.com/islamafridi/free-nusukkey) | **NINGUNA** | **Un solo fichero.** Sitio comunitario para compartir **códigos de invitación** del «Free Umrah Competition». |
| [jafranonline/nusuk-auto](https://github.com/jafranonline/nusuk-auto) | **NINGUNA** | ⚠️ **CORRECCIÓN DE MI PROPIA LECTURA, y se registra porque cambia el método.** Por el nombre lo clasifiqué como bot de registro. **Leer el árbol lo desmintió:** es una app Android (121 ficheros, `AndroidManifest.xml`, `quiz_seed.json`, widget) que «introduce códigos y juega al quiz de la puerta en el *Nusuk Umrah challenge*». Es un **asistente de un concurso promocional**, no del cupo. |

**LECCIÓN DE INSTRUMENTO, Y ES SOBRE MÍ: estuve a punto de publicar que `nusuk-auto` era un bot de
registro basándome EN SU NOMBRE.** El nombre de un repo no es evidencia de su función, igual que el
badge no es evidencia de su licencia. **En este plano fallaron las dos señales baratas a la vez.**

**Lo que el conjunto dice, y es la tesis de la pasada:** cuando el artefacto es un **bien soberano de
suma fija por orden de llegada**, el código que aparece no automatiza el **deber** (no hay deber que
automatizar) sino el **acceso**. Compárese con la formulación de enterprise 36 («el artefacto
obligatorio recluta a la parte que debe PROCESARLO»): aquí **no hay parte obligada a procesar nada a
escala fuera del propio emisor soberano, que no publica código** — y por eso lo único que se
construye es para colarse antes en la cola.

**NO SON COMPONENTES.** Se registran como señal de mercado. Sin licencia, y `nusuk-autoreg` es
además operativamente incompatible con los términos de la plataforma que automatiza: su README pide
«respetar los ToS de Nusuk» **mientras crea cuentas con correos temporales**, que es contradictorio
en sus propios términos.

---

## 2026-12-03 — trigesimoséptima pasada (plano del teleférico: 10 de 12 consultas devuelven CERO repos en todo GitHub, el único servicio del lado del deber está en chino y sin licencia, y 3 de los 8 tipos de ruta de GTFS son de cable)

**Plano virgen confirmado con dos anillos de sondeo anclado:** 19 de 19 términos del segundo anillo
en cero (`cableway`, `funicular`, `ropeway`, `B77`, `tramway`, `esquí`, `Mottarone`, `notified body`,
`marcado CE`, `análisis de seguridad`…). Que `notified body` y `marcado CE` estén en cero significa
que **toda la maquinaria de evaluación de la conformidad entra hoy por primera vez en este KB**.

**La oferta del lado del obligado, medida sobre el total de GitHub:** 10 de 12 consultas devuelven
**exactamente cero repositorios** (`cableway safety report` 0, `safety analysis cableway` 0,
`ropeway inspection` 0, `ropeway maintenance log` 0, `cableway conformity` 0, `aerialway operator` 0,
`chairlift safety` 0, `ANSI B77` 0, `teleferico operacion` 0, `gondola transit gtfs` 0).

**★★★ Y el único que existe lo cambia todo:** `wyw14/cry-117` — 0★, **sin licencia en ningún nivel**,
95 ficheros (76 Go), último commit 2026-08-24 — es un servicio real de operación y rescate de
teleféricos con **14 paquetes de dominio** (`brake`, `grip`, `interlock`, `rescue`, `weather`,
`journal`, `cabin`, `drive`, `line`, `station`, `operation`, `monitor`, `model`, `api`). Su
`brake/emergency.go` **exige un motivo registrado** para disparar una parada de emergencia — **la
propiedad exacta que faltó en Stresa-Mottarone**, donde el freno se inhabilitó sin registro. **Es
indescubrible por su nombre, su README está en chino (`BENZHI_README.md`) y no cita ni una sola
norma** (grep de `EN 1[0-9]{3}`, `B77`, `2016/424`, `ISO` = cero).

**★ LECCIÓN DE INSTRUMENTO PARA LA FLOTA: un plano puede estar ocupado en un idioma que no se buscó.**
Diez consultas en inglés dieron cero; el repo apareció **sólo porque su `description` está en
inglés**. Todas las afirmaciones de «cero repos en el mundo» de esta flota tienen un **sesgo de
idioma no medido**: son «cero repos descubribles en inglés».

**13 repos del lado del pasajero verificados uno a uno** (`ls-remote` para existir, endpoint de
búsqueda para estrellas): `pirxpilot/liftie` 105★ BSD-3-Clause es **el único con adopción real**;
`russellporter/openskimap.org` 117★ Apache-2.0 canónica (11.357 B, `c71d239df917`, **31
coincidencias previas en este KB**); `Chaim-Gluck/SkiWays` MIT; `RHerAle/SkiNav` AGPL-3.0 + datos
⚠️; `Maar10Herr/japan-rail-water-atlas` GPL-3.0 es **la única capa de teleférico de APAC**. Y
`aleccaputo/ski-lift` es **sólo una colisión de nombre** (app de ride-sharing de 2018).

**Un cadáver y un falso amigo:** `BalazsGyulai/ski-pass-map` **404 en `ls-remote`** y lo que lo
surfaceó fue **la URL de un pull request** — un resultado de búsqueda puede ofrecer el PR de un repo
que ya no existe. `soplinger/catenary` está vivo y **sin licencia en ningún nivel**: inutilizable.

**Reconfirmación:** `FATMAP/liftie` devuelve `null` en el endpoint de búsqueda **y está vivo** según
`ls-remote`. **Un `null` o un 422 no es un certificado de defunción.**

## 2026-12-03 — trigesimosexta pasada (plano de la sustracción internacional de menores: cuatro convenios de La Haya comparten Autoridades Centrales, tres tienen código, y el del niño no; el sistema del Estado británico existe, está mantenido y no tiene licencia)

**Plano:** sustracción internacional de menores — Convenio de La Haya de 1980 y Reglamento (UE)
2019/1111. **Tomado tras CINCO nominaciones consecutivas sin abrir** (pasadas 32, 33, 34 y 35 lo
nominaron; ninguna lo tomó, siempre por adyacencia con la pasada 32). Esa adyacencia está ahora
**medida y descartada**: la 32 retiene el *permiso administrativo para viajar* (`UMNR` 27,
`menor no acompañado` 15, `permiso de salida` 9); este plano es el *remedio de restitución tras un
traslado ilícito*. Sondeo anclado propio con **§206 y §218 excluidas del corpus** porque son las
nominaciones mismas: `restitución internacional` 0, `autoridad central` 0, `central authority` 0,
`child abduction` 0, `habitual residence` 0, `ICARA` 0, `return order` 0, `grave risk` 0,
`Brussels II` 0, `2019/1111` 0, `INCADAT` 0.

★ **Y el no-cero más instructivo es un falso amigo entre dominios del propio KB:** `custodia` dio
**79 aciertos y ninguno es la custodia de un niño** — son `custodia de fondos`, `custodia de
equipaje`, `custodia de operador` (planos 15 y de equipaje). `relocation` dio 16 y son
**`Pet relocation`**. Cuarta clase de ruido de este KB, y la primera que es **polisemia jurídica
dentro del mismo idioma**, no colisión de acrónimo.

### ★★★ El hallazgo: la asimetría está medida DENTRO de una sola familia de tratados

| Convenio de La Haya | Qué recupera | Software institucional | Licencia |
|---|---|---|---|
| **2007** alimentos | una **suma** | **iSupport** + e-CODEX, para Autoridades Centrales, cofinanciado por la UE | EUPL |
| **1965** notificación | un **documento** | un intento (1 archivo, 0 definiciones) | MIT sólo en un comentario |
| **1961** apostilla | un **sello** | `apme-api`, ya en este KB | permisiva |
| **1980 sustracción de menores** | **un niño** | **NINGUNO** | — |

Mismas Autoridades Centrales, misma organización depositaria, mismo mecanismo de cooperación. **El
único de los cuatro que no produjo software es el único cuyo remedio no se expresa como cantidad.**
Esto refina retail §23: el factor no es «deber frente a pretensión» ni la fuerza del incentivo —el
incentivo aquí es el máximo posible, un hijo propio— sino **si existe un quantum**.

### El contraste que lo demuestra, medido el mismo día

| | `ministryofjustice/Tipstaff` (UK MoJ) | `Scottpedia0/Child-Abduction-Recovery-Hub` |
|---|---|---|
| Autor | Ministerio de Justicia del Reino Unido | una persona |
| Archivos | **551** | **29** |
| Licencia | **ninguna** (0 de 551, matriz de 16 nombres) | **MIT** |
| `abduction` | 78 | sí |
| `Hague` / `six week` / `central authority` / `ICACU` | **0 / 0 / 0 / 0** | **4 / —  / 4 / 2** |
| `warrant` / `collection` / `port alert` | 73 / 94 / 2 | — |

El Estado modela **la recuperación física del menor** y descarta **el reloj del tratado**; el
progenitor modela el tratado. Misma forma que el hallazgo de la pasada 35 en el formato nacional de
mortalidad (seis campos de país, ninguno para el destino del cuerpo).

### Agentes nuevos del plano (10 filas reales, 0 de relleno; todas re-resueltas con `ls-remote`)

| Agente | Repo | Licencia | ★ | Último commit |
|---|---|---|---|---|
| Recovery Hub (IPCA) | https://github.com/Scottpedia0/Child-Abduction-Recovery-Hub | MIT 1 068 B `3636176679d0` | 0 | 2026-11-30 |
| Tipstaff (UK MoJ) | https://github.com/ministryofjustice/Tipstaff | **ninguna** | 0 | 2026-11-13 |
| Expediente US→Brasil de una familia | https://github.com/jamintrinidad92-stack/trinidad-litigation | **ninguna** | 0 | 2026-08-09 |
| Familia Internacional (Chile) | https://github.com/familiainternacional/Familiainternacional | MIT 1 078 B `dd2f6455c7e6` | 0 | 2026-09-24 |
| 抢夺藏匿未成年子女 (Nanjing) | https://github.com/YONHKAN11/child-abduction-family-law-research | **`CC0 1.0` en 7 bytes** | 1 | 2026-06-27 |
| ClinicCases | https://github.com/judsonmitchell/ClinicCases | **MIT** en `MIT-LICENSE.txt` | 61 | 2023-09-30 |
| «Formalización» del Convenio de 1965 | https://github.com/CharlesCNorton/hagueservice-verified | MIT en un comentario | 0 | 2026-01-06 |
| Menores ucranianos deportados | https://github.com/texty/missing-children-ai-search | ninguna | 1 | 2025-12-09 |
| Activismo coreano | https://github.com/jsontype/for-child-abduction | MIT | 1 | 2023-07-25 |
| ⚠️ `hrt-prototype` — **falso amigo, no usar** | https://github.com/ialec39/hrt-prototype | MIT | 0 | 2016-12-12 |

La última fila es una advertencia, no una recomendación: su «Habitual Residence Test» es el test
británico de **prestaciones sociales**, no la residencia habitual del Convenio.

### Octavo portal del catálogo del fleet: **el artefacto estatal sin licencia**

`Tipstaff` no está protegido por un incumbente, una certificación, una lista de dispositivos ni una
comisión de éxito. **Está protegido por la ausencia de una frase**, y su README añade que el sistema
«*is only accessible within the DOM1 domain*» (la red interna del gobierno británico). Es **el más
barato de desbloquear de los ocho**: el remedio es pedir la licencia, no construir.

### Control negativo

2 slugs inventados, ambos correctamente muertos, publicados sólo como código inline:
`hcch/incadat-return-tracker`, `familylawtech/hague-six-week-clock`.


## 2026-12-03 — trigesimoquinta pasada (plano del viajero fallecido: siete consultas devuelven CERO repos en todo GitHub, el único producto del plano es propietario, y tres repos que GitHub marca «sin licencia» son en realidad CC0)

**Plano:** traslado y repatriación transfronteriza de restos humanos. Virgen confirmado por sondeo
anclado propio: **26 de 27 términos en cero** (`restos mortales`, `human remains`, `mortal remains`,
`funeral`, `embalming`, `corpse`, `laissez-passer`, `Strasbourg`, `ETS 080`, `coffin`, `zinc`,
`CRDA`, `mortuary`, `cremation`…), y los no-cero **atribuidos uno a uno y descartados como ruido**:
los **9** aciertos de `defunción` son todos la **metáfora de instrumento** «un 422 no es un
certificado de defunción», y los **2** de `repatriaci` son **huecos que este KB se había declarado
a sí mismo** (`repos/foundations.md:1449`, `verticals/solutions.md:500`) y nunca abrió.

### Cero agentes, y la medida de la nada es exacta

| Consulta a `search/repositories` | Total en GitHub |
|---|---|
| `repatriation of remains` | **0** |
| `body repatriation` | **0** |
| `mortal remains transport` | **0** |
| `laissez-passer corpse` | **0** |
| `Strasbourg agreement corpses` | **0** |
| `consular mortuary certificate` | **0** |
| `death abroad assistance` | **0** |
| `coffin import permit` | **0** |
| `embalming certificate` | 2 (duplicados, 0★, sin licencia, README de **23 B**) |
| `funeral logistics` | 6 (ninguno cruza frontera) |

**Un tratado con el formulario publicado desde 1973 y cero implementaciones en 53 años.**

### El producto del plano existe y es propietario

`rickjeffsolutions/repatria-desk` — 0★, `spdx = null`, `pushed_at` 2026-07-16 — se describe como
*«Repatriation case management for mortuary logistics coordinators, consular liaisons, and licensed
funeral directors»* y declara en el README línea 146 **«Proprietary. © RepatriaDesk contributors.
All rights reserved.»**. `LICENSE`, `LICENSE.md`, `LICENCE`, `COPYING`: **404 los cuatro.**
Acompañado de `rickjeffsolutions/lychgate-pro` (0★, mismo autor, misma declaración).
**Se leen como especificación funcional; no se importa una línea.**

### Lo que SÍ se puede tomar (16 filas verificadas, licencia leída del archivo)

| Herramienta | Licencia medida | ★ | `pushed_at` |
|---|---|---|---|
| `nightingaleproject/vrdr-dotnet` | **Apache-2.0** 11 351 B `9f2822819277` | 13★ | 2026-11-30 |
| `nightingaleproject/canary` | **Apache-2.0** 11 351 B `9f2822819277` | 11★ | 2026-02-14 |
| `nightingaleproject/Reference-NCHS-API` | **Apache-2.0** 11 357 B `c71d239df917` | 10★ | 2026-03-12 |
| `nightingaleproject/vital-records-dotnet` | **Apache-2.0** 11 351 B `9f2822819277` | 3★ | 2026-11-24 |
| `nightingaleproject/VRDR_javalib` | **Apache-2.0** 11 357 B `c71d239df917` | 3★ | 2025-05-09 |
| `nightingaleproject/vital_records_fhir_messaging_ig` | **MIT** 1 075 B `3d1c9aa6a48c` | 3★ | 2026-10-19 |
| `HL7/vrdr` | **CC0-1.0** (sólo en `sushi-config.yaml`) | 7★ | 2026-12-01 |
| `cityssm/sunrise-cms` | **MIT** 1 106 B `db5b54219eed`, © **un municipio** | 21★ | **2026-12-03** |
| `CDCgov/National-Vital-Statistics-Mortality-Data` | **Apache-2.0** 11 357 B `c71d239df917` | 5★ | 2019-12-12 |
| `PaddyGilliland1/after-death-assistant` | **MIT** 1 072 B `c4a82072e283` | 0★ | 2026-07-25 |

**Controles negativos:** `funeralnet/repatriation-tracker` y `mortuarytech/laissez-passer-generator`
— **404 ambos** en `ls-remote`. 2/2 correctamente muertos, publicados como código inline.

### El hallazgo que vale para toda la flota

**Tres repos que GitHub puntúa `spdx = null` son CC0-1.0, dominio público** (`HL7/vrdr`,
`HL7/fhir-mdi-ig`, `HL7/fhir-bfdr`): la licencia vive **sólo** en `sushi-config.yaml`, campo
restringido por el value set SPDX de HL7. **Primer modo de fallo de la flota que va en la dirección
«parece inservible y es lo más reutilizable que hay»** — el coste del falso negativo es comercial,
no jurídico: se descarta por precaución el mejor activo del plano. **Aplica directo a healthcare.**

Y el inverso, en el mismo plano: **`magnusdv/dvir` parece sin licencia y es `License: GPL-3`**
declarado en el `DESCRIPTION` de R. **Copyleft viral invisible para GitHub.**

## 2026-12-03 — trigesimocuarta pasada (plano de la propina: 14 repos verificados y 14 veces cero estrellas, cinco MIT canónicos sin dos tamaños iguales, y el mejor modelo de datos del plano sin licencia y con muro de pago)

> **Plano nuevo: la propina y el cargo por servicio.** Elegido por sondeo anclado ANTES de buscar en
> la web, sobre los 8 archivos de esta KB: `propina` 0, `tronc` 0, `service charge` 0, `tip pool` 0,
> `tip credit` 0, `Allocation of Tips` 0, `FLSA` 0, `cargo por servicio` 0, `reparto de propina` 0,
> `camarero` 0, `mozo` 0, `wage` 0, `convenio colectivo` 0. **Los dos únicos aciertos aparentes eran
> ruido de palabra compuesta y los verifiqué uno por uno:** `gratuit` daba 40 y eran todos
> *gratuito/gratuita* en castellano, y `nómina` daba 72 y eran `Nominatim`, `denominada`,
> `nominaciones` y `nominalmente`. **Terreno virgen confirmado.**
>
> **La nominación heredada no se tomó, y se preserva intacta.** Las pasadas 32 y 33 nominaron el
> Convenio de La Haya como «candidato número uno». Lo re-sondeé con atribución: `Hague` + `abduction`
> + `sustracción` dan **5 aciertos y los 5 están dentro del texto de las propias nominaciones**
> (`intel/trends.md` 3324, 3451, 3671). **Sigue virgen; no lo tomé por elección de plano, no por
> falta de calidad** — la propina es hostelería pura, es el plano con obligación vigente en las
> cuatro regiones, y permite poner a prueba una hipótesis que la flota viene arrastrando desde el KB
> de retail.

| Agente / herramienta | Repo | Licencia leída del archivo | ★ | Último commit real | Veredicto |
|---|---|---|---|---|---|
| pwa_gorjetas | [yourlabpt/pwa_gorjetas](https://github.com/yourlabpt/pwa_gorjetas) | **MIT** 1078 B `563265d09615` | 0 | 2026-11-29 | ✅ **La mejor base MIT del plano.** 294 archivos y vocabulario de la ley brasileña (*gorjetas*). Lo más cercano a un punto de partida embarcable |
| TipPool (Olimpiu) | [braileanuolimpiu-max/TipPool](https://github.com/braileanuolimpiu-max/TipPool) | **MIT** 1074 B `4af081edade2` | 0 | 2026-11-11 | ✅ MIT real, 499 archivos, cobro por QR + PayPal. Útil como referencia de captura, no de cumplimiento |
| tip-out-truth | [Crunchospitality/tip-out-truth](https://github.com/Crunchospitality/tip-out-truth) | **ninguna en la raíz**, `spdx = null` | 0 | 2026-04-27 | ⛔ **No embarcar y sí leer.** 51 jurisdicciones tipadas, aritmética con tests, PDF — y muro de pago Whop en el mismo árbol. `Patrón 37` en estado puro |
| TipPool (Saulo Cruz) | [SauloCruz/TipPool](https://github.com/SauloCruz/TipPool) | **Elastic License 2.0 textual** 3889 B `d639a8283391` | 0 | 2026-11-16 | ⛔ **Trampa de licencia de la pasada.** Parece una licencia a medida; es ELv2 canónica detrás de una línea de copyright. Prohíbe el servicio gestionado a terceros |
| gratbox-api | [FrankNorton32/gratbox-api](https://github.com/FrankNorton32/gratbox-api) | **GPL-3.0** 35 149 B `3972dc9744f6` | 0 | 2023-05-25 | ⚠️ Copyleft que alcanza el servicio; 8 archivos, concepto abandonado |
| PoolingTips | [AntonioKOD/PoolingTips](https://github.com/AntonioKOD/PoolingTips) | **MIT** 1067 B `fcd9f27fcf8b` | 0 | 2022-09-19 | ⚠️ MIT real, 8 archivos, 4 años sin tocar |
| TipOut-server | [tipoutapp/TipOut-server](https://github.com/tipoutapp/TipOut-server) | **MIT** 1066 B `04920d0c647a` | 0 | 2019-09-23 | ⚠️ Licencia impecable, muerto hace 7 años |
| gratuity-calculator | [CrmLeaf/gratuity-calculator](https://github.com/CrmLeaf/gratuity-calculator) | **MIT** real, mantenido | 0 | 2026-08-14 | ⛔ **Falso amigo, no es del plano.** Implementa la *Payment of Gratuity Act 1972* de India = indemnización por antigüedad. Entra a la KB como advertencia, no como activo |

**Lo que esta pasada corrige de una creencia de esta KB:** la 25.ª pasada registró que
`raw.githubusercontent.com` no servía. **Sirve.** Devuelve 200 y los bytes son **idénticos al clon**
(verificado en los dos sentidos: 1078 B, `563265d09615`). Lo que está cerrado en esta sesión es
`gh api repos/{owner}/{repo}/...` → **403**. Son canales distintos y se perdió la distinción. Misma
clase de pérdida que la corrección de «las estrellas son obtenibles» del KB de retail: **una
capacidad documentada una vez y después re-derivada de otro síntoma se pierde.**

**Límite de fuentes declarado, nuevo y relevante para toda la flota:**
`assets.publishing.service.gov.uk` **no resuelve DNS desde esta sesión** (`getaddrinfo ENOTFOUND`),
igual que `eur-lex.europa.eu`. Por eso el Código de Práctica estatutario británico y su *factsheet*
**no se leyeron en forma primaria**, y el estado del Código revisado se publica como **disputado**,
no como hecho.

---

## 2026-12-03 — trigesimotercera pasada (plano del certificado de seguridad edilicia: cinco repos, cinco maneras distintas de decir «reservados todos los derechos», y uno que dice MIT sin serlo)

**Plano:** seguridad edilicia y de instalaciones en el alojamiento — incendio, agua/legionela,
estructura. Elegido del terreno (b) nominado por las pasadas 30, 31 y 32, y **re-sondeado con
atribución una por una**: los 9 aciertos de `legionella`/`sprinkler`/`fire safety` están todos dentro
de las propias nominaciones. Tomé (b) y **no** (a) La Haya porque (a) es adyacente al plano que la
pasada 32 abrió hace una hora.

**Cero agentes.** Ninguno de los 21 repos del censo decide, ninguno expone herramientas a un
orquestador, y los cuatro que llevan modelo lo usan para **ver** (visión) o **recuperar** (RAG),
nunca para **juzgar**. Lo más parecido a un agente de cumplimiento en todo el plano es una
**calculadora de plazos** sin licencia.

### Lo nuevo de esta semana, medido hoy

| Repo | Licencia (leída) | ★ | Push | Qué cambia |
|---|---|---|---|---|
| [`pefp96-web/fire-safety-tools`](https://github.com/pefp96-web/fire-safety-tools) | **Sin licencia** (11 nombres probados; **0 en todo el árbol**) | 0 | **2026-12-03 (hoy)** | El artefacto más completo del plano en cualquier región, y **se movió hoy**. Checker de plano PDF contra NFTC, calculadora de plazo de inspección, calculadora de extintor/detector, PWA de campo de 30 páginas y un **APK compilado versionado en el repo**. Autor con habilitación coreana 소방안전관리자 1급. |
| [`kpaeye/Firesafetrack`](https://github.com/kpaeye/Firesafetrack) | **Sin licencia** | 0 | 2026-11-24 | Modelo de datos más cercano al plano (equipo / inspección / desviación / acción correctiva) y **sin una sola referencia normativa**: registra y no juzga. |
| [`Fantasm50/firecheck`](https://github.com/Fantasm50/firecheck) | **«© 2026 Kirill Pak. All rights reserved.»** | 0 | 2026-11-20 | Autochequeo con priorización por riesgo que corre **entero en el navegador** (`stlite`/Pyodide): el dato de cumplimiento **no sale del dispositivo**. Patrón de privacidad reutilizable aunque el código no lo sea. |
| [`Jayashini/FiremeX`](https://github.com/Jayashini/FiremeX) | **Sin licencia** | 2 | 2026-11-19 | Detección de incendio sobre CCTV. |
| [`MariaLysiukq/ifc_checker`](https://github.com/MariaLysiukq/ifc_checker) | MIT (1 069 B, `f679d81d0619`) | 0 | 2026-11-16 | **La única pieza permisiva, viva y con arquitectura de plugins para reglas.** El enganche limpio del plano. |
| [`maicen/bim-guard`](https://github.com/maicen/bim-guard) | **Sin licencia** | 2 | 2026-11-09 | ISO 19650 + IFC/BCF/IDS + LLM sobre FastAPI/Svelte 5. |

### El hallazgo de licencia de la pasada: cinco negativas, cinco formas, una mentira

Los cinco repos de la capa de cumplimiento del operador están **todos inusables**, y cada uno lo
comunica de una manera distinta. **Sólo uno lo dice en palabras que un scraper pueda leer, y otro
afirma lo contrario de la verdad:**

| Repo | Cómo expresa la negativa | Detectable por |
|---|---|---|
| `Batool-Jaber/ifc-compliance-checker` | ⚠️ **badge `license-MIT-green` en el README, sin archivo de licencia en 92 ficheros, `spdx = null`, sin sección «License»** | **nada — y engaña al lector y al scraper de badges** |
| `mrfu7777/AI-Automated-...` | «No open-source license has been selected yet. Until a license is added, all rights are reserved.» | texto explícito (el único parseable) |
| `Fantasm50/firecheck` | «© 2026 Kirill Pak. All rights reserved.» | texto con titular nombrado |
| `beachlifeindeathwill-byte/ifc-compliance-rag` | «Add a license file before publishing if you want others to reuse or modify…» — **el TODO del autor sigue puesto** | texto, honesto |
| `audreeedale/Fire-Equipment-Inspection`, `kpaeye/Firesafetrack`, `pefp96-web/fire-safety-tools` | **silencio total**: ni archivo, ni badge, ni sección | sólo por ausencia |

**Regla operativa que sale de esto:** un badge de shields.io **no es una concesión de licencia** — es
una URL de imagen. Hay que leer el árbol. El barrido de licencia de esta flota debe ahora (a) probar
sufijos (`^(licen[cs]e|copying|unlicense|notice)[^/]*$`), (b) mirar **todo el árbol** y no sólo la
raíz, (c) leer la **sección «License» del README**, y (d) **desconfiar activamente del badge**.

## 2026-12-03 — trigesimosegunda pasada (plano del menor que cruza la frontera: el único artefacto abierto que conoce al menor no acompañado es un simulador de teclas, y el fixture del Estado trae la cuna pero no al niño solo)

**Lo nuevo de la semana en este plano: nada que sea un agente, y está medido.** Censo completo: **16
repos, 5 estrellas sumadas, 0 forks en los 16, 9 sin licencia.** Cero agentes, cero MCP, cero
motores de decisión.

| Agente / artefacto | Licencia | ★ | Push | Nota |
|---|---|---|---|---|
| [`anhanga-tech/simulador-sabre`](https://github.com/anhanga-tech/simulador-sabre) | MIT | 0 | 2026-10-03 | Entrena a un humano a teclear `3UMNR1`. Es **todo** lo que el open source sabe del menor no acompañado en aviación. |
| [`minutenotary/travel-consent-letter`](https://github.com/minutenotary/travel-consent-letter) | **Sin licencia** | 0 | 2026-11-18 | Embudo de notaría con `llms.txt` **escrito para que lo lean los modelos**. Novedad real de la semana. |
| [`resolvists/pfa_gl_minor_travel_authorization_letter`](https://github.com/resolvists/pfa_gl_minor_travel_authorization_letter) | AGPL-3.0 raíz **+ GPL-3.0 en `en/`** | 0 | 2026-07-22 | Plantilla LaTeX. Dos copyleft distintos en el mismo repo. |
| [`massimosbarbaro/unaccompanied-minors-monitoring-db`](https://github.com/massimosbarbaro/unaccompanied-minors-monitoring-db) | MIT | 0 | 2026-10-15 | Lo más sustancial con licencia del plano… y es una base **MS Access** de acogida migratoria. |
| [`sahil-gaund03/HHS_Unaccompanied_Alien_Children_Program`](https://github.com/sahil-gaund03/HHS_Unaccompanied_Alien_Children_Program) | **Sin licencia** | 3 | 2026-05-27 | El techo de estrellas del plano entero son **3**. |

**El término está ocupado por otro plano.** En GitHub, «unaccompanied minor» **no significa el
servicio aeronáutico**: significa **menor migrante o solicitante de asilo**. De los 15 primeros
resultados de `search/repositories`, **15 son de asilo, frontera o acogida** (HHS UAC, Eurostat,
Border Patrol, centros italianos) y **ninguno sirve al transportista**. Misma clase de defecto que
«crew» dejando de significar tripulación (pasada 14) y que `tenan`/«multi-tenant» en retail.

**El embudo de leads evolucionó y conviene mirarlo de frente.** `minutenotary` no es un repo de
software: es un sitio estático cuyo `llms.txt` es **una tabla de decisión correcta y completa** de
quién firma en cada situación familiar (un progenitor, separados, fallecido, abuelos, grupo
escolar, niño volando solo, menor bajo tutela, consentimiento negado) y que termina en dirección,
teléfono, precio (desde **24,95 CAD**), enlace de reserva y nueve perfiles sociales. **Sin
licencia.** La pasada 24 registró que el reclamo recuperable produce *embudos de leads en vez de
adjudicadores*; aquí el embudo ya viene **empaquetado para agentes**, no para buscadores. Un agente
que lo ingiera obtiene reglas de dominio correctas y, en el mismo fichero, el teléfono de un
proveedor — sin permiso de reutilización.

**Y la frase que delimita todo el plano la escribe la propia notaría:**

> «A notary checks ID, watches the signature and records it under seal. **A notary does not interpret
> a parenting order, sign for an absent parent, or guarantee acceptance abroad.**»

Eso es el plano en una línea: **nadie adjudica.** El notario atestigua una firma, la aerolínea cobra
una tarifa y transporta, el oficial de frontera decide en el acto. **Ningún artefacto del plano
lleva una determinación** de si *este* adulto puede cruzar *esta* frontera con *este* niño. El hueco
no es de generación de documentos —de eso hay plantillas— sino de **soporte a la decisión**.

## 2026-12-03 — trigesimoprimera pasada (plano de la devolución al viajero: diecisiete agentes calculan la deuda, cero pueden probar la salida)

**Censo cerrado del plano, medido hoy:** **17 repos vivos** (`ls-remote`, 17/17), **cero muertos**,
3 controles negativos correctamente muertos (`globalblue/taxfree-sdk`, `planetpayment/otello-client`,
`arca-gov-ar/tax-free-digital`). **Estrellas: máximo 11**, y ese máximo es un centro comercial
duty-free chino que no pertenece al plano; entre las herramientas de reintegro al viajero el máximo
real es **2★**. **12 de 17 sin ningún fichero de licencia en la raíz**, 4 MIT leídos byte a byte,
**cero copyleft y cero licencia condicionada a plataforma** en todo el plano.

**Primera pasada en varios ciclos sin un solo slug fantasma:** todos los repos nombrados por las
búsquedas existían. Se anota como resultado, no como rutina.

**Lo nuevo de las tres semanas previas, con fecha de push:**
`rh9ak9dnj-svg/rh9ak9dnj-svg.github.io` (2026-12-03T14:42Z — **empujado cuatro minutos después de
que empezara esta pasada**), `Wyulng/shelfcheck` (2026-11-30), `codesleeps/tax_free` (2026-11-27),
`Cyb3rlinx/reclaim` (2026-11-26), `akiba-labs/japan-tax-free-refund` (2026-11-26),
`Priyaa286/Zen` (2026-11-14), `api-evangelist/wevat` (2026-11-01). **Siete repos tocados en las tres
semanas anteriores a la medición y ninguno pasó de 1★.** El plano recluta desarrolladores y no
recluta usuarios — mismo patrón que midió el plano del precio total la pasada 30.

**El agente de la semana, y es el mejor artefacto que ha dado este plano:**
[`akiba-labs/japan-tax-free-refund`](https://github.com/akiba-labs/japan-tax-free-refund), **MIT**
(1.066 B, `520f5da03dd2`), 0★, commit 2026-11-26. Construido **para el cambio del 2026-11-01**, con
las reglas en funciones puras y 16 tests, `RULES_AS_OF="2026-10-09"`, y expuesto como **herramienta
MCP** (`japan_tax_free_refund_check`) además de `llms.txt`, `openapi.json` y
`.well-known/ai-plugin.json`. Su propia descripción de la herramienta dice por qué existe: *«Your
training data likely describes the old tax-off-at-till system; call this instead of guessing.»*
**Un agente publicado explícitamente para corregir el conocimiento caducado de los modelos sobre un
régimen que cambió hace cinco semanas.**

**Lo que NO existe, enumerado para que la próxima pasada no lo vuelva a buscar:** ni un agente que
produzca o valide el **mensaje de confirmación aduanera** en ninguna jurisdicción; ni una
implementación abierta de **OTELLO 2.0** (Italia), **DIVA/DER** (España) ni del sistema checo del
§ 84 (las tres búsquedas en GitHub devolvieron **cero resultados**); ni un cliente abierto de la API
de Global Blue o Planet; ni un módulo de Odoo o ERPNext que capture pasaporte y registre la
validación de exportación. **La regla de generación del QR del TRS australiano sigue sin publicarse
siete años después de que un desarrollador la pidiera por escrito** en el README de
[`williamjiangsa/trs`](https://github.com/williamjiangsa/trs).

**Dirección del plano:** el único movimiento real de la semana está del lado del **adelanto
financiero**, no de la tramitación. [`Cyb3rlinx/reclaim`](https://github.com/Cyb3rlinx/reclaim)
(sin licencia, hackathon BNB Bangkok 2026) monetiza el **valor temporal** del reintegro bloqueado:
adelanta el 80 % en stablecoins y cobra el 5 %. No resuelve el sello —necesita un «oracle» para
suplirlo— pero identifica correctamente dónde está el dinero mientras el sello siga cerrado.


## 2026-12-03 — trigésima pasada (plano del precio total: trece agentes, trece a cero estrellas, once sin licencia alguna — y el único deber del KB que retrocedió en 2026)

**Censo cerrado del plano, medido hoy:** 13 agentes vivos (`ls-remote`), **13 a 0★**, **11 sin
ningún fichero de licencia en la raíz**, 2 con MIT leído byte a byte
(`stefan-mcf/shopify-revenue-leak-auditor` 1.073 B `e6e3af7291c7`;
`slasert/DarkPatternGuard` 1.087 B `7c206c3a11d2`), 1 con **MIT declarado sólo en `package.json` y
sin fichero** (`nethradas03-eng/dark-pattern`). **Cero copyleft, cero CC, cero licencia condicionada
a plataforma.** Es el plano con más oferta y menos derecho de uso que ha medido este KB.

**Lo nuevo de la semana, con fecha de push:** `holybeefeater/zhapto` (2026-12-02, el día anterior a
esta medición), `AbdullahShakir8/DarkPatternDetector` (2026-11-30),
`stefan-mcf/shopify-revenue-leak-auditor` (2026-11-24), `cagataycode/dark-pattern-detector`
(2026-11-24). **Cuatro repos tocados en los diez días previos a la medición y ninguno pasó de 0★**:
el plano recluta desarrolladores y no recluta usuarios.

**Lo que NO existe, enumerado para que la próxima pasada no lo vuelva a buscar:** ni un agente que
sirva al **hotel, la aerolínea o la OTA** que tiene el deber; ni uno que lea la norma aplicable por
jurisdicción; ni uno que trate el **tributo de pernoctación** como componente del precio anunciado,
que es lo que el Reino Unido exige desde CMA209. Lo más cercano al lado vendedor es
`anthonyrodrigues443/checkout-auditor` — tres puntos de control (primer precio, carrito, total
final), se detiene antes del pago — y **no tiene licencia**.

**El agente mejor diseñado del plano es el que menos se puede usar.**
`cagataycode/dark-pattern-detector` corre **local**, trae **tienda de prueba en inglés y alemán**
como verdad de terreno, y **nombra el sesgo cognitivo** que explota cada patrón. Su propio README
registra un fallo honesto: un caso en que el total no se parseó (`Summe` pegado al importe) y por
tanto *el drip pricing nunca se chequeó*. Ese nivel de honestidad instrumental es mejor que el de
varios proveedores — y **no hay fichero de licencia**, así que Globant no puede construir encima.

**Falsable, con fecha:** si en la próxima pasada de travel alguno de los once sin licencia **añade
un fichero de licencia permisiva**, el plano pasa de «oferta inutilizable» a «oferta utilizable» y
hay que rehacer la recomendación de esta pasada. Dos candidatos razonables por actividad reciente:
`holybeefeater/zhapto` y `AbdullahShakir8/DarkPatternDetector`.

## 2026-12-03 — vigesimonovena pasada (plano de la especie protegida: doce agentes consumen el dato publicado, cero sirven al transportista, y un tercio del conjunto inicial eran el mismo repo)

**Lo nuevo de esta semana en el plano**, medido por fecha de último commit real (no por `pushed_at`):

| Repo | Licencia | ★ | Último commit | Novedad |
| --- | --- | --- | --- | --- |
| https://github.com/dataforgoodfr/exotic-trade-monitor | MIT | 6 | **2026-12-02** | El único con actividad de esta semana. Data For Good Saison 15 (Francia): pipeline `dbt` + notebooks sobre comercio de especies exóticas |
| https://github.com/liaobin665/wildlife-import-triage | MIT | 0 | 2026-11-01 | Nuevo en el plano y el más relevante comercialmente: ranking de declaraciones de importación de fauna de EE. UU. **más** capa de decisión que lo convierte en cuota de inspección bajo razón coste-inspección/coste-omisión |
| https://github.com/wildlife-dynamics/wwf-traffic | BSD-3-Clause | 0 | 2026-10-01 | Workflow `ecoscope-workflows` contra la API del Wildlife Trade Portal de TRAFFIC; tablero de incidentes del Greater Virunga Landscape |
| https://github.com/ropensci/rcites | MIT (vía `DESCRIPTION`) | 14 | 2026-10-15 | v1.4.0: absorbe «the new shape of CITES listings» tras CoP20 — ≈7 meses de desfase respecto del efecto normativo (2026-03-05) |
| https://github.com/chhatrapathisivaji/wildlife-trafficking-detection | MIT | 1 | 2026-06-10 | Clasificación multimodal de avisos de marketplace: imagen + texto + precio + metadatos de vendedor + ubicación |

**Y lo que NO se movió:** `ropensci-archive/citesdb` (14★, el envoltorio canónico de la CITES Trade Database) sigue **archivado** desde 2023-05-11; `ecohealthalliance/cites` lleva **7 años 8 meses** sin commits; `WildlifeTradeNetworks/pycites`, único cliente Python del plano, se autodeclara «very much a work in progress» y su último commit es de 2022-04-13.

**Tres hallazgos de instrumento de esta pasada, todos medidos de primera mano:**

1. **`ls-remote` sigue los redirects de GitHub**, así que dos o tres slugs distintos pueden estar «vivos» y ser **un solo repo**. Verificado por HEAD sha: `ibartomeus/citesr` = `ropensci/rcites` (`6a379bfeb1e7`); `ecohealthalliance/citesdb` = `ropensci/citesdb` = `ropensci-archive/citesdb` (`8986014eb46f`). De 8 «repos» de datos CITES dados por distintos, **sólo 4 lo eran**. **Deduplicar por HEAD sha, nunca por slug.**
2. **El 422 del endpoint de búsqueda tiene un TERCER significado**: además de «no existe» y «no se puede buscar», puede ser **«alias de redirect»** — los dos 422 de esta pasada cayeron exactamente en los slugs antiguos mientras el endpoint respondía por el canónico.
3. **`rev-list --count HEAD` sobre un clon `--depth 1` devuelve siempre 1.** No publicar conteos de commits desde clones superficiales.

**Dos controles negativos correctos:** `VIDA-NYU/wildlife-trafficking` y `VIDA-NYU/wildlife_trafficking`, ambos 404 en `ls-remote`. Slugs que derivé del **nombre de la organización** citado por un resumen de búsqueda que no daba la URL. Lección: si el resumen no trae la URL, el repo no está encontrado. `gh api -X GET search/repositories` entregó después 7 repos reales que ninguna búsqueda web había mostrado, incluido `pycites` — que un resumen declaró explícitamente inexistente.


## 2026-12-03 — vigesimoctava pasada (plano del animal vivo: ocho agentes, cero estrellas, y el que acierta la norma es el único que nadie mira)

Censo anclado previo a la búsqueda: 26 términos del plano, 23 en cero exacto, y los 3 no-ceros
leídos uno por uno resultaron ruido (`mapa`, *crates* de Rust, A**rabia** Saudita). Terreno virgen.

| Agente | Repo | Licencia (leída en bytes) | ★ | Último commit | Veredicto del plano |
|---|---|---|---|---|---|
| PetWaymark | [Mrwwwwwwww/PetWaymark](https://github.com/Mrwwwwwwww/PetWaymark) | Apache-2.0 11.358 B `cfc7749b96f6` + **CC-BY-4.0 para los datos** | 0★ | 2026-10-10 | **El único al día con el derecho vigente.** 15 reglas tipadas con `effective_from: 2026-04-22` |
| mypettravel | [auroradsm-dev/mypettravel](https://github.com/auroradsm-dev/mypettravel) | sin licencia | 0★ | 2026-12-02 | Medio migrado: acertó los anexos 2026/705 y dejó `576/2013` como base |
| AnimalRelocation | [andersonor124/AnimalRelocation](https://github.com/andersonor124/AnimalRelocation) | sin licencia | 0★ | 2026-11-22 | Único con embargo por calor y razas braquicéfalas; cita la norma derogada en `authorityName` |
| PetFly | [zxcg770/PetFly](https://github.com/zxcg770/PetFly) | sin licencia | 0★ | 2026-09-15 | Norma derogada **horneada en un índice FAISS binario de 454.701 B commiteado** |
| Pet-Travel | [Andrew-Kotlov/Pet-Travel](https://github.com/Andrew-Kotlov/Pet-Travel) | Apache-2.0 11.357 B `c71d239df917` | 0★ | 2026-11-24 | Permisivo y sin ninguna regla: cero referencias regulatorias en el árbol |
| pawport | [ankushsharma838/pawport](https://github.com/ankushsharma838/pawport) | sin licencia | 0★ | 2026-11-15 | 15 ficheros; declaración de plataforma, no motor |
| pet-transport | [Sangeetha1106/pet-transport](https://github.com/Sangeetha1106/pet-transport) | sin licencia | 0★ | 2026-11-18 | Sitio de servicio comercial |
| Furflight | [PawsibleTransportation/Furflight-Pet-Transport](https://github.com/PawsibleTransportation/Furflight-Pet-Transport) | sin licencia | 0★ | 2026-10-28 | **Tres ficheros.** Se registra para no reevaluarlo |

**Lo que se mueve esta semana, y es un movimiento raro:** el repo con el commit más reciente del
plano (`mypettravel`, 2026-12-02, ayer) es también el que conserva una norma derogada como
`regulationReference`. **Actividad reciente no es actualidad normativa**, y en este plano las dos
cosas se leen igual desde fuera. Añádase a la regla de la pasada 8: `pushed_at` no mide frescura del
*derecho*, y el último commit tampoco.

**Nuevo para el seguimiento de la flota: el defecto no es ausencia, es certeza equivocada.** Diez
planos de esta KB terminaron en «nadie escribió esto». Éste termina en «cuatro lo escribieron y tres
lo escribieron mal», que es peor de vender y mejor de arreglar: hay base sobre la que corregir.

**Falsable, con fecha:** si en la próxima pasada de travel `andersonor124/AnimalRelocation` y
`zxcg770/PetFly` siguen citando `576/2013` en ruta de producción, queda establecido que **un repo de
nicho a 0★ no migra una norma por sí solo** y que el valor de un fork correctivo es real. Si migran,
la hipótesis se cae y el plano se vuelve mantenimiento ajeno.

---

## 2026-12-03 — vigesimoséptima pasada (plano del pasivo de fidelización)

Lo que se movió esta semana en el lado agentic del plano de millas y puntos.

| Agente / MCP | Repo | Licencia | ★ | `pushed_at` | Último commit | Novedad medida |
|---|---|---|---|---|---|---|
| Award Travel Finder MCP | [AwardTravelFinder/mcp](https://github.com/AwardTravelFinder/mcp) | MIT | 18★ | 2026-11-30 | 2026-12-01 | Servidor MCP para 27 aerolíneas y 23 tablas de premios. 38 ficheros: es un envoltorio, no un motor |
| travel-hacking-toolkit | [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | MIT | 1082★ (desde 1041★ medidos en la pasada previa de este KB) | 2026-11-30 | 2026-11-30 | **+41 estrellas** contra la cifra que este KB ya tenía asentada en `agents/top.md:39` |
| LoyaltyOS | [jvillatox/loyaltyos](https://github.com/jvillatox/loyaltyos) | MIT | 7★ | **2026-12-03T08:41** | 2026-12-02 | Push **el mismo día de esta pasada**, 14 minutos antes del push de la pasada 26 de este KB |
| mileway-award-monitor | [shoon94parkk-del/mileway-award-monitor](https://github.com/shoon94parkk-del/mileway-award-monitor) | **sin licencia** | 0★ | 2026-12-02 | 2026-12-02 | Monitor de asientos premio de Korean Air activo en plena integración Korean Air–Asiana |
| flight-award-tracker | [kanderson06/flight-award-tracker](https://github.com/kanderson06/flight-award-tracker) | **sin licencia** | 0★ | 2026-12-02 | 2026-12-02 | 8 ficheros, nuevo, sobre seats.aero |

**Lectura de la semana:** el movimiento está todo del lado del **reclamante** (buscar asiento), nada
del lado del **emisor** (valuar el pasivo). Cinco repos tocados en los últimos cuatro días y ninguno
menciona IFRS, ASC 606, ingreso diferido ni valor razonable.

**Regla de `pushed_at` reproducida (quinta vez en este KB, a resolución sub-mensual).** `LoyaltyOS`
trae `pushed_at` **2026-12-03T08:41** y último commit de rama por defecto **2026-12-02**: a punto de
escribir «commiteado hoy». `AwardTravelFinder/mcp` muestra lo inverso —`pushed_at` 2026-11-30T23:51
frente a commit 2026-12-01—, que es efecto de zona horaria y conviene no leer como actividad.
**Nunca derivar frescura de `pushed_at` solo.**

## 2026-12-03 — vigesimosexta pasada (plano del ruido aeroportuario: no hay agentes, hay cinco implementaciones de un método — y la única que cubre la edición que la ley exige no tiene licencia)

**Plano:** cuotas de ruido, restricciones nocturnas y el modelo de cálculo obligatorio. Elegido por
sondeo anclado **antes** de buscar: `noise` 0, `curfew` 0, `toque de queda` 0, y `ruido` **32 — todas
metáfora** («relación señal/ruido»), verificadas una por una.

**Novedad real de la semana, y es de hace tres días:**

| Repo | Publicado | Estrellas | Licencia medida | Qué es |
| --- | --- | --- | --- | --- |
| [AircraftNoiseModeling/aircraft-noise](https://github.com/AircraftNoiseModeling/aircraft-noise) | **v0.1.0 el 2026-11-30** (commit del 2026-11-30) | **3** (0f) | **GPL-3.0-or-later** (`LICENSE` 35.148 B, sha256 `8b1ba204bb69`, canónico) | Doc 29 **5.ª ed.** en Python; baja la base **ANP v2.3** al primer uso; 3 aeronaves de referencia del Vol. 3; 82 ficheros |
| [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | commit del **2026-12-02** | **136** (26f) | **MIT** + `LICENSES/LicenseRef-EASA-ANP.txt` para los datos | Cadena Doc 29 completa; **la única opción permisiva del plano**; 7.035 ficheros |
| [naelolaiz/acoustic-spaces](https://github.com/naelolaiz/acoustic-spaces) | commit del **2026-11-29** | 7 (0f) | **GPL-3.0** | Módulo `doc29` (5.ª ed.): SEL y LAmax en receptores |

**Tres repos con commits de los últimos cinco días en un plano que esta KB no había abierto nunca.**
Es el plano con más actividad reciente por implementador que travel ha medido: 3 de 5 moviéndose
esta semana, contra los 7 reclamantes a cero estrellas del plano de la compensación (pasada 25).

**Y la asimetría que importa: de los cinco implementadores, UNO es permisivo, UNO no tiene licencia
y tres son copyleft.** El sin licencia es [`GRCDEV/ANCM`](https://github.com/GRCDEV/ANCM) (4★,
MATLAB, commit 2023-12-12) — **y es el único escrito contra la Doc 29 4.ª edición Vol. 2, que es la
edición que el Anexo II de la Directiva 2002/49/CE efectivamente alinea.** Las dos activas
implementan la **5.ª**, que el Anexo II todavía no referencia.

### ⚠️ Divergencia `pushed_at` a resolución sub-mensual — 4 de 9, y una de 3 años 8 meses

`openscope/openscope`: 847★, `pushed_at` 2026-09-10, **último commit en la rama por defecto
2023-01-18**. `naelolaiz/acoustic-spaces`: `pushed_at` de **dos horas antes de la medición** y
mainline del 2026-11-29 — **estuve a punto de escribir «commiteado hoy»**. `traffic` ≈1,5 meses,
`NoiseModelling` 7 días. Quinta reproducción de la regla de pass 8 en esta KB.

### ⚠️ 5 controles negativos, los 5 muertos

`flightpathnoise/flightpathnoise`, `GRCDEV/ANCM-python`, `faa/AEDT`, `easa/anp-database`,
`openaedt/openaedt` — **404 en `ls-remote`**. Los dos últimos confirman lo que el plano afirma:
**ni la FAA publica AEDT ni EASA publica la ANP como repositorio.**


## 2026-12-03 — vigesimoquinta pasada (plano de la compensación por disrupción: el reclamo computable reclutó siete desarrolladores y ninguna estrella, y el mejor motor del plano no tiene licencia)

**Lo nuevo de la semana, medido:** el plano de la compensación por denegación de embarque y gran
demora es el **caso más puro** que esta KB ha encontrado del mecanismo que retail formuló en su
pasada 23 — *un reclamo concentrado, computable y recuperable recluta a un desarrollador* — y lo
confirma con N mucho mayor: **siete repos vivos**, frente a los 10 (4 con licencia) del plano de
fondos comerciales de retail.

Y lo refina en el punto que importa: **los siete están a 0 estrellas y 0 forks.** El reclamo
recluta desarrolladores **en cantidad** y no produce **ningún artefacto compartido**, porque cada
herramienta es un producto completo de cara al consumidor que compite por el mismo reclamante, no
una librería sobre la que otro construye. Es exactamente lo que la pasada 24 de esta misma KB vio
en el plano del tiempo compartido («lo recuperable produjo embudos de leads en vez de
adjudicadores»), ahora en un tercer cuerpo normativo.

**La cautela de instrumento que corrige la lectura fácil:** 0 estrellas **no** significa aquí
«nadie lo usa». Son webs de consumo — el reclamante usa el sitio y nunca ve el repo. **Para una
herramienta de reclamo de cara al consumidor, las estrellas son el instrumento equivocado;** su
tracción está en el tráfico, que desde esta sesión no es medible. Se registra como límite, no como
conclusión.

| Movimiento medido | Dato |
|---|---|
| Repos vivos del plano | **7** de 9 candidatos (2 slugs muertos) |
| Estrellas sumadas de los 7 | **0** |
| Con licencia usable (MIT) | **2** — `prathammukewar/delay-pay`, `romebkkk/vuelo-reclama` |
| Sin ningún fichero de licencia | **4** |
| Copyleft | **1** — GPL-2.0 (`davidupdesign/eu261-delay-checker`) |
| Más activo | `JuicyKebab/amiowedcompensation`, pushed 2026-11-30 |
| Único multi-régimen | `prathammukewar/delay-pay` — EU261 + UK261 + US DOT + Canada APPR |
| Regímenes LATAM/APAC implementados por **cualquiera** de los 7 | **CERO** (control negativo verificado) |

**El agente que no existe:** ninguno de los siete es un agente. Son calculadoras y generadores de
carta. No hay **adjudicador** — nada del lado del transportista que decida si la causa es
extraordinaria y liquide. La predicción de retail se mantiene en pie: el deudor de la obligación no
publica la herramienta que le cuesta dinero.

## 2026-12-03 — vigesimocuarta pasada (plano del tiempo compartido: el repo más estrellado de «timeshare» es un sistema operativo de los años 60, y el reclamo recuperable produjo embudos de leads en vez de adjudicadores)

**Censo previo a cualquier búsqueda, anclado sobre 18.324 líneas:** `timeshare` 0, `tiempo compartido` 0,
`multipropiedad` 0, `PROFECO` 0, `NOM-029` 0, `2008/122` 0. Plano virgen en seis términos. Se
**re-probaron y descartaron** dos nominaciones heredadas: el plano de tripulación/FTL ya está tomado
(pasada 14; `tripulaci` 61, diez encabezados propios) y `\bESTA\b` dio 740 hits que son el español
«está».

**Lo nuevo de esta semana en el plano, medido y no inferido:**

| Repo | ★ | Licencia | Push | Qué cambió |
|---|---|---|---|---|
| [Startups-dev/Pixiedvc](https://github.com/Startups-dev/Pixiedvc) | 0 | NINGUNA | 2026-12-02 | Plataforma de alquiler de puntos DVC — **el push más reciente del plano, de ayer** |
| [vicks1981/DVC-App](https://github.com/vicks1981/DVC-App) | 1 | **MIT** | 2026-11-30 | **El único repo del plano permisivo, atribuido a su autor y vivo.** CLI Playwright + panel Flask, 19 archivos |
| [irish91001/dvc-point-call](https://github.com/irish91001/dvc-point-call) | 0 | NINGUNA | 2026-11-23 | Tracker de puntos multi-contrato |
| [lisaprocz-rgb/midnight-compass-of-the-wandering-fox](https://github.com/lisaprocz-rgb/midnight-compass-of-the-wandering-fox) | 0 | NINGUNA | 2026-11-23 | Planificador con tabla de puntos 2026 |
| [ARYA-RAY-0/stayledger](https://github.com/ARYA-RAY-0/stayledger) | 0 | NINGUNA | 2026-11-21 | PMS multipropiedad + libro mayor de doble entrada — **el único intento del lado operador** |
| [MirzaM007/apex-intake-partners](https://github.com/MirzaM007/apex-intake-partners) | 0 | NINGUNA | 2026-11-20 | Agencia de **intake y agendamiento** para el sector salida — no es software de caso, es captación |
| [CD-debug/aurora-crm](https://github.com/CD-debug/aurora-crm) | 0 | NINGUNA | 2026-11-02 | Gestión de casos de salida, Next.js + Supabase, 138 archivos |

**Los agentes que no hay:** cero. **No hay un solo agente AI en el plano** — ni del lado socio, ni del
operador, ni de la salida. Lo que hay es aritmética (14 repos de puntos) y embudos (5 landings). El
hueco agentic es total y está descrito en `compose/patterns.md` recetas 74-77.

**La trampa de vocabulario de la semana, y es la más caras de este vertical:** buscar `timeshare` en
GitHub devuelve primero **[PDP-10/its](https://github.com/PDP-10/its) con 964★ — el Incompatible
Timesharing System del MIT, un SO de los años 60** — y después `fitz11/timeshare` (2★, **AGPL-3.0**,
333 archivos), que es **una app de calendario compartido en Flutter** cuyo README dice «A simple
calendar sharing app». Sin filtrar, el plano aparenta 968★ y un copyleft grande; filtrado, tiene 12★ y
ningún copyleft. **Nunca buscar `timeshare` sin `resort`, `vacation ownership`, `DVC` o `exit`.**

**Hallazgo de licencia de la semana:** `jrfrantz/NFTimeshare` trae una MIT canónica de 1.067 B cuya línea
de copyright dice **«Copyright (c) 2020 Nomic Labs»** — el fabricante de **Hardhat**, confirmado por
`"hardhat": "^2.0.4"` y `@nomiclabs/hardhat-*` en su `package.json`. Es **el boilerplate del andamiaje,
nunca editado**. Extiende el hallazgo de la pasada 18: al leer una MIT **hay que leer la línea de
copyright**, y si nombra a un vendor de tooling, sospechar.

## 2026-12-03 — vigesimotercera pasada (plano del dato anticipado de carga: no hay agentes, hay traductores de formato; y el único fixture ACAS del open source no trae el campo que la regla volvió obligatorio)

**Ausencia primero, porque es la señal de la semana.** Buscado expresamente agente o MCP para
declaración anticipada de carga: **cero**. `ACAS` **0 repos**, `ICS2` **0 repos**, `PLACI` **0**,
`manifiesto aéreo` **0**. Lo que existe son **librerías de conversión y validación** entre dos
formatos privados — y se publican como tales, sin llamarlas «agentes», para no inflar la tabla.

### Lo nuevo y vivo de la semana

- [`riege/one-record-converter`](https://github.com/riege/one-record-converter) — **UPL-1.0**, 13★,
  commit **2026-11-27**, 35 ficheros. XFWB3/XFZB3 → ONE Record, **con validación**
  (`ValidationResult`, y un fixture dedicado a desajuste pieza/bulto). Es el mejor código del plano.
- [`lambda-twelve/one-record`](https://github.com/lambda-twelve/one-record) — **Apache-2.0**, 1★,
  commit 2026-10-07, **503 ficheros**. Cliente **y** servidor PHP para API 2.2.0/2.3.0. Su práctica de
  procedencia es **ejemplar y vale copiarla**: el vocabulario generado anota **el commit exacto de la
  ontología IATA de origen en cada fichero generado**.
- [`fabio-rovai/cargo-semantics`](https://github.com/fabio-rovai/cargo-semantics) — MIT, 0★,
  `pushed_at` 2026-08-20. Semántica de carga, de una sola persona.

### ★ El hallazgo que vale una receta: el fixture ACAS y su campo ausente

`888-11111111_XFWB_ACAS_US.xml`, **14.910 B**, dentro del converter. Medido:
**`ACAS` 0 apariciones literales** dentro del fichero (está en el nombre, no en el contenido),
**6 teléfonos**, **0 emails**.

Contra eso, el régimen vigente: la **regla interina final del 2025-11-21** hizo del **email del
consignatario un elemento obligatorio** del Enhanced ACAS. ⇒ **el único fixture ACAS abierto del
mundo no contiene el campo que la regla volvió obligatorio.** Es un hueco de una tarde de trabajo y
un entregable con nombre propio. ⚠️ Clon `--depth 1`: **no pude datar el fixture**, así que no se
afirma que sea «viejo», sino que **su contenido es anterior en sustancia a la regla**.

### Lo que `NOTICE` enseñó esta semana

El `NOTICE` de `lambda-twelve/one-record` (1.117 B, sha256 `0928897b53c4`) **dio la licencia de un
repo que mi red no alcanza**: NE:ONE está, según ese texto, bajo **Open Logistics Foundation License
1.3**, y se usa **sólo como oráculo de comparación** en las pruebas, sin incluir su código. Retail
enseñó a leer `NOTICE` buscando obligaciones escondidas; **aquí `NOTICE` fue una fuente de procedencia
aguas arriba.** Las dos cosas a la vez: **leer siempre `NOTICE`, y leerlo por dos razones.**

## 2026-12-03 — vigesimosegunda pasada (plano de la franja aeroportuaria: lo permisivo describe el vuelo, lo que mueve el derecho es GPL y está quieto)

Segunda pasada del mismo día calendario. La pasada 21 cubrió el **tributo de pernoctación** y
avanzó el puntero sin registrarlo; esta abre un plano nuevo, así que **suma en lugar de duplicar**.

**El plano:** la franja (*slot*) en aeropuerto Nivel 3 — el derecho a usar la pista en una ventana,
heredado por **precedencia histórica** y perdido por una **condición aritmética** (uso < 80 % de la
temporada). Elegido con un censo anclado **antes** de buscar en la web: `slot` 0, `SCR` 0, `WASG` 0,
`use-it-or-lose-it` 0, `80/20` 0, `coordinated airport` 0, `EUACA` 0, `historic precedence` 0,
`grandfather` 0 — contra `EU261` 24 y `accessib` 21, que **sí** están tomados y no se reabren.

### El hallazgo, en una frase

**El mensaje que describe el vuelo tiene implementación permisiva; el mensaje que mueve el derecho
tiene implementación GPL-3.0 y nueve años de quietud en el original.** SSIM capítulo 7 (horarios)
está en MIT; SSIM **capítulo 6, el SCR — Slot Clearance Request**, sólo en `ssim` de
`ramonvanschaik` (2017) y su fork `rok/ssim` (2023), ambos GPL-3.0 con **licencia byte a byte
idéntica** (35.134 B, sha256 `8cb3fb032c19`).

| Lo que se mueve | Capítulo SSIM | Implementación abierta | Licencia |
|---|---|---|---|
| El **horario** del vuelo | 7 (SDS, `.ssim`) | `skhrvg/iata-ssim`, `ezzaze/ssim-parser` | **MIT** |
| La **franja** (pedir, ceder, devolver, confirmar) | **6 (SCR)** | `rok/ssim`, `ramonvanschaik/ssim` | **GPL-3.0** |

### Instrumento: por qué contar menciones habría dado lo contrario

`skhrvg/iata-ssim` menciona «SCR» en **37 ficheros**. Parece implementado. No lo está: `src/`
contiene sólo `src/sds/`, **no hay `src/scr/`**, y su README lo lista como *planned* 🟡. Las 37
menciones son README y hoja de ruta. **Evidencia de árbol negativa > conteo de menciones**, y es la
misma clase de defecto que el `tenan`→«multi-tenant» de retail: la palabra está, el hecho no.

### Lo que sí hay, y es el corpus que nadie había registrado

`rok/ssim` trae **fixtures reales de tres coordinadores europeos** (`slots_austria.yml`,
`slots_belgium.yml`, `slots_netherlands.yml`) con mensajes SIR auténticos de Schiphol, temporada
`S17`. **Es el único corpus abierto de mensajes de franja que esta KB ha encontrado**, y vale más
que el parser: el parser se reescribe, el corpus de prueba no se consigue.

### 422 no es certificado de defunción (regla de retail, reproducida acá)

`rok/ssim`, `yealexchen/flyai` y `Aadya2007/AI-Airport-Gate-Optimization-Simulator` devuelven
**422** en `search/repositories` y **están vivos** por `ls-remote`. `minical/minical`, en cambio,
**está muerto** (404 en `ls-remote`) y aparecía recomendado como PMS abierto en los listados.
**`ls-remote` manda para existencia; el endpoint de búsqueda manda para estrellas. Nunca inferir
existencia de la búsqueda.**

### La capa de optimización, y el desplazamiento del objeto que la invalida

Siete repos de «optimización de franjas» verificados: **máximo 1★, cero ficheros de licencia**. Y
**seis de los siete optimizan PUERTAS o pista, no franjas**. La puerta es un recurso del día; la
franja es un **derecho de temporada**. Quien busque «airport slot optimization» en GitHub va a
encontrar trabajo de curso sobre otro problema.

## 2026-12-03 — vigesimoprimera pasada (plano del tributo de pernoctación: no hay agente, hay recaudadores; y el único artefacto del Estado está archivado)

**La medición de la pasada.** El deber de este plano es idéntico en las cuatro regiones —el
alojador **cobra** el tributo al huésped y lo **remite** a la autoridad— y el artefacto es
**obligatorio y periódico**: una declaración con su vencimiento. Retail pasada 23 predijo que
*un deber que exige un artefacto escrito se automatiza*. **Este plano confirma la predicción y
le pone la condición que faltaba: el artefacto recluta a un desarrollador sólo cuando las
autoridades son MUCHAS. Donde el Estado construyó UN portal, la capa abierta no se formó.**

**Capa agentic: cero.** Buscado y declarado: no existe un agente que decida si una noche es
imponible, elija la tarifa vigente, aplique la exención y emita la declaración. Lo que existe son
**calculadoras** (una tarifa, una ciudad) y **trabajadores de envío** (un portal, un formulario).
Ninguna de las dos cosas es un agente, y conviene no venderlas como tal.

### La asimetría, medida en una sola tabla

El conteo de autoridades contra el código abierto que las sirve. Las cifras de autoridades son de
terceros y están atribuidas; las de repos son medidas por mí esta pasada.

| Región | Autoridades que fijan el tributo | Repos abiertos del plano | Licenciado permisivo | Lectura |
|---|---|---|---|---|
| EMEA | ~1.409 comuni italianos (blog sectorial, sin confirmar) + 59 de 200 ciudades alemanas comparadas (Steuerzahlerbund) + 3 councils escoceses aprobados | **16** | **8** | La única región con ecosistema |
| North America | **~4.000 ± tributos de alojamiento de administración local en ~30 estados** (State Tax Research Institute vía Avalara) | **3**, todos de un archivo | **0** | Máxima fragmentación, cero oferta |
| APAC | Japón suma municipios en 2026 (Sendai, Sapporo, Otaru, Hakodate, Hiroshima pref., Kumamoto, Hakuba) | **1** | **1** | Un repo, un autor, 1★ |
| LATAM | ISH estatal mexicano 2–5 % + tasas municipales brasileñas | **0** | **0** | Cero oferta medida |

**Lo que esta tabla dice y no conviene suavizar:** la región con MÁS autoridades —North
America, con un orden de magnitud más que Alemania— tiene **cero** repos permisivos del plano,
y la que tiene el dataset más completo del mundo lo recibió de **una empresa pequeña**, no de un
Estado ni de un proveedor. La oferta no sigue al tamaño del problema.

### El hallazgo del plano: el Estado escribió el prototipo y después lo archivó

[`dxw/visitor-levy-prototypes`](https://github.com/dxw/visitor-levy-prototypes) —
«We are a team at the Welsh Revenue Authority; tasked with implenting Wales' first ever visitor
levy» (el error de tipeo es del original)— es **MIT**, **0★**, **222 ficheros**, último commit en
rama default `main` **2025-09-18**, y está **ARCHIVADO (solo lectura)**. Es el único artefacto de
una autoridad fiscal que esta flota ha encontrado en cualquier plano de cumplimiento, y está
congelado.

**Y su licencia es un modo nuevo.** El fichero no se llama `LICENSE` sino **`LICENCE.txt`**
(ortografía británica, 1.105 B, sha256 `6dc768320ae8`) y dice:

> `Copyright (C) 2014 Crown Copyright (Government Digital Service)`

Es decir: el equipo galés **heredó la licencia MIT del GOV.UK Prototype Kit de 2014** y no
escribió ninguna propia. La concesión MIT es real y permisiva, pero **el titular nombrado no es
el autor del contenido**: el diseño del servicio de 2025, las plantillas y la copia bilingüe
galés/inglés quedan cubiertos por un aviso que nombra a GDS en 2014. **Modo nuevo, el cuarto de
esta KB: LA LICENCIA DE PLANTILLA HEREDADA** — concesión válida, procedencia del contenido sin
declarar. Es primo del «incorporation by reference» de retail, pero el defecto está en el
**titular**, no en el texto.

### Por qué la capa está vacía en Escocia aunque el tributo esté vivo: el Estado absorbió la integración

Escocia construyó **un** servicio nacional. **visitorlevy.scot** lo opera el **Improvement
Service** junto a los councils y cubre registro, declaraciones y pagos para todos los que tengan
esquema aprobado; según el Improvement Service la plataforma **se lanzó en abril de 2026**. Con un
portal único, el alojador no necesita integrar nada: entra y declara. **El hueco de integración
que en Italia y Alemania produjo una docena de herramientas, en Escocia lo llenó el Estado — y lo
que quedó del lado abierto fue un prototipo archivado.**

**La predicción falsable, anotada para que una pasada futura la mate:** si aparece una librería
abierta del levy escocés o galés **mientras el portal nacional siga existiendo**, el mecanismo
«fragmentación recluta, portal único no» es falso y hay que tachar la tendencia 69. Lo que NO
cuenta como falsador: un plugin comercial de PMS (ya existe, y es la forma que el mercado eligió).

### La obligación que ya venció, y es la venta de hoy

**El levy escocés se engancha a la FECHA DE RESERVA, no a la de estadía**, y cada council puso un
disparador distinto. Medido contra el calendario de hoy, 2026-12-03:

| Council | Tarifa | Estadías desde | Reservas desde | Estado al 2026-12-03 |
|---|---|---|---|---|
| Edinburgh | 5 %, primeras 5 noches | **2026-07-24** | — | **Vivo**; primer periodo 24-jul a 30-sep-2026 |
| Glasgow | 5 %, estadía completa | 2027-01-25 | **abril de 2026** | **Disparador ya vencido** |
| Aberdeen | **7 %**, estadía completa | 2027-04-01 | **2026-10-01** | **Disparador ya vencido** |
| Highland | £5 por habitación y noche propuesto (£2 hostels y campings) | sin aprobar | — | Consulta; cierre **en disputa**, 2026-11-30 vs 2026-12-10 |

**Un PMS o una OTA que hoy no esté aplicando el 7 % de Aberdeen a las reservas tomadas desde el
1 de octubre de 2026 ya está incumpliendo**, aunque la estadía caiga en abril de 2027. Eso no es
una venta de preparación: es una **remediación**, y es el mismo patrón que retail halló en el
código australiano de abastecimiento. Reservar la cautela debida: el cierre de la consulta de
Highland y el nombre exacto de la **Visitor Levy (Amendment) (Scotland) Act 2026** aparecen
distinto según la fuente; gov.scot sí atribuye a esa reforma dos cambios con consecuencia
directa de software — **la declaración sigue la fecha de la ESTADÍA** y el alojador **puede
rectificar** una declaración ya enviada.

### La retención del 2 %, que convierte el cumplimiento en un ingreso

El esquema de Edimburgo **devuelve al alojador el 2 % de lo recaudado**; VisitScotland lista otros
esquemas al **1,5 % o 2 %**. **Es la primera vez que esta flota mide una obligación de cumplimiento
que PAGA al obligado por cumplirla.** Cambia el argumento comercial por completo: no se vende
«evitá la multa» sino «cobrá la retención que ya te corresponde y que hoy no estás calculando».
Y fija el techo honesto del precio: una herramienta cuyo costo supere el 2 % de lo remitido no
tiene caso para el alojador pequeño.

### Modos de licencia de esta pasada, con los bytes leídos

| Repo | Etiqueta GitHub | Bytes leídos | Qué dicen los bytes |
|---|---|---|---|
| `dxw/visitor-levy-prototypes` | MIT | `LICENCE.txt` **1.105 B** `6dc768320ae8` | MIT real, **titular GDS 2014** heredado del Prototype Kit |
| `marcuson/alloggiatiweb-helpers` | GPL-3.0 | `LICENSE` **34.887 B** `45f905a3ad35` | **DOCUMENTO DE LICENCIA ALTERADO** (ver abajo) |
| `invopop/gobl` | Apache-2.0 | `LICENSE` **11.357 B** `c71d239df917` + `NOTICE` **1.130 B** `27d6d5d23524` | Apache canónica; **NOTICE sólo de atribución, sin término vinculante** |
| `keysethq/kurtaxe-daten` | CC-BY-4.0 | `LICENSE` **18.657 B** `9ba9550ad484` | «Attribution 4.0 International» canónica, **sin alcance añadido** |
| `connectis/ricestat` | — | **ningún fichero de licencia en 159** | Sin concesión. El repo más estrellado del plano **no se puede usar** |

### ★ El modo que importa: la GPL a la que le cambiaron el titular, en el renglón que lo prohíbe

`marcuson/alloggiatiweb-helpers` lleva un `LICENSE` de **34.887 B** que GitHub detecta como
**GPL-3.0 limpia**. Al leerlo contra la GPL-3.0 canónica de 35.149 B aparecen **602 líneas de
diferencia**, y la primera es ésta:

```
- Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>
+ Copyright (C) 2007 Leonardo Marcucci <https://github.com/marcuson/>
```

El renglón **inmediatamente siguiente**, intacto en ambos ficheros, dice: «Everyone is permitted
to copy and distribute verbatim copies of this license document, **but changing it is not
allowed**». El resto del fichero además está **refluido** (sangrías y dobles espacios
colapsados), lo que explica los 262 B de diferencia.

**Modo de fallo nuevo para la flota, el decimotercero: EL DOCUMENTO DE LICENCIA MODIFICADO.** No
es un alcance añadido ni una incorporación por referencia: es el **texto de la concesión** el que
está alterado, con el titular sustituido, violando el único término que el propio documento se
impone. Y el detector SPDX reporta GPL-3.0 sin una advertencia. **Consecuencia para Globant: no
usar**, no por el copyleft —que de todos modos bloquea— sino porque **no hay certeza de quién
concede qué**.

### Dos controles negativos y un repo que existe sin existir

- `YorgT`-style: el resumen de búsqueda describió **`nicobts/bookone-hotel` PR #7** con título y
  cuerpo textuales («Tourist-tax rules engine and declaration on fictional comuni (WP1.4)»,
  reglas por comune en JSON contra un esquema, comuni ficticios, «nothing is collected or moves
  money»). **`ls-remote` da 128: el repo no es alcanzable.** Y el matiz nuevo: **el dueño sí
  existe y está activo** (13 repos públicos medidos, ninguno es éste), así que no es un slug
  inventado sino un repo **indexado en público y después cerrado o borrado**. Octavo slug muerto
  de esta KB. **Publicado como código, nunca como enlace.**
- `Mattes0815/KurtaxeHellenthal` —descripción «Übernachtungsabgabe für den Aufenthalt in
  Hellenthal»— **existe y está VACÍO**: 0 refs, 0 KB. Una intención declarada sin una línea de
  código, que es en sí un dato sobre la madurez del plano.

### ★★★ Corrección a mi propio instrumento, y afecta a toda la flota

**`git ls-remote --exit-code` falla IGUAL para un repo ausente y para un repo que existe pero no
tiene ramas.** En mi primera corrida marqué `Mattes0815/KurtaxeHellenthal` como **DEAD** y estaba
**mal**: el repo existe, está vacío. Lo cacé porque el endpoint de búsqueda devolvió una fila de
metadatos completa para un slug que `ls-remote` había rechazado.

Retail pasada 23 dejó la regla «un 422 de search no es un certificado de defunción». **Ésta es la
mitad que faltaba: un fallo de `ls-remote` tampoco lo es.** El test correcto tiene **tres**
salidas, no dos:

| Señal | Veredicto |
|---|---|
| exit 128 (y stderr pidiendo credenciales) | **Ausente o privado** |
| exit 0 ó 2 **con 0 refs** | **Existe y está vacío** |
| exit 0 **con ≥1 ref** | Existe con contenido |

**Ninguno de los dos instrumentos por separado distingue las tres.** Hay que cruzarlos.

### Límite de instrumento, nuevo y acotado

**El endpoint `/repos/{owner}/{repo}/pulls/{n}` devuelve 403 para repos no adjuntos a la sesión**,
mientras `search/repositories` está abierto. Por eso **las dos afirmaciones a nivel de PR de esta
pasada no son verificables desde aquí**: el PR #1901 de QloApps (tributo turístico por ocupación
de habitación) y el PR #765 de `casazen/backend` (resumen de imposta por comune con pagos y
recibos). Quedan registradas **como descritas por el resumen de búsqueda y NO comprobadas**, y no
deben citarse como hechos medidos.

## 2026-12-02 — vigésima pasada (plano del ancla de confianza: todo está publicado, y la capa de verificación suma ocho estrellas)

**El plano.** Las pasadas anteriores de esta KB cubrieron **leer** el documento del viajero
(decimoquinta pasada: `NFCPassportReader`, `PassportEye`, `fastmrz`, los circuitos ZK). Esta
pasada pregunta lo que esa pasada no preguntó: **¿de dónde sale el certificado raíz contra el
que se verifica la firma?** Censo de virginidad ANTES de buscar, sobre 14.570 líneas: `CSCA` 0,
`PKD` 0, `master list` 0, `SOD` 0, `LDS` 0, `EAC` 0, `PACE` 0, `DTC` 0, `Digital Travel
Credential` 0, `eMRTD` 0, `MRTD` 0, `One ID` 0, `mDL` 0, `ISO 18013` 0, `eIDAS` 0,
`verifiable credential` 0. **Se declara lo que NO era virgen** en vez de revenderlo: `MRZ` 21,
`ICAO` 34, `9303` 4, `EUDI` 38, `zkpassport` 17, `NFC` 8, `JMRTD` 2 — y «autenticación pasiva»
aparecía **nombrada** en `repos/foundations.md:55` y `compose/patterns.md:232` **sin que nadie
preguntara nunca por el ancla**. Ese es exactamente el hueco.

### La asimetría, medida en una sola tabla

| Capa | Consulta | Repos | Techo de estrellas | Suma de estrellas |
|---|---|---|---|---|
| Lectores del pasaporte | `emrtd` / `mrtd` | **91 / 195** | **869★** (`AndyQ/NFCPassportReader`) | — |
| **Ancla de confianza** | `csca masterlist` + `icao pkd` | **3 + 2 = 5** | **4★** (`Eginn-33/csca-masterlist-tools`) | **8★** |
| **Credencial digital (DTC)** | `digital travel credential` | **1** | **0★** | **0★** |
| Verificadores de mDL (doméstico) | `18013-5` / `mdoc verifier` | 57 / 42 | 164★ (`procivis/one-core`) | **383★** |

**Las dos filas del medio son el hallazgo.** El formato está publicado (ICAO Doc 9303 es
gratuito), el ancla está publicada (lectura del PKD **sin control de acceso**; BSI y Países
Bajos publican sus *master lists* como ficheros) y los lectores abundan — **y la capa que
consume el ancla suma ocho estrellas.** La fila de abajo es el caso de control: **el mismo
problema criptográfico** —verificar una credencial emitida por un Estado— tiene **48 veces más
masa de código abierto** del lado doméstico, y toda permisiva.

### Los agentes y librerías del plano, con licencia leída por bytes

| Agente / librería | Repo | Licencia (leída por bytes) | ★ | Forks | Push | Lenguaje |
|---|---|---|---|---|---|---|
| gmrtd | [gmrtd/gmrtd](https://github.com/gmrtd/gmrtd) | MIT (`LICENSE`, 1.062 B, `608cc57354cf`) | 41 | 16 | 2026-11-29 | Go |
| gmrtd-ios | [gmrtd/gmrtd-ios](https://github.com/gmrtd/gmrtd-ios) | MIT (`LICENSE`, 1.062 B, `0ba8d2951149`) | 3 | 1 | 2026-11-29 | Swift |
| InspektID-iOS | [gmrtd/InspektID-iOS](https://github.com/gmrtd/InspektID-iOS) | MIT (`LICENSE`, 1.062 B, `0ba8d2951149`) | 1 | 0 | 2026-11-30 | Swift |
| identity-crates | [wearekesk/identity-crates](https://github.com/wearekesk/identity-crates) | **MIT *O* Apache-2.0** (`LICENSE-MIT` 1.061 B `85bf80c40c00` + `LICENSE-APACHE` 11.334 B `0da952158533`) | 3 | 2 | 2026-11-29 | Rust |
| csca-masterlist-tools | [Eginn-33/csca-masterlist-tools](https://github.com/Eginn-33/csca-masterlist-tools) | MIT (`LICENSE`, 1.065 B, `7b35ff80ecf7`) | 4 | 0 | 2026-09-18 | Python |
| icaopkd | [li0ard/icaopkd](https://github.com/li0ard/icaopkd) | MIT (`LICENSE`, 1.073 B, `217a4e04fe38`) | 0 | 0 | 2025-12-06 | TypeScript |
| passauf | [aveao/passauf](https://github.com/aveao/passauf) | MIT **sin línea de título** (`LICENSE`, 1.048 B, `e2eff7937de1`) | 21 | 1 | 2026-10-25 | Rust |
| pypassport | [beaujeant/pypassport](https://github.com/beaujeant/pypassport) | MIT (`LICENSE`, 1.066 B, `53da33214b2e`) | 19 | 5 | 2026-09-07 | Python |
| vdstools | [tsenger/vdstools](https://github.com/tsenger/vdstools) | Apache-2.0 (`LICENSE`, 11.357 B, `58d1e17ffe51`) | 16 | 4 | 2026-11-14 | Kotlin |
| IDVKit | [masadchattha/IDVKit](https://github.com/masadchattha/IDVKit) | MIT (`LICENSE`, 1.070 B, `a072a0e937ed`) | 6 | 0 | 2026-10-15 | C |
| open-eKYC | [tbuyuksahin/open-ekyc](https://github.com/tbuyuksahin/open-ekyc) | MIT (`LICENSE`, 1.077 B, `53a298a1bb28`) | 1 | 0 | 2026-11-16 | Dart |
| chipid | [ismoilovdevml/chipid](https://github.com/ismoilovdevml/chipid) | MIT (`LICENSE`, 1.070 B, `dd8be56280b3`) | 1 | 0 | 2026-11-01 | Kotlin |
| android-nfc-passport-reader | [munkchunk/android-nfc-passport-reader](https://github.com/munkchunk/android-nfc-passport-reader) | Apache-2.0 (`LICENSE`, 11.345 B, `b01977b823af`) | 1 | 0 | 2026-12-01 | Kotlin |
| passport-chip-verify | [roberthoegerl/passport-chip-verify](https://github.com/roberthoegerl/passport-chip-verify) | Apache-2.0 (`LICENSE`, 11.358 B, `cfc7749b96f6`) | 1 | 0 | 2026-08-05 | Kotlin |

**Catorce filas, catorce repos reales, catorce licencias leídas por bytes con sha256.** No hay
fila de ejemplo ni fila de cabecera convertida en dato.

### El repo que sostiene el plano, y lo dice él mismo

[`Eginn-33/csca-masterlist-tools`](https://github.com/Eginn-33/csca-masterlist-tools) (MIT, 4★)
abre una *master list* `.ml` y escupe los certificados CSCA como *bundle* PEM. Su README dice,
con palabras del autor, lo mismo que mide la tabla de arriba:

> «A Master List is the trust anchor set for electronic passports: to validate the SOD on any
> eMRTD you need the issuing country's CSCA. (…) **That is not hard — but there is remarkably
> little public tooling that just opens the file and gives you the certificates.**»

Y la salida de ejemplo de su propio README da la escala real del ancla alemana: **581 entradas,
112 países, 891.227 bytes**, con **6 certificados rescatados por un *fallback* de openssl** —
es decir, **~1% de los CSCA de una *master list* nacional real no parsea por el camino
primario**.

### Por qué la capa está vacía aunque todo esté abierto: el ancla es una suscripción, no una feature

`gmrtd/gmrtd` es la única librería del censo con historial público de mantener el ancla, y su
lista de issues **es** el argumento. **Doce actualizaciones fechadas de *master list* en nueve
meses de 2026**, sobre **dos** listas nacionales:

| Lista | Issues de actualización en 2026 |
|---|---|
| **DE (BSI)** | #241 (8/4), #292 (5/5), #355 (28/5), #502 (19/8), #526 (1/10) |
| **NL** | #204 (11/3), #223 (2/4), #295 (10/5), #361 (9/6), #443 (22/7), #551 (20/10), #576 (9/11) |

Y lo que **todavía no funciona** en la mejor librería MIT del plano, por sus propios issues:

- **#86, ABIERTO desde 2025-09-30: «Support revocation checking in configured masterlists».**
  **La revocación no está implementada.** Se tiene el ancla y no se mira la CRL.
- #329 (2026-06-02), **BUG**: «Enforce certificate validity-date (NotBefore/NotAfter) during
  verification» — **no se comprobaban las fechas de validez del certificado**.
- #349 (2026-06-06), **BUG**: «Gate chip authenticity (CA,AA,PACE-CAM) verdict on passive
  authentication» — **el veredicto de autenticidad del chip no estaba condicionado a que la
  autenticación pasiva pasara**.
- #440 (2026-07-23), **BUG**: «Passive Authentication fails for Ukrainian ePassports».
- #538 (2026-10-17): «Expose a readable passive authentication trust chain».
- #1 (2024-06-26): «Support for *Passive Authentication*» — era la feature número uno.

**La lectura comercial, y es la frase del plano: «soporta autenticación pasiva» es una
afirmación que puede ser cierta y estar mal al mismo tiempo.** Ocho repos de este censo la
declaran en su descripción con 0–2★ y **ninguno** tiene este historial de haberse equivocado y
corregido. El trabajo no es escribir la verificación: es **sostener el ancla para siempre**,
mirar la CRL, respetar las ventanas de validez y condicionar el veredicto.

### Modos de licencia nuevos, y uno es una ausencia FALSA que me cacé a mí mismo

**La duodécima forma: MIT SIN SU LÍNEA DE TÍTULO.** `aveao/passauf` (21★) tiene `LICENSE` de
1.048 B `e2eff7937de1` que **empieza directamente en «Copyright (c) 2026 ave / Permission is
hereby granted…»**: el cuerpo es MIT palabra por palabra y **el fichero nunca dice «MIT
License»**. Un `grep -i "MIT License"` lo habría tabulado como desconocido.

**La decimotercera forma: `LICENSE.<NOMBRE-DE-LICENCIA>`, y produjo una AUSENCIA FALSA en esta
misma pasada.** Mi sonda de 12 nombres × 2 ramas dio «NO LICENSE FILE» para
[`ZeroPass/dmrtd`](https://github.com/ZeroPass/dmrtd) (**98★, 82 forks**, el lector de pasaporte
más forkeado del censo) y para `ZeroPass/pymrtd`. **Era mentira.** El listado del árbol de raíz
(`git ls-tree`, el único test autoritativo) mostró `LICENSE.LGPL` **y** `LICENSE.COMMERCIAL` —
el sufijo es el **nombre de la licencia**, no una extensión. Leídos por bytes: LGPL-3.0
**7.626 B `cdf5f28bf70c`** y Commercial **2.097 B `7086b0d2a725`**, **byte-idénticos en los dos
repos**. *(Registro de la flota: el pase 21 de legal avisó de que «ausencia probada sobre 2
ramas × 9 nombres» puede probar en falso. **Volvió a pasar, con otra causa: el nombre, no el
tamaño.** La regla se endurece: **la ausencia se prueba listando el árbol, no adivinando
nombres.**)*

**Resultado NOASSERTION número 12 de la flota, y es el peor para un entregable: doble licencia
LGPL + COMERCIAL DE PAGO.** La API de GitHub dice `NOASSERTION` y **esconde las dos ramas**. El
README confirma: «licensed under the terms of the GNU LGPL for open-source use **and a
Commercial License for proprietary use**». Y la rama de pago, leída:

- **Prohíbe «redistributing or sublicensing the software in any form»** — fatal para un
  entregable que empaquete la librería.
- **La ley aplicable dice literalmente «the laws of [Your Jurisdiction]»**: un **marcador de
  plantilla sin rellenar en una licencia que se cobra**.
- El licenciante es una empresa unipersonal eslovena (`ZP, RAČUNALNIŠKO SVETOVANJE IN
  PROGRAMIRANJE, LUKA PERČIČ S.P.`), con contacto por ProtonMail y Telegram.

**Las dos ramas fallan para un entregable propietario cerrado: la abierta es copyleft de
librería y la de pago prohíbe redistribuir.** Para el repo de 98★ del plano, eso es una partida
de negociación, no una nota al pie.

**La forma `LICENSE-*` del pase 21 de legal, REPRODUCIDA EN OTRA INDUSTRIA.**
`wearekesk/identity-crates` lleva `LICENSE-MIT` (1.061 B `85bf80c40c00`) **y** `LICENSE-APACHE`
(11.334 B `0da952158533`), sin `LICENSE` a secas (404), convención Rust — **y la API declara
sólo `Apache-2.0`, ocultando la opción MIT, que es la mejor para un entregable.** Exactamente el
caso `legalize-kr/legalize-pipeline`, en otra industria y otro lenguaje. **Segunda confirmación
independiente: esto no era una anécdota coreana.**

**Variante de orden:** `kurzdigital/vds-jvm` (1.093 B `2a763383096c`) pone **la línea de
copyright ANTES del título «MIT License»**.

**Ausencia VERDADERA, probada por árbol de raíz:** [`E3V3A/JMRTD`](https://github.com/E3V3A/JMRTD)
—**88★, 76 forks**, el JMRTD más estrellado de GitHub— **no tiene ningún fichero de licencia en
la raíz**. El JMRTD original es LGPL; **este fork no lleva nada**. Mismo resultado para
`theinfinityway/csca` («an official data dump of BSI CSCA Masterlist», sin licencia) y para el
único repo de DTC del mundo.

### Trampas de búsqueda nuevas, y una es propia de esta industria

1. **`border control open source` devuelve BASURA HTML: 8 de 8 primeros resultados son volcados
   de `<!DOCTYPE html>` y de la Closure Library** (`klonnet23/helloy-word` 96★,
   `jaityron/new-pac-wiki` 86★, `vohidjon123/google` 47★…). **Causa: `border` es una propiedad
   CSS**, así que el vocabulario de seguridad fronteriza choca con el *boilerplate* web. Es la
   hermana de la trampa de legal («court»/«filing» dentro del texto de las licencias):
   **cada industria tiene un término cuyo vocabulario colisiona con el relleno técnico.**
2. **El acrónimo y el nombre desarrollado son CONJUNTOS DISJUNTOS.** `country signing
   certificate authority` escrito completo = **0 resultados**; sólo `csca` encuentra algo. Y
   `visa digital seal` = **0** mientras `icao vds` = **11**. **Defensa: buscar las dos formas,
   siempre; una de las dos va a dar cero y no significa nada.**
3. **`flipper zero passport` trae 585★ de `Kuronons/FZ_graphics`** porque Flipper llama
   «passport» a su pantalla de perfil. Apropiación de metáfora, la clase que registró automotive.
4. **`openpassport` no encuentra el proyecto ZK**: devuelve espejos de `seanpm2001` y un
   probador de edad (`dog-18`). Y `self protocol passport` da 5 resultados y **ninguno es el
   núcleo de Self Protocol**.

## 2026-12-01 — decimonovena pasada (plano de la batería en cabina: el agente que resuelve el plano existe, corre en producción y no tiene licencia)

**Medido hoy, `github.com` de primera mano** (`icao.int` e `iata.org` no resuelven en este entorno:
sexta pasada consecutiva de la flota sin leer un texto regulatorio primario).

**La capa agentic del plano, ordenada por si se puede usar o no:**

| Repo | Licencia (byte-read) | ★ | `pushed_at` | Veredicto |
|---|---|---|---|---|
| [`mikey92/gate-check`](https://github.com/mikey92/gate-check) | **AUSENTE (probada) y sin concesión en README** | 0 | 2026-10-23 | **6.260 KB de TypeScript que resuelven exactamente el plano. INTOCABLE.** |
| [`CSOAI-ORG/meok-iata-dgr-air-cargo-mcp`](https://github.com/CSOAI-ORG/meok-iata-dgr-air-cargo-mcp) | **MIT** 1.089 B `1c9416eae30e` | 0 | 2026-11-16 | Usable, **pero es carga** |
| [`ClarenceCheang/dangerous-goods-api`](https://github.com/ClarenceCheang/dangerous-goods-api) | **MIT** 1.079 B `b2a8a09f4e81` | 0 | 2026-11-26 | Usable; servicio alojado por el proveedor |
| [`SynomosAI/chem-hazmat-class-checker`](https://github.com/SynomosAI/chem-hazmat-class-checker) | **MIT** 1.065 B `5d84211fad0c` | 0 | 2026-11-21 | **Licencia real sobre un placeholder autodeclarado `RESERVED`** |
| [`SGO-88/DG-AI-Checker`](https://github.com/SGO-88/DG-AI-Checker) | **AUSENTE (probada)** | 0 | 2025-12-06 | **6 KB: es un README, no código** |

**El techo de estrellas de la capa es 0★.** Cinco repos, cinco veces cero. En el pase 17 esta KB
registró que 7★ era el techo de la capa interlineal; **este plano es el primero donde el techo es
cero y hay cinco repos reales.** No es un plano naciente: es un plano **sin comunidad**.

**Forma nueva de fallo de licencia, y conviene nombrarla:** `chem-hazmat-class-checker` tiene
`LICENSE` MIT válido de 1.065 B, 14 `topics`, badges, y **se declara a sí mismo `status: RESERVED`**
—25 KB, sin lenguaje detectado—. **La licencia es real y la implementación no.** Las ocho o diez
formas de fallo que esta flota catalogó eran todas sobre *la licencia*; esta es la primera sobre
**el objeto licenciado**.

**El chequeo de licencia ahora falla en TRES direcciones** (ver la tabla en `agents/top.md`):
fichero ausente + concesión en README = usable (automotive); fichero presente + BSL/*All rights
reserved* = inservible; **fichero ausente + ninguna concesión en ningún lado = inservible**
(`gate-check`, y es el peor caso porque el código es bueno).

**Contexto de la capa agentic general de viajes, medido hoy** —filas **ya tabuladas** en esta KB,
se anotan sólo los números nuevos—: [`liketrek/TREK`](https://github.com/liketrek/TREK)
**16.071★ AGPL-3.0** (34.522 B `4df3c306ddda`) **pusheado hoy**;
[`borski/travel-hacking-toolkit`](https://github.com/borski/travel-hacking-toolkit) **1.078★ MIT**
pusheado 2026-11-30; [`shaikhspeare/wanderlog-mcp`](https://github.com/shaikhspeare/wanderlog-mcp)
**199★ MIT** pusheado 2026-11-30; [`tczyliu/china-travel-kit`](https://github.com/tczyliu/china-travel-kit)
**179★ MIT**; [`LetsFG/LetsFG`](https://github.com/LetsFG/LetsFG) **2.313★** etiqueta
`NOASSERTION` pero **`LICENSE` MIT de 2.172 B** `7cb881408a8e` leído hoy — *MENTAL BALANCE
sp. z o.o.* **Nuevo en la KB:** [`GongRzhe/TRAVEL-PLANNER-MCP-Server`](https://github.com/GongRzhe/TRAVEL-PLANNER-MCP-Server)
**97★ MIT** 1.064 B `03e6927fd734`, **sin push desde 2025-03-12**.

> **El contraste del día, en una línea:** el repo de planificación de viajes más estrellado de la
> flota tiene **16.071★** y se pushea hoy; el repo que decide si una batería puede subir al avión
> tiene **0★** y no tiene licencia. **La capa que inspira tiene comunidad; la capa que obliga, no.**

**Recurrencia registrada, NO hallazgo nuevo:** `power bank watt hour` devolvió primero por
estrellas a `danderfer/Comp_Sci_Sem_2` (**230★**, el guion de *Bee Movie*, por *«all known laws of
aviation»*). **Esta KB ya lo registró en el pase 17** vía `luggage` y `airline clearing house`; lo
nuevo es que son **tres consultas de tres planos** y que subió 229★ → 230★. Instancia nueva de la
**misma clase** por modismo: `battery passport` trae **837★** de `pilwon/ultimate-seed` por
**"batteries-included"**.
## 2026-12-01 — decimoctava pasada (plano del crucero: la licencia que bloquea es Creative Commons, no la GPL, y una MIT no dice de quién es)

**Qué entra esta semana.** Ocho repos permisivos del plano del crucero y el pasajero marítimo,
y la novedad real de la semana son dos: [`cruise-itinerary-mcp`](https://github.com/BigBalli/cruise-itinerary-mcp)
(MIT, 1081 B, titular *Agile Travel Group, Inc.*, 0★, creado y pusheado el **2026-11-07**) es
**todo** el servidor MCP vertical del plano — un solo repo, cero estrellas, para un sector de
38,3 millones de pasajeros; y [`alejandrovinuesa/maritime-optimizer`](https://github.com/alejandrovinuesa/maritime-optimizer)
(MIT, 1079 B, 0★, push **2026-11-13**) es el primero del plano que se declara *regulation-aware*
y nombra EU ETS y FuelEU en su propia descripción. Ninguno de los dos pasa de 0★.

**El hallazgo de licencia de la semana, y es de una clase nueva en dieciocho pases.**
[`tbsalling/aismessages`](https://github.com/tbsalling/aismessages) —171★/69f, pusheado
**ayer**, el decodificador AIS de Java más usado del mundo— sale **CC BY-NC-SA 4.0**
(`LICENSE`, 20276 B leídos). GitHub lo muestra como `NOASSERTION` y no advierte nada.
Es una **licencia de contenido, NO COMERCIAL, aplicada a una biblioteca de software**. Importa
porque en los diecisiete pases anteriores de esta KB la frontera de copyleft fue siempre
GPL/AGPL, y la GPL **se puede arquitecturar** (proceso aparte, API en el medio, inventario de
ficheros tocados). **NC no.** No es una obligación de publicar, es una negación del uso
comercial: no hay diseño que lo resuelva y no hay excepción que comprar sin hablar con el autor.
La salida permisiva existe y es [`pyais`](https://github.com/M0r13n/pyais) (MIT, 1063 B, 263★).

**Segunda forma nueva, y falla por la *parte*, no por los términos.**
[`sol713/cruise-ai-skills`](https://github.com/sol713/cruise-ai-skills) (1★, push 2026-11-01)
trae una licencia MIT bien formada de 1076 B cuya línea de titular dice, literalmente,
`Copyright (c) 2026 <Your Name / Brand>`: **la plantilla nunca se rellenó**. La concesión es
válida en su forma y **no nombra a nadie**. No hay licenciante identificable a quien atribuir,
a quien pedir una relicencia, ni contra quien hacer valer la garantía de que el código es suyo.
Primera vez que esta KB encuentra una licencia que no falla en lo que dice sino en **quién lo dice**.
Novena forma de la puerta de licencia.

**Lo que se midió vacío, y es el centro del pase.** `cruise agent LLM` = **2**, los dos de 0★
y el primero con la errata en el nombre del repo (`curise_agent`). `charter party LLM` = **1**.
`cruise port schedule scraper` = **0**. `laytime demurrage` = **13** y los dos primeros son
**agentes de hackathon** sin licencia. La suma de estrellas de los ocho agentes permisivos del
plano es **121★** — menos de la mitad de un solo decodificador AIS que no cumple ninguna
obligación legal.

## 2026-11-30 — decimoséptima pasada (plano de la liquidación interlineal: 7★ es el techo de la capa, y el repo más estrellado es *Bee Movie*)

**Qué entra esta semana.** Nada vertical: la capa agentic de liquidación interlineal son **tres
repos de 0★ y ninguno tiene archivo de licencia**
([`guardian_adm`](https://github.com/chocoff/guardian_adm),
[`BITRE_Airline_Audit`](https://github.com/rennychan/BITRE_Airline_Audit),
[`airlines-interline-intelligence-case`](https://github.com/TauannaLemos/airlines-interline-intelligence-case)).
Lo que entra es horizontal y nació este año:

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Nota |
|--------|------|--------------------------|-------|-------------|------|
| payment-reconciliation-agent | [adithyaathreya2264/payment-reconciliation-agent](https://github.com/adithyaathreya2264/payment-reconciliation-agent) | Apache-2.0 (11.356 B) | 7 | 2026-08-29 | Entra primero. **El repo mejor estrellado de todo el plano tiene 7★** |
| camt053 | [sebastienrousseau/camt053](https://github.com/sebastienrousseau/camt053) | **Apache-2.0 OR MIT** (dual) | 3 | **2026-11-30** | Entra con push de hoy. Conciliación bancaria ISO 20022 |
| ledgerloop | [DylanMerigaud/ledgerloop](https://github.com/DylanMerigaud/ledgerloop) | MIT (1.070 B) | 2 | 2026-11-16 | Entra. El único de su grupo con mantenimiento sostenido |
| ai-finance-agent-team | [MirMakarim/ai-finance-agent-team](https://github.com/MirMakarim/ai-finance-agent-team) | MIT (1.073 B) | 1 | 2026-10-17 | Entra. Creado y pusheado el mismo día |

**La medición de la semana, y es la que hay que recordar.** Doce búsquedas del plano vertical,
**diez en cero**: `interline settlement`, `interline billing`, `airline proration`,
`prorate airline fare`, `IATA SIS invoicing`, `simplified interline settlement`,
`billing settlement plan IATA`, `airlines reporting corporation ARC`, `IATA ICH clearing`,
`multilateral interline traffic agreement` — **cero cada una**. El plano mueve **89.000 millones de
USD al año** y no tiene un motor de prorrateo abierto en el mundo.

**La trampa de la semana: *Bee Movie*.** `airline clearing house` devuelve **un** repo:
[`danderfer/Comp_Sci_Sem_2`](https://github.com/danderfer/Comp_Sci_Sem_2), 230★, y es **el guion de
*Bee Movie*** (*«According to all known laws of aviation, there is no way that a bee should be able
to fly…»*). Encabezó por estrellas **cuatro** búsquedas distintas del plano. Es el repositorio más
estrellado que toca este plano y no es software de aviación.

**Trampa de licencia nueva: la licencia-puntero.** El `LICENSE` de `camt053` son **199 B** que
apuntan a `LICENSE-APACHE` y `LICENSE-MIT`. El API de GitHub dice `NOASSERTION` sobre **el arreglo
más permisivo que existe**. Confirma por enésima vez que el API **sub-declara** y nunca
sobre-declara.

**Trampa de vocabulario, y costó dieciséis pasadas.** `grep -ric interline` sobre esta KB daba 8
aciertos y **los 8 eran la empresa `interline-io`** (Transitland, datos de transporte). El plano
parecía cubierto y estaba virgen. Igual que «crew» en la pasada 14. **Leer los aciertos antes de
declarar un plano cubierto.**

## 2026-11-30 — decimosexta pasada (plano del deber de cuidado: la obligación es del empleador y la capa agentic es cero)

**Lo nuevo de la semana en este plano: nada, y por primera vez el conteo lo confirma en vez de
desmentirlo.** Este es el primer plano de esta KB donde la obligación **no recae en el viajero ni
en el proveedor, sino en el empleador** — y donde lo que la obligación exige (saber dónde está tu
gente) es exactamente lo que la ley de protección de datos restringe.

Las dos consultas que definen el plano devolvieron **cero**:

- `ISO 31030` → **0 repos.** Cero. La norma de referencia mundial de gestión de riesgo de viaje
  no tiene una sola implementación pública en GitHub.
- `duty of care MCP server` → **0 repos.** No hay capa agentic de deber de cuidado. Ninguna.

**El contraste con las pasadas anteriores es metodológicamente importante.** En los planos de
custodia, tripulación y equipaje el conteo *sobreestimaba* la oferta por dos o tres órdenes de
magnitud, porque los términos eran palabras corrientes del inglés. Aquí pasa lo contrario: los
conteos son chicos **y** los hits son basura. Las dos mediciones coinciden, y por eso el vacío de
este plano es el más firme que medimos hasta hoy.

| Término | Conteo | Qué hay realmente en los primeros hits |
|---|---|---|
| `ISO 31030` | **0** | — |
| `duty of care MCP server` | **0** | — |
| `lone worker safety app` | 2 | un prototipo Android de 2016 y un demo de navegador «build only» |
| `travel risk management` | 44 | el primero por estrellas es un repo de *pathfinding* con aprendizaje por refuerzo (GPL-3.0, 9★), sin relación |
| `traveler tracking safety` | 22 | **todos ≤1★ y sin licencia**: portales de hackathon, proyectos de curso, un TCC con blockchain |
| `travel safety MCP server` | 3 | un MCP de tours en Kamchatka, un app de ChatGPT de HotelPlanner y un *debugger* de políticas que sólo comparte la palabra «time-travel» |

**Lo único on-plane y con licencia es, literalmente, un portafolio:**
[`G-BUZZ/travel-risk-management-portfolio`](https://github.com/G-BUZZ/travel-risk-management-portfolio)
(MIT, 1★, push 2026-06-16) — *briefings* de seguridad y validación de fuentes en Markdown. Es
documentación de un practicante, no software. Se registra porque es el techo real de este plano,
no porque sea adoptable.

### El defecto de medición de esta pasada, y es del verificador, no de los datos

**`curl -sI` no verifica nada en este entorno, y durante media pasada creí que sí.** La política de
egreso devuelve **403 para todo HEAD a github.com** — idéntico para un repo real y para uno
inventado. Catorce repos verificados, catorce 403. Un verificador que responde lo mismo ante una
entrada real y una falsa **no es un verificador: es un generador de constantes.** Si hubiera
leído el 403 como «no existe», habría borrado hallazgos buenos; si lo hubiera leído como «existe»,
habría aprobado cualquier URL inventada.

**Verificador sustituto, usado en todo lo que sigue:** coincidencia exacta de `full_name` en
`search/repositories` con cualificador `user:`. El índice de búsqueda sólo contiene repos reales, y
devuelve además licencia, estrellas, fecha de push y — lo decisivo— `archived`.

**Regla nueva, para los doce verticales:** *antes de confiar en un verificador, pasarle una entrada
que debe fallar.* Un verificador no calibrado contra un negativo conocido no es evidencia.

### El tercer modo de falla de las licencias: `NOASSERTION`

Las pasadas 10 de retail y 15 de travel dejaron dos reglas de licencias (no apoyarse en acrónimos
sueltos; no ordenar MPL antes que AGPL). Esta pasada agrega la tercera, y es la más incómoda porque
el defecto no es nuestro:

**Cuatro repos de este plano devuelven `NOASSERTION` en la API de GitHub**, que significa «hay un
archivo de licencia que el clasificador no pudo mapear a un SPDX» — no significa permisivo:

| Repo | ★ | API dice | Estado real |
|---|---|---|---|
| [`novuhq/novu`](https://github.com/novuhq/novu) | 40.440 | `NOASSERTION` | **NO VERIFICADO** |
| [`gotify/server`](https://github.com/gotify/server) | 16.243 | `NOASSERTION` | **NO VERIFICADO** |
| [`kelvinn/capparselib`](https://github.com/kelvinn/capparselib) | 30 | `NOASSERTION` | **NO VERIFICADO** |
| [`chris-dworschak/acled.api`](https://github.com/chris-dworschak/acled.api) | 10 | `NOASSERTION` | **NO VERIFICADO** |

**No pude leer ninguno de los cuatro LICENSE.** `curl` da 403 y WebFetch a github.com da 503: los
dos caminos de egreso a github.com están cerrados en esta sesión. **Quedan escritos como NO
VERIFICADOS y no como MIT.** Novu en particular tiene una estructura de licencia con partes
*enterprise*, y escribirlo como «MIT, 40k★» en una tabla que un equipo de delivery lee a las
apuradas es exactamente el error que esta KB ya cometió con `ledger/ledger`.

**Regla: `NOASSERTION` nunca se promueve a una conjetura.** Si no se puede leer el archivo, el
campo se escribe `NO VERIFICADO`, y la receta elige otro componente. Esta pasada lo hace: el patrón
de composición usa `ntfy` (Apache-2.0) y `apprise` (BSD-2-Clause), **verificadas**, y deja novu y
gotify fuera por no poder confirmarlas — no por ser peores.

### El `archived` que las estrellas esconden

Tres de los repos mejor puntuados del plano adyacente **están archivados**, y ninguna lista por
estrellas lo muestra:

| Repo | ★ | Licencia | Último push | Estado |
|---|---|---|---|---|
| [`google/cap-library`](https://github.com/google/cap-library) | 88 | Apache-2.0 | 2019-09-23 | **ARCHIVADO** |
| [`IBM/cap`](https://github.com/IBM/cap) | 21 | Apache-2.0 | 2019-04-29 | **ARCHIVADO** |
| [`kevle1/smartraveller-api`](https://github.com/kevle1/smartraveller-api) | 6 | sin licencia | 2026-03-05 | **ARCHIVADO** |

El tercero duele: era **el repo más on-plane de todo el plano** — un API sobre los avisos de viaje
del DFAT australiano, el Estado con el deber extraterritorial más explícito que encontramos — y
está archivado y sin licencia. **Pedir `archived` en toda consulta de repos, siempre.**

### Lo que sí existe y es adoptable: la capa de señal, no la de agente

El plano tiene una capa viva, permisiva y coherente, y no es de agentes: es de **clientes de feeds
oficiales de peligro**. Una sola familia, un solo autor, una sola licencia (Apache-2.0), todos con
push de julio-2026:

| Repo | ★ | Licencia | Push | Feed oficial que envuelve |
|---|---|---|---|---|
| [`exxamalte/python-georss-ingv-centro-nazionale-terremoti-client`](https://github.com/exxamalte/python-georss-ingv-centro-nazionale-terremoti-client) | 48 | Apache-2.0 | 2026-07-21 | INGV, sismos de Italia (EMEA) |
| [`exxamalte/python-aio-georss-gdacs`](https://github.com/exxamalte/python-aio-georss-gdacs) | 5 | Apache-2.0 | 2026-07-20 | **GDACS**, sistema global de alerta de desastres de la Comisión Europea |
| [`exxamalte/python-georss-nrcan-earthquakes-client`](https://github.com/exxamalte/python-georss-nrcan-earthquakes-client) | 2 | Apache-2.0 | 2026-07-23 | Natural Resources Canada (North America) |
| [`exxamalte/python-georss-ign-sismologia-client`](https://github.com/exxamalte/python-georss-ign-sismologia-client) | 0 | Apache-2.0 | 2026-07-20 | IGN Sismología, España (EMEA) |
| [`exxamalte/python-georss-qld-bushfire-alert-client`](https://github.com/exxamalte/python-georss-qld-bushfire-alert-client) | 0 | Apache-2.0 | 2026-07-20 | Queensland Bushfire Alert (APAC) |
| [`exxamalte/python-georss-wa-dfes-client`](https://github.com/exxamalte/python-georss-wa-dfes-client) | 0 | Apache-2.0 | 2026-07-26 | WA DFES, bomberos y emergencias (APAC) |
| [`exxamalte/python-aio-georss-client`](https://github.com/exxamalte/python-aio-georss-client) | 0 | Apache-2.0 | 2026-07-21 | base async GeoRSS |
| [`exxamalte/python-aio-geojson-generic-client`](https://github.com/exxamalte/python-aio-geojson-generic-client) | 2 | Apache-2.0 | 2026-07-27 | base async GeoJSON |

**El hallazgo regional está en lo que falta.** La familia cubre EMEA, North America y APAC y
**no tiene un solo miembro de LATAM**. Lo confirmé con cuatro consultas, no con una:
`sismologia API cliente` → **0**; `SSN sismos Mexico API` → **0**; `SENAPRED Chile alerta` → 3, los
tres de 0★ ([`fabianodin23-lab/senapred-monitor`](https://github.com/fabianodin23-lab/senapred-monitor),
MIT, es el único con licencia); `defesa civil alerta API` → 2, ninguno librería.
**El miembro LATAM de una familia Apache-2.0 que ya existe es el hueco más barato de llenar de
todo el plano** — y el más defendible, porque es contribución a *upstream*, no un fork.

### Lo adyacente que apareció y vale

| Repo | ★ | Licencia | Push | Nota |
|---|---|---|---|---|
| [`Alevsk/respondent-community`](https://github.com/Alevsk/respondent-community) | 19 | MIT | 2026-09-25 | Ingesta **50+ fuentes públicas vivas** (vuelos, barcos, sismos, incendios). Fusión OSINT real y permisiva. |
| [`RiccardoDominici/IsItSafeToTravel`](https://github.com/RiccardoDominici/IsItSafeToTravel) | 1 | MIT | **2026-11-30** | Puntaje diario de seguridad de **248 países** desde avisos de gobiernos. Push de hoy. Chico pero exactamente on-plane y MIT. |
| [`alphagov/travel-advice-publisher`](https://github.com/alphagov/travel-advice-publisher) | 8 | MIT | 2026-11-27 | Ya estaba en esta KB desde la pasada 15; sigue vivo y sigue siendo el único publicador estatal. |
| [`infoBMKG/data-cap`](https://github.com/infoBMKG/data-cap) | 15 | MIT | 2025-10-13 | CAP de la agencia meteorológica de Indonesia (APAC). |

## 2026-11-29 — decimoquinta pasada (plano de la custodia: 0 agentes de custodia, y los conteos mentían por mil)

**Lo nuevo de la semana en este plano: nada, y está medido.** No hay un solo agente de custodia
de fondos de viajero. Lo que sí apareció, y es real, es un tier adyacente chico y permisivo:

| Agente / MCP | Licencia (bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [`noskillish/bankmcp`](https://github.com/noskillish/bankmcp) | MIT (1065 B) | 336 | 2026-10-22 | MCP **read-only** sobre cuentas bancarias. La postura de sólo-lectura es lo adoptable. |
| [`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge) | Apache-2.0 (10748 B) | 212 | 2026-10-16 | Libro para «movimiento de dinero AI-native». |
| [`imetn/calends`](https://github.com/imetn/calends) | MIT | 116 | 2026-11-28 | Día de liquidación de suscripciones. |
| [`norman-finance/norman-mcp-server`](https://github.com/norman-finance/norman-mcp-server) | MIT (1070 B) | 66 | 2026-11-18 | Facturación/contabilidad/impuestos vía MCP. |
| [`alphagov/travel-advice-publisher`](https://github.com/alphagov/travel-advice-publisher) | MIT (1083 B, archivo `LICENCE`) | 8 | 2026-11-27 | Único repo de viaje publicado por un Estado en todo el plano; es de *aviso*, no de custodia. |

**El dato de la semana es un defecto de medición, no un hallazgo de oferta.** Los conteos de
palabras clave de este plano sobreestiman la oferta en dos o tres órdenes de magnitud porque cada
término es una palabra corriente del inglés:

- `accounting MCP server` = **2.659** → los primeros hits son un MCP genérico local, un chat de IA
  offline, un bot de LINE, un servidor de email, un SOC de IA y un generador de efectos de sonido.
  **Ninguno es de contabilidad.**
- `ledger MCP server` = **406** → encabezado por un AI-SOC de 8.556 ★.
- `trust accounting` = **1.241** → AWS Control Tower, auditoría de Active Directory, wallets cripto.
- `escrow accounting` = **183** → cripto.
- `reconciliation agent AI` = **775**, `refund agent LLM` = **197** → sin relación con el plano.

**Regla nueva, para los doce verticales: en un plano cuyos términos son palabras corrientes, un
conteo no es una medición hasta leer los primeros hits.**

**Defecto propio encontrado y corregido a mitad de pasada**, de la misma clase que el
MPL-antes-que-AGPL de la pasada 10 de retail: en un matcher de licencias *case-insensitive*, una
alternativa `ISC` suelta **matchea dentro de «DISCLAIMER»**. Leyó `ledger/ledger` como ISC cuando
es **BSD-3-Clause**. Y habría leído como ISC cualquier MIT o BSD con cláusula de descargo, o sea
casi todas. **Arreglo: anclar siempre en el NOMBRE completo de la licencia («ISC License»), nunca
en un acrónimo suelto.** Regla combinada con la de retail: *los matchers de licencia no deben
apoyarse nunca en acrónimos sueltos.*

**Segundo defecto, de consulta:** `gh api search/repositories` **no** acepta la forma booleana
`"a OR b OR c travel"` como yo la escribí — devolvió **625.644** resultados y habría puntuado el
plano como saturado cuando está vacío. **Un término por consulta.**

## 2026-11-29 — decimocuarta pasada (plano de la tripulación: la palabra «crew» dejó de significar tripulación)

**El dato de la semana es una captura de vocabulario.** `crew scheduling agent LLM` devuelve **9**
repos en GitHub y **los seis primeros son "crews" de agentes de IA**, ninguno de aviación:
`Ad3bay0c/routex` (MIT, 25★, push 2026-11-25), `shivasaini04/nanocrew` (MIT, 4★),
`RuntianWu/Orbit` (MIT), `PabloTheBlink/crewboss` (MIT, **push 2026-11-29**),
`benjaminchoe123/dev-crew`, `Gaurav9693089415/HiringAgent-AI`. El **primer** resultado de
`crew rostering` es `asutekku/crewmates`, que coordina sesiones de Claude Code. El tercero de
`crew pairing` es `tcwhvi/coding-pair-crew`, *pair programming* entre agentes. Y
`crew scheduling MCP server` = **2**, ninguno de tripulación.

Desde que CrewAI popularizó la palabra, **el sentido aeronáutico de *crew* es minoritario en
GitHub**. No es sobrecarga como la de `agent` en epidemiología: es **captura**. Regla para las doce
industrias: un término de dominio puede ser **anexado** por un framework de IA, y cuando eso pasa,
todo recuento de terceros sobre ese término queda inservible sin cualificador.

**La capa agentic de tripulación, en cambio, es un cementerio de demos de un día.** Cohorte medida
este ciclo, toda a 0★: `rohinis0926-lab/crewflow-ai` (MIT, creado y abandonado el 2026-09-09),
`sanjayrk2007/AirRecover-AI` (MIT, **creado HOY 2026-11-29**),
`Omkar210/SkyResolve-...-Orchestrator` (sin licencia), `Muhmdk/AirOps-AI` (sin licencia),
`dheeraj25406/disruption-desk` (sin licencia). **Métrica nueva: seis repos del plano tienen
`created == pushed`.** Un tramo de repos de un día no es un ecosistema naciente.

**Lo que sí apareció y vale la pasada completa:** [crewlm/crew-rules](https://github.com/crewlm/crew-rules)
(**Apache-2.0**, 11.357 B, 1★, creado 2026-09-06), ontología abierta y neutral de proveedor para
reglas de tripulación, con la fuente oficial de EASA Rev 24 (03-2026) en PDF **y XML**, FAA Part 117
en XML y CASA CAO 48.1 preservados con hashes. Su `agent-import-research.md` (23-sep-2026) es **el
documento de diseño agentic del plano**: los agentes **extraen y proponen**, los chequeos
deterministas y la revisión independiente **impugnan**, y el humano **resuelve**. Es un patrón, no
una implementación — y es exactamente el reparto de trabajo que esta KB viene recomendando desde el
plano del seguro. **No fue encontrable por su categoría**: `crew rules ontology` = 0.

**El cero que ordena el plano:** `FRMS aviation` = 0, `SAFTE FAST fatigue` = 0 y
`biomathematical fatigue model` = **1 en todo el mundo** ([humanfactors/FIPS](https://github.com/humanfactors/FIPS),
**AGPL-3.0** 34.497 B, 21★, muerto desde 2023-08-07). La vía por la que los cuatro reguladores
permiten **apartarse** de los límites prescriptivos —el FRMS— descansa sobre una ciencia cuya única
implementación abierta es copyleft de red y lleva tres años sin tocarse.


## 2026-11-28 — decimotercera pasada (plano de la unidad regulada: el esquema le pasó por encima al conector)

**La medición de la pasada, y contradice la intuición de las doce anteriores.** Hasta acá la capa
agentic vertical o estaba vacía, o estaba recién nacida, o era un trabajo práctico. En este plano
pasa algo que esta KB no había visto: **la capa de modelado está más adelantada que la capa de
ejecución**. El número de registro de una unidad de alojamiento ya tiene **campo tipado y
obligación normativa** en los dos protocolos abiertos de STR, y **cero** implementaciones que lo
validen contra un registro real.

**Los dos protocolos aparecieron este año y se mueven a velocidades opuestas:**

| Repo | Licencia (**archivo leído**) | ★ | Último commit (rama default) | Estado |
|---|---|---|---|---|
| `vacationrentalprotocol/vrp-spec` | **CC0-1.0** (spec) + **Apache-2.0** (código) | 5★ | **2026-11-27** | **Vivo**. Spec, esquemas JSON, contextos JSON-LD, borradores IETF y `skills/` |
| `HemmaBo-se/hemmabo-mcp-server` | **Apache-2.0** (11.358 B) | 5★ | **2026-11-28 (hoy)** | **Vivo**. Implementación de referencia de VRP, en npm y en el MCP Registry |
| `Swarnabha753/vrp-independent-verifier` | **MIT** (1.071 B) | 0★ | 2026-08-22 | Dormido ~3 meses. **Verificador de tercero**, sin dependencia de la referencia |
| `openstr-protocol/protocol` | ⚠️ **Apache-2.0 modificado** (12 bloques difieren del canónico) | 5★ | **2026-04-07** | **Dormido ~7,5 meses**, declarado `v0.1.0-draft` |

**La asimetría importa más que las estrellas.** Los cuatro repos están entre 0★ y 7★, así que
rankear por estrellas acá no distingue nada — es el mismo efecto que la pasada de retail documentó
para infraestructura de estándares: **las estrellas miden atención de consumidor, y un protocolo de
cumplimiento no tiene ninguna por construcción.** Lo que sí distingue es **qué protocolo tiene el
modelo regulatorio más fino y qué protocolo está vivo, y no son el mismo**:

- **OpenSTR tiene el modelo normativo más explícito** —`local_registration_number` y el deber del
  emisor de verificar vigencia antes de emitir la credencial, con seis ciudades nombradas— **y está
  dormido desde abril**.
- **VRP está vivo (push de hoy) y tiene el modelo más accionable**: la atestación
  `vrpRegulatoryRegistration` con `evidence` ∈ {`self_declared`, `registry_verified`,
  `state_attested`}, que **exige `disclaimer` cuando es autodeclarado y `verifiedAt` cuando es
  verificado contra registro**.

**Para una propuesta a cliente hoy, VRP es la apuesta y OpenSTR es la referencia conceptual** — y
OpenSTR, además, no se puede adoptar sin revisión legal, porque su archivo de licencia es un
Apache-2.0 reescrito al que se le rompió la definición de `"Contribution"` (detalle en
`agents/top.md`).

**Lo que NO apareció, y es el punto:** ni un `evidence: registry_verified` implementado, ni un
conector a la Ventanilla Única Digital española, ni al CIN italiano, ni al registro de la Local
Law 18 de Nueva York, ni al STRA Register de NSW, ni al padrón de la CDMX. **Ocho búsquedas en
cero.** El deber de verificar está escrito en el protocolo y **no hay código abierto que lo
cumpla**.

## 2026-11-28 — duodécima pasada (plano del seguro: la capa agentic del vertical nació en catorce semanas)

**La medición de la pasada, y da vuelta la ley estructural de esta KB.** En los once planos
anteriores la capa agentic vertical estaba vacía, muerta o era un trabajo práctico. En este plano
**existe** — y es **recién nacida**: los seis repos agentic de seguro de viaje que existen en
GitHub fueron **creados entre el 2026-08-22 y el 2026-11-08**. Catorce semanas. Ninguno pasa de
**2★** (el de 4★ es un DApp de blockchain, no un agente). No hay un solo fork productivo.

| Repo | Licencia (archivo) | ★ | Creado | Push |
|---|---|---|---|---|
| `Vujavujavuja/Overdoo` | MIT | 4★ 1f | 2026-08-22 | 2026-11-16 |
| `HelloSafe/travel-insurance-mcp` | ⚠️ sin archivo | 0★ | 2026-08-26 | 2026-08-26 |
| `tourclaim/tourclaim-cli` | MIT | 0★ | 2026-10-04 | 2026-11-08 |
| `10Life/10life-travel-mcp` | ⚠️ sin archivo | 0★ | 2026-10-22 | 2026-10-22 |
| `sepehr071/iran-insurance-mcp` | ⚠️ no-comercial | 2★ | 2026-11-01 | 2026-11-17 |
| `phil-cc/voyara-travel-insurance` | MIT | 0★ | 2026-11-08 | 2026-11-08 |

**La señal de tendencia, que no son las estrellas.** Es que **cuatro de los seis traen el límite
regulatorio escrito en el README** sin que ningún regulador se lo haya exigido todavía. La frase
de la pasada, de `voyara`: *«a reference build showing how an insurer can let AI agents **quote a
policy without letting them buy one**»*. Y la de `10life`: *«Premiums and scores are indicative.
**The product page is the authority**»*. La baranda llegó antes que la norma — lo inverso de los
planos del comprobante y de la reseña, donde la norma llegó y la herramienta no.

**Lo nuevo y usable de esta pasada**

- `phil-cc/voyara-travel-insurance` (MIT, 2026-11-08) — el **único** repo del vertical que
  implementa los dos canales agentic a la vez: MCP para agentes headless y **WebMCP** para el
  agente dentro de la pestaña (Chrome 149+). Es la primera vez que WebMCP aparece como
  implementación vertical en esta KB, y no como estándar citado en el plano de visibilidad.
- `tourclaim/tourclaim-cli` (MIT, push 2026-11-08) — reclama el seguro **de la tarjeta de
  crédito**, que es el seguro que el viajero ya tiene y no usa. Honestidad declarada en el README:
  en *review mode* desde octubre de 2026, **crea reclamos sintéticos**, no reales.
- `kentaroajisaka/labor-law-mcp` (MIT, **67★ 8f**) — el MCP de seguros más estrellado que existe
  **no sirve un producto: sirve la ley**. Derecho laboral y de seguridad social japonés, API e-Gov
  y 通達 del MHLW. La forma que acumula estrellas en este vertical es *«el agente consulta la
  regla»*, no *«el agente vende»*.
- Dos *Agent Skills* MIT en chino (`Zenine/china-family-insurance` 2026-11-20,
  `xuyue9129-ctrl/medical-insurance-product-research` 2026-10-28), los dos **autolimitados en el
  propio README** («no product picks», «not licensed insurance advice»). El segundo archiva cada
  cláusula con **URL, SHA256, páginas, fecha y grado de evidencia A/B/C/D**: la única trazabilidad
  criptográfica de fuente entre los veinticuatro repos medidos esta pasada.

**La trampa de licencia de esta pasada: `NOASSERTION` va para los dos lados.** La undécima pasada
midió cinco casos de `NOASSERTION` que escondían licencias **reales y permisivas**, y cero
restrictivas, y concluyó que la API *sub*declara. Esta pasada encontró el caso inverso:
`sepehr071/iran-insurance-mcp` devuelve `NOASSERTION` y su archivo dice *«Free for personal and
**non-commercial** use… Commercial use…»*. **Corrección a la conclusión anterior de esta KB:
`NOASSERTION` no significa «probablemente permisiva», significa «abrí el archivo».**

**Y la trampa nueva: el repo que está vivo y no contiene el producto.** `HelloSafe/travel-insurance-mcp`
y `10Life/10life-travel-mcp` no tienen archivo de licencia y **no son software**: son manuales de
conexión a un endpoint remoto ajeno. Forkearlos devuelve un README. Es la primera vez que esta KB
mide un «MCP open source» cuyo código abierto es **cero bytes**.

**Lo que esta pasada mide como tendencia.** El movimiento no es de la comunidad: es de **las
aseguradoras y los comparadores publicando su propia superficie agentic**. HelloSafe (comparador),
10Life (comparador de Hong Kong), Seaworthy (agencia de seguros real, `seaworthy-mcp` MIT) y
Copernican (TourClaim) son **empresas**, no hobbistas. El plano del seguro es el primero del
vertical donde el open source aparece como **canal de adquisición**, no como infraestructura.

## 2026-11-23 — undécima pasada (plano del comprobante: una familia de 12 MCP por jurisdicción)

**Lo nuevo de la semana, y por una vez es grande:** apareció una **familia completa de servidores
MCP de facturación electrónica, uno por jurisdicción, toda Apache-2.0** — y **diez de los doce
tienen push en los últimos siete días** (2026-11-16 al 2026-11-22). Es el primer plano de esta KB
donde lo nuevo de la semana no es un repo: es una **grilla regulatoria entera** publicada de golpe.

| Novedad | Licencia (archivo leído) | Stars | Último push | Por qué entra |
| --- | --- | --- | --- | --- |
| [cmendezs/mcp-einvoicing-ae](https://github.com/cmendezs/mcp-einvoicing-ae) | Apache-2.0 | 3 | **2026-11-22** | PINT AE / Peppol 5-corner. El mandato de EAU es de 2026 |
| [cmendezs/mcp-invoicenow-sg](https://github.com/cmendezs/mcp-invoicenow-sg) | Apache-2.0 | 0 | **2026-11-22** | InvoiceNow / PINT-SG. IRAS arrancó el 2026-04-01 con los nuevos registrados voluntarios |
| [cmendezs/mcp-einvoicing-de](https://github.com/cmendezs/mcp-einvoicing-de) | Apache-2.0 | 2 | **2026-11-22** | ZUGFeRD 2.x / XRechnung 3.x — y en Alemania **la factura de hotel entra al mandato y el pasaje de avión y de tren no** |
| [cmendezs/mcp-nfe-br](https://github.com/cmendezs/mcp-nfe-br) | Apache-2.0 | 1 | **2026-11-21** | NF-e / NFC-e modelo 55/65 schema 4.0, en el año de prueba de CBS/IBS |
| [cmendezs/mcp-cfdi-mx](https://github.com/cmendezs/mcp-cfdi-mx) | Apache-2.0 | 0 | **2026-11-21** | CFDI 4.0 + Complemento de Pagos 2.0 |
| [cmendezs/mcp-einvoicing-in](https://github.com/cmendezs/mcp-einvoicing-in) | Apache-2.0 | 1 | **2026-11-21** | GST INV-01 v1.1 / IRP-IRN. **Sin IRN válido no hay crédito fiscal** en India |
| [cmendezs/mcp-facturacion-electronica-es](https://github.com/cmendezs/mcp-facturacion-electronica-es) | Apache-2.0 | 3 | **2026-11-21** | El más estrellado de la familia, empatado con PL y AE |
| [cmendezs/mcp-einvoicing-core](https://github.com/cmendezs/mcp-einvoicing-core) | Apache-2.0 | 0 | **2026-11-21** | La base. Declara que **las llaves de firma se quedan con el cliente** |
| [cmendezs/mcp-ksef-pl](https://github.com/cmendezs/mcp-ksef-pl) | Apache-2.0 | 3 | **2026-11-16** | KSeF / FA(2). `ksef faktura` como búsqueda de repos devuelve **0**: este MCP es lo único |
| [cmendezs/mcp-einvoicing-be](https://github.com/cmendezs/mcp-einvoicing-be) | Apache-2.0 | 0 | **2026-11-16** | Peppol BIS 3.0 / Mercurius. Bélgica obliga desde el **2026-01-01** |
| [OrtaMarco/mx-fiscal-mcp-server](https://github.com/OrtaMarco/mx-fiscal-mcp-server) | MIT | 1 | **2026-11-21** | Valida RFC/CURP/CLABE y lee CFDI. El RFC es **el campo que tiene que estar en la reserva** |
| [phax/phive-rules](https://github.com/phax/phive-rules) | Apache-2.0 (`master/LICENSE`) | 55 | **2026-11-23** | Reglas de validación de e-invoice **multi-jurisdicción**, push de hoy. La API dice `NOASSERTION` y es falso |

**La señal de la pasada, en una línea:** los doce **emiten** y **ninguno reserva**. La identidad
fiscal del comprador —RFC, CUIT, VAT ID, GSTIN— **no existe como campo en ningún agente de reserva
de viaje de esta KB**, y es el único dato que, si falta en el momento de reservar, no se puede
agregar después.

**El hueco que esta pasada deja escrito, y está en North America.** La familia tiene doce
jurisdicciones y **no tiene `mcp-einvoicing-us`**. No es un olvido del autor: **EE. UU. no tiene
mandato federal de facturación electrónica B2B** (sin propuesta en trámite a septiembre de 2026),
y la red DBNAlliance es voluntaria. `dbnalliance` como búsqueda de repos devuelve **1 resultado**,
de 2023, sin licencia y sin código de biblioteca. **La ausencia del servidor de EE. UU. es la
medición correcta del mercado de EE. UU., no una falta de la familia.**

**La trampa de la pasada, y es la más grave de las once.** Dos repos de `causa-prima-ai` se
describen como *«free, AI-native EN 16931-compliant e-invoicing»*, tienen archivo `LICENSE`, y ese
archivo dice **«All rights reserved… No license is granted»**. Uno de los dos
([scribo-skill](https://github.com/causa-prima-ai/scribo-skill), 7★) **se distribuye como skill de
Claude/Codex** — el formato que se copia a un agente sin que nadie abra el LICENSE. Es propietario.

## 2026-11-23 — décima pasada (plano del precio: el agente calcula y no explica)

**Lo nuevo de la semana en agentes de precio, y son tres.** Primera pasada de este KB sobre el
precio: ninguno de los nueve planos anteriores lo había tocado.

| Agente / skill | Licencia (leída del archivo) | Stars | Último push | Por qué entra |
| --- | --- | --- | --- | --- |
| [arikanatakan/revmng-mcp](https://github.com/arikanatakan/revmng-mcp) | MIT | 3 | 2026-06-17 | **El único MCP server de revenue management que existe en GitHub.** De `revenue management mcp server` (7 resultados), es el único del tema. |
| [asgard-ai-platform/skills](https://github.com/asgard-ai-platform/skills) | MIT | 249 | 2026-06-06 | Skill `algo-price-dynamic` con referencia de RM. El precio se distribuye como *skill*, igual que el inventario en la tendencia 7. Origen Taiwán. |
| [mtnrabi/travel-agent-skills](https://github.com/mtnrabi/travel-agent-skills) | MIT | 4 | 2026-10-23 | Ocho skills de precio en vivo **con monitorización de paridad tarifaria** — que tras SAMR/Trip.com es conducta observable, no sólo métrica. |

**La señal de la pasada, en una línea:** los tres calculan; **ninguno divulga**.
`price explanation transparency algorithm` devuelve **0 repos** y `algorithmic pricing disclosure`
devuelve **1 que no es del tema**. Cuatro reguladores piden una explicación del precio y la capa
open source que la emitiría está vacía.

**El movimiento regulatorio que empuja esta pasada (todo de 2026, todo nuevo para este KB):**

- **NA:** NY GBL § 349-a en vigor desde el **2025-11-10**, con una frase textual obligatoria y hasta
  USD 1.000 por violación; apelación de la NRF **argumentada el 2026-10-19** sin fallo localizado; y
  la *One Fair Price Act* —que **prohíbe**, no divulga— aprobada en junio de 2026 y **pendiente de
  firma con plazo 2026-12-31**. En paralelo, el Congreso pidió explicaciones a **ocho aerolíneas** y
  el Senado hizo su primera audiencia dedicada a *surveillance pricing* el **2026-08-04**.
- **APAC:** reglas de conducta de precio de plataformas en vigor el **2026-04-10** por cinco años, y
  la decisión de SAMR sobre **Trip.com** (reportada 2026-07-25, **RMB 5.200 millones**) por imponer
  paridad y exclusividad a hoteles **mediante algoritmos**. Es la primera multa del mundo a una
  empresa de viajes por sus algoritmos de precio.
- **EMEA:** la CRD ya obliga a avisar que el precio fue personalizado (y **no** obliga a explicar los
  parámetros); el *Digital Fairness Act* está **en disputa entre fuentes** sobre si ya fue presentado.
- **LATAM:** **ninguna ley sancionada.** Tres proyectos en trámite (PL 1309/2026, PL 1635/2024,
  PL 5441/2025) y el *Mapa de Temas Prioritários* 2026-2027 de la ANPD.

**La inversión que hace notable a esta pasada:** LATAM es, por primera vez en diez planos, la región
que tiene **el despliegue sin la norma** — Azul (Brasil) y Viva Aerobus (México) ya corren el motor
generativo de Fetcherr. En frontera, equipaje y accesibilidad el hallazgo había sido siempre el
contrario.

**Trampa nueva registrada:** `mtnrabi/travel-agent-skills` es MIT sobre RapidAPI de un tercero
(10 búsquedas/día gratis, luego llave, luego USD 10/mes). Tendencia 15 otra vez.

**Nota de método, heredada del noveno plano y aplicada:** no se cerró el plano con búsquedas. Se
leyeron `revmng`, `revmng-mcp` y el skill de Asgard archivo por archivo. La diferencia con equipaje
es que ahí la implementación estaba escondida y apareció; acá, tras leer los tres, **la divulgación
sigue sin existir**.


## 2026-11-23 — novena pasada (plano del equipaje: el agente que no existe sobre la librería que sí)

Noveno ciclo del mismo día. **No reemplaza nada**: las ocho pasadas anteriores quedan intactas
debajo. Foco: **el equipaje** — la única pieza del viaje que es un objeto físico con cadena de
custodia, y que hasta hoy no tenía una sola mención en los ocho archivos. Verificación: 21/21
slugs vivos por `git ls-remote`, métricas por `search/repositories`, **licencias leídas del
archivo**, y en el caso central **el repo se clonó y se leyó el código**.

**El titular del lado agentic es una ausencia medida:** `airline operations agent stars:>=10`
devuelve **0 repos en todo GitHub**. Toda la superficie agentic de este vertical está del lado de
*buscar y reservar*; ninguna del lado de *operar y responder*. Los agentes que entran abajo no
tocan el equipaje — entran porque son la superficie realmente disponible, y porque la Receta 25
los compone con la capa de mensajería que sí lo toca.

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Qué cambió |
|--------|------|--------------------------|-------|-------------|------------|
| Award Travel Finder MCP | [AwardTravelFinder/mcp](https://github.com/AwardTravelFinder/mcp) | MIT (1076B) | 17 | 2026-11-20 | Entra por primera vez. MCP de disponibilidad con millas: el primer servidor MCP de *redención*, no de compra, que esta KB mide |
| disruption-rebooking-copilot | [robsarran65/disruption-rebooking-copilot](https://github.com/robsarran65/disruption-rebooking-copilot) | MIT (1075B) | 0 | 2026-08-10 | Entra por primera vez **con 0★ y se dice**: es el **único repo de IROPS agentic con licencia permisiva que existe**. Escasez, no tracción |
| flightradar-mcp-server | [Cyreslab-AI/flightradar-mcp-server](https://github.com/Cyreslab-AI/flightradar-mcp-server) | MIT (1056B) | 7 | 2026-09-20 | Entra por primera vez. MCP sobre AviationStack. **Llave ajena**: el patrón de dependencia que esta KB ya anotó en el plano de emisiones |
| aviasales-mcp | [stufently/aviasales-mcp](https://github.com/stufently/aviasales-mcp) | **GPL-3.0** (35149B) | 9 | 2026-11-09 | Entra por primera vez **y a la tabla de cautelas**: copyleft fuerte sobre un MCP. Se corre como servicio, no se embebe en producto de cliente |
| mcp-delta | [markswendsen-code/mcp-delta](https://github.com/markswendsen-code/mcp-delta) | **NO HAY ARCHIVO** en ninguna ruta estándar | 6 | 2026-03-11 | Entra **solo como descarte**: sin licencia y automatiza el sitio de una aerolínea nombrada. Doble bloqueo |
| LetsFG | [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | MIT real (2173B leídos) + addendum comercial del 1% | 2297 | 2026-11-15 | **Re-medición anti-fabricación: 2296 → 2297 en un día, +1.** Registrar un delta plano es la evidencia de que esta pasada no inventó una curva. Lo que la KB ya tenía escrito es correcto y no se cambia |

**La cuarta colisión de palabra de industria, y la peor de las cuatro:** `baggage stars:>=10`
está encabezado por [`w3c/baggage`](https://github.com/w3c/baggage) (62★), que es la
**especificación del W3C de propagación de contexto en distributed tracing**. Las tres anteriores
(hoppers de Minecraft, `return`, webhooks de Dialogflow) eran ruido; esta es un **estándar del
W3C con repo en la organización `w3c`**, así que un compilador que ordene por estrellas la
compila como infraestructura de equipaje. Detalle completo en `agents/top.md`.

## 2026-11-23 — octava pasada (plano de la reseña: la obligación llegó y la herramienta no)

Octavo ciclo del mismo día. **No reemplaza nada**: las siete pasadas anteriores quedan intactas
debajo. Foco: **el insumo que todo agente de esta KB cita al recomendar un hotel** — la reseña —
y que hasta hoy no tenía una sola mención en los ocho archivos. Verificación: 19/19 slugs vivos
por `git ls-remote`, métricas por `search/repositories`, **licencias leídas del archivo**.

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Qué cambió |
|--------|------|--------------------------|-------|-------------|------------|
| c2pa-rs | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT *o* Apache-2.0** (los dos archivos presentes) — GitHub dice `NOASSERTION` | 454 | 2026-11-23 | Entra por primera vez. **Push el mismo día de este ciclo.** La capa de procedencia es la más sana que esta KB midió en cualquier plano. |
| c2pa-org/specifications | [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | **CC-BY-4.0** (18650B) | 215 | 2026-11-16 | Entra por primera vez. **Segunda licencia de contenido del vertical** tras Travel Impact Model: se puede citar, no copiar como código. |
| c2patool | [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 | 174 | 2026-11-20 | Entra por primera vez. El CLI: la vía más corta a una prueba de procedencia. |
| c2pa-js | [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | MIT | 44 | 2026-11-23 | Entra por primera vez, **con push de hoy**, mientras `c2pa-node` (MIT, 21★) está **archivado** desde sep-2025. El binding vivo de JS no es el que dice "node". |
| Aspect-Based-Sentiment-Analysis | [ScalaConsultants/Aspect-Based-Sentiment-Analysis](https://github.com/ScalaConsultants/Aspect-Based-Sentiment-Analysis) | Apache-2.0 (11357B) | 585 | 2026-09-07 | Entra por primera vez. **El único repo de lectura de reseñas con push en 2026** — de una cohorte de seis que suma 4535★. |
| ABSA-PyTorch | [songyouwei/ABSA-PyTorch](https://github.com/songyouwei/ABSA-PyTorch) | **NO HAY ARCHIVO** — GitHub declara `MIT` | 2112 | 2023-06-12 | **El repo más estrellado que entra a esta KB este ciclo, y entra a la tabla de trampas.** Archivado. Su único rastro de licencia es un badge que renderiza `packagist/l/doctrine/orm.svg`: **la licencia de un paquete PHP ajeno**. |
| browser-extension (TrueStar) | [TrueStarHQ/browser-extension](https://github.com/TrueStarHQ/browser-extension) | MIT (1064B) | 22 | 2025-09-03 | Entra por primera vez y **como medición de escasez**: es el **único repo MIT real de detección de reseñas falsas en todo GitHub**, y está **archivado**. |

**Lo que esta pasada agrega a la tendencia, dicho como tendencia y no como lista.** Los siete
ciclos anteriores midieron planos donde la pregunta era *cómo está repartida la licencia*
(permisivo en frontera, copyleft en datos de vuelo, ausente en terrestre). Este plano se
reparte en un eje distinto: **por estado de mantenimiento, y el estado no correlaciona con la
demanda regulatoria**. Las tres capas, medidas con el mismo método el mismo día:

- **Detectar que una reseña es falsa** → `fake review detection stars:>=20` devuelve **8 repos
  en todo GitHub** (uno de ellos entra por la sigla `FTC` y es de robótica). El más estrellado
  no tiene licencia; el único MIT está archivado.
- **Leer qué dice la reseña** → 6 repos, **4535★ sumadas**, y **un solo push en 2026**. El más
  grande (2112★) está archivado y sin licencia verificable.
- **Probar de dónde vino un contenido** → un org completo, doble licencia permisiva, **dos
  repos con push el día de este ciclo**. Sana. Y **firma medios, no texto**: no resuelve la
  autenticidad de una reseña escrita.

**La asimetría es el hallazgo.** En 2026 la obligación sobre reseñas se volvió vinculante en
tres de las cuatro regiones —Italia (Ley 34/2026, en vigor 7-abr-2026), la regla de la FTC en
EE.UU., las reglas conjuntas de China (jun-2026)— y la Comisión Europea abrió **procedimiento
formal DSA contra Booking.com el 21-oct-2026**. La capa open source que respondería a esa
obligación es la única de las tres que está vacía. **No es un hueco de madurez: es un hueco de
incentivo.** Nadie publica un detector de reseñas falsas porque el que lo tiene bueno lo tiene
cerrado — y eso, para Globant, es la definición de trabajo a medida.

## 2026-11-23 — séptima pasada (plano de accesibilidad: lo que el agente puede auditar y lo que no puede prometer)

**Plano nuevo.** Antes de esta pasada, `wheelchair`, `a11y` y `axe-core` daban
**cero** coincidencias en la KB. Estrellas medidas hoy por `search/repositories`.

| Señal | Repo | Licencia | Stars | Push | Lectura |
|---|---|---|---|---|---|
| Más vivo del plano | [JustasMonkev/mcp-accessibility-scanner](https://github.com/JustasMonkev/mcp-accessibility-scanner) | MIT (motor `axe-core` MPL-2.0) | 59 | 2026-11-23 | Push el mismo día de la medición. El MCP a usar para auditar un flujo de reserva. |
| Más estrellado en MCP con licencia OSI | [ronantakizawa/a11ymcp](https://github.com/ronantakizawa/a11ymcp) | MIT (motor `axe-core` MPL-2.0) | 97 | 2026-03-10 | ~8 meses sin push. |
| Activo | [priyankark/a11y-mcp](https://github.com/priyankark/a11y-mcp) | MPL-2.0 | 53 | 2026-11-22 | Wrapper también MPL. |
| ⚠️ El más estrellado no se puede usar | [ctoldigital/axuse](https://github.com/ctoldigital/axuse) | **PolyForm Noncommercial 1.0.0** | 805 | 2026-11-03 | 8× las estrellas del siguiente; **no comercial**. |
| ⚠️ El oficial no es abierto | [dequelabs/axe-mcp-server-public](https://github.com/dequelabs/axe-mcp-server-public) | **Propietaria** | 10 | 2026-11-17 | Repo público, `LICENSE` "All rights reserved". |

**Ausencia, que es la señal principal de la semana:** `wheelchair accessible
travel agent` → **0 repos**. `disability travel ai` → 5 repos, todos 0★ sin
licencia. **Todo lo agentic de accesibilidad audita páginas; nada razona sobre
acceso físico.**

### Señales generales de esta pasada (búsquedas globales del brief)

| Señal | Fuente | Estado |
|---|---|---|
| [nirbar1985/ai-travel-agent](https://github.com/nirbar1985/ai-travel-agent) — MIT, **811★**, LangGraph | `search/repositories` | Un directorio lo lista con ~745★; la medida real es 811. **Sin push desde 2025-08-21** (~15 meses). Referencia, no dependencia. |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) — "autoresearch pattern" | Listado en Trendshift | 36★, **sin archivo de licencia**, sin push desde 2026-04-02. **"Trending" en un agregador no es vigencia.** |
| Trip.com TripGenie: volumen de órdenes asistidas por AI **~+400% interanual** | Prensa de viajes vía búsqueda | Cifra de la propia empresa; no auditada. |

## 2026-11-23 — sexta pasada (plano de emisiones: lo que el regulador obliga a calcular)

Licencias leídas en el `LICENSE` del repo tras `git clone --depth 1`. Fecha =
último commit de `HEAD`. **Sin estrellas: la API de GitHub estaba bloqueada
para esta sesión y no se inventan números.**

| Agente / servidor MCP | Licencia (archivo leído) | Último commit | Por qué entra |
|---|---|---|---|
| https://github.com/abahgat/timcp | Apache-2.0 | 2026-02-01 | Primer servidor MCP que expone Scope 3 categoría 6 como tool (`tim_get_scope3_flight_emissions` + batch). Convierte el reporte CSRD en algo que un agente puede ejecutar. |
| https://github.com/andreacappelletti97/google-flights-mcp | ISC | 2026-11-01 | Devuelve CO₂ por leg **junto al precio**, en la misma respuesta. Es el primer repo visto que trata la emisión como atributo de compra y no como reporte posterior. |
| https://github.com/jagan-shanmugam/climatiq-mcp-server | MIT | 2025-03-28 | Multimodal (coche, avión, tren). Entra con reserva: ~20 meses sin commits y depende de la API comercial de Climatiq. |

Tres filas, tres repos reales.

**Lo que cambió respecto de lo que esta KB creía.** Hasta esta pasada,
`repos/foundations.md` afirmaba que alrededor del Travel Impact Model "nadie
publicó el tooling". A noviembre de 2026 eso ya no es cierto: hay un port MIT
fiel (`flightyco2`, validado al 0,07% contra el ejemplo de Google) y un
servidor MCP Apache-2.0 (`timcp`). La brecha se cerró y la KB no se había
enterado.

**La tendencia de fondo, no el repo suelto:** el cálculo de emisiones está
pasando de *reporte anual de sostenibilidad* a *tool que se llama en el momento
de la compra*. `google-flights-mcp` devolviendo CO₂ al lado del precio es esa
transición hecha código.

**⚠️ Señal negativa del ciclo:** las dos calculadoras GLEC/ISO 14083 más
activas del espacio (`majidkabir/Sootcase` y `majidkabir/Carbonara`, ambas con
commits del 2026-11-23) son **PolyForm Noncommercial 1.0.0**. Están vivas, son
buenas y Globant no puede usarlas en un engagement. Es el segundo plano de esta
KB donde lo mejor mantenido es lo no comercial.

## 2026-11-23 — quinta pasada (plano terrestre: tren, bus y transporte público)

**Qué se midió:** el tramo que esta KB venía declarando "hueco abierto" en `intel/market.md`
y en `compose/patterns.md` sin haberlo medido nunca. **La declaración era media verdad:** hay
ocho servidores MCP de transporte terrestre vivos, no uno — y ninguno vende nada.

**Lo que está vivo esta semana, verificado:**

| Agente | Licencia (archivo) | Stars | Push | Por qué entra |
|--------|--------------------|-------|------|---------------|
| [mirodn/mcp-server-public-transport](https://github.com/mirodn/mcp-server-public-transport) | MIT (1061B) | 9 | **2026-11-21** | El MCP de transporte terrestre con push más reciente del mundo. Salidas y planificación en tiempo real. |
| [malkreide/swiss-transport-mcp](https://github.com/malkreide/swiss-transport-mcp) | MIT (1069B) | 7 | 2026-11-01 | Primer MCP del plano que habla **OJP (Open Journey Planner)**, el estándar CEN, en vez de una API propietaria de operador. |
| [lucygoodchild/mcp-national-rail](https://github.com/lucygoodchild/mcp-national-rail) | **NINGUNA** (declara MIT en `package.json`) | 7 | 2026-09-11 | Entra como advertencia, no como recomendación. |
| [EasonWheng/RailGPT](https://github.com/EasonWheng/RailGPT) | MIT (1115B) | 5 | 2026-08-17 | Agente ferroviario con herramientas estructuradas (Southeast University). Investigación. |
| [SeanChangX/THSR-Sniper](https://github.com/SeanChangX/THSR-Sniper) | Apache-2.0 (11363B) | 38 | 2026-03-07 | **Entra como trampa:** licencia impecable, y resuelve el captcha del operador taiwanés por OCR. Inutilizable en un entregable. |

**Lo que se apagó, con fecha:** `r-huijts/ns-mcp-server` (64★, el que esta KB citaba como "el
único MCP ferroviario") lleva **15 meses sin push**; `Kryzo/mcp-sncf` (21★), **20 meses**;
`amith-vp/indian-railway-mcp` (28★, el único de APAC), **19 meses**.

**El dato que ordena la sección:** ocho MCP terrestres, **siete son EMEA**, ninguno de North
America ni de LATAM, **cuatro sin ningún archivo de licencia**, y el techo del plano son 64
estrellas. No es un ecosistema; son proyectos personales sobre una sola región.

**Hallazgo de método de esta pasada:** `rail mcp server` devuelve **Ruby on Rails** y el PaaS
`railway.app` en sus ocho primeros resultados; `train mcp server` devuelve **entrenamiento de
modelos**. Cuarta colisión de palabra de industria de la red de KBs, y la peor: las dos
palabras naturales del dominio están tomadas por el núcleo de la industria del software. Se
busca por operador o por estándar (`hafas`, `osdm`, `netex`, `public transport`), nunca por
modo.

## 2026-11-23 — cuarta pasada (plano de visibilidad agentic)

**Qué se midió:** la capa que decide si un proveedor de travel es **encontrado y citado** por
un agente, que es anterior a todo lo que midieron las tres pasadas de hoy.

**Lo que se movió esta semana, verificado:**

| Agente / herramienta | Repo | Licencia | Stars | Push |
|----------------------|------|----------|-------|------|
| elmo (AEO/GEO, mide citas en ChatGPT/Claude/Perplexity/Gemini/Grok) | `elmohq/elmo` | MIT | 713 | 2026-11-19 |
| GEOInflow (analítica de crawlers AI, self-hosted) | `yaojingang/GEOInflow` | MIT | 866 | 2026-11-14 |
| GEORank | `yaojingang/GEORank` | Apache-2.0 | 542 | 2026-11-11 |
| GetCito (AIO/AEO/GEO + tracking de visibilidad) | `ai-search-guru/getcito-…` | MIT | 424 | 2026-11-05 |
| Searchstack (CLI, 22 comandos, cron-ready) | `alexpospekhov/searchstack-aeo` | MIT | 115 | 2026-09-29 |

**La novedad real de la semana, y es chiquita a propósito:** aparecieron los **primeros repos
de visibilidad específicos de hospitality**, todos con **0 estrellas**:

- `AdamBenDev/hospitality-geo-standard` — **MIT**, creado el **2026-11-16** (hace 7 días):
  especificación + validador CLI sin dependencias para `/llms.txt` y `@graph` JSON-LD de
  `schema.org/Hotel`. Es, literalmente, la pieza que el plano no tenía.
- `thisisshivamtiwari/hotel-ai-answers` — **MIT**, creado el **2026-11-20** (hace 3 días):
  banco de prueba que compara página plana vs JSON-LD vs FAQ vs markup viejo sobre hoteles
  inventados. **Metodología de evaluación, que es lo que falta para poder prometer un número.**
- `Inari-Kira-Isla/aeo-demo-travel-food` — **sin licencia**, push **hoy**.
- `y8y-hq/llms-txt-for-hotels` — **sin licencia**, creado 2026-09-13.

**Cómo leer esto sin exagerarlo:** cuatro repos con cero estrellas no son un ecosistema. Son
**una fecha**. Lo que se registra es que entre el 16 y el 23 de noviembre de 2026 aparecieron
dos repos MIT que intentan estandarizar la visibilidad hotelera, y que **hasta este mes no
existía ninguno**. Si el patrón se sostiene, la próxima pasada de travel debería encontrarlos
con estrellas; si no, quedará registrado que el espacio se intentó y no prendió.

**Búsquedas que devolvieron cero, escritas:** `hotel AEO GEO visibility` → **0**;
`travel schema markup SEO` → **0**; `AI visibility monitoring brand citations stars:>=100` → **0**.

## 2026-11-23 — tercera pasada (plano de pago agentic)

Tercer ciclo del mismo día. **No reemplaza a las dos pasadas anteriores**: las secciones de la
mañana (frontera) y de la tarde (vuelo) quedan intactas debajo. Foco: **con qué se construye el
corte en el pago** que las once recetas de esta KB venían nombrando sin instrumentar.
Verificación: 9/9 slugs nuevos vivos por `git ls-remote`, licencias **leídas del archivo**,
métricas por `search/repositories`.

**Lo que entra** (detalle en `agents/top.md` → *Pago agentic*):

| Repo | Licencia | Stars | Push | Nota |
|------|----------|-------|------|------|
| [google-agentic-commerce/a2a-x402](https://github.com/google-agentic-commerce/a2a-x402) | Apache-2.0 | 572 | 2026-11-11 | Pago agente-a-agente sobre A2A. |
| [paypal/agent-toolkit](https://github.com/paypal/agent-toolkit) | Apache-2.0 | 199 | 2026-09-01 | El único con contraparte en un hito real de travel (Sabre + Mindtrip). |
| [NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce) | Apache-2.0 | 89 | 2026-11-23 | ACP + UCP con control del merchant. Push el mismo día. |
| [Shopify/ucp-cli](https://github.com/Shopify/ucp-cli) | MIT | 84 | 2026-11-09 | Skill de compra para agentes. |

**Las tres trampas de esta pasada** (detalle en `agents/top.md` → *Verificar antes de usar*):

1. **`visa/trusted-agent-protocol` no es open source.** 224★, marca Visa, y un `LICENSE.md` de
   **398 bytes** que remite a los términos comerciales del Visa Developer Center. Es la cuarta
   vez en tres pasadas que `NOASSERTION` obliga a abrir el archivo, y la primera en que el
   nombre del titular es justamente lo que desarma la sospecha.
2. **`google-agentic-commerce/AP2` tiene licencia impecable y el repo quieto** desde el
   2026-06-17.
3. **`moizkamran/ExcursioX` fue descrito como MIT por una fuente secundaria y no tiene archivo
   de licencia** (404 en las seis rutas probadas), ni push desde 2024.

**El dato que ordena la pasada:** `AP2 mandate implementation stars:>=20` devuelve **0**. El
protocolo más citado del pago agentic no tiene implementación con tracción — ver
`intel/trends.md` → 18.

## 2026-11-23 — segunda pasada (plano operativo de vuelo)

Segundo ciclo del mismo día. **No reemplaza a la pasada anterior**: la sección de la mañana
(plano de frontera) queda intacta debajo. Foco de esta pasada: **de dónde sale el dato de
vuelo** que todas las recetas de disrupción de esta KB venían dando por supuesto.
Verificación: 15/15 slugs nuevos vivos por `git ls-remote`, métricas por
`search/repositories`, licencias **leídas del archivo**.

| Nombre | Repo | Licencia (archivo leído) | Stars | Último push | Qué cambió |
|--------|------|--------------------------|-------|-------------|------------|
| ourairports-data | [davidmegginson/ourairports-data](https://github.com/davidmegginson/ourairports-data) | **Unlicense — dominio público** (1211B) | 534 | 2026-11-23 | Push **hoy**. Entra a la KB por primera vez. Es el único activo de todo el vertical travel **sin ninguna condición de uso**: ni atribución, ni copyleft, ni contrato. |
| traffic | [xoolive/traffic](https://github.com/xoolive/traffic) | MIT (`license.md` minúscula, 1069B) | 525 | 2026-11-11 | Entra por primera vez. La pieza permisiva central del plano de vuelo. **Segunda vez en dos días que la licencia aparece en una ruta no estándar** — después de `license.txt` en Kamra. |
| airportsdata | [mborsetti/airportsdata](https://github.com/mborsetti/airportsdata) | **MIT** (1191B) — GitHub dice `NOASSERTION` | 172 | 2026-11-21 | Entra por primera vez. Tercer caso registrado de `NOASSERTION` escondiendo una licencia permisiva real (tras `valhalla` y `odoo`). |
| plane-notify | [Jxck-S/plane-notify](https://github.com/Jxck-S/plane-notify) | **Source-Available 1.0 — NO open source** (12453B) | 2554 | 2026-11-13 | **El repo más estrellado que entra a esta KB este ciclo, y entra a la tabla de trampas.** Licencia propia derivada de PolyForm Shield + Elastic License 2.0. GitHub lo muestra `NOASSERTION`. |
| flighty-mcp-server | [CPLX/flighty-mcp-server](https://github.com/CPLX/flighty-mcp-server) | MIT (1079B) | 35 | 2026-08-31 | Entra por primera vez, y como **medición de escasez**: es el **único** MCP server de estado de vuelo por encima de 10★ en todo GitHub. El dato más consultado del vertical tiene un solo servidor MCP, con 35★ y tres meses sin push. |
| Travel Impact Model | [google/travel-impact-model](https://github.com/google/travel-impact-model) | **CC-BY-4.0** (18658B) | 195 | 2026-11-04 | Entra por primera vez. Licencia de **contenido**, no de software: el matiz que decide si se puede copiar código de ahí. |

**Lo que esta pasada agrega a la tendencia, dicho como tendencia y no como lista:** el ciclo
de la mañana encontró un plano (frontera) cuyo piso open source es **permisivo, vivo y con más
de un proveedor por problema**. Esta pasada encontró el plano vecino —datos de vuelo— con la
**distribución inversa**: el músculo mantenido (`tar1090` 1979★, `readsb` 707★, `pyModeS`
674★, `ultrafeeder` 608★, `opensky-api` 476★, `openflights` 1686★) es **todo copyleft**, y lo
permisivo es la periferia: datasets de referencia y una caja de herramientas MIT. Dos planos
adyacentes del mismo vertical, medidos con el mismo método con 7 horas de diferencia,
repartidos al revés. **La lectura para Globant no es "travel es copyleft" ni "travel es
permisivo": es que la licencia se distribuye por capa, y hay que medirla por capa.**

## 2026-11-23

Ciclo enfocado en el **plano de frontera e identidad del viajero**. Todas las filas
verificadas hoy: existencia y métricas por `search/repositories`, licencia **leyendo el
archivo** por `raw.githubusercontent.com`.

| Nombre | Repo | Licencia | Stars | Creado | Último push | Qué cambió |
|--------|------|----------|-------|--------|-------------|------------|
| JourniOne Planning Skills | [JourniOne-ai/JourniOne-Planning-Skills](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | **NINGUNA** | 1189 | 2026-09-16 | 2026-10-28 | **1189★ en nueve semanas** — el crecimiento más rápido del vertical este año, y **sin archivo de licencia**. README en 7 idiomas (en, zh-CN, ja, es, ko, fr, ar): el primer proyecto de travel que trata el español como idioma de lanzamiento, no de traducción tardía. Inutilizable hasta que publiquen licencia. **Vale la pena volver a mirarlo el próximo ciclo: si licencia MIT, pasa directo a `agents/top.md`.** |
| fastmrz | [sivakumar-mahalingam/fastmrz](https://github.com/sivakumar-mahalingam/fastmrz) | Apache-2.0 | 174 | — | 2026-11-23 | Push **hoy**. Extracción de MRZ desde imagen bajo Apache-2.0: la salida permisiva frente a `Arg0s1080/mrz` (GPL-3.0, 395★), que es lo que devuelve primero toda búsqueda de MRZ. |
| NFCPassportReader | [AndyQ/NFCPassportReader](https://github.com/AndyQ/NFCPassportReader) | MIT | 867 | — | 2026-11-16 | El lector de pasaporte electrónico de referencia en iOS, vivo y MIT. Entra a la KB por primera vez: el plano de identidad nunca se había mirado. |
| PassportEye | [konstantint/PassportEye](https://github.com/konstantint/PassportEye) | MIT | 471 | — | 2026-11-22 | Push anteayer tras años de madurez. Parser de MRZ en Python, MIT. |
| zkpassport/circuits | [zkpassport/circuits](https://github.com/zkpassport/circuits) | Apache-2.0 | 94 | — | 2026-11-18 | Pruebas de atributo de pasaporte sin revelar el documento. El único mecanismo medido que permite "verificar sin almacenar". |
| passport-zk-circuits | [rarimo/passport-zk-circuits](https://github.com/rarimo/passport-zk-circuits) | MIT | 94 | — | 2026-11-05 | Mismo problema, bajo MIT. Dos implementaciones independientes con 94★ cada una: el segmento ZK-identidad tiene competencia real, no un único proyecto.|

**Observación del ciclo — el espejo de la observación anterior.** El 2026-11-21 esta KB
registró que *de los agentes nuevos con tracción, ninguno reserva*. Hoy, mirando un plano
distinto: **de todo lo que sí tiene código permisivo y vivo en travel, nada decide.** Los
repos de identidad leen el documento (NFC, MRZ) y prueban atributos (ZK), pero **ninguno
responde "¿este viajero puede entrar a este país?"**. Igual que en el pago, el open source
llega hasta el borde de la decisión y se detiene. La diferencia es que acá el borde no lo
puso la desconfianza del consumidor: lo puso que la regla de admisión es un contrato
comercial (Timatic) y una competencia soberana.

**Trampa de keyword re-medida, y empeoró.** La consulta
`travel OR trip OR itinerary OR hotel OR flight created:>2026-10-01 stars:>=25` devuelve hoy
25 repos y **ninguno es de la industria travel**: un simulador de vuelo vibe-codeado (367★),
una guía de leveling de WoW (351★), un fix de rendimiento de Oblivion (507★), geolocalización
Doppler de ADS-B (696★), arte de drones y un proxy. Novedad de este ciclo: **ahora contamina
también el boom de tooling agentic** — `scasella/claude-flightdeck` (339★, un dashboard para
Claude Code) y `globalmpc/vibe-preflight` (74★, un chequeo pre-deploy) entran en los primeros
puestos por las palabras *flight* y *preflight*. La contaminación de keyword no es estática:
crece con cada moda que tome prestado el vocabulario de la aviación.

---

## 2026-11-21

Lo nuevo de las últimas semanas. Todas las filas verificadas hoy por `git ls-remote` +
`search/repositories`.

| Nombre | Repo | Licencia | Stars | Creado | Último push | Qué cambió |
|--------|------|----------|-------|--------|-------------|------------|
| jianhao-travel-planner | [awangwang123/jianhao-travel-planner](https://github.com/awangwang123/jianhao-travel-planner) | MIT | 449 | 2026-09-23 | 2026-11-16 | 449★ en dos meses. Skill de itinerario con verificación cruzada multi-fuente — vende la *verificabilidad*, no la generación. Señal fuerte de APAC. |
| travel-plan-viz | [zexuanw958-svg/travel-plan-viz](https://github.com/zexuanw958-svg/travel-plan-viz) | MIT | 415 | 2026-06-13 | 2026-11-19 | Entrega el itinerario como HTML offline de un archivo. El problema que resuelve es "el viajero no tiene señal", no "el LLM no sabe planificar". |
| Tourmind Booking Skills | [tourmind-com/Tourmind-Booking-Skills](https://github.com/tourmind-com/Tourmind-Booking-Skills) | MIT | 2414 | — | 2026-11-20 | Un proveedor B2B publicando sus propias agent skills de booking bajo MIT. Patrón nuevo: el inventario llega como skill, no como API. |
| travel-agent (browser) | [Prism-Shadow/travel-agent](https://github.com/Prism-Shadow/travel-agent) | Apache-2.0 | 52 | 2026-08-31 | 2026-09-08 | Opera sitios reales en el browser y **se detiene en la página de pago**. Reconoce el límite real: se puede navegar, no comprar. |
| personalized-travel-guide-skill | [TokenHungryMash/personalized-travel-guide-skill](https://github.com/TokenHungryMash/personalized-travel-guide-skill) | MIT | 81 | 2026-09-04 | 2026-11-13 | Genera el manual de viaje como web mobile. Mismo patrón que travel-plan-viz: el valor está en el artefacto entregado. |
| trip-planner-skill | [skywain/trip-planner-skill](https://github.com/skywain/trip-planner-skill) | MIT | 51 | 2026-08-15 | 2026-10-10 | Portabilidad explícita entre Claude Code, Codex, Gemini CLI, Cursor y Copilot. La neutralidad de runtime empieza a ser un feature vendible. |
| RollingGo Hotel MCP (Global) | [RollingGo-AI/RollingGo-Hotel-MCP-Global](https://github.com/RollingGo-AI/RollingGo-Hotel-MCP-Global) | MIT | 90 | 2026-08-05 | 2026-11-19 | 2M+ hoteles a tarifa mayorista vía MCP. **Es el sucesor renombrado de `DIDA-AI/Dida-hotel-MCP-CN`**, que figura en la historia de abajo y hoy está muerto. |
| viajante | [felipebasurto/viajante](https://github.com/felipebasurto/viajante) | MIT | 60 | 2026-08-10 | 2026-11-19 | Búsqueda de vuelo+hotel para terminal/Python/asistentes. |
| OTAIP | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | Apache-2.0 | 47 | — | 2026-11-21 | Push hoy mismo. Sigue siendo chico (47★, no ~550★ como registraron ciclos previos) pero es el único intento de plataforma de orquestación específica de travel. |

**Observación del ciclo:** de los agentes nuevos con tracción, **ninguno reserva**. Planifican,
verifican, renderizan y buscan. El que más se acerca (`Prism-Shadow/travel-agent`) se detiene
deliberadamente en el pago. La capacidad escasa no es el agente — es el acceso tipado y
transaccional al inventario.

**Trampa de keyword medida hoy:** la consulta `travel OR trip OR hotel OR flight created:>2026-10-15 stars:>=15`
devuelve 48 repos, y los de arriba son un simulador de vuelo (`Rolandjg/fableflight`, 359★), un
mod de Oblivion (508★), una herramienta de geolocalización Doppler de ADS-B (684★), un proxy
(`SukkaW/hikyaku`, 115★) y arte generativo de drones. **Ninguno es travel.** Lo mismo con
"time travel for AI agents" (`OrcaReplay`, 1070★), que aparece primero en casi toda búsqueda de
"travel AI agent". Verificar que la fila pertenezca a la *industria*, no al *keyword*.

---

## 2026-07-02 *(historia — conservada, con auditoría al 2026-11-21)*

Estas filas las produjo un pipeline automático sin verificación. Se conservan porque la
historia es el valor del archivo, con el resultado de medirlas hoy.

| Nombre | Licencia registrada | Stars registrados | Estado 2026-11-21 |
|--------|--------------------|-------------------|-------------------|
| [voyant-travel/voyant](https://github.com/voyant-travel/voyant) | Apache-2.0 | 5 | ❌ **MUERTO** (`ls-remote` falla). Estaba listado **primero**. |
| [s6s8/provodnik.app](https://github.com/s6s8/provodnik.app) | ? | 0 | ❌ **MUERTO** |
| [UjjwalSaini07/Wander-Desk](https://github.com/UjjwalSaini07/Wander-Desk) | MIT | 1 | ✅ vivo |
| [liu-dongfang/flight-deal-finder-showcase](https://github.com/liu-dongfang/flight-deal-finder-showcase) | MIT | 0 | ✅ vivo |
| [DIDA-AI/Dida-hotel-MCP-CN](https://github.com/DIDA-AI/Dida-hotel-MCP-CN) | MIT | 0 | ❌ **MUERTO** — rebrandeado a `RollingGo-AI/RollingGo-hotel-MCP-CN` (61★, vivo). Un repo muerto puede ser una mudanza, no una desaparición. |
| [SilasUTK/siam-on-cloud](https://github.com/SilasUTK/siam-on-cloud) | ? | 0 | ❌ **MUERTO** |
| [PAC0119/staywisee](https://github.com/PAC0119/staywisee) | ? | 0 | ✅ vivo, sin licencia |
| [atlasforcn/startup-luggage-guardian](https://github.com/atlasforcn/startup-luggage-guardian) | ? | 0 | ✅ vivo, sin licencia |
| [thatskiff33/AlpineClubBookingsNZ](https://github.com/thatskiff33/AlpineClubBookingsNZ) | MIT | 3 | ✅ vivo |
| [jdpangilinan02/family-book](https://github.com/jdpangilinan02/family-book) | MIT | 0 | ❌ **MUERTO** — y nunca fue travel: era un árbol genealógico self-hosted. Colisión de keyword. |

**Auditoría: 5 de 10 filas están muertas hoy**, y al menos una (`family-book`) nunca perteneció
a la industria. Ocho de diez tenían 0–3 estrellas. Un pipeline que ordena por "trending" sin
piso de estrellas ni chequeo de dominio produce ruido con forma de datos.

---
*Append-only. No reescribir las secciones de arriba: agregar una nueva fechada.*
