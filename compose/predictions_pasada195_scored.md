# Cuaderno — pasada 195 (`travel`) — 2027-01-02

> **Commit aparte y POSTERIOR al de contenido.** Sobre sellado en `64644a3`, contenido en `94ef431`.
> **El sobre no se anotó:** `git diff 64644a3 -- compose/predictions_pasada195.md` → **0 bytes**
> (verificado antes de escribir esta línea).

## Marcador: 4 ACIERTO — 1 REFUTADA

| Cota | Pedía | Salió | Veredicto |
|---|---|---|---|
| `195-P1` el índice de capacidades | `[7,10]` de 10 candidatos recuperados | **10 de 10** | ✅ **ACIERTO** |
| `195-P2` los 79 `SIN DATO`, re-barridos | `[3,25]` con concesión | **0** | 🔴 **REFUTADA (pierna baja)** |
| `195-P3` las 35 filas `NINGUNO` | `[20,35]` que NO son concesiones | **21 de 35** | ✅ **ACIERTO** |
| `195-P4` los 22 pares heredados por HEAD | `[0,3]` que NO son renombrados | **0 de 22** | ✅ **ACIERTO** |
| `195-P5` des-duplicar los 651 cuerpos | `[560,640]` repositorios distintos | **571** | ✅ **ACIERTO** |

🔑🔑 **4 de 5 NO es un buen marcador aquí, y conviene decirlo antes que nada.** La 194 cerró con 2 de 5 y
lo llamó *«el mejor marcador que ha tenido esta KB en mucho tiempo»* porque **las tres refutadas salieron
por la pierna ALTA**, es decir, **el fenómeno era mayor de lo que el sobre se atrevió a predecir**.
**Aquí pasa lo contrario:**
- **`195-P2`, la única refutada, se predijo en el propio sobre**: *«`0–2` ⇒ … es el desenlace que espero,
  y decirlo antes es el precio de no mover el intervalo»*. **Una cota cuyo resultado se anuncia en el
  sobre no compra nada como predicción.** Lo que compró fue **la reproducción**, y eso es real pero es
  otra cosa.
- **Tres de los cuatro aciertos (`P3`, `P4`, `P5`) heredaron el intervalo de la nominación**, y la 194 ya
  había medido que **el intervalo heredado predice bien lo ya medido**. **Acertar con él confirma esa
  observación; no añade una.**
- **La única cota que medía algo nuevo con intervalo propio es `195-P1`, y salió en el extremo superior.**

⚖️ **El valor de esta pasada está fuera del marcador, y está en dos sitios: `195-G1`, que es PRE-SELLO, y
los cinco defectos.**

## Lo que cada cota compró

### 🔴🔴🔴 `195-G1` — el titular, y no es una cota: la nominación 2 llevaba dos pasadas contestada

La nominación 2 de la 194 pedía *«barriendo 20 grafías × 2 ramas sobre los 79, entre 3 y 25 resultan
tener concesión»* y se presentaba como **«la única nominación de la 193 que sigue intacta, y se dice»**.
Medido **antes de sellar**, **cero red**:

| Comprobación | Comando | Resultado |
|---|---|---|
| ¿Existe el instrumento? | `grafias193.sh:8` | **20 grafías** (`wc -w` → 20) **× 2 ramas** (`HEAD`, `master`) |
| ¿Sobre qué corrió? | `wc -l solo_fichero84.txt` | **84 slugs** |
| ¿Cubre a los 79? | intersección de conjuntos | **79**; **sin barrer: 0** |
| ¿Qué dio? | `grafias193.tsv` | **79 `NADA` + 5 `CONCEDE`** |
| ¿Los 79 `NADA` son los 79 `SIN DATO`? | igualdad de conjuntos en Python | **`True`** |
| ¿Y los 5 `CONCEDE`? | pertenencia | **ninguno está en `sin_dato`: son los 5 que SALIERON de la clase** |

⇒ **La respuesta sellada era `0 de 79`.** **Presupuesto que iba a consumir: ~3.160 sondas.**

