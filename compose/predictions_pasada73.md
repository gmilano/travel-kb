# Sobre sellado — pasada 73 (travel)

**Sellado:** 2026-12-14T22:06Z, **antes** de la primera llamada a `WebSearch`, **antes** de la primera
llamada a `search/code`, y **antes** de medir el brazo de TERCEROS (actividad, fechas, licencias).

**Nominación heredada de la pasada 72 (§13):** *cuando el organismo oficial publica su propio adaptador en un
espacio donde ya publicaban terceros, ¿los DESPLAZA (H1), los COMPLEMENTA (H2), o no causó nada porque sólo
publica donde el ecosistema ya era grueso (H3, selección)?* **Se honra la LEY y se elige el ejemplo por
medición.**

## Plano elegido y por qué (virginidad MEDIDA, no recordada)

**DATEX II** — el estándar europeo de información de tráfico por carretera (CEN/TS 16157 · EN 16157), exigido
por la **Directiva 2010/40/UE** y sus reglamentos delegados (**885/2013** áreas de estacionamiento de camiones,
**886/2013** información mínima universal sobre seguridad vial, **2022/670** información de tráfico en tiempo
real), a través de los **Puntos de Acceso Nacionales (NAP)**.

Censo local sobre las 72 pasadas de esta KB, ejecutado antes de elegir:
`DATEX` **0** · `datex` **0** · `TPEG` **0** · `ECCAIRS` **0** · `EETS` **0** · `ITS Directive` **0** ·
`2010/40` **0** · `885/2013` **0** · `886/2013` **0** · `2015/962` **0** · `truck parking` **0** ·
`Rijkswaterstaat` **0** · `Trafikverket` **0** · `ASFINAG` **0**. **Plano virgen.**
Descartados POR MEDICIÓN y no por memoria: `GTFS` **150** · `MobilityData` **90** · `OpenTripPlanner` **43** ·
`NeTEx` **22** · `Entur` **20** (plano ya medido en las pasadas 64–69).

## DADOS antes de sellar (obligación 1: la variable independiente se mide, no se predice)

Poblaciones `search/repositories`: `datex2` **46** · `datex ii` **51** · `datex` **301**.

Brazo OFICIAL, fechado por **canal `git`** (`git log --reverse`), nunca por README ni *release* (rama (c)):

| Repositorio oficial | Primer commit | Último commit | Commits | Qué es |
| --- | --- | --- | --- | --- |
| `DATEX-II-EU/Profiles` | **2023-06-07** | 2024-05-21 | 125 | perfiles del modelo |
| `DATEX-II-EU/Extensions` | **2023-06-07** | 2026-07-30 | 84 | extensiones del modelo |
| `DATEX-II-EU/datexiimodel` | 2024-03-19 | 2026-02-22 | 7 | modelo UML |
| `DATEX-II-EU/DatexII` | 2024-07-02 | 2024-09-02 | 6 | rastreador de incidencias |
| `MobilithekDE/AFIR-DATEX-II-Recharging-Profil` | 2025-03-10 | 2026-04-10 | 102 | perfil de datos (NAP alemán) |
| `napcore-tools/web-awesome_napcore_tools` | 2025-10-22 | 2026-12-07 | 372 | catálogo de herramientas |
| `datex2-tools/datex2-xml2json` | 2026-03-09 | 2026-12-14 | 146 | conversor XML→JSON |

**Ventana declarada ANTES de mirar (rama (i)):** **2014-09-12 → 2026-12-14**. **Entrada del brazo oficial:
2023-06-07.** Hay por tanto ~8 años y 9 meses de era de terceros antes de la primera publicación oficial ⇒ la
rama **(a)** (*pregunta no contestable por falta de terceros anteriores*) **NO dispara en EMEA**.

**Rama (b) — edad del oficial declarada ANTES de mirar a los terceros:** el oficial más antiguo tiene **3,5
años** y el conversor más antiguo del grupo `datex2-tools` **9 meses**. La ventana de medición es suficiente
para el primero; **para los conversores de 2026 se declara de antemano que un apagado posterior sería
«demasiado pronto», no (H2)**.

