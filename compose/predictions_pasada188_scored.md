# Cuaderno de puntuación — pasada 188 (`travel`) — 2027-01-02

> Sobre sellado en **`46d2834`**, antes de la primera `WebSearch`. **No anotado**: verificado con
> `git diff 46d2834 -- compose/predictions_pasada188.md` = **vacío (0 líneas)**.
> Contenido en **`137f0da`**. Este cuaderno va en **su propio commit**, después de la medición.

## Resultado: **4 ACIERTO / 2 REFUTADA**

| Cota | Veredicto | Cifra |
|---|---|---|
| `188-P1` — firma de renombrado sobre 600 slugs nuevos | ✅ **ACIERTO** | **4 sucesores ciegos** (6 con candidato de la KB); intervalo `[0,60–2,50]` por 100 ⇒ **0,67 / 1,00**. **En el borde inferior exacto** |
| `188-P2` — la clase `VERSION_NO_EN_EL_CUERPO` | ✅ **ACIERTO** | **2 de 101**, **0 de 93 `IGUAL`** — *en la SEGUNDA corrida* |
| `188-P3` — la población CC es del corpus | 🔴 **REFUTADA (a) y (b)** | `ec79e5f` da **198**, no 191; la diferencia contra HEAD es **0 celdas**, no 7 |
| `188-P4` — canal B con ≥ 12 consultas | ✅ **ACIERTO** | **65,9 %** (29 de 44), pedía ≥ 40,0 % |
| `188-P5` — wiki por `.wiki.git` | 🔴 **REFUTADA** | **5 wikis** de 62, pedía ≥ 6. *(2.ª pierna sí: **0** declaran)* |
| `188-P6` — canal mandado como umbral | ✅ **ACIERTO** | **0 nuevos de 23**, pedía ≤ 1. **34.ª saturación** |

🔑 **4 de 6, y el reparto vuelve a desmentir al recuento, igual que en la 187 — pero por el motivo
contrario.** Esta vez **las dos refutadas son el entregable** (`188-P3` encuentra por qué cuatro
pasadas publicaron la población mal; `188-P5` cierra un canal con un número), **y el acierto que más
enseña es el que primero salió REFUTADO** (`188-P2`). 🔴 **Y el hallazgo más caro de la pasada —
`188-D4`, que el «87 % de ruido de red» de la 187 era el instrumento contando sus propios 403 como
señal — NO LO CUBRÍA NINGUNA COTA.** Salió de arreglar `barre187.sh` para poder correr `188-P1`, no
de medir `188-P1`. **Tercera pasada consecutiva en que el hallazgo caro cae fuera del sobre.**

## Lo que se midió en cada una

### `188-P1` — ACIERTO, y el número que importa no es el suyo
**600 slugs** (tramo 321–920 del censo), **9 disparos** (`raw` 200 + `search` 422/0), **9 de 9
PERSISTEN** tras 3 intentos. **6 sucesores probados por identidad de HEAD**, de los cuales **4 los
encontró el instrumento a ciegas** y **2 los suplieron las tablas de esta KB** (`188-D6`).

| Sucesor | HEAD | Candidato de |
|---|---|---|
| `danatoku/travelcrm-suite` → `djay93/travelcrm-suite` | `d152163d7afd` | instrumento |
| `eurocontrol/pybada` → `eurocontrol-bada/pybada` | `4f34886b4151` | instrumento |
| **`facebook/prophet` → `meta/prophet`** | `bc14ac2f7a14` | instrumento |
| `fedeclavero/smn-apis` → `erwin-rs/smn-apis` | `7ef64ab7d104` | instrumento |
| `google/transit` → `MobilityData/gtfs` | `68a4380eff47` | 🔴 tablas de la KB |
| `ibm/cap` → `IBM-Labs/cap` | `5f5f07c9b075` | 🔴 tablas de la KB |

**Y 2 de los 9 disparos NO son renombrados:** `caiofelipe04/roteiro-de-viagem` es el mismo repo con
otra **caja** (`…/Roteiro-de-Viagem`, mismo HEAD) y `craveup-oss/opensource-loyalty` ↔
`craveup/opensource-loyalty` comparten HEAD **sin que se pueda determinar la dirección**, porque
`git ls-remote` sigue la redirección en silencio. **1 sin sucesor:** `flightaware/dump1090`, cuatro
homónimos y los cuatro con HEAD distinto.
🔴 **4 es el mínimo exacto del intervalo. Dos pasadas seguidas salvadas por el borde (`187-P6` en su
límite, `188-P1` en el suyo) no son dos aciertos: son un aviso de que los intervalos se están
poniendo donde ya se conoce la respuesta.**