🔑 **Y el filo, que es sobre la 194 y no sobre la 193:** la 194 **tenía la cláusula puesta**
(`Patrón 508`: *«antes de nominar una CAPACIDAD, `grep` el árbol»*) **y la aplicó a sus HALLAZGOS —
20 candidatos, 10 descartes— pero no a sus propias NOMINACIONES.**
⚖️ **El coste asimétrico es el argumento entero: re-descubrir un hallazgo cuesta un párrafo;
re-nominar una medida cuesta 3.160 sondas.** ⇒ **Nominación 1 de la 196.**

### ✅ `195-P1` — ACIERTO en 10 de 10, y el hallazgo es que la cota no era satisfacible como estaba escrita

`compose/INDICE.md` construido **enumerando los 883 instrumentos** del árbol, **no la lista de los 10**;
cada ruta y cada línea emitidas **comprobadas al construir** (`184-D1`: el constructor aborta si falta una).

🔑 **Lo que el índice destapó el primer día: los 10 candidatos de la 194 no son una población, son dos.**

| Clase | De los 10 | Clave | Dónde vive |
|---|---|---|---|
| **CAPACIDAD** | **4** (`C1`,`C2`,`C7`,`C12`) | la operación | `compose/**/*.py`, `*.sh` |
| **ENTIDAD** | **6** (`C3`,`C6`,`C8`,`C9`,`C10`,`C11`) | el nombre propio | los 8 ficheros de contenido |

**Un índice de instrumentos no puede recuperar un hecho sobre Canadá.** Con **sólo** la mitad de
capacidades —que es literalmente lo que la nominación pedía— **el techo era 4 de 10 y `[7,10]` era
inalcanzable.** **Se construyeron las dos mitades y se dice que la cota, tal como estaba redactada, no
era satisfacible.** (El sobre decía *«como mínimo»*, así que la segunda mitad cabe dentro de lo sellado.)

🔴 **Lo que hay que leer con el 10 de 10 al lado, y son dos cosas:**
1. **`195-D3`:** la **v1** del consultor devolvió **8 de 10**, y los dos fallos eran **suyos, no del
   índice**. **Con 8 la cota también salía ACIERTO** ⇒ **el marcador no habría delatado nada.**
2. ⚠️ **La columna *«se busca como»* la escribió una persona que ya conocía los 10 loci.** Es la
   superficie de consulta del índice y **es el punto débil de esta cota**. Lo mecánico y re-ejecutable es
   **de dónde sale cada entrada**; lo humano es **con qué palabras se pregunta**. **Se declara.**

### 🔴 `195-P2` — REFUTADA en 0, exactamente como decía el sobre

| Población | `CONCEDE` | Tasa |
|---|---|---|
| 193 (`grafias193.tsv`) | **0 de 79** | 0,0 % |
| **195 (`grafias195.tsv`, `FIN n=79`)** | **0 de 79** | **0,0 %** |

**Diferencia 0,0 puntos**, muy por debajo del umbral de 3 que el sobre selló ⇒ **la medida de concesión
de esta KB no caduca en dos pasadas.** Controles `CTL+` 200 / `CTL-` 404 en la misma corrida; instrumento
copia literal con **sólo entrada y ruta de salida cambiadas** (`diff` publicado, `193-D7`).
⚖️ **Lo que compró: la reproducción. Ahora se sabe que el `0` de la 193 no fue un mal día de red, y la
línea queda CERRADA en vez de re-nominada por cuarta vez.**

### ✅ `195-P3` — ACIERTO en 21 de 35, y el veredicto sobrevivió a DOS arreglos del clasificador

| Clase | Filas | ¿Pertenece? |
|---|---|---|
| `CONCESION_REAL` | 7 | ✅ |
| `CONCESION_REAL_ODBL` | 2 | ✅ |
| `CONCESION_REAL_ELASTIC` | 2 | ✅ |
| `DEDICACION_DOMINIO_PUBLICO` | 2 | ✅ |
| `CONCESION_REAL_SUSTAINABLE` | 1 | ✅ |
| `404_ALMACENADO` | **4** | 🔴 |
| `AVISO_COPYRIGHT` | 4 | 🔴 |
| `SIN_CLAUSULA_DE_PERMISO` | 4 | 🔴 |
| `MANIFIESTO` | 4 | 🔴 |
| `PARAMETROS_PLANTILLA` | 3 | 🔴 |
| `README` | 1 | 🔴 |
| `NOTICE` | 1 | 🔴 |

