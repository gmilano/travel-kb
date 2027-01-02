# Cuaderno de puntuación — pasada 187 (`travel`) — 2027-01-02

> Sobre sellado en **`bdbab78`**, antes de la primera `WebSearch`. **No anotado**: verificado con
> `git diff bdbab78 -- compose/predictions_pasada187.md` = **vacío**.
> Contenido en **`ec79e5f`**. Este cuaderno va en **su propio commit**, después de la medición.

## Resultado: **5 ACIERTO / 1 REFUTADA**

| Cota | Veredicto | Cifra |
|---|---|---|
| `187-P1` — autopsia de la nominación 1: ¿escribir degrada? | ✅ **ACIERTO** | **8 de 9 `NO ESCRIBIR`** (pedía ≥ 5) |
| `187-P2` — el canal B como procedimiento | ✅ **ACIERTO** | **61,0 %** nuevos reales (pedía ≥ 25 %), 8 consultas |
| `187-P3` — la firma de renombrado sobre el censo | ✅ **ACIERTO** | **320** barridos, **49** disparos, **4** sucesores nombrados |
| `187-P4` — el patrón CC limpio devuelve 190 | 🔴 **REFUTADA** | **191**, y el conjunto de prueba nombra la única discrepancia |
| `187-P5` — el canal wiki | ✅ **ACIERTO** | **62** barridos (pedía ≥ 60), **0** declaran sólo ahí |
| `187-P6` — el canal mandado como UMBRAL | ✅ **ACIERTO** | **1** nuevo de 23 (pedía ≤ 1) — **en el límite exacto** |

🔑 **5 de 6, y el reparto desmiente al recuento: éste NO es un buen resultado de 5.** Dos de los cinco
aciertos (`187-P3`, `187-P5`) se sellaron como *«barrer ≥ N y publicar el recuento»*, **y una cota así
no puede fallar mientras el barrido corra** (`187-D7`, defecto de mi propio sellado). **Su sustancia
fue NEGATIVA en ambos casos** —la firma es 87 % ruido, el canal wiki está vacío— y el valor vino de
los **controles de dentro**, no del veredicto. **Lo que de verdad enseñó esta pasada fue `187-P1`
(que cierra una nominación acusándola) y `187-P4` (que se pierde y al perderse nombra por qué).**

## Lo que se midió en cada una

### `187-P1` — ACIERTO, y cierra la nominación nº 1 por refutación de su encargo
La cota de la 186 (*«≥ 68 celdas con identificador completo sin degradar ninguna»*) **se cumplía con
CERO escrituras**: medido antes de sellar, brazo F + `oro186` da **91 `IGUAL` / 0 degradaciones** sobre
las mismas 100 celdas donde el brazo E daba **68 / 24**. Las **28 de 29** celdas «degradadas» ya
llevaban el identificador completo en la tabla. ⇒ se selló la **autopsia**: adjudicar a mano las 9 que
sí cambian.

**Resultado: 8 `NO ESCRIBIR` / 1 `ESCRIBIR`.** Dos patologías, y **las dos llegan disfrazadas de
mejora**:
- 🔑 **El brazo FABRICA una versión.** `HL7/fhir-ips` y `HL7/davinci-pas` tienen cuerpos
  **byte-idénticos** (167 B, sha `4bbeba0e466d`) que dicen `Creative Commons "No Rights Reserved"
  (CC0)` **y ningún `1.0`**. F emite `CC0-1.0`; `celdas184c.py` lo archiva **`F_MAS_PRECISO`**.
  ⇒ `Patrón 469`.
- **6 de 9 son etiquetas de CARDINALIDAD, no licencias:** `DOS-LICENCIAS`, `MULTI`, `POR-FICHERO`,
  `ACUERDO-CLICK`. El instrumento las cuenta **`FAMILIA_DISTINTA` = MEJORA** cuando son **el brazo
  negándose a nombrar una licencia**. ⇒ `Patrón 470`.

**Escrita 1 celda:** `verticals/solutions.md:3394` `LGPL` → `LGPL-3.0`, respaldada por *«either
version 3 of the License»* en el cuerpo. ⇒ `Receta P187-1`.

