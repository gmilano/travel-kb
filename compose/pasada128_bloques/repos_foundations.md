
## Pasada 128 (2026-12-30) — el instrumento se validó sobre una población que excluía la familia de licencia que estas tablas más publican

### 🥇🥇🥇 La fundación de datos abiertos de este vertical estaba mal leída, y por una sola razón

`lector_concesion_v3.py` —el lector de **producción** desde la pasada 127— declara
**SIN CONCESIÓN** el texto íntegro del `CC0-1.0`. El motivo es exacto y está en una línea: el único
patrón del estilo **E4** busca la frase del `Unlicense` (*«free and unencumbered software released
into the public domain»*), y **el CC0 no contiene la palabra *grant* en ninguna parte** — su verbo
operativo es una **renuncia**.

🔑 **Por qué sobrevivió seis pasadas:** el corpus de validación (`pasada125_cardinalidad.tsv`, 34
filas) tiene **cero filas CC0**, mientras estas tablas publican **33 repositorios con celda CC0**.
**Validar sobre un corpus que no contiene una familia no prueba nada sobre esa familia**, y un
estilo ausente falla **exactamente igual** que un fichero que no concede. ⇒ `Patrón 249`.

**Barrido de los 33 (6 grafías × 2 ramas, leyendo el fichero, 0 fallos de red):
21 veredictos CORREGIDOS, 2 ya correctos, 3 de residuo legítimo, 7 sin fichero.** La tabla completa,
repo a repo, está en `repos/trending.md` de esta misma fecha.

**Lo que esto significa para un pliego:** los repos corregidos son el núcleo de datos de
**transporte y aviación** de este vertical — `usdot-jpo-ode/wzdx` y `WSDOT/wzdx.models` (datos de
obra en calzada), `vradarserver/standing-data` (aeronaves y aeropuertos),
`Traewelling/transitous-*` y `optgeo/mmx-gtfs` (GTFS), `itsleeds/openraildata` (ferrocarril
británico), `mak4lab/aphis-pet-travel-data` (viaje con animales). 🔑 **CC0 es la licencia MÁS
permisiva que existe: declararla «sin concesión» es el error caro en la dirección cara** — hace que
un estudio descarte precisamente lo que puede usar sin obligación alguna.

### 🔴 `128-D1` — el patrón de la familia GNU disparaba sobre la cabecera de sección de la Apache

La alternativa `TERMS AND CONDITIONS\s*$` del patrón **E3** dispara sobre la **Apache-2.0
canónica de SPDX**, que lleva esa misma línea como cabecera de sección. Medido alternativa por
alternativa: **1 de las 5 dispara en la Apache**, y es ésa.

**Consecuencia: 6 de 6 filas multiverbo del corpus (`128-P3`, bar ≥ 4) eran ese falso positivo** —
`Kamra-PMS/kamra-pms`, `TelivityAI/haip`, `headwaymaps/headway`, `ZUGFeRD/mustangproject`,
`wmixvideo/nfe`, `senatroxx/OpenKos`: **todas Apache-2.0, todas declarando un verbo GPL que no
existe.**

🔑 **Y esto reencuadra `127-D2`.** La pasada 127 vio un verbo de más y concluyó *«el fichero agrega
licencias de terceros»*; su nominación 3 pedía **ordenar los verbos por autoridad**. **Era la
dirección equivocada: el verbo sobrante no era de un tercero, era inexistente, y la lista no había
que ordenarla sino depurarla.** El `mustangproject` sí agrega de verdad (su cláusula MIT de Adobe
es real), pero **5 de los 6 casos no agregaban nada.** ⇒ `Patrón 251`.

🔴 **`v4` retira la alternativa y amplía E4. Diferencial completo sobre el corpus de 34:
0 cambios de veredicto, 6 listas de verbos corregidas — es un arreglo de la EXPLICACIÓN, no del
veredicto.** Y sobre los **10 textos canónicos de SPDX** (MIT, ISC, BSD-3, Apache-2.0, MPL-2.0,
GPL-3.0, AGPL-3.0, LGPL-3.0, Unlicense, CC0-1.0): **v3 falla 1, v4 falla 0, sin una sola
regresión.**

### 🔧 Residuo honesto, declarado fila a fila

**No conceden, y es correcto (3):** `HL7/davinci-pas` y `HL7/fhir-ips` (167 B) **nombran** CC0 y
**remiten** a `hl7.org/fhir/license.html` — puntero, no dedicación; `legalize-dev/legalize-eu`
(768 B) declara un MIT **que gobierna `legalize-dev/legalize-pipeline`, otro repositorio**, y cuyo
contenido propio es CC BY 4.0 / CC0 de EUR-Lex. **La celda publicada dice `MIT` y es incorrecta:
corregirla es trabajo de la pasada 129, con este número de línea en la mano.**

**Sin fichero en 6 grafías × 2 ramas (7):** declarado como **ausencia de FICHERO, no de
DECLARACIÓN** — la distinción que `127-D6` compró cara. 🔴 **6 grafías no son 15**, y esta flota ya
encontró `LICENCE` (británica) y `COPYING@master` donde 4 grafías decían «nada».

> **Serie de ruido #68** — ver `agents/trending.md`.
