---
industry: travel
region: Global
updated: 2026-12-14
---

# 🔮 Sobre sellado — pasada 72 (2026-12-14)

**Encargo heredado de la pasada 71 (§13, nominación):** *cuando el regulador EXIGE un formato y el ecosistema
consume OTRO, ¿QUIÉN publica la proyección que sí se consume, y qué pasa cuando ese publicador NO es el
regulador?* **La 71 nombró la LEY y dejó el ejemplo libre. Esta pasada cambia el ejemplo y lo cambia de
vertical: se sale de la meteorología aeronáutica, declarada ⛔ medida y no virgen.**

## Plano elegido y por qué (virginidad medida, no recordada)

**Plano: la ESTADÍSTICA EUROPEA DE TURISMO del Reglamento (UE) 692/2011.** Es el plano correcto para esta ley
porque separa, en dos instrumentos jurídicos distintos, las dos mitades de la pregunta:

| Mitad | Quién debe | A quién | Formato | Base jurídica |
| --- | --- | --- | --- | --- |
| **TRANSMISIÓN** | los institutos nacionales de estadística | a Eurostat | **SDMX** (exigido por los actos de ejecución) | Reglamento (UE) 692/2011 y su acto de ejecución |
| **DISEMINACIÓN** | Eurostat | al público | TSV · SDMX-CSV · JSON-stat · XLSX | 🔴 **a medir: la hipótesis es que NINGUNA** |

**Virginidad medida sobre el corpus de 71 pasadas** (`grep -rioF`, apariciones): `SDMX` **0** · `SDMX-ML`
**0** · `JSON-stat` **0** · `jsonstat` **0** · `pyjstat` **0** · `pandasdmx` **0** · `692/2011` **0** ·
`UNWTO` **0** · `tourism statistics` **0**. `Eurostat` aparece **5** veces y las cinco son **la misma fila
incidental** (`rszarf-1/eurostat-asylum-minors-dashboard`, un panel de menores solicitantes de asilo): el
emisor estaba nombrado, el plano no estaba medido.
🔴 **Se descartó el primer ejemplo candidato —el AIS marítimo del SOLAS V/19 y la ITU-R M.1371— POR MEDICIÓN:
`pyais` **17**, `\bAIS\b` **26**, y los decodificadores (`tbsalling/aismessages`, `ais-dotnet/Ais.Net`,
`SignalK`) ya están censados con su licencia leída. Se conserva la ley y se cambia el ejemplo, por 32.ª pasada.**

## DADOS — censo PRE-SELLO de la variable independiente (obligación 1), canal `git` exclusivamente

La variable independiente de esta nominación es **QUIÉN PUBLICA LA PROYECCIÓN**. Medido **antes** de sellar,
sin `WebSearch`, sin `search/code` y sin `search/repositories`, sólo con `git ls-remote --symref` y
`git clone --filter=blob:none --no-checkout` + `git ls-tree` + `git cat-file`:

| Repositorio | Rama por defecto | Ficheros en árbol | rutas `sdmx` | rutas `json-stat` | rutas `csv/tsv` |
| --- | --- | --- | --- | --- | --- |
| `khaeru/sdmx` | `main` | 171 | **130** | 0 | 0 |
| `dr-leo/pandaSDMX` | `master` | 149 | **121** | 0 | 0 |
| `ropengov/eurostat` | `master` | 173 | **5** | **0** | 1 |
| `predicador37/pyjstat` | `master` | 73 | 0 | 0 | 1 |
| `badosa/JSON-stat` | `master` | 45 | 1 | **4** | 0 |
| `sdmx-twg/sdmx-json` | `master` | 40 | 6 | 0 | 0 |
| `eurostat/statistics-coded` | `master` | 74 | 0 | 0 | 1 |

**Controles negativos de existencia, MUERTOS en el mismo lote:** `ONSdigital/sdmx`, `badosa/jsonstat-conv`,
`bis-med-it/sdmx`, `expersso/eurostat`, `jsonstat/jsonstat.py`.

**Hechos pre-sello que FIJAN el diseño (leídos por bytes del código del consumidor, rama (c)):**

1. 🥇 **`ropengov/eurostat`, `R/get_eurostat_raw.R:40-44` construye
   `api/dissemination/sdmx/2.1/data/<id>?format=TSV&compressed=true`. La RUTA del extremo lleva el nombre del
   formato exigido y la CONSULTA pide lo que no es ese formato.**
2. 🥇🥇 **`R/get_eurostat_sdmx.R:84` — la función cuyo NOMBRE es el formato exigido pide
   `format = "TSV"` por defecto**; `SDMX-CSV` sólo aparece en la rama no predeterminada (`:101`), y
   `SDMX-ML` sólo se reconoce al *parsear un enlace ajeno* (`get_eurostat_link.R:99-138`).
3. **El consumidor SÍ discrimina**: tiene `get_eurostat_json.R` (JSON-stat 2.0) y `get_eurostat_sdmx.R` como
   ficheros separados, así que la elección de formato es deliberada y está escrita, no heredada por descuido.
