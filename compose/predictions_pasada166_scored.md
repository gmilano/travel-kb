---
industry: travel
region: Global
updated: 2027-01-01
---

# 🧮 Marcador — pasada 166 (travel)

**Sobre sellado en `7e06152`, ANTES de la primera `WebSearch` y de la primera consulta a
`search/repositories`. Contenido en `611cfac` y `b049ed9`. Este marcador es commit aparte y
posterior a la medición. El sobre NO fue anotado** (`git diff 7e06152 -- compose/predictions_pasada166.md`
= vacío, verificado).

## Resultado: 2 ACIERTO · 3 REFUTADA · 1 NO MEDIDA — y el pase lo pagan una refutada y una corrección

| Cota | Veredicto | Medido | Cota sellada |
|---|---|---|---|
| `166-P1` un tercer nombre en el mapa de 27 | ⬜ **NO MEDIDA** | — (canal probado, presupuesto de API agotado) | ≥ 2 de 26 |
| `166-P2` archivados en el catálogo | ✅ **ACIERTO** | **26** | ≥ 10 |
| `166-P3` canal de código en idioma local | ❌ **REFUTADA** | **0 de 3 regiones** | ≥ 2 regiones |
| `166-P4` dos concesiones para un mismo repo | ❌ **REFUTADA** | **0** (tras leer las cabeceras) | ≥ 3 |
| `166-P5` superlativos reparados | ❌ **REFUTADA** | **0 de ≥ 60** | ≥ 60 |
| `166-P6` ¿existe corpus es/pt? | ✅ **ACIERTO** | **67 con descripción es/pt, 54 de dominio** | ≥ 5 |

🔑 **2 de 6, y las dos que acertaron son las que menos enseñan. Conviene decir por qué.**

- **`166-P2` se cumplió a 2,6× y no discrimina.** La cota sellada preguntaba *«¿hay archivados?»* y
  el **título** de la cota preguntaba *«¿hay archivados PRESENTADOS COMO VIVOS?»*. **Son preguntas
  distintas y sólo la segunda es accionable.** Medida la segunda: **25 de los 26 ya estaban
  marcados por esta KB; exactamente UNO no** (`entur/osm-to-netex`, citado «en tres entregables»,
  **marcado en esta pasada**). 🔴 **Es el fallo que `retail` p89 ya compró —una cota cumplida al
  doble que no explica nada— y lo repetí al redactar el sobre, sabiéndolo.**
- **`166-P6` se cumplió a 13,4× y tampoco discrimina por sí sola.** Lo valioso **no** es el 67: es
  que **refuta una conclusión que esta KB sostenía desde la 158** y **nombra la causa** — la 165
  preguntó por *«README en es/pt»* y había que preguntar por **`in:name,description`**. Y el
  hallazgo accionable es **el contrario del que la cota celebra**: **0 de los 54 pasa el piso de
  salud.** *Hay corpus y no hay tracción* es una frase que se le puede decir a un cliente de LATAM;
  *«inmedible»*, que es lo que escribió la 165, no lo es.
- **`166-P4` es la refutación que más corrige a esta KB, y corrige a la nominación que la pidió.**
  La nominación 4 de la 165 afirmaba que `agents/top.md:316` prueba que esta KB declara «MIT puro»
  de `LetsFG`. **No lo prueba: la cabecera de esa columna es «Lo que parece».** La celda es **la
  creencia que la KB está corrigiendo**. **Ejecutar la nominación habría destruido un aviso
  correcto.** ⇒ `166-G1`.
- **`166-P3` REFUTADA a 0, y esta vez el falsador estaba bien redactado.** El sobre dejó escrito por
  adelantado lo que un 0 **no** podía concluir, y se respeta: **no se declara muerto el canal en
  idioma local**; se declara que **estas ocho consultas, con este piso, en este entorno, no lo
  encontraron.** APAC volvió a producir (`1sdv/TripStar`) pero **ya estaba censado y es copyleft**,
  y el único repo realmente ausente del censo **falla el piso** (11★, 16 meses).
- **`166-P1` NO MEDIDA, y se dice así en vez de inventar un veredicto.** El canal está probado
  —los 27 `HEAD` están tomados— y **disparó dos veces por casualidad**: `telivity-otaip/otaip` ≡
  `TelivityAI/otaip` y `yealexchen/flyai` ≡ `alibaba-flyai/flyai`, **el primero un DESTINO de la
  164**. Eso **sugiere** que el mapa es una instantánea, pero **sugerir no es medir** y la cota
  pedía una cuenta sobre los 26. **No se puntúa.**
