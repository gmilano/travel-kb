# Sobre sellado — pasada 150 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera búsqueda y de la primera sonda de población.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada150.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

## Convenciones medidas en código antes de escribir nada

No copiadas de `retail` ni de `media`. Medidas en ESTE repositorio, con el comando al lado:

- idioma **español**; unidad **`pasada NN`**, cerrada en la **149** (`git log --format=%s -1` → *«149:
  marcador - 2 ACIERTO 5 REFUTADA…»*).
- rama de `gmilano/travel-kb` = **`main`** (`git ls-remote --symref origin HEAD` → `ref: refs/heads/main`).
- **NO hay `Makefile`** (`ls Makefile` → *No such file or directory*). `make gate` / `make accuse` son de
  `media`; invocarlos aquí sería un control **FABRICADO**.
- los dos `trending.md` **PREPEND**: `agents/trending.md` en la línea **17**, `repos/trending.md` en la
  **16** (`grep -n '^## 2026-' <f> | head -1`).
- los otros seis **APPEND al final**: `## Pasada 150 (2026-12-31) — titular` en `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md`; `## Añadido 2026-12-31 (pasada 150) — titular` en
  `intel/trends.md`, cerrando con `### 🥇 NOMINACIONES PARA LA PASADA 151`.
- `intel/market.md`: `## Oportunidades por región — pasada 150 (2026-12-31): titular` con **cuatro `###`
  (North America · EMEA · APAC · LATAM) y NINGÚN `### Global`**, precedido de `## Tamaño de mercado —
  pasada 150 addendum` y seguido de `## Pasada 150 — lectura cruzada entre regiones` y
  `### 🔧 Higiene de esta pasada`.
- `compose/patterns.md`: **`## Patrón NNN` en secuencia GLOBAL** (máximo local **333**, medido con
  `grep -ohE '^## Patrón [0-9]+' | sort -n | tail -1`) y **`## Receta P150-{n}` por pasada** (máxima local
  `P149-3`).
- Ids de esta pasada: cotas **`150-Pn`**, defectos **`150-Dn`**, huecos **`150-Gn`**.
- Instrumentos en **`compose/code/p150-concesion/`**.

### Serie de ruido: `#90`, por continuidad y por PRESENCIA

Cabeza viva **`#89`**, contada por **PRESENCIA**: **presente en los 8 entregables**
(`grep -ciE 'ruido #89([^0-9]|$)'` = 1 en los ocho). Esta pasada consume **`#90`**.

🔴 **NO se publica desde el máximo del fichero.** El máximo bajo etiqueta sigue siendo **`#245`**,
numeración **ABANDONADA** de las pasadas 76–77; leerlo saltaría 155 ids. Tampoco desde el campo de flota de
`rotation.json`, que sigue diciendo **`23`**, **66 ids por debajo de `#89`** — décima pasada que el campo
de flota está por debajo del contenido real de esta KB.

## Batería de controles de canal, corrida ANTES del sello y declarada aquí

| # | canal | resultado | consecuencia para esta pasada |
|---|---|---|---|
| C1 | `git ls-remote --symref origin HEAD` | `refs/heads/main` | rama de push resuelta, no supuesta |
| C2 | `ls Makefile` | ausente | ningún `make` se invoca |
| C3 | `grep -n '^## 2026-'` | 17 / 16 | los dos `trending.md` PREPEND ahí |
| C4 | extractor de ruido por presencia | `#89` en **8/8** | cabeza = `#89` ⇒ consume `#90` |
| C5 | `gh api search/repositories` | **200**, `total_count=5.921` | **VIVO**: da `default_branch`, `license.spdx_id`, `stargazers_count`, `pushed_at` |
| C6 | `raw.githubusercontent.com` | POS **200 / 1.082 B** (`caiofelipe04/Roteiro-de-Viagem`) · NEG **404** (`inventado/no-existe-9999`) | canal de concesión en bytes, con control negativo al lado |
| C6b | `curl -I https://github.com/...` | **403** | 🔴 **`149-D6` re-medido: el gate de URL del prompt de ingesta NO se puede correr contra `github.com` en esta sesión.** Toda verificación de URL va contra `raw`. |

🔴 **El hueco de Chile (`148-G1`) no se sella por décima vez.** `149` midió que el canal HTTP a
`www.sernatur.cl` devuelve **403 `connect_rejected`** por política de red de la sesión. **Sellar una cota
sobre un instrumento que no puede correr sería fabricar un control** (`Patrón 301`). Se re-declara el hueco
con su causa; no se le pone bar.

🔴 **El centinela de novedad NO se escribe en ningún entregable** (`Patrón 331`, `149-D1`): se **genera en
el momento** de correr `150-P7` y **no se cita con su cadena completa en ninguna parte**. La 148 lo
publicó al documentarlo y la 149 lo encontró invertido: el control negativo devolvió **3** donde debía
devolver **0**.

