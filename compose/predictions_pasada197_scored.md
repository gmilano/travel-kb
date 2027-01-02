# Cuaderno — pasada 197 (`travel`) — 2027-01-02

> **Commit aparte y POSTERIOR al de contenido.** Sobre sellado en `b95e1c2`, contenido en `58664e5`.
> **El sobre no se anotó:** `git diff b95e1c2 -- compose/predictions_pasada197.md` → **0 bytes**
> (verificado antes de escribir esta línea).

## Marcador: 3 ACIERTO — 3 REFUTADA

| Cota | Pedía | Salió | Veredicto |
|---|---|---|---|
| `197-P1` índice reconstruido con ancla | `[0,20]` loci rotos | **0 de 5.094** | ✅ **ACIERTO** — 🔴 **por construcción** |
| `197-P2` polaridad por celda de veredicto | `[2.000,3.800]` de 4.337 | **606 (14,0 %)** | 🔴 **REFUTADA** (pierna baja) |
| `197-P3` andamiaje fuera del corpus | `[560,564]` repositorios | **564** | ✅ **ACIERTO** (borde exacto) |
| `197-P4` controles positivos tomados del dato | `[3,15]` de 30 | **3** | ✅ **ACIERTO** (borde exacto) |
| `197-P5` métrica de huérfanas arreglada | `= 0` grupos | **1** | 🔴 **REFUTADA** |
| `197-P6` citas de prosa hacia los que PREPENDEN | `[30,70]` de 73 | **72 (98,6 %)** | 🔴 **REFUTADA** (pierna alta) |

🔑 **3 de 6 es, esta vez, un marcador honesto — y conviene decir por qué, porque las dos pasadas
anteriores cerraron 4 de 5 y 5 de 5 y las dos escribieron que eso era mala señal.** Aquí:
- **Las tres REFUTADAS tienen lectura sellada y las tres la cumplen**, así que las tres enseñan algo que
  no se sabía: la polaridad no es recuperable por estructura (`P2`), la prueba de cabecera no explica
  todas las huérfanas (`P5`), y la prosa escrita a mano está tan rota como el índice de máquina (`P6`).
- **De las tres ACERTADAS, ninguna aporta por el veredicto.** `P1` es **cierta por construcción** y se
  declaró como tal en el sobre; `P3` y `P4` caen en el **borde EXACTO** de su intervalo — un miembro
  menos (`P4`) o uno más (`P3`) y se caen. **Tres aciertos y cero márgenes.**
- ⚖️ **El hallazgo de la pasada salió de la COMPARATIVA de una cota refutada, no de ninguna cota.**

## Lo que cada cota compró

### 🔴🔴🔴 El titular, y salió del grupo de CONTROL de `197-P6`: «append-only» se violó una vez arriba

`197-P6` selló una comparativa **dentro de la misma corrida** con una cláusula explícita: *«si los dos
grupos salen igual de rotos, el instrumento es el defecto y se publica como tal, no como hallazgo»*.
**No salieron iguales (98,6 % vs 56,8 %), así que hay señal de prepend — pero el 56,8 % del grupo de
control era la verdadera anomalía, porque apendar NO desplaza líneas.**

| Grupo | Moda del desfase | Peso | Forma |
|---|---|---|---|
| 6 que **APENDAN** | **+3** | **101 de 271 (37,3 %)** | **63,8 % dentro de ±4** (+1: 54, +2: 14, +3: 101, +4: 4) |
| 2 que **PREPENDEN** | +3318 | 6 de 65 (9,2 %) | dispersa: 3322, 1745, 1744, 1677, 1182, 715, −607, −756… |

**Cinco leídos a mano, los cinco a +3 exacto:** `1099`→`1102`, `6415`→`6418`, `3481`→`3484`,
`9468`→`9471`, `7913`→`7916`. ⇒ `Patrón 521`.
⚠️ **Lo que NO se pudo hacer y se dice:** atribuir el commit. El clon es `--depth 1`, no hay historia;
se publica **el mecanismo y la ubicación** (el bloque de cita de las líneas 9–12), **no el culpable**.
🔑 **La lección de método: el grupo de CONTROL de una comparativa puede ser donde está el hallazgo, y
sólo se ve si el control se corre en la misma corrida y se MIRA aunque el veredicto ya esté decidido.**