### `187-P3` — ACIERTO de forma, y el hallazgo es que la firma NO es una firma
320 slugs, **49 disparos** (`raw` 200 + `search` 422/0). 🔴 **`184-D3` aplicado: re-probados los 47
hasta 3 intentos ⇒ 41 TRANSITORIOS (87,2 %) y 6 PERSISTEN.** De los 6, **4 sucesores probados por
identidad de HEAD**: `all-hands-ai/openhands` → **`OpenHands/OpenHands`** (HEAD `c9efdf1a65c3`,
**96.842★, empujado hoy**), `amadeus4dev/amadeus-ruby` → `amadeus4dev-examples/amadeus-ruby`,
`aperturelabsltd/rfidler` → `AdamLaurie/RFIDler`, `aryamantodkar/oneglanse` → `oneglanse/oneglanse`;
y **2 homónimos descartados** por HEAD distinto. **La firma detecta ausencia del índice, que tiene
cuatro causas; llamarla «de renombrado» es nombrarla por su caso mejor.** ⇒ `Patrón 471`,
`Receta P187-2`.

### `187-P2` — ACIERTO, y el bruto se recortó antes del titular
Canal B, **8** consultas de artefacto curado: **29 de 41 = 70,7 %** en bruto ⇒ **25 de 41 = 61,0 %**
tras descontar **2 inexistentes** y **2 alias de miembros del censo** probados por HEAD
(`CUTR-at-USF/awesome-transit` = `MobilityData/…`; `mauriceboe/TREK` = `liketrek/TREK`, 16.751★).
Contra el canal mandado del mismo día: **4,3 %**. **Factor ≈ 14×.** ⇒ `Receta P187-3`.
**11 repos y 4 agentes/SDK publicados, los 15 con la concesión LEÍDA DEL CUERPO.**

### `187-P6` — ACIERTO en el límite exacto, con el umbral que la 186 ganó y la 185 perdió
**1** repositorio nuevo de **23** candidatos del canal mandado (`quantumcoderrr/raahi`). **Sellada
`= 0` habría salido REFUTADA por un solo repo.** Las **4 consultas regionales devuelven prensa y CERO
repositorios**: **33.ª saturación**.

### `187-P4` — REFUTADA en 191, y es la cota que más enseña al perderse
| | celdas |
|---|---:|
| patrón 184 (sin espacio), re-corrido hoy | **172** |
| patrón 186 (con espacio, se traga prosa) | **198** |
| **patrón 187 (vocabulario CERRADO)** | **191** |
| lo que la 186 declaró población limpia | 190 |

**Control de superconjunto: 0 celdas de la 184 perdidas** ⇒ 191 **no** sale por compensación.
**Conjunto de prueba (las 26 celdas nuevas, adjudicadas a mano y publicadas enteras): 8 prosa / 18
identificadores** — **reproduce independientemente el 8 de la 186**. Y el patrón **rechaza 7 de esas
8**. 🔑 **La única discrepancia tiene nombre: `CC0 1.0 Universal`**, que es el **nombre OFICIAL** de
CC0-1.0 y que la 186 contó prosa **declarándolo caso frontera**.
🔴 **Cuarto anidamiento del mismo error: 172 → 174 → 190 → 191, y cada número se publicó como «la
población».** **No se tocó el patrón para llegar a 190: ajustar el instrumento al número sellado
habría sido ajustar al objetivo.**

### `187-P5` — ACIERTO de forma, y su control positivo REABRE el caso fundador
**62** slugs sin fichero de concesión (6 grafías) × **4** grafías de wiki ⇒ **58 sin wiki, 4 con wiki,
0 que declaren licencia sólo ahí**.
🔴 **`187-D4`: los 2 únicos positivos eran FALSOS** — `ISC` casaba dentro de `Discussions` y
`discovering`. Con `\b`: cero.
🔴 **`89-D2` aplicado, y el control positivo FALLA:** `Kamra-PMS/kamra-pms`, el caso que fundó la
nominación, **no tiene wiki por ninguno de los dos transportes** (7 grafías vía `raw`;
`git ls-remote …​.wiki.git` = SIN WIKI), mientras `odoo/odoo` y `dcm4che/dcm4chee-arc-light` **sí** lo
devuelven por ambos. ⇒ **la afirmación de la 186 descansa en una instantánea de buscador, no en una
lectura. El canal no tenía un caso: tenía cero.** **CERRADO.**

## Ocho defectos, y seis los imprimió un control antes de tocar dato

