# Cuaderno — pasada 198 (`travel`) — 2027-01-02

> **Commit aparte y POSTERIOR al de contenido.** Sobre sellado en `2712307`, contenido en `14a374a`.
> **El sobre no se anotó:** `git diff 2712307 -- compose/predictions_pasada198.md` → **0 bytes**
> (verificado antes de escribir el commit de contenido).

## Marcador: 4 ACIERTO — 2 REFUTADA

| Cota | Pedía | Salió | Veredicto |
|---|---|---|---|
| `198-P1` reparar las citas de desfase constante | `[120,210]` de 305 | **110** | 🔴 **REFUTADA** (pierna baja) |
| `198-P2` huérfanas por CONTENIDO de fila | `= 0` grupos **y** MAPA `= 142` | **0 y 142** | ✅ **ACIERTO** |
| `198-P3` colapsar 5 claves de rama + `re.I` | `== 559` | **559** | ✅ **ACIERTO** (exacto) |
| `198-P4` `head -1` en el comparador de HEAD | `[1,6]` pares cambian | **0** | 🔴 **REFUTADA** (pierna baja) |
| `198-P5` instrumento que comprueba el `README` | `46 / 0 / 5` exactos | **46 / 0 / 5** | ✅ **ACIERTO** (sin holgura) |
| `198-P6` contaminación del canal mandado | `[1,4]` slugs desmentidos | **3** adjudicados (bruto **8**) | ✅ **ACIERTO** |

🔑 **4 de 6, y por una vez el reparto es el bueno: las DOS refutadas compran más que tres de los
cuatro aciertos.** `198-P1` se refutó **contra la aritmética de la cifra que la generó** y de paso
reparó 196 citas; `198-P4` se refutó **hacia la buena noticia** y descartó el trabajo caro.
⚖️ **De los cuatro aciertos, dos caen en el borde EXACTO (`P3` en 559, `P5` en los tres valores) y
uno sólo es acierto DESPUÉS de adjudicar a mano (`P6`: bruto 8 ⇒ REFUTADA; adjudicado 3 ⇒ ACIERTO).**

## Lo que cada cota compró

### 🥇🥇🥇 `198-P1` — REFUTADA en 110, y es el titular: la avería barata era barata de verdad

| Medida | Antes | Después de reparar | Tras escribir esta pasada |
|---|---|---|---|
| `NO_SOPORTADA` APENDA | **306** | **110** | **112** |
| `SOPORTADA` APENDA | 236 | **432** | 439 |
| evaluables APENDA | 542 | 542 | 551 |
| **% rotas APENDA** | **56,5 %** | **20,3 %** | **20,3 %** |

**196 citas reescritas** en 189 líneas de 8 ficheros. Desfase hallado: **+3 → 106 (54,1 %)**,
**+1 → 65 (33,2 %)**, +2 → 15, +4 → 4, +5 → 1, negativos → 5.

🔴 **La lectura sellada de la pierna baja NO se cumple.** El sobre decía *«< 120 ⇒ algo casa por
azar; hay que estrechar el token»*. Medido: **10 de 10** reparaciones correctas en muestra
determinista, longitud **mediana** del token **20 caracteres**, **140 de 196** con token ≥ 15, y
sólo **15 de 196 (7,7 %)** con token ≤ 8. **La causa es aritmética** ⇒ `Patrón 526`:
`Patrón 521` midió **63,8 % dentro de ±4**, y `305 × (1 − 0,638) = 110,4` **cae FUERA de
`[120,210]`**. **El intervalo contradecía la medida de la que se dedujo, desde que se escribió.**

⚠️ **`198-D5`, declarado antes de puntuar:** la línea base publicada por la 197 es **305 de 537**,
pero la copia **LITERAL** de `soporte197.py` corrida hoy devuelve **306 de 542** — porque **la 197
midió ANTES de escribir sus propias ~941 líneas**. Se puntúa contra el intervalo sellado, y se
dice que el denominador se movió. **Esta pasada no repite el error: re-midió DESPUÉS de escribir
(112 de 551) y publica los dos números.**