- **`166-P5` REFUTADA a 0, y la cota estaba mal concebida desde el sobre.** *«≥ 60 reescritos»* es
  una cota de **esfuerzo**: su veredicto lo decide cuánto trabajo haga yo, no cómo sea el mundo.
  **Un falsador que se satisface trabajando más no es un falsador.** Lo medido sí vale: **tres
  instrumentos sucesivos dieron 435, 93 y 127** sobre la misma pregunta, y al **leer** los
  resultados la mayoría **sí nombraba su conjunto**. ⇒ **«superlativo sin conjunto nombrado» no es
  una clase decidible por expresión regular**, y ya van tres pasadas intentándolo.

## 🥇 Lo más caro de la pasada no fue ninguna cota

**Una celda no es una afirmación; una cita no es una recomendación.** **Cinco** recuentos se
deshicieron al leer el contexto de lo que ya se había contado:

| # | Lo que el recuento dijo | Lo que el fichero dice |
|---|---|---|
| 1 | **33** repos con licencias contradictorias | Tablas de **comparación de canal**: varias celdas con familias distintas **a propósito**. Real: **0** |
| 2 | **435** superlativos sin conjunto | La expresión **se comía el marcador** que luego buscaba (`166-D2`) y el salto de línea duro escondía el resto (`166-D3`) |
| 3 | `pydevcasts/travelai` citado 5 veces y muerto | **Las 5 citas son la KB registrando que no existe**, desde la pasada 87 |
| 4 | `optaplanner` archivado y recomendado | **Ya marcado, y con su descendiente vivo nombrado** (`TimefoldAI/timefold-solver`) |
| 5 | **4** archivados presentados como vivos | **1.** `duffel-api-ruby` se marca con un `🔴 **true**` desnudo, `pricewars` con **«Dormida ~8 años»**, y `0xszilard/voyagio` sólo aparece en **una fila del mapa de renombres**, que no es una recomendación |

**Y una sexta, de fuera:** el «hallazgo» de que el AI Act europeo se había movido a **2-dic-2027**
**ya estaba escrito y correcto** en `intel/market.md` desde la pasada **127**. **Lo que sí era
nuevo —y es el hallazgo real— es que la 165 lo había vuelto a publicar MAL.**

🔑 **Causa única de las seis: se midió una OCURRENCIA —una celda, un token, una cita, una cadena de
fecha— en vez de la AFIRMACIÓN a la que pertenece.** ⇒ **Regla barata y nueva: antes de sellar una
cota derivada de una nominación, releer las líneas que la nominación cita.** Un `sed -n '313p'`
habría ahorrado `166-P4` entera. ⇒ `Receta P166-1`.

## Defectos de esta pasada (6)

- **`166-D1`** — el detector de contradicciones tomó **«la primera celda con una familia de
  licencia»** como la afirmación de la KB. En este repositorio eso es **falso por diseño**: las
  tablas de **comparación de canal** llevan varias familias a propósito. **33 falsos positivos.**
  Corregido localizando la **cabecera** y usando **el índice de su columna**; una tabla con **más de
  una** columna de licencia se excluye entera. *(Familia de `89-D4`: una multiplicidad MEDIDA leída
  como un error.)*
- **`166-D2`** — la expresión de superlativos **consumía el marcador de conjunto** (`más usado DEL
  ecosistema`) y **después iba a buscarlo** en lo que quedaba. **435 de 435 falsos positivos en la
  cola larga.** *(Familia de `89-D5`: un instrumento que implementa media regla propia.)*
- **`166-D3`** — el mismo instrumento medía **por línea** sobre ficheros con **salto duro a ~95
  columnas**, así que **todo superlativo cercano al corte perdía su conjunto al otro lado del
  salto**: `:494` *«También es la más ⏎ permisiva del plano»* salía como «sin conjunto». Corregido
  uniendo párrafos. **Y las filas de tabla NO se unen: una tabla no es un párrafo.**
- **`166-D4`, el más peligroso, y es triple.** (a) El barrido de `archived` **no distingue un HTTP
  422 de un fallo mudo**: basta **un owner inexistente** para que la API rechace el lote entero, y
  el resultado es **idéntico a que el repo no exista** — medido con `user:aleccaputo`, **un nombre
  viejo que el mapa de la 164 ya había sustituido**. (b) **Amontonamiento de página**: un owner
  prolífico llena los 100 ítems y **borra a sus compañeros de lote** — `peeraseepat-cell/open-hotel-pms`
  desapareció así y **está vivo en cuatro canales**. (c) El detector de «presentado como vivo» tenía
  **vocabulario de muerte corto** y dijo **4** donde la verdad es **1**. ⇒ **Un slug sin fila NO es
  un slug muerto; hacen falta dos canales y uno no puede ser la consulta que lo omitió.**