## Censo pre-sello, CERO RED, declarado en vez de escondido

Para definir la **población** de `150-P1` se re-corrió `matriz149.py` sobre los TSV ya commiteados en
`compose/code/p149-matriz/`, **sin una sola petición de red**. Reproduce exactamente el resultado de la
149: **219 concuerdan · 7 más permisivo · 3 más restrictivo · 41 residuo · 1 sin rango**.

**Las diez discrepancias, nombradas aquí antes de medir** (son la población de `150-P1`, no su resultado):

| # | slug | familia en la KB | lo que leyó el lector v2 | dirección |
|---|---|---|---|---|
| 1 | `cdvcz/datex2` | BSD-3-Clause | `SIN-CONCESION (reservados)` | permisiva |
| 2 | `python-metar/python-metar` | BSD | `SIN-CONCESION (reservados)` | permisiva |
| 3 | `scrapinghub/extruct` | BSD-3-Clause | `SIN-CONCESION (reservados)` | permisiva |
| 4 | `zoranbosnjak/asterix-specs` | BSD-3-Clause | `SIN-CONCESION (reservados)` | permisiva |
| 5 | `0lucamarangon-qhse/green-claims-it` | MIT | `Creative Commons` | permisiva |
| 6 | `Qloapps/QloApps` | MIT | `Mozilla Public License` | permisiva |
| 7 | `apache/ofbiz` | Apache-2.0 | `Creative Commons` | permisiva |
| 8 | `ryersondmp/sa11y` | GPL-2.0 | `MIT License` | restrictiva |
| 9 | `tbsalling/aismessages` | GPL | `Creative Commons` | restrictiva |
| 10 | `cropinghigh/sdrpp-tetra-demodulator` | AGPL | `GPL-3.0` | restrictiva |

**El censo no toca ninguna cota: ninguna cota de abajo predice un recuento de celdas, todas predicen el
resultado de LEER LOS BYTES con un lector distinto**, que es lo único que el censo no puede saber.

### Lo ya sabido antes de medir, declarado para que no se cobre dos veces

- El marcador de la 149 ya escribió el **diagnóstico** de cuatro de las diez (`BSD sin token BSD`; el
  **orden** del bucle; la licencia **retirada** en un fichero que narra su versionado; `EPL-2.0` fuera del
  vocabulario). **`150-P1` no mide el diagnóstico: mide si el ARREGLO lo resuelve en los bytes.**
- El marcador de la 149 ya escribió que el residuo `SIN_FAMILIA` está dominado por el **cuerpo sin
  nombre** (*«5 MIT de 11»*). **`150-P4` por tanto NO puede cobrarse esos 5**: su bar es sobre las cuatro
  familias exóticas, no sobre el residuo entero.
- La 148 ya publicó WhatsApp para `ColombIA` y la 149 midió **1 de 6** para el canal del asistente
  nacional. **`150-P6` pregunta por otra cosa —WhatsApp ATENDIDO POR HUMANOS del organismo de turismo— y
  arranca con `iPerú` y `Turismo Atiende` ya conocidos: los dos se cuentan, y se dice que se contaban de
  antes.**

## Contaminación declarada del control C5

`C5` corrió con `per_page=2` sobre la aguja `itinerary planner travel` y vio **1 item**
(`adl1995/trip-planner`, 373★, `master`, `pushed_at` 2024-02-26). **Ese slug ya está publicado en esta
KB.** Se declara en vez de esconderse: no determina ninguna de las tasas de abajo.

---

# COTAS SELLADAS

## `150-P1` — el lector que clasifica por FRASE DE CONCESIÓN (nominación 1, 🥇🥇🥇)

**Pregunta:** las diez discrepancias de la 149, ¿eran del **lector** o de la **KB**? Si eran del lector,
un clasificador que busque **la frase que concede** —y no **el nombre que aparece**— debe hacerlas
desaparecer.

**Instrumento sellado (`lector_v3_150.py`), tres reglas que v2 no tiene:**

1. **Gana la frase de concesión con el OFFSET DE BYTE MÁS BAJO**, no la primera entrada de un bucle de
   nombres. (`Patrón 330`: en v2 el **orden del bucle** decidía sobre la concesión.)
2. **`All rights reserved` / `Todos los derechos reservados` / `No permission is granted` sólo producen
   `SIN-CONCESION` si NO se encontró NINGUNA frase de concesión en todo el cuerpo.** En v2 la cláusula de
   reserva ganaba a la concesión, que es el error **inverso** al que la clase existe para atrapar.