### ✅ `198-P2` — ACIERTO en 0, y se apoya en una frase que esta misma pasada refutó

**0 grupos huérfanos, MAPA = 142** (guardia sellada intacta). Las 2 filas que sobrevivían a la
prueba de cabecera se descartan porque **la propia fila declara la ausencia**.

🔴 **Y la incomodidad, que va en el fichero y no sólo aquí:** la fila que permite el descarte,
`agents/top.md:13482`, dice *«NO EXISTE … **ninguna rama resuelve**»* — y **`HEAD` RESUELVE**.
**La cota se cierra apoyándose en una glosa falsa.** No se retira la fila: hacerlo sin re-medir
las 292 citas sería mover la portería en la dirección contraria ⇒ **nominación 1 de la 199**.

🔴 **Precisión declarada FUERA de la compuerta** (`Patrón 529`): sobre las **9.288** filas de tabla
del alcance el detector señala **104**, y adjudicando 12 a mano salen **3 (25,0 %)**. Entre los
falsos positivos, *«no existe fichero de licencia»* (el FICHERO, no el repo), *«no existe permiso
válido»* (un visado), *«No existe. Es el entregable.»* y 🔴 **una CABECERA DE TABLA**
(`repos/foundations.md:13929` = `| Retirado | Citas | Vivo | Citas |`).

### ✅ `198-P3` — ACIERTO en 559 exactos, con la conciliación aserida en el código

**5 claves FUNDEN, 3 sólo RENOMBRAN, `564 − 5 = 559`.** La nominación acertó el número **por la
razón correcta**: predijo que las 5 hermanas de rama funden y que las 2 claves en minúscula no.
**`repo()` copiada LITERAL y CORRIDA** (564 reproducido en la misma corrida); el arreglo en
**`repo_v2()`**, copia nueva y versionada, **sin sobrescribir las cuatro** (`192-D6`).
**El colapso usa una PRUEBA DE HERMANA, no una lista de ramas**, porque ampliar la alternación con
`dev|develop|dev-2.x|20.0` habría sido ajustar el instrumento al resultado.

🔴 **Frontera derecha, instanciada:** `Kamra-PMS_kamra-pms__develop` **conserva el sufijo tras el
arreglo** porque no hay canónica; el método no canoniza cuando **ninguna** de las dos grafías lo es.
**Y esa clave no estaba en la lista de 7 de la nominación: la encontró el instrumento.**

### 🔴 `198-P4` — REFUTADA en 0, y el sobre había declarado que 0 es la BUENA noticia

**El mecanismo es real y está reproducido en la misma corrida:** `odoo/odoo` devuelve **3 líneas**
(`1a8b729f0a4d 6855f3909d5d 6855f3909d5d` sin recortar) frente a **1** de `valhalla/valhalla`.
**Los 44 slugs de los 22 pares devuelven 1 línea cada uno**, así que las dos lecturas coinciden.
⚖️ **Las 17 sondas sin recortar siguen siendo un defecto que arreglar, pero ya no hay que
re-auditar el mapa de renombres publicado, que era el riesgo caro. Una cota que descarta trabajo
vale tanto como una que lo encuentra.**
**Economía de red declarada:** con y sin `| head -1` son **dos lecturas de la MISMA salida** ⇒
**49 sondas** (presupuesto sellado ≤ 50), `pgrep` antes, `</dev/null` en el bucle.

### ✅ `198-P5` — ACIERTO en 46 / 0 / 5, y la auditoría del extremo da el segundo titular

**El truco de medida resuelve un límite que la 197 declaró irresoluble:** sin historia (`--depth 1`),
**el `README` es su propio registro** porque prepende y no borra ⇒
`desfase(N) = N − max{bloque < N} − 1`.

| Tramo 140–197 | Valor |
|---|---|
| Pasadas | **58** |
| Con bloque | **6** (140, 142, 143, 190, 191, 197) |
| **Sin bloque** | 🔴 **52 (89,7 %)** |
| Rachas | **3**: `141` (1), `144–189` (**46**), `192–196` (5) |

🔑 **«La costumbre falló dos veces» es lo que se MIDIÓ dos veces. Prepender es la excepción.**