### ✅ `197-P1` — ACIERTO en 0, y el 0 no significa nada; lo que significa algo es la prueba de robustez

**Declarado en el sobre y confirmado:** un índice reconstruido hoy contra los ficheros de hoy **no puede
tener loci rotos**. `0` era el único resultado posible. **Es la misma forma que `89-P1` de `retail`
(*«una cota cumplida al doble que no midió nada»*) y que `196-P1`.**

Lo que sí midió, con **prepend simulado de K = 80**: **número 0 de 723 · ancla 723 de 723 · combinado
5.094 de 5.094 (100,0 %)** frente al **85,8 %** del número solo. **Monotonía comprobada dentro del
instrumento.** **Tres controles escritos a mano** (`196-D1`) **pasan.**

🔴 **Extremo auditado pese al veredicto favorable** (`Patrón 516`): el ancla sola pierde en **9** casos
por **colisión de ancla truncada a 90 caracteres** entre filas de una misma tabla. 🔑 **8 de los 9 no son
repositorios** (`1.034/2.650`, `data/schema.ttl`, `src/model.py`…): **`Patrón 519` otra vez, en una
medida que no lo buscaba.**

### 🔴 `197-P2` — REFUTADA en 606 de 4.337, y el 14 % que sí salió remata la refutación

| Causa | Cuántos | % |
|---|---|---|
| la tabla **no tiene** columna de veredicto | **1.937** | 44,6 % |
| la cita **no está en tabla** | **1.800** | 41,4 % |
| con polaridad | 606 | 14,0 % |

🔑 **517 valores distintos sobre 606 celdas (85,3 % únicos), el mayor al 2,0 %.** La celda es **prosa
libre dentro de una columna**: recuperarla devuelve *otro texto que clasificar*. ⇒ `Patrón 524`.
**Con `196-D2` (co-ocurrencia, 5,6 %) son dos vías baratas cerradas con número.** 🔴 **El guardia de
`193-D6` estaba puesto y no podía disparar** (ningún valor llega al 50 %), **como en `196-P2` y
`195-P3`: tercera pasada seguida con un guardia inerte por construcción** — conviene dejar de ponerlo
donde el miembro es un texto distinto por definición.

### ✅ `197-P3` — ACIERTO en 564, en el borde, y la auditoría del borde da 559, que cae FUERA por el otro lado

**651 → 644 miembros; 571 → 564 repositorios, caída de exactamente 7.** Los 5 controles escritos a mano
pasan; el par decisivo es `odoo_odoo__20.0__LICENSE` (sobrevive) / `CTRL_odoo_odoo__20.0__LICENSE`
(excluido).

🔴 **Auditado el extremo: `repo()` sólo recorta `__main__`/`__master__`, así que 28 claves conservan
sufijo de rama y 5 tienen hermana — el mismo repositorio DOS veces** (`OpenTripPlanner` `__dev-2.x`,
`hcengineering/platform` `__develop`, `itinero/GTFS` `__develop`, `odoo/odoo` `__20.0`,
`wiedehopf/readsb` `__dev`). ⇒ **defendible 559, por DEBAJO de la pierna baja.**
🔑 **Y la pierna baja predecía otra causa** (*«hay más andamiaje del hallado»*): **no la hay, la lista de
7 estaba completa.** ⚖️ **La cota acierta con el número del sobre y la auditoría demuestra que no era el
número a contar — `196-P1` otra vez. El numerador NO se movió.**
🔴 **`197-D5`:** `re.sub(r'__LICEN[CS]E.*$', …)` **sin `re.I`** deja `…__license` en minúscula en 2
claves. **`repo()` lleva cuatro pasadas copiada LITERAL por `192-D6`: la disciplina propagó el defecto
con la misma fidelidad que la función.**