3. **La familia Creative Commons se resuelve a su variante** (`NonCommercial` / `NoDerivatives` /
   `ShareAlike` / `BY`), porque `149-D5` midió que colapsarlas infravalora el único caso que de verdad
   bloquea un encargo (`tbsalling/aismessages` es **NC**).

**Bar:** se re-leen las **diez** discrepancias nombradas arriba con v3 y se re-adjudica cada una.
¿Cuántas **sobreviven** como discrepancia real entre la celda publicada y los bytes?
- **ACIERTO** si **≤ 2** sobreviven. **REFUTADA** si **≥ 3**.
- **Bytes:** se descargan **UNA vez** a `cuerpos/` y **los dos lectores corren sobre los MISMOS bytes**.
  Toda diferencia es atribuible al lector y a nada más. 🔴 **La rama y la grafía se leen de
  `familias149.tsv`, NO se escriben a mano** (`149-D4`: cinco 404 que parecían hallazgos y eran errores de
  transcripción).
- **Controles obligatorios, los tres antes de leer el veredicto:** positivo
  `caiofelipe04/Roteiro-de-Viagem` (v3 debe seguir leyendo MIT); negativo `inventado/no-existe-9999`
  (404); **negativo-con-positivo-al-lado** `ticiacruzcosta/planejador-viagem` (sin concesión al
  2026-12-31). 🔑 **`89-D2` de `retail`: una aserción negativa sola no es un control.**
- **RED:** ~10 sondas (las diez ya tienen rama y grafía registradas).

## `150-P2` — lo que el arreglo ROMPE (falsador de `150-P1`, en la misma pasada)

**Pregunta:** un lector nuevo que repara diez celdas, ¿cuántas rompe?
**Bar:** v3 corre sobre los **271** slugs de la muestra de la 149, **sobre los mismos bytes cacheados**.
De los slugs donde **v3 ≠ v2**, se adjudica cada uno abriendo el cuerpo. ¿En **cuántos** v2 tenía razón y
v3 se equivoca?
- **ACIERTO** en **0**. **REFUTADA** con **≥ 1**.
- 🔴 **Esta cota es la razón por la que `150-P1` no se publica solo.** `149-D3` dejó escrito que una poda
  sellada sin su falsador se retira en la pasada siguiente; aquí el falsador va al lado desde el principio.
- **RED:** ~250 sondas (una por slug con grafía ya registrada, no seis), **no las ~1.600 de la 149**.

## `150-P3` — el censo contra las marcas `❌` / `✅` (nominación 2, 🥇🥇🥇, CERO RED)

**Pregunta:** los **31** slugs con *«más de una familia registrada»*, ¿son **contradicciones** de esta KB o
son **las correcciones de esta KB cosechadas como si fueran sus errores** (`149-D2`)?
**Bar:** se adjudica cada uno de los 31 leyendo las líneas que lo citan y su marca (`❌`, `✅`, `⚠️`,
`corrige`, `corregido`, `era`, `antes`). ¿Qué fracción resulta ser **par corrección-corregido**?
- **ACIERTO** si **≥ 16 de 31** (mayoría) son pares corrección-corregido. **REFUTADA** si **≤ 15**.
- 🔴 **Hasta que esta cota se resuelva, ninguna cifra derivada del censo de familias es publicable**, y la
  cifra «31» se publica **con** el aviso, como ya hizo la 149.
- **RED: CERO.**

## `150-P4` — las cuatro familias que faltaban en el vocabulario (nominación 4, 🥇🥇)

**Pregunta:** el residuo `SIN_FAMILIA`, ¿tiene familias **exóticas** dentro, o es todo cuerpo sin nombre?
**Bar:** se añaden **`EPL`, `OSL`, `AFL` y `CDDL`** al vocabulario de v3. Sobre los **11** cuerpos
`SIN_FAMILIA` de la 149 (nombrados en `residuo149.tsv`), ¿resuelve **cada una de las cuatro** familias
**≥ 1** celda?
- **ACIERTO** si **las cuatro** resuelven ≥ 1. **REFUTADA** si **alguna** resuelve **0**.
- 🔑 **El bar es el de la nominación, palabra por palabra, y se sella sabiendo que es duro: el marcador de
  la 149 ya dijo que 5 de los 11 son MIT sin nombre. Si sale REFUTADA, lo que enseña es que la nominación
  pidió vocabulario donde el problema era otro** — y eso vale más que moverle el bar.
- **RED:** cero adicional (reusa `cuerpos/`).

## `150-P5` — ¿el sesgo de `stars` es de `travel` o de la FLOTA? (nominación 3, 🥇🥇, re-sello)

La 149 lo midió y salió **REFUTADA por 1 estrella y 3 días**. **El bar no se movió después de ver los
datos: se re-sella con el margen que la propia 149 propuso, y en DOS agujas de DOS industrias distintas.**