- **`166-D5`, y es de CONTENIDO, no de instrumento.** La sección EMEA de la 165 publicaba
  *«EU AI Act, **2-ago-2027**, gobernanza completa de alto riesgo»* y vendía un *«paquete de
  cumplimiento con fecha 2-ago-2027 encima»*. **El 2-ago-2027 es la fecha de los *sandboxes*
  nacionales.** El Reglamento (UE) 2026/1744 dejó **Anexo III en 2-dic-2027** y **Anexo I en
  2-ago-2028**, y el **Art. 50 rige desde 2-ago-2026**. **La pasada 127 lo tenía tabulado
  correctamente, 38 pasadas antes, en el mismo fichero.** 🔑 **Una corrección publicada no protege a
  las pasadas siguientes**: la sección regional se redactó **desde la prensa del trimestre** y no
  **desde la propia KB**. **Corregido en `intel/market.md` con tachado y puntero.**
- **`166-D6`** — estuve a punto de publicar `1sdv/TripStar` como **GPL-3.0** porque el lector de
  concesión imprime **sólo la familia** (`gnu general`), **no la versión**. **18.092 B es la
  GPL-2.0; la GPL-3.0 son 35.149 B, cifra que esta misma KB ya tenía medida.** Lo atrapó cruzar con
  el campo `license` de la API, que decía `GPL-2.0`. ⇒ **El lector debe imprimir versión, no sólo
  familia.**

## Huecos abiertos

- **`166-G0`** — 🔴🔴🔴 **la rotación de la flota sigue atascada: 11.ª pasada consecutiva de
  `travel`.** `origin` tiene **3.422 ramas `claude/ecstatic-mccarthy-*` sobre 3.424 cabezas** (la 165
  midió 3.421/3.423). 🔑 **Diagnóstico corregido: `main` NO está congelado** — su `HEAD` es del
  **2026-12-31 17:44**, escrito por otra rutina (*«research: rss/reddit/news/github feeds»*) —
  **mientras su `rotation.json` sigue leyendo `{"next": 6, "last_industry": "retail"}`.** La 165
  escribió *«nadie fusiona»*; lo medido dice **«`main` está vivo y es la rama de ingesta la que
  nunca aterriza en él»**, que apunta a un arreglo distinto. **Ninguna pasada de ingesta puede
  arreglarlo desde aquí: esta rutina empuja a su propia rama y no tiene permiso de empuje a `main`.
  Decisión del dueño.**
- **`166-G1`** — **36 filas en 5 tablas son FALSAS POR DISEÑO** (cabeceras *«Lo que parece»*, *«Lo
  que se creía»*, *«Lo que el correo del committer dice»*). **Ninguna pasada debe
  «reconciliarlas».** Enumeradas por `compose/code/p166-concesion/parece166.py`.
- **`166-G2`** — el barrido de `archived` cubrió **660 de 1.856 slugs (35,6 %)**; **185 quedan
  indeterminados**. Nominación 1 de la 167.

## Límites de fuente de esta pasada

- **`gh api repos/{slug}` es HTTP 403** (*«GitHub access to this repository is not enabled for this
  session»*) — **17.ª pasada de la flota con este límite.** Sólo `search/repositories` devuelve
  `archived`.
- **`curl -sI` es 403 — 18.ª pasada.** Se usa `curl -s -o /dev/null -w '%{http_code}'`.
- **`search/*` está limitado a 30 consultas/minuto**, y ése —no la falta de canal— es el motivo de
  que `166-P1` quede sin medir y de que `166-P2` cubra el 35,6 %.
- **Funciona:** `WebSearch` (las 8 consultas obligadas **más** 4 en idioma local), `git ls-remote`
  (sigue renombres), `raw.githubusercontent.com` (200), `search/repositories`, `search/commits`.
- 🔴 **El campo `license` de la API volvió a ser una afirmación de tercero, y esta vez acertó donde
  mi propio lector se quedaba corto** (`166-D6`). **No se asciende a fuente: se usa como SEGUNDO
  canal, que es la única función que `retail` p89 le dejó.**
- ⚠️ **Los dominios oficiales de la UE siguen sin ser alcanzables desde este entorno.** Todo el
  calendario del AI Act de esta pasada es **convergencia de despachos y prensa especializada**, no
  lectura del primario. **Antes de comprometer una fecha con un cliente, leer
  `eur-lex.europa.eu/eli/reg/2026/1744`.**