### `188-P2` — ACIERTO, y la primera corrida es el hallazgo
**2 celdas marcadas de 101, 0 de las 93 `IGUAL`.** Las 2 son `HL7/fhir-ips` y `HL7/davinci-pas`
(cuerpos de 167 B que dicen `CC0` a secas; el brazo emite `CC0-1.0`).
🔴 **La PRIMERA corrida marcó 4 y salió REFUTADA**, porque la regla probaba tres grafías de versión y
el cuerpo de `wiedehopf/readsb` dice *«the GPL, **v3** or any later version»*. **El falsificador que
el sobre puso —«celda y brazo coinciden porque comparten el mismo error»— se disparó, y era mi
instrumento, no el corpus** (`89-D5` de `retail`: un veredicto de un instrumento más estrecho que su
propia regla es un veredicto sobre el instrumento). **Reparto tras el arreglo, sobre las 68 `IGUAL`
con versión: `X.Y` 35, `version X` 31, `vX` 2 — 68 de 68 tienen la versión en el cuerpo.**
⇒ `Patrón 477`. **La versión vieja queda en `celdas188g_v1.py` para que el error sea auditable.**

### `188-P3` — REFUTADA en las dos piernas, y es la cota que más enseña al perderse
Tres árboles, **el mismo instrumento sin tocar una línea**, materializados con `git archive`:

| Árbol | patrón 184 | patrón 186 | **patrón 187** |
|---|---:|---:|---:|
| `ec79e5f^` | 172 | 198 | **191** |
| `ec79e5f` | 179 | 206 | **198** |
| `HEAD` (`96f67b1`) | 179 | 206 | **198** |

**(a)** pedía 191 en `ec79e5f` ⇒ **198**. **(b)** pedía ≥ 5 de 7 celdas en `compose/predictions_*`
⇒ **la diferencia `ec79e5f`→HEAD es CERO**; las 7 están en `agents/top.md` (4) y
`repos/foundations.md` (3), **los ficheros de contenido de la propia 187**.
🔑 **El 191 del cuaderno de la 187 es EXACTO para el árbol que midió, y ese árbol es el anterior a su
propio commit.** Todo instrumento que barre el repositorio corre **antes** de escribir, luego **el
número publicado es siempre el de antes**. ⇒ `Patrón 474`: **un recuento sobre el propio repositorio
se publica con el commit sobre el que se midió, o no se publica.**
**Entregable cumplido:** la regla escrita (`regla188.py`) **reproduce 9 de 9**, y **los dos
desacuerdos con el juicio humano caen del lado del patrón**: `CC0 1.0 Universal` es el nombre oficial
de CC0-1.0 (la 186 lo llamó prosa) y `CC-BY-SA-3.0 anotada` arrastra `anotada` (la 187 dijo que no
era prosa). ⇒ `Receta P188-1`.

### `188-P4` — ACIERTO, y el ascenso se aplana
| Pasada | Consultas | Candidatos | Nuevos REALES | Rendimiento | Δ |
|---|---:|---:|---:|---:|---:|
| 186 | 4 | 21 | 9 | 42,9 % | — |
| 187 | 8 | 41 | 25 | 61,0 % | +18,1 |
| **188** | **12** | **44** | **29** | **65,9 %** | **+4,9** |

Descuentos publicados (`Receta P187-3`): 33 nuevos en bruto (75,0 %) **−2 inexistentes**
(`geoglify/geoglify`, `gitayam/short_term_land_lord`, los dos con `raw` 404 **y** `ls-remote` sin
HEAD) **−2 alias por HEAD** (`luqmaan/awesome-transit` = `MobilityData/awesome-transit`, **tercer
nombre del mismo repo**; `open-ndc/ndc-java-sdk` = `xurde/ndc-java-sdk`, **donde HEAD igual no
distingue alias de fork sin divergir**, `Patrón 475`).

### `188-P6` — ACIERTO con 0, y el umbral era lo correcto por la razón correcta
**0 repositorios nuevos de 23 candidatos**, los 23 con cita real en `agents/top.md` **auditada uno a
uno**. 🔑 **Sellar `= 0` habría salido ACIERTO esta vez por casualidad. El umbral es correcto porque
soporta las dos, no porque acierte hoy.** Las **4 consultas regionales devuelven prensa y CERO
repositorios**: **34.ª saturación**. **Comparativa con `188-P4`: 65,9 % contra 0,0 %; el cociente no
existe, y eso dice más que el ≈14× de la 187.**