### ✅ `198-P6` — ACIERTO en 3 adjudicados, REFUTADA en 8 brutos

**8 señalados · 3 reales · precisión 37,5 %.** Se puntúa sobre disparos **adjudicados a mano**
(`190-P1`). Los 5 falsos positivos, con su causa, en `compose/code/p198-canal/adjudicado198.tsv`:
`apache/ofbiz` (un **contrafactual** citado), `odoo/odoo` (una **afirmación de mercado** citada),
`TelivityAI/otaip` y `All-Hands-AI/OpenHands` (el **422** de la API sobre repos que existen),
`Azure-Samples/azure-ai-travel-agents` (la KB lo **afirma**, desmiente otro slug).

## Seis defectos, y CUATRO son la misma lección en cuatro costuras

| Id | Defecto | Coste real |
|---|---|---|
| **`198-D1`** | El rótulo `FUNDE` de `dedup198.py` era `a in UNIV`, **cierto POR CONSTRUCCIÓN** (`a = repo(n)`) | 🔴 **Rotuló «FUNDE (−1)» las 8 claves cambiadas cuando funden 5.** **El número de la cota era correcto y el reparto que lo explicaba, falso** — un lector que comprobara la cota habría pasado. Cazado por la auditoría del extremo **con el veredicto ya a favor** (`Patrón 516`) ⇒ `Patrón 527` |
| **`198-D2`** | El vocabulario de `198-P6` incluía **`\b422\b`** | 🔴 **3 de los 5 falsos positivos.** `search/repositories` devuelve 422 sobre repos que **sí existen**, y **esta misma KB lo tiene catalogado**: el detector heredó el fallo de la fuente **con la autoridad del dato** ⇒ `Patrón 528` |
| **`198-D3`** | Mi propio comprobador de `191-D5` buscaba la **cadena de shell** `git rev-parse --show-toplevel` | 🔴 **Marcó 5 de 6 instrumentos limpios como defectuosos** (usan `subprocess.run(['git','rev-parse',…])`), y la segunda versión aún marcaba 1 (comillas **dobles**). **Tres versiones: 5 → 1 → 0.** **Espejo exacto de la 197**, que marcó 5 limpios como rotos por mirar sólo `head -8` ⇒ `Patrón 523`, cuarta vez en esta pasada |
| **`198-D4`** | El intervalo `[120,210]` de la nominación 1 **contradecía** el 63,8 % del que se dedujo | 🔴 **Una cota perdible por una razón que no existía.** La refutación no informa del mundo: informa de la aritmética del sobre ⇒ `Patrón 526` |
| **`198-D5`** | Línea base heredada **305/537** frente a **306/542** medido hoy | ⚠️ **La 197 midió antes de escribir sus propias 941 líneas.** Coste pequeño y declarado; se puntúa contra el intervalo sellado. **Corregido en esta pasada midiendo también DESPUÉS** |
| **`198-D6`** | Un script de adjudicación nombró un contador `re`, **tapando el módulo `re`** | ✅ **Coste cero: reventó con `AttributeError` en la primera llamada.** Se registra porque **el modo de fallo silencioso del mismo error sería un número equivocado**, no una traza |

🔑 **La lección de la pasada, medida en CUATRO costuras independientes: `Patrón 523` no era una
anécdota de la 197.** `198-P6` 8→3 (37,5 %), `198-P2` 104→3 de 12 (25,0 %), `198-D1` 8→5 (62,5 %),
`198-D3` 5→1→0. **Cada afinado partió el número, y en `198-P6` el afinado CAMBIÓ EL VEREDICTO.**

## Lo que la inteligencia compró, con denominador en los DOS ejes

| Medida | Valor |
|---|---|
| Consultas mandadas corridas | **8 de 8**, año **calculado** (2027) |
| Slugs distintos devueltos | **23** |
| **Ya en el índice** | 🔴 **23 de 23 (100,0 %)** |
| Filas de agente nuevas | **0 — NOVENA pasada, y se escribe el cero** |
| Hechos candidatos | **20** |
| Ya presentes (descartados con `fichero:línea`) | **20 (100,0 %)** |
| **Hechos nuevos** | 🔴 **0 — primera vez; la 197 cerró en 1 de 11 y la 196 en 1 de 20** |

