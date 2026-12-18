---
industry: travel
region: Global
updated: 2026-12-18
---

# Sobre sellado — pasada 74 (travel)

**Sellado:** 2026-12-16T08:4xZ, **antes** de leer UN SOLO árbol de primer commit, **antes** de clonar
ningún repositorio del brazo medido y **antes** de toda llamada a `search/code`.

⚠️ **DECLARACIÓN DE HONESTIDAD QUE EL SELLO DE LA 73 NO NECESITÓ:** esta pasada ejecutó **dos**
`WebSearch` genéricos (`top open source AI agents travel 2026 github MIT`, `github trending travel AI
2026 itinerary agent open source`) **antes** de elegir plano, cuando aún no sabía cuál sería. **Ninguna
de las dos tocó este plano ni aportó ninguno de los repositorios medidos aquí.** Se declara porque la
obligación dice «antes de la primera llamada a WebSearch» y la letra se incumplió, aunque el espíritu
—no contaminar la predicción -- se mantenga. **Un sello que se autoexime no vale; se publica el defecto.**

**Nominación heredada de la pasada 73 (§13):** *¿existe una señal **ex ante**, legible el día de publicar y
antes de que se acumule actividad, que distinga un repositorio que su dueño **hace funcionar** de uno que su
dueño meramente **publicó**?* **(H1)** aparato operativo al nacer · **(H2)** dependencia entrante del propio
dueño · **(H3)** no hay señal ex ante. **Se honra la LEY y se elige el ejemplo por medición.**

## Plano elegido y por qué (virginidad MEDIDA, no recordada)

**FIXM — Flight Information Exchange Model** (ICAO Doc 9965 / FF-ICE), el gemelo de AIXM para el **plan de
vuelo** en vez de para la información aeronáutica.

Censo local sobre las 73 pasadas de esta KB, ejecutado **antes** de elegir (unidad: apariciones en `*.md`):
`FIXM` **0** · `fixm` **0** · `flight information exchange` **0** · `FIXM Central` **0** · `FF-ICE` **0** ·
`flight filing` **0** · `interlining` **0** · `codeshare` **0** · `wayfinding` **0** · `IMO FAL` **0**.
**Plano virgen.**
Descartados **POR MEDICIÓN**, no por memoria: `AIXM` **53** · `OpenTravel` **159** · `MRTD` **120** ·
`Amadeus` **194** · `AIS` **185** · `GDS` **66** · `UIC` **63** · `PNR` **51** · `OSDM` **49**.

🔴 **CONFESIÓN DE DISEÑO, EN EL SELLO Y NO DESPUÉS:** la pregunta nominada **no se puede contestar sobre
FIXM**, porque exige **≥2 repositorios del mismo dueño, misma región y mismo deber con destinos opuestos**
(rama (a) de la 73) y **el plano FIXM entero tiene 3 repositorios, los tres de particulares distintos**.
Por eso el brazo de la nominación se mide sobre **`org:aixm` (21 repositorios, UN dueño, UNA región, UN
deber)**, que **NO es virgen (53 apariciones)**. **Se publica la mezcla: plano virgen para el hallazgo de
industria, plano ya medido para el experimento natural.** La alternativa era sellar sobre 3 repositorios
muertos de 0★ y llamar «medición» a eso.

## DADOS antes de sellar (obligación 1: la variable independiente se mide, no se predice)

Poblaciones `search/repositories` (unidad: **repositorios**): `fixm` **4.903** · `fixm in:name` **4.897** ·
`fixm in:name,description` **4.902** · `fixm flight in:name,description` **3** · `ff-ice in:name` **34** ·
`aixm in:name` **171** · `org:aixm` **21** · `org:eurocontrol` **8**.

**Brazo FIXM COMPLETO (los 3), fechado por API antes de sellar:**

| Repositorio | Dueño | Creado | Último push | ★ | Insignia |
| --- | --- | --- | --- | --- | --- |
| `songhui1984/FIXM4.1` | particular | 2020-10-10 | **2019-05-02** | 0 | NONE |
| `brentlemons/fixm-rs` | particular | 2021-11-04 | 2021-11-21 | 0 | NONE |
| `fly2plan/fixm-to-acris-flightdata-chaincode` | particular | 2021-10-01 | 2022-03-29 | 0 | Apache-2.0 |

🔴 **`songhui1984/FIXM4.1` tiene último push ANTERIOR a su fecha de creación** (2019-05-02 < 2020-10-10):
firma de **importación** de un árbol con fechas de autor preservadas. **Se declara antes de medir.**

**COHORTE DECLARADA ANTES DE MIRAR EL APARATO (rama (b), y es el corazón del diseño):**
**GitHub Actions alcanzó disponibilidad general el 2019-11-13.** Comparar «¿traía CI al nacer?» entre un
repositorio de 2015 y uno de 2025 **no mide aparato: mide ÉPOCA**. Por eso la cohorte es
**`org:aixm` creados ≥ 2019-11-01**, y se declara que `aixm/mapping_52_511` (2019-11-06) nace **7 días
antes** de la GA y entra al borde. **n = 12 repositorios.** Quedan FUERA por época los 9 de 2014–2019-07.