### `188-P5` — REFUTADA, y el canal queda CERRADO igualmente
**5 wikis de 62** por `git ls-remote …​.wiki.git`, contra los **4** que encontró la sonda por grafías:
**el sub-conteo de `187-D5c` existe y es de UNO (25 % relativo)**, no ≥ 2. El que faltaba,
`edifabric/edifabric-examples-edifact`, **tiene `Home.md` en su wiki y devuelve 404 por `raw`**.
**Controles positivos en la misma corrida:** `odoo/odoo` ✅, `dcm4che/dcm4chee-arc-light` ✅,
`Kamra-PMS/kamra-pms` **sin wiki por ninguno de los dos transportes** (3.ª confirmación).
**2.ª pierna: 0 de 5 declaran licencia ausente del repositorio** — el único positivo era la palabra
`proprietary` **como texto de un enlace a una issue** en una tabla DICOM. ⇒ `Receta P188-2`.
**CERRADO. No re-nominar.**

## Ocho defectos, y cinco los imprimió un control antes de tocar dato

**`188-D1`** 🔴 **`[óo]` en una expresión de corchetes POSIX sobre UTF-8 casa BYTES, no letras**:
`grep -rIohE 'Patr[óo]n[[:space:]]+[0-9]+'` devolvió **31 apariciones con máximo 421** cuando la
secuencia estaba cerrada en **472**. **El número malo era PLAUSIBLE** — 31 resultados y un máximo
verosímil no se parecen a un fallo. Primo hermano de `89-D6` de `retail`.
**`188-D2`** la regla de versión con **3 grafías** marcó 4 celdas y **refutó `188-P2`**; `vX` era la
cuarta y decidía el veredicto. **6.ª vez que esta KB paga `89-D9`.**
**`188-D3`** **`187-D2` repetido por copiar la forma del comando en vez de la lección**:
`gh api --jq` vuelca el JSON del 422 dentro del campo, y la guarda `[ -z "$out" ]` no salta porque la
salida no está vacía. Una fila de `metricas188.tsv` salió con un objeto de error en la columna de
estrellas.
**`188-D4`** 🔑 **EL MÁS CARO, Y ACUSA AL INSTRUMENTO DE LA PASADA ANTERIOR:** `barre187.sh` hacía
`if [ -z "$t" ]; then t=422; fi`, y **un `gh api` cortado por el límite de 30/min devuelve la cadena
vacía**. Sus **47 disparos sobre 320 slugs (14,7 por 100) y su «87,2 % transitorios» eran en su
mayoría sus propios 403.** Con la distinción error/422 y 2 s de pausa: **600 slugs, 9 disparos
(1,50 por 100), 0 % transitorios.** **«Ruido de red» era un diagnóstico equivocado con forma de
hallazgo.**
**`188-D5`** **`censo_total.txt` está EN MINÚSCULA** (`ibm/cap`, `facebook/prophet`,
`caiofelipe04/roteiro-de-viagem`), y **uno de los «sucesores» resultó ser sólo la caja** (mismo HEAD).
Además esta KB publica `njoguu/loyalty-program-api` donde el dueño real es `Njoguu`: **4 celdas con
el propietario mal capitalizado**, y una comprobación de censo sensible a mayúsculas las habría
re-publicado como hallazgo. ⇒ `Patrón 476`. **El control fue usar `-i`.**
**`188-D6`** **`<nombre> in:name` sólo encuentra renombrados de DUEÑO, no de NOMBRE**: el instrumento
recuperó **4 de 6** sucesores y los otros 2 los suplieron las tablas de esta KB. **La memoria de la KB
es parte del instrumento y no estaba declarada como tal.**
**`188-D7`** **hipótesis propia REFUTADA y publicada igual:** que el `repo:` del índice fuera sensible
a mayúsculas y la firma entera un artefacto de caja. Probado en 6 pares minúscula/nombre real:
**las 12 consultas devuelven lo mismo.** Falsa.
**`188-D8`** `gh api … 2>&1 | head -3; echo "rc=$?"` **imprime el código de `head`, no el de `gh`**;
el `rc=0` que salió al probar `gh api repos/{slug}` convivía con un HTTP 403.

## Serie de ruido