🔴 **El canal sigue CONTAMINADO, tercera pasada en vivo:** posición 1 de la primera consulta es
otra vez `yealexchen/flyai` como *«fully open source under the MIT license»*.

### 🔴 `198-G2` — el titular que NO se publicó, y es el resultado más útil de la pasada

Auditando `198-P4` se midió que **`ls-remote` sobre `yealexchen/flyai` RESUELVE** (hash estable en
3 sondeos) contra **292 citas que lo tienen por inexistente**, y el **control negativo** confirmó
que la sonda es buena (`gmilano/este-repo-no-existe-198`, `pydevcasts/travelai` y
`phptravels/phptravels` dan `rc=128`; `valhalla/valhalla` da `rc=0`). **Iba a ser la portada.**

**`Patrón 520` / `193-D3` lo impidió:** el `grep` previo devuelve **322 apariciones** de
`alibaba-flyai/flyai`, y la KB ya tenía publicado **todo** lo medido — existencia, `"private":
true`, ausencia de fichero de licencia en `main`, `422`, **16★**, `2026-04-01`, **699 B sin campo
`license`**, **y el propio par de renombrado** (`agents/top.md:4259`, `:4490`,
`compose/code/p192-renombrados/correcciones192.tsv:7`).

🔑 **Hacen falta LOS DOS y ninguno sustituye al otro: el control negativo demostró que la sonda era
buena, y el `grep` demostró que el hallazgo no era nuevo.** Lo que queda es más pequeño y más
incómodo: **la glosa *«ninguna rama resuelve»* es falsa y convive con el registro correcto en el
mismo fichero** ⇒ nominación 1 de la 199.

## Serie de ruido

| Medida | Valor |
|---|---|
| Campo `travel` en `rotation.json` | **23** |
| `noise_series_next` (contador de `retail`) | **515** |
| Máximo local **POR ETIQUETA** (`grep -rhoE 'Serie de ruido #[0-9]+'`) | **#510** |
| Máximo por **token desnudo** (contaminado) | **#1904** |
| Publicado | **#511–#518** |