### ✅ `197-P4` — ACIERTO en 3 de 30, en el borde, y la precisión del detector ES el hallazgo

**6 señalados, 3 reales, 3 falsos positivos: precisión 50,0 %.** Los 6 publicados con fichero y línea en
`compose/code/p197-controles/adjudicado197.tsv` y en `intel/trends.md`.
🔑 **La causa: *«verificar un literal contra la población»* (`Patrón 488`, OBLIGATORIO) y *«elegir un
miembro por predicado»* (`196-D1`, PROHIBIDO) se escriben con la misma sintaxis** — `next()`, `[0]`, un
bucle con `break`. **Sólo las separa de dónde sale la IDENTIDAD, y eso no está en la llamada.**
⚖️ **Dos cláusulas de esta KB mandan cosas opuestas sobre código idéntico, y hasta hoy nadie lo había
dicho.** ⇒ `Patrón 523`.
⚠️ **El numerador empezaba en 1 declarado antes de sellar** (`196-D1` ya tenía nombrado a `sujeto196.py`),
**así que 2 de los 3 eran ciegos.**

### 🔴 `197-P5` — REFUTADA en 1 grupo, con la guardia intacta y el remedio identificado

**MAPA = 142 comprobado en la misma corrida**: la mejora no viene de romper el pareado.
**7 filas → 2; 4 grupos → 1.** La prueba de catálogo descarta **8 de 10 apariciones**, con las cabeceras
que `196-P1` ya había nombrado.
🔑 **Las 2 supervivientes son del mismo grupo (`yealexchen/flyai`) y viven bajo
`| Qué dice el canal hoy | … |` y `| Posición | Entidad | Citas | Qué es |` — tablas de medida igual de
claras cuyas cabeceras no contienen ninguna de mis palabras.** ⇒ **Ampliar el vocabulario hasta que
salga 0 sería ajustar el instrumento al resultado.** **La prueba correcta es sobre el CONTENIDO de la
fila** (*«la fila declara que el slug no existe»*), **no sobre la cabecera** ⇒ nominación 2 de la 198.

### 🔴 `197-P6` — REFUTADA en 72 de 73, y es la cota que más compró

Ver el titular. **La pierna alta se cumple al pie de la letra:** ninguna de las **116** citas de esta KB
hacia los dos ficheros que prependen vale como referencia, **incluidas las que esta misma pasada acaba de
escribir** — que es una frase incómoda y por eso va en el fichero, no sólo aquí.

## Cinco defectos, y DOS los cazó un control antes de tocar un dato

| Id | Defecto | Coste real |
|---|---|---|
| **`197-D1`** | El control de monotonía de `197-P6` comparaba `NO_SOPORTADA` **a denominador MÓVIL**: ensanchar el extractor saca citas de `NO_EVALUABLE` y casi todas entran como rotas ⇒ `72 → 88` | ✅ **EL CONTROL DISPARÓ Y TENÍA RAZÓN; la aserción era mía, no el instrumento.** Fijado el denominador: `72→71`, `305→275`. **El eje movido es EXCLUSIONES** (`Patrón 509`) **y los dos contadores eran el mismo instrumento consigo mismo, que es donde menos se sospecha** ⇒ `Patrón 525` |
| **`197-D2`** | El vocabulario de polaridad de `197-P2` incluía **`licencia`**, **`familia`** y **`concesión`**: sobre `\| Repo \| Licencia \| Veredicto \|` devolvía la columna **1** | 🔑 **Lo reventó el CONTROL POSITIVO ESCRITO A MANO antes de leer un solo dato.** Una celda de licencia dice «MIT»: **eso es un VALOR, no una POLARIDAD.** Habría inflado el numerador con celdas sin polaridad ninguna — **y hacia el lado favorable a la cota** |
| **`197-D3`** | El resolvedor v1 era **O(n·m)** (5.094 × 161.246) y hubo que pararlo a los 120 s | ✅ **No se consumió: su log quedó SIN `FIN` y `193-D8` lo impidió.** Re-escrito con índice de anclas, **mismo resultado**. **Tercera pasada en que la regla de la 193 evita consumir una salida incompleta** |
| **`197-D4`** | **`git ls-remote URL HEAD` casa cualquier ref que TERMINE en `HEAD`:** `odoo/odoo` devuelve **3 líneas** contra **1** de `valhalla/valhalla` | 🔴 **17 de 19 sondas que capturan un hash para compararlo no recortan**, y **todas están en renombrado/homónimos/422**, donde un hash concatenado se lee como *«HEAD distinto ⇒ homónimo»*: **falso negativo en la dirección exacta que importa.** **Cazado por mirar una salida con tres líneas donde esperaba una** |
| **`197-D5`** | `repo()` sin `re.I` deja `__license` en minúscula; y sólo recorta `__main__`/`__master__` | 🔴 **5 repositorios contados dos veces; el valor defendible de `197-P3` es 559, no 564.** **Copiar literal protege la comparabilidad y conserva los errores: las dos cosas a la vez** |