**Ninguna clase pasa del 50 %** (la mayor, `CONCESION_REAL`, **20,0 %**) ⇒ **el guardia de dominancia que
el sobre declaró no llegó a disparar, pero estaba puesto antes de medir** (`193-D6`), **como en `194-P5`.**
🔑 **El hallazgo que más vale no es el 21: es que `yealexchen_flyai` —el slug más citado del catálogo,
259 apariciones— tiene como «licencia» almacenada el cuerpo `404: Not Found` de 14 B.**
⚠️ **Las dos clases (404 almacenado, parámetros de plantilla) YA estaban en la KB y se citaron con
`fichero:línea` en vez de re-anunciarse** (`193-D3`). **Lo nuevo es el recuento y de quién es el cuerpo.**

### ✅ `195-P4` — ACIERTO en 0 de 22, y es el resultado que uno quiere y nunca celebra

**88 sondas** (44 extremos × 2, `187-D3`), **positivo y negativo en la misma corrida**, **el positivo
re-verificado antes de usarse**. **Los 22 dan HEAD idéntico.**
⚖️ **Acota a la 194:** su *«el mapa de la 192 estaba incompleto»* era cierto **en el sentido de faltaban
pares**, no en el de **los que había estaban mal**. **Un canal independiente confirmó la herencia.**

### ✅ `195-P5` — ACIERTO en 571, con los cuatro ejes declarados

**651 → 571 repositorios. 80 ficheros sobrantes en 75 repositorios**, **ninguno dominante** (el mayor,
**2,5 %** de los sobrantes). Control de monotonía dentro del instrumento: el normalizador ensanchado da
**566 ≤ 571** ✅. ⚠️ **`Patrón 509`:** la 194 midió *«4 duplicados»* **sobre 39 filas**; esto es **75 sobre
651**. **Alcance distinto ⇒ no se comparan como serie temporal, y se dice.**

## Cinco defectos, y TRES fabricaron un número antes de que nadie mirara el dato

| Id | Defecto | Coste real |
|---|---|---|
| **`195-D1`** | La regla de pertenencia **SELLADA** decía *«otorga permisos a un tercero»* y **deja fuera la DEDICACIÓN AL DOMINIO PÚBLICO** (Unlicense, CC0): no concede, **renuncia** | 🔑 **Lo cazó el CONTROL POSITIVO, antes de contar un solo dato** — el único de los cinco que cazó un control, **y fue el positivo, no el negativo** (`189-D1` pagando). **Y el ensanche BAJÓ el número puntuado de 25 a 21: el arreglo hizo la cota MÁS DIFÍCIL, así que no pudo ser interesado.** La monotonía, por una vez, fue garantía de honestidad y no sólo de corrección |
| **`195-D2`** | La rama ensanchada clasificó la **ODbL** (25 kB de copyleft de base de datos con *share-alike*) como **«dominio público»**, por el vocabulario de su **PREÁMBULO** | **El error INVERSO de `89-D3` de `retail`**, que llamó PROPIETARIA a la OpenLDAP por un *«All rights reserved»* de estilo BSD. **La misma lección, comprada por la puerta contraria 106 pasadas después.** Arreglado resolviendo **la FAMILIA NOMBRADA primero**. **Veredicto sin cambio (21 → 21); el desglose, entero** |
| **`195-D3`** | El consultor del índice usaba **igualdad exacta** en entidades y **primer-match-gana** en capacidades, y **fabricó 2 fallos sobre un índice que tenía la entrada correcta** | 🔑 **Devolvía 8 de 10 y 8 TAMBIÉN era ACIERTO.** **Un marcador favorable habría certificado como buena la pieza que las próximas pasadas van a usar a diario.** Cazado por auditar los extremos (`184-D3`), no por el marcador ⇒ `Patrón 516` |
| **`195-D4`** | `grep --include` escrito **DESPUÉS** de los directorios: GNU grep lo trata como fichero inexistente, **avisa por `stderr` y barre el árbol entero** | **Infló TODOS los recuentos de novedad del canal mandado**: `372,6` leyó **228** donde son **47 ficheros**; `Perú`, **515**. 🔴 **Y esos recuentos eran exactamente el criterio para decidir si un hecho era nuevo.** Cazado por **mirar un número inverosímil** |
| **`195-D5`** | 🔑 **El más instructivo: filtro anti-ruido con `re.match(r'^(…\|\d+\|…)')` —sin `$`— descartaba TODO owner que EMPEZARA por dígito** (`0xszilard`, `0chu0`, `1sdv`, `1216-dev`) | **El descarte es indistinguible de «ese nombre no se cita NUNCA»**, y así llegó a la tabla de deriva: *«1 de 22 nombres vivos no aparece ni una vez»* **sobre un nombre citado 14 veces**, que habría sido **el titular** porque un cero es la celda que más se mira. Arreglado con `^…$`: **5.000 → 5.081 entradas, +81 slugs, monotonía en la dirección posible** ⇒ `Patrón 517`. **Familia de `89-D6`** (`[^\n]` leído como *«cualquier carácter menos salto»*) |