**Cabeza viva antes: `#430`** (`grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md . | grep -oE '[0-9]+' | sort -n | tail -1`,
**475** apariciones). **Consumidos `#431`–`#438`**, uno por fichero en orden de fichero.
**Cabeza viva ahora: `#438`**, **484** apariciones. ✅ **Los 8 escritos en forma LITERAL y verificados
con el mismo `grep`.**
🔴 **El campo `travel` de `rotation.json` sigue leyendo `23`, ahora 407 ids por debajo** ⇒ leerlo solo
habría re-emitido 407 ids en uso. **`noise_series_next` (515, escrito por `retail`) NO entra en el
`max`** (`176-D2`). **13.ª industria-pasada que encuentra la trampa**, y la **8.ª consecutiva en que
no se puede corregir el campo porque el fichero no llega a `main`.**

## Higiene

- **8 ficheros de contenido + 5 directorios de instrumentos, +1.013 líneas en los ocho y UNA sola
  supresión** (`git diff --numstat`): la fila viva de `repos/foundations.md:4434` que citaba el slug
  muerto `amadeus4dev/amadeus-ruby`, **que es el cambio que la higiene de `188-P1` justificó**. Los
  otros siete ficheros: **cero borrados**.
- **Las 8 consultas mandadas corridas enteras** (4 globales + 4 regionales) **y escrito su resultado,
  los ceros incluidos**: el cero de repositorios del canal regional y **los tres ceros regulatorios de
  North America, APAC y LATAM** — el de APAC marcado además como **hueco del MÉTODO** (falta la
  consulta por jurisdicción), no del territorio. **Más 12 consultas del canal B, todas nuevas.**
  **Año CALCULADO con `date -u` = 2027, nunca escrito a mano.**
- **Las 16 URLs de repositorio escritas esta pasada verificadas con `git ls-remote`: 16 de 16
  resuelven**, una a una.
- **Concesiones leídas del CUERPO: 9 grafías × 3 ramas = 27 sondas por slug.** De 22 sondeados,
  **16 tienen fichero y 6 no lo tienen tras las 27** — y **3 de esos 6 los dio el canal de
  descubrimiento por licenciados** (MIT, GPL-3.0): **13,6 % de afirmaciones de licencia falsas en el
  sentido permisivo, y el emisor no es la API de GitHub.**
- 🔴 **La API `license` falló 1 de 16 en el sentido permisivo:** `viliket/live-trains-finland` da
  `NOASSERTION` y su cuerpo dice **GPL-3.0**. Se publica el cuerpo.
- **Control de cabeceras:** las **17** filas nuevas con palabra de cabecera **tienen fila separadora
  debajo** ⇒ son cabeceras reales, **ninguna compilaría como dato**.
- **Vocabulario de región:** `grep -c '^### Global' intel/market.md` = **0**; cuatro `###`
  (North America, EMEA, APAC, LATAM) bajo un solo `## Oportunidades por región`, **ninguna sección
  LATAM-only**.
- **Coincidencia de sha declarada y explicada** (`89-D4`): `neroden/timetable_kit` y `satisfecho/pos`
  comparten `LICENSE` sha `8486a10c4393` **porque es el texto AGPL-3.0 literal enviado por dos
  repositorios** — dos concesiones reales. **Los cuatro `LICENSE` de MIT del lote tienen cuatro shas
  distintos**, porque MIT lleva el titular en el cuerpo.
- **Límites de fuente, re-medidos:** `gh api repos/{slug}` **HTTP 403** (*«sessions are bound to their
  configured repositories»*) — **21.ª pasada**, y es el test que resolvería `Patrón 475`.
  **`curl -sI` inservible — 20.ª pasada:** a través del proxy devuelve
  `HTTP/1.1 200 Connection Established`, **la respuesta del CONNECT, no la del recurso**.
  **`gh api rate_limit`: `search` = 30/min** — es el límite que produjo `188-D4`.
  **FUNCIONAN:** `gh api search/repositories`, `raw.githubusercontent.com`, `git ls-remote`
  (repos **y** `.wiki.git`), `git clone --depth 1` de un wiki, `WebSearch` (las 20 consultas).
- **Padding rechazado por escrito, 3.ª pasada consecutiva:** `bittricky/rentals` (*work in progress*
  declarado), `abkux/restr` (*«Not completed yet»*, textual), `vladbrok/donut-pos` (POS sin reservas),
  `juhani-o/stationtimetable`, `mre/trips`, y `harrievincent-dev/hotel-management-platform`
  **publicado con 0★ y con su afirmación de «+18 % de ingresos» marcada como sin un solo dato**.