🔑 **La lección nueva de esta pasada, medida TRES veces en tres costuras independientes y que no estaba
en la KB: un detector que busca una PALABRA no mide un USO, y cada afinado parte el número por la
mitad.**
1. Controles positivos (`197-P4`): **6 señalados → 3 reales (50,0 %)**.
2. Sondas de `ls-remote` (`197-D4`): **38 → 37 → 19** en tres versiones, **sin que cambiara un solo
   fichero del árbol**. v1 contaba comentarios y cadenas de regex; v2, además, **dos filas de tabla
   markdown y las dos líneas del propio detector.**
3. **La propia higiene de esta pasada:** el comprobador de `cd "$(git rev-parse --show-toplevel)"` miró
   `head -8` y **marcó 5 instrumentos limpios como defectuosos** porque su `os.chdir` está en la línea
   9, 10 u 11 tras un docstring. **Los 15 lo tienen.**
⇒ `Patrón 523`, **y con frontera derecha declarada: 19 es un SUELO, no un censo** —
`p191-homonimos/pares191.sh:9` envuelve la sonda en una función, no cumple las cuatro condiciones **y
está sin guarda.**

## Lo que la inteligencia compró, con denominador en los DOS ejes

| Medida | Valor |
|---|---|
| Consultas mandadas corridas | **8 de 8**, año **calculado** (2027) |
| **Repositorios devueltos ya en el índice** | 🔴 **15 de 15 (100,0 %)** |
| Filas de agente nuevas | **0 — OCTAVA pasada, y se escribe el cero** |
| Hechos candidatos | **11** |
| Ya presentes (descartados con `fichero:línea`) | **10 (90,9 %)** |
| **Hechos nuevos** | **1** |

🥇 **El único hecho nuevo es un BLOQUEO DE RIEL en LATAM, y por eso vale más que una cifra de mercado:**
para operar agentes abiertos sobre la oferta global **aún se exige tarjeta emitida en EE.UU. o Canadá**,
y la **certificación de adquirentes y comercios se estima 2027–2028 país por país.** **Comprobado nuevo
con 10 redacciones** (`Patrón 520`): `tarjeta`+`EE.UU./Canadá` **0**, `certificación de comercios` **0**,
`riel de pago` **0**. 🔑 **Y llena un hueco que esta KB se había medido a sí misma:**
`agents/top.md:1231` registra **`acquirer` 0** en todo el corpus. ⚖️ **Siete pasadas escribiendo que «el
cuello está en la reserva y el pago»; ésta es la primera con MECANISMO y CALENDARIO en una región.**