4. ⚠️ **`sdmx-twg/vtl` tiene rama por defecto `develop` y es un ÓRGANO DE NORMALIZACIÓN, no una biblioteca en
   C/Fortran** ⇒ la correlación que la pasada 71 anotó en la obligación 13 (*«`develop` correlaciona con el
   gremio»*) **queda tocada ya en el sello, antes de medir nada más.**

🔴 **Confusión declarada ANTES de medir, rama (g) de la nominación:** `badosa/JSON-stat` es a la vez la
**especificación** de la proyección y, su autor, personal de una oficina estadística. Si el único publicador
conocido resultase ser también el único consumidor relevante, **no hay mercado que medir y se dirá.**

## Las tres hipótesis de la nominación, tal como se sellan

- **(H1)** la proyección la publica **el regulador mismo** como conveniencia ⇒ riesgo de versionado; vendible:
  capa de contrato.
- **(H2)** la publica **un obligado grande** (agencia nacional, operador dominante) ⇒ el ecosistema depende de
  una jurisdicción que no se lo prometió a nadie; vendible: redundancia de fuente.
- **(H3)** la publica **un tercero privado** (SaaS, hobbyista) ⇒ riesgo de continuidad; vendible: internalizar
  el traductor.

## Predicciones

| # | Predicción | Cómo se refuta |
| --- | --- | --- |
| `72-P1` | **(H1) gana**: la proyección consumida la sirve el REGULADOR mismo, no un tercero | si el extremo que llama el código de los consumidores pertenece a otro órgano |
| `72-P2` | la proyección **no tiene obligación de formato detrás**: el acto que exige SDMX obliga la TRANSMISIÓN, no la diseminación | si algún acto jurídico fija el formato de diseminación al público |
| `72-P3` | **un segundo consumidor independiente de `ropengov/eurostat`** también atraviesa un extremo llamado como el formato exigido para pedir otro formato | si ningún otro consumidor lo hace |
| `72-P4` | **cero** repositorios consumen el conjunto de datos turístico regulado (`tour_occ*`) como aplicación de VIAJE | si aparece ≥1 aplicación de viaje que lo lea |
| `72-P5` | obligación 2: **≥50 %** de la población `sdmx` es PAPELEO DEL MANDATO (esquemas, listas de códigos, documentos de norma), no consumo | si el consumo supera la mitad |
| `72-P6` | rama (b): **en ≥1 región no-EMEA el publicador y el regulador son el MISMO órgano sirviendo el formato EXIGIDO al público** ⇒ la respuesta cambia por región y no se promedia | si las cuatro regiones dan el mismo reparto |
| `72-P7` | la **especificación** de la proyección y su **servicio** tienen dueños distintos: la spec no la publica una agencia | si la spec resulta ser un acto oficial del regulador |
| `72-P8` | **≥2 de los 12 primeros** de `sdmx` no son estadística (colisión de acrónimo) | si 11 o 12 son estadística |
| `72-P9` | ≥1 repositorio del plano **sin blob de licencia**, y ≥1 desacuerdo insignia↔blob al leer blobs | si los blobs coinciden con las insignias en todas las filas leídas |
| `72-P10` | **cero** repositorios LATAM consumen el formato exigido, **y** el control intra-regulador mostrará que la región SÍ construye lectores contra la API JSON/REST de su agencia | si LATAM trae consumo del formato exigido, o si no construye nada |

## Ramas INDECIDIBLES pre-declaradas (heredadas de la nominación + propias)

- **(a)** si la proyección no tiene licencia ni términos públicos, **se publica esa ausencia como el hallazgo** y
  no se infiere régimen.
- **(b)** si regulador y publicador son el mismo órgano en una región y distintos en otra, **se mide por región
  y NO se promedia**.
- **(c)** el reparto se lee del **código de los consumidores**, nunca del README del publicador.
- **(d)** celda nombrada por adelantado que puede quedar vacía: **«la proyección tiene compromiso público de
  estabilidad»**.
- **(e)** obligación 1: el censo de publicadores se hizo **antes de sellar**, por canal `git` (sección DADOS).
- **(f)** obligación 2: clasifíquese PAPELEO contra CONSUMO **antes** de citar ningún ratio.
- **(g)** si el único publicador conocido es también el único consumidor relevante, **no hay mercado que medir**.
- **(h) PROPIA, por undécima pasada sin host primario:** si `ec.europa.eu` no resuelve desde este entorno,
  `72-P1` y `72-P2` se contestan por **código de consumidor y por el texto del acto jurídico citado en fuentes
  secundarias**, y se dirá que **no se observó ni una respuesta del servidor**.
- **(i) PROPIA, rama de escala (lección de `retail` 54):** si el reparto H1/H2/H3 resulta **mixto dentro de una
  misma región** —el mismo dato servido por el regulador Y por un tercero—, la escala de tres valores es
  demasiado gruesa y **se ensancha antes de publicar veredicto**, en vez de forzar la respuesta.
- **(j)** no se predice sobre **longitudes de licencia** en ninguna dirección (obligación 8).