🔑 **La lección nueva de esta pasada, que no estaba en la KB:** **un defecto que no mueve el veredicto es
el que ningún marcador puede cazar.** `195-D3` dejaba la cota en ACIERTO con la pieza rota dentro.
⇒ **cláusula de sellado para la 196: auditar los extremos y todo `0`/`SIN ENTRADA`/`ninguno` también —
sobre todo— cuando el veredicto sale a favor.**
⚖️ **Y el patrón de las tres pasadas anteriores se repite por sexta vez: tres de los cinco defectos los
cazó MIRAR EL DATO.** `195-D2` lo delató una ODbL de 25 kB etiquetada «dominio público»; `195-D4`, un
228 donde cabían 47; `195-D5`, un cero absurdo. **Ninguno lo cazó un control.**

## Lo que la inteligencia compró, medido por primera vez a nivel de HECHO

| Medida | Valor |
|---|---|
| Consultas mandadas corridas | **8 de 8**, año **calculado** (2027) |
| Hechos candidatos | **14** |
| Ya presentes en la KB (descartados por el `grep` del índice) | **13** |
| **Hechos nuevos** | **1** — el techo sancionador del Reglamento (UE) 2024/1689 (**35 M€ / 7 %**) |
| Estado de ese hecho | ⚠️ **[sin verificar]** — blog de sector, **fuente primaria inalcanzable** |
| Filas de agente nuevas | **0 — sexta pasada, y se escribe el cero** |

⇒ `Patrón 515`: **el canal no está roto, está SATURADO para este dominio.** **Cinco pasadas medían «0
filas», que es un numerador sin denominador. Ésta tiene los dos.**
⚖️ **Y sigue sirviendo para CONFIRMAR:** esta pasada confirmó con fuente independiente **la colisión de
mil de LATAM** (`372,6 M$` de IA en turismo contra `372.000 M$` de turismo entero) y, por sexta vez, que
**no existe un ERP/CRM de viaje permisivo**.

## Serie de ruido

| Medida | Valor |
|---|---|
| Campo `travel` en `rotation.json` | **23** |
| `noise_series_next` (contador de `retail`) | **515** |
| Máximo local **POR ETIQUETA** | **#486** |
| Publicado | **#487–#494** |