🔴 **El canal sigue CONTAMINADO, segunda pasada en vivo:** posición 1 de la primera consulta mandada es
`yealexchen/flyai` como *«fully open source under the MIT license»* — **306 citas en esta KB, que lo
tiene por inexistente**; la segunda devuelve `pydevcasts/travelai`, **135 citas, también desmentido**.
⚖️ **Y `197-P2` cierra el círculo que la 196 dejó abierto: la polaridad NO llegó (14,0 %), así que el
índice sigue sin poder distinguir las 306 citas que refutan de las que afirmarían, y el `grep` previo
(`Patrón 508`) sigue siendo el único control — y es manual.**

🔑 **`Patrón 493` confirmado y con el SIGNO INVERTIDO respecto a la 196:** esta vez la consulta de LATAM
**en inglés sí devolvió travel** (Perú, Chile, Rappi, Phocuswright). **Lo que sólo sale en español es la
fricción operativa.** ⇒ **El idioma de la consulta no es un interruptor de «hay/no hay»: filtra QUÉ
CLASE de hecho vuelve** — el inglés devuelve mercado y anuncios, el español devuelve el bloqueo.

🔴 **`197-D7`, y es la familia de `flyai` por la puerta suave:** el canal describe correctamente **Huly**
como Apache-2.0, pero el slug que su frase invita a escribir —`hcengineering/huly`— **no existe**
(`ls-remote` vacío, con CTL+/CTL− en la misma corrida); es `hcengineering/platform`, **ya en catálogo**.
**El producto es real; lo que no existe es el nombre deducido.** ⇒ **Se verifica el slug, nunca se deduce
del nombre comercial.**

## Serie de ruido

| Medida | Valor |
|---|---|
| Campo `travel` en `rotation.json` | **23** |
| `noise_series_next` (contador de `retail`) | **515** |
| Máximo local **POR ETIQUETA** | **#502** |
| Publicado | **#503–#510** |