**Bar:** para **cada una** de las agujas **`gestion de inventario`** (enterprise/retail) y
**`historia clinica electronica`** (healthcare), enumeradas por `updated` y por `stars` (30 + 30,
`gh api search/repositories`): ¿el **techo de estrellas** del lote por `updated` es **≤ 10**★ **Y** la
**mediana de `pushed_at`** del lote por `stars` es **≥ 600 días** más vieja que la del lote por `updated`?
- **ACIERTO** si **las dos agujas** cumplen **las dos** condiciones. **REFUTADA** si cualquiera falla.
- 🔴 **Obligación sellada: los repositorios que devuelva esta cota NO SE PUBLICAN como filas de `travel`.**
  No son de esta industria. El resultado va a `intel/trends.md` como hallazgo **de método**.
- **RED:** 4 consultas.

## `150-P6` — el canal WhatsApp ATENDIDO POR HUMANOS (nominación 5, 🥇🥇)

**Pregunta:** el hallazgo de la 149 —el comprador público de LATAM ya paga un canal WhatsApp atendido por
personas y no tiene agente detrás— ¿es de dos países o es el patrón de la región?
**Bar:** de los **8 países sellados en la 148** —**México, Brasil, Argentina, Colombia, Chile, Perú,
Costa Rica, República Dominicana**— ¿para cuántos `WebSearch` reporta un **canal WhatsApp oficial del
organismo de turismo** (nacional), **atendido por personas o sin agente declarado**?
- **ACIERTO** si **≥ 4 de 8**. **REFUTADA** si **≤ 3**.
- 🔴 **El sustantivo, antes de medir:** el bar dice **reportado**, no **verificado**. `C7` dejó esta KB sin
  canal de sonda a los sitios oficiales, así que **un acierto prueba cobertura de prensa y de portal, no
  despliegue**, y no se le permite afirmar lo segundo.
- **RED:** hasta 8 consultas.

## `150-P7` — el canal obligado, tramo REGIONAL

Las **4 consultas regionales** del prompt de ingesta (`AI travel {región} 2026 adoption regulation
players`) devuelven **0 slugs NUEVOS de `github.com`** (nuevos = no presentes ya en los ocho entregables,
medido con `grep -rilF`).
- **ACIERTO** en **0**. **REFUTADA** con **≥ 1**.
- **Control de novedad obligatorio:** un centinela **generado en el momento**, nunca publicado, debe dar
  **0** ficheros en `grep -rlF`, **con dos positivos al lado** que den ≥ 1. Sin el positivo, un cero no se
  distingue de un `grep` roto (`148-D6`), y sin la generación en el momento el centinela se invierte
  (`149-D1`).

## `150-P8` — el canal obligado, tramo GLOBAL

Las **4 consultas globales** del prompt devuelven **≥ 1** repositorio **NUEVO** que supere el filtro de
esta KB (existe por `search/repositories`, **en dominio de travel**, y con **concesión leída en bytes**).
- **ACIERTO** con ≥ 1. **REFUTADA** en **0** — que sería la **sexta** pasada de doble cero y la **tercera**
  por redundancia (`Patrón 328`).
- 🔴 **Obligación sellada:** un repositorio que venga de una consulta global **no se mezcla** con la
  población de `150-P1`/`150-P2` para inflar ninguna cuenta, y **un repositorio fuera del dominio de
  travel no se publica como fila de travel aunque tenga licencia verificada** (obligación de la 147).

---

## Obligaciones de esta pasada (se cumplen aunque las cotas fallen)

1. **Ninguna fila sin URL real, licencia leída y descripción propia.** Cero filas de ejemplo, cero
   cabeceras publicadas como datos.
2. **Toda celda de ausencia lleva su fecha de lectura** (`Receta P142-2`).
3. **Ninguna referencia nueva en forma `fichero:línea`** (`Patrón 319`): slug + contenido.
4. **Las cuatro regiones se escriben las cuatro**, y si una no da nada se dice que no dio nada.
5. **Ninguna cifra se convierte en tasa si el numerador y el denominador son de objetos distintos**
   (`146-D2` / `Patrón 315`).
6. **El bloqueo de rotación se mide, no se narra**: se lee `origin/main` de `gmilano/globant-kb` y se
   publica el valor leído.
7. 🔴 **Las filas que `150-P1` confirme mal publicadas SE CORRIGEN en su sitio, con la celda vieja
   citada.** La 149 no encontró ninguna; si esta encuentra alguna, encontrarla y no arreglarla sería peor
   que no buscarla.
8. 🔴 **El centinela de novedad no se escribe en ningún entregable** (`Patrón 331`).