**Rama (g) — CONFUSIÓN POR DUEÑO COMÚN, DECLARADA EN EL SELLO:** `jonas-jaderberg` es a la vez **dueño de un
repositorio de tercero del plano** (`jonas-jaderberg/jsonschema`, 2021-03-23, *Test DATEX II json schema*) **y
el primer committer del oficial `DATEX-II-EU/Extensions`** (59 de 84 commits). El brazo oficial y el brazo de
terceros **comparten persona**, y eso se sabe antes de sellar. Además: `DATEX-II-EU/Extensions` recibe commits
de `@ndw.nu` (**NDW, el NAP neerlandés**) y de `vianova.no` (consultora).

**Obligación 2 — canal del censo decidido ANTES de contar:** DATEX II es **las dos cosas**: un **formato que se
nombra** en el nombre del repositorio *y* un **identificador que se escribe dentro del código** (el espacio de
nombres `http://datex2.eu/schema/`). **Se censan los dos canales y se publican los dos denominadores.**

## Predicciones (cada una con denominador y con su rama indecidible)

| # | Predicción | Denominador declarado | Rama indecidible pre-declarada |
| --- | --- | --- | --- |
| `73-P1` | **(H2) COMPLEMENTO gana**: ≥3 repositorios de terceros distintos tienen ≥1 commit **posterior** a 2023-06-07 | ~20 repos de tercero en las cabezas leídas de `datex2`+`datex ii` | 🔴 **si lo que publicó el oficial NO es un adaptador sino un MODELO, la pregunta de desplazamiento queda UNDEFINED SOBRE EL OBJETO y se dice, en vez de anotar (H2) por defecto** |
| `73-P2` | **cero** terceros se declaran obsoletos a favor del oficial (celda (d)) | los repos de tercero con texto legible | los que no tengan blob legible se **listan**, no se cuentan como ausencia |
| `73-P3` | el brazo oficial es **EMEA puro**: 0 adaptadores firmados por agencia de NA/APAC/LATAM | población `datex2` = 46 | los repos de recarga eléctrica (AFIR/OCPI/OICP) se cuentan aparte |
| `73-P4` | el censo por CÓDIGO devuelve **≥10×** el censo por nombre (46) | 46 repos nombrados | 🔴 si `search/code` falla o devuelve 403, **se publica el fallo, no un cero** |
| `73-P5` | **la mediana del último commit de los terceros anteriores a 2023 cae ANTES del 2023-06-07** (ya estaban apagados cuando llegó el oficial) ⇒ **(H1) es INFALSIFICABLE en este plano y (H3) es lo que queda** | los terceros con primer commit < 2023 | si ≥half siguen vivos, **(H1) pasa a ser contestable** y se contesta |
| `73-P6` | ≥1 desacuerdo insignia↔blob **y** ≥1 repositorio sin fichero de licencia | los repos con blob leído por bytes | ninguna: ambas mitades son contables |
| `73-P7` | ≥1 repositorio del **organismo de normalización** no lleva licencia ninguna | los 9 repos de `DATEX-II-EU` | — |
| `73-P8` | **cero** repos del plano firmados por dueño LATAM, **y el control intra-región dispara** (la región sí publica código de tráfico bajo otra norma) | población `datex2` = 46 | si el control no se puede medir, se declara hueco |
| `73-P9` | **en Norteamérica el orden se INVIERTE**: la especificación oficial análoga (**WZDx**, USDOT) tiene repositorio oficial **MÁS ANTIGUO** que sus adaptadores de tercero | población del token `wzdx` | si `wzdx` < 5 repos, la comparación regional **no se hace** |
| `73-P10` | el token `datex` es **≥40 % ruido** (no-tráfico) en su cabeza de 30 | cabeza de 30 de 301 | — |

## Lo que NO se sella (ya está medido arriba y sería trampa)

Que `datex2-tools` **no** es una agencia (sus committers son `mfdz.de` y `binary-butterfly.de`, sociedad civil
alemana) y que `napcore-tools` lo construye un contratista (`tamtamresearch.com`, 358 de 372 commits) **ya
estaba medido antes del sello** y por eso **no se anota como acierto**.