**Decimotercera pasada que la trampa se evita por no leer el campo a secas** (`144-D6`): el campo
dice **23** y el máximo real es **#510** — **487 ids por debajo**. 🔴 **Y el recuento por token
desnudo da #1904 porque `agents/trending.md` contiene `#526 (1/10)`, una FECHA del BSI**: contar
`#NNN` sin la etiqueta habría saltado 1.386 ids. **La regla literal de `retail`
—`max(noise_series_next, máximo local) + 1`— daría `#516` e importaría el contador de `retail`**,
que `noise_series_semantics` prohíbe. **El sobre comparte id con `agents/top.md` (#511)**, igual
que la 197 con el #503.

## 🔴 `198-G1` y `198-G3`

- **`198-G1` (no puntúa): esta pasada ha SATURADO el grupo PREPENDE con su propio prepend.**
  Antes: **73 de 74 (98,6 %)**. Después de prepender 63 y 51 líneas a los dos `trending.md`:
  **74 de 74 (100,0 %)**. **La última cita que sobrevivía hacia esos ficheros la rompió esta
  pasada**, que es exactamente lo que `Patrón 518` predice y lo que la 197 ya había escrito de sí
  misma. **Se publica en el cuaderno porque el sobre dejó PREPENDE fuera de cota: no se puede
  cobrar como hallazgo, pero callarlo sería peor.**
- **`198-G3` (no puntúa): la rotación, DECIMOCTAVA pasada consecutiva de `travel`.** `origin/main`
  de `gmilano/globant-kb` sigue en **`next: 6`**, `last_updated: 2026-12-28`,
  `last_industry: retail`, **sin cambio desde la 181**. Rama de esta sesión:
  **`claude/ecstatic-mccarthy-bxeu5p`**, distinta de `xemuh8` (197), `mwg5lw` (196), `g3fsn0`
  (195), `z1gobw` (194), `tzmu15` (193) y `tm9heo` (192) ⇒ **séptima confirmación de que cada
  sesión recibe una rama nueva.** ⚖️ **`gmilano/travel-kb` acepta el empuje a `main`: el bloqueo
  es de `globant-kb`.** **No se declara arreglado.**

## Higiene

- **Instrumentos** en `compose/code/p198-{citas,metrica,andamiaje,readme,renombrados,canal}/`, **los
  seis declarados EXISTEN** (`ls`, `184-D1`); **los 5 `.py` y el `.sh` arrancan con `cd` al
  toplevel** (`191-D5`, verificado tras **tres** versiones del comprobador, ver `198-D3`); **los 14
  logs llevan `FIN`** (`193-D8`).
- 🔑 **`192-D6` respetado y VERIFICADO:** `soporte198.py` es **copia LITERAL** de `soporte197.py`
  (`diff` **VACÍO**, publicado) y se CORRIÓ para reproducir la línea base; `repo()` copiada
  **LITERAL** en `dedup198.py` junto al `repo_v2()` nuevo; `verifica198.py` cambia **sólo** la
  prueba de contenido. **Ningún instrumento heredado se corrió sobre el `OUT` de su dueño**
  (`193-D7`).
- **Controles positivo y negativo ESCRITOS A MANO y en la misma corrida** (`189-D1`, `196-D1`) en
  los **seis** instrumentos que alimentan un recuento; los positivos **verificados contra la
  población antes de usarse** (`Patrón 488`). **El control negativo de `198-G2`
  (`gmilano/este-repo-no-existe-198`) es lo único que permitió creer la sonda que contradecía 292
  citas.**
- **Cero filas de ejemplo y cero relleno.** **213 filas de tabla nuevas, 9 cabeceras con su
  separador inmediato, 0 cabeceras dejadas como dato y 0 filas con forma de cabecera genérica**
  (verificado sobre el `git diff`, no a ojo). **El cero de filas de agente se escribió** en vez de
  rellenar hasta el mínimo de 5 que pide la rutina.
- ⚠️ **+859 / −189, y por primera vez las deleciones NO son cero.** **Las 189 concilian EXACTAMENTE
  con las 189 líneas de cita reescritas** (31 + 22 + 74 + 15 + 7 + 2 + 24 + 14), así que **no se ha
  borrado contenido**: se sustituyó un número dentro de su línea, y **el instrumento comprueba en
  la corrida que ningún fichero cambia de número de líneas** (8 de 8 OK). **La métrica «cero
  deleciones» de siete pasadas queda retirada y sustituida por esta conciliación.**
- **Vocabulario de región cerrado:** cuatro `###`, **sin `### Global`** (`grep -c` → **0**, y sale
  con código 1 al contar 0, `89-D1`). **Contador ANCLADO: 3 por región, las cuatro iguales**
  (`Patrón 509`).
- **Los dos `trending.md` y el `README` PREPUESTOS con el ancla verificada EN CÓDIGO antes de
  escribir** (el script **aborta** si la línea 17 / 16 / 13 no es el `##` de la 197). **Los otros
  seis APENDAN.**
- 🔴 **Límite de entorno, re-sondado hoy:** `gh api repos/{slug}` **403**; **`curl -sI` sobre una
  404 conocida devuelve `HTTP/1.1 200 Connection Established` — DECIMONOVENA pasada, y la rutina
  manda exactamente ese comando para «verificar cada URL»**; se usa
  `curl -s -o /dev/null -w '%{http_code}'`. ✅ **Funcionan:** `gh api -X GET search/repositories`,
  `raw.githubusercontent.com` (200/404 correctos) y **`git ls-remote`** — cuyo `rc=128 «could not
  read Username»` resultó ser **el canal de inexistencia más fiable de los tres** esta pasada.
- 🔴 **Fuente primaria europea, QUINTA pasada sin ninguna:** `transition-pathways.europa.eu` y
  `www.wtm.com` siguen **fuera de los dominios de red permitidos a la sesión**. El techo
  **35 M€ / 7 %** y la fecha del **2 de agosto de 2027** siguen en secundaria y **NO se ascienden**.