**Destino definido ANTES de medir** (unidad: días entre `created_at` y `pushed_at`):
**CORTO = vida < 90 días**, **LARGO = el resto**. Por la tabla ya medida arriba: **CORTO = 3**
(`TestdataGenerator` 6 d · `symbols` 0 d · `NOTAM-Production-Templates` 28 d) · **LARGO = 9**.
**3 contra 9 es una cohorte pequeña y se dice: ninguna predicción de esta pasada sobrevive a un n de 3
si el efecto no es grande.**

**CLASES DE APARATO declaradas ANTES de abrir ningún árbol (rama (c), N = 1 commit, por canal `git`):**
**CI** (`.github/workflows/*`, `.travis.yml`, `.gitlab-ci.yml`, `Jenkinsfile`, `azure-pipelines.yml`) ·
**BUILD** (`pom.xml`, `build.gradle`, `package.json`, `setup.py`, `pyproject.toml`, `Makefile`, `*.csproj`) ·
**DESPLIEGUE** (`Dockerfile`, `docker-compose*`, `helm/`, `k8s/`, `Procfile`) · **CONFIG** (`.env*`,
`application.*`, `*.properties`, `config/`) · **PRUEBA** (`test/`, `tests/`, `spec/`, `src/test`).

**Rama (g) — CONFUSIÓN POR DUEÑO COMÚN, DECLARADA:** los 21 repositorios de `org:aixm` **comparten dueño por
construcción** — ése es el diseño, no un defecto. Lo que **sí** confunde y se declara: es previsible que
compartan también *committers*, y entonces «aparato al nacer» puede medir **el hábito de una persona**, no la
intención de la organización. **Si los primeros commits de CORTO y LARGO los firma el mismo correo, el brazo
queda confundido y se dice.**

**Obligación 2 — canal del censo decidido ANTES de contar:** FIXM es **las dos cosas**: se **nombra** en el
repositorio y se **escribe dentro** (espacio de nombres `http://www.fixm.aero/`). **Se censan los dos canales
y se publican los dos denominadores con su unidad.**

## Predicciones (cada una con denominador, unidad y rama indecidible)

| # | Predicción | Denominador declarado | Rama indecidible pre-declarada |
| --- | --- | --- | --- |
| `74-P1` | **(H1) gana**: la tasa de aparato-al-nacer en LARGO es **≥2×** la de CORTO | 12 repos de cohorte (unidad: repositorios) | 🔴 si CORTO = 3 da 0 de 3, la razón es **división por cero** y se publica como tasa indefinida, **no como ∞ ni como «2×»** |
| `74-P2` | **celda (d) nombrada por adelantado APARECE**: ≥1 repositorio CORTO trae aparato al nacer ⇒ **(H1) queda ACOTADA** | los 3 CORTO | ninguna: es contable |
| `74-P3` | **FIXM no tiene NI UN repositorio oficial** firmado por ICAO, EUROCONTROL o FAA, frente a **21** de AIXM del mismo gremio | canales: `org:`, `in:name`, `in:name,description`, `repo:` enumerados | 🔴 si existe una organización oficial **privada**, el 422 no la distingue de la inexistencia y **se dice «no observable», no «no existe»** |
| `74-P4` | **(H2) FALLA como señal ex ante**: **0** de los 12 son importados por otro repositorio del mismo dueño en su primer árbol | 12 repos | 🔴 si `search/code` devuelve 403, **se publica el fallo, no un cero** |
| `74-P5` | ≥1 desacuerdo **insignia↔blob** y ≥1 repositorio **sin fichero de licencia** dentro de `org:aixm` | los blobs leídos por bytes | los ilegibles se **listan**, no se cuentan como ausencia |
| `74-P6` | el **tamaño del primer árbol** (nº de ficheros) **NO separa** los destinos: medianas a menos de 3× | 12 primeros árboles | — |
| `74-P7` | **≥1 repositorio LARGO nace con un volcado SIN aparato** (≥20 ficheros, 0 clases) ⇒ el volcado **no** predice muerte | 9 LARGO | — |
| `74-P8` | **cero** repositorios FIXM de dueño **LATAM o APAC**, **y el control intra-región dispara** (ambas regiones sí publican código aeronáutico bajo otro token) | brazo FIXM = 3 + control | si el control no se puede medir, **se declara hueco** |
| `74-P9` | los primeros commits de CORTO y LARGO **comparten ≥1 correo de committer** ⇒ brazo **confundido por persona** (rama (g) cobrada) | 12 primeros commits | si los correos están ocultos por GitHub, se **lista** el `noreply` |
| `74-P10` | la licencia **modal** de `org:aixm` es **BSD-2-Clause** y **no** la ausencia — invirtiendo la constante de `healthcare` c44 (81,3 % sin fichero) | 21 repositorios | — |

## Lo que NO se sella (ya está medido arriba y sería trampa)

- Que **`fixm in:name` = 4.897 y su cabeza de 30 es 30/30 FUERA DE PLANO** (`fixmatch`, `fixmyjs`, `fixme`,
  `fixmystreet`, `FixMath`) **ya estaba medido antes del sello** y por eso **no se anota como acierto**.
  Es, eso sí, el **peor ruido de token que esta KB ha medido**: 100 % contra el 60 % de `datex`.
- Que **`ff-ice in:name` = 34 y su cabeza es ~1/12 en plano** (flip-flops de Icestudio, `ffmpeg`+Icecast,
  mods de Final Fantasy) **también estaba medido antes del sello**.
- Que `FIXM-Central`, `fixm-central`, `eurocontrol/fixm` y `aixm/fixm` **devuelven 422** ya está medido.