**Duodécima pasada que la trampa se evita por no leer el campo a secas** (`144-D6`): el campo dice **23**
y el máximo real por etiqueta es **#502** — **479 ids por debajo.** 🔴 **Y la regla literal de `retail`
—`max(noise_series_next, máximo local) + 1`— daría `#516` e importaría a `travel` el contador de
`retail`**, que es lo que `noise_series_semantics` prohíbe. **El sobre comparte id con `agents/top.md`
(#503)**, igual que la 196 con el #495 y la 195 con el #487.

## 🔴 `197-G1`, `197-G2` y `197-G3`

- **`197-G1` (PRE-SELLO, no puntúa):** **los 722 loci de la 196 son un TECHO, no un desfase** — el 100 %
  de los loci de los dos ficheros que prependen (400/400 y 322/322) y el **0 % de los otros 4.359**.
  `integridad197.py` (copia LITERAL, `diff` vacío) devuelve **exactamente 722** hoy, tras otro prepend de
  ~73 líneas: **un locus roto no se rompe más.** ⇒ **Una métrica saturada no puede detectar
  empeoramiento, sólo reparación** ⇒ `Patrón 522`. 🔑 **El filo es sobre la 196: publicó el reparto por
  fichero (400/322/seis ceros) y lo llamó «una frontera, no un reparto» — pero sin DENOMINADOR por
  fichero, y con él la frase cambia de significado.**
- **`197-G2` (no puntúa):** **el `README.md` estaba 5 pasadas caduco** (bloque más reciente: la 191;
  192–196 sin prepender). **La 190 lo halló a 46 pasadas, lo arregló y lo nominó; la 191 midió 0; en
  cuanto salió de la lista, volvió a caducar.** ⇒ **Un arreglo que depende de que alguien lo recuerde no
  es un arreglo.** **Corregido aquí, tercera reparación manual** ⇒ nominación 6 de la 198.
- **`197-G3` (no puntúa):** **la rotación, DECIMOSÉPTIMA pasada consecutiva de `travel`.** `next: 6`,
  `last_updated: 2026-12-28`, `last_industry: retail`, **sin cambio desde la 181**. **3.457 ramas
  `claude/*`**, el mismo número que midió la 196 **porque la rama de esta sesión no tenía nada empujado
  al medirlo**. Rama: **`claude/ecstatic-mccarthy-xemuh8`** ⇒ **sexta confirmación de que cada sesión
  recibe una rama nueva** (`mwg5lw` 196, `g3fsn0` 195, `z1gobw` 194, `tzmu15` 193, `tm9heo` 192).
  ⚖️ **`gmilano/travel-kb` acepta el empuje a `main`: el bloqueo es de `globant-kb`** y **no es
  reparable desde aquí.** **No se declara arreglado.**

## Higiene

- **Instrumentos** en `compose/code/p197-{ancla,polaridad,andamiaje,controles,metrica,citas}/`, **los seis
  declarados EXISTEN** (`ls`, `184-D1`); **los 15 `.py` y los 5 `.sh` arrancan con
  `cd "$(git rev-parse --show-toplevel)"`** (`191-D5`, **verificado sobre el fichero entero y no con
  `head -8`, que marcó 5 falsos positivos**); **los 20 logs llevan `FIN`** (`193-D8`).
- 🔑 **`193-D7` respetado y VERIFICADO:** `integridad197.py` es **copia LITERAL** de `integridad196.py`
  (`diff` **VACÍO**, publicado) y devuelve los **mismos 722 / 657 / 61 / 4**. `repo()` **copiada LITERAL**
  en `excluye197.py` y `residuo197.py`. **Ningún instrumento heredado se corrió sobre el `OUT` de su dueño.**
- **Controles positivo y negativo ESCRITOS A MANO y en la misma corrida** (`189-D1`, `196-D1`) **en los
  seis instrumentos que alimentan un recuento**; los positivos **verificados contra la población antes de
  usarse** (`Patrón 488`). **DOS REVENTARON antes de tocar un dato (`197-D1`, `197-D2`) y ninguno pasó
  cuando no debía** — al revés que en la 196.
- **Cero filas de ejemplo y cero relleno.** **111 filas de tabla nuevas, 22 cabeceras con su separador
  inmediato, 0 cabeceras dejadas como dato y 0 filas con forma de cabecera genérica** (verificado sobre
  el `git diff`, no a ojo). **El cero de filas de agente se escribió** en vez de rellenar hasta el mínimo
  de 5 que pide la rutina.
- **+941 líneas / −0.** 🔑 **CERO deleciones en los ocho ficheros de contenido y en el `README`**,
  verificado con `git diff --numstat`.
- **Vocabulario de región cerrado:** cuatro `###`, **sin `### Global`** (`grep -c` → `0`, **y sale con
  código 1 al contar 0**, `89-D1`). **Contador ANCLADO: 69 por región, las cuatro iguales**
  (`Patrón 509`: se declara que se usa la anclada y no la laxa).
- **Los dos `trending.md` PREPUESTOS con el ancla verificada EN CÓDIGO antes de escribir** (el script
  aborta si la línea 17 / 16 no es el `##` de la 196). **Los otros seis APENDAN.** **El `README`
  prepuesto con la misma comprobación.**
- 🔴 **Límite de entorno, re-sondado hoy:** `gh api repos/{slug}` **403**; **`curl -sI` sobre una 404
  conocida devuelve `HTTP/1.1 200 Connection Established` — DECIMOCTAVA pasada, y la rutina manda
  exactamente ese comando para «verificar cada URL»**. ✅ **Funcionan:** `gh api -X GET
  search/repositories`, `raw.githubusercontent.com` (200/404 correctos) y **`git ls-remote`, que no gasta
  cuota de `gh` — pero ver `197-D4` antes de fiarse de su salida.**
- 🔴 **Fuente primaria europea, CUARTA pasada sin ninguna:** `transition-pathways.europa.eu` y
  `www.wtm.com` siguen **fuera de los dominios de red permitidos a la sesión (`ENOTFOUND`)** — límite de
  entorno, no 403 del proxy. **El techo `35 M€ / 7 %` y la fecha del `2 de agosto de 2027` siguen en
  secundaria y NO se ascienden.**