**Décima pasada que la trampa se evita por no leer el campo a secas** (`144-D6`): el campo dice **23** y
el máximo real por etiqueta es **#486** — **463 ids por debajo**. 🔴 **Y la regla literal de `retail`
—`max(noise_series_next, máximo local) + 1`— daría `#516` e importaría a `travel` el contador de
`retail`**, que es lo que `noise_series_semantics` prohíbe. **El sobre comparte id con `agents/top.md`
(#487)**, igual que la 194 con el #479 y la 193 con el #471.

## 🔴 `195-G2` y `195-G3` — dos huecos que no se puntúan

- **`195-G2`:** **la 194 se contradice a sí misma.** Su cuaderno marca **«10 de 20»** y lista **10 filas**;
  su nominación 1 dice **«9 de 20»** y **«entre 7 y 10 de los 10»** en la misma frase. **El 10 es el
  correcto** (la tabla se cuenta) y **el denominador de `195-P1` se declaró como 10 antes de medir.**
- **`195-G3`:** **la rotación, DECIMOQUINTA pasada consecutiva de `travel`.** `next: 6`,
  `last_updated: 2026-12-28`, `last_industry: retail`, **sin cambio desde la 181**. Rama de esta sesión:
  **`claude/ecstatic-mccarthy-g3fsn0`** ⇒ **cuarta confirmación de que cada sesión recibe una rama
  nueva** (`z1gobw` 194, `tzmu15` 193, `tm9heo` 192). ⚖️ **`gmilano/travel-kb` acepta el empuje a `main`:
  el bloqueo es de `globant-kb`.** **No se declara arreglado.**

## Higiene

- **Instrumentos** en `compose/code/p195-{indice,grafias,cuerpo,alias}/`, **los cuatro declarados
  EXISTEN** (`ls`, `184-D1`), **los once arrancando con `cd "$(git rev-parse --show-toplevel)"`**
  (`191-D5`, verificado con un `grep -l` sobre todos), `</dev/null` en los bucles de red (`191-D4`) y
  `pgrep -f` antes de los dos barridos (`191-D3`).
- 🔑 **`193-D7` respetado y VERIFICADO:** `git status --porcelain` sobre `p193-concesion`, `p194-cuerpo`,
  `p194-alias`, `p192-renombrados` y `p169-cabecera` **sale vacío**. Los dos instrumentos heredados se
  copiaron cambiando **sólo entrada y ruta de salida**, con el `diff` publicado.
- **`193-D8` respetado:** la salida del barrido **no se consumió hasta leer `FIN n=79` en su log.**
- **`192-D6` / `193-D5`:** `repo()` y el canal `CABECERA` **copiados literalmente**; lo único que esta
  pasada añadió fue **alcance** (651 cuerpos en vez de 39 filas) y **ramas nuevas de salida**.
- **Controles positivo y negativo en la misma corrida** en los **cuatro** instrumentos que alimentan un
  recuento (`189-D1`), **el positivo verificado antes de usarse** (`Patrón 488`). **Y uno de ellos
  REVENTÓ y por eso existe `195-D1`.**
- **Cero filas de ejemplo y cero relleno.** **93 filas de tabla nuevas, 14 cabeceras, 14 separadores
  inmediatos, 0 cabeceras dejadas como dato** (verificado sobre el `git diff`, no a ojo).
- **+763 líneas / −0 en los ocho ficheros de contenido.** 🔑 **CERO deleciones en los ocho**, verificado
  con `git diff --numstat`.
- **Vocabulario de región cerrado**: cuatro `###`, **sin `### Global`** (`grep -c` → `0`, **y sale con
  código 1 al contar 0**, `89-D1`). **Contador ANCLADO: 67 por región, las cuatro iguales.** ⚠️ **La
  forma laxa da 87/88/88/88 porque admite la convención vieja `### Añadido pasada NN — <región>:`: son
  dos unidades de conteo y se declara cuál se usa** (`Patrón 509`).
- 🔴 **Límite de entorno, re-sondado hoy, con un dominio MÁS que la 194:** `gh api repos/{slug}` **403**;
  `curl -sI` → **`HTTP/1.1 200 Connection Established`** sobre un 404 conocido (**citado, no declarado
  como hallazgo: `139-P7` / `Patrón 305`, de hace 56 pasadas**); **y 403 del proxy en
  `eur-lex.europa.eu`, `digital-strategy.ec.europa.eu` y ahora `artificialintelligenceact.eu`** — **el
  tercero NO es institucional.** ✅ **Funcionan:** `gh api -X GET search/repositories`,
  `raw.githubusercontent.com` y **`git ls-remote`, que no consume cuota de `gh`.**
- 🔴 **Fuente europea peor que la de la 193 y la 194, y se declara:** el único hecho nuevo de la pasada
  **viene de un blog de feria**. **La 193 tuvo fuentes oficiales francesas; ésta no tiene ninguna.**