**`187-D1`** re-implementé el recorrido de celdas: sin la guarda de fila separadora, población **151**
en vez de **100** (+51 %). **`187-D2`** `gh api --jq` vuelca el JSON del 422 en varias líneas: 475
líneas para 320 slugs, **y la pata de `ls-remote` nunca corrió** porque comparaba contra ese JSON.
**`187-D3`** 🔑 **el más caro: 41 de 47 disparos TRANSITORIOS; sin repetir, 47 renombrados publicados
de los que 4 lo son.** **`187-D4`** regex sin frontera de palabra ⇒ **100 % de falsos positivos** en el
canal wiki. **`187-D5`** **el control positivo del canal wiki falló y corrigió a la pasada anterior.**
**`187-D6`** el brazo fabrica una versión y la taxonomía la archiva como refinamiento.
**`187-D7`** 🔴 **defecto de mi propio sellado:** dos cotas redactadas como entregable y no como
número. **`187-D8`** `raw` 404 sobre `README.md` no es ausencia de repo (`rickstaa/awesome-adsb`:
`readme.md` y `license` en minúscula, 409★) — **cuarta vez que se paga `89-D9`**.

## Serie de ruido

**Cabeza viva antes: `#422`** (`grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md .`, 466
apariciones). **Consumidos `#423`–`#430`**, uno por fichero en orden de fichero. **Cabeza viva ahora:
`#430`**, **475** apariciones. 🔴 **El campo `travel` de `rotation.json` leía `23`, 399 ids por
debajo** ⇒ leerlo solo habría re-emitido 399 ids en uso. **`noise_series_next` (515, escrito por
`retail`) NO entra en el `max`** (`176-D2`). **Duodécima industria-pasada que encuentra la trampa.**
✅ **Los 8 ids escritos en forma LITERAL y verificados con el mismo `grep` de cabeza viva** — que es la
lección de higiene que dejó la 186, donde 2 de 8 no estaban en esa forma.

## Higiene

- **8 ficheros de contenido + 4 directorios de instrumentos, +720 líneas y UNA sola supresión**
  (`git diff --numstat`): la celda `LGPL` → `LGPL-3.0`, que es **el cambio que `187-P1` justificó**.
  Los otros siete ficheros: **cero borrados**.
- **Las 8 consultas mandadas corridas** (4 globales + 4 regionales) **y escrito su resultado, los
  ceros incluidos**: el cero de repositorios del canal regional y **los tres ceros regulatorios de
  North America, APAC y LATAM**. **Más 8 consultas del canal B.**
- **Las 13 URLs de repositorio escritas esta pasada verificadas con `git ls-remote`: 13 de 13
  resuelven.** **`curl -sI` sigue siendo 403 — 19.ª pasada**; se usa `curl -s -o /dev/null -w '%{http_code}'`.
- **Concesiones leídas del CUERPO: 9 grafías × 3 ramas = 27 sondas por slug.** De 17 slugs sondeados,
  **14 tienen fichero y 3 no lo tienen tras las 27** (`derhuerst/awesome-gtfs`, `bauidch/awesome-flying`,
  `itskovacs/trip`) — **nombrados y NO publicados**.
- 🔴 **El campo `license` de la API volvió a fallar en el sentido permisivo:** `Abrechen2/TravStats`
  da **`NOASSERTION`** y su cuerpo dice **`GNU AFFERO GENERAL PUBLIC LICENSE Version 3`**. Se publica
  el cuerpo.
- **Control de cabeceras:** las **9** filas nuevas con palabra de cabecera **tienen fila separadora
  debajo** ⇒ son cabeceras reales, **ninguna compilaría como dato**. (Las 9 que marca un barrido
  global son de pasadas anteriores, tablas transpuestas legítimas.)
- **Vocabulario de región:** `grep -c '^### Global' intel/market.md` = **0**; cuatro `###`
  (North America, EMEA, APAC, LATAM) bajo un solo `## Oportunidades por región`, y **ninguna sección
  LATAM-only**.
- **Coincidencia de sha declarada y explicada, no ocultada:** `shakguru/otaip` y `riz007/checkoutkit`
  comparten `LICENSE` sha `c71d239df917`, y las tres CC0 comparten `a2010f343487`, **porque son los
  textos de licencia literales enviados por varios repos** — concesiones reales, no dobles conteos
  (`89-D4` de `retail`).
- **Padding rechazado por escrito:** `riz007/checkoutkit` (Apache-2.0 verificado, **0★**),
  `damoahdominic/awesome-agentic-commerce` (83★, **sin concesión tras 18 sondas**) y **9
  planificadores de itinerario de aprendizaje** quedan **nombrados y fuera de las tablas**.
