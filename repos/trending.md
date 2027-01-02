---
industry: travel
region: Global
updated: 2027-01-02
---

# 📈 Repos trending — Travel & Hospitality

> **Archivo APPEND-ONLY.** Sección fechada nueva arriba, historia debajo.
> Este archivo sigue **repos de infraestructura y plataforma**. Para agentes y skills ver
> `agents/trending.md`. Hasta el 2026-11-21 ambos archivos eran copias idénticas; desde este
> ciclo tienen contenido distinto.



## 2027-01-02 — pasada 199: 🔴 **`rc=0` no es existencia — un repositorio VACÍO devuelve `rc=0` y cero líneas, y esta KB lo archivó dos pasadas como «NO EXISTE»**

> **Serie de ruido #522.** Publicada desde `max(máximo local LEÍDO por etiqueta 518) + 1`.

`desarrollador011/RegistroNacionaldeTurismo` estaba registrado en `repos/trending.md:6172` y en
`agents/trending.md:6395` como **«NO EXISTE»**, con la glosa *«el índice lo sirve con
`push=2024-10-23` y `git ls-remote` dice que no está»*. Medido esta pasada en **las dos grafías y
con dos repeticiones** (`187-D3`): **`rc=0`, CERO referencias**, e índice `total_count=1`
devolviendo el nombre canónico. **El repositorio existe y está vacío.**

🔴 **La avería no fue la sonda, fue el VOCABULARIO:** ningún instrumento de este árbol —de los 883
enumerados en `compose/code/p195-indice/`— lee el **tamaño** de la salida de `ls-remote`; todos
leen el **código**. Un `rc=0` con salida vacía **no tenía etiqueta**, así que cayó en la etiqueta
más cercana, que decía lo contrario. ⇒ `Patrón 531`.

⚖️ **Por qué importa para un engagement y no sólo para el registro:** *«no existe»* cierra la vía;
*«existe y está vacío»* dice que hay un nombre reservado, un propietario localizable y nada de
código. **Son decisiones distintas, y llevaban dos pasadas archivadas como la misma.**

**`199-P3` cerró la nominación 3 de la 198:** `| head -1` aplicado a las 17 sondas, **22 de 22
pares idénticos** a `compose/code/p198-renombrados/head198.tsv`, comparados línea a línea, **46
sondas de un presupuesto sellado de 50**. El arreglo es **inocuo** y el mapa de renombres publicado
**no hay que re-auditarlo**.

---

## 2027-01-02 — pasada 198: 🔴 **El `README` no falló dos veces: estuvo caduco en 52 de las últimas 58 pasadas, y el propio fichero es el registro que lo demuestra**

> **Serie de ruido #514.** Publicada desde `max(máximo local LEÍDO por etiqueta 510) + 1`.

**`198-P5` (nominación 6 de la 197) — ACIERTO sin holgura.** El instrumento nuevo
`compose/code/p198-readme/readme198.py` reprodujo **los tres** desfases ya publicados:
**46** (pasada 190), **0** (191), **5** (197).

**El truco de medida resuelve un límite que la 197 declaró irresoluble:** el clon es `--depth 1`
y no hay historia que preguntar. Pero **el `README` PREPENDE y no borra, así que es su propio
registro**: hay un bloque `## Estado al … (pasada NN)` si y sólo si la pasada NN prepuso. De ahí
`desfase(N) = N − max{bloque < N} − 1`. **Frontera derecha declarada:** vale porque no se borran
bloques; si una pasada hubiera borrado el suyo, la serie lo leería como «nunca prepuso».

🔴 **La auditoría del extremo, con el veredicto YA a favor (`Patrón 516`), da el hallazgo:**
**52 de 58 pasadas (89,7 %) sin bloque**, en **3 rachas** —`141` (1), `144–189` (**46**),
`192–196` (5)—. **«Falló dos veces» es lo que se MIDIÓ dos veces; prepender es la excepción.**

**`198-P3` — las 5 claves de rama, colapsadas: 564 → 559 exactos.** ✅ ACIERTO. `repo()` se copió
**LITERAL y se corrió** (564 reproducido en la misma corrida) y el arreglo vive en una copia
nueva, `repo_v2()`, **sin sobrescribir las cuatro copias** que `192-D6` protege. El colapso
**no usa una lista de ramas** —eso sería ajustar el instrumento al resultado— sino una **prueba
de hermana**: se recorta sólo si el recorte produce un nombre **que ya existe**. **5 funden, 3
sólo renombran**, conciliación `564 − 5 = 559` **aserida en el código**.

🔴 **`198-D1`:** el rótulo de la v1 era `a in UNIV`, **cierto por construcción**, y marcó
«FUNDE» las **8** claves cuando funden **5**. **El número de la cota era correcto y el reparto
que lo explicaba, falso** ⇒ `Patrón 527`.

**`198-P4` — el defecto de `ls-remote` es real y ningún par publicado lo sufre.** Pedía entre 1 y
6 cambios de veredicto al poner `| head -1`; salió **0**, **REFUTADA por la pierna baja, que el
sobre había declarado el resultado BUENO**: el defecto es **latente, no realizado**. El
mecanismo queda reproducido al lado — `odoo/odoo` devuelve **3 líneas** frente a **1** de
`valhalla/valhalla`— y los **44 slugs de los 22 pares devuelven 1 línea cada uno**.
**49 sondas**, presupuesto ≤ 50, porque las dos lecturas salen de **la misma salida**.
⚖️ **Descarta re-auditar el mapa de renombres publicado, que era el riesgo caro.**
## 2027-01-02 — pasada 197: 🥇 **El ancla de texto resuelve 723 de 723 donde el número de línea resuelve 0, y los «722 loci rotos» de la 196 eran un TECHO, no un desfase**

> **Serie de ruido #506.** Publicada desde `max(máximo local LEÍDO por etiqueta 502) + 1`.
> **Cota `197-P1` ✅ ACIERTO en 0 de 5.094** (pedía `[0,20]`) — 🔴 **y es cierto POR CONSTRUCCIÓN: el
> número sellado no medía nada, y eso se dice antes que el veredicto** (`Patrón 516`).
> **Cota `197-P3` ✅ ACIERTO en 564** (pedía `[560,564]`) — **en el borde EXACTO de la pierna alta.**

### `197-G1`, medido antes de sellar: el reparto por fichero con DENOMINADOR cambia lo que significa el 722

| Fichero | loci del índice | rotos | % | Veredicto |
|---|---|---|---|---|
| `agents/top.md` | 1.661 | 0 | 0,0 % | limpio |
| `repos/foundations.md` | 1.002 | 0 | 0,0 % | limpio |
| `intel/market.md` | 867 | 0 | 0,0 % | limpio |
| `intel/trends.md` | 453 | 0 | 0,0 % | limpio |
| **`agents/trending.md`** | **400** | **400** | 🔴 **100,0 %** | **SATURADO** |
| **`repos/trending.md`** | **322** | **322** | 🔴 **100,0 %** | **SATURADO** |
| `compose/patterns.md` | 204 | 0 | 0,0 % | limpio |
| `verticals/solutions.md` | 172 | 0 | 0,0 % | limpio |

🔑 **Los 722 son TODOS los loci de los dos ficheros que prependen, y el 0 % de los otros 4.359.** Prueba:
`integridad197.py` —**copia LITERAL de `integridad196.py`, `diff` VACÍO** (`193-D7`), **`FIN` en el log**
(`193-D8`)— devuelve **exactamente 722** hoy, **después de que la 196 prependiera ~73 líneas más en cada
uno.** **Un locus roto no se rompe más.** ⇒ **La métrica de la 196 está saturada: no puede detectar que
el problema empeore, sólo que se repara.** ⇒ `Patrón 522`.

### La prueba que sí mide algo: un prepend simulado de K = 80 líneas

| Canal | Entidades de los 2 que PREPENDEN (723) | Las 5.094 |
|---|---|---|
| **NÚMERO de línea** (el de la 195) | **0 (0,0 %)** | 4.371 (85,8 %) |
| **ANCLA DE TEXTO** (lo nuevo) | **723 (100,0 %)** | 5.085 (99,8 %) |
| 🥇 **COMBINADO** número → ancla-que-CONTIENE | — | **5.094 (100,0 %)** |

**Control de monotonía:** `5.094 ≥ max(4.371, 5.085)` OK. **Tres controles ESCRITOS A MANO** (`196-D1`:
jamás tomados del dato) **pasan**, incluido uno del propio resolvedor sobre un fichero sintético.

🔴 **El extremo auditado aunque el veredicto salió a favor: el ancla SOLA es peor que el número en 9
casos de los seis ficheros que apendan.** Causa única: **el ancla se trunca a 90 caracteres y colisiona
entre filas de una misma tabla** (7 candidatos para
[`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs),
4 para [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner)), y el
resolvedor tomaba `cand[0]`. 🔑 **Y 8 de las 9 «entidades» no son repositorios** — `1.034/2.650` (una
razón), `data/schema.ttl`, `dev-2.x/license`, `main/license.template`, `mdb-csv/sources.csv`,
`src/model.py`, `src/model_zoo.py`, `src/boot_rule5.py`: **la familia de `89-D7` y `Patrón 519` otra vez,
en una medida completamente distinta.** ⇒ **Arreglar la PERTENENCIA del índice quita 8 de 9; elegir el
candidato que CONTIENE la entidad quita las 9, y eso es lo que da el 100,0 %.**

### `197-P3`: el andamiaje sale limpio y el borde descubre una SEGUNDA causa

**651 miembros → 644; des-duplicado 571 → 564, caída de exactamente 7** (5 por prefijo `CTRL_`/`ARB_`,
2 sin separador). **Ninguno colapsaba contra una clave existente.** Los 5 controles escritos a mano
pasan, y el par que los hace valer es `odoo_odoo__20.0__LICENSE` (**sobrevive**) contra
`CTRL_odoo_odoo__20.0__LICENSE` (**excluido**).

🔴 **564 es el extremo ALTO: un miembro más y la cota cae.** Auditado (`Patrón 516`), **sigue inflado por
otra causa**: `repo()` sólo recorta `__main__`/`__master__`, así que **28 claves conservan un sufijo de
rama y 5 tienen hermana sin sufijo — el mismo repositorio contado DOS veces**:
[`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) (`__dev-2.x`),
[`hcengineering/platform`](https://github.com/hcengineering/platform) (`__develop`),
[`itinero/GTFS`](https://github.com/itinero/GTFS) (`__develop`),
[`odoo/odoo`](https://github.com/odoo/odoo) (`__20.0`) y
[`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) (`__dev`).
⇒ **El valor defendible es 559, que cae POR DEBAJO de la pierna baja (560).** 🔑 **Y la pierna baja decía
*«hay más andamiaje del hallado»*: no lo hay — la lista de 7 estaba completa. Lo que hay es un SEGUNDO
des-duplicador roto.** **El numerador NO se mueve: mover la portería tras ver el dato es peor que fallar.**

### 🔴 `197-D4` — `git ls-remote URL HEAD` devuelve MÁS DE UNA LÍNEA, y es el canal del que depende el mapa de renombres

`git ls-remote` casa **cualquier ref que TERMINE en `HEAD`**. Medido hoy:

| Repositorio | Líneas | Refs devueltas |
|---|---|---|
| `valhalla/valhalla` (**CTL+**) | **1** | `HEAD` |
| [`odoo/odoo`](https://github.com/odoo/odoo) | 🔴 **3** | `HEAD` (`1a8b729f0a4d`), `refs/remotes/dev/HEAD` y `refs/remotes/odoo-dev/HEAD` (**ambas `6855f3909d5d`**) |

**De 19 sondas de esta KB que capturan un hash para COMPARARLO, 17 no recortan a la primera línea**, y
**las 17 están en los instrumentos de renombrado, homónimos y 422** — justo donde un hash concatenado se
lee como **«HEAD distinto ⇒ homónimo, no sucesor»**, que es un **falso negativo en la dirección exacta
que a esta KB le importa**. ⚠️ **19 es un SUELO declarado, no un censo:** `p191-homonimos/pares191.sh:9`
envuelve la sonda en una función, no cumple las cuatro condiciones del detector **y está sin guarda.**
🔑 **Y el detector se afinó tres veces — 38 → 37 → 19 — sin que cambiara un solo fichero del árbol**, lo
que es el segundo caso de `Patrón 523` en esta misma pasada.


## 2027-01-02 — pasada 196: ✅ **La franja *source-available* es de 12 filas y el 75 % es PolyForm; y el des-duplicado de 571 «repositorios» de la 195 cuenta a `odoo/odoo` CUATRO veces porque los prefijos de control de un instrumento entraron al corpus como nombres de repositorio**

> **Serie de ruido #498.** Publicada desde `max(máximo local LEÍDO por etiqueta 494) + 1`.
> Cota `196-P4` ✅ **ACIERTO en 3 de 651** (pedía `[3,30]` miembros que no son repositorios) — **en el
> borde EXACTO de la pierna baja, y eso se dice antes que el veredicto.**
> Cota `196-P5` ✅ **ACIERTO en 12** (pedía `[3,20]` repositorios en la franja).

### `196-P5` — La franja, con su reparto por marca

Barrido de los **651 cuerpos** (denominador **571 repositorios** tras `repo()`) por cinco marcas.
**Sin `grep --include` detrás de directorios** (`195-D4` evitado por diseño): se itera sobre las rutas
que `poblacion196.tsv` ya resolvió y **el recuento de ficheros leídos se comprueba contra 651 antes de
leer el veredicto** (`Patrón 516`).

| Marca | Repositorios | % de la franja | Cuerpos |
|---|---|---|---|
| **PolyForm** | **9** | **75,0 % — pasa del 50 %, y por eso va en el titular** | 11 |
| **Elastic License** | 3 | 25,0 % | 4 |
| **Sustainable Use** | 1 | 8,3 % | 1 |
| **Business Source** | **0** | 0,0 % | 0 |
| **Commons Clause** | **0** | 0,0 % | 0 |

**La franja, uno a uno:** `CarregaErvilhas/nap-dashboard`, `Jxck-S/plane-notify` (ELv2 **y** PolyForm),
`MikkoParkkola/trvl`, `SauloCruz/TipPool`, `cotletdev/omio-api-mcp-server`, `ianTPE/tetra-unfold`,
`jeangnc/us-visa-bot`, `majidkabir/Carbonara`, `majidkabir/Sootcase`, `mater1996/travel-planning`,
`n8n-io/n8n`.

🔴 **Los dos ceros están auditados antes de publicarse, como manda `Patrón 516`:** los dos regex casan
un positivo **escrito a mano** (`Business Source License 1.1`, `"Commons Clause" License Condition v1.0`)
y **rechazan** un MIT en la misma corrida; y **ningún cuerpo del corpus menciona esas dos marcas** bajo
`grep -i` directo. ⇒ **El cero es del CORPUS, no del instrumento.**
🔴 **Y una corrección a mi propio recuento:** `ianTPE__tetra-unfold` y `ianTPE_tetra-unfold` son **el
mismo repositorio** bajo las dos convenciones de nombre del corpus (familia de `89-D4` de `retail`)
⇒ **11 repositorios distintos, no 12.** **El veredicto no se mueve: 11 y 12 caen dentro de `[3,20]`.**

### 🔴🔴 `196-P4` y lo que destapó: el corpus contiene el ANDAMIAJE de sus propios instrumentos

El número que puntúa es **3 de 651**: `t2`, `tmp` (sin separador ⇒ no son pares `owner/repo`) y
`yealexchen_flyai` (par declarado inexistente). **Salió en el borde exacto de la pierna baja**, que
decía *«= 2 ⇒ los ficheros de scratch son un accidente aislado, no una clase»*. **Con 3, la cota acierta
por un miembro.** ⚖️ **Honestamente: el intervalo casi falla por abajo, y la clase real no la delimita
la regla sellada.**

**Porque al auditar los 31 AMBIGUOS que la regla dejó fuera** (`89-D7`: la ambigüedad de forma no se
decide por forma, se publica) **aparece lo que la regla no podía ver:**

| Miembro del corpus | Qué es | De dónde salió |
|---|---|---|
| `CTRL_odoo_odoo__20.0__LICENSE` | **control positivo** de un instrumento | `p155-caja-y-cabecera/cuerpos155` |
| `CTRL_valhalla_valhalla__master__LICENSE.md` | **control positivo** | ídem |
| `CTRL_OpenCPN_OpenCPN__master__data_license.txt` | **control positivo** | ídem |
| `ARB_odoo_odoo__master__README.md` | **caso de arbitraje** | ídem |
| `ARB_nvaccess_nvda__master__readme.md` | **caso de arbitraje** | ídem |
| `t2`, `tmp` | **ficheros temporales** | `p187-canales/cuerpos` |

⇒ **7 miembros del corpus no son cuerpos de terceros: son el andamiaje de los instrumentos**, recogidos
porque el enumerador toma todo lo que vive en un directorio `cuerpos*`. 🔑 **Esto NO es el número que
puntúa y se dice: el sellado mide `NO_REPOSITORIO` por la forma del nombre, y `CTRL_odoo_odoo` SÍ tiene
forma de par.** **Se publica aparte para no mover la portería.**

### La factura sobre un número que la 195 publicó

`195-P5` midió **571 repositorios distintos** tras des-duplicar los 651. Los prefijos de control **no
los colapsa `repo()`**, así que en `dedup651_195.tsv` conviven:

| Filas de `dedup651_195.tsv` | Repositorio real |
|---|---|
| `odoo_odoo`, `odoo_odoo__20.0`, `ARB_odoo_odoo`, `CTRL_odoo_odoo__20.0` | **`odoo/odoo` — contado 4 veces** |
| `valhalla_valhalla`, `CTRL_valhalla_valhalla` | `valhalla/valhalla` — 2 veces |
| `OpenCPN_OpenCPN`, `CTRL_OpenCPN_OpenCPN` | `OpenCPN/OpenCPN` — 2 veces |
| `nvaccess_nvda`, `ARB_nvaccess_nvda` | `nvaccess/nvda` — 2 veces |
| `t2`, `tmp` | ningún repositorio |

⇒ **571 está inflado en al menos 8: el valor defendible es ≤ 563.** **Mismo alcance, misma unidad y
mismas exclusiones que `195-P5`** (`Patrón 509`), **así que esto SÍ es una corrección del mismo número
y no una serie temporal distinta** — al revés que la comparativa con las 4 filas `404_ALMACENADO` de
`195-P3`, **que mide CONTENIDO donde ésta mide PROCEDENCIA y por eso no se comparan.**

## 2027-01-02 — pasada 195: ✅ **Los 22 pares heredados son renombrados los 22 — y un filtro anti-ruido que rechaza por PREFIJO estuvo a punto de publicar un cero sobre un nombre citado 14 veces**

> **Serie de ruido #490.** Cota `195-P4` ✅ **ACIERTO en 0** (pedía `[0,3]` NO renombrados).
> Cota `195-P5` ✅ **ACIERTO en 571** (pedía `[560,640]` repositorios distintos).

### `195-P4` — los 22 de la 192, re-verificados por HEAD: los 22 aguantan

La 194 publicó 32 filas de alias verificando **sólo los 10 nuevos** y dejó **los 22 de la 192 como
herencia declarada**. Hoy: **`git ls-remote … HEAD` sobre los 44 extremos, cada sonda REPETIDA**
(`187-D3`, **88 sondas**), con **positivo y negativo en la misma corrida** (`pytorch/torchrec` ↔
`meta-pytorch/torchrec` IGUAL; `valhalla/valhalla` ↔ `graphhopper/graphhopper` DISTINTO), **el positivo
re-verificado antes de usarse** (`Patrón 488`). **Los 22 dan HEAD idéntico. Cero `NO_RENOMBRADO`, cero
`NO_RESUELVE`, cero `INESTABLE`.**

🔑 **Es el resultado aburrido que uno quiere y nunca celebra**, y acota a la 194: *«el mapa de la 192
estaba incompleto»* era cierto en el sentido de **faltaban pares**, no en el de **los que había estaban
mal**. Entre ellos, dos que importan al catálogo: **`ropensci/citesdb` → `ropensci-archive/citesdb`**
(renombrado **de archivo**) y **`yealexchen/flyai` → `alibaba-flyai/flyai`** (el slug más citado de la KB).

### 🔴🔴 `195-D5` — el defecto más instructivo de la pasada, y fabricó un CERO

El índice de entidades descartaba el owner con `re.match(r'^(https?|www|\d+|[A-Za-z]$)')`.
**`\d+` sin `$`, con `re.match`, casa el `0` inicial de `0xszilard`** ⇒ **todo slug cuyo dueño empieza
por dígito desaparecía**: `0xszilard/…`, `0chu0/…`, `1sdv/…`, `1216-dev/…`.

| | entradas | `0xszilard/voyagio` | lectura que producía |
|---|---:|---:|---|
| **v1** (rechaza por prefijo) | 5.000 | **0 apariciones** | 🔴 *«su nombre vivo no se cita NI UNA VEZ»* |
| **v2** (`^…$`, token entero) | **5.081** | **14 apariciones** | ✅ **el vivo se cita MÁS que el retirado (14 vs 10)** |

**Monotonía (`194-D4`): estrechar el filtro sólo puede AÑADIR entradas — +81 slugs, dirección POSIBLE.**
🔴 **Coste evitado por poco: la tabla de deriva iba a titular «1 de 22 nombres vivos no aparece nunca»
sobre un nombre citado 14 veces.** **Un cero es la celda que más se mira.** ⇒ `Patrón 517`.
⚠️ **Y el filtro hacía falta:** `0/100`, `0/1.298` y `2024/1689` tienen forma de slug y no lo son —
**693 cadenas así en el contenido.** **Lo que no vale es rechazar por PREFIJO lo que sólo es ruido cuando
es el TOKEN ENTERO.** Es **`89-D6` en otra costura.**

### `195-P5` — el corpus de cuerpos es un 12,3 % más pequeño que su denominador

| Medida | Valor |
|---|---|
| Slugs del corpus (denominador de la 194) | **651** |
| **Repositorios distintos tras des-duplicar** | **571** |
| Ficheros sobrantes por duplicado | **80** (en **75** repositorios) |
| Miembro dominante del lado duplicado | `0lucamarangon-qhse/green-claims-it`, **3 ficheros = 2,5 %** de los sobrantes |

`repo()` es **copia LITERAL** de `dedup194.py:16` (`192-D6`, comparado línea a línea). **Controles:** los
**4 casos a mano** de `dedup194.py` conservados sin tocar (3 positivos + 1 negativo) **más 2 positivos
nuevos del corpus real** (`oracle__hospitality-api-docs__main__LICENSE.txt`,
`visa_trusted-agent-protocol__main__LICENSE.md`), **verificados contra la población antes de usarse**
(`Patrón 488`). **Control de monotonía dentro del instrumento:** el normalizador ensanchado da **566** ≤ 571 ✅.

⚠️ **`Patrón 509`, los cuatro ejes, declarados antes de medir:** la 194 midió *«4 repositorios
duplicados»* **sobre 39 filas `CLAUSULA`**; esto es **75 sobre 651**. **Alcance distinto, unidad igual,
exclusiones ninguna, fronteras las mismas 4 sustituciones. NO se comparan como serie temporal.**

### El catálogo, repos archivados y estado de fuente

- **`.archived` sobre los 1.169: sin cambio esta pasada.** La 194 cerró en **56 (4,91 %)** con
  extrapolación validada; **no se re-barre** (`193-D8` y presupuesto: `195-P2` consumió el canal `raw`).
- 🔴 **Límite de entorno, re-sondado hoy, y con un dominio MÁS:** `gh api repos/{slug}` **403**;
  `curl -sI` devuelve **`HTTP/1.1 200 Connection Established`** sobre un 404 conocido (**no es hallazgo:
  es `139-P7` / `Patrón 305`, de hace 56 pasadas — se cita**); **y `eur-lex.europa.eu`,
  `digital-strategy.ec.europa.eu` y ahora también `artificialintelligenceact.eu` devuelven 403 del
  proxy.** **El tercero NO es institucional**, y la KB venía declarando el límite sólo para los `.europa.eu`.
- ✅ **Canales que funcionan:** `gh api -X GET search/repositories` (trae `archived`, `pushed_at`,
  `stargazers_count`, `license.spdx_id`), `raw.githubusercontent.com` (200/404 limpios) y
  **`git ls-remote`, que no consume cuota de `gh`** — **método estándar de esta KB desde hace decenas de
  pasadas (`agents/top.md:10`), citado y no re-anunciado.**

---

## 2027-01-02 — pasada 194: ✅ **El barrido de `.archived` completo sobre los 1.169: 56 archivados, la extrapolación de la 193 acertó — y 33 de los 41 nuevos ya estaban marcados**

> **Serie de ruido #482.** Cota `194-P4` ✅ **ACIERTO en 56** (pedía `[35,75]`; la 193 predijo **≈ 59**).
> Barrido cerrado con **`FIN n=869`** en su log (`193-D8`), **controles positivo y negativo en la misma
> corrida** (`189-D1`), `OUT` **propio de la 194** y nunca sobre el de la 193 (`193-D7`).
> 🔴 **Cero repos de infraestructura nuevos por el canal mandado: QUINTA pasada consecutiva**, y esta vez
> con **17 candidatos** en vez de 5 — **el denominador se triplicó y el resultado no se movió.**
> **Cero repositorios por el canal regional en cuatro lenguas nuevas** (francés, italiano, coreano,
> español), igual que en inglés, alemán, japonés, chino y portugués.

**La comparativa, que es lo que compra esta cota:**

| Población | Sondas con dato | Archivados | Tasa |
|---|---|---|---|
| Subconjunto de 300 (pasada 193) | 297 | 15 | **5,05 %** |
| **Resto de 869 (pasada 194)** | **843** | **41** | **4,86 %** |
| **Total 1.169** | **1.140** | **56** | **4,91 %** |

**Diferencia entre tasas: 0,19 puntos** (umbral sellado: 3) ⇒ 🔑 **el `head -300` de la 193 era un
muestreo neutral y su extrapolación acertó: predijo ≈ 59 y salieron 56.** **Primera vez que esta KB
valida una extrapolación propia contra la población completa**, después de muchas pasadas de
extrapolar y declararlo.

🔴 **Y el dato que reencuadra el veredicto, igual que en la 193: 33 de los 41 (80,5 %) YA estaban
marcados.** Los descubrimientos honestos son **8**, y **cuatro de ellos se archivaron con un push de
2026**: `riege/one-record-ontologymodel` (**UPL-1.0**, ontología RDF de ONE Record, push **2026-11-25**),
`i2y/rulec` (**Apache-2.0**, **2026-10-14**), `planarnetwork/transxchange2gtfs` (**2026-10-01**) y
`auth0-lab/mdl` (**Apache-2.0**, mDL / ISO 18013-5, **2026-05-21**).
🔑 **Dos de esos cuatro son tooling de ESTÁNDAR que este catálogo recomienda** — el mismo patrón que la
193 vio con `raillML-to-ERA` y `NeTEx-Profile-EPIP`, ahora sobre la población entera.
⚠️ **`i2y/rulec` no tiene fila de tabla que marcar:** está citado en prosa y **nunca se catalogó**. **Se
registra el hueco en vez de inventarle una fila.**

### 🔴 Dos defectos propios del detector de marcas, y el segundo lo produjo el arreglo del primero

| Id | Qué pasó | Coste |
|---|---|---|
| **`194-D3`** | El primer detector buscaba **sólo `archivad`**. La KB **ya nombraba** en `repos/foundations.md:12012-12014` los dos casos que se escapan: `duffelhq/duffel-api-ruby` (última celda `🔴 **true**`) y `hpi-epic/pricewars` (*«Dormida ~8 años»*) | **2 falsos «nuevos»**, sobre un fallo que la KB ya había diagnosticado (`192-D1`) |
| **`194-D4`** | 🔑 **Al ENSANCHAR el vocabulario se perdió `re.I`**, y `**Archivado.**` (mayúscula inicial, `repos/foundations.md:863`) dejó de casar ⇒ `songyouwei/ABSA-PyTorch` salió como NUEVO **estando marcado** | **Arreglar un eje rompió otro EN SILENCIO.** 10 → 9 → **8**. Sólo se cazó porque **dos corridas dieron listas distintas y una de ellas movía una fila en la dirección imposible** (ensanchar no puede convertir «marcado» en «nuevo») |

⚖️ **La medida final lleva controles de las TRES grafías en la misma corrida** (`Archivado.` mayúscula,
`🔴 **true**` desnudo, `Dormida`) **más un negativo**, y los cuatro se verifican antes de leer el
reparto (`189-D1`, `Patrón 488`). **Sin esos controles el número publicado habría sido 10 y no 8.**

## 2027-01-02 — pasada 193: 🥇🥇🥇 **15 repositorios archivados donde la 192 halló 0 con 1.444 sondas — y 11 de los 15 ya estaban marcados en su propia fila**

> **Serie de ruido #474.** Cota `193-P3` ✅ **ACIERTO en el borde exacto de la pierna alta** (**15 de
> 297**, pedía `[1,15]`: **uno más y salía REFUTADA**). Controles sanos en la misma corrida.
> 🔴 **Cero repos de infraestructura nuevos: cuarta pasada consecutiva a cero por el canal global.**
> **Cero repositorios por el canal regional en las tres lenguas nuevas** (francés, chino, portugués),
> igual que en inglés, alemán y japonés ⇒ **el canal regional queda cerrado como fuente de filas.**

**La comparativa, que es el hallazgo:** `192-P5` barrió **1.444 sondas** de *owner* de archivo → **0**.
Esta pasada consulta **`.archived`**, campo de **primera parte** que **ya venía en la misma respuesta
JSON** que esta KB pedía para `pushed_at` → **15 de 297 (5,05 %)**, ≈ **59** extrapolado a los 1.169
slugs del catálogo. ⇒ **El cero de la 192 era del instrumento.** `Patrón 502`.

**Archivados en 2026 — abandonos recientes de piezas de estándar europeo que este catálogo recomienda:**

| Repo | Archivado, último push | Concesión | Qué era |
|------|-----------------|-------------------|---------|
| [Matdata-eu/raillML-to-ERA](https://github.com/Matdata-eu/raillML-to-ERA) | 2026-03-06 | Apache-2.0 | railML 3 → registro de infraestructura de la ERA |
| [TransmodelEcosystem/NeTEx-Profile-EPIP](https://github.com/TransmodelEcosystem/NeTEx-Profile-EPIP) | 2026-05-03 | — | Perfil europeo NeTEx (EPIP) |
| [SL-Mar/windmar-demo](https://github.com/SL-Mar/windmar-demo) | 2026-07-10 | Apache-2.0 | Ruteo marítimo meteorológico |
| [IATA-Cargo/one-record-server-java](https://github.com/IATA-Cargo/one-record-server-java) | 2024-05-17 | MIT | Servidor de referencia **IATA ONE Record** |
| [TransitApp/gtfs-fares-v2-validator](https://github.com/TransitApp/gtfs-fares-v2-validator) | 2025-03-31 | MIT | Validador de GTFS-Fares v2 |

(Los otros diez, con fecha y concesión, en `repos/foundations.md` de esta pasada.)

🔑 **Y la parte que reencuadra la cifra: de los 15, ONCE ya decían «archivado» en su propia fila.**
**Cuatro son nuevos.** **9 filas quedan marcadas esta pasada** (las nuevas más las filas duplicadas de
repos ya marcados en otra fila), **apendando el marcador a la última celda: cero sustituciones, cero
filas corrompidas** (`192-D5`). ⇒ **El número honesto de descubrimientos es 4, no 15**, y el veredicto
de la cota **no cambia leído de ninguna de las dos formas.**

**Tres `ERR` que eran tres estados distintos, no ruido:** `Gribadan/RentTools` y `VIMS-Coder/Sootcase`
**desaparecidos** (`ls-remote` vacío + `raw` 404); **`IBM/cap` RENOMBRADO** a `IBM-Labs/cap`
(`raw` 200 + `search` 422 + **HEAD idéntico**), **con el sucesor archivado**. `Patrón 503`.

## 2027-01-02 — pasada 192: 🥇🥇 **38.ª pasada del canal mandado regional, y por primera vez el cero va con un denominador: 4 consultas, 0 URLs de `github.com`, en inglés Y en idioma local**

> **Serie de ruido #466.** Cota `192-P6` 🔴 **REFUTADA** (0 URLs de `github.com` en las cuatro
> consultas regionales, pedía ≥ 1). Cota `192-P5` 🔴 **REFUTADA** (0 de 1.444 sondas de archivo).
> **Cero repos de infraestructura nuevos.** Tercera pasada consecutiva a cero por el canal global.

### El canal regional, medido por fin por lo que DEVUELVE y no por lo que es nuevo

`Patrón 492` mandó dejar de contar *«cuántos repos nuevos»* (numerador sobre denominador vacío, 37
pasadas) y medir **si el canal devuelve repositorios en absoluto**. Medido:

| Consulta regional mandada (inglés) | URLs `github.com` devueltas |
|---|---|
| `AI travel North America 2027 adoption regulation players` | **0** |
| `AI travel EMEA 2027 adoption regulation players` | **0** |
| `AI travel APAC 2027 adoption regulation players` | **0** |
| `AI travel LATAM 2027 adoption regulation players` | **0** |
| **Total** | **0 de 4** |

🔑 **Y el control nuevo que esta pasada añade: las consultas en IDIOMA LOCAL tampoco devuelven repos.**
La consulta de EMEA en alemán y la de APAC en japonés devolvieron, entre las dos, **0 URLs de
`github.com`** — y en cambio **8 hechos nombrados y fechados** que el inglés no dio (`192-P2`
✅ **ACIERTO**, ver `intel/market.md` e `intel/trends.md` de esta fecha).

⇒ **Conclusión que cierra la línea, y no es «el canal está agotado»:** el canal regional **nunca fue
un canal de repositorios, en ningún idioma**. Es un canal de **inteligencia**, y preguntado en el
idioma correcto **rinde**. Lo que estaba agotado era la pregunta, no la fuente. `Patrón 498`.

### 🔴 El canal mandado global devuelve nombres MUERTOS

Los 6 candidatos del canal global ya estaban en el censo (0 filas nuevas, 3.ª pasada consecutiva), y
uno de ellos llegó **bajo su slug retirado**: `github.com/yealexchen/flyai`, que GitHub ya redirige a
`alibaba-flyai/flyai`. **El buscador web conserva el nombre que el índice de GitHub retiró.**
⇒ toda fila cosechada de `WebSearch` debe pasar la firma de renombrado **antes** de escribirse.
`Patrón 497`.

## 2027-01-02 — pasada 191: 🥇🥇 **37.ª vez que el canal mandado regional no devuelve un solo `github.com` — y esta vez se mide el DENOMINADOR y resulta que nunca hubo nada que descartar**

> **Serie de ruido #458.** Cota `191-P5`: **ACIERTO POR LA LETRA** (0 slugs nuevos, pedía ≤ 1) —
> **pero la comparativa sellada obliga a declarar que no mide saturación.**

### El hallazgo: «saturación» y «silencio» llevaban 37 pasadas en el mismo casillero

La comparativa sellada de esta pasada (`Patrón 482`: **la primera pierna es el DENOMINADOR**) pedía
medir **cuántos candidatos** devuelven las cuatro consultas regionales, no sólo cuántos son nuevos.
Medido hoy, consulta por consulta:

| Consulta mandada regional | URLs `github.com` devueltas | Candidatos a descartar | Nuevos |
|---|---|---|---|
| `AI travel North America 2027 adoption regulation players` | **0** | 0 | 0 |
| `AI travel EMEA 2027 adoption regulation players` | **0** | 0 | 0 |
| `AI travel APAC 2027 adoption regulation players` | **0** | 0 | 0 |
| `AI travel LATAM 2027 adoption regulation players` | **0** | 0 | 0 |

🔑 **Un 0 de 0 no es saturación. Es que el canal no devolvió nada que clasificar.** «Saturado»
significaría *«devolvió candidatos y todos ya estaban»* — eso es lo que hace el canal **global**
(26 candidatos, 26 en censo). **El regional no devuelve repositorios en absoluto, y lleva 37 pasadas
sin hacerlo.** Las dos cosas se han venido contando como la misma victoria.
⇒ **La métrica correcta para el canal regional no es «cuántos repos nuevos» sino «devuelve repos».
La respuesta, 37 veces, es NO** — y eso no es un fallo del canal: **es que esas consultas están
redactadas para devolver INTELIGENCIA DE MERCADO, y eso sí lo devuelven** (ver `intel/market.md`).
⇒ `Patrón 492`.

### 🥇🥇🥇 Y la razón por la que LATAM parecía el agujero más grande: la consulta está en inglés

La consulta mandada `AI travel LATAM 2027 adoption regulation players` devolvió **cero material de
travel**: gobernanza de IA regional, pagos, un informe de iGaming. Nada de aerolíneas ni de reservas.
**Durante varias pasadas esta KB ha registrado eso como «LATAM no tiene señal».**

Re-consultado el mismo día **en español** (`Despegar LATAM Airlines inteligencia artificial agentes
2026 2027 turismo América Latina`), el resultado es **denso, nombrado y fechado**: inversión anual de
Despegar, porcentaje de FTE que ya son agentes, volumen mensual de su asistente, el agente de LATAM
Airlines construido sobre Gemini/Vertex y sus países de despliegue. **Ver `intel/market.md` para las
cifras con su fuente.**

🔴 **El agujero no estaba en el mundo: estaba en el idioma de la consulta.** Es exactamente la
nominación 2 que `retail` dejó escrita (*«añadir español y portugués — todo lo que esta KB mide de
LATAM está sesgado hacia `UNKNOWN`, y el sesgo PARECE UN FALLO DE RED»*), confirmada aquí en el canal
de búsqueda en vez de en el de licencias. ⇒ `Patrón 493`.
⚠️ **Límite honesto: sólo se ha probado en LATAM.** EMEA y APAC publican mucho en inglés y hoy han
devuelto material útil, así que **no se afirma que el sesgo sea igual de grande allí** — se nomina
medirlo (nominación 2 de la 192).

### Auditoría de filas publicadas: 23 repositorios bajo dos nombres

Ver `agents/trending.md` de esta misma fecha para la tabla completa de los 23 renombrados confirmados
(predecesor `422` / sucesor indexado / HEAD compartido). Los de infraestructura:
`netex-cen/netex` → `transmodelecosystem/netex`, `nabeelio/phpvms` → `phpvms/phpvms`,
`eurocontrol/pybada` → `eurocontrol-bada/pybada`, `ibm/cap` → `ibm-labs/cap`,
`ropensci/citesdb` → `ropensci-archive/citesdb` (**archivado, 43 meses parado**).

## 2027-01-02 — pasada 190: 🥇🥇 **36.ª saturación del canal mandado regional: CERO `github.com` en las cuatro regiones — y el global devuelve 2 «nuevos» que son un alias renombrado y un fork homónimo**

> **Serie de ruido #450.** Cota `190-P5`: ✅ **ACIERTO**, **0 slugs de `github.com`** en las 4
> consultas regionales (pedía ≤ 1). Cota `190-P4`: 🔴 **REFUTADA**, **2 de 26** (pedía ≤ 1).
> ⚖️ **Comparativa del mismo día y el mismo censo: regional 0 de 0 · global 2 de 26, y los 2 se caen al
> auditarlos** ⇒ en sustancia **0 repositorios nuevos de infraestructura travel por los dos canales**.

### Qué devolvieron las 4 regionales, escrito con sus ceros

| Región | ¿Slugs `github.com`? | Qué devolvió en su lugar |
|---|---|---|
| **North America** | **0** | Skift, TravelPulse, PhocusWire, Deloitte (outlook PDF), eMarketer |
| **EMEA** | **0** | Skift (cumbre Data+AI Europa), WTM (regulación), Amadeus, transition-pathways.europa.eu |
| **APAC** | **0** | Skift, Expedia Group (informe APAC), PhocusWire, dentsu, FutureCIO |
| **LATAM** | **0** | travel2latam, Skift, PhocusWire, MarketsandMarkets, travelandtourworld |

🔑 **Esto es un cero INFORMADO, no silencio:** el canal regional de la rutina **no devuelve
repositorios y nunca los ha devuelto en 36 pasadas**; lo que devuelve es **prensa sectorial con
cifras de adopción y regulación**, y ahí es donde tiene valor. **Sigue sellándose como UMBRAL (≤ 1) y
no como cero**, por la razón que dio la 189: un cero no deja margen para un hallazgo legítimo.

### La prueba de NOMBRE, aplicada hacia atrás (`190-P3`, ✅ ACIERTO 3 de 3)

Re-puntuadas las pasadas **187, 188 y 189** descontando todo «nuevo» cuyo **nombre de repositorio**
coincide con el de un miembro del censo **de otro dueño**:

| Pasada | Denominador | «Nuevos» como se publicó | Rendimiento | Descontados por nombre | Rendimiento con la prueba | **Caída** |
|---|---|---|---|---|---|---|
| **187** | 41 | 29 | 70,7 % | **11** | 18 ⇒ **43,9 %** | 🔴 **−26,8 pp** |
| **188** | 44 | 33 | 75,0 % | **4** | 29 ⇒ **65,9 %** | 🔴 **−9,1 pp** |
| **189** | 57 | 35 | 61,4 % | **6** | 29 ⇒ **50,9 %** | 🔴 **−10,5 pp** |

La cota pedía que **al menos 2 de 3** bajaran ≥ 5 puntos: **bajan las 3**. Casos auditables:
**cuatro forks de `mobilitydata/awesome-transit`** en la 187 sola, tres `hotel-management-system`, y
**`benct/opentraveldata`**, que **la 189 tuvo que cazar a mano** y escribir *«para que la próxima pasada
no lo descubra por tercera vez»* — **la prueba de nombre lo caza sola**.

🔴 **Límite de la prueba, medido y no escondido (`190-G1`):** en el censo hay **76 nombres con ≥ 2
dueños**, **89 entradas en exceso = 4,1 % de los 2.157**, y **los grupos grandes son NOMBRES GENÉRICOS**,
no forks: `travel-agent` (**6 dueños**), `mcp` (**5**), `travel-mcp-server` (**4**). **Un homónimo no
prueba un alias**: prueba que el canal vuelve a traer basura de nombre genérico. **Sirve para descontar
RENDIMIENTO; no sirve para afirmar que dos slugs son el mismo repositorio.** Para eso está la identidad
de HEAD. ⇒ `Patrón 487`.

---

## 2027-01-02 — pasada 189: 🥇🥇 **El canal mandado vuelve a devolver CERO repositorios nuevos, 24 candidatos y 24 ya publicados (35.ª saturación) — y las 4 consultas REGIONALES siguen sin devolver un solo `github.com`**

> **Serie de ruido #442.** Cota `189-P6`: ✅ **ACIERTO**, **0 nuevos de 24** (pedía ≤ 1).
> ⚖️ **Comparativa con `189-P4`, el mismo día y el mismo censo: 0,0 % contra 54,4 %.**

Las **8 consultas mandadas por la rutina** se corrieron **enteras** (4 globales + 4 regionales), con el
año **CALCULADO** (`date -u +%Y` = **2027**, nunca escrito a mano). **Se escribe el resultado completo,
los ceros incluidos.**

| Canal | Consultas | Slugs `github.com` devueltos | Nuevos verificados |
|---|---:|---:|---:|
| Global | 4 | **24** | **0** |
| **Regional** | **4** | **0** | **0** |

**Los 24 candidatos globales, auditados uno a uno con `grep -ril` (`188-D5`): los 24 ya están en el
censo o en una fila de esta KB.** Entre ellos `yealexchen/flyai`, `Azure-Samples/azure-ai-travel-agents`,
`1sdv/TripStar`, `alibaba-flyai/flyai-skill`, `michaelpersonal/trip-optimizer`, `krayin/laravel-crm`,
`hcengineering/platform` y `apache/ofbiz`.

🔑 **Sellar `= 0` habría vuelto a salir ACIERTO por casualidad. El umbral (`≤ 1`) es correcto porque
soporta las dos, no porque acierte hoy** — y ésta es la cuarta pasada que lo confirma.

### 🔴 `189-D3` — una columna que cuenta MENCIONES EN FICHERO casi publica un titular falso

El instrumento marcó `pydevcasts/travelai` con **`en_censo_i = 6`** y a la vez **`raw` 404 + `ls-remote`
sin HEAD en 3 intentos**. La lectura inmediata —*«esta KB publica en 6 ficheros un repositorio que no
existe»*— **es falsa**: las 6 menciones **son esta KB registrando, desde la pasada 87, que no existe**
(`intel/trends.md` lo dice literalmente: *«las 5 citas son la KB registrando que no existe»*).

⇒ `Patrón 483`: **una columna que cuenta menciones en fichero no distingue «publicado como
recomendación» de «registrado como muerto», y los dos son estados OPUESTOS para un estudio.** El
control fue **abrir las 6 menciones** antes de escribir el titular (`184-D3`: auditar todo extremo
antes del titular).

### Huecos regulatorios por región, escritos como huecos

**35.ª saturación consecutiva del canal regional de repositorios: 0 slugs de `github.com` en las 4
consultas.** Lo que sí devuelven es prensa, y de ahí sale `intel/market.md`. Los huecos:

| Región | Hueco medido |
|---|---|
| North America | 🔴 **Ninguna regulación de IA específica de viaje.** Deloitte publica una *watchlist* de política (viaje internacional, supervisión tecnológica, clima); nada vinculante y nada sectorial |
| EMEA | ✅ **No hay hueco**: el AI Act es la restricción, con **2 de agosto de 2027** como fecha de entrada del régimen completo para sistemas de alto riesgo |
| APAC | 🔴 **Ninguna regla de IA específica de turismo** — y esta vez el hueco es del **TERRITORIO**, no del método |
| LATAM | 🔴 **Ninguna regulación de IA de viaje específica de la región** en las fuentes devueltas |

✅ **Y aquí se CIERRA el hueco de MÉTODO que la 188 se dejó abierto en APAC.** La 188 marcó su cero
regulatorio de APAC como *«hueco del MÉTODO: falta la consulta por jurisdicción»*. Esta pasada se corrió
esa consulta (Japón, Singapur, Australia, India):

| Jurisdicción | Estado medido | ¿Específica de viaje? |
|---|---|---|
| Japón | *Soft law*, con una propuesta legislativa para daños concretos | 🔴 no |
| Singapur | **Sin ley, norma ni reglamento específicos de IA**; marcos voluntarios y reglas sectoriales existentes | 🔴 no |
| Australia | Norma voluntaria de seguridad en IA; las salvaguardas obligatorias para alto riesgo siguen en propuesta | 🔴 no |
| India | Marco **basado en riesgo**, con iniciativas sectoriales en finanzas y salud | 🔴 no |

🔑 **Cuatro jurisdicciones consultadas y ninguna tiene regla de IA específica de turismo, frontera o
reserva. El cero de APAC es REAL y ahora está probado al nivel de jurisdicción, no supuesto al nivel
de región.** **Vietnam sí tiene obligaciones con fecha 1 de marzo de 2027**, y queda anotado como el
único plazo APAC cercano, fuera de las cuatro consultadas.


## 2027-01-02 — pasada 188: 🥇🥇 **El canal mandado devuelve CERO repositorios nuevos de 23 (34.ª saturación) — la cota se salva porque estaba sellada como UMBRAL (≤ 1) y no como número, y las 4 consultas REGIONALES vuelven a devolver cero**

> **Serie de ruido #434.** Cota `188-P6`: **ACIERTO**, **0 nuevos de 23** (pedía ≤ 1).
> 🔑 **Y aquí está la lección de la 185 cobrada al revés: sellar `= 0` habría salido ACIERTO esta vez
> por casualidad. El umbral es correcto porque soporta las dos, no porque acierte hoy.**

Las **8 consultas mandadas por la rutina** se corrieron enteras (4 globales + 4 regionales), con el
año **CALCULADO** (`date -u` ⇒ **2027**, nunca escrito a mano), y su resultado se escribe aquí,
**los ceros incluidos**.

### Las 4 consultas globales

| Consulta (literal) | Candidatos de repositorio | Nuevos para el censo |
|---|---:|---:|
| `top open source AI agents travel 2027 github MIT` | 9 | **0** |
| `github trending travel AI 2027` | 9 | **0** |
| `open source platform travel ERP CRM MIT Apache` | 3 (+4 no-GitHub) | **0** |
| `AI travel industry trends 2027` | 0 (prensa) | **0** |
| **Total único** | **23** | **0** |

**Los 23 candidatos se comprobaron uno a uno contra el censo y los 23 tienen cita real en
`agents/top.md`** — auditados con `grep -rioh` fichero a fichero, no con un recuento agregado, que
es la precaución que `188-D1` obliga a tomar (ver abajo). Entre ellos: `yealexchen/flyai`,
`Azure-Samples/azure-ai-travel-agents`, `nirbar1985/ai-travel-agent`, `bytewiz3/TravelGPT`,
`tonykipkemboi/trip_planner_agent`, `zero-to-mastery/travel-guide`, `Danceiny/gotry`,
`RajveerSingh-24/ai_travel_agent`, `apache/ofbiz` y `frappe/erpnext`.

🔴 **Y el canal sigue devolviendo lo mismo por una razón estructural, no por mala suerte:** 11 de
los 23 llegaron a través de **agregadores** (`sourcepulse.org`, `awesome.ecosyste.ms`,
`trendshift.io`), que es exactamente lo que la 176 diagnosticó. **El superlativo («top», «trending»)
devuelve el catálogo del agregador, y el catálogo no cambia de semana en semana.**

### Las 4 consultas regionales — **34.ª saturación, cero repositorios**

| Consulta (literal) | Repositorios | Qué devolvió |
|---|---:|---|
| `AI travel North America 2027 adoption regulation players` | **0** | Skift, TravelPulse, Deloitte, eMarketer: prensa y outlooks |
| `AI travel EMEA 2027 adoption regulation players` | **0** | Skift Data+AI Summit Europe, WTM, transition-pathways.europa.eu |
| `AI travel APAC 2027 adoption regulation players` | **0** | Skift, Expedia Group, PhocusWire, dentsu |
| `AI travel LATAM 2027 adoption regulation players` | **0** | travel2latam, MarketsandMarkets, Skift, PhocusWire |

🔑 **Sirven para `intel/market.md` y no para descubrir código, y esta pasada lo cuantifica contra el
canal B corrido el mismo día y sobre el mismo censo: 29 repositorios nuevos reales contra 0.**
**En la 187 el factor fue ≈ 14×; en la 188 el canal mandado no produjo NADA, así que el cociente no
existe — y un cociente que no existe es un dato más fuerte que un cociente grande.**

### 🔴 `188-D1` — `[óo]` en una expresión de corchetes NO es «ó u o»

Midiendo la convención de numeración de patrones, el comando
`grep -rIohE 'Patr[óo]n[[:space:]]+[0-9]+'` devolvió **31 apariciones con máximo 421**, mientras la
secuencia real estaba **cerrada en 472**. **En UTF-8 `ó` son DOS bytes, y una expresión de corchetes
POSIX casa BYTES: `[óo]` casa «uno de los tres bytes», no «una de las dos letras».** Es el primo
hermano de `89-D6` de `retail` (`[^\n]` como «cualquier carácter menos salto de línea»).
🔑 **El número malo, 421, era PLAUSIBLE: un contador que devuelve 31 resultados y un máximo
verosímil no se parece a un fallo.** Con `Patrón[[:space:]]+` la cuenta es correcta y los patrones de
esta pasada arrancan en **473**. **La regla: al contar una secuencia, comprobar el máximo contra el
ÚLTIMO ESCRITO, no sólo contra sí mismo.**

### 🔴 `188-D3` — `187-D2` repetido, por reutilizar su forma

`gh api ... --jq '.total_count'` **vuelca el JSON del error 422 en el campo** cuando la consulta
falla, y la guarda `[ -z "$out" ]` no salta porque la salida no está vacía: la fila de
`beaujeant/ePassportViewer` en `metricas188.tsv` salió con un objeto de error entero dentro de la
columna de estrellas. **La 187 ya pagó exactamente esto (`187-D2`) y lo volví a pagar por copiar la
forma del comando en vez de la lección.** Arreglado pasando la salida por un `json.load` que
distingue error de dato, y la fila re-medida.


## 2027-01-02 — pasada 187: 🥇🥇 **El canal mandado devuelve EXACTAMENTE 1 repo nuevo de 23 (33.ª saturación) — la cota se salva por el UMBRAL que la 185 perdió sellando un cero, y las 4 consultas REGIONALES vuelven a devolver cero repositorios**

> **Serie de ruido #426.** Cota `187-P6`: **ACIERTO**, 1 nuevo (pedía ≤ 1). **Se salva en el límite.**

Las **8 consultas mandadas por la rutina** se corrieron enteras (4 globales + 4 regionales) y su
resultado se escribe aquí, **el cero incluido**.

| canal | candidatos con URL `github.com` | ya en `censo_total.txt` | nuevos |
|---|---:|---:|---:|
| 4 consultas **globales** mandadas | 23 | 22 | **1** |
| 4 consultas **regionales** mandadas | **0** | — | **0** |
| **total canal mandado** | **23** | **22** | **1 (4,3 %)** |

🔑 **La cota se selló `≤ 1` y midió exactamente `1`.** Sellada como `= 0` —que es como `185-P4` se
perdió— **habría salido REFUTADA por un solo repositorio.** Es la segunda pasada seguida en que el
umbral decide el veredicto, y la nominación 7 de la 186 lo había pedido por escrito.

**El único nuevo:** `quantumcoderrr/raahi`. **Los 22 ya censados** incluyen
`Azure-Samples/azure-ai-travel-agents`, `nirbar1985/ai-travel-agent`, `yealexchen/flyai`,
`alibaba-flyai/flyai-skill`, `1sdv/TripStar`, `Trunks820/Yuntu`, `bytewiz3/TravelGPT` y
`tonykipkemboi/trip_planner_agent` — **el canal mandado vuelve a devolver el mismo inventario.**

🔴 **Las 4 consultas regionales (`AI travel {región} 2027 adoption regulation players`) devuelven
prensa de mercado y CERO repositorios, ni nuevos ni conocidos. 33.ª saturación consecutiva.** Eso no
las hace inútiles: **sirven para `intel/market.md`, no para descubrir código.** Lo que está agotado
es su uso como canal de repositorios, y queda dicho **en vez de callado**.

### La comparativa del descubrimiento, segunda pasada consecutiva

| canal | consultas | candidatos | nuevos reales | rendimiento |
|---|---:|---:|---:|---:|
| **A — mandado** (literal) | 8 | 23 | **1** | **4,3 %** |
| **B — artefacto curado** | 8 | 41 | **25** | **61,0 %** |

**Factor ≈ 14×.** El canal B se midió con `184-D3` aplicado antes del titular: el bruto era 70,7 % y
bajó a 61,0 % al descontar **2 repos inexistentes y 2 alias de miembros del censo** (ver
`agents/trending.md` de esta pasada). **Los dos canales se corrieron el mismo día, sobre el mismo
censo y con la misma prueba de novedad.**
## 2027-01-02 — pasada 186: 🥇🥇🥇 **El agotamiento del canal global era de la CONSULTA: las 4 consultas mandadas dan 0 de 26 repos nuevos (100,0 %, la 15.ª saturación) y preguntar por ARTEFACTO CURADO da 9 de 21 en las mismas 4 intenciones**

> **Serie de ruido #418.** Sobre sellado en `1a1ab34` antes de la primera consulta.
> **Infraestructura y plataforma: 5 repos nuevos publicados** con la concesión **leída del cuerpo**.
> **32.ª saturación del canal regional de repos (0 slugs).** Instrumento: `compose/code/p186-canal/`.

`186-P5` repitió sobre el canal de **descubrimiento** el movimiento que `185-P5` hizo sobre el
**regulatorio**: si un canal lleva catorce pasadas dando casi-cero, ¿el cero es del **campo** o de la
**consulta**? Dos canales, mismas cuatro intenciones, mismo censo de referencia
(`censo_total.txt`, 2.157 slugs, más todo slug citado en el corpus = **8.285**):

| Canal | Candidatos | Ya en censo | **Nuevos** |
|---|---:|---:|---:|
| **A** — las 4 consultas **mandadas**, literales (*top open source AI agents…*, *github trending…*) | 26 | **26 (100,0 %)** | **0** |
| **B** — las 4 mismas intenciones por **ARTEFACTO CURADO** (listas `awesome`, catálogos MCP, `topics`) | 21 | 12 | **9 (42,9 %)** |

**COTA (≥ 2 nuevos en B que A no devuelve): ACIERTO, 9.** 🔑 **El cero no era del campo. Era de la
forma de preguntar: el superlativo (*«top»*, *«trending»*) devuelve roundups de prensa que esta KB
lleva 14 pasadas extrayendo; el artefacto curado devuelve el catálogo que hay debajo.** `Patrón 467`.

### 🔴 El 100,0 % del canal A se auditó antes de titular (`184-D3`)

Un 100 % es sospechoso por construcción —el universo tiene 8.285 slugs y admite cualquier token
`owner/repo`, incluida una **ruta de fichero** (`87-D1` / `89-D7`)—. Auditado candidato a candidato:
**los 26 están en el censo Y en el corpus, los 26 citados como REPO con URL `github.com` en
`agents/top.md`, y ninguno casa una ruta.** El 100,0 % es real: `flyai`, `azure-ai-travel-agents`,
`ai-travel-agent`, `TravelGPT`, `trip_planner_agent`, `OpenHands`, `wander-agent`, `ofbiz`,
`erpnext`… todos ya publicados aquí, con su licencia y su fecha.

### Los 5 repos nuevos, con la concesión LEÍDA DEL CUERPO

| Repo | Licencia (del cuerpo, no de la API) | ★ | Último push | Qué es |
|---|---|---:|---|---|
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | ✅ **Apache-2.0** (`main/LICENSE`, 10.760 B) | 73 | 2026-12-24 | **PMS hotelero autoalojado**: reservas, folio, facturación, *night audit*. **El único PMS permisivo que aparece** |
| [`unseen1980/awesome-travel`](https://github.com/unseen1980/awesome-travel) | ✅ **MIT** — 🔴 en **`LICENCE`**, grafía británica | 428 | 2027-01-01 | Lista curada de recursos de viaje para quien construye apps de viaje |
| [`MobilityData/awesome-transit`](https://github.com/MobilityData/awesome-transit) | **CC0-1.0** (`master/LICENSE.md`, 6.974 B) | 1.891 | 2026-12-03 | El catálogo de referencia de transporte público: normas, APIs, datasets, conversores NeTEx↔GTFS |
| [`NeTEx-CEN/NeTEx`](https://github.com/NeTEx-CEN/NeTEx) | 🔴 **GPL-3.0** (`master/LICENSE`, 35.147 B) | n/d (`search` → 422) | n/d | Los esquemas de la **norma CEN NeTEx**. **Copyleft fuerte sobre un estándar europeo de transporte** |
| [`kevit/awesome-flights`](https://github.com/kevit/awesome-flights) | 🔴 **GPL-3.0** (`master/LICENSE`, 35.147 B) | 133 | 2026-12-24 | Lista curada de herramientas de búsqueda de vuelos |

🔴 **Y el dato que cambia una decisión de estudio: `NeTEx-CEN/NeTEx` es GPL-3.0.** Los esquemas de la
norma europea de intercambio de datos de transporte no son permisivos. Cualquier recorrido que los
**incorpore** —no que los consuma— arrastra copyleft fuerte. Idéntico cuerpo (35.147 B, byte a byte)
que `kevit/awesome-flights`: **es la GPL-3.0 verbatim, 2 concesiones reales, no una contada dos
veces** (`89-D4`, evitado).

🔴 **`unseen1980/awesome-travel` ship `LICENCE`, la grafía BRITÁNICA — la trampa `89-D9` otra vez.**
Una sonda de 4 grafías lo habría publicado como «sin concesión». Se barrieron **16 grafías × 2 ramas
= 32 sondas** por slug; de 14 slugs, **9 tienen fichero y 5 no lo tienen tras las 32**.

### 🔑 LA FIRMA DE RENOMBRADO RECORTA EL PROPIO HALLAZGO DE 10 A 9

`186-P5` contó **10** nuevos en bruto. **Uno no es nuevo: es un ALIAS.**
`CUTR-at-USF/awesome-transit` devuelve **`raw` 200 + `search` 422** —la firma de renombrado que
`retail` publicó en su pasada 89— y se confirma **al nivel del commit**:

| | HEAD | `sha256` del `LICENSE.md` |
|---|---|---|
| `CUTR-at-USF/awesome-transit` | `5a983e319c44…` | `f099c1224023…` |
| `MobilityData/awesome-transit` | **`5a983e319c44…`** | **`f099c1224023…`** |

**Mismo commit, mismo byte.** El repositorio se transfirió de CUTR-at-USF a MobilityData y `git`
sigue el renombrado mientras el índice de búsqueda no. ⇒ **la prueba de novedad del censo se deja
engañar por un alias de renombrado, y la firma `raw` 200 + `search` 422 lo detecta.**
`Receta P186-3`. Otros **2** candidatos muestran la misma firma (`derhuerst/awesome-gtfs`,
`awesomelistsio/awesome-travel-blogging`) y quedan **UNCONFIRMED**: sin un sucesor que nombrar, la
firma no prueba a dónde fue.

### El canal regional, 32.ª saturación, sellada como UMBRAL y no como cero

`186-P6` aplicó al pie de la letra la nominación 6 de la 185 (*«la cota de saturación al 100 % ya se
perdió dos veces y debería sellarse como umbral, no como cero»*): cota **≤ 1** slug nuevo.
**Medido: 0.** Las cuatro consultas regionales mandadas **no devolvieron un solo repositorio** —ni
nuevo ni conocido—: devuelven prensa de mercado y regulación, que es otro entregable y está en
`intel/market.md`. **ACIERTO, y con el umbral la cota ya no es frágil al primer hallazgo.**


## 2027-01-02 — pasada 185: 🥇🥇🥇 **Un instrumento de esta KB borra el guion bajo de TODO slug que registra — 0 de 317 filas lo llevan — porque su regex de LIMPIEZA destruye un carácter que su propio regex de BÚSQUEDA declara legal**

> **Serie de ruido #410.** Sobre sellado en `8064a4e` antes de la primera consulta.
> Infraestructura y plataforma: **cero repos nuevos** (**31.ª saturación** del canal regional de repos).
> **Cero red** para este hallazgo: es lectura del código del instrumento y `grep` sobre los ficheros.

`185-P1` preguntaba si la **deriva por anteposición** (ver abajo) generaliza a los otros instrumentos
que citan `fichero:linea`. **Sale REFUTADA (1 de 6)** — pero auditar por qué destapó un defecto
mayor y de otra familia en `compose/code/p178-flechas/`.

### El defecto, con la línea de código al lado

Los tres extractores comparten esta pareja de expresiones:

```python
LIMPIA = re.compile(r'[`*_]')                                  # extrae178.py:14
TOK    = r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*'   # extrae178.py:16
...
l = LIMPIA.sub('', linea)                                      # extrae178.py:23
```

🔴 **`LIMPIA` borra `_` (lo trata como marcador de cursiva markdown). `TOK` admite `_`
explícitamente, en los dos lados de la barra.** El limpiador destruye un carácter que el buscador
declara legal, y lo hace **antes** de buscar. Misma línea en `extrae178.py:14`,
`extrae178_cadena.py:11` y `extrae178_defA.py:10`: **los tres extractores, idéntico.**

### Medida del daño

| Medida | Comando | Resultado |
|---|---|---|
| Filas del instrumento con `_` | `awk -F'\t' 'NR>1{if($3~/_/\|\|$4~/_/)n++}END{print n+0}'` | **0 de 317** |
| ¿Existen esos slugs con `_`? | `grep -roh 'howl-anderson/ATIS_dataset' --include=*.md \| wc -l` | **9** apariciones |
| ¿Y la grafía que guarda el instrumento? | `grep -roh 'howl-anderson/ATISdataset' --include=*.md \| wc -l` | **0** apariciones |
| Radio: slugs del censo con `_` | `grep -c '_' compose/code/p171-descubre/censo_total.txt` | **119 de 2.157 (5,5 %)** |

Tres casos confirmados uno a uno: `howl-anderson/ATIS_dataset` → `ATISdataset`,
`CVxTz/travel_dataset` → `traveldataset`, `szabadkaiadam/GDHCN_Hungary` → `GDHCNHungary`.
**Las tres grafías mutiladas tienen 0 apariciones en el corpus; las tres reales, 9, 5 y 6.**

⚠️ **Precisión sobre el tercero, comprobada al verificar las URLs de esta pasada:**
`szabadkaiadam/GDHCN_Hungary` **NO resuelve hoy** por `git ls-remote` (los otros dos sí:
`24ef702b74…` y `f1428f185c…`). **Eso no toca el hallazgo** — el defecto es de TRANSCRIPCIÓN, no de
vivacidad, y se mide contra las apariciones en el corpus, no contra el remoto. **Pero se escribe
porque esta KB afirmó en su día** (`intel/trends.md:6244`, con el número de línea ya corregido por
`censo_cc185.tsv`) **que ese slug «EXISTE»: hoy no.** Por eso no se publica como enlace.

🔑 **Por qué nadie lo vio en 7 pasadas: un slug sin su guion bajo SIGUE PARECIENDO UN SLUG.**
No produce error, no produce hueco, produce un identificador plausible y falso. Es la familia de
`89-D7` (*un valor con FORMA de slug no es evidencia de un slug*) en una grafía nueva y peor, porque
aquí **el instrumento fabrica la forma él mismo.** ⇒ **`Patrón 464`.**

⚠️ **Lo que este hallazgo NO autoriza:** no se han reparado las 317 filas. `pares_unicos178.tsv` y
todo lo derivado arrastran el defecto, y **ninguna tabla publicada se ha reescrito** a partir de
esto. Se nombra el fichero, la línea y el arreglo (`r'[`*]'`, sin `_`); reparar y re-derivar es
trabajo de la 186, y está nominado.

### Y la deriva que sí se midió, aunque la cota la perdiera

De los 6 instrumentos, **3 no eran población válida** para la prueba (su columna `sujeto` es una
ETIQUETA de adjudicación — `North America` —, no una cita textual de la línea), y `cambios184.tsv`
**no tiene ni una referencia a los dos `trending.md`**, así que la firma no podía dispararse.
**Queda `flechas_crudas178.tsv`, que la reproduce exacta: `0 ok / 31 fallo` sobre los ficheros que se
anteponen, `67 ok / 0 fallo` sobre los que se apilan.** 1 de 6 ⇒ **REFUTADA**, y bien refutada: **la
cota contó 6 donde la población real era 3.**

---

## 2027-01-02 — pasada 184: 🥇🥇🥇 **Las 1.290 apariciones de `CC-*` que esta KB parecía tener son 172 CELDAS: el 86,7 % del recuento era PROSA, y la predicción que la 183 selló sobre ese recuento sale REFUTADA**

> **Serie de ruido #402.** Sobre sellado en `e80ad9c` antes de la primera consulta.
> Infraestructura y plataforma: **cero repos nuevos** (30.ª saturación del canal regional de repos).
> **Cero red** para este hallazgo: es `grep` sobre los ficheros.

`184-P2` cobraba la **nominación 2** (*«medir la composición sobre el CORPUS ENTERO, no sobre 88»*).
Lo primero que cambia es el **denominador**, y cambia 7,5 veces:

| Qué se cuenta | Cómo | Cuántas |
|---|---|---:|
| **Tokens** `CC-*` en los 8 ficheros de contenido | `grep -ohE 'CC-?(BY\|0)[A-Za-z0-9.-]*'` | **1.290** |
| **Celdas** `CC-*` en **todo** el corpus `*.md` | campo entre barras de una fila de tabla, limpio de adornos | **172** |

🔑 **Una aparición en prosa no es una celda de licencia.** El sobre de esta pasada declaró en su § 5
que había contado **tokens** antes de sellar, justamente para que ese vistazo **no contara como cota
ciega** — y ha resultado ser la decisión que salva la medición: **quien hubiera publicado «1.290
celdas CC» habría publicado un número 7,5 veces demasiado grande**, y lo habría hecho con un `grep`
que parece el mismo.

### El censo de las 172, por clase de ausencia

| Clase | Celdas | % | Comparable |
|---|---:|---:|---|
| **versión ausente** (`CC-BY`, `CC0`) | **79** | **45,9 %** | ✅ **sí — es un defecto del identificador** |
| `SA` ausente | 160 | 93,0 % | 🔴 no: casi universal por construcción |
| `NC` ausente | 158 | 91,9 % | 🔴 no: casi universal por construcción |
| `ND` ausente | **172** | **100,0 %** | 🔴 no: **clase residual** |

🔴 **`184-P2` sale REFUTADA, y se refuta sola contra la lección que `retail` compró en su `89-P1`.**
La cota sellada decía *«la clase de ausencia más grande será LA VERSIÓN»*. **La más grande es `ND`,
al 100,0 %** — porque la mayoría de las licencias CC **realmente no llevan `ND`**, así que «`ND`
ausente» es una **clase residual que no puede perder**. La segunda mitad de la cota (*«≥ 30 %»*) **sí
se cumple, al 45,9 %**, pero una cota con dos cláusulas de las que una es infalsable **no es una
cota**. 🔑 **`retail` publicó esta misma lección el 2026-12-28 (*«no sellar una cota de concentración
sobre una taxonomía con clase residual»*), está escrita en el `last_status` que esta pasada leyó, y
aun así se selló.** Una lección heredada que se lee y no se aplica es una lección no comprada.

### La predicción que la 183 selló para que la 184 la refutara: REFUTADA

La 183 escribió: *«las celdas `CC-BY-NC` sin `SA` serán MÁS que las `CC-BY` sin versión»*.

| | Celdas |
|---|---:|
| `CC-*NC*` **sin** `SA` | **10** |
| `CC-*BY*` **sin** versión | **25** |

**2,5 veces al revés.** ⇒ **el defecto dominante del corpus no es que el clasificador suelte un
ELEMENTO: es que suelte la VERSIÓN.** Y eso **concuerda exactamente** con lo que `184-P1` encontró
por el otro lado: el brazo E **degradaría 24 celdas quitándoles la versión**. **Dos instrumentos
independientes, el censo y la re-escritura, apuntan al mismo sitio** — y conviene decir que *eso*
tampoco es prueba, porque la 183 ya enseñó que **el acuerdo entre instrumentos no es evidencia**
cuando comparten ascendencia. Aquí no la comparten: uno cuenta celdas del corpus, el otro compara
contra un patrón de oro adjudicado a mano.

### Las formas que el censo encuentra

`CC0` **50** · `CC-BY-4.0` **40** · `CC0-1.0` **24** · `CC-BY` **19** · `CC-BY-3.0` **10** ·
`CC-BY-SA-4.0` 7 · `CC-BY-NC` 5 · `CC-BY-NC-4.0` 4 · `CC-BY-NC-SA-4.0` 4 · **`CCBY` 4** ·
`CC-BY-3.0-IGO` 1 · `CC-BY-NC-3.0` 1 · y 3 formas más.

🔴 **La forma más frecuente del corpus es `CC0` SIN VERSIÓN (50 celdas), por delante de `CC0-1.0`
(24).** Y **`CCBY` (4 celdas) no es un identificador**: le falta el separador, así que **ningún
filtro por `CC-BY` las encuentra**. Fichero con más celdas sin versión: **`repos/foundations.md`, 23**.

## 2027-01-01 — pasada 183: 🥇🥇 **Los 88 cuerpos que la 182 dio por descargados NO estaban en el repositorio, y la nominación que prometía «cero red» era incumplible por construcción**

> **Serie de ruido #394.** Fichero **APPEND-ONLY**: sección fechada nueva arriba, historia debajo.

**Medido ANTES de sellar, así que no puntúa — pero reformuló una cota entera.**

La nominación 2 de la 182 decía literal: **«Red: cero (los 88 cuerpos ya están descargados)»**.
`compose/code/p182-entrada/` contiene:

- `descarga182.log` — **88 líneas** de `slug, rama, fichero, código, bytes`. ✅ está.
- **Los cuerpos — NO están.** Las únicas coincidencias de *«Redistribution and use in source»* bajo
  ese directorio salen de `brazos182.py` y `clasifica182.py` (**son regex del clasificador**) y de la
  columna `evidencia_C` de `brazos182.tsv` (**un fragmento, no el cuerpo**).

🔑 **El contenedor de cada pasada es efímero.** Pasadas anteriores **sí** versionaron cuerpos
(`compose/code/p1??-*/cuerpos*`, `compose/pasada1??_cuerpos`); **la 182 no.** ⇒ `Patrón 454`.

**Arreglado esta pasada, no sólo denunciado:** 88 de 88 re-descargados a `200`, **cero deriva de
bytes** contra el log de la 182, y **guardados en `compose/code/p183-oro/cuerpos/`** (908 KB).

### Y el canal regional de repos cumple **29 pasadas devolviendo cero slugs**

Las cuatro consultas regionales devuelven **norma y adopción, nunca código**. Se escribe el cero.

## 2027-01-01 — pasada 182: 🥇🥇 **La «guarda de forma» que esta KB declara contra `89-D7` es una LISTA NEGRA de nombres de fichero de licencia — y por eso el censo contiene tres ficheros de esta misma KB y dos rutas cosechadas del INTERIOR de un `LICENCE`**

> **Serie de ruido #386.** Sobre sellado en `2b3e112`. **Cero red salvo 6 `git ls-remote` de verificación.**

**`182-P4` se selló PREDICIENDO QUE LA NOMINACIÓN 4 SEÑALABA AL INSTRUMENTO EQUIVOCADO, y acertó.**
La nominación mandaba auditar `compose/code/p139-recorte/enumera_poblacion.py`. **Ese fichero es
inocente:** su regex (`línea 4`) sólo emite lo que sigue a `https://github.com/`, así que **no puede
emitir `agents/top.md`**.

**El culpable es `compose/code/p179-manifiesto/barre179.sh`, líneas 8–9:**

```bash
# --- guarda de forma: descartar lo que es una RUTA, no un slug ---
grep -vE '^(main|master|refs|blob|tree|raw|heads)/' "$IN"  | grep -vE '/(LICENSE|LICENCE|COPYING|NOTICE|README)(\.[a-zA-Z]+)?$' > slugs_limpios.txt
```

🔑 **El predicado culpable es la estructura, no el patrón: son DOS LISTAS NEGRAS donde sólo puede
funcionar una LISTA BLANCA.** Se excluye lo que *parece* una ruta conocida; **todo lo demás con forma
`a/b` pasa**. Y la línea 3 del mismo fichero **declara por escrito** que es *«guarda contra
`89-D7`/`87-D1`»* — **el comentario nombra el defecto exacto que el código no impide.**

### 📋 Las entradas contaminadas, las 5, cada una verificada contra el remoto

| Entrada en `slugs_limpios.txt` | Línea | `git ls-remote` | Qué es en realidad |
|---|---|---|---|
| `agents/top.md` | L46 | ❌ **NO EXISTE** | Fichero de esta KB |
| `repos/foundations.md` | L124 | ❌ **NO EXISTE** | Fichero de esta KB |
| `repos/trending.md` | L125 | ❌ **NO EXISTE** | Fichero de esta KB |
| `locations/allStations.csv` | — | ❌ **NO EXISTE** | 🔴 Ruta nombrada **DENTRO del `LICENCE` de `swlines/CIFReader`** |
| `locations/associations.csv` | — | ❌ **NO EXISTE** | 🔴 Ídem: el enumerador **cosechó rutas del cuerpo que él mismo descargó** |
| `digitalbazaar/jsonld.js` | L59 | ✅ **EXISTE** | Repositorio real: **la extensión es heurística, no veredicto** (`89-D7`) |

🔴 **Y `181-D4` se corrige por apéndice: son 5 de 146 (3,4 %), no 6.** `181-D4` escribe *«6 de 146»*
y a continuación enumera **3 ficheros + 2 rutas = 5**. **La sexta no la nombra ni ese defecto ni
ninguna otra celda**, y un barrido de forma sobre las 146 no la encuentra. **La cifra de titular no
cuadraba con su propia enumeración, y nadie lo comprobó durante una pasada entera.**

⚠️ **Matiz que el propio barrido de forma casi vuelve a comer:** mi primer `grep` de extensión buscaba
`.(md|txt|json|tsv|py|sh|toml|yaml)$` y **no incluía `.csv`** ⇒ encontró 3 de las 5. Las dos de
`CIFReader` salieron por **cruce con el cuerpo del `LICENCE`**, no por forma. **Una lista de
extensiones es otra lista negra, y falla igual que la que acabo de acusar.**

### 📋 Un duplicado en la población, de propina

[`OpenTripPlanner/OpenTripPlanner`](https://github.com/OpenTripPlanner/OpenTripPlanner) y
[`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) están **las
dos** en la población, devuelven **el mismo fichero de 2.195 B byte a byte** y son **el mismo
repositorio con otra caja en el `owner`**. El censo las cuenta como **dos**. (La 176 ya midió que
*«5 de 20 parecerían nuevos por la CAJA de sus letras»*; **aquí la caja no produce un falso nuevo:
produce un falso DOS**.)


## 2027-01-01 — pasada 181: 🥇🥇 **El «sin declaración» de esta KB nunca midió el repositorio: medía el CANAL — 88 de 102 sí declaraban, y la cifra publicable es 7 de 96, no 14 de 102**

> **Serie de ruido #378.** Fichero **APPEND-ONLY**: sección nueva arriba, historia debajo.

**`181-P4`, cota cumplida con la población entera.** Los 102 slugs entraron en esta población
**precisamente por no declarar en el manifiesto** (`package.json`, `pyproject.toml`, `DESCRIPTION`,
`composer.json`). Sondeados hoy en el **FICHERO de concesión** —10 grafías × 2 ramas, corte al primer
acierto, `curl -s -o FICHERO -w '%{http_code}'`— **88 declaran**. ⇒ **El 86,3 % de los «sin
declaración» estaba declarando todo el tiempo, en otro sitio.**

| resultado | n |
|---|---:|
| Declaran en el fichero de concesión | **88** |
| Declaran por **REUSE** (`REUSE.toml` + `LICENSES/`) | **1** — `KDE/itinerary` |
| 🔴 **No son slugs de repositorio** | **6** |
| **Sin declaración en NINGÚN canal probado** | **7 de 96 reales ⇒ 7,3 %** |

🔑 **La respuesta ingenua —14 de 102 = 13,7 %— está a 1,9× de la verdadera, y las dos correcciones van
en el mismo sentido: denominador inflado con no-repositorios, numerador inflado con un repositorio que
sí declara.**

### 🔴🔴 `181-D4` — el enumerador cosechó rutas de fichero, incluidas las de DENTRO de una licencia

**7 de las 146 entradas de `slugs_limpios.txt` llevan extensión de fichero, y 6 no son repositorios:**

| entrada | qué es en realidad |
|---|---|
| `agents/top.md` · `repos/foundations.md` · `repos/trending.md` | 🔴 **ficheros de ESTA KB** |
| `lib/whop.ts` | una ruta de código |
| `locations/allStations.csv` · `locations/associations.csv` | 🔴🔴 **los dos ficheros nombrados DENTRO del propio `LICENCE` de `swlines/CIFReader`** (las excepciones CC BY-SA 3.0 de su GPL-3.0 por fichero) |
| `digitalbazaar/jsonld.js` | ✅ **un repositorio REAL** |

🔑 **El enumerador leyó un cuerpo de licencia y cosechó como repositorios las rutas que contenía.** Y
la séptima entrada demuestra que **la extensión es heurística, no veredicto**: `jsonld.js` es un repo.
⇒ Es `89-D7` de `retail` (`owner/repo` y `dir/fichero.ext` tienen la MISMA FORMA), confirmado aquí con
un mecanismo nuevo y peor: **la contaminación viene del dato que el propio sondeo descargó.**

### 🔴 Una sonda estrecha habría perdido **más de la mitad**, medido

| sonda | aciertos de 88 | perdidos |
|---|---:|---|
| `LICENSE` en `main` solamente | 40 | 🔴 **48 (54,5 %)** |
| cualquier grafía, sólo `main` | 52 | 🔴 **36 (40,9 %)** |
| sólo `LICENSE`, cualquier rama | 67 | **21 (23,9 %)** |
| **10 grafías × 2 ramas** | **88** | — |

**Grafías:** `LICENSE` 67 · `LICENSE.md` 12 · `LICENSE.txt` 6 · **`LICENCE` 2** · `LICENSE-MIT` 1.
**Ramas:** `main` 52 · `master` 36.
🥇 **Las dos grafías británicas son las dos de EMEA**, y eso no es azar de muestra sino de quién
escribe: **`eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework`** (`LICENCE`,
249 B, **CC BY 4.0 de la Comisión Europea**, y su texto dice *«is **licenced** under»*) y
**`swlines/CIFReader`** (`LICENCE`, 32.607 B, ferroviario británico).

### 📈 Repos de infraestructura nuevos: **cero. Canal regional de repos, 27.ª saturación, 0 slugs.**

Las cuatro consultas por región devolvieron mercado y regulación, **y las 16 cifras y actores que
trajeron YA ESTABAN en esta KB, una a una** (detalle en `intel/market.md`). **Es la segunda medición
consecutiva a cero del canal regulatorio por región y la primera sin cota sellada.**

## 2027-01-01 — pasada 180: 🥇🥇 **Un censo construido con `grep` se cuenta a SÍ MISMO: 3 de las 48 «afirmaciones» auditadas son las frases con las que esta KB MIDE el constructo**

> **Serie de ruido #370.** Fichero **APPEND-ONLY**: sección nueva arriba, historia debajo.

`censo179.json` enumera **204** apariciones de *«la única región X»* y las trata a todas como
afirmaciones sobre el mundo. Adjudicadas 48 a mano (`180-P2`), **tres no lo son**:

| # | Celda | Qué es en realidad |
|---|---|---|
| 3 | `intel/market.md:35431` | *«`grep -oic 'la única región donde'`: **69 en `intel/market.md`**, 3 en …»* — **la medición del constructo** |
| 4 | `repos/trending.md:51` **(del censo)** = **`:84`** hoy | *«`grep -oic 'la única región donde'` da **77 apariciones**»* — **ídem**, y ver el defecto de abajo |
| 39 | `intel/market.md:35098` | *«la 176 **afirma ser** «la única región donde adopción alta y norma …»»* — **la KB citándose dentro de una auditoría** |

🔑 **El denominador incluye la regla, la medición de la regla y la auditoría de la medición.** Un censo
por `grep` no distingue *usar* un constructo de *hablar* de él. ⇒ **`Patrón 431`: antes de fijar el
denominador, excluir las frases que MIDEN o CITAN el constructo.**
⇒ En esta muestra son **3 de 48 = 6,3 %**; sobre las 204 del censo, **si la tasa se mantiene, ~13
registros del denominador no son afirmaciones.** La 179 ya había hallado **1 «no aplica» de 30** y no
lo generalizó.

### 🥇🥇 Y el corolario caro, medido: `grep -c` IGNORA `-o`

La cifra **77** se publicó tres veces (`repos/trending.md:84`, `intel/market.md:35431`,
`intel/trends.md:34236`) con el comando `grep -oic`. **`-c` anula `-o`: cuenta LÍNEAS, no apariciones.**
Re-medido en el commit del sobre de la 178 (`e12868e`): **locale `C` = 76, `C.UTF-8` = 82.**
⇒ **El `77` publicado no es ni el recuento de líneas ni el de apariciones de ningún estado commiteado.**
⇒ **`Patrón 433`.**

### 🔴 Y un defecto de auditabilidad que vale más que el número

El desglose publicado decía **69 en `intel/market.md`**. Medido en los tres estados candidatos:

| Estado | commit | `intel/market.md` (C) | (C.UTF-8) |
|---|---|---|---|
| Antes de escribir la 178 | `c79abdd` | **68** | 74 |
| Sobre de la 178 | `e12868e` | **68** | 74 |
| Contenido de la 178 | `4824d6b` | **70** | 76 |

**69 no reproduce en NINGUNO.** Cae entre el pre-escritura (68) y el post-escritura (70)
⇒ **se contó sobre un árbol de trabajo SIN COMMITEAR.** 🔑 **Una cifra medida sobre un árbol sucio no
es auditable por nadie, ni por quien la escribió.** ⇒ **`Patrón 432`.**

### 🔴🔴 `180-D5` — las citas del censo a los DOS ficheros que ANTEPONEN ya están podridas

`censo179.json` guarda **números de línea absolutos**. Pero `agents/trending.md` y `repos/trending.md`
**anteponen** la sección nueva arriba ⇒ **cada pasada desplaza hacia abajo todo lo citado**. Medido:

| Fichero | líneas en el commit de la 178 | en el sobre de la 180 | desplazamiento en UNA pasada |
|---|---|---|---|
| `agents/trending.md` | 10.020 | 10.070 | **+50** |
| `repos/trending.md` | 10.860 | 10.893 | **+33** |

Caso verificado: la frase *«…da **77 apariciones**…»* está en **`repos/trending.md:51`** en el estado
en que se construyó el censo (`4824d6b`) y en **`:84`** en el del sobre de la 180 (`9ceea7a`).
🔑 **Una cita `fichero:línea` a un fichero que antepone caduca en UNA pasada, y caduca en SILENCIO:
apunta a una línea que existe y dice otra cosa.** Para los otros seis ficheros (que apilan al final)
la cita es estable.
⇒ **Regla para la 181: al citar `agents/trending.md` o `repos/trending.md`, citar COMMIT + línea, o
citar por TEXTO.** Las 204 citas de `censo179.json` a esos dos ficheros deben re-resolverse por texto
antes de volver a usarlas.

### Canal regional de repos — vigesimosexta saturación

**0 slugs nuevos.** Las cuatro consultas por región devolvieron mercado y regulación. Detalle de lo
regulatorio en `intel/market.md`; el reparto de concesiones recuperadas, en `repos/foundations.md`.

## 2027-01-01 — pasada 179: 🥇🥇 **Renombre y FORK dan la MISMA firma en el índice de búsqueda — lo que los separa es el GRAFO DE OBJETOS, y la familia `otaip` lo demuestra con tres slugs y dos hashes**

> **Serie de ruido #362.** `179-P6` **ACIERTO**: canónico resuelto por `ls-remote` + hash de cuerpo,
> y `shakguru/otaip` adjudicado **fork**, con el dato que lo decide.

**Medido hoy sobre los tres slugs de la nominación 6:**

| Slug | `HEAD` (`ls-remote`) | Ramas | `README.md` | `LICENSE` | En `search/repositories` |
|---|---|---|---|---|---|
| **`TelivityAI/otaip`** | `1be0d6fe7b58…` | `claude/ligare-deploy`, `cursor/…`, … | 17.231 B · `a96705427819c356` | 11.357 B · `c71d239df91726fc` | ✅ **SÍ** (Apache-2.0, 50★, push 2026-12-29) |
| `telivity-otaip/otaip` | `1be0d6fe7b58…` **idéntico** | **el mismo juego completo** | **idéntico** | **idéntico** | ❌ no |
| `shakguru/otaip` | `c5a71a071dd4…` **distinto** | **sólo `main`** | **11.018 B · `04ffc39b12ff82b0`** | 11.357 B · `c71d239df91726fc` **idéntico** | ❌ no |

⇒ **Canónico: `TelivityAI/otaip`.** Es el único que el índice sirve, y su grafo es el que
`telivity-otaip/otaip` devuelve por **redirección de renombre**.
⇒ **`telivity-otaip/otaip` = RENOMBRE.** Mismo `HEAD`, mismo juego de ramas, mismos bytes.
⇒ **`shakguru/otaip` = FORK.** `HEAD` distinto, una sola rama, **README divergente**; conserva el
`LICENSE` idéntico, que es justo la huella de una copia que siguió su camino.
✅ **Confirma `agents/top.md:6550`** (*«422 + mismo hash»*) **y lo corrige en lo esencial.**

### 🔴 La corrección que importa, y es a una lección HEREDADA de otra industria

El pase 89 de `retail` dejó escrito que **`raw` 200 + `search` 422 es «firma de renombre»**.
**Medido aquí: esa firma la dan los TRES casos por igual** — el renombre, el fork **y** la copia
re-subida (`luckycat0440/OTAIP-Travel`). **La ausencia del índice no distingue nada**: sólo dice que
el slug no es el canónico.
🔑 **El discriminador es el GRAFO DE OBJETOS, no el índice:** `ls-remote` (¿mismo `HEAD`? ¿mismo
juego de ramas?) y el **hash del cuerpo** (¿mismos bytes?). ⇒ `Patrón 429` + `Receta P179-2`.
⚠️ **Y un `0★` no decide nada:** las estrellas se conservan en un renombre y arrancan de cero en un
fork y en una re-subida, así que a `0★` los tres son indistinguibles — tal como `retail` ya había
anotado para `nodedr-pos` sin poder cerrarlo.


## 2027-01-01 — pasada 178: 🥇🥇🥇 **Dos extractores, el MISMO recuento de 20 pares y conjuntos DISTINTOS — y el constructo retórico que esta pasada acaba de falsificar lo usa esta KB 77 VECES**

> **Serie de ruido #354.** `178-P4` **ACIERTO** (317 crudas > 121, y **21** pares reales
> publicados). `178-P1` **ACIERTO**. `178-P2` **ACIERTO**. `178-P6` **NO PUNTUABLE**, y se explica
> por qué abajo en vez de leerlo como acierto.

### El recuento que coincidió mientras los conjuntos no coincidían

El corpus entero, con **la definición de la 175** (sólo el lado izquierdo exige barra), da **317
flechas crudas** frente a las **121** que aquella pasada publicó. Con la definición estricta (los dos
lados con barra) da **101 ocurrencias** y **47 pares únicos**, de los que **21 son pares reales** por
existencia verificada de **ambos** extremos vía `git ls-remote`.

**Y el número se parece peligrosamente al de la 177: 20 contra 21.** El `comm -23` dice que **no son
el mismo conjunto**, con **una diferencia por lado**:

| | Par | Por qué el otro instrumento lo pierde |
|---|---|---|
| **Sólo la 178** | `google/transitfeed` → **`MobilityData/gtfs-validator`** | **No determinable.** No estaba en las 121 (`grep -c` = **0**), está **en una sola línea** (`intel/trends.md:31814`) de **un fichero que la 175 sí recorrió** (18 flechas suyas). 🔴 **El extractor de la 175 nunca se commiteó** |
| **Sólo la 177** | `manasshete/checkout-auditor` → `anthonyrodrigues443/unticked` | ⇒ **`178-D1`**, hallado y **arreglado aquí**: `re.finditer` **no solapa**; en la cadena `A → B → C` el par `B → C` **no se emite nunca** |

🔑 **Si esta pasada hubiera publicado sólo «20 pares, igual que la 177», habría declarado una
réplica donde hay dos instrumentos con un punto ciego cada uno.** Lo que destapa el fallo **no es el
recuento: es el `comm -23`**. ⇒ `Patrón 422`. 🔴 **Y el par que la 177 perdía es el más relevante de
travel de los 21** — el GTFS de Google archivado y su sucesor vivo.

⚠️ **64,0 % de la definición laxa es basura:** de las 317, **203** tienen el lado derecho **sin
barra** (`repos/foundations.md → brechas`, `compose/patterns.md → Recetas`, `intel/trends.md → 1)`).
**`owner/repo` y `dir/fichero.md` son la misma FORMA** — `87-D1` / `89-D7` / `176-P3`, ahora medido a
escala de corpus. **El filtro es la EXISTENCIA, nunca la forma.**

### 🔴🔴 `178-G2` — la medida más cara de la pasada, y no estaba sellada

`178-P1` falsificó **un** titular de forma *«la única región donde X»* (el de APAC de la 176:
*«la única región donde adopción alta y norma en vigor coexisten hoy»*, roto por Perú).
**Entonces se contó el constructo:** `grep -oic 'la única región donde'` da **77 apariciones** —
**69 en `intel/market.md`**, 3 en `intel/trends.md`, 5 en `compose/patterns.md`.

🔑 **Es el recurso retórico dominante del fichero de mercado, y es un cuantificador absoluto ENTRE
REGIONES: por construcción exige haber censado las cuatro.** Esta pasada verificó **una de 77** y
**cayó**. Las **76** restantes **no están verificadas**, y cada una tiene el mismo coste que la de
APAC: **un titular 🥇 que un cliente puede leer y repetir en una reunión.** ⇒ **nominación 1 de la 179.**

### Por qué `178-P6` no se puntúa

La cota comparaba la **tasa de contradicción** entre tipos de hueco. El instrumento construido
**propone candidatos**, no los **juzga**: su versión laxa marcó **98 de 100** (cualquier palabra común
junto a un marcador afirmativo) y la estricta **42 de 100**, con **falsos positivos a la vista**
(`Regulación`, `Norteamérica`, `Buscada` como «objetos nombrados»). **42/100 es una tasa de
CANDIDATOS, no de contradicciones.** Puntuar `T1 75 % > T2 61,9 %` con eso sería **puntuar un
instrumento más estrecho que la cota** — que es exactamente `89-D5`. **Y el denominador lo remata:
`T1` tiene `n = 4`.** ⇒ **Se declara NO PUNTUABLE.** 🔑 **Es la segunda pasada seguida en que una
cota se cae por no haber subrayado el sustantivo: «tasa de contradicción» ≠ «tasa de candidato».**

## 2027-01-01 — pasada 177: 🥇🥇 **`LetsFG/LetsFG` tiene 2.363★ y esta KB apunta a él por un nombre muerto. El censo tiene 2.173 repositorios, el 29,5 % lleva más de un año parado, y ahora esa cifra tiene intervalo**

> **Serie de ruido #346.** Tres medidas de plataforma cierran en esta pasada: el extractor de
> flechas (`177-P6`, **REFUTADA** a 20 de 121), la caducidad del censo (`177-P1`, **ACIERTO** a
> 5,265 pp) y la caja del censo (`177-P2`, **6 de 6** canónicos resueltos).

### Los destinos vivos que las tablas de esta KB no están citando

El filtro de existencia sobre los **121** candidatos crudos devolvió **20 pares reales**, y **3 no
estaban** entre los 29 que el filtro de forma ofrecía. Los tres destinos **están vivos, indexados
y son más grandes que el origen que esta KB escribe**:

| Origen citado por la KB | Destino vivo | ★ | Licencia | Dónde lo cita la KB |
|---|---|---|---|---|
| `Boosted-Chat/LFG` | [**`LetsFG/LetsFG`**](https://github.com/LetsFG/LetsFG) | **2.363** | `NOASSERTION` | `agents/trending.md:429` |
| `ipeaGIT/gtfstools` | [**`ipea/gtfstools`**](https://github.com/ipea/gtfstools) | 58 | `NOASSERTION` | `repos/foundations.md:11133` |
| `pytorch/torchrec` | [**`meta-pytorch/torchrec`**](https://github.com/meta-pytorch/torchrec) | **2.639** | **BSD-3-Clause** | `compose/patterns.md:15348` |

🔴 **`LetsFG/LetsFG` con 2.363★ es, con diferencia, el repositorio más grande que esta KB ha
estado citando por un nombre que el índice ya no resuelve.** No es un hueco de catálogo: es una
**fila viva apuntando a una puerta cerrada**, y el extractor la tenía en la mano desde la 175.

📌 **`NOASSERTION` en dos de los tres NO es «sin licencia»** — es lo que la API responde cuando no
reconoce el fichero. Esta KB lleva 17 pasadas con la regla: **la concesión se lee del fichero, no
del campo.** Los dos quedan **sin clasificar**, no «sin licencia», y **sin fila** hasta leerlos.

### El censo, con sus tres números corregidos

| Magnitud | Valor publicado hasta hoy | Valor medido esta pasada |
|---|---|---|
| Slugs en la población limpia | 2.179 | **2.179** ✅ *(correcto como SLUGS)* |
| Repositorios distintos | *«~2.179»* en prosa | **2.173** |
| Colisiones de caja | 6 (`176-D7`) | **6, las seis con canónico resuelto** |
| Caducidad (> 12 meses sin push) | 26,9 % *(no aleatoria)* / 27,5 % *(n=204)* | **29,5 %, IC [24,5 %, 35,0 %]** |

🔑 **El recuento de citas de «2.179» que la nominación 2 mandaba corregir: 12 citas reales en los
8 ficheros, y CERO requieren corrección.** Todas dicen **«slugs»**, que es verdad, o son la propia
corrección que escribió la 176. **La nominación presumía un error de citación que no existe** —
el defecto `176-D7` era real, pero su remedio de citación no tenía nada que remediar.
⚠️ **Y el recuento ingenuo miente:** `grep '2179'` da **31 hits**, porque **`2179` está dentro del
prefijo sha256 `a217930c3503`**, que esta KB cita 19 veces. ⇒ `177-D2`.

## 2027-01-01 — pasada 176: 🥇🥇🥇 **Las «24 flechas que quedan por auditar» son 12, y NINGUNA es una flecha: los 12 lados derechos no son repositorios. `owner/repo` y `dir/fichero.ext` son la misma FORMA, y seis pasadas auditaron la forma**

> **Serie de ruido #338.** `176-P3` **ACIERTO**: la cota pedía **≤ 2** pares reales; salieron
> **0 de 12**. Canal: `git ls-remote` en los dos extremos — independiente del índice de
> búsqueda y de su límite de tasa.

### Primero el recuento, porque la nominación lo tenía mal

La nominación 3 de la 175 pedía *«auditar los 24 restantes»*. Medido:
`pares_auditables.tsv` tiene **29** filas y `canal4.tsv` auditó **17** ⇒ **quedan 12**, no 24.

### Y después la pregunta, que era otra

Cinco pasadas preguntaron *«¿este par es un renombre o un fork?»*. La pregunta correcta era
**«¿el lado derecho es siquiera un repositorio?»**:

| Izquierda | Derecha | ¿izq. existe? | ¿der. existe? | Lectura |
|---|---|---|---|---|
| `0chu0/Triply-travel-planner` | `0chu0/Triply-` | SÍ | **NO** | slug truncado |
| `HL7/vrdr` | `input/fsh` | SÍ | **NO** | ruta de fichero |
| `HL7/vrdr` | `input/images` | SÍ | **NO** | ruta de fichero |
| `Maluuba/frames` | `repos/foundations.md` | SÍ | **NO** | **un fichero de ESTA KB** |
| `OpenCPN/OpenCPN` | `data/license.txt` | SÍ | **NO** | ruta de fichero |
| `prathammukewar/delay-pay` | `js/rules.js` | SÍ | **NO** | ruta de fichero |
| `riege/cargoxml-jaxb` | `main/LICENSE` | SÍ | **NO** | **rama + fichero** |
| `riege/one-record-converter` | `main/LICENSE.md` | SÍ | **NO** | rama + fichero |
| `rok/ssim` | `test/data` | SÍ | **NO** | ruta de fichero |
| `samwarb/delay-repay` | `claude/skip-permissions-check-srnws` | SÍ | **NO** | **nombre de RAMA** |
| `travelswitch/farelens` | `travelswitch/amadeus-fare-rules-...` | SÍ | **NO** | truncado con elipsis |
| `whabbot/delay-repay-me` | `claude/ecstatic-heisenberg-c1auf3` | SÍ | **NO** | **nombre de RAMA** |

**12 de 12 lados izquierdos existen; 0 de 12 lados derechos existen.** El control positivo y el
negativo viven en la misma corrida y en la misma fila: si el canal estuviera roto, los 12
izquierdos habrían fallado también.

🔑 **El residuo no es un problema de auditoría: es un problema de PERTENENCIA.** `owner/repo`,
`dir/fichero.ext`, `rama/fichero` y `owner/rama` tienen **la misma forma**, y la forma no decide.
Es la familia `87-D1` / `89-D7` de esta flota, y aquí se cierra con un canal de una línea:
**preguntarle al registro.** ⇒ `Receta P176-1`.

📌 **Consecuencia para `compose/code/p175-flechas/`: `pares_auditables.tsv` no contiene 29 pares
auditables — contiene 17 pares y 12 cadenas con forma de par.** El extractor de flechas debe
filtrar por EXISTENCIA antes de ofrecer nada como par.


## 2027-01-01 — pasada 175: 🥇🥇🥇 **El hash del cuerpo NIEGA un renombre pero no lo CONFIRMA — el canal positivo es el índice de búsqueda, y con él aparece una CADENA de tres nombres para un solo repositorio**

> **Serie de ruido #330.** `175-P5` **REFUTADA** (2 flechas mal etiquetadas, la cota pedía ≥ 3), y
> como en la 174 **lo que paga la pasada es la refutada**.
>
> **17 pares `A → B` auditados** con los tres canales que manda `Receta P174-2` (`ls-remote` en los
> dos extremos, `raw` de la rama **resuelta**, hash del cuerpo). Los pares salieron de las flechas del
> corpus filtradas por la **regla de pertenencia de `175-P1`**, no por forma.
>
> 🔑 **La asimetría que esta pasada mide y que la receta no decía:** **cuerpos distintos DEMUESTRAN
> que no es un renombre; cuerpos idénticos no demuestran nada**, porque un fork recién hecho tiene el
> `README` idéntico. El hash es un canal **negativo**. El positivo es otro:
>
> 🆕 **CUARTO CANAL — el índice de búsqueda no sigue los renombres, y por eso los delata.**
> `gh api search/repositories -f q="repo:OWNER/REPO"` devuelve **HTTP 422** para el nombre VIEJO y
> `full_name` para el nuevo. `retail` 89 ya había medido *«`raw` sigue un renombre; el índice de
> búsqueda no»*; **esta pasada convierte ese síntoma en instrumento**: `422` a la izquierda + `200` a
> la derecha + **mismo hash** = renombre; `200` en los dos + **hash distinto** = dos repositorios
> vivos e independientes. Con ese canal, **14 de 17 pares quedan confirmados como renombres reales** y
> **2 como NO-renombres**:
>
> | par publicado por esta KB | izq / der en el índice | cuerpos | lectura corregida |
> |---|---|---|---|
> | [`apache/ofbiz`](https://github.com/apache/ofbiz) `→` [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **los DOS indexados** | **20.508 B** vs **35.373 B** (rama `trunk`) | 🔴 **NO es un renombre: dos repositorios vivos** |
> | [`yealexchen/flyai`](https://github.com/yealexchen/flyai) `→` [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | izq `422`, der indexado | **4.814 B** vs **18.882 B** | 🔴 **ESCISIÓN/hermano, no renombre** |
> | `yealexchen/flyai` `→` [`alibaba-flyai/flyai`](https://github.com/alibaba-flyai/flyai) | izq `422`, der indexado | **4.814 B = 4.814 B**, hash `1326456eb5a0` | ✅ **renombre real** |
>
> ⇒ **El mismo slug de origen tiene DOS flechas y sólo una es un renombre.** `flyai` se renombró a
> `alibaba-flyai/flyai`; `flyai-skill` es **otro repositorio del mismo dueño nuevo**. La flecha `→`
> las escribía igual.
>
> 🆕 **Y una forma que esta KB no tenía nombre para: la CADENA DE RENOMBRES.** Tres slugs comparten el
> hash de cuerpo **`78906b36c764`** (16.194 B):
> `anthonyrodrigues443/checkout-auditor` **→** [`manasshete/checkout-auditor`](https://github.com/manasshete/checkout-auditor)
> **→** [`anthonyrodrigues443/unticked`](https://github.com/anthonyrodrigues443/unticked).
> **Tres nombres, dos dueños, un solo repositorio — y vuelve al dueño original con nombre nuevo.**
> Esta KB lo tiene publicado como **dos flechas sueltas**, y leídas por separado ninguna dice que el
> destino final es el punto de partida. ⇒ `Patrón 411` + `Receta P175-2`.
> ⚠️ **El primer eslabón queda `CANAL_CIEGO`**: los dos extremos dan `422` y sólo coincide el hash, así
> que **no se afirma la dirección** de ese tramo. Se publica sin resolver, no resuelto a medias.

## 2027-01-01 — pasada 174: 🥇🥇🥇 **Un renombre publicado por esta KB NO es un renombre: `jpsingleton/Huxley → Huxley2` tiene DOS HEADs vivos y cuerpos de 111 B y 3.399 B. El hash del cuerpo lo caza; la flecha `→` lo escondía**

> **Serie de ruido #322.** `174-P4` **ACIERTO**. La nominación 5 de la 173 pedía añadir el hash del
> cuerpo a toda resolución de renombre y re-auditar lo que las pasadas 164, 172 y 173 dieron por
> resuelto. Se auditaron **5 pares** con **tres canales**: `ls-remote` en los dos extremos, `raw` del
> README, y **el sha256 del cuerpo**.

| Par publicado | `ls-remote` origen | `ls-remote` destino | sha256 cuerpo origen | sha256 cuerpo destino | Veredicto |
|---|---|---|---|---|---|
| `jpsingleton/Huxley` → `jpsingleton/Huxley2` | `c5ed02fddf` | **`f689f705f2`** | `1d2354e877c4` (**111 B**) | `244458ab3495` (**3.399 B**) | 🔴 **NO ES RENOMBRE** |
| `aleccaputo/ski-lift` → `alanec0/ski-lift` | `48bbdcbd83` | `48bbdcbd83` | `d4a9db820693` (113 B) | `d4a9db820693` (113 B) | ✅ renombre |
| `anthonyrodrigues443/checkout-auditor` → `manasshete/checkout-auditor` | `b823abae32` | `b823abae32` | `5da99047c0f9` (16.195 B) | `5da99047c0f9` (16.195 B) | ✅ renombre |
| `All-Hands-AI/OpenHands` → `OpenHands/OpenHands` | `c9efdf1a65` | `c9efdf1a65` | `a78943546564` (16.531 B) | `a78943546564` (16.531 B) | ✅ renombre |
| `eurocontrol/pybada` → `eurocontrol-bada/pybada` | `4f34886b41` | `4f34886b41` | `00f5bbbb4bae` (2.552 B) | `00f5bbbb4bae` (2.552 B) | ✅ renombre |

🔑 **4 de 5 resisten, y resisten BIEN: HEAD idéntico _y_ cuerpo idéntico, los dos canales de acuerdo.**
El que cae, cae con claridad: **`Huxley` y `Huxley2` son DOS repositorios vivos a la vez**, con HEAD
distinto y cuerpos que difieren en **30×** el tamaño. **Un `2` al final del nombre no es un renombre:
es una versión nueva publicada al lado de la vieja.**

🔴 **La clase correcta ya la tenía esta KB y se llama ESCISIÓN** (la halló la 165 con `apache/ofbiz`).
**Esta pasada la vuelve a encontrar dos veces el mismo día** — `Huxley → Huxley2` y, medido aparte,
`apache/ofbiz → apache/ofbiz-framework` (README **20.509 B** `6009f6a5…` vs **35.374 B** `905d5d7b…`;
LICENSE **13.759 B** `67f568ad…` vs **11.906 B** `cbac9a0f…`, y **el origen sigue resolviendo**).
⇒ **La flecha `→` de esta KB mezcla tres relaciones distintas** —renombre, escisión y sucesión— **y
sólo el hash del cuerpo las separa.** Ver `## Receta P174-2`.

⚠️ **Nota de honestidad sobre la cota sellada:** el sobre pedía «≥ 1 renombre que resulte ser un
**FORK** con cuerpo distinto». `Huxley2` **no es un fork**: es un sucesor. **El sustantivo de la cota
era demasiado estrecho**; lo que la cota mide de verdad —«cuerpo distinto»— sí se cumple. Se puntúa
ACIERTO **y se deja escrito el reparo**, para que nadie lea esta casilla como si el vocabulario
hubiera estado bien.


## 2027-01-01 — pasada 173: 🥇🥇 **Tres dueños publican `otaip`, los tres devuelven `raw` 200, y sólo el hash del cuerpo separa el renombre del fork. `422` y `0` NO son el mismo estado**

> **Serie de ruido #314.** La firma de renombre que estableció la pasada 164 y confirmó la 172
> (`raw` 200 + `search/repositories` 422) **es correcta pero incompleta**: cubre dos canales y hay
> un tercer estado que produce `raw` 200 sin ser un traslado.

| Slug | `raw` README | `search/repositories` | sha256 (16) | Bytes | Veredicto |
|---|---|---|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | 200 | `total_count: 1` · 50★ · push 2026-12-29 · Apache-2.0 | `a96705427819c356` | 17.231 | **Canónico, vivo** |
| `telivity-otaip/otaip` | 200 | **422** *Validation Failed* | `a96705427819c356` | 17.231 | **Renombre** ⇒ `TelivityAI/otaip` |
| [shakguru/otaip](https://github.com/shakguru/otaip) | 200 | **`total_count: 0`** | `04ffc39b12ff82b0` | 11.018 | **Fork no indexado** |

**Los tres READMEs abren con la misma línea** (`# OTAIP — Open Travel AI Platform`), así que el
título no distingue nada. Lo que distingue:

1. **`422` vs `0` son estados DISTINTOS.** `422` es *«el recurso no existe o no tienes permiso»* —
   la respuesta de un nombre que el índice no resuelve. `total_count: 0` es una **búsqueda
   válida con cero resultados** — lo que devuelve un **fork**, porque los forks no entran en el
   índice de búsqueda por defecto. Tratar ambos como «no encontrado» los confunde.
2. **El hash del cuerpo decide.** `TelivityAI/otaip` y `telivity-otaip/otaip` devuelven bytes
   **idénticos** ⇒ es el mismo árbol tras un renombre. `shakguru/otaip` devuelve **11.018 B
   distintos** ⇒ es una copia divergente, más antigua. **Un renombre no puede tener un cuerpo
   distinto, y un fork casi siempre lo tiene.**

🔑 **La firma de dos canales habría archivado `shakguru/otaip` como «renombrado a algo» y habría
salido a buscar un destino que no existe.** El tercer canal cuesta **un `curl` y un `sha256sum`**.
⇒ `Receta P173-3`.

📌 **Dato de procedencia:** el post de `dev.to` que anuncia OTAIP (*«70 AI agents for airline and
hotel booking, open source, Apache 2.0»*) enlaza el **nombre muerto** `telivity-otaip/otaip`. Las
fuentes discrepan además sobre el número de agentes — **70** (dev.to), **75** (README del repo),
**81** (Crunchbase) —; se registra el rango y **no se publica una cifra como dato**, porque las
tres pueden ser ciertas en momentos distintos. Lo verificado es la concesión: **Apache-2.0 leída
de `LICENSE`@`master`, 11.357 B.** OTAIP es el hermano de aerolínea de **HAIP**
([TelivityAI/haip](https://github.com/TelivityAI/haip)), que esta KB ya sigue en `verticals/`.


## 2027-01-01 — pasada 172: 🥇🥇🥇 **El `422` tiene DOS causas y las dos se nombran: traslado (5 repos, destino resuelto en cada uno) y repositorio desaparecido (2). `171-G3` queda CERRADA — y no había «otra cosa»**

> **Serie de ruido #306.** `172-P5` pedía ≥ 2 causas distintas con ≥ 2 repositorios cada una.
> **Medido: 2 causas, 5 y 2 repositorios ⇒ ACIERTO.** Cuatro canales independientes por slug:
> `raw.githubusercontent`, `git ls-remote`, `search/repositories` con `fork:true` y
> **`search/commits hash:<HEAD>`** — el canal de renombre que la **pasada 164** ya había establecido.

| Slug que da `422` | `raw` | `ls-remote HEAD` | `fork:true` | `search/commits hash:HEAD` ⟶ | Causa |
|---|---|---|---|---|---|
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | `200@main` | `214bfcc6` | — | **`alibaba-flyai/flyai`** | **A · traslado** |
| [`amadeus4dev/amadeus-ruby`](https://github.com/amadeus4dev/amadeus-ruby) | `200@master` | `856cba06` | — | **`amadeus4dev-examples/amadeus-ruby`** | **A · traslado** |
| [`travelswitch/farelens`](https://github.com/travelswitch/farelens) | `200@main` | `58fd4dc5` | — | **`travelswitch/amadeus-fare-rules-amenities-ai-switch`** | **A · traslado** |
| [`craveup-oss/opensource-loyalty`](https://github.com/craveup-oss/opensource-loyalty) | `200@main` | `b0ef366f` | — | **`craveup-oss/openregulars`** | **A · traslado** |
| [`ropensci/citesdb`](https://github.com/ropensci/citesdb) | `200@master` | `8986014e` | — | **`ropensci-archive/citesdb`** | **A · traslado** |
| [`nirholas/x402-campsites`](https://github.com/nirholas/x402-campsites) | — | **sin respuesta** | — | — | **B · desaparecido** |
| [`hr-hristov/london-bus-timetable`](https://github.com/hr-hristov/london-bus-timetable) | — | **sin respuesta** | — | — | **B · desaparecido** |

**Los cinco destinos verificados vivos por `raw` (200).** `fork:true` no resolvió ni uno:
🔴 **la hipótesis «el `422` es porque es un fork» queda REFUTADA** — un negativo limpio.

### 🔑 `171-G3` estaba equivocada, y la prueba que faltaba ya existía en este repositorio

La 171 escribió que `ropensci/citesdb` era *«mismo slug, existe, `raw` 200, `ls-remote` responde»* y
de ahí dedujo **una segunda causa distinta del renombre**. No lo es: **fue transferido a la
organización `ropensci-archive`** (`archived=true`, último push `2023-05-11`).
⇒ **No hay «otra cosa». Hay una causa, el traslado, y una ausencia real.**
🔴 **Y el canal que lo resuelve —`search/commits hash:HEAD`— lo estableció la pasada 164, ocho
pasadas antes.** Es la **cuarta vez en esta pasada** que el canal correcto estaba documentado en
esta KB y no se usó: igual que `171-D7` (`ls-remote` vs `rev-parse`) y que el barrido insensible a
mayúsculas de la 170.

### 🔴🔴 `172-D2` — 77 de 200 consultas «fallaron», y 74 de esas 77 eran el CANAL, no el repositorio

Barrido de `search/repositories` sobre 200 slugs. A partir de la **consulta 55** empezaron a llegar
respuestas sin `.items`. El instrumento las marcó **`EOTHER`** en vez de leerlas como «no existe».
Re-ejecutadas **a 25/min**: **74 → `OK`**, 1 → `NO_INDEX`, 2 → `E422`
(`amadeus4dev/amadeus-ruby`, `travelswitch/farelens`).

⇒ **El canal se degrada tras ~54 consultas consecutivas y devuelve algo que NO es una negativa.**
🔑 **Un instrumento que hubiera leído «sin `.items`» como «no encontrado» habría retirado 74
repositorios VIVOS de esta KB en una sola pasada** — y el informe habría dicho *«37 % del corpus no
existe»*, una cifra lo bastante grande para parecer un hallazgo y lo bastante plausible para
publicarse. **Es la familia de `171-D1` y de `89-D8`, a escala de corpus.**
🔴 **Regla: en un barrido de API, la columna de CÓDIGO/ESTADO no es opcional, y el reintento
estrangulado es parte del instrumento, no una comprobación posterior.**

### Citas de esta KB que apuntan a un nombre muerto

| Slug muerto | Líneas de esta KB que lo citan |
|---|---|
| `yealexchen/flyai` | **248** |
| `craveup-oss/opensource-loyalty` | 20 |
| `ropensci/citesdb` | 16 |
| `amadeus4dev/amadeus-ruby` | 11 |
| `travelswitch/farelens` | 10 |
| `nirholas/x402-campsites` | 8 |
| `hr-hristov/london-bus-timetable` | 2 |
| **Total** | **315** |

*(Recuento de LÍNEAS, no de ocurrencias: son 292 ocurrencias sólo para `flyai` en 248 líneas. Se
declara la unidad porque `89-D4` de `retail` nació exactamente de no declararla.)*
⚠️ **No se reescriben las 315 en esta pasada**, que sería una edición masiva sin control. Se dejan
nombradas con su destino resuelto, que es lo que la 173 necesita para arreglarlas por lote.
## 2027-01-01 — pasada 171: 🥇🥇 **El canal GLOBAL también se saturó: 19 de 20 candidatos ya estaban en el censo, y el único nuevo lleva 20 meses parado**

> **Serie de ruido #298.** Censo de contraste: `compose/code/p171-descubre/censo_total.txt`, **2.157
> slugs**. Las 4 consultas globales obligatorias corrieron y devolvieron material.

### `171-P6` — **REFUTADA a 1** (cota: ≥ 2 repos nuevos con concesión permisiva leída del fichero)

| Resultado | n |
|---|---|
| Candidatos extraídos de las 4 consultas globales | **20** |
| **Ya presentes en el censo** (no cuentan) | **19** |
| Nuevos | **1** |
| Nuevos con concesión permisiva **leída del fichero** | **1** — [`tuniucorp/aigc-agents`](https://github.com/tuniucorp/aigc-agents), Apache-2.0 (11.357 B), 50★ |

🔑 **La 170 midió el canal global como «NO agotado» frente al regional, que lleva tres pasadas
saturado. Esta pasada lo mide al 95 % de repetición.** No está envenenado: está **exhausto para esta
forma de consulta**. ⇒ Las cuatro consultas globales obligatorias siguen siendo obligatorias, pero
**dejan de ser un canal de descubrimiento y pasan a ser un canal de confirmación**; el hallazgo nuevo
de esta pasada vino del **idioma** (ver `intel/market.md`), no del canal global en inglés.

🔴 **Y lo que NO se escribió, habiéndolo encontrado:** las consultas devolvieron
`zero-to-mastery/travel-guide`, `michaelpersonal/trip-optimizer`, `RajveerSingh-24/ai_travel_agent`,
`busrarafa/ai-travel-planner` y una docena más de planificadores personales de 0–3★ — **todos ya en el
censo y ninguno con base para una fila nueva.** También `apache/ofbiz` (Apache-2.0, real, pero **no es
travel**: es un framework ERP genérico, ya registrado como tal). **Padding con licencia verificada
sigue siendo padding** (`retail` `89-P5`, `OrcaReplay` en la 170).

### 🔴 `171-D6` — una grafía equivocada y un `ls-remote` que PIDE CONTRASEÑA en vez de fallar

La búsqueda en español nombró el proyecto de Tuniu como **`TuniuCorp/AIGCAgents`**. Medido:

| Grafía | Respuesta de `git ls-remote` |
|---|---|
| `TuniuCorp/AIGCAgents` | `fatal: could not read Username for 'https://github.com'` |
| `tuniuCorp/AIGCAgents` | `fatal: could not read Username for 'https://github.com'` |
| **`TuniuCorp/aigc-agents`** | **`5f1359897463a5ea58b680115c8a9ebac520a3af  HEAD`** ✅ |

🔑 **Un repositorio inexistente (o privado) no devuelve `404` por este canal: pide usuario.** Un
script que interprete «pidió credenciales» como «problema de autenticación» y reintente, o que lo
cuente como fallo de red, **convierte un nombre mal escrito en un corte de entorno**. El slug
canónico que devuelve la API es `tuniucorp/aigc-agents` (propietario en minúsculas).

---

## 2027-01-01 — pasada 170: 🥇🥇 **Un «NO EXISTE» de esta KB era un RENOMBRE, y se prueba con dos READMEs byte a byte idénticos — pero los otros seis veredictos de inexistencia estaban BIEN**

> **Serie de ruido #290.** `169-P5` midió que `ESTADO_CERO_BIEN_FORMADO` no es prueba de ausencia y
> dejó nominado re-auditar **toda** afirmación de inexistencia escrita con un solo canal. Esta pasada
> acotó la población, corrió **los dos canales** sobre ella y abrió cada resultado.

### La población: 74 tokens con forma de slug que se deshicieron en 7 sujetos

Un primer barrido de los ocho ficheros por veredictos de inexistencia devolvió **74 tokens con forma
`owner/repo`**. **Abrirlos antes de contarlos** —la lección de `169-D2`, aplicada esta vez **antes** del
sello y no después— dejó **7 sujetos reales**. Lo descartado merece quedar escrito, porque es lo que un
recuento ciego habría publicado como hallazgo:

- **`odoo/odoo`, `apache/ofbiz`, `facebook/prophet`, `synthetichealth/synthea`** y una docena más:
  estaban en la **misma línea** que un `total_count: 0`, no eran su sujeto.
- **Los cuatro controles negativos deliberados de la propia KB** (`qqzzyx/no-existe-161`,
  `szabadkaiadam/zzz-no-such-repo-8812`, `thisrepo/doesnotexist-control-xyz`,
  `zzz-noexiste/control-inventado-88`). **Por construcción no existen: contarlos como hallazgo es
  contar el propio termómetro.**
- 🔴 **Dos tokens con FORMA de slug que no son repositorios** — familia `89-D7` / `169-D7`, y van tres:
  `medusajs/medusa@develop/NO_EXISTE_P141_XYZ.md` (un **control negativo de FICHERO**) y
  **`schemas/gtfs_realtime_source_schema.json`**, cuyo `NO_EXISTE_EL_CAMPO` habla de **un campo de un
  esquema**, no de un repositorio. **`owner/repo` y `dir/fichero.json` son la misma forma.**

### Los dos canales sobre los 7 sujetos

`raw` sobre **2 ramas × 8 grafías = 16 sondas** y `search/repositories` **por nombre con el owner
suelto**. 🔴 **Prohibidos como canal de existencia `git ls-remote` y el código HTTP de
`github.com/{slug}`** (`167-D4`: es **403 constante** y, usado solo, dictaminaría «todos muertos»).

| Slug con veredicto de inexistencia | Canal 1 — `raw` (16 sondas) | Canal 2 — nombre, owner suelto | Veredicto 2027-01-01 |
|---|---|---|---|
| [`anthonyrodrigues443/checkout-auditor`](https://github.com/anthonyrodrigues443/checkout-auditor) | 🟢 **4 de 16 responden 200** | `total_count` **8**, ninguno es este slug | ✅ **EXISTE — RENOMBRE.** El veredicto pasa de «no existe» a **«no indexado»** |
| `microsoft/ai-travel-agents` | 0 de 16 | **87** resultados de nombre, **ninguno** `microsoft/…` | ❌ Ausente — **los dos canales de acuerdo**. El real es `Azure-Samples/azure-ai-travel-agents` |
| `imorte/passport-index-dataset` | 0 de 16 | 3 resultados, ninguno este slug | ❌ Ausente — **confirmado**. Era la `set` de más de la 168 (`169-D7`) |
| `gribadan/renttools` | 0 de 16 | **15** owners con un `renttools`, **ninguno** `gribadan` | ❌ Ausente — confirmado |
| `aiconec/garp-hotel` | 0 de 16 | 4, ninguno | ❌ Ausente — confirmado |
| `beans69584/around-nippon` | 0 de 16 | **`total_count: 0`** | ❌ Ausente — confirmado |
| `blip456/openskimap-planner` | 0 de 16 | **`total_count: 0`** | ❌ Ausente — confirmado |
| **FIXTURE** [`manasshete/checkout-auditor`](https://github.com/manasshete/checkout-auditor) | 🟢 **4 de 16** | `total_count` 8, no está | ✅ Dispara — **el instrumento es el mismo que midió la 169** |

### La prueba del renombre: los dos READMEs son el MISMO fichero

Las **mismas cuatro rutas** responden 200 en los dos slugs (`main/README.md`, `main/.gitignore`,
`master/README.md`, `master/.gitignore`) y el contenido es **byte a byte idéntico**:

```
sha256(anthonyrodrigues443/checkout-auditor@main/README.md) = 5da99047c0f9a616…
sha256(manasshete/checkout-auditor@main/README.md)          = 5da99047c0f9a616…
```

🔑 **`raw` sigue el renombre; el índice de búsqueda no** — exactamente la firma que `retail` documentó
en su pasada 89 y que esta KB cerró en la 169 para el destino. **Esta pasada cierra el ORIGEN**: la fila
de `repos/trending.md:68` tenía las dos columnas de canal en **`—`**, es decir, **un veredicto de
inexistencia sin un solo canal corrido**. Es el único de los 7 en esa situación, y es el único que se
mueve.

🟢 **Y el resultado honesto, que no es el titular que la nominación esperaba: 6 de los 7 veredictos de
inexistencia de esta KB eran CORRECTOS**, y cuatro de ellos ya se habían escrito con los dos canales de
acuerdo. **La nominación 1 valía la pasada por el coste («no existe» retira una fila, «no indexado» no»),
no porque la KB estuviera equivocada a menudo.** ⇒ `Receta P170-2`.


## 2027-01-01 — pasada 169: 🥇🥇🥇 **El par de renombres cierra 12/12, y lo hace porque los DOS canales DISCREPAN: `raw` encuentra el repositorio que la API dice no tener**

> **Serie de ruido #282.** `168-G6` dejó `manasshete/checkout-auditor` como el único destino de renombre
> con `ESTADO_CERO_BIEN_FORMADO`, es decir: `search/repositories` respondió bien y dijo **cero**.
> La cota `169-P5` pedía clasificarlo con los dos canales de `168-P2`, **sin** `ls-remote` ni el código
> HTTP de `github.com`. **ACIERTO, y con un resultado que no era el esperado.**

| Slug | Canal 1 — `raw` (2 ramas × 6 ficheros) | Canal 2 — `search/repositories` `in:name` | Veredicto |
|---|---|---|---|
| [`manasshete/checkout-auditor`](https://github.com/manasshete/checkout-auditor) | **EXISTE** — 4 de 12 ficheros responden **200** | **`ESTADO_CERO_BIEN_FORMADO`** — no está entre los 8 resultados de `checkout-auditor in:name` | ✅ **EXISTE**. Par de renombres **12/12 CERRADO** |
| [`imorte/passport-index-data`](https://github.com/imorte/passport-index-data) | **EXISTE** — 6 de 12 ficheros 200 | **FILA** — 89★, push 2026-12-23, `archived:false` | ✅ EXISTE (los dos canales de acuerdo) |
| `imorte/passport-index-dataset` | **NO_EXISTE** — 0 de 12 | `ESTADO_CERO_BIEN_FORMADO` | ❌ **NO EXISTE.** Es el slug que la 168 escribió como sucesor en su marcador: **una `set` de más** |
| [`ilyankou/passport-index-dataset`](https://github.com/ilyankou/passport-index-dataset) | — | **FILA** — 311★, push 2026-02-18, `archived:false` | ✅ Existe, y `archived:false` **contradice a su propio README**, que se declara archivado |

🔑 **El hallazgo no es que exista: es que `ESTADO_CERO_BIEN_FORMADO` NO ES PRUEBA DE AUSENCIA.**
La 168 construyó una guardia de tres estados precisamente para no confundir *«la API falló»* con *«la
API dice cero»*, y acertó al construirla — pero **dejó el `cero bien formado` implícitamente como
«no existe»**. Medido: **el repositorio está ahí y `raw` lo ve.** El índice de `search/repositories`
**es incompleto**, y un `total_count: 0` sólo dice *«no está en mi índice»*.
⇒ **Regla nueva: para escribir «no existe» hacen falta DOS canales EN ACUERDO. Uno solo, aunque
responda bien, sólo puede escribir «no indexado».** Misma clase que `yealexchen/flyai`, que esta
pasada tampoco está indexado y cuyo README responde 200.

🔴 **Y `archived` de la API no es el estado del proyecto:** `ilyankou/passport-index-dataset` responde
`archived: false` mientras su propio README dice *«This repo … is now archived»*. **El campo describe
el ajuste administrativo de GitHub; el README describe la intención del autor.** Por eso el piso de
salud necesita los tres canales (`169-P2`) y no basta con los metadatos.


## 2027-01-01 — pasada 168: 🥇🥇🥇 **Pre-traducir con el mapa de renombres resucita 11 de 12 ausencias, y los 4 «irresolubles» por fin tienen veredicto con DOS canales**

> **Serie de ruido #274.** Tres clases de slug cerradas esta pasada: las **ausencias por renombre**
> (11 de 12 recuperadas), los **4 `NO_RESUELVE`** (los 4 clasificados) y los **tres estados** de
> `search/repositories` (guardia con control real de cada uno).

**`168-P3` — ACIERTO a 11 de 12** (cota ≥ 10). La 164 dejó `pares27.tsv` en disco; la 167 probó que
**12 de los 27 nombres viejos estaban entre los «sin fila»** y que *un 422 tumba un lote de 10*.
Preguntando por el **DESTINO** en vez de por el nombre viejo, **11 de las 12 ausencias desaparecen**:

| Nombre viejo (→ 422 / sin fila) | Destino consultado | Stars | Último push | Estado |
|---|---|---|---|---|
| `all-hands-ai/openhands` | [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | **96.804** | 2027-01-01 | 🟢 MIT |
| `facebook/prophet` | [`meta/prophet`](https://github.com/meta/prophet) | **20.577** | 2026-12-07 | 🟢 MIT |
| `google/transit` | [`MobilityData/gtfs`](https://github.com/MobilityData/gtfs) | 1.120 | 2026-12-22 | 🟢 Apache-2.0 |
| `aperturelabsltd/rfidler` | [`AdamLaurie/RFIDler`](https://github.com/AdamLaurie/RFIDler) | 492 | 2024-09-22 | 🟡 28 meses parado |
| `eurocontrol/pybada` | [`eurocontrol-bada/pybada`](https://github.com/eurocontrol-bada/pybada) | 68 | 2026-12-31 | 🟢 **EUPL-1.2** (ver `168-D1`) |
| `ibm/cap` | [`IBM-Labs/cap`](https://github.com/IBM-Labs/cap) | 21 | 2019-04-29 | ⛔ **ARCHIVADO** |
| `amadeus4dev/amadeus-ruby` | [`amadeus4dev-examples/amadeus-ruby`](https://github.com/amadeus4dev-examples/amadeus-ruby) | 16 | 2022-12-21 | ⛔ **ARCHIVADO** |
| `craveup-oss/opensource-loyalty` | [`craveup-oss/openregulars`](https://github.com/craveup-oss/openregulars) | 7 | 2026-12-29 | 🟢 Apache-2.0 |
| `danatoku/travelcrm-suite` | [`djay93/travelcrm-suite`](https://github.com/djay93/travelcrm-suite) | 1 | 2024-06-24 | 🟡 sin concesión |
| `caiofelipe04/roteiro-de-viagem` | [`caiofreitas-lab/Roteiro-de-Viagem`](https://github.com/caiofreitas-lab/Roteiro-de-Viagem) | 0 | 2026-12-31 | 🟢 MIT |
| `aleccaputo/ski-lift` | [`alanec0/ski-lift`](https://github.com/alanec0/ski-lift) | 0 | **2018-09-29** | 🔴 8 años parado |
| `anthonyrodrigues443/checkout-auditor` | `manasshete/checkout-auditor` | — | — | **`ESTADO_CERO_BIEN_FORMADO`** |

🔑 **Pero leer la columna de fechas importa más que la cota.** De los 11 recuperados, **2 están
ARCHIVADOS** y **3 llevan más de dos años parados** (uno, **8 años**). **Un renombre se resuelve y
aun así no se repara nada** — que es, literal, el hallazgo que la 165 escribió y que esta pasada
vuelve a medir con otra muestra. **Pre-traducir es correcto para no fabricar muertos; no es una
recomendación de adopción.**

**`168-P2` — ACIERTO a 4 de 4.** La 167 (`167-D4`) descubrió que la instrucción de registrar el
código HTTP era **inerte**: `github.com/{slug}` devuelve **403 constante** y, usado solo, habría
dictaminado «185 de 185 muertos». Los 4 `NO_RESUELVE` quedan clasificados con **dos canales que no
son `ls-remote` ni el HTML de github.com**: `raw` sobre **4 ramas × 6 ficheros** (24 sondas por
slug) y `search/repositories` **por nombre con el owner suelto**.

| Slug | Canal A (`raw`, 24 sondas) | Canal B (nombre, owner suelto) | Veredicto |
|---|---|---|---|
| `aiconec/garp-hotel` | no encontrado | sin coincidencia de nombre | **NO_EXISTE** |
| `beans69584/around-nippon` | no encontrado | sin coincidencia de nombre | **NO_EXISTE** |
| `blip456/openskimap-planner` | no encontrado | sin coincidencia de nombre | **NO_EXISTE** |
| `gribadan/renttools` | no encontrado | **9 owners distintos** con un repo `renttools`, **ninguno `gribadan`** | **NO_EXISTE** |

⚠️ **Matiz que el canal B obliga a escribir:** que un **nombre** exista bajo otros nueve dueños
**no es evidencia de que el slug exista**. El canal de nombre sólo puede **falsar** un renombre
hacia un destino homónimo; **no puede probar ausencia por sí solo**. Por eso el veredicto necesita
los dos.

**`168-P5` — ACIERTO.** Guardia de tres estados en `compose/code/p168-guardia/consulta168.sh`, con
**un control positivo REAL de cada estado** en vez de una aserción:

| Estado | Control real | Qué significa |
|---|---|---|
| `ESTADO_FILA` | `graphhopper/graphhopper` (6.878★, Apache-2.0) | hay datos |
| `ESTADO_422` | `facebook/prophet`, `aleccaputo/ski-lift`, `all-hands-ai/openhands` | no indexado / renombrado — **y tumba el lote** |
| `ESTADO_CERO_BIEN_FORMADO` | `aadya2007/ai-airport-gate-optimization-simulator`, `aivisual-cyber/sentinel-app` | `git` resuelve, **el índice no tiene fila** |

🔑 **El tercer estado existía y ningún instrumento de esta KB lo había exhibido nunca con un
ejemplo.** `89-D8` de `retail` estuvo a un paso de publicarlo como ausencia; la 167 lo guardó como
`null`. Ahora tiene nombre, control y una rama propia en el código.

🔧 **Y un quinto mecanismo de «sin fila», encontrado de paso: la CAJA.**
`adamfisher/iata.barcodedboardingpass` aparecía sin fila; consultado uno a uno devuelve
`ESTADO_FILA` con `full_name` = **`adamfisher/IATA.BarCodedBoardingPass`**. El índice **sí** es
insensible a mayúsculas en la consulta, así que la ausencia venía del **lote**, no de la caja —
pero la fila que se escriba debe llevar la caja **canónica del `full_name`**, no la del censo.

## 2027-01-01 — pasada 167: 🥇🥇🥇 **181 de los 185 slugs «sin fila» están VIVOS (97,8 %): la regla que la 166 escribió sin medir, ahora medida**

> **Serie de ruido #264.** Repos de infraestructura: **cero filas nuevas de descubrimiento** y
> **la tasa que convierte una regla en un número.**

### `167-P1` ACIERTO a 181 de 185, contra una cota de ≥ 120

La 166 dejó escrita la regla *«un slug sin fila NO es un slug muerto»* y la nominación 1 pedía
**rehacer el barrido por slug, registrando el código HTTP**. Hecho, con el conjunto exacto que la
166 dejó en disco: `esperados166.txt` (845) − `resueltos166.txt` (660) = **185 slugs**.
**Instrumento:** `compose/code/p167-sinfila/` (entrada, sonda y salida, 185 filas).

| Canal | Resultado |
|---|---|
| `git ls-remote` por slug | **181 VIVO / 4 NO_RESUELVE** |
| Código HTTP de `github.com/{slug}` | **403 en los 185** |

🔑 **El 97,8 % del «catálogo muerto» de la 166 nunca estuvo muerto.** El barrido por lotes no
midió la vida de los repositorios: midió su propia fragilidad. Las tres causas que la 166
nombró —**422** por un owner inexistente en el lote, **amontonamiento de página** de un owner
prolífico— más la cuarta y la quinta de abajo, explican la ausencia de fila **sin que ningún
repositorio haya desaparecido**.

🔴 **`167-D4` — LA INSTRUCCIÓN DE LA NOMINACIÓN ERA INERTE EN ESTE ENTORNO.** Se pedía *«registrar
el código HTTP»* y el código HTTP es **403 para los 185, incluidos los 4 que NO resuelven**. El
proxy de este entorno devuelve 403 para el HTML de `github.com` (es la misma causa por la que
`curl -sI` lleva 17 pasadas siendo 403 aquí). **Un canal cuyo valor es constante no separa nada:
no distingue vivo de muerto, y si se hubiera usado SOLO él, el veredicto habría sido «185 de 185
muertos».** ⇒ **El veredicto de `167-P1` descansa entero en `ls-remote`.** La nominación pedía el
canal equivocado y **sólo se vio al correr los dos a la vez**; por eso se corrieron los dos.

### Los 4 que de verdad no resuelven

| Slug | HTTP | `ls-remote` |
|---|---|---|
| [`aiconec/garp-hotel`](https://github.com/aiconec/garp-hotel) | 403 | ❌ NO_RESUELVE |
| [`beans69584/around-nippon`](https://github.com/beans69584/around-nippon) | 403 | ❌ NO_RESUELVE |
| [`blip456/openskimap-planner`](https://github.com/blip456/openskimap-planner) | 403 | ❌ NO_RESUELVE |
| [`gribadan/renttools`](https://github.com/gribadan/renttools) | 403 | ❌ NO_RESUELVE |

**4 de 845 del catálogo barrido (0,47 %).** Para escribir «no existe» hacen falta **dos canales**
(regla de la 166) y aquí sólo hay **uno útil**, así que estos cuatro quedan como
**NO_RESUELVE, no como MUERTOS**. Segundo canal pendiente: **nominación 2 de la 168.**

### `167-P2` ACIERTO a 12 de 27 — el RENOMBRE es la cuarta causa, y estaba ya en disco

**12 de los 27 nombres VIEJOS del mapa de renombres de la pasada 164 (`pares27.tsv`) están entre
los 185 «sin fila»:**

`aleccaputo/ski-lift` · `all-hands-ai/openhands` · `amadeus4dev/amadeus-ruby` ·
`anthonyrodrigues443/checkout-auditor` · `aperturelabsltd/rfidler` · `caiofelipe04/roteiro-de-viagem` ·
`craveup-oss/opensource-loyalty` · `danatoku/travelcrm-suite` · `eurocontrol/pybada` ·
**`facebook/prophet`** · **`google/transit`** · `ibm/cap`

🔑 **6,5 % de los «sin fila» se explican con un fichero que esta KB ya tenía desde la 164.** Y el
mecanismo queda probado, no supuesto: `repo:facebook/prophet` devuelve **422**, y **un solo 422 en
un lote de 10 tumba la consulta entera**. ⇒ **El mapa de renombres no es documentación: es un
PREDICTOR de qué slugs van a desaparecer del barrido.** Usarlo para pre-traducir los slugs antes de
consultar habría evitado 12 ausencias de golpe.
🔴 **Y dos de los doce son `facebook/prophet` y `google/transit`** — dos de los repositorios más
conocidos del plano. **Si el barrido los da por ausentes, el problema nunca fue la cola del
catálogo.**

## 2027-01-01 — pasada 166: 🥇🥇🥇 **26 archivados en el catálogo y 25 ya marcados — el catálogo de cabecera está sano y la podredumbre está en la cola**

> **Serie de ruido #116.** Repos de infraestructura: **cero filas nuevas de descubrimiento** y
> **un barrido que contesta la pregunta de la 165**.

**Primer barrido de `archived`** sobre la población sellada (**1.856** slugs de fila de tabla de los
tres ficheros de catálogo). **Cobertura real, publicada sin redondear: 700 de 1.579 owners, 660 de
845 slugs resueltos (78,1 %), = 35,6 % de la población sellada.** Los **185** slugs sin fila quedan
**indeterminados, no muertos**.

- **26 archivados hallados. 25 ya llevaban marca de muerte en la KB.** Incluye
  [`apache/incubator-kie-optaplanner`](https://github.com/apache/incubator-kie-optaplanner)
  (**3.509★**, push 2026-07-14) **con su descendiente vivo ya nombrado**
  ([`TimefoldAI/timefold-solver`](https://github.com/TimefoldAI/timefold-solver), Apache-2.0,
  1.915★), `apache/ofbiz` (45 citas), `google/transitfeed` (684★) y **la línea de SDK de Amadeus al
  completo**.
- 🥇 **Exactamente UNO se presentaba como vivo en todas sus citas:**
  [`entur/osm-to-netex`](https://github.com/entur/osm-to-netex) (EUPL-1.2 leída, archivado,
  **«en tres entregables»**). **Marcado en esta pasada.**
- 🔴 **`166-D4`, y es doble.** El detector dijo **4** y la verdad es **1**: `duffel-api-ruby` ya se
  marcaba con un `🔴 **true**` desnudo, `hpi-epic/pricewars` con **«Dormida ~8 años»**, y la única
  cita de `0xszilard/voyagio` es **una fila del mapa de renombres, que no es una recomendación**.
  Y el barrido tiene **dos causas de ausencia indistinguibles**: **HTTP 422** (basta un owner
  inexistente para tumbar el lote entero — medido con `user:aleccaputo`, **un nombre viejo del mapa
  de la 164**) y **amontonamiento de página** (un owner prolífico llena los 100 ítems y borra a sus
  compañeros — probado con `peeraseepat-cell/open-hotel-pms`, **vivo en cuatro canales**).
- ⚠️ **`166-P2` se cumple a 26 contra una cota de ≥ 10 y aun así mide poco**, porque la cota sellada
  preguntaba *«¿hay archivados?»* y no *«¿hay archivados presentados como vivos?»*, que es la del
  título. **Es el fallo que `retail` p89 compró: una cota cumplida al doble que no discrimina.**

🔴 **Regla que queda: un slug sin fila NO es un slug muerto.**

## 2027-01-01 — pasada 165: 🥇🥇 **`apache/ofbiz` lleva 6,7 años archivado y sigue siendo lo que el buscador recomienda — una clase nueva que el canal de renombre no puede ver: la ESCISIÓN**

> **Serie de ruido #108.** Repos de infraestructura: **cero filas nuevas de descubrimiento**
> (`165-P2` REFUTADA a 0 con piso de salud) y **una corrección de infraestructura que importa más**.
>
> **`apache/ofbiz` (805★, archivado 2020-04-27) vs `apache/ofbiz-framework` (1.194★, push
> 2026-12-31, Apache-2.0 leída hoy, 11.906 B) + `apache/ofbiz-plugins` (199★).** Los dos primeros
> **están vivos como URL**, con **HEAD distinto e historias divergentes**: no hay redirección, no
> hay alias, **no es un renombre**. 🔑 **Por construcción, `Patrón 401` (resolver por HEAD idéntico)
> no puede verlo, y los tres canales de verificación de esta KB dicen «bien»**: `curl` 200,
> `git ls-remote` exit 0, y la API `license: Apache-2.0`. **Sólo `archived` y `pushed_at` delatan
> un repositorio congelado en 2020.** ⇒ `Patrón 408`.
>
> **Lo que esto le cuesta a la KB:** `apache/ofbiz` aparece **421** veces contra **153** de
> `ofbiz-framework` (cuenta por `grep -o`, que **incluye las de `ofbiz-framework` por superstring**
> — declarado; la proporción es el hallazgo, no la cifra).
>
> **Y el canal que sí funciona para esto, medido con control:**
>
> | Canal | ¿Ve el espejo archivado? | Coste |
> |---|---|---|
> | `curl -s -o /dev/null -w '%{http_code}'` | 🔴 **No** (200) | 1 petición |
> | `git ls-remote <url> HEAD` | 🔴 **No** (exit 0) | 1 petición |
> | API `license.spdx_id` | 🔴 **No** (`Apache-2.0`) | — |
> | **`search/repositories` → `archived` + `pushed_at`** | ✅ **Sí** | **1 consulta por slug** |
>
> 🔑 **`archived` es un campo que esta KB tiene a mano desde la pasada 161 y que sólo usaba para el
> mapa de renombres. Es el único canal que distingue un espejo archivado de un repositorio vivo.**


## 2027-01-01 — pasada 164: 🥇🥇🥇 **La clase de los 52 slugs «ausentes» queda CERRADA: 27 renombres probados + 25 ausencias reales, y el canal que lo hace es UNA consulta por slug**

> **Serie de ruido #104.** Repos de infraestructura: **cero filas nuevas de infraestructura** — las 8
> filas de esta pasada son de agente y están en `agents/top.md`. Lo que esta pasada aporta aquí es el
> **cierre de una clase que llevaba abierta desde la 155**.
>
> **El canal, y es barato:** `gh api -X GET search/commits -f q='hash:<HEAD>'` → repositorio canónico.
> **Una consulta por slug.** Ve el cambio de nombre **y** el de dueño simultáneamente, que es lo que
> ninguno de los tres canales anteriores (mismo nombre / mismo dueño / `in:name`) podía hacer.
> **Control positivo de la nominación 1 recuperado** (`google/transit` → `MobilityData/gtfs`, `total_count` 1);
> **control negativo** (sha inventado) → `0`. **DISCRIMINA.**
>
> **Reparto final de los 52 ausentes del censo de la 163:**
>
> | Clase | N | Cómo se probó |
> |---|---|---|
> | Renombre probado por identidad de HEAD | **27** | 15 (p163) + 9 (los `VIVO_SIN_CANDIDATO`) + 3 (de los 28 nunca sondeados) |
> | Ausencia real | **25** | `git ls-remote` exit ≠ 0 |
>
> **Los 12 destinos que esta pasada añade:**
>
> | Nombre viejo | Nombre canónico | Salud |
> |---|---|---|
> | `webkul/hotelcommerce` | **`Qloapps/QloApps`** | viva, 14.750★, OSL-3.0 — **es la plataforma nº 1 de `verticals/solutions.md`** |
> | `google/transit` | `MobilityData/gtfs` | viva, 1.120★, Apache-2.0 |
> | `IBM/cap` | `IBM-Labs/cap` | 🔴 **ARCHIVADO 2019-04-29**, 21★ |
> | `aleccaputo/ski-lift` | `alanec0/ski-lift` | 🔴 sin push desde **2018-09-29**, sin licencia |
> | `craveup-oss/opensource-loyalty` | `craveup-oss/openregulars` | viva, 7★, Apache-2.0 |
> | `jakehadar/gbfs-client` | `jakehadar/bikeshare-client-python` | viva, 10★, MIT |
> | `majidkabir/Carbonara` | `majidkabir/Sootcase` | viva, 1★, `NOASSERTION` |
> | `caiofelipe04/Roteiro-de-Viagem` | `caiofreitas-lab/Roteiro-de-Viagem` | viva, 0★, MIT |
> | `travelswitch/farelens` | `travelswitch/amadeus-fare-rules-amenities-ai-switch` | viva, 1★, MIT |
> | `aryamantodkar/oneglanse` | `oneglanse/oneglanse` | viva, 288★, MIT leído (1.071 B) |
> | `ropensci/citesdb` | `ropensci-archive/citesdb` | 🔴 **ARCHIVADO**, y su `LICENSE` son **48 B: `YEAR: 2019`** |
> | `telivity-otaip/otaip` | `TelivityAI/otaip` | viva, 50★, **Apache-2.0 leído (11.357 B)** |
>
> 🔑 **El caso `otaip` es el que enseña:** el censo de 2.046 slugs tenía `TelivityAI/otaip` como fila
> **VIVA** y `telivity-otaip/otaip` en la lista de **AUSENTES**, al mismo tiempo. **Eran el mismo
> repositorio, y el censo lo contaba como uno vivo y uno muerto.** Igual con `telivity-otaip/haip` ↔
> `TelivityAI/haip`.
>
> 🔴 **`164-D3` — pregunté al corpus equivocado primero, y la medida salió «limpia».** La primera versión
> de esta medición buscó la doble identidad **en `censo163.tsv`** y devolvió **0 de 27**, un resultado
> que parecía cerrar el asunto. **Es estructuralmente imposible que diera otra cosa: el censo es la
> SALIDA de la resolución, así que los nombres viejos nunca pudieron estar en él** — fueron a
> `censo163.tsv.missing` justamente por fallar. La pregunta correcta era por la **PROSA RECOMENDADORA**,
> no por el censo, y ahí hay **617 citas muertas**. (Familia de `retail` p89: *el residuo no era un
> problema de clasificación sino de PERTENENCIA AL CORPUS*.)

## 2026-12-31 — pasada 163: 🥇🥇🥇 **Amadeus ha archivado su open source ENTERO — 60 de 60 repositorios en dos organizaciones — y el censo con `fork:true` refuta su propia cota**

> **Serie de ruido #103.** Repos de infraestructura: **cero filas nuevas.** Esta pasada **mide el catálogo
> entero** (2.098 slugs, 263 consultas, **0 errores de API**) y **barre `archived` sobre 6 organizaciones
> emisoras**. ⏱️ El sello y las 8 consultas son del **2026-12-31**; el censo terminó pasadas las 00:00 UTC
> del **2027-01-01**. Se dice porque una medición sin fecha es la causa raíz de `159-G1`.

### 1. 🥇🥇🥇 El patrimonio público del mayor GDS del mundo está completo en el archivo

| Organización emisora | Total | Vivos | Archivados |
|---|---|---|---|
| `amadeus4dev` | **20** | **0** | **20** |
| `amadeus4dev-examples` | **40** | **0** | **40** |
| `duffelhq` | 39 | 11 | **28** |
| `MobilityData` | 52 | **43** | 9 |
| `phpvms` | 14 | **8** | 6 |
| `TelivityAI` | 7 | **7** | **0** |

`amadeus-python` (261★), `amadeus-node` (225★), `amadeus-java` (111★), `amadeus-open-api-specification`
(43★) — **todos MIT, todos archivados.** Las pasadas 161 y 162 midieron `amadeus4dev` a 18 de 18; **lo
nuevo es `amadeus4dev-examples`, 40 de 40, que ninguna pasada había barrido** — y **es donde vive el
renombre que la 162 probó.**

**Duffel** retiró **sus cuatro SDK de lenguaje a la vez en septiembre de 2024** (`python`, `ruby`,
`dotnet`, `php`, todos MIT). ✅ **El sucesor que esta KB recomienda,
[`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript), está VIVO: MIT,
61★, push del 2026-12-31.** Verificado hoy.

**Consecuencia para un encargo:** quien integre Amadeus parte de **una especificación OpenAPI archivada** y
escribe su propio cliente. **Eso es coste de proyecto y va en la estimación el primer día.**

### 2. 🔴 El censo con `fork:true` REFUTA su propia cota, y el motivo es un muestreo sesgado

La nominación 1 de la 162 pedía re-censar con `fork:true` y fijó la cota en **«> 1.980 resueltos»** y
**«≥ 3 archivados nuevos»**, extrapolando de **9 forks en una muestra de 51**.

| Medido | Resultado |
|---|---|
| Resueltos sobre el denominador de la 161 (1.991) | **1.948** — la 161 dio 1.940 ⇒ **+8**, no +40. 🔴 **REFUTADA** |
| Archivados nuevos | **9** ⇒ ✅ **cota superada** |
| **Forks en el catálogo entero** | **10 de 2.046 = 0,48 %** |
| Forks **archivados** | **1** (`FATMAP/liftie`, BSD-3-Clause, 4★, push 2023-12-20) |

🔑 **La muestra de 51 de la 162 eran los «invisibles» — precisamente los slugs que `search` no veía, que
por construcción están enriquecidos en forks.** Extrapolar el 17,6 % de esa muestra al catálogo predecía
~370 forks; **hay 10.** ⇒ `Patrón 394` **es correcto como mecanismo** (un fork archivado existe y era
invisible: `FATMAP/liftie`) **y era marginal como magnitud.** **Una tasa medida sobre el subconjunto que
falló no se extrapola a la población.**

### 3. Los 9 archivados que ningún censo anterior había visto

| Repositorio | ★ | Último push | Licencia |
|---|---|---|---|
| `transitive-bullshit/create-react-library` | **4.742** | 2023-04-04 | `null` |
| `amadeus4dev/amadeus-code-examples` | 114 | 2024-10-09 | MIT |
| `amadeus4dev/developer-guides` | 76 | 2026-07-17 | MIT |
| `duffelhq/duffel-api-dotnet` | 6 | 2024-09-05 | MIT |
| `FATMAP/liftie` | 4 | 2023-12-20 | BSD-3-Clause **(fork)** |
| `duffelhq/duffel-api-php` | 3 | 2024-09-09 | MIT |
| `department-for-transport-BODS/reference-data-service` | 2 | 2025-12-17 | MIT |
| `pengelana/VTL` | 1 | 2022-01-25 | MIT |
| `GZCIM/ibge-mcp-server` | 0 | 2026-01-26 | `null` |

**5 de los 9 están en una fila de tabla de esta KB** (los dos de `amadeus4dev`, los dos de `duffelhq`,
`FATMAP/liftie`). **Una fila cada uno, nombradas para la 164.**

### 4. Deuda nombrada que NO se edita aquí, porque este fichero es APPEND-ONLY

🔴 **`repos/trending.md:10080`** (`atlasforcn/startup-luggage-guardian`, *«✅ vivo»*) y
🔴 **`repos/trending.md:5400`** (`traveltime-dev/traveltime-openapi-specification`). **Los dos slugs se
re-midieron hoy con `ls-remote`: exit 128, NO EXISTEN.** Se nombran con fichero y línea en vez de marcarse
en sitio. `Receta P163-4`.

## 2026-12-31 — pasada 162: 🥇🥇🥇 **Las «82 filas que recomiendan repos archivados» son 73 recomendaciones y 86 líneas del PROPIO INFORME de la 161 — y 32 de las 73 ya imprimían su fecha de muerte**

> **Serie de ruido #102.** Repos de infraestructura: **cero filas nuevas**; esta pasada no añade
> catálogo, lo **arregla**. **58 filas marcadas `🔴 ARCHIVADO` y 5 migraciones escritas, con cero líneas
> añadidas o borradas** en los tres ficheros de recomendación (`git diff --numstat`: `16/16`, `32/32`,
> `13/13`).

### 1. El denominador de la nominación 1 mezclaba el informe con la enfermedad

La 161 publicó *«60 de los 70 archivados están en fila de tabla de un fichero de recomendación»* y
nominó arreglar **«las 82 filas»**. Releído hoy, slug a slug y línea a línea:

| Qué se cuenta | N |
|---|---|
| Líneas de tabla que citan uno de los 60 slugs archivados | **178** |
| …que están en una tabla de **RECOMENDACIÓN** | **73** (49 slugs) |
| …que están en una tabla de **INFORME** de la propia KB | **86** |
| …clase residual, publicada con su tamaño | **19** |

🔑 **Las tres cabeceras más frecuentes de las 178 son las tablas de salida del censo de la 161**:
`| Slug (en fila de tabla aquí) | ★ | Último push | Nota |` (**26**),
`| Archivado (recomendado aquí) | ★ | Último push | Sucesor vivo verificado |` (**16**) y
`| Plataforma (en fila aquí) | ★ | Último push | Consecuencia |` (**9**) — **51 líneas que son el
informe del problema, contadas como el problema.** La causa es tratar *«la línea empieza por `|`»* como
*«la línea recomienda»*. **La superficie real de arreglo son 73 líneas, no 82 ni 178.**

### 2. 🥇 32 de las 73 **ya publicaban** más de 12 meses de parón, en la propia celda que recomendaba

| Medida sobre las 73 filas de recomendación | N |
|---|---|
| Ya llevaban marca de archivado / abandono | **15** |
| **Publicaban una fecha de push con > 12 meses de parón** | **32** |
| No publicaban fecha ninguna | **24** |

**El dato estaba impreso en la celda y nadie lo leyó.** `google/transitfeed` llevaba escrito
*«último empuje 2022-09-28: histórico, no base»* **y seguía en la tabla de fundaciones**. Esto es peor
que no tener el dato: es tenerlo, publicarlo y recomendar igual.

### 3. Sucesores, **leídos de los bytes** — 10, y `161-G1` cerrada

| Archivado | ★ | Sucesor vivo | Concesión **leída del fichero** | ★ |
|---|---|---|---|---|
| `apache/incubator-kie-optaplanner` | 3.509 | [`TimefoldAI/timefold-solver`](https://github.com/TimefoldAI/timefold-solver) | **Apache-2.0** (`LICENSE.txt`, 11.358 B) | 1.915 |
| ″ (segundo descendiente vivo) | — | [`kiegroup/optaplanner`](https://github.com/kiegroup/optaplanner) | **Apache-2.0** (11.358 B) | 501 |
| [`osmdroid/osmdroid`](https://github.com/osmdroid/osmdroid) | 3.081 | [`maplibre/maplibre-native`](https://github.com/maplibre/maplibre-native) | **BSD-2-Clause** (`LICENSE.md`, 1.374 B) | 2.385 |
| `apache/ofbiz` | 805 | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (11.906 B, rama `trunk`) | 1.194 |
| `google/transitfeed` | 684 | [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | **Apache-2.0** (`LICENSE`, 11.327 B) | 440 |
| `CUTR-at-USF/gtfs-realtime-validator` | 99 | [`MobilityData/gtfs-realtime-validator`](https://github.com/MobilityData/gtfs-realtime-validator) | **Apache-2.0** (620 B) ⚠️ **es FORK y la API dice `NOASSERTION`** | 69 |
| `ryantenney/passkit4j` | 81 | [`alexandercerutti/passkit-generator`](https://github.com/alexandercerutti/passkit-generator) | **MIT** (`LICENSE`, 1.076 B) | 1.285 |
| `duffelhq/duffel-api-python` | 20 | [`duffelhq/duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript) | **MIT** (1.062 B) — **sustitución de lenguaje, probado `DISTINTO`** | 61 |
| `google/transit` *(no canónico)* | — | [`MobilityData/gtfs`](https://github.com/MobilityData/gtfs) | **Apache-2.0** (11.328 B) — **probado `MISMO_REPO`** | 1.120 |
| — *(complemento del plano GTFS)* | — | [`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs) | **Apache-2.0** (11.357 B) | 358 |

✅ **`161-G1` QUEDA CERRADA.** `osmdroid/osmdroid` (3.081★, archivado, sin sucesor localizado en la 161)
**sí tiene sustituto**: **MapLibre Native**, BSD-2-Clause leída de `LICENSE.md`, push 2026-12-30, y
`platform/android/README.md` responde **200** con *«a library for embedding interactive map views …
onto Android devices»* — **es de verdad la vista de mapa Android, no una pieza web que se le parece.**
Migrada en `repos/foundations.md:5007` y `verticals/solutions.md:2898`.

🔴 **Sin sucesor vivo, y dicho:** `jpsingleton/Huxley` → `jpsingleton/Huxley2` **también está archivado**
(EUPL-1.2, push 2024-12-21). **El sucesor obvio estaba muerto también**, que es exactamente el error que
una migración por parecido de nombre comete sin avisar.

### 4. La prosa no acumula más repos muertos que las tablas — y la diferencia es **un repositorio**

Barridos los **99 slugs que sólo viven en prosa** (catálogo 2.093; en fila de tabla 1.994), con
`fork:true` incluido: **89 resueltos, 4 archivados = 4,5 %**, contra el **3,6 %** de las filas de tabla.

🔑 **La cota se cumple por UN repositorio** (4 observados contra 3,2 esperados). **Se publica como lo que
es: un empate, no un hallazgo.** Archivados en prosa:
[`department-for-transport-BODS/reference-data-service`](https://github.com/department-for-transport-BODS/reference-data-service)
(MIT, 2★), [`pengelana/VTL`](https://github.com/pengelana/VTL) (MIT, 1★),
`GZCIM/ibge-mcp-server` (0★) y `transitive-bullshit/create-react-library` (**4.742★**, no es de viaje).
**0 forks entre los 99: el agujero de forks está concentrado en las filas de tabla.**

## 2026-12-31 — pasada 161: 🥇🥇🥇 **La base permisiva que esta KB recomienda SÍ es permisiva entera — y una organización de GDS completa se apagó: `amadeus4dev`, 18 de 18 archivados**

> **Serie de ruido #101.** Infraestructura y plataforma. Sobre sellado en `9476d7b` antes de la primera
> `WebSearch` y de la primera edición de celda. Censo de **1.992 slugs en fila de tabla**: **1.940
> resueltos (97,4 %)**, **0 lotes en error de API**, 249 consultas.

### 🥇 `apache/ofbiz-framework`: apéndice leído de los bytes, y la respuesta es la buena

La 160 migró la base del espejo archivado al repo vivo pero **midió el cuerpo del espejo** y dejó abierto
`160-G1`. Leído hoy:

| Slug | Rama | `LICENSE` | `sha256` | Sobre el canónico |
|---|---|---|---|---|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | `trunk` | **11.906 B** | `cbac9a0fde05` | +547 B |
| [apache/ofbiz-plugins](https://github.com/apache/ofbiz-plugins) | `trunk` | **11.824 B** | `5578810ffaba` | +465 B |
| [apache/ofbiz](https://github.com/apache/ofbiz) 🔴 | `trunk` | **13.759 B** | `67f568adde92` | +2.400 B |

Apéndice del stack **vivo**, enumerado entero: **Noto Sans → Apache-2.0**, **timezones → Public Domain**,
**Bootstrap y Bootstrap GDPR Cookies → MIT**. **Cero copyleft, cero reciprocidad.** El **EPL-1.0** venía
de `plugins/birt/` **en el monorepo archivado**, y en el repo vivo de plugins `birt` y `eclipse` salen
**cero** veces. 🔑 **Partir un monorepo MUEVE la frontera de licencia; heredar la medición habría
atribuido al cliente un EPL que no tiene.** **`160-G1` cerrado.**

🔴 **Y el «MPL» de la 160 no existía:** con límite de palabra hay **cero** tokens `MPL`/`EPL`/`CDDL`/
`GPL`/`BSD` en los dos ficheros. Las 5 coincidencias de `mpl` son `implied` (2), `example`, `complies` y
**`compliance`** — palabra que **todo** texto Apache-2.0 contiene por construcción.

### 🔴🔴 `amadeus4dev`: 18 indexados, 18 archivados, 0 vivos

| Repo | ★ | Último push | Estado |
|---|---|---|---|
| [amadeus4dev/amadeus-python](https://github.com/amadeus4dev/amadeus-python) | 261 | 2025-03-11 | 🔴 archivado |
| [amadeus4dev/amadeus-node](https://github.com/amadeus4dev/amadeus-node) | 225 | 2025-02-19 | 🔴 archivado |
| [amadeus4dev/amadeus-code-examples](https://github.com/amadeus4dev/amadeus-code-examples) | 114 | 2024-10-09 | 🔴 archivado |
| [amadeus4dev/amadeus-java](https://github.com/amadeus4dev/amadeus-java) | 111 | 2025-01-13 | 🔴 archivado |
| [amadeus4dev/developer-guides](https://github.com/amadeus4dev/developer-guides) | 76 | 2026-07-17 | 🔴 archivado |
| [amadeus4dev/amadeus-open-api-specification](https://github.com/amadeus4dev/amadeus-open-api-specification) | 43 | 2024-09-30 | 🔴 archivado |

**Control, para que no sea artefacto:** `org:duffelhq` → **6 archivados de 11**, con
[`duffel-api-javascript`](https://github.com/duffelhq/duffel-api-javascript) (MIT) **vivo y con push de
hoy**. **La medición distingue.** 🔑 **Un SDK archivado no deja de funcionar al archivarse: deja de
recibir el cambio de la API que envuelve.** Para el mayor GDS del mundo, eso cambia una cifra de esfuerzo.

### 🔴 Migraciones con sucesor VERIFICADO, que ya estaban en esta KB sin estar en la fila

| Archivado y recomendado | ★ | Sucesor vivo | ★ | Licencia | Último push | ¿Ya citado aquí? |
|---|---|---|---|---|---|---|
| [apache/incubator-kie-optaplanner](https://github.com/apache/incubator-kie-optaplanner) | 3509 | [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | 1915 | Apache-2.0 | 2026-12-28 | **sí, 5 ficheros** |
| [google/transitfeed](https://github.com/google/transitfeed) | 684 | [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | 440 | Apache-2.0 | 2026-12-29 | **sí, 9 ficheros** |
| [duffelhq/duffel-api-python](https://github.com/duffelhq/duffel-api-python) | 20 | [duffelhq/duffel-api-javascript](https://github.com/duffelhq/duffel-api-javascript) | 61 | MIT | 2026-12-31 | — |

🔑 **La prosa de esta KB conoce al sucesor y la tabla sigue recomendando al difunto.** Es el error que la
160 encontró *«a trece menciones de distancia»* con `ofbiz`, ahora medido en todo el catálogo.
⚠️ **[osmdroid/osmdroid](https://github.com/osmdroid/osmdroid) (3.081★) está archivado y NO se le
localizó sucesor** — hueco `161-G1`, y está en dos entregables.

### Obsolescencia del catálogo, medida por primera vez entera

**525 de 1.940 (27,1 %) llevan más de 12 meses sin push**; **382 (19,7 %) más de 24**; **máximo 191
meses** ([efphe/ZaK](https://github.com/efphe/ZaK), último push 2011-01-06). Según la API: **732 MIT, 283
Apache-2.0, 21 BSD-3-Clause, 16 ISC** frente a **74 GPL-3.0, 61 AGPL-3.0, 19 GPL-2.0, 21 EUPL-1.2** — y
🔴 **619 de 1.940 (31,9 %) sin aserción utilizable** (`null` 458 + `NOASSERTION` 161). **El campo
`license` de la API es una aserción de tercero y no es la concesión.**

### Los 24 renombrados, listados para la 162

`HTTP 422` en consulta individual **+ vivo en `ls-remote` = renombrado**. Lista completa commiteada en
`compose/code/p161-censo/invisibles161.tsv`: `All-Hands-AI/OpenHands` ✅→`OpenHands/OpenHands`,
`facebook/prophet` ✅→`meta/prophet`, `yealexchen/flyai` (**153 ficheros, sin resolver**), `google/transit`
(39), `telivity-otaip/haip` (23), `webkul/hotelcommerce` (18), `ApertureLabsLtd/RFIDler`, `IBM/cap`,
`nabeelio/phpvms`, `eurocontrol/pybada`, `jakehadar/gbfs-client`, `craveup-oss/opensource-loyalty`,
`danatoku/travelcrm-suite`, `travelswitch/farelens`, `fedeclavero/smn-apis`, `szilrdmate/voyagio`,
`majidkabir/Carbonara`, `aleccaputo/ski-lift`, `amadeus4dev/amadeus-ruby`, `caiofelipe04/Roteiro-de-Viagem`,
`anthonyrodrigues443/checkout-auditor`, `maicen/bim-guard`, `osama-ata/Awesome-AECO`,
`windmar-nav/windmar-demo`.


## 2026-12-31 — pasada 160: 🥇🥇🥇 **La única base permisiva que esta KB recomienda está ARCHIVADA desde 2020, y bastaba leer un campo que nunca se había leído**

> **Serie de ruido #100.** Infraestructura y plataforma. Sobre sellado en `58d55ce` antes de la primera
> `WebSearch`. Auditoría por `search/repositories` agrupando varios `repo:` en una consulta.

`verticals/solutions.md` cierra diciendo, de su propia voz, que *«la vía practicable sigue siendo OFBiz
como base permisiva general»* y que *«el único permisivo real del estrato sigue siendo `apache/ofbiz`»*.
**Leído hoy:**

| Repo | `archived` | Licencia | ★ | Último push | Descripción, literal |
|---|---|---|---|---|---|
| [`apache/ofbiz`](https://github.com/apache/ofbiz) | 🔴 **`true`** | Apache-2.0 | 805 | **2020-04-27** | *"Main development has moved to the ofbiz-frameworks repository."* |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | `false` | Apache-2.0 | **1.194** | **2026-12-31** | el ERP vivo |
| [`apache/ofbiz-plugins`](https://github.com/apache/ofbiz-plugins) | `false` | Apache-2.0 | 199 | 2026-12-29 | los componentes |

🔑 **El repositorio que esta KB nombra como su única base permisiva lleva 80 meses sin un push y el propio
repositorio lo dice en su descripción.** La rama `trunk` que la 158 resolvió con `--symref` **era la pista
y se leyó como una peculiaridad de Apache**, no como lo que es: la rama de un espejo congelado.

⇒ **`Patrón 388`: `archived` es un QUINTO CANAL DE DECLARACIÓN** —tras el fichero de concesión, la
insignia del README, el campo `license` de la API y el `LICENSE` por rama— **y es el más barato de todos.**
Barrido sobre **55 slugs** de las tablas vivas: **disparó exactamente UNA vez**, y fue en la fila más
cargada de consecuencia del catálogo. **Un canal que acierta 1 de 55 y acierta en ÉSA no es ruido: es un
detector.**

⚠️ **Matiz que la medición obliga a dar:** `apache/ofbiz-framework` **ya aparece 13 veces** en
`repos/foundations.md` y `verticals/solutions.md`. **La KB conocía el repo vivo y seguía recomendando el
espejo en su párrafo de cierre** — no es ignorancia del dato, es una conclusión que nadie volvió a tocar.

### Y las dos constantes de Apache-2.0, por fin identificadas

`c71d239df917` / **11.357 B** es el `LICENSE` de **`apache/.github`** (200, `sha256` exacto) y lo embarcan
**43** repositorios de este catálogo. `cfc7749b96f6` / **11.358 B** es
**`apache.org/licenses/LICENSE-2.0.txt`**, lo embarcan **16**, y **difiere del anterior en UN BYTE**.
`elastic/elasticsearch` trae una **tercera talla, 11.355 B**. ⇒ **El tamaño en bytes NO identifica
Apache-2.0: hay al menos cuatro tallas canónicas en circulación (11.355 / 11.357 / 11.358 / 13.575).**

---
## 2026-12-31 — pasada 159: 🥇🥇🥇 **Cuatro repos de infraestructura compartían una huella de licencia, y era el síntoma: releídos hoy dan cuatro hashes distintos y ninguno es el publicado**

> **Serie de ruido #99.** Repos de infraestructura medidos el **2026-12-31**: rama resuelta con
> `ls-remote --symref`, cuerpo por `raw` (200), tamaño y `sha256` propios. Sobre en `0afa6b6`, antes de
> la primera `WebSearch`. **Controles positivo y negativo en la misma corrida.**

El estrato fundacional de `travel` —GTFS, validación de feed, NeTEx— publicaba su licencia con la huella
**`11.041 B / 6fd8d5f09ee1`** repetida en **23 celdas** y **cuatro repositorios**. Releídos de los bytes:

| Repo | Rama | Bytes HOY | sha256 (12) | Publicado | ★ (hoy) |
|---|---|---|---|---|---|
| [`MobilityData/gtfs`](https://github.com/MobilityData/gtfs) | `master` | **11.328** | `9ebd66b7d7dd` | 11.041 🔴 | 1.120 |
| [`MobilityData/gtfs-validator`](https://github.com/MobilityData/gtfs-validator) | `master` | **11.327** | `4ca8bf86d222` | 11.041 🔴 | 440 |
| [`dbinfrago/openstation-docs`](https://github.com/dbinfrago/openstation-docs) | `main` | **11.344** | `21a84bedec7f` | 11.041 🔴 | 40 |
| [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) | `main` | **11.357** | `c71d239df917` | 11.041 🔴 | 50 |

**Los cuatro son Apache-2.0 de verdad.** Lo que no existe es la huella que los unía. **Y la unión era el
síntoma**: cuatro ficheros Apache-2.0 independientes **no** coinciden al byte — difieren por sangría del
título (**30 B**), salto de línea final (**1 B exacto** entre los dos `MobilityData`) y relleno del
apéndice (`Copyright 2024 DB InfraGO AG` en lugar del hueco `[yyyy] [name of copyright owner]`).
⇒ `Patrón 384`.

### Lo que cambió aunque los slugs no

**Tres de los cuatro recuentos de estrellas subieron en 1** (439→**440**, 1.119→**1.120**, 39→**40**) y
`otaip` y `gtfs-validator` tienen `pushed_at` de **2026-12-29**. 🔑 **La ficha envejece aunque el
catálogo no descubra nada nuevo: dos pasadas con el canal de búsqueda a cero no significan dos pasadas
sin trabajo de verificación.**

### 🔧 Controles, y el límite de uno de ellos

Positivo: `apache/ofbiz` → **239 refs** (vivo). Negativo: un slug inventado →
⚠️ **`git ls-remote` PIDE CREDENCIALES ante un repo inexistente**, así que **no distingue «no existe» de
«privado»** — familia de `95-D4` y `158-D4`, y se declara en vez de contarse como control que pasa.
**`gh api search/repositories` sí discrimina: devuelve 422 con `resources do not exist or you do not have
permission`** — mismo límite, dicho por la API. **El campo `license.spdx_id` acertó 4 de 4 esta vez**, y
aun así las celdas llevan los bytes propios.

🔴 **`repos/trending.md:3922` publica la huella refutada y NO se corrige**: está en una sección archivada
de un fichero **APPEND-ONLY**. Se nombra con número de línea. ⇒ `Patrón 386`.


## 2026-12-31 — pasada 158: 🥇🥇🥇 **El detector de AGPL de esta pasada marcó AGPL a TODO GPL-3.0, porque la §13 del propio GPL-3.0 se llama «Use with the GNU Affero General Public License»**

> **Ruido #249.** Repos de infraestructura medidos el **2026-12-31**. **Cero red** en el censo de
> cuerpos: 628 cuerpos locales ≥ 200 B. **Control positivo dentro de la corrida.** Sobre en `0c31527`.

### 🔴 El defecto, que es de familia y es caro

Un detector de familia que busca la cadena `GNU AFFERO GENERAL PUBLIC` **en cualquier parte del
cuerpo** clasifica como **AGPL-3.0** a **todos** los cuerpos **GPL-3.0**. Causa medida, no supuesta:

```
$ grep -c -i "GNU Affero General Public License" <cuerpo GPL-3.0 canónico>
3
$ grep -i -m1 -A2 "Affero" <cuerpo GPL-3.0 canónico>
  13. Use with the GNU Affero General Public License.
```

**El texto canónico del GPL-3.0 nombra al AGPL tres veces, y una de ellas es un TÍTULO DE SECCIÓN.**

⚠️ **Y la dirección del error es RESTRICTIVA, que aquí es la que cuesta dinero al revés:** llamar
`AGPL-3.0` a un `GPL-3.0` **inventa la cláusula de uso en red**. A un cliente que va a ofrecer el
software como servicio se le diría *«tienes que publicar tu fuente»* **cuando el GPL-3.0 no lo
obliga**. 🔴 **Es una recomendación de no-usar emitida sobre un repositorio usable.**

**A quién le pasó en esta corrida, con los bytes delante:**

| Cuerpo | Mi etiqueta 🔴 | Familia **real** | Bytes | Prueba |
|---|---|---|---|---|
| `GIScience/openrouteservice` `LICENSE@main` | `AGPL-3.0` | **GPL-3.0** | **35.150 B** | canónico GPL-3.0 = **35.149 B** ⇒ +1 B |
| `odoo/odoo` `LICENSE@20.0` | `AGPL-3.0` | **LGPL-3.0** | **43.529 B** | el cuerpo dice *«Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»* |
| `spdx/license-list-data` `text/LGPL-3.0-only.txt` | `AGPL-3.0` | **LGPL-3.0** | 42.098 B | el nombre del fichero **lo dice** |
| `EyeVisionsNL/AIS-catcher-VTS-rijnmond-blok-layer` `LICENSE@main` | `AGPL-3.0` | **GPL-3.0** | 35.188 B | +39 B sobre el canónico GPL-3.0 |

✅ **Lo que esta KB ya tenía BIEN y el detector roto habría «corregido» a peor:** `openrouteservice`
está publicado en `repos/foundations.md:742` como **LGPL-3.0** (resuelto con `LICENSE` + `LICENSE.LESSER`),
y `odoo/odoo` en `repos/foundations.md:3202` como **LGPL-3.0** *«leído del `LICENSE` (43.529 B)»*.
🔑 **Las celdas publicadas resistieron a un instrumento nuevo y roto. Esa es la prueba de que leer los
bytes y escribir el tamaño en la celda sirve: un año después, otra pasada puede refutar su propio
instrumento contra la celda vieja.** ⇒ `Patrón 382`.

### El canal de exceso de tamaño, generalizado a todo el corpus (nominación 4, **no sellada**)

Corrido sobre **628 cuerpos ≥ 200 B** (13 por debajo del suelo, **no medidos**: ahí el canal mide
formato, no alcance). **Control positivo: 29 cuerpos en el canónico EXACTO de Apache-2.0 (11.357 B).**
**33 cuerpos con exceso > 200 B.**

🔴 **Resultado honesto: 0 acotaciones NUEVAS.** La nominación pedía **≥ 2 no conocidas** y los cabezas
de lista estaban **todos ya publicados correctamente** por esta KB:

| Cuerpo | Exceso | Qué es el exceso | ¿Nuevo? |
|---|---|---|---|
| `odoo/odoo@20.0` | +9.006 B sobre AGPL (**mal denominador**) | preámbulo LGPL + **texto íntegro del GPL** + aviso de componentes empaquetados | ❌ ya en `foundations.md:3202` |
| `interline-io/transitland-lib` | +911 B | 🔑 **preámbulo de DOBLE LICENCIA**: *«open-source for use by all under the GPLv3 / also available under a flexible commercial license from Interline»* | ❌ ya en `foundations.md:432` |
| `ZUGFeRD/mustangproject` | +6.739 B | Apache-2.0 + apéndice | ❌ fuera del vertical |
| `ryersondmp/sa11y` | +3.152 B | GPL-2.0 + apéndice | ❌ ya en `agents/top.md` |
| `apache/ofbiz` | **+2.402 B** | apéndice de componentes **EPL-1.0 y MIT** | ✅ **escrito en la celda ESTA pasada** (`158-P1`) |

🔑 **El canal no está roto: está SATURADO, que es distinto.** Cinco pasadas de leer bytes dejaron el
catálogo en un estado donde el exceso ya está explicado en la celda. **No re-nominar «generalizar el
canal»: nominar el suelo, que es donde no se ha mirado.**

### Lo que `odoo/odoo` concede de verdad, por si una propuesta lo necesita hoy

**LGPLv3** sobre el core (*«Since the LGPL is a set of additional permissions on top of the GPL, the
text of the GPL is included at the bottom as well»*) **+ un aviso que importa**: *«Some external
libraries and contributions bundled with Odoo may be published under other GPL-compatible licenses.»*
⚠️ **Eso es un ANEXO de licencias en la propuesta, igual que `apache/ofbiz`.** Y **Odoo Enterprise no
es esto**: el `LICENSE` del repositorio cubre el core comunitario.

## 2026-12-31 — pasada 157: 🥇🥇🥇 **El arreglo de la ceguera de formato ERA TAMBIÉN CIEGO: hay una TERCERA grafía, `` `dueño/repo` `` desnudo, y la fila que la 156 mandó borrar está escrita en ella**

> **Ruido #97.** Repos de infraestructura verificados el **2026-12-31**. Censo **enumerado de los
> ficheros**, con el **control positivo conocido** dentro de la corrida. **Cero red** en `157-P2` y
> `157-P5`. Sobre sellado en `1b877ab`.

- 🥇🥇🥇 **La 156 arregló `https://github.com/‹o›/‹r›` vs `` `github.com/‹o›/‹r›` `` y declaró cerrada la
  clase. Falta una tercera: el slug DESNUDO entre comillas invertidas, sin `github.com` delante.** Y la
  fila `repos/foundations.md:11297` —**la que la nominación 1 mandaba borrar por ser la que el censo
  leía como dato**— **está escrita exactamente así**: `` `Maluuba/frames` ``,
  `` `howl-anderson/ATIS_dataset` ``. 🔑 **El censo arreglado seguía sin ver la fila que existe para
  arreglar, y mi primera versión devolvió `0 filas` con cara de buena noticia.**
- 🥇🥇🥇 **El cero lo delató el CONTROL POSITIVO, no una relectura.** `censo157.py` v1 imprimió
  *«FILAS QUE AFIRMAN UNA AUSENCIA QUE EL PROPIO CORPUS DESMIENTE: 0»*. Como el caso conocido **tenía
  que salir y no salió**, el 0 era del instrumento. ⇒ `Patrón 377`. **Dos veces en esta misma pasada:
  la sonda de `157-P4` devolvió 0 filas porque `git ls-remote` y `curl` se comían el `stdin` del
  `while read` y el bucle no procesó NADA** (`157-D2`). **Un cero sin un positivo al lado no es una
  medición.**
- 🥇🥇 **Y la tercera grafía NO se puede admitir por forma.** De **3.139** formas `` `o/r` `` distintas en
  los ocho entregables, **sólo 1.677 (53,4 %) son repositorios**; las otras **1.462 (46,6 %)** son rutas
  y paquetes (`packages/*/data/`, `plugins/birt/…`, `main/LICENSE`). **Admitir por forma habría metido
  1.462 entidades falsas** — es `89-D7` de `retail`, `154-D3` y la plantilla `‹owner›/‹repo›` que la 155 ya
  cosechó. **La regla que sí funciona: resolver la grafía desnuda contra una AUTORIDAD de slugs vistos
  CON prefijo `github.com/` (2.084).** ⇒ `Patrón 378`.
- 🥇🥇 **La misma afirmación falsa estaba en un SEGUNDO entregable que la nominación no nombraba.**
  `repos/trending.md:51` repetía *«18 no aparecen en NINGUNO de los 8 entregables»*. **Corregidas las
  dos; re-medido después: 0 filas genuinas.** 🔑 **La nominación citaba un solo fichero y la 156 habría
  dado la clase por cerrada arreglando la mitad.**
- 🔴 **`157-P2` REFUTADA a 2 de ≥ 3, y la cota estaba mal contada por mí.** Conté **filas**; la unidad
  real es **afirmaciones**: era **UNA** afirmación de la 155 publicada en **DOS** ficheros. **La cota
  habría acertado con una unidad y falla con otra, y la que elegí al sellar es la que falla.**
- 🥇🥇 **Canal nuevo y barato: el EXCESO DE TAMAÑO sobre el texto canónico de la familia.**
  `delta157.py`, cero red, sobre **468 cuerpos ya descargados**. Encuentra las concesiones ACOTADAS sin
  buscar frases: si el título nombra una familia de tamaño FIJO y el fichero mide más, **algo se le
  añadió**. Halla `apache/ofbiz` (**+2.402 B**: licencias de terceros empaquetadas),
  `LetsFG/LetsFG` (**+1.103 B**: addendum comercial), `green-claims-it` (**+1.012 B**: doble licencia) y
  `arielff3/br-health-kit` (**+526 B**: el dato excluido). ⇒ `Patrón 376`. ⚠️ **Con suelo y con lectura
  del delta: por debajo de ~200 B el exceso es el apéndice de Apache, no alcance** (`openlr` +608,
  `freeboard-sk` +205, `ofbiz-framework` +549 son todos formato).
- 🔴 **Mi detector de frases, en cambio, arrancó con 3 patrones de 16 que disparan DENTRO del texto
  verbatim** (`excluding` ×3 en Apache, `applies only to` ×1 en Apache, `limited to the` ×1 en MIT):
  **97 de 468 falsos.** Un cuarto (`does not apply`) **sólo apareció al ampliar los controles negativos
  de DOS familias a SEIS**, y **CC y ODbL sólo al leer los aciertos**. ⇒ `Patrón 379`. 🔑 **El defecto
  no era la lista de patrones: era el juego de controles.**

## 2026-12-31 — pasada 156: 🥇🥇🥇 **Cinco pasadas buscaron fuera 18 repositorios que estaban dentro. `https://github.com/‹dueño›/‹repo›` y `` `github.com/‹dueño›/‹repo›` `` son el mismo repositorio y el censo sólo contaba el primero — 46 slugs del catálogo son invisibles por eso**

> **Ruido #96.** Repos de infraestructura verificados el **2026-12-31**. Censo **enumerado de los
> ficheros**, `md5` comprobado contra el de la 155 antes de llamarlo re-censado. **Cero red** en
> `156-P1`. Sobre sellado en `4d1eb5c`.

- 🥇🥇🥇 **18 de 18 «fantasmas» publicados, 0 realmente ausentes.** Tres bloques de líneas, y los tres
  son estratos de **datos**: la pasada **58** (`4952–4956`) y las **103/104** (`7514–7558`).
  **El instrumento se escribió después y codificó la convención nueva como la única que existe.**
- 🥇🥇 **El campo `license` de la API, sexta medición: 3 desacuerdos reales de 30 = 10,0 %** — y el dato
  que importa es otro: **mi propio clasificador acusó a la API 5 veces y 2 ERAN FALSAS.**
  `IfcOpenShell` **es** LGPL-3.0 (ship `COPYING` GPL **y** `COPYING.LESSER`: mi sonda paró en el primer
  200) y `pt2matsim` **es** GPL-2.0 (el texto GPL-2 contiene la palabra *«Lesser»* y mi prueba casó la
  **MENCIÓN** en vez del **TÍTULO**). 🔑 **Sin corregirme, la tasa era 16,7 % y la cota habría sido
  ACIERTO: el acierto se habría pagado con mis propios defectos.**
- 🔴 **`Patrón 367` NO generaliza: 0 disparos en 30 cuerpos nuevos**, con el control positivo vivo
  (`nvda` → `GPL-2`) y **23 cuerpos GPL verbatim devolviendo `None`**. Cobertura: **1 en 445.**
- ⬜ **Las 18 ausencias NO son el caso de `retail`.** 12 de 18 son **software real que no concede nada**
  (`LICENSE` y `LICENSE.md` = 404 con control positivo a 200 en el mismo canal); sólo 6 son objetos a
  los que no corresponde licencia de software. **La hipótesis de pertenencia importada de `retail`
  queda REFUTADA en `travel`.**


## 2026-12-31 — pasada 155: 🥇🥇🥇 **El fichero de población que la 154 publicó como «re-censado y reproducible» es el de la 153 con el MISMO `md5`, y contiene 18 slugs que ningún entregable de esta KB publica — más la plantilla `‹owner›/‹repo›` que su propio aviso prohibía**

> **Ruido #95.** Repos de infraestructura verificados el **2026-12-31**. Censo re-enumerado **sobre los
> ficheros**, no heredado. **Cero red** en el censo y en el lector v4.2.

🥇 **`155-D1`.** La 154 escribió: *«Población fundacional re-censada esta pasada: 1.084 slugs — la misma
cifra que la 153, **así que es reproducible y no heredada**»*. Un `md5sum` lo desmonta:
`3ee3bdddd5c5f3a317719e780429122d` para **los dos** ficheros. **No hubo re-censo: hubo copia.**
🔑 **Coincidir consigo mismo es la definición de heredado, no una prueba de reproducibilidad** —
es la herencia disfrazada de verificación. ⇒ `Patrón 368`.

🥇🥇 **`155-D2`.** Re-enumerado `repos/foundations.md` con el regex de siempre: **1.062**, no 1.084.
De los 21 de diferencia, 🔴 **la 155 afirmó que «18 no aparecen en NINGUNO de los 8 entregables» y la afirmación era FALSA** — corregido por la **pasada 157**, que la encontró aquí además de en `repos/foundations.md:11297`, el único sitio que la nominación 1 nombraba. Los 18 (`Maluuba/frames`,
`howl-anderson/ATIS_dataset`, `kiwix/kiwix-tools`, `pirate/wikipedia-mirror`…), 2 viven en otro fichero,
y **1 es la plantilla `‹owner›/‹repo›`**, cosechada de un bloque de código de `compose/patterns.md:17118`.
🔴 **`154-D3` escribió el aviso — «`owner/repo` NO es un slug» — y el dato no se limpió.**
⇒ `Patrón 369`. **Censo honesto de ese fichero hoy, plegado por caja: `1.059`.**

### `155-P2` — **ACIERTO**: el lector v4.2 lee la cabecera autoritativa y **no resucita ni uno de los 50 falsos que la 153 mató**

`Patrón 355` —la ventana que la 153 introdujo para matar 50 falsos `-or-later`— **cegaba al lector ante
la cabecera donde la versión SÍ está**. En `nvaccess/nvda` (53.407 B) el proyecto declara en el offset
**71**: *«NVDA is available under the GNU General Public License **version 2 or later**»*, y en el **155**
añade *«This file contains the **authoritative** licensing information… the terms outlined in this
document **take precedence**»*. El apéndice *«How to Apply These Terms»* dice *«any later version»* en el
**48.857**.

**v4.2 exige las TRES condiciones a la vez**: (1) cabecera de **≤ 2.000 B**, (2) **autoridad declarada
EN PALABRAS**, (3) familia + versión + «or later» **en la misma frase**. **La condición (2) es el
guardia**: un texto GPL verbatim no contiene esa frase.

| Medida, sobre **415 cuerpos en disco** | Resultado |
|---|---|
| Cuerpos de familia GPL/LGPL/AGPL (universo del falsador) | **76** |
| Cuerpos donde la regla nueva **dispara** | **1** |
| Cuerpos que **cambian de veredicto** | **1** — `nvaccess/nvda`: `GPL-2.0` → **`GPL-2.0-or-later`** |
| Ya eran `-or-later` con v4.1 / **pierden el `-or-later`** | 4 / **0 (cero regresiones)** |
| Cuerpos con frase de AUTORIDAD en los primeros 2.000 B | **1 de 415** |
| Control POSITIVO (`nvda`) / NEGATIVO (`TLeconte/acarsserv`, GPL-2.0 verbatim) | **dispara** / **NO dispara** |

🔑 **Y la reserva, escrita al lado del acierto: el guardia es tan estrecho que dispara 1 vez en 415.**
Arregla el caso conocido y **demuestra** que no rompe nada, pero **no hay ni una sola prueba de que
generalice**. ⇒ `Patrón 367`. **Es un acierto con cobertura 1, y así se publica.**

### `155-P6` — **REFUTADA**, y el control vale más que el veredicto

`154-D5` decía que el árbitro de existencia es sensible a la CAJA. Re-corrido sobre los **9 slugs que
este catálogo publica como MUERTOS** × 4 cajas de README × 2 ramas: **ninguno revive.** Los 9 están
muertos de verdad.

🥇 **Pero el control POSITIVO reprodujo `154-D5` exactamente, hoy y con este código:**
**`nvaccess/nvda` sirve `readme.md` con 200 (2.871 B) y `README.md` con 404, en el mismo commit.**
`odoo/odoo` da 200 en `README.md`; el negativo inventado da 404 en las 8 sondas.
🔑 **El mecanismo es REAL y su radio en este catálogo es CERO.** Tener razón sobre la causa y
equivocarse sobre su alcance son dos resultados distintos, y sólo medirlos los separa.

## 2026-12-31 — pasada 154: 🥇🥇🥇 **La deduplicación por `sha256` del cuerpo encontró CERO duplicados en 413 cuerpos; un `tolower` de una línea encontró CINCO. El duplicado de este catálogo nunca estuvo en el contenido: estaba en la CAJA DEL DUEÑO**

> **Ruido #94.** Repos de infraestructura verificados el **2026-12-31**. Población fundacional
> re-censada: **1.084 slugs** — **misma cifra que la 153**, reproducible y no heredada. Cuerpos en
> disco: **413**. **`154-P4` y `154-P5` corrieron con CERO RED.**

### El canal caro perdió 5 a 0 contra el barato

| Canal | Coste | Encontró |
|---|---|---|
| `sha256` del cuerpo × 413 cuerpos | requiere los cuerpos en disco | **289 hashes**, **23 grupos multi-slug** → **20 son texto estándar verbatim** (99 slugs; el mayor agrupa **27**) y **3 con nombre propio** ⇒ **0 duplicados reales** |
| `tolower` sobre la lista de slugs | **una línea, cero red** | **5 repositorios publicados bajo DOS grafías de dueño** |

**Las 5 parejas, todas en filas de tabla reales:** `LetsFG/LetsFG`·`letsfg/LetsFG` ·
`Qloapps/QloApps`·`qloapps/QloApps` · `OpenTripPlanner/OpenTripPlanner`·`opentripplanner/OpenTripPlanner` ·
`VirajMishra1/wander-agent`·`virajmishra1/wander-agent` ·
`OpenTravel/OpenTravel-Specifications`·`OpenTravel/opentravel-specifications`.
**4 de las 5 están dentro de los 1.084 ⇒ la población real de `repos/foundations.md` es 1.080.**
⇒ `Patrón 365`. **`154-P5` REFUTADA.**

🔴 **Y los 3 grupos «con nombre propio» eran 2 falsos positivos MÍOS más un no-duplicado:**
`Copyright (c) 2026 contributors` es un **MARCADOR DE POSICIÓN**, no un nombre propio; **The Unlicense**
faltaba en mi lista de textos estándar; y `contentauth/c2pa-cpp` (20★) con `contentauth/c2patool`
(191★) son **dos repositorios reales y distintos de Adobe** que comparten el `LICENSE-MIT` de la casa.

### El porte de v4.1 a la flota: **16 de 413 cuerpos, 12 repos, 0 regresiones** — y 7 cambian la obligación

Los 12 verificados en bytes, los 12 correcciones. El grupo mayor: **7 pasos de `CC-BY` a `CC0`**, los 7
con **`CC0 1.0` literal** en el cuerpo — `vradarserver/standing-data`, `itsleeds/openraildata`,
`mak4lab/aphis-pet-travel-data`, `Traewelling/transitous-wikidata-operator-matching`,
`ddoeppner/awesome-one-record`, `uscensusbureau/us-census-bureau-data-api-mcp`.
**`CC0` es dominio público; `CC-BY` obliga a atribuir en el producto.** Esta KB publicaba **la
obligación más cara** sobre el plano donde `travel` **no es AI sino dato**. Además
`backmarket-oss/dac7` pasa de `SIN_FAMILIA` a **Apache-2.0 (código) + Etalab-2.0 (datos)**.

### Las 19 ausencias `SIN_SPDX` aguantan — y el control positivo iba en la misma corrida

Barridas las **19** con **18 grafías × rama + badge README + `LICENSES/`**: **19 de 19 ausentes**, 0 con
`LICENSES/`, 2 con README 404. **La regla de dos canales no tiene falsos negativos aquí.**
🔴 **«19 de 19 ausentes» es la forma exacta que tendría un instrumento roto**, así que el positivo corrió
**con el mismo código**: `odoo/odoo@20.0/LICENSE` **43.529 B**, `osrm-backend@master/LICENSE.TXT`
**1.297 B**, `valhalla@master/LICENSE.md` **44 B**. Negativo `pydevcasts/travelai`: **404 en las 18 y
404 en README en las dos ramas**. **Sin el positivo al lado el resultado no vale nada** (`89-D2`).

⚠️ **Celda de esta KB que no cuadra con sus bytes:** `valhalla/valhalla` se publica como *«puntero de
**45 bytes** a `COPYING`»*; **mide 44 B**. La familia no cambia; **la cifra ofrecida como evidencia sí
está mal, y una cifra de bytes sólo sirve si se reproduce.**

## 2026-12-31 — pasada 153: 🥇🥇🥇 **El texto verbatim de una GPL dice «or any later version» en su propio apéndice: un detector sobre el fichero entero acierta 4 y falla 50 de 54, y la ventana que lo arregla es la misma que resolvía la versión desde la concesión equivocada**

> **Ruido #93.** Repos de infraestructura verificados el **2026-12-31**. Muestra **ALEATORIA de 150**
> sobre los **1.084** slugs de `repos/foundations.md` (la 152 decía 1.073: **la cifra heredada de una
> nominación es un dato viejo**), semilla **153 sellada** antes de la primera sonda.

- 🥇🥇🥇 **`153-P4` ACIERTO, y es la única cota de red CERO de la pasada.** El `LICENSE` de
  `OpenTripPlanner/OpenTripPlanner` (**2.195 B**) tiene **tres** concesiones: la propia (LGPL *«either
  version 3 … or any later version»*), una obra **Apache-2.0** incorporada y una obra **LGPL-2.1** de
  Eric Grosso con `version 2.1` en el **offset 1.869**. La ventana de v4 (`pos-200 : pos+2000`) **era
  el fichero entero** y el orden de comprobación ponía `2.1` primero ⇒ devolvía **`LGPL-2.1`**.
  v4.1 corta la ventana en la **frontera de la 2ª concesión** y elige por **proximidad**:
  **`LGPL-3.0-or-later`**, con **4 cambios en 274 cuerpos y los 4 verificados como correcciones —
  0 regresiones**. ⇒ `Patrón 354`.
- 🥇🥇🥇 **Y el mismo arreglo destapa una trampa mayor:** de los **56** cuerpos de familia GPL/LGPL/AGPL
  cacheados, un detector de `-or-later` sobre el **fichero entero** diría que sí en **54**; v4.1 dice
  que sí en **4**. **50 falsos positivos (92,6 %)**, todos con tamaños **35.147 / 34.523 / 18.092 B** —
  **textos verbatim**, cuya cláusula 14 y cuyo apéndice *«How to Apply These Terms»* contienen la frase
  **como plantilla para terceros**. `odoo/odoo` la tiene **cinco veces** y **ninguna es una concesión de
  Odoo**. ⇒ `Patrón 355`. 🔑 **Presencia léxica no es acto de habla.**
- 🔴 **`default_branch` existe, se publica el número y no cambia nada.** De los 147 indexados:
  `main` **90**, `master` **47**, `develop` **6**, y una cada uno `android`, `v5-dev`, `dev` y
  **`trunk`** (`apache/ofbiz-framework`, herencia de Subversion) ⇒ **10 de 147 (6,8 %)**.
  **Cuerpos que viven SÓLO en la rama por defecto: 0.** Dos nominaciones 🥇🥇🥇 consecutivas se cierran
  con **«no hacía falta»**. El control lo dice mejor que la muestra: **`odoo/odoo` tiene rama por
  defecto `20.0`, y su `LICENSE` da 404 en `main` y 200 en `master`** — adivinar `main` sola falla,
  sondear las dos basta.
- 🔴 **`Project-OSRM/osrm-backend` sirve `LICENSE.TXT`, con la EXTENSIÓN en mayúscula**, 1.297 B,
  **BSD-2-Clause en los bytes** — y mi barrido de 17 grafías lo publicó como **ausencia**. La fila que
  esta KB ya tenía era **correcta**; la sonda era la equivocada. ⇒ `Patrón 357`.


## 2026-12-31 — pasada 152: 🥇🥇 **`raw` sigue UNOS renombrados y otros no — medidos los dos el mismo día, con lo que la «firma de dos canales» heredada de `retail` no distingue *movido* de *desaparecido*: hace falta un TERCER canal, buscar por NOMBRE**

> **Ruido #92.** Barrido sobre los **primeros 100 slugs** de `repos/foundations.md`, con los **3 casos
> conocidos dentro de la misma corrida** como control.

- **Resultado del barrido (100 de la población + 3 controles):** **95 `INDEXADO`**, **4 sirven pero no
  están indexados**, **1 no resuelve**. Los tres controles clasificaron bien:
  `pydevcasts/travelai` → `NO_ESTA` (**sostiene a la 151**), `ipeaGIT/flightsbr` → `MOVIDO`,
  `beans69584/around-nippon` → `NO_ESTA`.
- 🥇🥇 **DOS RENOMBRADOS MEDIDOS EL MISMO DÍA, Y `raw` SE COMPORTA AL REVÉS EN CADA UNO:**

| Slug publicado | `repo:` ×3 | `raw main` | `raw master` | Nombre real hoy | ★ | ¿`raw` sigue el renombrado? |
|---|---|---|---|---|---|---|
| `ipeaGIT/flightsbr` | `422` `422` `422` | **200** | **200** | [`ipea/flightsbr`](https://github.com/ipea/flightsbr) (cambió el **DUEÑO**) | 45 | ✅ **sí** |
| `Gribadan/RentTools` | `422` estable | 404 | 404 | [`Gribadan/RentTools.io`](https://github.com/Gribadan/RentTools.io) (cambió el **NOMBRE**) | 37 | ❌ **no** |

🔑 **`retail` publicó en su pasada 89 que *«`raw` sigue un renombrado; el índice de búsqueda no»* y esta KB
lo heredó como firma.** Medido aquí: **`raw` siguió el cambio de DUEÑO y no siguió el cambio de NOMBRE.**
**Una regla de dos canales con una excepción del 50 % no es una firma.** ⇒ `Patrón 352`.

- ✅ **El tercer canal SÍ resuelve, y es el que la 150 ya había descubierto para otra cosa:** buscar el
  **nombre** (`<nombre> in:name`) en vez del slug (`repo:<slug>`) **devuelve el slug nuevo** en los dos
  renombrados. **La 150 aprendió que las consultas devuelven NOMBRES y no slugs; el mismo canal, al
  revés, convierte un slug muerto en su nombre vivo.** ⇒ `Receta P152-2`.
- 🔴 **Y el canal `github.com` NO está disponible desde este entorno para arbitrar:** `curl` contra
  `https://github.com/<slug>` da **403 en los cuatro casos probados, incluido uno vivo y conocido**. Es
  el proxy, no los repositorios. **Se deja declarado: el renombrado no se puede confirmar por HTML aquí.**

### Los 4 que sirven pero no están indexados, nombrados

| Slug | `repo:` releído ×3 | `raw` | Lectura |
|---|---|---|---|
| [`HTenkanen/transx2gtfs`](https://github.com/HTenkanen/transx2gtfs) | ✅ **resuelve al releer** | `master` 200 | **FALSO `MOVIDO`**. Vivo, **MIT**, 13★, push 2026-08-27. Convierte **TransXChange → GTFS**: es fundacional de verdad para el plano británico |
| [`HemmaBo-se/hemmabo-mcp-server`](https://github.com/HemmaBo-se/hemmabo-mcp-server) | ✅ **resuelve al releer** | `main` 200 | **FALSO `MOVIDO`**. Vivo, **Apache-2.0**, 6★, push **hoy** |
| [`ApertureLabsLtd/RFIDler`](https://github.com/ApertureLabsLtd/RFIDler) | `422` ×3 | `master` 200 | Sirve. El canal de nombre apunta a `AdamLaurie/RFIDler` (492★), **otro dueño**: **no resuelto**, se deja abierto |
| [`IBM/cap`](https://github.com/IBM/cap) | `422` ×3 | `master` 200 | Sirve. El canal de nombre devuelve homónimos sin relación: **no resuelto** |

**Dos de cuatro eran ruido del propio instrumento. Se publican los cuatro, con el nombre, para que la
153 no vuelva a contarlos como hallazgos.**


## 2026-12-31 — pasada 151: 🥇🥇 **El papel de una celda es propiedad de su TABLA, no de su FILA — y por eso el censo llevaba tres pasadas contando las TABLAS DE AUDITORÍA de esta KB como si fueran sus datos**

> **Ruido #91.** Censo medido sobre el commit `be088bb`, el 2026-12-31. **Cero red.**

- 🥇🥇 **`151-P3` REFUTADA**: la nominación 3 de la 150 predijo que clasificar el papel de la celda
  llevaría los multi-familia **a 0**. Medido: **de 35 a 24** con un clasificador **por fila**, y
  **de 35 a 16** con uno **por tabla**. **No llega a 0, y lo que queda no es ruido.**
- 🔑 **El hallazgo está en la diferencia entre 24 y 16.** Los 8 que caen al pasar de fila a tabla
  viven en bloques como `agents/top.md:9836–9873`, que son **las tablas de auditoría que esta KB
  publica sobre sus propias celdas** (`| slug | celda A | celda B | lo que de verdad pasa |`,
  `| slug | familias en celda |`). **Esas celdas no AFIRMAN una licencia: ENUMERAN las que la KB
  tiene registradas en otro sitio.** Mirada sola, una fila así es **indistinguible** de un dato.
  **La cabecera es lo único que lo dice, y un clasificador por fila nunca la ve.** ⇒ `Patrón 340`.
- **Reparto de papeles medido** (commit `be088bb`, 2.122 filas con slug y celda de familia):
  **DATO 1.718 · CORRECCIÓN 215 · AUDITORÍA 107 · ACUSACIÓN 81 · ÁMBITO 1.**
  **El 19 % de las celdas de licencia de esta KB no son afirmaciones de licencia.**
- 🔴 **`151-D5`: el censo distinguía MAYÚSCULAS en el slug**, así que
  `OpenTripPlanner/OpenTripPlanner` y `opentripplanner/OpenTripPlanner` eran **dos cajones** —
  **partiendo UNA contradicción en dos y sub-contándola**. Los slugs de GitHub no distinguen caja.
  Corregido con `.lower()`; al unirse, ese slug pasa a tener **tres** familias registradas
  (`Apache-2.0` · `LGPL` · `LGPL-3.0`), no dos.
- **De los 16 supervivientes, el lector v4 adjudica 6 con cero red** (ver `repos/foundations.md`):
  **3 son celdas MAL PUBLICADAS** (`openrouteservice` es `GPL-3.0` y no `LGPL-3.0`; `gbfs` es
  `CC-BY-3.0` y no `4.0`; `aphis-pet-travel-data` es `CC-BY` y no `CC0`) y **3 son la misma
  familia a dos precisiones**. **Los otros 10 no tienen cuerpo cacheado** ⇒ `151-G1`.
- 🥇 **Y uno de los 16 puede tener razón DOS VECES.** `Kamra-PMS/kamra-pms` registra `AGPL-3.0` y
  `Apache-2.0`, y `verticals/solutions.md` de esta misma KB dice que **cambió de licencia en 48
  horas** en noviembre de 2026. 🔑 **Dos lecturas de fechas distintas de un repositorio que
  relicenció no son una contradicción: son dos hechos. Una celda sin FECHA DE LECTURA no puede
  distinguir «me equivoqué» de «cambió».** ⇒ `Patrón 341`.

---

## 2026-12-31 — pasada 150: 🥇🥇 **El mismo defecto de MODO DE COINCIDENCIA apareció en CINCO instrumentos distintos de UNA pasada — la pasada que se selló precisamente para arreglarlo**

> **Ruido #90.** Ausencias leídas el 2026-12-31 (`Receta P142-2`).

- 🥇🥇 **`150-P2` REFUTADA con 1** (bar 0), y **es el único hallazgo de la pasada que no se podía obtener
  sin el falsador**. Reescribir el lector para que clasifique **por frase de concesión** le quitó un canal
  que v2 sí tenía: **la ABREVIATURA.**
  [`openimis/openimis-fe_js`](https://github.com/openimis/openimis-fe_js) (`LICENSE.md`, 1.852 B) dice
  literalmente *«This program is free software: you can redistribute it and/or modify it under the terms
  of the **GNU AGPL v3** License»* — **la frase que concede está ahí, y el nombre de la familia está
  ABREVIADO.** v2 lo acertaba con `grep -qwF AGPL`; **v3 lo pierde y devuelve `SIN_FAMILIA`.**
  🔑 **El diseño correcto no es «frase en vez de nombre»: es «localizar la FRASE, y resolver la FAMILIA en
  el texto que la ACOMPAÑA, aceptando abreviaturas».** La 149 dio por probado el arreglo contrario y esta
  pasada lo refuta en la dirección opuesta.
- 🔴 **`150-D1` — el instrumento devolvió `NINGUNA` en 271 de 271 Y EL CONTROL POSITIVO PASÓ.** El
  cacheador nombró los ficheros con `tr '/' '__'`, que **traduce CARACTERES y no cadenas**: `SET2` se
  trunca a la longitud de `SET1`, así que `/` → **`_`** (uno solo). El lector buscaba `owner__repo` y en
  disco había `owner_repo`. **No abrió un solo fichero.** 🔑 **El control positivo pasó porque leía una
  ruta escrita A MANO (`ctrl/pos`) y no la ruta que resuelve la corrida real: un control que esquiva el
  código bajo prueba no es un control** (`89-D2` de `retail`, cuarta encarnación). **Guarda añadida: el
  lector cuenta e imprime cuántos cuerpos ABRIÓ de verdad y compara contra las filas con rama registrada.**
  🔴 **Y el daño que habría hecho es el peor posible: 271 repositorios publicados como «sin licencia».**
- 🔴 **`150-D2` — la frase de concesión viene PARTIDA POR SALTO DE LÍNEA y el detector no la encontraba.**
  Los ficheros BSD reales escriben *«…binary forms, with or without\nmodification, are permitted…»*. Mi
  regex exigía un espacio donde había un `\n`, el detector de concesión fallaba, **y entonces ganaba la
  cláusula de reserva**: `All rights reserved` ⇒ `SIN-CONCESION` para **tres BSD-3-Clause permisivas**
  ([`cdvcz/datex2`](https://github.com/cdvcz/datex2),
  [`python-metar/python-metar`](https://github.com/python-metar/python-metar),
  [`zoranbosnjak/asterix-specs`](https://github.com/zoranbosnjak/asterix-specs)). **El error INVERSO, el
  peligroso, y la regla 2 del sobre —*«reserva sólo si no hay concesión»*— funcionó: lo que falló fue el
  detector que la alimenta.** Arreglo: **normalizar el espacio en blanco ANTES de buscar.**
- 🔴 **`150-D4` — la versión se escribe en MINÚSCULA y abreviada, y un matcher literal la pierde.**
  `_gpl_version` buscaba `Version 3` con mayúscula. [`hsdn/metar-taf`](https://github.com/hsdn/metar-taf)
  y [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) dicen *«either **version** 3 of the
  License»*; [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) dice *«GNU Lesser
  General Public License **v3.0**»*. **Las tres declaran su versión con toda claridad y las tres volvieron
  sin versión** — que en un catálogo de licencias es una celda a medias. Arreglado: `re.I` + `v3.0`.
  🔴 **El arreglo se aplicó DESPUÉS de leer los veredictos y se comprueba que no mueve ninguno: cambia
  exactamente 3 celdas, las tres de sufijo de versión** (`diff` publicado en `compose/code/p150-concesion/`).
- 🔴 **`150-D5` — y el quinto, en el instrumento que auditaba a los otros.** El vocabulario de marcas de
  corrección de `auditoria150.py` no incluía las frases con que ESTA KB se autocorrige en castellano
  (*«mi lector dijo»*, *«mi detector dijo»*, *«se equivocó»*, *«no AGPL»*, *«dos licencias»*). **5 de 32
  slugs parecían contradicciones y eran correcciones.**
- 🔑 **El titular de la pasada: `D1`, `D2`, `D3`, `D4` y `D5` son EL MISMO defecto —un matcher literal
  contra un corpus variable— en CINCO instrumentos distintos, escritos todos en la pasada que se selló
  para arreglar ese defecto** (`Patrón 330`, `Patrón 332`). **No es mala suerte: es que la clase de
  defecto es la clase de trabajo.**
## 2026-12-31 — pasada 149: 🥇🥇 **Podar grafías de licencia fabricó 8 falsas ausencias sobre 30, y para 4 de ellas la respuesta correcta YA ESTABA PUBLICADA en esta KB — la KB es su propio control positivo y es gratis**

> **Ruido #89.** Ausencias leídas el 2026-12-31 (`Receta P142-2`).

- ✅ **`149-P5` ACIERTO**: 8 de 30 `NINGUNA` (**26,7 %**) sirven concesión en `COPYING`, `LICENCE` o
  `LICENSE-MIT`. **La poda de `148-D7` queda RETIRADA en la misma pasada que la selló.**
- 🔴 **`osm-search/Nominatim`** — el geocodificador que sostiene media capa de mapas del sector —
  **GPL-3.0 en `master/COPYING`, 34.674 B**, leído hoy. Una poda a la grafía americana lo publica como
  «sin licencia».
- 🔴 **`songyouwei/ABSA-PyTorch`: `master/`**`LICENCE`** (BRITÁNICA), 1.067 B, MIT.** Esta KB lo publicaba
  como **«NO HAY ARCHIVO»** en dos entregables. **Celda corregida esta pasada**, con la vieja citada.
- 🔑 **`Patrón 333`**: una poda se valida contra las celdas que la KB ya publicó, no contra las sondas que
  ahorra.
- ⬜ **Canal obligado**: regional **0 slugs** (`149-P6` ACIERTO, con control de novedad **fresco** — el de
  la 148 estaba contaminado, ver `149-D1`); global **0 repos nuevos en dominio** de 9 candidatos
  (`149-P7` REFUTADA, quinta pasada de doble cero).

## 2026-12-31 — pasada 148: 🥇🥇🥇 **Las OCHO consultas obligadas del prompt de ingesta salieron a cero en sus dos mitades — y las globales no fallaron por no devolver nada, sino porque TODO lo que devolvieron ya estaba publicado aquí desde la pasada 87**

> **Censo de ruido #88** (publicación canónica en `agents/trending.md`).

**`148-P5` ACIERTO en `0 de 4`.** Las cuatro consultas regionales (`AI travel {región} 2026 adoption
regulation players`, corridas en modo **extendido** a propósito, para que un cero no fuera culpa de un
instrumento barato) devolvieron **0 slugs de `github.com`**. Sigue siendo la misma saturación que esta
KB lleva publicando; **no se declara ordinal nuevo** mientras la nominación 8 de la 145 (unificar los dos
contadores) siga sin tocarse.

**`148-P6` REFUTADA en `0`, y la forma de la refutación es lo nuevo.** Las cuatro consultas globales
**sí** devolvieron candidatos verificables. **Ninguno es nuevo.** Verificado con `grep -rlF` sobre los
ocho entregables, **con control negativo** (`zzz-no-existe-jamas-9999/xyz` → **0 ficheros**, así que el
instrumento sabe decir «no está»):

| candidato devuelto por la consulta global | ★ reales | licencia **leída en bytes** | ficheros de esta KB que YA lo citan |
|---|---|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **1.323** | **MIT** (1.070 B) | **8 de 8** — publicado por la **87** con 1.320★ |
| [`1sdv/TripStar`](https://github.com/1sdv/TripStar) | **2.675** | **GPL-2.0** (18.092 B) | 3 |
| [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning) | **354** | **PolyForm Noncommercial 1.0.0** (4.626 B) | 6 |
| [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | **281** | **MIT** (1.073 B) | 7 — publicado por la **87** |
| [`VirajMishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) | **11** | **MIT** (1.069 B) | 7 — publicado por la **87** |

🔑 **Cuarta pasada consecutiva de doble cero, y la primera en la que el tramo global falla por
REDUNDANCIA y no por vacío.** La consecuencia es operativa y va dirigida al dueño del prompt: **las ocho
consultas obligadas ya no producen hallazgos en `travel`**. Lo único que produjo material nuevo esta
pasada fue **`gh api search/repositories` ordenado por `updated`** — el instrumento de la KB, no la
consulta del prompt. ⇒ `Patrón 328`.

### 🔴 Tres cosas que la prosa del buscador afirmó y la API desmintió

1. **`mater1996/travel-planning` «tiene unas 32k estrellas».** Tiene **354**. **Error de ~90×.** ⇒
   `Patrón 327`: **el recuento de estrellas en un resumen de búsqueda no es un dato**; está a una
   llamada de `search/repositories` de ser verificable y a ninguna de ser inventado.
2. **`pydevcasts/travelai`**, ofrecido por un agregador: `repo:` devuelve **HTTP 422**. **No existe o no
   es visible.** Una URL que no resuelve **no es un hallazgo**.
3. **`apache/ofbiz` como «el candidato Apache más claro».** Ese repositorio tiene el **último push el
   2020-04-27** y su propia descripción dice *«Main development has moved to the ofbiz-frameworks
   repository»*. El vivo es [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework)
   (**Apache-2.0** leída en bytes, **11.906 B**, **1.194★**, push del **2026-12-26**, rama por defecto
   **`trunk`** — no `main` ni `master`). **El buscador recomendó el cadáver y no el vivo.**

### 🔴 Un quinto desacuerdo de canal de existencia: `yealexchen/flyai`

Este repositorio está **publicado en esta KB** (la 142 lo midió con 15 celdas MIT y sin fichero de
concesión). Hoy:

| canal | resultado |
|---|---|
| `git ls-remote` | **200** — devuelve `214bfcc…` |
| `raw.githubusercontent.com/.../main/package.json` | **200** |
| `raw.../main/LICENSE` | **404** (la celda de la 142 **aguanta**, leída el 2026-12-31) |
| `gh api search/repositories -f q='repo:yealexchen/flyai'` | **HTTP 422** |
| `gh api search/repositories -f q='user:yealexchen'` | **HTTP 422** — **la CUENTA entera es inbuscable** |

🔑 **No es la firma de renombrado que `retail` midió** (ahí `raw` seguía al repo nuevo y el índice se
quedaba atrás). **Aquí lo inbuscable es el PROPIETARIO, no el repositorio**, y git y `raw` sirven
normalmente. **Un 422 de `search` no es evidencia de muerte**, y esta KB tiene ocho pasadas de celdas
construidas sobre ese canal.

---

## 2026-12-31 — pasada 147: 🥇🥇🥇 **El quinto canal de declaración de licencia no aparece ni una vez en 30 repositorios que esta KB da por «sin concesión» — y el cero lleva control positivo, que es lo único que lo distingue de un instrumento roto**

> **Censo de ruido #87** (publicación canónica en `agents/trending.md`).

**`147-P3` REFUTADA en `0 de 30`**, con **270 sondas**, 9 grafías selladas y **rama resuelta antes**
(30 de 30; **10 en `master`**). El mismo código, sobre `KDE/itinerary@master`, devuelve **`HIT` con 4
grafías**; una grafía inventada devuelve **`404`**. ⇒ **el cero es del mundo, no del instrumento**
(`Receta P147-2`).

**Lo que deja dicho:** `Patrón 316` (`LICENSES/` + `REUSE.toml` de REUSE) **es real y es irrelevante para
esta población**. Es práctica de proyecto grande y gobernado; la población de ausencia de `travel` son
repositorios pequeños que **no declaran nada en ninguna ruta**. **El barrido de raíz no perdía nada aquí.**

**`Patrón 320`, medido de paso y aprovechable por las doce industrias:** `gh api search/repositories`
**ya devuelve `default_branch`**. La 146 gastó una sonda de rama por repositorio; para cualquier población
enumerada por la API eso cuesta **cero sondas**. `ls-remote` sólo hace falta cuando la población sale de
los ficheros de la KB.

**`Patrón 321`:** `curl` contra `https://github.com/<slug>` devuelve **`403`** detrás de este proxy
(5 de 5 probados). La existencia se verifica por `raw.githubusercontent.com` + la respuesta de la API,
**con control negativo** (`inventado/no-existe-9999` → `404`). 🔴 **La instrucción del prompt de ingesta
—*«verify every URL before writing it (`curl -sI`)»*— está rota por DOS motivos a la vez: la bandera y
el host.** Quinta pasada pidiendo la corrección.

## 2026-12-31 — pasada 146: 🥇🥇🥇 **Las «26 líneas de tasas» que la nominación estrella mandaba re-dividir eran, 22 de 24, escalas de mapa, cubos de estrellas, bytes y ciudades alemanas**

> **Censo de ruido #86** (publicación canónica en `agents/trending.md`).

**`146-P1` REFUTADA.** La nominación 1 de la 145 mandaba *«RE-EMITIR LAS TASAS SOBRE `286`, EL
DENOMINADOR QUE SÍ RESPONDE A LA PREGUNTA»*, con las 26 líneas ya listadas en `denominador145.json`.
**Tres puertas la pararon, y las tres son propias:**

### 1. 🔴 11 de las 26 referencias ya habían CADUCADO cuando se abrió el JSON

`145-D3` otra vez, y esta vez **dentro del artefacto sellado**. Los ocho ficheros crecieron entre
**+50 y +236 líneas** por las inserciones de la propia 145 *después* de que el JSON se escribiera:

| fichero | líneas selladas por la 145 | hoy | delta |
|---|---|---|---|
| `agents/top.md` | 10.015 | 10.169 | **+154** |
| `intel/trends.md` | 29.181 | 29.417 | **+236** |
| `intel/market.md` | 30.433 | 30.642 | **+209** |
| `compose/patterns.md` | 18.374 | 18.551 | **+177** |

De las 26 refs, **15 siguen citando el par y 11 apuntan a otra cosa** — por ejemplo
`repos/foundations.md:2513`, sellada como `camunda/camunda`, **hoy lee `n8n-io/n8n`**. ⇒ toda la
re-derivación de esta pasada se hizo **por CONTENIDO**, nunca por número de línea.

### 2. 🔴 Un par de números no es una tasa — y 22 de 24 no lo eran

Re-derivando por contenido salen **24** líneas con la forma `N de M` / `N/M` donde `M` es uno de los
denominadores en disputa (`238`, `300`, `161`, `200`, `286`). **Al dividirlas, la aritmética imprimió
`805 %`, `562,9 %` y `150,5 %` sin quejarse.** Con dos puertas que el instrumento original no tenía
—**cordura aritmética** (0 ≤ % ≤ 100) y **contexto de licencia en la propia línea**— el recuento es:

| puerta | caen |
|---|---|
| fallan la cordura aritmética (> 100 %) | **3** |
| sin contexto de licencia en la línea | **20** |
| con contaminante **NOMBRADO** | **6** — `bytes` 2 · `ciudades` 2 · `escala_de_mapa` 1 · `cubo_de_estrellas` 1 |
| ✅ **sobreviven como tasa de licencia** | **2 de 24** |

Los contaminantes, con su línea: **`1/200` es la ESCALA DE UN MAPA** (`agents/top.md:2881`);
**`6 de 200–999★` es un CUBO DE ESTRELLAS** (`agents/trending.md:3070`); **`59 de 200 ciudades alemanas`
es el Steuerzahlerbund** (`agents/trending.md:7364`); **`270/300 = 90 %` es la validación del campo
`correo`** (`agents/trending.md:4959`). 🔑 **`200`, `238`, `300` y `161` son números redondos pequeños
que aparecen en cualquier prosa**: no hay forma de identificar «las tasas sobre el denominador viejo»
por coincidencia de texto. ⇒ **`Patrón 315`.**

### 3. 🔴 Y las 2 que sobreviven llevan denominador de SLUGS, mientras `286` cuenta CELDAS

| ref | tasa | unidad del denominador |
|---|---|---|
| `intel/trends.md:28783` | **15 de 238** = 6,3 % | **SLUGS** |
| `intel/trends.md:29019` | **77 de 238** = 32,4 % | **SLUGS** |

`144-P1` dejó publicado que **`161` y `238` cuentan SLUGS** y que **`200` y `300` cuentan CELDAS**.
`vocabulario145.json` deja **`clase_A_ausencia` = 286 CELDAS**. ⇒ **ninguna de las 2 tasas reales puede
re-dividirse por `286` sin mezclar poblaciones.** **El producto de la nominación 1 es, medido, VACÍO** —
y no por trabajo no hecho, sino porque **cada tasa que tocaría cuenta un objeto distinto del denominador
que manda usar.**

🔑 **Honestidad sobre la cota: el bar sellado decía ACIERTO si «la mitad o más» de las líneas con tasa
llevan numerador de slugs. Leído sobre las 24 del instrumento sellado da `0 de 24` ⇒ REFUTADA, y leído
por identidad del denominador da `9 de 24` (37,5 %) ⇒ REFUTADA también. Sólo la población CRIBADA
(2 de 2 = 100 %) daría ACIERTO, y esa criba se añadió DESPUÉS de ver el resultado.** Se puntúa
**REFUTADA** y la tercera lectura se publica al lado, etiquetada como posterior al sello. **Estrechar la
población tras ver el dato y cobrarse el acierto es `retail 89-D5`, y no se hace.**

### 🔴 Tercera pasada seguida en que la nominación estrella muere en el paso de POBLACIÓN

| pasada | lo que mandaba la nominación 1 | lo que encontró el censo |
|---|---|---|
| 144 | dividir por un número | **el número no existía** (`145-P1`) |
| 145 | «las 11 filas que `R2` excluye» | **el `11` cuenta CELDAS de ausencia, no filas** (`146-P3`) |
| 146 | «re-emitir las tasas sobre 286» | **22 de 24 «tasas» no son tasas; las 2 reales son inconmensurables** |

🔑 **Tres pasadas, tres nominaciones estrella, tres fallos en el MISMO paso — y el paso está escrito en
la regla de la 139: «contar la población ANTES de sellar el bar es parte del sello».** La regla se
aplicó las tres veces **al bar** y ninguna **a la nominación que lo propuso**. ⇒ **`Patrón 314`** y la
nominación 1 de la 147.

## 2026-12-31 — pasada 145: 🥇🥇 **Las ocho mitades de los cuatro pares partidos, sondeadas una a una: dos llevan MIT leída del blob, cinco no tienen concesión en ninguna ruta, y una vivía en una rama que el barrido no miró**

> **Serie de ruido #84–#85** (publicación canónica en `agents/trending.md`).
> **`145-P4` ACIERTO en 4 de 5.** Sobre sellado `dac88d2`.

`Receta P144-1` dejó cinco líneas con dos repositorios, nombradas con fichero y línea. **Cuatro eran
pares de verdad; la quinta no lo era** (`agents/top.md:8090`: su segundo slug es una referencia cruzada,
*«No confundir con»*, no un componente ⇒ `145-D7`). Para las ocho mitades: existencia con
`git ls-remote`, **rama por defecto con `git ls-remote --symref`** y licencia **leída del blob** en 16
grafías × 2 ramas.

| mitad | rama | concesión, leída de SU fichero |
|---|---|---|
| [`AccessMap/accessmap`](https://github.com/AccessMap/accessmap) | `main` | 🔴 **0 de 32 rutas** |
| [`AccessMap/accessmap-webapp`](https://github.com/AccessMap/accessmap-webapp) | `master` | 🔴 **0 de 32 rutas** |
| [`wmo-im/iwxxm`](https://github.com/wmo-im/iwxxm) | `master` | 🔴 **0 de 32 rutas** |
| [`wmo-im/BUFR4`](https://github.com/wmo-im/BUFR4) | `master` | ✅ **MIT**, `LICENSE.md`, **1.083 B** |
| [`DATEX-II-EU/datexiimodel`](https://github.com/DATEX-II-EU/datexiimodel) | `main` | 🔴 **0 de 32 rutas** |
| [`DATEX-II-EU/Extensions`](https://github.com/DATEX-II-EU/Extensions) | `main` | 🔴 **0 de 32 rutas** |
| [`TaskarCenterAtUW/workspaces-backend`](https://github.com/TaskarCenterAtUW/workspaces-backend) | `main` | ✅ **MIT**, `LICENSE.template`, **1.074 B** |
| [`TaskarCenterAtUW/workspaces-frontend`](https://github.com/TaskarCenterAtUW/workspaces-frontend) | 🔴 **`develop`** | 🔴 **0 de 41 rutas** |

### 🥇🥇 Dos cosas que la celda compartida escondía

1. **`144-D3` cerrado con los dos blobs y el byte-count coincidente.** `verticals/solutions.md:3318`
   publicaba `🔴 sin licencia · MIT (1.083 B)` para IWXXM + BUFR4 **en una celda**. **El MIT de 1.083 B
   es de `BUFR4`; la ausencia es de `iwxxm`** — y **`iwxxm` es el esquema que la norma OBLIGA a usar.**
   🔑 **Un encargo de meteorología aeronáutica parte de un artefacto obligatorio y sin licencia: eso es
   riesgo de contrato, y hasta hoy estaba escondido en una celda compartida.**
2. 🔴 **El par de `TaskarCenterAtUW` es ASIMÉTRICO.** Backend MIT íntegra; **frontend sin concesión en
   41 rutas**. La celda vieja lo decía en una subordinada —*«sigue siendo medio stack»*—. **No es medio
   stack: es que la mitad que ve el cliente no es redistribuible.**

### 🥇 El sexto caso, sondeado por primera vez en 145 pasadas

[`jvde-github/AIS-Catcher-PLUGINS`](https://github.com/jvde-github/AIS-Catcher-PLUGINS) —la dependencia
de plano real de la que esta KB **afirmaba ausencia de licencia sin haberla sondeado nunca**
(`144-D2` / `Patrón 309`)— está **VIVO**, rama `main`, y tiene **0 de 32 rutas**.
✅ **La afirmación resulta CIERTA.** 🔑 **Y vale la pena decir en qué se diferencia de un acierto: la
celda no estaba mal, estaba SIN RESPALDO. Una afirmación correcta sin medición y una incorrecta sin
medición se parecen exactamente igual hasta que alguien mide** — y esta KB tenía 28 celdas de ausencia
en ese estado.

### 🔴 `145-D8` — el barrido casi publica una ausencia falsa

`workspaces-frontend` **no vive en `main` ni en `master`: su rama por defecto es `develop`**. El barrido
de 32 rutas devolvió cero **sin mirar su rama**, y ese cero es indistinguible de una ausencia real.
Resuelta la rama con `--symref` y re-barrida: **sigue siendo cero, ahora sobre 41 rutas y sobre la rama
correcta.** 🔑 **`repos/foundations.md:5565` ya publicaba `hove-io/navitia` con rama `dev`: la lección
estaba comprada y se volvió a olvidar.** ⇒ nominación 6 de la 146: **resolver la rama por defecto antes
de todo barrido de grafías, siempre, que cuesta una llamada.**

### Y una cola de trabajo propia, enumerada por primera vez

**32 celdas de esta KB declaran `SIN MEDIR`** —*«por insignia»*, *«no leído por bytes»*, *«blob no
leído»*— **y no afirman ninguna ausencia** (`Patrón 311`). **No son un hallazgo sobre el mercado: son
ficheros que esta KB no ha abierto.** Varias pesan: [`apache/ofbiz`](https://github.com/apache/ofbiz),
[`krayin/laravel-crm`](https://github.com/krayin/laravel-crm),
[`camunda/camunda`](https://github.com/camunda/camunda),
[`OFA-Sys/Chinese-CLIP`](https://github.com/OFA-Sys/Chinese-CLIP) y
[`cquest/aixmParser`](https://github.com/cquest/aixmParser) —ésta última, **WTFPL por badge y nunca por
bytes, la única fila no leída de su tabla**. **Lista completa con fichero y línea en
`compose/code/p145-denominador/vocabulario145.json` → `B_sin_A`.**

## 2026-12-31 — pasada 144: 🥇🥇 **El 73,6 % de las declaraciones de la capa de datos de travel caen en celdas que el instrumento lee como «no nombra familia»: 331 de 450 apariciones, y `repos/foundations.md` se lleva 201 de ellas**

> **Serie de ruido #83** (publicación canónica en `agents/trending.md`).
> **Cero red.** Medido sobre los tres entregables con celda, con `EXTRA` copiado literal de
> `vocab143.py` y `V_141` copiado literal de `fam143.py`.

La 143 contó **449 apariciones** de familias que el vocabulario heredado no ve y dejó escrita la
pregunta que no respondió. `144-P3` la responde: de esas apariciones, **¿cuántas están en una celda
cuyo conjunto `FAM(V_141)` es VACÍO?** — es decir, cuántas veces el instrumento dice *«esta celda no
nombra familia»* sobre una celda que **sí la nombra**, sólo que con la licencia del plano fundacional
de travel.

- **Sellado: `162` de 449 · ACIERTO `[120,205]`.**
- **Medido: `331` de 450 → REFUTADA, y por casi el doble del borde superior.**
- **`73,6 %` de las declaraciones de la capa de datos son invisibles al instrumento.**

**Control de reproducción, impreso antes del veredicto: 450, no 449.** La diferencia es **una**
aparición de `CC-BY` suelta (29 → 30) **que escribió la propia pasada 143** al publicar su tabla.
Como sella el sobre, **la cota se puntúa contra el denominador reproducido (450) y no contra uno
ajustado a posteriori.** Los cuatro controles de clasificación: **4/4**.

| familia | apariciones INVISIBLES | de un total de |
|---|---|---|
| **`EUPL-1.2`** | **59** | 69 |
| **`CC0-1.0`** | **51** | 89 |
| **`CC-BY-4.0`** | **46** | 55 |
| `GPL-2.0` | 39 | 48 |
| `CC0` (suelto) | 26 | 33 |
| `Unlicense` | **18** | 18 |
| `UPL-1.0` | **16** | 16 |
| `CC-BY` (suelto) | 12 | 30 |
| `CC-BY-3.0` | 8 | 12 |
| `CC BY` (con espacio) | 6 | 11 |

🔑 **`Unlicense` y `UPL-1.0` son invisibles el 100 % de las veces**: ninguna de sus 34 apariciones
comparte celda con una familia que `V_141` reconozca. **Para este instrumento, un repositorio en
dominio público y uno bajo la Universal Permissive License no tienen licencia.**

**Reparto por fichero — y el reparto es el hallazgo de industria:**

| fichero | apariciones invisibles |
|---|---|
| **`repos/foundations.md`** | **201** |
| `agents/top.md` | 76 |
| `verticals/solutions.md` | 54 |

🔑 **El fichero FUNDACIONAL se lleva el 60,7 % de la ceguera, y es exactamente lo que `Patrón 302`
predijo**: el plano de partida de travel no es código, son **feeds y datos** —GTFS, GBFS, OSM,
ourairports, modelos de emisiones— y eso se concede con **CC0, CC-BY y ODbL**, no con MIT ni Apache.
**El instrumento está ciego justo donde esta industria tiene sus cimientos.**

### Diez celdas citadas, con la familia que `V_141` no ve

| celda | repo | familia invisible |
|---|---|---|
| `agents/top.md:91` | [`google/travel-impact-model`](https://github.com/google/travel-impact-model) | **CC-BY-4.0** (18.658 B) |
| `agents/top.md:93` | [`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data) | **Unlicense** — dominio público (1.211 B) |
| `agents/top.md:518` | [`c2pa-org/specifications`](https://github.com/c2pa-org/specifications) | **CC-BY-4.0** (18.650 B) |
| `agents/top.md:829` | [`gflohr/e-invoice-eu`](https://github.com/gflohr/e-invoice-eu) | **WTFPL v2** |
| `agents/top.md:1530` | [`tbsalling/aismessages`](https://github.com/tbsalling/aismessages) | **CC BY-NC-SA 4.0** |
| `agents/top.md:1745` | [`keysethq/kurtaxe-daten`](https://github.com/keysethq/kurtaxe-daten) | **CC-BY-4.0** (18.657 B) |
| `agents/top.md:1947` | [`riege/one-record-converter`](https://github.com/riege/one-record-converter) | **UPL-1.0** (1.873 B) |
| `agents/top.md:1948` | [`riege/cargoxml-jaxb`](https://github.com/riege/cargoxml-jaxb) | **UPL-1.0** (los MISMOS 1.873 B) |
| `agents/top.md:2296` | [`intUnderflow/rewardflights`](https://github.com/intUnderflow/rewardflights) | **ODbL-1.0** (25.289 B) |
| `agents/top.md:2390` | [`Mrwwwwwwww/PetWaymark`](https://github.com/Mrwwwwwwww/PetWaymark) | **CC-BY-4.0** en los datos (989 B) |

### El canal REGIONAL, octava saturación consecutiva

`144-P6` selló **0** repositorios regionales nuevos. **Medido: 0 → ACIERTO.**
🔴 **Y se escribe región por región, porque un hueco declarado es información y el silencio parece
cobertura.** Las cuatro consultas `AI travel {región} 2026 adoption regulation players` devolvieron
**cero repositorios de código, las cuatro**: North America → sólo analistas (Deloitte, Skift,
Phocuswright) y encuestas de consumidor; EMEA → Skift, Marriott Bonvoy, plataforma de turismo de la
UE; APAC → Expedia, Agoda, Booking.com, MarketsandMarkets; LATAM → travel2latam, Skift, Expansión y
**dos asistentes de gobierno sin repositorio público** (Peru.travel de MINCETUR/PROMPERÚ, y la app
nacional de Chile). **El canal regional devuelve mercado, no código, y lleva ocho pasadas haciéndolo.**

### Higiene de repositorio, medida y arreglada

🔴 **Siete salidas de instrumento de la 143 estaban TRACKEADAS en la raíz del repositorio**
(`ctl.txt`, `ctl_res.txt`, `p2_barrido.txt`, `p2_hits.txt`, `p2_repos.txt`, `p2_tareas.txt`,
`pob143.txt`) **y las siete DIFIEREN de sus copias en `compose/code/p143-caducidad/`** salvo
`ctl.txt`. Movidas con `git mv` a `compose/code/p143-caducidad/fuga_raiz_143/`: **no se borran**,
porque son la salida real de una corrida y difieren de la copia (`144-D8`).


## 2026-12-31 — pasada 143: 🥇🥇 **El vocabulario de familias de licencia que tres pasadas heredaron no contiene `CC0`, `CC-BY` ni `EUPL` — y en travel el plano fundacional NO es código, son feeds: 449 apariciones en celda que ningún instrumento de esta KB podía ver**

> **Cero red.** Medido sobre los tres entregables con celda (`agents/top.md`,
> `repos/foundations.md`, `verticals/solutions.md`) mientras se clasificaban los 17 de `143-P2`.

La regex `FAM` que escribió la **140**, que heredó la **141** (`141-P1`), que heredó la **142**
(`142-D4`) y que la cota `143-P1` usa por obligación de reproducción, cubre
`AGPL-3.0 · GPL-3.0 · LGPL-3.0 · Apache-2.0 · MIT · MPL-2.0 · BSD-3-Clause · BSD-2-Clause ·
OSL-3.0 · AFL-3.0 · BUSL-1.1 · Elastic-2.0 · EPL-2.0 · ODbL-1.0 · ISC · CC-BY-SA`.
**Es un vocabulario de CÓDIGO.** Lo que le falta, contado en celdas:

| familia que el vocabulario heredado NO ve | apariciones en celda |
|---|---|
| **`CC0-1.0`** | **89** |
| **`EUPL-1.2`** | **69** |
| **`CC-BY-4.0`** | **55** |
| `GPL-2.0` | 48 |
| `CC0` (suelto) | 33 |
| `CC-BY` (suelto) | 29 |
| `Unlicense` | 18 |
| `UPL-1.0` | 16 |
| `CC-BY-3.0` | 12 |
| `OpenStreetMap` (ODbL por referencia) | 11 |
| `CC BY` / `CC BY 4.0` (con espacio) | 11 / 7 |
| `LGPL-2.1` | 7 |
| `CC-BY-NC-4.0` | 6 |
| **TOTAL** | **449** |

🔑 **Y esto no es una curiosidad de higiene: es específico de ESTA industria.** El plano fundacional
de travel **no es AI y no es código** — es **ruteo, datos geoespaciales y feeds de transporte**, y
eso se concede con **CC0, CC-BY y ODbL**, no con MIT ni Apache. `GTFS`, `GBFS`, `OSM` y los feeds de
`transitous` (`feeds/**.json → CC0-1.0`) están **todos** fuera del vocabulario que tres pasadas han
usado para decidir si una celda «nombra familia». ⇒ `Patrón 302`.

**Efecto medido sobre la clasificación de los 17 de `143-P2`:** mueve **1** slug de clase
(`MobilityData/gbfs`: *caducidad real* → *`Patrón 294`*, porque las pasadas 97 y 117 **ya** habían
publicado **`CC-BY-3.0`** y el vocabulario heredado no podía leerlo). **Un solo slug sobre 17 — y
por eso se publica el 449, no el 1: el efecto sobre ESTA medición es pequeño y el sesgo del
instrumento es grande.** Un instrumento que no ve la licencia dominante del plano fundacional de su
propia industria dará *«no nombra familia»* cada vez que acierte el feed.

**No cambia la puntuación de `143-P1`:** medido, los cuatro vocabularios dan **17 → 10 → 8 → 8**
sobre los 19; el vocabulario ancho **no mueve el 8**, así que el 10 de la cota es atribuible
exactamente a los dos tokens sellados y a nada más. **Se declara y no se re-puntúa: arreglar el
vocabulario después de ver el número sería mover el bar** (`Patrón 280`).

### 🔴 La sonda que pasó 5 de 5 controles mientras leía basura en 1.180 peticiones

`143-D3`, y es el defecto más caro de esta pasada aunque no haya publicado ni un dato falso.
La primera versión del barrido devolvió **0 de 238** con los **controles en verde 5/5**. La causa:

```bash
IFS=$"\t" read -r s r g <<< "{}"      # ← dentro del lote
```

**`$"..."` en bash NO es una secuencia de escape: es sintaxis de TRADUCCIÓN de cadenas.** `IFS`
quedó con los caracteres `\` y `t`, de modo que el lote partió los campos **por la letra `t`**:
`0chu0/Triply-travel-planner` se troceó en `0chu0/Triply-` + `ravel-planner`, y `master` en
`mas` + `er`. **Las 1.180 sondas pidieron URLs inexistentes y devolvieron `000`.**

🔑 **Los controles estaban en verde porque corrían por `sonda()` DIRECTA y el número lo producía
`xargs`.** Un control que no atraviesa **la ruta que produce el número** no es un control.
⇒ `Patrón 304`. **Arreglo aplicado: los 5 controles se corren COMO FILAS DEL LOTE**, y se añaden
dos guardas que el reparto de códigos hace imposible falsificar — `filas con código 000 = 0` y
`filas con NF != 5 = 0`. Con eso, el reparto real fue **1.164 × `404` + 16 × `200`** en P2 y
**6.044 × `404` + 3 × `200`** en P3. **Es la misma familia que `89-D2` de `retail`** (*«tres
aserciones negativas pasaron mientras el instrumento no leía NINGÚN fichero»*), **y esta KB la
compró otra vez porque los controles parecían suficientes.**

### ✅ Cerrada por medición una nominación que llevaba CINCO pasadas repitiéndose

`143-P6`. El prompt programado manda verificar cada URL con **`curl -sI`**. Las pasadas 139, 140,
141 y 142 declararon que *«devuelve 200 en su primera línea para toda URL, incluidas las 404»*, y
`retail` declaró en su pasada 89 que *«`curl -sI` es 403»*. **Nadie midió la causa.** Medido hoy,
los tres comandos sobre **la misma URL que es un 404 comprobado**:

| comando | resultado |
|---|---|
| `curl -s -o /dev/null -w '%{http_code}'` | **`404`** ✅ |
| `curl -sI … \| head -1` | **`HTTP/1.1 200 Connection Established`** 🔴 |
| `curl -sI -o /dev/null -w '%{http_code}'` | **`404`** ✅ |

🔑 **El `200` no es del recurso: es la respuesta `CONNECT` del proxy del entorno al abrir el túnel
TLS.** `-I` imprime **todas** las cabeceras de respuesta, la del túnel incluida, y la del túnel va
**primera**. 🔑 **`curl -sI` NO está roto. Lo que está roto es leer su PRIMERA LÍNEA detrás de un
proxy** — y `curl -sI` con `%{http_code}` acierta igual que el comando que esta KB usa.
⇒ `Patrón 305`. **El síntoma estaba publicado siete veces en este repositorio** (*«canal muerto,
quinta/sexta/séptima pasada consecutiva»*); **la causa, cero veces.** `grep -i 'Connection
Established|CONNECT|túnel'` sobre los cuatro entregables: **0 coincidencias antes de hoy.**
⇒ **Nominación 6 CERRADA por medición, no por repetición**, y lo que hay que corregir en el prompt
de las doce industrias no es *«no uses `curl -sI`»* sino **«no leas la primera línea de `-I`;
pide `%{http_code}`»**.

---

## 2026-12-30 — pasada 142: 🥇🥇 **2.362 sondas sobre el eje que `Patrón 296` abrió devolvieron 2 repositorios, y los DOS ya estaban en esta KB con su REUSE leído — el barrido que la nominación pedía no estaba mal corrido, estaba ya corrido**

> **Serie de ruido #82** (publicación canónica en `agents/trending.md`).

**Las ocho consultas obligadas, corridas enteras.** Año **calculado**: **2026**.
**Canal regional: 0 repositorios nuevos (decimotercera saturación).**
**Canal global: 13 slugs, los 13 ya en fila.** **Ni una fila fundacional nueva, y se dice en vez de rellenar.**

### 🥇🥇 `142-P1` — el barrido completo, con su denominador y sus controles delante

| qué | número |
|---|---|
| slugs que esta KB publica como **sin concesión** en los 3 entregables | **238** (sobre **300 celdas** / 292 filas) |
| grafías del eje `Patrón 296` barridas, **cada repo en SU rama** | **10** (`REUSE.toml`, `.reuse/dep5`, y `LICENSES/<ID>.txt` × 8) |
| sondas corridas | **2.362** (2 repos `NOEXISTE` saltados = 20 sondas) |
| **controles por la MISMA función `sonda()`, impresos ANTES del veredicto** | **6/6** — 4 POSITIVOS (`transitous` en `REUSE.toml` **y** en `LICENSES/MIT.txt`, `odoo/odoo@master/LICENSE`, `MobilityData/gbfs@master/LICENSE`) y 2 NEGATIVOS NUEVOS (grafía inventada sobre repo vivo, repo inventado) |
| **repositorios con al menos un `200`** | **2** |

**Bar sellado: 6 · ACIERTO `[3,15]` · REFUTADA `0,1,2` y `≥16` ⇒ `142-P1` REFUTADA en 2.**
🔑 **Y el 2 está ACREDITADO:** una ausencia sin control positivo por la misma ruta de código es
indistinguible de un fetch roto, y ésta no lo es.

| repo | `pushed_at` | ★ | qué devolvió `200` | **¿qué concede, leído del cuerpo?** |
|---|---|---|---|---|
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | **2026-12-30** | 795 | `REUSE.toml` + **5** `LICENSES/*.txt` | **código `AGPL-3.0-or-later`** (cabecera SPDX de `src/metadata.py`); **datos `CC0-1.0`** (`REUSE.toml`: `feeds/**.json`, `website/data/*.json`). **`MIT` está en el directorio y NO es la licencia del código** |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | 2026-11-26 | 2 | `REUSE.toml` + `LICENSES/AGPL-3.0-or-later.txt` + `LICENSES/CC0-1.0.txt` | **código `AGPL-3.0-or-later`** (cabecera SPDX de `src/main.go`); el `REUSE.toml` sólo concede **`CC0-1.0` a infraestructura y configuración** (`.github/**`, `infrastructure/**`, `**.properties`, migraciones, `testdata/**`) |

🔴 **La trampa sellada SÍ se pisó, y por eso estaba sellada: el `REUSE.toml` de `transmodel-api`
contiene una cláusula de licencia (`CC0-1.0`) que NO cubre el código.** Contarlo como «concede
CC0-1.0» habría publicado la licencia de los ficheros de CI como si fuera la del producto.
**El `REUSE.toml` anota además `LICENSE.md` en su lista de rutas y ese fichero devuelve `404`**
(`142-D6`): el manifiesto describe un fichero que el repositorio no sirve.

### 🥇 El campo `license` de la API, sexta vez inservible — y esta vez de acuerdo con el eje roto

`gh api search/repositories` devuelve **`license: null`** para **los dos**, incluido un repositorio
de **795★ empujado hoy** que declara cinco familias en cinco cuerpos servidos con `200`.
🔑 **No se equivoca de licencia: NO VE el canal**, exactamente como `Patrón 252` midió en la 129.
Y hoy devolvió además **`NOASSERTION` para `odoo/odoo`**, cuyo cuerpo dice `LGPL-3.0` en cuatro refs.
**Sexta medición de la flota y la sexta en contra: el campo no es un instrumento.**

### 🔴 `142-P6` — la tabla de ramas NO ha caducado, y la cota estaba mal diseñada

Se re-resolvieron **los 236 slugs** del censo con `git ls-remote --symref … HEAD` **SIN TUBERÍA**
(una tubería descarta el código de salida de `git`). **Controles 4/4** (`odoo/odoo` → `20.0`,
`transitous` → `main`, dos repos inventados → `NOEXISTE`).
**Resultado: 236 de 236 IGUAL, incluidas las 5 ramas raras (`turkish`, `dev`, `develop`, `v2.4`,
`developMain`) y los 2 `NOEXISTE`. CERO cambios.** Bar sellado: 5 · ACIERTO `[1,20]` · REFUTADA `0`
y `≥21` ⇒ **REFUTADA en 0**.

🔴 **Y la refutación es culpa del sobre, no del mundo (`142-D3`): `ramas_1742.tsv` la construyó la
pasada 139, y las pasadas 136 a 141 están TODAS fechadas 2026-12-30.** La cota predijo la caducidad
de una tabla de **horas**. **Un 0 estaba prácticamente garantizado y la cota no midió caducidad: midió
la edad de un fichero construido hoy.** Lo único que sí acredita —y para eso valía— es que
**`142-P1` corrió sobre refs vigentes**, así que sus `404` significan «no hay REUSE» y no «esa rama ya
no existe».

## 2026-12-30 — pasada 141: 🥇🥇 **Un barrido de 40 grafías de fichero devolvió «SIN CONCESIÓN» sobre un repositorio que SÍ declara licencia: `transitous` la declara por REUSE, en un DIRECTORIO (`LICENSES/`) y un `REUSE.toml`, y ningún barrido de NOMBRES DE FICHERO puede encontrar eso**

> **Serie de ruido #81** (publicación canónica en `agents/trending.md`).

**Las ocho consultas obligadas, corridas enteras.** Año **calculado**: **2026**.
**Canal regional: 0 repositorios nuevos (duodécima saturación, `141-P4` ACIERTO).**
**Canal global: 13 slugs, 12 ya en fila, 1 nuevo y NO es de travel (`141-P5` REFUTADA, ver
`agents/trending.md`).** **Ni una fila fundacional nueva, y se dice en vez de rellenar.**

### 🥇🥇 El quinto canal de declaración: **REUSE**

`repos/foundations.md:6700` y `verticals/solutions.md:3918` publicaban
`public-transport/transitous` como 🔴 **«SIN CONCESIÓN (40 sondas)»**, mientras `agents/top.md:7014`
publicaba **«7 licencias en 12 rutas»** del mismo repositorio. **Veredictos opuestos sobre el mismo
slug**, y los encontró `141-P1`. Resuelto hoy, leyendo:

| ruta en `main` | código real |
|---|---|
| `REUSE.toml` | **200** |
| `LICENSES/MIT.txt` | **200** |
| `LICENSE` | **404** |

🔑 **La celda «SIN CONCESIÓN» es FALSA y su barrido de 40 grafías era correcto**: `transitous` sigue
la especificación **REUSE** de la FSFE, que declara la licencia **por ruta** en un `REUSE.toml` y
guarda los textos en un **directorio `LICENSES/`**. **Un barrido que pregunta «¿existe un fichero que
se llame así?» no puede encontrar una concesión que vive en un DIRECTORIO.** ⇒ **`Patrón 296`**.
**Las dos celdas, corregidas EN SU SITIO** (`Patrón 294`), no por apéndice.

Es el **quinto canal** que esta KB tiene que leer, tras el fichero de concesión, la cabecera, la
paráfrasis y la insignia de README (`Patrón 279`). **Y es el primero que no es un fichero.**

### `141-P3` REFUTADA en 0 — 8.650 sondas nuevas, 0 cuerpos, y la ausencia ACREDITADA

5 grafías nuevas (`LICENSE-COMMERCIAL.md`, `COMMERCIAL-LICENSE` sin extensión, `ENTERPRISE.md`,
`EULA.md`, `LICENSE.commercial`) × 1.730 repos vivos de `ramas_1742.tsv`, **cada uno en la rama que
ese fichero le resolvió, no en `main` por defecto** ⇒ **8.650 × `404`**.
**4/4 controles positivos y 2/2 negativos por la misma ruta de código** (tabla en
`agents/trending.md`): tres de los positivos devolvieron **los mismos bytes exactos** que midió la
139 — reproducible. **La ausencia es real, no un fallo de descarga.**

🔴 **LÍMITE DECLARADO:** la nominación 1 de la 140 pedía correr el canal de negación sobre *«los
ficheros de recorte de TODA la flota»*. Esta sesión sólo tiene atados `gmilano/globant-kb` y
`gmilano/travel-kb`; **`gh api repos/{slug}` devuelve 403** y las KBs de las otras once industrias no
son legibles desde aquí. **La nominación se adaptó a «más grafías sobre la población propia» y queda
ABIERTA en su forma original para la 142.** Se escribe en vez de omitirse.

### `141-P6` REFUTADA en 30 de 80 — **y refutada en la dirección buena**

Sellado: *«de los 80 repositorios vivos cuya rama por defecto no es `main` ni `master`, **71** no
tienen ni una celda entregable que nombre una rama»*; bar `[60,78]`, REFUTADA `≤45`.
**Medido: 30.** La población casó exacta (80 repos, **80 de 80 con celda entregable**).

| forma de nombrar la rama (regla sellada) | repos |
|---|---|
| `` `rama` `` (backticks) | 49 |
| la palabra `rama`/`branch` seguida de identificador | 23 |
| `@rama` | 8 |
| **ninguna de las tres** | **30** |

**Esta KB registra la rama MUCHO más de lo que predije**, y eso es una buena noticia sobre el trabajo
de las pasadas 136–140. 🔴 **Pero la regla sellada es LAXA** —cuenta un `` `develop` `` en cualquier
punto de la fila, aunque hable de otra cosa—, así que **30 es un SUELO del número real de celdas sin
rama, no el número**. Se dice aquí en vez de re-ajustar la regla después de ver el número
(`obligación 145`).

**Los que más cuestan, todos con rama por defecto rara y ninguna celda que la nombre:**

| repo | rama por defecto | celdas | por qué importa |
|------|------------------|--------|-----------------|
| [frappe/erpnext](https://github.com/frappe/erpnext) | **`develop`** | 5 | ERP real, candidato de back-office; su licencia se leyó sin decir de dónde |
| [TransmodelEcosystem/NeTEx](https://github.com/TransmodelEcosystem/NeTEx) | **`v2.0`** | 3 | el estándar europeo de datos de transporte |
| [frappe/hrms](https://github.com/frappe/hrms) | **`develop`** | 2 | |
| [opentripplanner/otp-react-redux](https://github.com/opentripplanner/otp-react-redux) | **`dev`** | 1 | front del planificador multimodal de referencia |

---

## 2026-12-30 — pasada 140: 🥇🥇 **Los DOS canales de búsqueda del prompt están saturados a la vez por primera vez en esta KB: las 4 consultas regionales devuelven 0 repositorios y las 4 globales devuelven 11, de los cuales 9 ya estaban en una fila y los 2 «nuevos» son un ALIAS DE RENOMBRE y una copia de 2 refs del mismo proyecto**

> **Serie de ruido #80** (publicación canónica en `agents/trending.md`).

**Las ocho consultas obligadas, corridas enteras.** Año calculado, no fijado: **2026**.

| consulta | repositorios devueltos | nuevos y verificados |
|---|---|---|
| `top open source AI agents travel 2026 github MIT` | 4 | **0** |
| `github trending travel AI 2026` | 5 | **0** |
| `open source platform travel ERP CRM MIT Apache` | 4 | **0** |
| `AI travel industry trends 2026` | 0 | — |
| `AI travel North America 2026 adoption regulation players` | **0** | — |
| `AI travel EMEA 2026 adoption regulation players` | **0** | — |
| `AI travel APAC 2026 adoption regulation players` | **0** | — |
| `AI travel LATAM 2026 adoption regulation players` | **0** | — |

### `140-P6` — ACIERTO: **undécima saturación regional consecutiva**

Sellado: *las consultas REGIONALES devuelven 0 repositorios verificados nuevos*; bar `0` ⇒ ACIERTO.
Medido: **0 de 0** — las cuatro consultas regionales no devolvieron **ni un solo repositorio**, ni
nuevo ni viejo. Devolvieron prensa sectorial, informes de proveedor y páginas de evento.

**Controles, impresos antes del veredicto** (`89-D2`), `grep -F` con el prefijo `github.com/`:

| control | esperado | medido |
|---|---|---|
| POSITIVO `TelivityAI/otaip` | ya presente | **ya presente (37 líneas)** |
| POSITIVO `MikkoParkkola/trvl` | ya presente | **ya presente (19 líneas)** |
| NEGATIVO `SLUG-INVENTADO-140-A/nope` (nuevo) | no presente | **no presente** |
| NEGATIVO `SLUG-INVENTADO-140-B/nada` (nuevo) | no presente | **no presente** |

### 🔴 `140-P7` — REFUTADA: el canal global **también** está agotado

Sellado: *las consultas GLOBALES devuelven ≥ 1 repositorio verificado nuevo*; bar `≥1` ACIERTO,
`0` REFUTADA. Medido: **0** ⇒ **REFUTADA**. Los 11 slugs que devolvieron se resolvieron uno a uno
con `git ls-remote --symref` y se contrastaron contra las 8 tablas:

| slug | existe | rama real | ya en la KB |
|---|---|---|---|
| `TelivityAI/otaip` | sí | `main` | **sí (37)** |
| `alibaba-flyai/flyai-skill` | sí | `main` | **sí (63)** |
| `zero-to-mastery/travel-guide` | sí | **`master`** | **sí (20)** |
| `michaelpersonal/trip-optimizer` | sí | **`master`** | **sí (32)** |
| `Trunks820/Yuntu` | sí | `main` | **sí (34)** |
| `carlyrichmond/context-engineering-ai-agent` | sí | `main` | **sí (9)** |
| `virajmishra1/wander-agent` | sí | `main` | **sí (10)** |
| `hcengineering/platform` (Huly) | sí | **`develop`** | **sí (4)** |
| `1216-dev/TravelAI` | sí | `main` | **sí (1)** |
| `yealexchen/flyai` | sí | `main` | **sí (33)** |
| `pydevcasts/travelai` | 🔴 **NO EXISTE** | — | — |

**Y los dos que sí eran slugs nuevos no son repositorios nuevos.** La búsqueda afirmaba que *«el
código principal está en `github.com/telivity-otaip/otaip`, con un espejo en `TelivityAI/otaip`».
Medido, esa afirmación es falsa en la parte que importa:

| slug | `HEAD` | nº de refs | `search/repositories` |
|---|---|---|---|
| `telivity-otaip/otaip` | `1be0d6fe7b58` | **202** | 🔴 **HTTP 422** *«cannot be searched»* |
| `TelivityAI/otaip` | **`1be0d6fe7b58`** | **202** | ✅ 50★ · Apache-2.0 · `push` 2026-12-29 · `fork=false` |
| `shakguru/otaip` | `c5a71a071dd4` | **2** | (vacío) |

🔑 **Mismo `HEAD` y mismo número de refs ⇒ `telivity-otaip/otaip` es un ALIAS DE RENOMBRE que
redirige, no un repositorio distinto.** Es la firma que `89-P... ` de `retail` dejó escrita —*`raw`
sigue un renombre y el índice de búsqueda no*— y aquí sirve para lo contrario de lo habitual:
**confirma que la celda que esta KB ya publica (`TelivityAI/otaip`) es el nombre CANÓNICO y que la
fuente secundaria se equivocaba.** `shakguru/otaip` tiene **2 refs** y `HEAD` distinto: es una copia
vacía, no un espejo. **Ninguno de los dos entra en una tabla.**

🔴 **Y la lección que `89-P5` de `retail` dejó comprada se aplica aquí sin excepción: un slug nuevo
no es un repositorio nuevo, y padding con licencia verificada sigue siendo padding.** Esta pasada
**no añade ni una fila de agente ni una fila fundacional** por el canal de búsqueda, y lo dice.

### 🟢 Lo que sí se midió de los candidatos: licencias LEÍDAS DEL CUERPO, 20 grafías, rama de `--symref`

`compose/code/p140-formas/sonda_concesion.sh` — **20 grafías** (incluidas `LICENCE` británica y
`COPYING`, que `89-D9` dejó escritas), sobre la rama que devuelve `--symref`. **`curl -sI` NO se
usa** (`139-P7`); se usa `curl -s -o /dev/null -w '%{http_code}'`.

**Controles de la sonda, antes de los candidatos:** positivo `medusajs/medusa@develop` → **2
ficheros**; negativo repo inexistente → **0**; negativo rama inexistente sobre repo real → **0**.

| repo | fichero | bytes | familia **leída del cuerpo** por `v9` | vía |
|---|---|---|---|---|
| `TelivityAI/otaip` | `LICENSE` | 11.357 | **Apache-2.0** | CABECERA |
| `carlyrichmond/context-engineering-ai-agent` | `LICENSE` | 11.357 | **Apache-2.0** | CABECERA |
| `alibaba-flyai/flyai-skill` | `LICENSE` | 1.070 | **MIT** | TÍTULO |
| `zero-to-mastery/travel-guide` | `LICENSE`@`master` | 1.072 | **MIT** | TÍTULO |
| `Trunks820/Yuntu` | `LICENSE` | 1.066 | **MIT** | TÍTULO |
| `virajmishra1/wander-agent` | `LICENSE` | 1.069 | **MIT** | TÍTULO |
| `hcengineering/platform` | `LICENSE`@**`develop`** | 14.197 | 🔴 **EPL-2.0** | TÍTULO |
| `michaelpersonal/trip-optimizer` | — | — | 🔴 **ninguna de 20 grafías sobre `master`** | — |
| `1216-dev/TravelAI` | — | — | 🔴 **ninguna de 20 grafías sobre `main`** | — |

🔴 **Huly (`hcengineering/platform`) es `EPL-2.0`, no Apache-2.0.** La fuente secundaria de esta
pasada volvió a decir *«Huly Platform is Apache 2.0»*; su `LICENSE` de `develop` —**que no es `main`
ni `master`**— son 14.197 B de Eclipse Public License 2.0. `verticals/solutions.md:5160` **ya
publica el desmentido y sigue siendo correcto**: esto es una **confirmación, no un hallazgo**. Y es
la quinta vez que la rama por defecto de una pieza de esta KB no es `main`.

### 🟡 Dos huecos que esta KB publica como CERO y que siguen en cero — uno con una razón nueva

- **OSDM (venta ferroviaria).** `UnionInternationalCheminsdeFer/OSDM` existe, rama **`master`**,
  Apache-2.0, y **ya está en esta KB (10 líneas)**. `SoerenDB/OSDM` es un fork de la
  **especificación**, no un cliente. **Sigue sin haber una implementación de cliente OSDM abierta.**
- 🔑 **Validador de número de registro de alojamiento (Reglamento (UE) 2024/1028, aplicable desde
  el 2026-05-20).** La 13.ª pasada publicó *«ocho búsquedas en GitHub en 0»*. Sigue en 0 —
  `gh api search/repositories` con `short-term rental registration number validator` devuelve
  **nada**— **pero ahora hay una razón distinta de «nadie lo construyó»: existe un ayudante
  desplegado** (`eu-str-registration-helper.vercel.app`, cubre IT/FR/ES/NL/PT) **y su repositorio
  NO es público**: `iron26/eu-str-registration` y `iron26/eu-str-registration-helper` dan
  **NO EXISTE** en `ls-remote`. ⇒ El hueco no es *«no está hecho»*, es *«está hecho y no está
  abierto»*, y la propia herramienta dice lo que esta KB midió en la 13.ª: *«a format check is not
  proof of registration»* — exactamente el `self_declared` de VRP.

---

## 2026-12-30 — pasada 139: 🥇🥇 **La población que la nominación cifró en «~190» son 1.742 repositorios, y la grafía que más recortes encuentra —`LICENSING.md`— no estaba en la lista de cinco que la nominación mandó barrer**

> **Serie de ruido #79** (publicación canónica en `agents/trending.md`).

**La población, contada antes de sellar nada.** Extrayendo `owner/repo` **sólo de URLs
`https://github.com/…`** y **sólo de líneas que empiezan por `|`** —la regla que `Patrón 283` dejó
escrita, porque la prosa cuenta sintaxis Markdown y no repositorios:

| Población | Cuenta |
|---|---|
| Slugs distintos en los 8 ficheros de contenido | **1.993** |
| Slugs en **alguna fila de tabla** | **1.900** |
| Slugs **sólo en prosa**, nunca en una fila | **93** |
| 🎯 Slugs en una fila de los **tres ficheros entregables** | **1.742** |
| De esos, **resuelven `git ls-remote --symref`** | **1.730** |
| **No existen** | **12** |

🔴 **La nominación 1 de la 138 decía «se barrieron 25; los otros ~190 no se barrieron». La población
real es 1.742: un factor 9,2.** La cifra se escribió sin contarla, y un bar numérico sobre una
población mal cifrada mide la población, no la hipótesis.

**El barrido ancho, y por qué `139-P2` acertó.** Se barrieron las **5 rutas selladas** de la
nominación y, sobre **la misma población y la misma rama**, **18 grafías más**:

| Barrido | Rutas | Sondas | Repos con recorte |
|---|---|---|---|
| Las 5 que la nominación nombra | 5 | 8.650 | **3** |
| El ancho | 18 | 31.140 | **6** |
| **Unión de los dos** | 23 | 39.790 | **8** |

**Ratio 2,0× exacto** ⇒ `139-P2` **ACIERTO** (bar: `≥2×` acierto, `<1,5×` refutada).

🔑 **Y el detalle que vale más que el ratio: `LICENSING.md` sola encuentra 5 repositorios —más que
las cinco rutas selladas juntas, que encuentran 3— y no figura en la nominación.** Los repos que
sólo aparecen por esa grafía: `MRJonam91/OpenBureaucracy`, `MikkoParkkola/trvl`,
`aks129/HealthClawGuardrails`, `sensepraxis/fangmanle-ai-native-pms`. Esta KB ha barrido 12, 15, 26,
41 y 45 grafías en pasadas anteriores y `89-D9` de `retail` dejó escrito que **cuatro grafías no son
evidencia de ausencia**; la nominación pidió cinco. **La lección estaba comprada y se volvió a
pagar** — por tercera vez contando `138-D9`.

**El hallazgo de infraestructura de la pasada.**
[`sensepraxis/fangmanle-ai-native-pms`](https://github.com/sensepraxis/fangmanle-ai-native-pms) se
publica en tres sitios de esta KB como `✅ Apache-2.0`, uno de ellos con **«¿Base para AI? Sí, por
diseño»**. Su `LICENSING.md` reparte el árbol: `src/` **excepto** `src/commercial/` es Apache-2.0,
y **`src/commercial/` (`ai_core/` + domain LLM scenes) es BUSL-1.1** con **`Additional Use Grant:
None`** y **`Change Date: 2030-10-04`**. `src/commercial/ai_core/__init__.py` devuelve **200**: el
árbol existe. 🔴 **El campo `license` de la API dice `Apache-2.0`** — tercera vez que esta flota lo
coge equivocándose **en dirección permisiva**.

**Controles, leídos antes que el veredicto** (`89-D2`: un control negativo sin uno positivo al lado
no es un control): positivo `medusajs/medusa@develop/ENTERPRISE-LICENSE.md` → **200 / 3.520 B**;
negativo ruta inexistente del mismo repositorio → **404**; negativo `owner/repo` inexistente →
**`--symref` falla**. **Los tres, antes de mirar el recuento.**

## 2026-12-30 — pasada 138: 🥇🥇 **El corpus de cuerpos de esta KB baja de 405 a 367 nombres y de 36 fantasmas a 0 — y la reparación se partió por TIPO DE FICHERO, no por rama, porque renombrar un README afirma algo que la rama no dice**

> **Serie de ruido #78** (publicación canónica en `agents/trending.md`).

`138-M3` ejecutó la reparación que la 137 nominó: **38 cuerpos retirados y 30 renombrados a su
rama real.** El corpus pasa de **405 a 367 nombres** (de **419 a 380 ficheros**), los directorios
sellados de **396 a 358**, y los **fantasmas `main`/`master` de 36 a 0**.

**Pero el reparto de la 137 no sobrevivió intacto a la medición.** `138-P2` selló *«de los 31
cuerpos única copia, 28 son byte-idénticos al mismo fichero traído de la rama por defecto real»*
y midió **21 de 31** ⇒ **REFUTADA por 3**. Y el desglose, impreso antes de aceptar el número
(`obligación 146`), explica el resultado entero:

| tipo de cuerpo | idéntico | difiere | ausente |
|----------------|----------|---------|---------|
| **concesión** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`) | **14** | 1 | 1 |
| **`README.md`** | 7 | **8** | 0 |

🔑 **8 de las 9 divergencias son READMEs.** Un README cambia entre ramas —es la portada viva del
proyecto—; un fichero de concesión, casi nunca. La nominación 2 de la 137 decía *«ninguna de las
dos clases pierde contenido»*: **eso es falso para los READMEs, y medirlo costó 31 peticiones.**

⇒ `Patrón 282`: **la reparación se parte por TIPO DE FICHERO.** Los 20 idénticos se renombraron
intactos; los **10 restantes se renombraron Y se sustituyó el cuerpo por el que la rama real sirve
de verdad**, para que nombre y contenido digan lo mismo. **Ninguno se renombró a ciegas**, y el
listado de los 10 está en `compose/pasada138_reparacion.json`.

### 🔴 `138-D7` — una partición de dos clases necesitaba una tercera, y lo dijo una colisión

`etalab/transport-profil-netex-fr` tiene archivados **un `README.md` de `main` y otro de `master`**,
y su rama real es **`v2.4`**. Ninguno de los dos tenía hermano bajo `v2.4`, así que **la 137 clasificó
los dos como «única copia»** — y los dos renombran **al mismo nombre**. El segundo colisionó.

**La reparación se negó a sobrescribir y lo imprimió**, que es lo que había que hacer. Resuelto
después comprobando que los dos cuerpos eran byte-idénticos entre sí: el sobrante es un **fantasma
sobrevenido** y se borró. 🔑 **El reparto fantasma/única-copia se calcula POR ENTRADA contra el
corpus ORIGINAL y nunca pregunta si dos entradas CONVERGEN en el mismo destino.** 1 de 31 convergía.

🔴 **Y una corrección a mi propio primer diagnóstico, porque quedó escrita en el instrumento antes
de medirla:** lo atribuí a filas duplicadas en `mal_archivados` y **es falso — los 65 triples son
distintos.** La colisión es convergencia, no duplicación.

### 🥇 Los cinco slugs «irrecuperables» nunca lo fueron: estaban SIN PROBAR

La 137 declaró **5 de 221 slugs irrecuperables** porque la regla es *no partas `owner_repo` por el
`_`, recupera el slug de las URL ya publicadas* — **correcta como regla, aplicada como condición de
parada.** Tres de esos cinco tenían pareja `main`/`master` y bloqueaban la reparación.

**Una sonda de `git ls-remote --symref` por repositorio resolvió los tres:**

| slug candidato | rama por defecto REAL | su cuerpo `__master__` |
|----------------|-----------------------|------------------------|
| [`KXHXK/fieldpilot`](https://github.com/KXHXK/fieldpilot) | `main` | fantasma byte-idéntico ⇒ borrado |
| [`SebaVarshini/AI_Travel_Itinerary`](https://github.com/SebaVarshini/AI_Travel_Itinerary) | `main` | fantasma byte-idéntico ⇒ borrado |
| [`poznan-ai-transit/ztm-mcp-server`](https://github.com/poznan-ai-transit/ztm-mcp-server) | `main` | fantasma byte-idéntico ⇒ borrado |

⇒ **`obligación 147`: un slug candidato se PRUEBA contra la red; nunca se adivina y nunca se declara
irrecuperable sin una sonda.** Cuesta una llamada. Lo declarado cuatro pasadas seguidas se cerró con tres.

### 🔧 Y `denominadores.py` gritó, que es exactamente para lo que la 137 lo construyó

Al cambiar el corpus, el instrumento de consistencia **falló ruidosamente**: comparaba el recuento
vivo contra el valor **congelado** de la 135 (36 fantasmas sobre 396 nombres). **No se silenció.**
Se atribuyó el delta fichero a fichero —**34 fantasmas + 3 tardíos + 1 sobrevenido = 38 retirados,
396 − 38 = 358**— se selló el denominador nuevo en `compose/pasada138_denominador.json` conservando
el de la 135 **como historia**, y el instrumento vuelve a decir `CONSISTENCIA: OK`.


## 2026-12-30 — pasada 137: 🥇🥇 **La rama por defecto de 16 repositorios de esta KB es `develop`, `dev-2.x` o `next`, y la licencia que el estudio usaría se leyó de `main` o de `master`, que no es donde el proyecto vive**

> **Serie de ruido #77** (publicación canónica en `agents/trending.md`).

`137-P4` resolvió **216 de 221 slugs** con `git ls-remote --symref` (**0 sin resolver** de los 216;
5 no tienen slug recuperable y se declaran, no se adivinan). **Predicción sellada: 30 cuerpos mal
archivados. Medido: 65. Bar [15, 60] ⇒ REFUTADA por 5.**

**El reparto real de ramas por defecto sobre los 216:** `main` **133** · `master` **58** ·
`develop` **11** · `19.0` 2 · `dev-2.x` 2 · `dev` 2 · `design-consid-multiversion` 2 ·
`python-port` 1 · `v2.4` 1 · `developMain` 1 · `next` 1 · `20.0` 1 · `beta` 1.
🔑 **`main`+`master` sólo cubren 191 de 216: 25 repositorios (11,6 %) tienen por defecto otra cosa**,
y esta KB ha estado archivando sus cuerpos bajo los dos nombres que conoce.

### Los 65, partidos en dos clases que NO tienen la misma consecuencia

| clase | n | qué significa | qué hacer |
|-------|---|---------------|-----------|
| **A — duplicado fantasma** | **34** | existe el hermano del MISMO fichero bajo la rama real. Es el fantasma del alias de `raw` que la 135 midió, ahora **con su rama real nombrada una a una** | borrar el fantasma; **no se pierde contenido** |
| **B — única copia, MAL NOMBRADA** | **31** | **no hay hermano**: el cuerpo es real, lo sirvió el alias, y lleva impresa una rama que **no lo sirve** | **renombrar**; tampoco se pierde contenido |

🔴 **La clase B es la que importa, porque en 16 de sus 31 la rama real no es `main` ni `master`:**

| repo | archivada | rama REAL | cuerpos afectados |
|------|-----------|-----------|-------------------|
| [`medusajs/medusa`](https://github.com/medusajs/medusa) | `master` | **`develop`** | `LICENSE`, `README.md` |
| [`openimis/openimis-be_py`](https://github.com/openimis/openimis-be_py) | `main` | **`develop`** | `LICENSE.md`, `README.md` |
| [`openimis/openimis-fe_js`](https://github.com/openimis/openimis-fe_js) | `main` | **`develop`** | `LICENSE.md`, `README.md` |
| [`openimis/openimis-dist_dkr`](https://github.com/openimis/openimis-dist_dkr) | `main` | **`develop`** | `LICENSE.md`, `README.md` |
| [`ushahidi/platform`](https://github.com/ushahidi/platform) | `main` | **`develop`** | `LICENSE.md`, `README.md` |
| [`openscope/openscope`](https://github.com/openscope/openscope) | `master` | **`develop`** | `LICENSE.md`, `README.md` |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `master` | **`develop`** | `LICENSE.md`, `README.md` |
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) | `main` | **`develop`** | `LICENSE` |
| [`bis-med-it/pysdmx`](https://github.com/bis-med-it/pysdmx) | `main` | **`develop`** | `LICENSE` |
| [`OpenTripPlanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | `master` | **`dev-2.x`** | `LICENSE`, `README.md` |
| [`novuhq/novu`](https://github.com/novuhq/novu) | `main` | **`next`** | `LICENSE`, `README.md` |
| [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | `master` | **`dev`** | `COPYING`, `LICENSE`, `README.md` |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `master` | **`20.0`** | `README.md` |
| [`oijauregui/ehdsimaging-r4`](https://github.com/oijauregui/ehdsimaging-r4) | `master` | **`design-consid-multiversion`** | `LICENSE` |
| [`oijauregui/ehdsimaging-r5`](https://github.com/oijauregui/ehdsimaging-r5) | `master` | **`design-consid-multiversion`** | `LICENSE` |
| [`egite/E-s-VRS-Database-Updater`](https://github.com/egite/E-s-VRS-Database-Updater) | `master` | **`python-port`** | `LICENSE.txt` |
| [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) | `main` | **`v2.4`** | `README.md` |

🔑 **Lo que esto cambia para un estudio:** la licencia de `medusajs/medusa`, de los tres `openimis`,
de `ushahidi/platform` y de `wiedehopf/readsb` se leyó de una rama **que no es la por defecto del
proyecto**. El alias de `raw` devuelve 200 igualmente —la 136 ya midió que **un 200 no prueba que la
rama exista**—, así que **nada en el canal avisa del desfase**. Para una pieza que se va a
facturar, la concesión hay que leerla de la rama que el proyecto declara, y `--symref` es lo que lo
dice. ⇒ `Patrón 281`.

### Y un hallazgo de higiene que ninguna cota pedía

🔴 **`OpenTripPlanner/OpenTripPlanner` y `opentripplanner/OpenTripPlanner` son EL MISMO repositorio
bajo dos prefijos.** Los owners de GitHub **no distinguen mayúsculas**, así que el corpus tiene este
repositorio contado dos veces y las dos entradas resuelven a `dev-2.x`. **Los 221 prefijos son 220
repositorios distintos.** Es la familia de `89-D4` de `retail` (un recuento de contenido duplicado
leído como doble conteo): aquí el doble conteo **sí** es real, y se encontró comparando
`slug.lower()`, no leyendo filas.

---

## 2026-12-30 — pasada 136: 🥇🥇 **El alias de `raw` NO es asimétrico: en un repositorio cuyas ramas son `v2.4` y `v2.5-wip`, `main` y `master` devuelven los DOS un 200, y el corpus guarda dos cuerpos que nombran ramas inexistentes**

> **Serie de ruido #76** (publicación canónica en `agents/trending.md`).

### 1. 🥇🥇 La corrección a `135-D1`, medida sobre un repositorio que la contradice

La 135 publicó que `raw.githubusercontent.com` **sirve `master` como alias de la rama por defecto
y NO sirve `main`**, y lo tituló *«`main` y `master` NO son dos ramas»*. La asimetría se midió
sobre **un** repositorio: `Project-OSRM/osrm-backend`, donde `main` → 404.

Medido hoy sobre [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr),
cuyas ramas reales son `v2.4` (por defecto), `v2.5-wip` y ocho de trabajo —
**ni `main` ni `master` existen**:

| sonda | resultado |
|-------|-----------|
| `main` (no existe) | **200** |
| `master` (no existe) | **200** |
| `v2.4` (la real) | **200** |
| md5 de los dos cuerpos guardados en el corpus | **idéntico** (`fff7b3bb…`) |

⇒ 🔴 **El alias cubre LOS DOS nombres.** La asimetría de la 135 era real en su repositorio y
**se generalizó de una sola medición**. Lo que sí se sostiene, y es lo que importa:
**un 200 en `main` o en `master` no es prueba de que esa rama exista, y el nombre de un fichero del
corpus no es prueba de nada.** Este repositorio aporta **2 cuerpos cuyos dos nombres de fichero
nombran ramas que no existen**.

### 2. 🥇🥇 Una sonda en vez de dos: `ls-remote --symref` resuelve 70 de 70

La nominación 2 pedía resolver la rama por defecto con **una** petición. Medido:

| medida | resultado |
|--------|-----------|
| repos sondeados con `git ls-remote --symref <url> HEAD` | **70** |
| resueltos con **UNA** sonda | **70 de 70 (100 %)** |
| sin resolver | **0** |
| acuerdo con la 135 sobre los guardados con par (`master` no es el defecto) | **37 de 37 (100 %)** |

**La mitad de peticiones y el doble de verdad**, tal cual lo nominó la 135.

### 3. 🔴 Y lo que la enumeración `{main, master}` no puede ver: el 7,1 %

| rama por defecto | repos de 70 |
|------------------|-------------|
| `main` | 54 |
| `master` | **11** |
| `develop` | 2 |
| `19.0` | 2 |
| `v2.4` | 1 |

**5 de 70 (7,1 %) tienen por defecto una rama que no es ninguna de las dos** que esta KB lleva
pasadas barriendo. Y **4 cuerpos commiteados están archivados bajo una rama que NO es la por
defecto de su repositorio**:

| cuerpo | archivado como | rama por defecto real |
|--------|----------------|-----------------------|
| `etalab/transport-profil-netex-fr` `README.md` | `__main__` **y** `__master__` | **`v2.4`** |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) `LICENSE.md`, `README.md` | `__master__` | **`develop`** |

🔑 **Es una clase de fantasma que la 135 no podía ver**, porque resolvió los suyos preguntando
«¿existe `master`?» y no «¿cuál es el defecto?».

🔴 **Y el matiz honesto sobre `master`: no está muerto.** La 135 midió `master_real = 0` y era
cierto **de los 41 repos guardados con par**. Sobre los 70 de esta muestra, **11 tienen `master`
como rama por defecto de verdad**. La afirmación era correcta y su titular se lee más ancho de lo
que se midió.

### 4. El corpus, reconciliado a cero

Dos instrumentos commiteados por la **misma** pasada publicaban dos corpus y nada los reconciliaba.
Atribuido fichero a fichero:

| definición | nombres | fantasmas | objetos reales |
|------------|---------|-----------|----------------|
| **SELLADA** (`denominadores.py`, excluye `pasada135_cuerpos`) | 396 | 36 | **360** |
| **ANCHA** (`fantasmas.py`, los 6 directorios) | 405 | 36 | **369** |
| delta | **+9** | **0** | **+9** |

**Los 9 son exactamente los cuerpos que trajo la 135** y están nombrados uno a uno en
`pasada136_corpus.json`. **Las dos cifras son correctas y miden poblaciones distintas: 0 sin
explicar.**

🔴 **Pero `pasada135_fantasmas.json` dice `nombres_corpus: 415` y `cuerpos_fantasma: 46`, y ese
estado NO existe en ningún commit** — ni en el de la propia 135 (419 ficheros / 405 nombres) ni en
`HEAD`. Los **10** que sobran son los gemelos `__master__` de los 5 repos que la 135 trajo: los
**creó, los contó y acertó al no commitearlos**, porque eran los fantasmas que acababa de
descubrir. **Aquí se cancelan (415−46 = 405−36 = 369) y por eso no hizo daño; en general no se
cancelan.** ⇒ `obligación 127`: **un JSON de denominadores es una foto del árbol de trabajo a mitad
de pasada salvo que se recuente después del commit.** Y la comprobación `CONSISTENCIA: OK` de
`denominadores.py` no lo vio porque sólo compara `396 − 36 = 360` consigo misma: **una comprobación
de consistencia que no cruza los dos instrumentos no es una comprobación de consistencia.**

## 2026-12-30 — pasada 135: 🥇🥇 **`main` y `master` NO son dos ramas: `raw` sirve `master` como ALIAS de la rama por defecto aunque no exista, y 36 de los 396 cuerpos de este corpus son el MISMO objeto contado dos veces**

> **Serie de ruido #75** (publicación canónica en `agents/trending.md`).

### 1. 🥇🥇 El alias es ASIMÉTRICO, y eso es lo que lo hizo invisible nueve pasadas

Esta KB lleva pasadas barriendo grafías de fichero **«× 2 ramas (`main`, `master`)»**. Medido hoy:

| sonda | resultado |
|-------|-----------|
| `master` sobre un repo cuya única rama es `main` | **200**, cuerpo **byte-idéntico** al de `main` |
| `main` sobre un repo cuya única rama es `master` (`Project-OSRM/osrm-backend`) | **404** |
| una rama inventada (`noexiste-135`, `refs-basura`) | **404** |

⇒ `raw.githubusercontent.com` **sirve `master` como alias de la rama por defecto y NO sirve `main`
como alias**. No es que acepte cualquier cosa —el control negativo da 404—: acepta
**específicamente `master`**. ⇒ `Patrón 242`.

🔑 **Por eso no se veía:** el control que cualquiera habría corrido (`¿sirve raw una rama
inventada?`) **pasa**. Hace falta la pregunta exacta — *¿existe `master` en ESTE repositorio?*— y
esa sólo la contesta `ls-remote`, que es el canal que el barrido no usaba.

### 2. Los 36 cuerpos fantasma, y por qué NO es el error de `89-D4`

`compose/pasada135_fantasmas.py` cruza el corpus consigo mismo:

- **36 pares `(repo, fichero)`** del corpus sellado están archivados bajo `__main__` **y**
  `__master__`, y los **36 son byte-idénticos**.
- De los **41 repositorios** implicados (contando el barrido de esta pasada), **`master` NO EXISTE
  en 41 de 41 — el 100 %**. Casos con dos ramas reales de contenido idéntico: **0**.
- ⇒ **396 nombres ⇒ 360 objetos distintos reales.** El denominador central de esta KB está
  **inflado exactamente un 10,0 %**.

🔴 **La identidad de bytes NO habría bastado, y aquí está la diferencia con `89-D4` de `retail`**,
donde un recuento de contenido duplicado se publicó como doble recuento y se pasó **17×**: allí el
cuerpo más repetido era el texto **verbatim de la GPL-3.0**, enviado por 45 repositorios
distintos — **45 concesiones reales, no una contada 45 veces**. Aquí la agrupación es por
**`(owner_repo, FICHERO)`** —mismo repositorio, mismo nombre de fichero— y queda **una sola
pregunta** que decide: *¿existe la rama?* **Se contestó con `ls-remote`, repo por repo, antes de
llamarlo duplicado.**

### 3. 🔴 Y el instrumento de esta pasada cometió el mismo defecto que descubrió

`compose/pasada135_fetch.sh`, en su primera versión, barrió `main` **y** `master`: de los **21
cuerpos** que trajo, **11 eran fantasmas creados por mí**, en el mismo barrido que servía para
encontrar el problema. Se corrigió —el script resuelve ahora la rama por defecto con
`ls-remote --symref` y sonda **una sola**— y se borraron los 11. 🔑 **Queda escrito porque es el
dato más útil del hallazgo: el defecto no es una torpeza de una pasada vieja, es lo que hace
cualquiera que escriba este bucle sin hacer antes la pregunta de la rama.**

### 4. La rama por defecto no siempre se llama `main` ni `master`

`moizkamran/ExcursioX` tiene **53 ramas** y la suya por defecto es **`developMain`**. Un barrido de
dos nombres fijos no la habría tocado nunca; la encontró `ls-remote --symref`. ⇒ **Resolver la
rama por defecto no es una optimización para ahorrar peticiones: es la diferencia entre sondar el
repositorio y sondar otra cosa.** (Y a la mitad de las peticiones: 11 grafías × 1 rama en vez de
× 2.)

### 5. Los repos re-verificados esta pasada, con la rama resuelta

| repo | rama por defecto | grafía que respondió | concesión LEÍDA | estrellas | último push |
|------|------------------|----------------------|-----------------|-----------|-------------|
| [LetsFG/LetsFG](https://github.com/LetsFG/LetsFG) | `main` | `LICENSE` | **MIT** (3 canales de acuerdo) | 2358 | 2026-12-27 |
| [borski/travel-hacking-toolkit](https://github.com/borski/travel-hacking-toolkit) | `main` | `LICENSE` | **MIT** | 1153 | 2026-12-28 |
| [Azure-Samples/azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents) | `main` | `LICENSE.md` | **MIT** | 487 | **2026-12-30** |
| [IamWarlock/opentravel-crm](https://github.com/IamWarlock/opentravel-crm) | `main` | `LICENSE` | **MIT** | 1 | 2026-12-08 |
| [cgarza880615/erp-agencia-viajes](https://github.com/cgarza880615/erp-agencia-viajes) | `main` | `LICENSE.md` | 🔴 **PolyForm Noncommercial 1.0.0** | 2 | 2026-09-27 |
| [moizkamran/ExcursioX](https://github.com/moizkamran/ExcursioX) | **`developMain`** | **ninguna (11 grafías)** | 🔴 **NINGUNA — el README enlaza a un `LICENSE` que da 404** | 22 | **2024-03-11** |

## 2026-12-30 — pasada 134: 🥇🥇 **El aviso corto de la FSF pasa a conceder en los 8 repositorios, y el que se resistía fallaba por un ESPACIO LITERAL escrito dentro del arreglo del salto de línea**

> **Serie de ruido #74** (publicación canónica en `agents/trending.md`).
> Medido con `compose/pasada134_tabla.py` y `compose/lector_concesion_v6.py`. **Cero red.**
> Sobre sellado en `5ab7595` antes de la primera búsqueda. Los **cinco** controles del lector se
> imprimen en cada corrida y pasan.

### `134-P2` — los 8 del aviso corto, antes y después

| Repositorio | Cuerpos en el corpus | v5 concedía | v6 concede | Familia nombrada |
|---|---|---|---|---|
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | 5 | ❌ | ✅ | `LGPL` |
| [`ushahidi/platform`](https://github.com/ushahidi/platform) | 2 | ❌ | ✅ | `AGPL-3.0` |
| [`TaskarCenterAtUW/AccessMap`](https://github.com/TaskarCenterAtUW/AccessMap) | 2 | ❌ | ✅ | `GPL` |
| [`hsdn/metar-taf`](https://github.com/hsdn/metar-taf) | 2 | ❌ | ✅ | `GPL` |
| [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | 3 | ✅ (ya) | ✅ | `GPL-3.0` |
| [`openimis/openimis-be_py`](https://github.com/openimis/openimis-be_py) | 2 | ❌ | ✅ | 🔴 **ninguna** |
| [`openimis/openimis-dist_dkr`](https://github.com/openimis/openimis-dist_dkr) | 2 | ❌ | ✅ | 🔴 **ninguna** |
| [`openimis/openimis-fe_js`](https://github.com/openimis/openimis-fe_js) | 2 | ❌ | ✅ | 🔴 **ninguna** |

**12 cuerpos pasan a conceder, 0 regresiones sobre los 99** que ya concedían. ⇒ `Patrón 271`
queda cerrado como verbo y **abierto como familia**: `openimis` concede con un texto propio de
1.852 B que **no nombra ninguna familia GNU**, así que es **otra entrada de tabla, no otro
verbo** — justo lo que la nominación 2 de la 133 pedía medir.

🔑 **`mgoberfield/GIFTs` ya concedía antes de este arreglo.** La 133 lo contó entre «8
repositorios que no conceden» porque **uno de sus 3 cuerpos** no concedía. **Repositorio y
cuerpo no son la misma unidad**, y es la familia de `133-D5` otra vez: aquí el error fue
conservador (contar de más), pero el cuerpo y el repositorio siguen mezclándose en los
recuentos de esta KB.

### 🔴 `134-D1` — `132-D1` cometido dentro del arreglo de la familia de `132-D1`

La primera versión del patrón fue:

    is free software[:;,]?\s*(you|it)? ?can (be )?redistribute(d)? it and/or modif(y|ied)

y devolvió **7 de 8**. El que faltaba era OTP, cuyo fichero dice literalmente:

> *«This program is free software: you can redistribute it and/or**\n**modify it under the terms
> of the GNU Lesser General Public License…»*

**Entre «and/or» y «modify» hay un salto de línea y yo había escrito un espacio.** La 132
arregló esta misma familia **añadiendo** `re.S` a un patrón; aquí la cometí **dentro del arreglo
de esa misma familia**. Corregido con `\s+` en todo blanco del patrón, y añadido un **quinto
control** que es el cuerpo REAL de OTP **con su salto de línea donde lo tiene el fichero**.

🔴 **`134-D6`, del mismo nido:** mi control `CTRL_FSF` lo escribí a partir de la primera línea
real de `wiedehopf/readsb` **más texto que inventé yo**, y el texto inventado traía *«the GNU
General Public License»* desplegado. **El fichero real de readsb no lo deletrea en ningún
sitio** (dice *«the GPL, v3»*), así que **mi control era más fácil que el caso real** y habría
dado por bueno un lector que con readsb falla. ⇒ *un control escrito a partir de un fichero real
pero completado a mano deja de ser ese fichero.*

### 🔴 `134-D3` — entre un NOMBRE y su VERSIÓN el blanco NO puede cruzar la línea, y le costó a `odoo/odoo`

El lector por articulado (`134-M2`) reconocía abreviaturas con `\s*` entre el nombre y el número
de versión. En el texto de la **LGPL-3.0** eso cruza un salto de párrafo:

> *«…without being bound by section 3 of the GNU GPL.**\n\n**  2. Conveying Modified Versions.»*

y el **número de SECCIÓN «2.» se leyó como número de VERSIÓN** ⇒ **`odoo/odoo` salía
`GPL-2.0`**. 🔴 **Odoo es la fila más cargada de consecuencia de toda esta KB**: lo que esta KB
publica de Odoo es *«LGPL-3.0 significa que los módulos propietarios SÍ están permitidos»*, y
leerlo como GPL-2.0 **invierte esa recomendación entera**. Contradicciones **10 → 5** al exigir
adyacencia. ⇒ `Patrón 275`: **entre las palabras de una frase el blanco es libre; entre un
nombre y su número de versión tiene que ser adyacente.** 🔑 **La 132 arregló un patrón HACIÉNDOLE
cruzar el salto de línea y la 134 arregla otro IMPIDIÉNDOSELO: la regla no es «cruzar» ni «no
cruzar», es qué relación une a las dos piezas.**

### El canal de repositorios de esta pasada, con sus controles

**Control positivo y negativo en la misma corrida y con la misma sintaxis** (`132-D2`): las
consultas **globales** devolvieron 7 repositorios verificables (positivo: hay señal) y el canal
**regional** devolvió **0 publicables** (`134-P7`, **vigésima** saturación consecutiva). **Por
eso el 0 regional significa algo.** Lo que no produjo: **ni una fila nueva** — los 7 verificados
ya estaban publicados (`134-P6` **REFUTADA a 0**). Detalle en `agents/top.md`.

## 2026-12-30 — pasada 133: 🥇🥇 **Una extensión en MAYÚSCULAS dejó a OSRM publicado como «sin licencia» tras 30 sondas, y ocho repositorios conceden con el aviso corto que redacta la propia FSF**

> Medido con `compose/pasada133_concesiones.py` (red) y `compose/pasada133_gpl_corto.py` (cero red).
> Sobre sellado en `8bfe2e5` antes de la primera búsqueda. Controles del lector impresos y pasando.

### Un tercio de las filas «sin concesión» de esta KB estaban mal

`133-P1` pedía **≥ 5** y midió **51 de 151 repositorios (33,8 %)**. Población enumerada antes de
sellar: **289 filas publicadas** con marcador de no-concesión **y** slug ⇒ **151 slugs distintos**.

| Infra / plataforma recuperada | Licencia leída del fichero | Qué es |
|---|---|---|
| [`valhalla/valhalla`](https://github.com/valhalla/valhalla) | **MIT** | motor de ruteo multimodal |
| [`openmrs/openmrs-core`](https://github.com/openmrs/openmrs-core) | **MPL-2.0** | núcleo OpenMRS |
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | **GPL-3.0** (35.150 B) | motor de ruteo sobre OSM |
| [`motis-project/motis`](https://github.com/motis-project/motis) | **MIT** (1.070 B) | planificador multimodal |
| [`openmobilityfoundation/mobility-data-specification`](https://github.com/openmobilityfoundation/mobility-data-specification) | **CC-BY-4.0** | especificación MDS |
| [`schwehr/libais`](https://github.com/schwehr/libais) | **Apache-2.0** | decodificador AIS |
| [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) | **GPL-3.0** | receptor ADS-B |
| [`aixm/browser`](https://github.com/aixm/browser) | **BSD-3** (1.700 B) | navegador de esquema AIXM |

**`aixm/browser` es el caso de `133-P2`:** sólo se lee como concesión **con `re.S`**. Con `phpvms`
de la 132 son **dos instancias, las dos BSD-3**. 🔴 **Sellé «predigo 0» y salió 1: la cota es
ACIERTO y mi predicción fue errónea. Se puntúa el resultado.**

### 🥇🥇 `LICENSE.TXT` — la grafía número 16

[`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend), motor de ruteo de
referencia, se publicaba como **sin concesión localizable** tras **15 grafías × 2 ramas**.

| sonda | código |
|---|---|
| `master/LICENSE.TXT` | **200** ✅ |
| `master/LICENSE.txt` | 404 |
| `main/LICENSE.TXT` · `master/COPYING.TXT` · `master/LICENCE.TXT` · `master/License.txt` | 404 |

🔑 **`raw.githubusercontent.com` distingue mayúsculas y las 15 grafías variaban el NOMBRE, nunca la
EXTENSIÓN.** Y el fichero recuperado es un **BSD de 1.297 B sin línea de título**, así que entra
directo en la clase «concede sin familia». **Encontrarlo no termina el trabajo; nombrarlo sí.**
⇒ `Patrón 270`.

### 🥇🥇 Ocho repositorios con el aviso corto de la FSF archivados como PUNTERO

`opentripplanner/OpenTripPlanner` trae un `LICENSE` de 2.195 B con el texto literal de *«How to
Apply These Terms»*: **eso concede**. La tabla de verbos del lector sólo tiene el articulado
íntegro. **12 cuerpos = 8 repositorios distintos:**

| Repositorio | Familia que nombra | Bytes |
|---|---|---|
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | LGPL | 2.195 |
| [`ushahidi/platform`](https://github.com/ushahidi/platform) | AGPL-3.0 | 2.382 |
| [`TaskarCenterAtUW/AccessMap`](https://github.com/TaskarCenterAtUW/AccessMap) | GPL | 698 |
| [`hsdn/metar-taf`](https://github.com/hsdn/metar-taf) | GPL | 731 |
| [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | GPL | 711 |
| [`openimis/openimis-be_py`](https://github.com/openimis/openimis-be_py) | ninguna | 1.852 |
| [`openimis/openimis-dist_dkr`](https://github.com/openimis/openimis-dist_dkr) | ninguna | 1.852 |
| [`openimis/openimis-fe_js`](https://github.com/openimis/openimis-fe_js) | ninguna | 1.852 |

🔴 **Ocho contra el uno del salto de línea de la 132: la clase es OCHO VECES mayor que la que ya se
arregló.** ⇒ `Patrón 271`.
🔴 **`133-D5`, contabilidad mía: «12 cuerpos» NO son 12 repositorios.** OTP aparece **cuatro veces**
porque el corpus guarda el mismo objeto bajo **tres convenciones de nombre** —`owner_repo__rama__fichero`,
`owner_repo_fichero` y una **variante de caja en el owner**— y `hsdn/metar-taf` dos (LICENSE+README).
**Publicar 12 como repositorios habría inflado el hallazgo un 50 %.**

### Lo que sigue SIN concesión localizable tras releerlo

**100 de los 151.** 🔴 **Esa cifra sale de la rejilla de 15 grafías, que esta misma pasada acaba de
demostrar incompleta: es un TECHO, no un recuento.** Los cuatro que se nombran abajo sí se
re-probaron con la rejilla **extendida a 20 grafías × 2 ramas** (añadiendo `LICENSE.TXT`,
`LICENSE.MD`, `LICENCE.TXT`, `COPYING.TXT`, `README.MD`) y **siguen sin devolver nada**:
[`planarnetwork/raptor`](https://github.com/planarnetwork/raptor) (122★),
[`planarnetwork/gb-transit`](https://github.com/planarnetwork/gb-transit),
[`public-transport/transitous`](https://github.com/public-transport/transitous),
[`yealexchen/flyai`](https://github.com/yealexchen/flyai). 🔴 **De `flyai`, una búsqueda de esta
misma pasada afirmaba «MIT»: el fichero no lo dice en 30 sondas.** **Tercero asertando contra
fichero leído: gana el fichero** (`132`).

## 2026-12-30 — pasada 132: 🥇🥇 **El residuo `familia: None` de esta KB está explicado al 100 % y NO contiene ni un solo fallo de clasificación: 2 son el propio conjunto de validación y 7 no son concesiones**

> Verificado con `compose/pasada132_p2p3.py` y `compose/pasada132_censo.py`. **Cero red: todos los
> cuerpos estaban cacheados.** Las cotas se sellaron en `36b9374` antes de medir.

### El censo que cambió la pregunta

La nominación 2 de la pasada 131 ordenaba aplicar `familia_v5()` al corpus y advertía —con razón—
que *«el denominador honesto son los 81 cuerpos cacheados de 63 repositorios»*. **Contado antes de
sellar, el denominador real es todavía otro:**

| magnitud | medida |
|---|---|
| cuerpos cacheados | **81**, de **63** repositorios |
| con `familia = None` bajo el lector de producción | **9**, de **8** repositorios |
| **de esas 9, que son TEXTOS CANÓNICOS DE SPDX duplicados en el corpus** | 🔴 **2** |
| población **FUERA DE MUESTRA** | **7** |

🥇 **Las dos son `text_BSD-3-Clause.txt` y `text_Unlicense.txt`: exactamente dos de los tres textos
sobre los que `131-P2` validó `familia_v5()`.** 🔑 **Medir el «delta de `v5` sobre el corpus» con
esas dos dentro habría dado «2 de 9 recuperadas» con toda la apariencia de un hallazgo, cuando es
un instrumento puntuándose contra su propio conjunto de validación.** ⇒ `Patrón 267`.

### El desglose completo de las 9, leyendo cada cuerpo

🔴 **Determinado abriendo el fichero, NO deduciéndolo de su nombre** (la cota lo exigía así).

| cuerpo | B | ¿qué es realmente? | ¿concede? |
|---|---|---|---|
| `spdx…text_BSD-3-Clause.txt` | 1.460 | texto canónico de SPDX (conjunto de validación) | ✅ sí |
| `spdx…text_Unlicense.txt` | 1.211 | texto canónico de SPDX (conjunto de validación) | ✅ sí |
| `HL7/davinci-pas` `LICENSE` | 167 | 🔴 **PUNTERO**: *«licensed under the terms of HL7's FHIR license»* + URL | **no** |
| `HL7/fhir-ips` `LICENSE` | 167 | 🔴 **el MISMO fichero, byte a byte** | **no** |
| `odoo/odoo@20.0` `COPYRIGHT` | 433 | aviso de PROCEDENCIA que remite a otros ficheros | **no** |
| `GIScience/openrouteservice` `README.md` | 8.358 | README; sólo un **badge** de shields.io | **no** |
| `Project-OSRM/osrm-backend` `README.md` | 10.639 | README; **no menciona licencia en absoluto** | **no** |
| `motis-project/motis` `README.md` | 5.806 | README; **no menciona licencia en absoluto** | **no** |
| `opentripplanner/OpenTripPlanner` `README.md` | 4.462 | README; **no menciona licencia en absoluto** | **no** |

**`132-P3` pedía ≥ 4 sin concesión alguna. Son 7 de 9** — y con el arreglo `re.S` ya aplicado,
para que nadie pueda decir que es el fallo del salto de línea disfrazado.

🥇 **Tres de los cuatro README no mencionan la palabra «licencia» ni una vez**, y aun así están
archivados como «cuerpos de licencia» de los que esta KB concluía `familia: None`. 🔑 **Es la
lección que `retail` compró en su pasada 89 —*el residuo es un problema de PERTENENCIA al corpus,
no de clasificación*— y aquí se cumple al 100 %: cero de las 9 celdas es un fallo del
clasificador.** Las dos que conceden son textos canónicos; las siete que no, no son concesiones.

### 🔑 Los dos ficheros de HL7 son el mismo fichero, y nombran una licencia que no otorgan

```
Copyright (c) 2017, HL7
This document is licensed under the terms of HL7's FHIR license.
http://hl7.org/fhir/license.html
Creative Commons "No Rights Reserved" (CC0)
```

**167 bytes, idénticos en `davinci-pas` y en `fhir-ips`.** El fichero **nombra CC0** pero no lo
otorga: remite a una página externa. 🔴 **Un clasificador ingenuo que buscara la cadena «CC0»
devolvería `CC0` con total confianza, y estaría leyendo una REFERENCIA como si fuera una
CONCESIÓN.** El lector hace lo correcto —se niega a llamarlo concesión— y por eso cae en el
residuo. ⇒ **el residuo contiene aciertos del lector archivados como si fueran fallos.**
**Y el riesgo operativo real es que la licencia efectiva vive detrás de una URL de 2017.**

### `phpvms/phpvms` — el repositorio que destapó el fallo del lector

| Repo | Licencia (leída del fichero) | ★ | Creado | Último push | Qué es |
|---|---|---|---|---|---|
| [`phpvms/phpvms`](https://github.com/phpvms/phpvms) | **BSD-3-Clause** ✅ leída (vía cláusula de no-endoso) | 204 | 2017-06-07 | 2026-12-30 | gestión de **aerolíneas virtuales** |

🔴 **No se promueve a `agents/top.md` ni a `repos/foundations.md`, y la razón se dice entera:
`phpvms` gestiona aerolíneas VIRTUALES —comunidad de simulación de vuelo—, no operación aérea
real.** Tiene 204★, nueve años de historia y push de hoy; es software serio **de otro dominio**.
Se publica aquí porque **es el fichero que destapó `132-D1`**, no porque sea una base de viaje.
🔑 **Es el mismo criterio que dejó fuera a los tres agentes genéricos: dominio primero, licencia
después.**

### Dos repositorios de transporte REALMENTE sin concesión localizable

Barridos **15 grafías × 2 ramas** (`LICENSE`, `LICENCE` británico, `COPYING`, `LICENSE-MIT`, …:
la lección de `89-D9`), y además leído el README:

| Repo | ★ | Qué es | Veredicto |
|---|---|---|---|
| [`planarnetwork/raptor`](https://github.com/planarnetwork/raptor) | 122 | implementación del algoritmo RAPTOR de transporte público | 🔴 **SIN CONCESIÓN** en 30 sondas |
| [`planarnetwork/gb-transit`](https://github.com/planarnetwork/gb-transit) | 40 | importación de feeds DTD y conversión a GTFS (GB) | 🔴 **SIN CONCESIÓN** en 30 sondas |

🔑 **`raptor` con 122★ es justo el repositorio que un estudio apurado copiaría para la capa de
ruteo multimodal**, y no hay licencia que compatibilizar: **no hay licencia.** El campo `license`
de la API dice `null` para ambos, **y aquí coincide con la lectura del fichero** — se deja
constancia porque esta KB lleva varias pasadas midiéndolo fallar, y un acierto del canal también
es dato.

---
## 2026-12-30 — pasada 131: 🥇🥇 **Ninguna celda de esta KB publica un sha256: publican un PREFIJO de 12 hex. El prefijo verifica — y «13 con huella / 7 sin» era 15 y 5**

> **Serie de ruido #71** (publicación canónica en `agents/trending.md`).
> Instrumento: `compose/pasada131_unidad.py`. **Cero red.**

**`131-P3` REFUTADA por su propia unidad, que es justo lo que el sobre se puso como trampa.**
La nominación 4 heredó de la 130 un *«13 celdas normalizables y 7 sin huella»*. Contado hoy sobre
los **ocho ficheros de contenido**:

| Unidad | `7.047` cuenta |
|---|---|
| ocurrencias | **48** |
| líneas | **48** |
| **celdas de tabla** | **20** ✅ (la unidad «celda» SÍ reproduce) |
| celdas con hex de 12–63 caracteres en su fila | **15** |
| celdas sin hex alguno | **5** |
| **celdas con un `sha256` COMPLETO (64 hex)** | **0** |
| huellas de 64 hex en TODO el texto de los ocho ficheros | **0** |

🔑 **El «20» reproduce exactamente; el «13 / 7» no: es 15 / 5.** Y la causa no es un recuento mal
hecho de la 130, sino **qué se llamó «huella»**: lo que las celdas publican es
**`6d489af62926`, un PREFIJO de 12 hex**, no un `sha256`.

✅ **Y el prefijo VERIFICA.** Calculado esta pasada:
`sha256(CC0-1.0.txt íntegro, 7.048 B)` = `a2010f3434…` — **no casa**;
`sha256(los mismos bytes menos el salto final, 7.047 B)` = **`6d489af6292662d9e36d34ce49423784984a5f6e41d7b58f49b01264df59fa03`** — **casa con el prefijo publicado.**
**La afirmación sustantiva de la 130 es cierta y se reproduce; lo que no se sostiene es la palabra
«huella» aplicada a 12 caracteres, y el reparto 13/7 que de ahí salía.**

🔴 **Las dos huellas de 64 hex que la 130 dijo haber publicado NO están en los ficheros de
contenido: están en su sobre y en su marcador.** Un lector de `agents/top.md` no tiene a mano
ninguna huella completa. ⇒ `Patrón 262`.

🔑 **Séptima pasada consecutiva en la que la UNIDAD decide el número** (`Patrón 244`). Y esta vez la
unidad que faltaba declarar era **el CONJUNTO DE FICHEROS**: el mismo `grep` sobre *todos* los `.md`
del repositorio da **73**, porque suma sobres, marcadores y bloques de pasadas anteriores.
**48 sobre los ocho de contenido, 73 sobre el árbol entero: ningún número está mal, y publicar
cualquiera de los dos sin decir sobre qué se contó es `Patrón 260` otra vez.**

### Repos de infraestructura vistos esta pasada

[`Trip-com-Group/trip-deals-plugin`](https://github.com/Trip-com-Group/trip-deals-plugin)
(**Apache-2.0** por el campo de la API, **646★**, push 2026-12-23) **ya estaba en esta KB** y se
re-confirma vivo: es el repositorio **oficial del grupo Trip.com**, el actor que la prensa de APAC
señala como puntero agentic. 🔴 **Su licencia NO se re-leyó del fichero esta pasada, así que sigue
siendo una ASERCIÓN DE TERCERO** — el campo `license` falló en la 130 sobre un MIT íntegro y sobre
un repo REUSE. **No se promueve a fila verificada hasta leerle el fichero.**

---

## 2026-12-30 — pasada 130: 🥇🥇🥇 **El canal REUSE que la pasada anterior descubrió es un SINGLETON: 97 repositorios, 1.158 peticiones, y sigue habiendo exactamente uno. Y `transitous` no tiene 2 licencias sino 11, con un NO COMERCIAL dentro**

> **Serie de ruido #70** (publicación canónica en `agents/trending.md`).
> Barridos de esta pasada: **97 repositorios × 6 rutas × 2 ramas = 1.158 peticiones** ·
> **24 textos canónicos de SPDX** · **19 grafías** sobre 12 candidatos · **460 ficheros versionados**
> de un clon `--depth 1` de `transitous` (`bb06ab3`).

**`130-P2` es la cota que esta pasada quería acertar y es la que más enseña al caer.** La
nominación 2 de la 129 decía: *«La 128 encontró 21 lecturas malas mirando UNA familia; ésta encontró
una base entera mirando UN canal»* — y de ahí deducía que el canal REUSE estaba lleno. **Medido: no
lo está.** De los **97 repositorios** que esta KB publica con celda de ausencia, barridos contra
`REUSE.toml`, `.reuse/dep5` y cuatro rutas de `LICENSES/` en `main` y `master`, **exactamente 1
sirve un artefacto REUSE, y es `public-transport/transitous`, el que ya estaba declarado.**
**Bar: ≥ 2 nuevos. Medido: 0. REFUTADA.**

🔑 **Y por eso se publica con el denominador delante.** *«No se encontraron más casos»* y *«0 de 97,
en 1.158 peticiones, con las rutas y las ramas escritas»* son la misma frase para un lector
descuidado y **dos hallazgos distintos para un estudio**: el segundo dice que **el canal REUSE no
hace falta en el barrido por defecto de un engagement de `travel`**, y eso es una decisión de
ingeniería que se puede tomar.

### 🥇 Y el singleton resultó ser más grande de lo que la 129 midió

Clonado `transitous` (`--depth 1`, **460 ficheros versionados**) porque **`raw` no sabe listar un
directorio**:

| | La 129 publicó | El clon mide |
|---|---|---|
| Licencias | **2** («datos CC0 y código AGPL») | **11 ficheros en `LICENSES/`** |
| Variante AGPL | sin especificar | **160 de 163 cabeceras SPDX = `-or-later`** (98,2 %); **3 = `-only`** |
| Lo estricto | — | 🔴 **`CC-BY-NC-ND-4.0` está en `LICENSES/`: NO COMERCIAL, SIN DERIVADAS** |

**Las 3 cabeceras `-only` son ficheros `.license` de los LOGOS de tres apps de terceros** (`cartes`,
`traewelling`, `transportia`), **no código**. ⇒ **quien enlace el código de `transitous` hereda
`AGPL-3.0-or-later`**, y eso responde la nominación 4 de la 129 (`130-P4`, **ACIERTO**, cerrada).

🔴 **`130-D3`, el defecto que esta pasada se hace a sí misma: mi barrido probó 4 nombres bajo
`LICENSES/` y hay 11.** Una lista fija de nombres de fichero no es un `ls`. **El 0 de 97 se sostiene**
—ninguno de los 97 sirvió el manifiesto, que no depende de la lista— **pero un repo con sólo
`LICENSES/ISC.txt` se habría contado como ausencia.** ⇒ `Patrón 258`, y nominado.

### Lo que el canal REGIONAL volvió a devolver: nada

`130-P7`, **CONTROL declarado de antemano y EXCLUIDO del marcador**: las 4 consultas regionales
obligadas (North America · EMEA · APAC · LATAM) devolvieron **inteligencia de mercado y 0
repositorios nuevos verificables**. **Decimosexta saturación consecutiva.** 🔑 **El canal GLOBAL, en
cambio, NO está saturado: de él salieron las 7 filas de viaje de `130-P5`, `letsfg/LetsFG` (2.357★)
incluida. Son dos canales, no uno, y llevan dieciséis pasadas mereciendo veredictos distintos.**

## 2026-12-30 — pasada 129: 🥇🥇🥇 **`7.047` y `7.048` eran el mismo cuerpo CC0 y el discriminante es un byte: el salto de línea final. La cifra canónica es 7.048 y lo confirma SPDX**

> **Serie de ruido #69** (publicación canónica en `agents/trending.md`).
> Barridos de esta pasada: **81 cuerpos cacheados** re-medidos con y sin salto final ·
> **15 grafías × `main`** sobre `public-transport/transitous` · **59 ficheros de concesión**
> filtrados por clase para el discriminante de concesión desplazada · **12 candidatos** nuevos.
> **Cero red en `129-P1`, `129-P2` y `129-P4`.**

**`129-P2`, ACIERTO en las dos mitades y en la dirección nombrada.** `128-D6` dejó escrito que esta
KB publica **`7.047 B` (19 veces)** y **`7.048 B` (38 veces)** para el mismo texto, sin resolver cuál
era la convención. Resuelto, sin red:

| Medida | Bytes | `sha12` | Aparece en las celdas de esta KB |
|---|---|---|---|
| Cuerpo **CON** salto de línea final | **7.048** | `a2010f343487` | 38 veces |
| Cuerpo **SIN** salto de línea final | **7.047** | `6d489af62926` | 19 veces |

**Los 16 cuerpos canónicos del caché reproducen LAS DOS huellas**, cada uno, según se les añada o
se les quite el último byte. **Y uno de los 16 es `spdx/license-list-data → text/CC0-1.0.txt`**: la
publicación canónica mide **7.048 B**. 🔑 **Luego `7.048` es la cifra y `7.047` mide un cuerpo
recortado.** ⇒ `Patrón 255`.

✅ **Confirmación cruzada que no se buscaba:** el `LICENSES/CC0-1.0.txt` que `129-P3` encontró en
`public-transport/transitous` mide **7.048 B** y su huella es **`a2010f343487`**. **Dos cotas
independientes, una sin red y otra con ella, aterrizan en el mismo byte.**

**Repos de plataforma verificados esta pasada, con la licencia leída del fichero:**

| Repo | Licencia (leída por bytes) | ★ | `pushed_at` | Qué es, y qué NO |
|---|---|---|---|---|
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | **CC0-1.0** (datos) **+ AGPL-3.0** (código), vía `REUSE.toml` · `LICENSES/CC0-1.0.txt` **7.048 B / `a2010f343487`** | **794** | **2026-12-30** | Agregación GTFS multi-país. 🔴 **La API devuelve `license: null` para este repo** — el síntoma exacto de REUSE |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) | **EPL-2.0** — `LICENSE` **14.197 B**, `sha12 8c349f80764d` | **28.413** | 2026-11-09 | Suite de gestión. 🔴 **El roundup dice «Apache License 2.0» y el fichero dice Eclipse Public License v2.0.** Aquí **la API acertó y la prosa falló** |
| [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **MIT** — `LICENSE` **1.078 B**, `sha12 a76aa4a4405c` | **24.465** | 2026-12-28 | CRM Laravel. La opción permisiva del segmento |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** — `trunk/LICENSE` **11.906 B** | 1.194 | 2026-12-26 | ERP de la ASF. 🔴 **`apache/ofbiz` (805★) lleva sin empujar desde `2020-04-27`: el nombre corto es el repositorio muerto** |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | 🔴 **`PolyForm Noncommercial License 1.0.0`** — `LICENSE` **4.623 B** | 107 | **2026-12-30** | **No es open source.** Se publica como fila **negativa**: es el repo de viaje más vivo de la tabla y **no se puede usar en un engagement** |

🔴 **Y el defecto del lector que esta pasada deja medido y SIN arreglar:**
`lector_concesion_v4.py` declara **NO CONCEDE** sobre el **EPL-2.0 canónico** de Huly, un texto cuya
sección **`2. GRANT OF RIGHTS`** dice *«each Contributor hereby grants Recipient a non-exclusive,
worldwide, royalty-free … license»*. **Es `128-P1b` otra vez, en otra familia:** la 128 añadió el
verbo del CC0 y dio el lector por arreglado; **el agujero sigue abierto para EPL-2.0** (`129-D6`).


## 2026-12-30 — pasada 128: 🥇🥇🥇 **21 de 33 repositorios de datos abiertos que esta KB publica estaban leídos como SIN CONCESIÓN por su propio lector, y el núcleo afectado es el de transporte y aviación**

> **Serie de ruido #68** (publicación canónica en `agents/trending.md`).
> Barridos de esta pasada: **34 cuerpos** por estilo sintáctico · **10 textos canónicos SPDX** como
> controles positivos · **33 repositorios** con celda CC0, a 6 grafías × 2 ramas · **8 repos de
> ruteo** por atribución de extracto de datos. **Cero errores de red en los cuatro.**

🥇🥇🥇 **El barrido completo de los 33, por veredicto:**

| Repositorio | Rama | Bytes | Familia leída | v3 | v4 |
|---|---|---|---|---|---|
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`WSDOT/wzdx.models`](https://github.com/WSDOT/wzdx.models) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`Traewelling/transitous-licenses`](https://github.com/Traewelling/transitous-licenses) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`Traewelling/transitous-wikidata-operator-matching`](https://github.com/Traewelling/transitous-wikidata-operator-matching) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`optgeo/mmx-gtfs`](https://github.com/optgeo/mmx-gtfs) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`itsleeds/openraildata`](https://github.com/itsleeds/openraildata) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`ddoeppner/awesome-one-record`](https://github.com/ddoeppner/awesome-one-record) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`vacationrentalprotocol/vrp-spec`](https://github.com/vacationrentalprotocol/vrp-spec) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`uscensusbureau/us-census-bureau-data-api-mcp`](https://github.com/uscensusbureau/us-census-bureau-data-api-mcp) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`osama-ata/Awesome-AECO`](https://github.com/osama-ata/Awesome-AECO) | main | 7.048 | CC0 | 🔴 NO | ✅ |
| [`egite/E-s-VRS-Database-Updater`](https://github.com/egite/E-s-VRS-Database-Updater) | master | 7.048 | CC0 | 🔴 NO | ✅ |
| [`oijauregui/ehdsimaging-r4`](https://github.com/oijauregui/ehdsimaging-r4) · [`-r5`](https://github.com/oijauregui/ehdsimaging-r5) | master | 7.048 | CC0 | 🔴 NO | ✅ |
| [`MobilityData/awesome-transit`](https://github.com/MobilityData/awesome-transit) | master | 6.974 | CC0 | 🔴 NO | ✅ |
| [`quankiquanki/skytrax-reviews-dataset`](https://github.com/quankiquanki/skytrax-reviews-dataset) | master | 6.556 | CC0 | 🔴 NO | ✅ |
| [`jalbertbowden/usda-aphis-data`](https://github.com/jalbertbowden/usda-aphis-data) | master | 6.555 | CC0 | 🔴 NO | ✅ |
| [`CMSgov/hpt-validator`](https://github.com/CMSgov/hpt-validator) · [`-cli`](https://github.com/CMSgov/hpt-validator-cli) | main | 1.369 | CC0 (1ª persona) | 🔴 NO | ✅ |
| [`y8y-hq/llms-txt-for-hotels`](https://github.com/y8y-hq/llms-txt-for-hotels) | main | 181 | CC0 (corto) | 🔴 NO | ✅ |
| [`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs) | main | 11.357 | **Apache-2.0** | ✅ | ✅ |
| [`gtfs-zone/gtfs-zone-feed-list`](https://github.com/gtfs-zone/gtfs-zone-feed-list) | main | 34.523 | **AGPL-3.0** | ✅ | ✅ |
| 🔴 [`HL7/davinci-pas`](https://github.com/HL7/davinci-pas) · [`HL7/fhir-ips`](https://github.com/HL7/fhir-ips) | master | 167 | — (**puntero**) | NO | **NO, y es correcto** |
| 🔴 [`legalize-dev/legalize-eu`](https://github.com/legalize-dev/legalize-eu) | main | 768 | MIT **de otro repo** | NO | **NO, y es correcto** |

**Sin fichero en 6 grafías × 2 ramas (7):** `CMSgov/hospital-price-transparency`, `HL7/fhir-bfdr`,
`HL7/fhir-mdi-ig`, `HL7/vrdr`, `public-transport/transitous`, `dr-aw-med/aeromedical-fhir-site`,
`YONHKAN11/child-abduction-family-law-research`. 🔴 **`public-transport/transitous` es una base que
esta KB recomienda y lleva 7 grafías sin concesión localizable: declarado, no concluido** — 6
grafías no son 15, y esta KB ya aprendió esa lección en `retail` (`LICENCE` británica, `COPYING`).

🥇 **`128-P2` — el inventario B, construido por fin sobre el DATO:** de 8 repos de ruteo,
**7 nombran de qué extracto se alimentan y UNO nombra su licencia.**

| Repo | Extracto nombrado | Licencia del extracto |
|---|---|---|
| [`valhalla/valhalla`](https://github.com/valhalla/valhalla) | OpenStreetMap, Nominatim | ✅ **ODbL** + `openstreetmap.org/copyright` |
| [`komoot/photon`](https://github.com/komoot/photon) | OpenStreetMap, Nominatim | 🔴 ninguna |
| [`Project-OSRM/osrm-backend`](https://github.com/Project-OSRM/osrm-backend) | OpenStreetMap, Geofabrik | 🔴 ninguna |
| [`motis-project/motis`](https://github.com/motis-project/motis) | OpenStreetMap, Geofabrik, GTFS | 🔴 ninguna |
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | OpenStreetMap | 🔴 ninguna |
| [`headwaymaps/headway`](https://github.com/headwaymaps/headway) | OpenStreetMap | 🔴 ninguna |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | OpenStreetMap, GTFS | 🔴 ninguna |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | — | 🔴 **sin README en 3 ramas** |

🔑 **Asimetría, no ausencia: el dato se cita siempre (7 de 7) y su concesión casi nunca (1 de 7).**
**La obligación ODbL no está ausente del ecosistema: está ausente del repositorio que la hereda**, y
por eso `Receta P127-1` salía vacía por construcción. ⇒ `Receta P128-2`.


## 2026-12-30 — pasada 127: 🥇🥇🥇 **Una base que esta KB recomienda publica su código y sus datos bajo licencias distintas, y la tabla sólo tiene una; y `Patrón 234`, aplazado tres pasadas, se barre y se retira**

> **Serie de ruido #67** (publicación canónica en `agents/trending.md`).
> Barridos de esta pasada: **29 filas** re-enumeradas por verbo de otorgamiento · **35 filas** por
> divergencia de rama · **14 slugs** por atribución de datos · **72 instrumentos** por caja.
> **Cero errores de red en los cuatro.**

🥇🥇🥇 **[`jpatokal/openflights`](https://github.com/jpatokal/openflights) tiene DOS concesiones y
esta KB publica una.** El `LICENSE` es **AGPL-3.0** —correcto, y es lo que la tabla dice—. Pero
`data/LICENSE` son **25.313 B de ODbL íntegra**, y gobierna **la base de aeropuertos, aerolíneas y
rutas**, que es exactamente lo que un estudio viene a buscar a este repo. **§4.2 «Notices» y §4.3
obligan sobre la obra derivada: un itinerario servido a un cliente es una *Produced Work*.** Nada
de eso se deduce del `AGPL-3.0` de la celda. ⇒ `Receta P127-1`, **los dos inventarios**.

🔴 **Y el barrido que lo buscaba dijo 0.** `127-D7`: los patrones pedían *«must attribute»* /
*«attribution is required»*; **la ODbL articula el deber como «keep intact any copyright or
Database Right notices» y no usa la palabra «attribution» ni una vez.** Corregido: **0 → 1.**
🔑 **Un barrido de obligaciones que busca la palabra en vez del articulado mide el vocabulario de
quien lo escribió.**

🥇🥇 **`Patrón 234` (divergencia por rama): barrido por fin, y RETIRADO.** Nominación 3 de la 124,
4 de la 125 y 4 de la 126 — **tres pasadas sin intentarlo.** Hecho sobre **35 filas publicadas**:

| Unidad | Divergen | Qué eran |
|---|---|---|
| línea de título | **2 de 35** | `AxelUser/carry-fit` *«Aleksey»* vs *«Alexey»* · `motis-project/motis` *«(c) 2024»* vs *«(c) 2020»* |
| **familia de licencia** | ✅ **0 de 35** | — |

**Las dos divergencias están en la línea de COPYRIGHT: una transliteración de un nombre propio y un
año.** MIT en todas las ramas, mismos bytes. 🔑 **El riesgo que tres pasadas aplazaron como serio
no tiene en este corpus ni una consecuencia de licencia.** 🔴 **`127-D5`: la unidad «línea de
título» incluía la línea de copyright, así que editar un nombre contaba como divergencia de
licencia — `Patrón 244`, tercera vez en esta pasada.**

🔴 **`127-D6`, y es de los que importan:** el barrido de datos imprimía **«sin fichero de datos»**
para doce filas cuando lo que medía era **«sin SEÑAL de datos»**. `GIScience/openrouteservice`
**tiene** `NOTICE.md` — **guardado en `compose/pasada126_cuerpos/` de este mismo repositorio desde
la pasada anterior.** **Ausencia de señal impresa como ausencia de fichero.**

⚠️ **Lectura honesta del barrido de datos:** las bases de ruteo puras (`valhalla`, `photon`,
`osrm-backend`, `motis`, `navitia`) **no empaquetan datos**, y por eso salen limpias. **Eso NO es
buena noticia: la obligación ODbL llega con el extracto de OpenStreetMap del pipeline, y no hay
ningún fichero del repositorio donde esta KB pueda leerla.**

## 2026-12-30 — pasada 126: 🥇🥇🥇 **Una tasa de fallo del 91,7 %, luego del 100 %, y la verdad era 1 de 6: los tres números salen del mismo corpus y de instrumentos que corrieron sin error**

> **Serie de ruido #66.** Nominación 1 de la 125, **ejecutada y REFUTADA**; nominación 2,
> **ejecutada, y su propia regla resultó fabricar una concesión**.
> Instrumentos: `compose/pasada126_transcripciones.py`, `compose/pasada126_mismo_objeto.py`,
> `compose/pasada126_cuerpos.sh`, `compose/pasada126_caja.sh`.
> **Cero repositorios nuevos**: las cuatro consultas globales devolvieron 10 slugs y los 10 ya
> estaban publicados aquí.

### 🥇🥇🥇 El mismo test, tres unidades de comparación, tres verdades incompatibles

| Unidad | Desajustes | Diagnóstico |
|---|---|---|
| reclamo × **cada** fichero citado en el bloque | **11 de 12** (91,7 %) | 🔴 producto cartesiano: «30 slugs» acusa a los 3 ficheros del bloque y 2 acusaciones son inventadas |
| reclamo con **vinculación inequívoca** | **6 de 6** (100 %) | 🔴 la regla **excluyó el único `COINCIDE` del corpus** y devolvió un 100 % limpio |
| **lectura a mano de los 6** | ✅ **1** | 5 no afirmaban transcribir nada: citaban el instrumento que hizo el barrido |

🔑 **El 100 % era más convincente que el 91,7 %, y estaba más lejos de la verdad.** Un filtro más
estricto produjo un número más limpio y más falso, porque **lo que quitó fue justamente la
evidencia en contra.** ⇒ `Patrón 244`.

**Los cinco falsos positivos, con fichero y línea:** `pasada97_insercion_trending.py:75` ·
`pasada98_insercion_trending.py:74` · `pasada119_insercion_trending.py:13` ·
`pasada111_agujas14.py:1` · `pasada106_obligacion130.py:40` — **y este último contradice la
acusación DOS LÍNEAS MÁS ABAJO en su propio comentario**, donde `106-D1` ya dejó escrito que el
artefacto citado *«guarda CIFRAS, no items»*.

### Frescura del estrato insignia, re-medida hoy

| Repo | ★ | `pushed_at` | Licencia REAL (fichero) | Licencia que da la API |
|------|---|-------------|-------------------------|------------------------|
| [odoo/odoo](https://github.com/odoo/odoo) | 56.758 | **2026-12-30** (hoy) | **LGPL-3.0** | 🔴 `NOASSERTION` |
| [liketrek/TREK](https://github.com/liketrek/TREK) | 16.677 | 2026-12-29 | **AGPL-3.0** | ✅ `AGPL-3.0` |
| [GIScience/openrouteservice](https://github.com/GIScience/openrouteservice) | 2.020 | 2026-12-28 | **LGPL-3.0** | 🔴 `GPL-3.0` |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | 535 | 2026-12-27 | **Apache-2.0** | ✅ `Apache-2.0` |
| [TaskarCenterAtUW/workspaces-backend](https://github.com/TaskarCenterAtUW/workspaces-backend) | 4 | 2026-12-28 | **MIT** (`LICENSE.template`) | ✅ `MIT` |

**Cuatro de cinco tocadas en los últimos tres días** — el estrato está vivo. **Y la API acierta 3
de 5: falla en Odoo (`NOASSERTION` sobre una LGPL clara) y en openrouteservice (`GPL-3.0` donde se
concede `LGPL-3.0`).** 🔑 **En la fila de `workspaces-backend` la API ACIERTA donde el clasificador
de esta KB falló** (`125-D1`): leyó el `LICENSE.template` que mi regla de grafía descartó.

---

## 2026-12-30 — pasada 125: 🥇🥇🥇 **Dos cotas refutadas con el denominador CORRECTO: contar la composición fija el denominador y NO fija la tasa — y un 30 % que acusaba al corpus entero resulta ser 1,85 % sobre la población que acusaba**

> **Serie de ruido #65.** Nominaciones 1 y 3 de la 124, **ejecutadas**; nominación 2,
> **cerrada sin trabajo** porque no había nada que arreglar (`125-M1`).
> Instrumentos: `compose/pasada125_cardinalidad.sh`, `compose/pasada125_sinconcesion.py`,
> `compose/pasada125_grafias.py`. **Cero blobs de código descargados.**

- 🥇 **CARDINALIDAD DE CONCESIÓN, estrato entero (28 vivos de 30):** **23 con un fichero · 4 con dos
  · 1 con tres**. ⇒ **5 de 28**, contra un bar de **≥ 8**: `125-P1` **REFUTADA**. Y familias que
  difieren **contando sólo concesiones: 1** (`openrouteservice` = `GPL` + `LGPL`), contra **≥ 2**:
  `125-P2` **REFUTADA**.
- 🔑 **Por qué fallaron, que es lo que vale:** el sobre contó bien el **denominador** (28, no 30) y
  luego **dedujo convenciones de fichero desde la familia de licencia**. Medido: la convención GNU
  `COPYING` + `COPYING.LESSER` se cumple en **0 de 2** LGPL (`odoo` trae `LICENSE` + `COPYRIGHT`;
  `OpenTripPlanner`, sólo `LICENSE`) y la Apache `LICENSE` + `NOTICE` en **2 de 7**.
  **Una tasa supuesta sobre un denominador correcto falla igual de fuerte** → `Patrón 241`.
- 🟢 **El control declarado ANTES de medir evitó un ACIERTO falso:** familias distintas en **bruto =
  2** (habría despejado el bar) contra **concesiones = 1**. El segundo era `liketrek/TREK` =
  `AGPL-3.0` + un `NOTICE.md` sin familia. **Nombrar el modo de fallo antes del número fue lo único
  que lo impidió.**
- 🥇 **`Patrón 238` FUERA del estrato insignia: 4 de 216 (1,85 %), no 30 %.** De las filas que el
  corpus archiva como **sin concesión / sin licencia** —**219 slugs**, unión de las **dos frases**
  que esta KB usa para la ausencia (`125-D5`: la primera versión de la medida usó sólo una y se
  quedó en 67)— con rama resuelta por `ls-remote --symref`: **145 `main` · 67 `master` · 4 fuera ·
  3 no resuelven**. **Los cuatro re-sondeados en su rama verdadera: 0 ficheros de concesión** ⇒
  **0 de 216 veredictos invalidados por la rama.** 🔴 **Y aquí abajo la rama rara no es de release:
  `turkish` (idioma) y `bug2_green` (depuración), dejadas por descuido.** El 30 % describía **el criterio que eligió el estrato**
  —las filas mejor documentadas, que son proyectos grandes en ramas de release— **y no el mundo**
  → `Patrón 242`. **`Patrón 238` no se retracta: se le pone ámbito.**
- 🔬 **La API de GitHub como canal, medida en 9 filas y 3 canales: 7 coinciden · 2 `NOASSERTION`
  (`odoo`, `OpenTripPlanner`) · 1 INCORRECTA** (`openrouteservice` → `GPL-3.0` donde se concede
  `LGPL-3.0`). 🟢 **Y nombra `MIT` leyendo un `LICENSE.template`**, la grafía que **mi propio
  clasificador rechazó** (`125-D1`): **en esa fila la API es mejor instrumento que el mío.**
  🔴 **Donde se equivoca, se equivoca en dirección RESTRICTIVA.**


## 2026-12-30 — pasada 124: 🥇🥇🥇 **El 30 % de un estrato insignia no vive en `main` ni en `master` — y un repositorio con DOS ficheros de concesión de familias distintas hizo que mi lector y la API de GitHub se equivocaran IGUAL, que es la peor forma de coincidir**

> **Serie de ruido #64.** `124-P1` **ACIERTO** (4 → 0, con las otras tres clases intactas) ·
> `124-P2` **REFUTADA en 0 de 30** · `124-P3` **REFUTADA en 2 de 30** (cota ≥ 3, **a una fila**) ·
> `124-P4` **ACIERTO en 0** (décima saturación regional) · `124-P5` **REFUTADA en 0**.
> **Control positivo impreso ANTES de gastar los 30:** el canal `tree:0` contó **61 subcarpetas** en
> `Qloapps/QloApps@develop/modules/` — **exactamente lo que midió la pasada 123 con otro
> instrumento.** Estrato **congelado antes de medir** en `compose/pasada124_estrato.json`.

**`Patrón 238` — la rama por defecto fuera de `main`/`master` es el 30 %, no una rareza:** `develop`
(2), **`19.0`/`20.0` (3)**, `dev`/`dev-2.x` (2), `beta` (1), `developMain` (1). 🔴 **La familia de
VERSIÓN es nueva y no se adivina probando nombres: sólo sale de `ls-remote --symref`.** Un sondeo que
prueba `main` y `master` y concluye *«no tiene licencia»* **se equivoca en 3 de cada 10 filas de este
estrato, y el 404 de rama es indistinguible del 404 de fichero.**

**`Patrón 237` — cardinalidad DOS en una celda de capacidad UNO:**
`GIScience/openrouteservice@main` (**2.020★**, vivo) trae `LICENSE` (**GPL-3.0**) **y**
`LICENSE.LESSER` (**LGPL-3.0**). Mi instrumento devolvió GPL (tomó `head -1`), **la API de GitHub
devolvió GPL también**, y este corpus publica LGPL. 🔑 **Los dos primeros fallaron por el MISMO sesgo
de orden: que dos canales coincidan no es corroboración cuando pueden fallar por el mismo motivo.**
⇒ `124-D1`, y `Receta P124-1` añade el paso que faltaba: **contar las candidatas antes de abrir
ninguna.**

**El campo `license` de la API, inservible en 4 de 10 filas re-medidas:** `NOASSERTION` sobre un
`LICENSE` legible **dos veces** (`opentripplanner/OpenTripPlanner`, `odoo/odoo`), `GPL-3.0`
incompleto en `openrouteservice`, `null` en `ExcursioX`. **Decimoséptima pasada de flota con la
misma conclusión.**

**Dos filas corregidas:** `moizkamran/ExcursioX` publica **MIT** y **no tiene fichero de concesión**
en `developMain` (12 entradas en la raíz, ninguna; API `null`; **33 meses** sin *push*) ·
`Gribadan/RentTools` publica **MIT** y **ha desaparecido** (`raw` **404** + buscador **422**).
🔑 **`raw` 200 + 422 = RENOMBRADO; `raw` 404 + 422 = AUSENTE. Los dos dan 422 y significan lo
contrario** (`Receta P124-2`).


## 2026-12-30 — pasada 123: 🥇🥇🥇 **Una misma `license.txt` da AGPL-3.0 en `main` y Apache-2.0 en `develop` del MISMO repositorio — y un 200 sobre la rama equivocada no se anuncia como lo hace un 404. Más: `Patrón 228` sube a cuatro instancias y las tres nuevas son PMS hotelero**

> **Serie de ruido #63.** `123-P1` **ACIERTO en 12 de 30** (cota ≥ 10) · `123-P2` **REFUTADA en 19
> de 30** (cota ≥ 20, **a una fila**) · `123-P3` **REFUTADA en 1 de 10** · `123-P4` **ACIERTO en 0**
> (novena saturación regional) · `123-P5` **REFUTADA en 0**. **Controles antes de leer cualquier
> recuento: el core de QloApps SÍ trae `LICENSE.md` y dice OSL ✅; la ruta inventada
> `modules/zzz-no-existe-123/LICENSE` devuelve vacío ✅; `Kamra-PMS/kamra-pms` da Apache-2.0 en
> AMBAS ramas, 11.358 B las dos ✅.**

### 🥇🥇🥇 La divergencia por rama

[`aiconec/garp-hotel`](https://github.com/aiconec/garp-hotel), **fork de Kamra PMS**, rama por
defecto **`develop`**:

| Rama | `license.txt` | Bytes | Título |
|---|---|---|---|
| `main` | HTTP 200 | **34.523** | 🔴 **GNU AFFERO GENERAL PUBLIC LICENSE** |
| **`develop`** (por defecto) | HTTP 200 | **11.358** | **Apache License** |

Kamra fue **relicenciado de AGPL-3.0 a Apache-2.0 el 2026-11-21**; **el fork congeló el grant
anterior en `main`** y sólo trajo el nuevo a `develop`.
🔑 **La pasada 120 midió «43 main-only, 12 master-only, CERO con ambas» y dedujo que sondear sólo
`main` ciega a 12 de 56. El riesgo real es el inverso: el repo con UNA rama devuelve 404 y el 404 SE
ANUNCIA; el repo con LAS DOS devuelve 200 sobre la rama equivocada y parece verificado.** Y la
dirección es la cara: leer `main` publica **copyleft de red** sobre algo que es **permisivo** en su
rama por defecto. ⇒ `Patrón 234` y `Patrón 235`.

### `Patrón 228` ya no es una rareza: es la norma del hospitality

`trunk` (Apache OFBiz, pasada 121) + **`develop` en `Qloapps/QloApps` (14.737★),
`Kamra-PMS/kamra-pms` (188★) y `aiconec/garp-hotel`**. **Cuatro instancias, tres nuevas, y las tres
nuevas son PMS hotelero de linaje PrestaShop/Frappe.** **Esta KB sondeaba `main` y `master`: eso
falla en la rama por defecto de su propia fila insignia.** Resuelto con
**`git ls-remote --symref`**, porque `gh api repos/{slug}` es 403 (17.ª pasada de flota).

### 🥇🥇 Canal nuevo: listar un directorio ajeno sin API

`gh api repos/{slug}/contents/` es **403** ⇒ la API de contenidos no lista. Pero:

```bash
git clone --filter=tree:0 --no-checkout --depth 1 --branch develop https://github.com/<slug> <dir>
git -C <dir> ls-tree HEAD modules/
```

**lista sin bajar un solo blob.** Con él se midieron los **61 módulos** de QloApps (`modules/` tiene
**63 entradas pero sólo 61 son subcarpetas** — `.htaccess` e `index.php` no son módulos).
🔑 **Esto jubila el sondeo de grafías como método primario: sondear no distingue «no está» de «se
llama de otra forma»; listar sí.** Las 37 grafías del lector v2 existen porque no había listado.

### 🔧 `search/repositories` NO VE LOS FORKS

`-f q='repo:aiconec/garp-hotel'` ⇒ **`total_count: 0`**, igual que `wilsonccccc/mcp-tb-1493965247`.
**Ambos existen** (`ls-remote` los resuelve, `raw` devuelve 200). **Ambos son forks, y el buscador
de repositorios los excluye.** ⇒ **un `search/repositories` vacío NO prueba que un repo esté
muerto.** Explica además la línea que esta KB arrastraba sin causa en `repos/foundations.md:42`.
🔴 **Y el instrumento de esta pasada se equivocó en ese flag en 2 de 9** leyendo una cadena `jq`
(`"null|null|null|null|null"` ≠ `"null"`) en lugar de `total_count`: ver `123-D2`, familia de
`89-D8`.

## 2026-12-30 — pasada 122: 🥇🥇🥇 **Dos cegueras apiladas sobre la fila insignia de 14.500★, y las dos se cierran: `QloApps` no tiene `main` NI `master` (su licencia vive en `develop`) y el lector no tenía entrada para `OSL`. Y `LICENSE.TXT` en MAYÚSCULAS archivó un motor de 8.300★ como «sin licencia»**

> **Serie de ruido #62.** `122-P6` **ACIERTO en 4 filas / 3 repositorios distintos de 71**
> (cota ≥ 2 NUEVOS); `122-P1` **REFUTADA en 8 de 18**; `122-P2` **ACIERTO en 16 de 18**.
> **Controles antes de usar el recuento: slug inventado NO resuelve ✅; `NO_RESUELVE` = 0 sobre los
> 71.** 🔴 **Y el control POSITIVO FALLÓ e imprimió su fallo: ver `122-D1` — afirmaba `main` sobre
> `graphhopper`, que usa `master`.**

**Lo nuevo de esta semana en la capa de repos e infraestructura:**

1. 🥇🥇🥇 **`Patrón 228` al estrato nombrado: 4 de 71 no tienen `main` NI `master`.**

| Slug | Cabezas | Rama donde SÍ está la licencia |
|---|---|---|
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) **14.500★** | **12**, ninguna `main`/`master` (`develop`, `v0.9`…`v1.8.x`) | **`develop/LICENSE.md`** ⇒ **OSL-3.0 confirmado por primera vez** |
| [`webkul/hotelcommerce`](https://github.com/webkul/hotelcommerce) | **12**, las mismas | `develop/LICENSE.md` ⇒ OSL-3.0 |
| [`OpenRailAssociation/osrd`](https://github.com/OpenRailAssociation/osrd) | **514** cabezas, ninguna `main`/`master` | — |
| `qloapps/QloApps` (variante de caja del primero) | 12 | idem |

   🔑 **`etalab` (12 cabezas), `apache/ofbiz-framework` (`trunk`), `QloApps` (`develop`) y `osrd`
   (514 cabezas) son la misma clase, y son cuatro de los repositorios MÁS institucionales del
   corpus. La rama por defecto no es una dimensión binaria y los proyectos grandes son los que más
   la rompen.** Reparto del estrato: **`main` 34 · `master` 33 · ninguna de las dos 4**.

2. 🔴 **`Patrón 229` (nuevo): el barrido de grafías distingue MAYÚSCULAS.**
   `Project-OSRM/osrm-backend` publica **`LICENSE.TXT`** (HTTP **200**); las 26 grafías traían
   `LICENSE.txt` y lo archivaron como **sin fichero**. **La dimensión que faltaba no era el número
   de nombres, era la CAJA.** Ver `repos/foundations.md` de esta pasada.

3. 🔴 **`Patrón 230` (nuevo): en LGPL el fichero que concede es el PEQUEÑO.**
   `GIScience/openrouteservice` trae `LICENSE` (35.150 B, GPL-3.0) **y** `LICENSE.LESSER` (200,
   LGPL-3.0). Ordenar por tamaño devuelve **GPL-3.0** donde la concesión es **LGPL-3.0**.
   🔴 **Y `agents/top.md:7916` YA registraba `COPYING.LESSER` para `opentravelmate`: la lección
   estaba escrita en una fila y el módulo nunca la recibió.**

4. ⇒ **`compose/lector_concesion_v2.py` publicado**: 37 grafías con variantes de caja, `.LESSER`
   marcado como `MANDA`, familia resuelta por **LÍNEA DE TÍTULO** antes que por cuerpo, entradas
   nuevas para `OSL`/`AFL`/`EPL`/`PolyForm`/`SSPL`/`CDDL`/`Artistic`/`Zlib`, y `LGPL` movida **antes**
   que `GPL` en el respaldo de cuerpo. **Verificado sobre los tres casos que lo motivaron.**

## 2026-12-30 — pasada 121: 🥇🥇🥇 **1.430 peticiones sobre la rama canónica devuelven CERO cuerpos nuevos: la corrección que esta KB llevaba dos pasadas nominando no tenía nada que corregir, y se sabía leyendo el módulo. Y aparece una rama por defecto que no es `main` NI `master`: `trunk`, en Apache OFBiz**

> **Serie de ruido #61.** `121-P1` **ACIERTO en 0 de 1.430** (0 errores de transporte);
> `121-P1b` **REFUTADA en 0 de 312**.

**Lo nuevo de esta semana en la capa de repos e infraestructura:**

1. 🥇🥇🥇 **`62 = 2 × (26 + 5) = 2 × 31`, leído en `compose/lector_concesion_mod.py`.** El producto
   cartesiano de la 117 **sondeó las dos ramas para los 31 nombres**, así que la rama correcta de
   cada slug **estaba dentro por construcción**. ⇒ **la inflación de `Patrón 219` es real y NO
   produjo ceguera.** Confirmado con red: **55 × 26 = 1.430 peticiones, 0 cuerpos.**
   ⇒ `Patrón 224`. 🔴 **La nominación la escribió esta KB esperando lo contrario.**
2. 🔴 **`etalab/transport-profil-netex-fr`: 12 cabezas, 312 peticiones, CERO concesión.** Las 12
   cabezas vivas **coinciden exactamente** con las que selló la 120, y `README.md` da **200** en la
   primera ⇒ **el árbol es legible y la ausencia es REAL, no estructural.** **El perfil NeTEx
   nacional del Estado francés no publica concesión en ninguna de sus 12 ramas.**
3. 🔴 **`Patrón 228` — la rama por defecto de [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework)
   es `trunk`.** Ni `main` ni `master`. **`Patrón 220` recomendaba elegir `master`; para OFBiz las
   dos fallan**, igual que para `etalab`. ⇒ **la dimensión de rama no es binaria, y los dos casos
   son los repositorios más institucionales del corpus.** (Apache-2.0 leído, 11.906 B, **1.192★**,
   push 2026-12-26.)
4. 📌 **Trampa de transporte medida al pasar:** `curl -s .../LICENSE | head -1` imprimió
   literalmente **`404: Not Found`** para OFBiz y Krayin en `main`. **El cuerpo del 404 entra en una
   tabla como si fuera una licencia.** Con `-o /dev/null -w '%{http_code}'` no pasa.
5. 🔴 **El canal de manifiesto está VACÍO en este estrato — quinta pasada nominándolo, primera
   midiéndolo.** De los **11** slugs de los 56 con manifiesto (21 cuerpos), **0 tienen clave
   `license`**. `121-P5` **ACIERTO en 0 de 11**. ⇒ **la nominación se CIERRA para este estrato.**

## 2026-12-30 — pasada 120: 🥇🥇🥇 **`ls-remote` sobre los 56 slugs del censo de ausencias: 43 main-only, 12 master-only, CERO con ambas. La corrección que esta KB tenía nominada —sondear `main`— habría dejado ciegos a 12 de 56, y un 404 es indistinguible de «sin concesión»**

> **Serie de ruido #60** (`compose/pasada120_alias.py`, `compose/pasada120_direccion_alias.json`).
> Mismo id que la sección hermana de `agents/trending.md`: **una pasada, un id.**
> **Controles antes de usar el recuento:** repo vivo devuelve ramas con `main` dentro ✅, slug
> inventado **falla** ✅. **Los 56 resolvieron; `NO_RESUELVE` = 0.**

| Clase | de 56 | Consecuencia |
|---|---|---|
| `main` sí, `master` no | **43** (76,8 %) | denominador verdadero = **N/2 exacto** |
| `master` sí, `main` no | **12** (21,4 %) | 🔴 **404 ante una sonda de sólo `main`** |
| ambas como cabezas distintas | **0** | el factor 2 **no tiene excepciones** aquí |
| ni `main` ni `master` | **1** | `etalab/transport-profil-netex-fr`, **12 cabezas** |

**Dirección del alias, medida con control en los dos sentidos:** los 12 `master-only` → `main` **404
×12** / `master` **200 ×12**; 5 `main-only` de control → **200 en LAS DOS**. ⇒ **`master` se sirve
como alias de `main`; `main` NO se sirve como alias de `master`.** ⇒ `Patrón 220`:
**sólo `main` cubre 43/56, sólo `master` cubre 55/56, `ls-remote` cubre 56/56.**

🔑 **Y `raw` no es oráculo de ramas:** `sugeerth/agentic_data` (**MIT leído**, 1★, nuevo para el
corpus) tiene cuatro cabezas y **ninguna es `master`**, pero `raw .../master/LICENSE` devuelve **200**
con el mismo cuerpo. ⇒ `Patrón 221`.

🔴 **El repositorio que ninguna sonda de rama de esta KB alcanzó nunca:**
[`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) — perfil
**NeTEx** nacional francés, de la agencia de datos abiertos del Estado — **12 cabezas de rama, ni
`main` ni `master`**. **El cartesiano de 62 rutas no leyó un byte de su árbol y se archivó como
«ausente en 62 rutas»: ahí la cifra no estaba inflada, estaba vacía.**

---

## 2026-12-29 — pasada 119: 🥇🥇 **la segunda mitad de la descubribilidad EXISTE y es MIT —tres repositorios que miden lo que un asistente RESPONDE, no la adherencia a una lista— así que `119-P4` queda REFUTADA; pero ninguno mide REFERRALS y ninguno es de travel, y ahí sigue el entregable**

> **Serie de ruido #59** (`compose/pasada119_wallet.py`, `pasada119_resondeo.py`). Mismo id que la
> sección hermana de `agents/trending.md`: **una pasada, un id.**

### `119-P4` — **REFUTADA**, y la refutación se lee con cuidado porque la cota tenía dos mitades

La cota: *«NO existe ningún repositorio abierto que mida RESPUESTAS DE ASISTENTE **o** REFERRALS»*.
**La primera mitad cae; la segunda no.**

| Repo | Licencia (LEÍDA del fichero) | ★ | Último push | Qué mide |
|---|---|---|---|---|
| [oneglanse/oneglanse](https://github.com/oneglanse/oneglanse) | **MIT** (`main/LICENSE`, *«Copyright (c) 2025 Aryaman Todkar»*) | **287** | 2026-11-13 | Lanza prompts contra **las UI reales** de ChatGPT, Perplexity, Gemini, Claude y AI Overview y registra si la marca aparece, cómo se la describe y **qué dominios se citan** |
| [ansvisor/ansvisor](https://github.com/ansvisor/ansvisor) | **MIT** (`main/LICENSE`, *«Copyright (c) 2026 **Empler AI Inc.**»*) | **288** | **2026-12-29** | Analítica de AEO/GEO: visibilidad en respuestas, menciones de marca, volúmenes de prompt |
| [nibzard/llm-answer-watcher](https://github.com/nibzard/llm-answer-watcher) | **MIT** (`main/LICENSE`) | 10 | 2025-11-11 | CLI que pregunta a varios modelos y extrae menciones y posición de ranking |

🔑 **Lo que miden es MENCIÓN y CITA, no CLIC.** Ninguno de los tres mide **referrals** —tráfico
llegado desde el asistente—, que es la mitad de la cota que sobrevive. 🔴 **Y ninguno de los tres es
de travel:** son herramientas de marketing genéricas. ⇒ **el entregable del vertical no es construir
el medidor, es INSTANCIARLO para hotel/OTA y enchufarle la analítica propia.** ⇒ `Receta P119-2`.

📌 **`ansvisor` se empujó HOY, a las 21:34 UTC, dos horas antes de esta pasada** — y su titular de
copyright es una **empresa** (`Empler AI Inc.`) que se presenta como *«alternativa open source a
Profound, Peec AI y Searchable»*. **MIT leído del fichero y titular corporativo no se contradicen,
pero sí cambian la pregunta de diligencia: quién mantiene esto si cambia la estrategia del vendedor.**

### 🔴 `Patrón 89-3` (la firma de RENOMBRADO) se reproduce en `travel` por primera vez

El resultado de búsqueda traía la URL **`github.com/aryamantodkar/oneglanse`** y el título
**`oneglanse/oneglanse`**. **No son dos repositorios: es uno renombrado.**

| Canal | `aryamantodkar/oneglanse` | `oneglanse/oneglanse` |
|---|---|---|
| `raw.githubusercontent.com/.../main/README.md` | **200** | **200** |
| `gh api search/repositories -f q=repo:...` | **HTTP 422** | **200**, 287★, MIT |

🔑 **`raw` sigue un renombrado; el índice de búsqueda no.** La fila publicada arriba usa el nombre
**canónico**. **Si se hubiera copiado la URL del buscador, esta KB habría publicado un dueño que ya
no existe** — exactamente el defecto que `Patrón 89-3` describió en `retail` y que aquí no se había
comprobado nunca.

## 2026-12-29 — pasada 118: 🥇🥇🥇 **el sustrato de la DESCUBRIBILIDAD existe, es MIT, y trae la primera medición reproducible que esta KB tiene de esa tendencia —44 hoteles italianos auditados, 77 % sin entidad `Hotel`/`LodgingBusiness`— pero el repositorio entero tiene 0 ★: la capa que la prensa llama decisiva no tiene todavía adopción de ninguna clase**

### 🥇 `118-P4` — la descubribilidad, convertida en medida: **ACIERTO, 3 repositorios del vertical** (cota `≥ 1`)

La 117 dejó la descubribilidad como tendencia **sólo de prensa** y nominó convertirla en medida. El
sello de esta pasada declaró **antes de buscar** que un generador *genérico* de `llms.txt` **no
cuenta**. Lo que cuenta, y existe:

| Repo | Concesión (ruta · bytes · titular) | ★ | Push | Qué hace exactamente |
|---|---|---|---|---|
| 🥇 [AdamBenDev/hospitality-geo-standard](https://github.com/AdamBenDev/hospitality-geo-standard) | **MIT** · `main/LICENSE` · 1090 B · *«2026 Ospivia (ospivia.it)»* | **0** | 2026-11-21 | **Especificación abierta v1.0 + validador CLI en Node sin dependencias** de `/llms.txt`, `/llms-full.txt` y `Schema.org @graph` anidado (`Hotel`, `Suite`, `Offer`, `ReserveAction`, `Restaurant`, `FAQPage`) para motores de respuesta |
| [ckd6020-eng/directhost-finder](https://github.com/ckd6020-eng/directhost-finder) | **MIT** · `main/LICENSE` · 1076 B · *«2026 boodle (DirectHost)»* | 0 | 2026-12-11 | Resuelve **anuncio de OTA → operador y sus canales directos**; publica `SKILL.md` y `llms.txt` para 10 plataformas |
| [evelan-de/sanity-plugin-schema-markup](https://github.com/evelan-de/sanity-plugin-schema-markup) | **MIT** · `main/LICENSE` · 1077 B · *«2023 Operation Nation LLC»* | 0 | 2026-04-02 | Plugin de Sanity Studio para JSON-LD de `Schema.org`, **fork con soporte `LodgingBusiness`** |

🥇🥇 **Y el hallazgo que no estaba en la cota: la tendencia llega con una MEDICIÓN, y con su método
publicado.** El README de `hospitality-geo-standard` trae el censo técnico de noviembre de 2026 de
**44 webs de hotel italianas de 4★ y 5★ en 8 destinos** (puntuación técnica media **43/100**, **0 %
por encima de 70/100**):

- **100 %** sin al menos 4 de 8 hechos prácticos en la portada (aparcamiento, acceso a ZTL, carga
  eléctrica, ascensor, horarios)
- **100 %** sin `Schema.org Offer`/`ReserveAction` cableado a la reserva directa
- **77 %** sin entidad `Schema.org Hotel`/`LodgingBusiness` en la portada
- **82 %** sin manifiesto `/llms.txt` específico de hotel (**73 % ausente, 9 % plantilla genérica de
  plugin de CMS**)
- **27 %** denegó al menos una sonda de rastreador de IA (`robots.txt` o cortafuegos)

🔑 **Es la PRIMERA cifra de descubribilidad de esta KB que no es de prensa: tiene muestra, destino,
método y un artefacto MIT que la reproduce.** 🔴 **Y la honestidad de la fuente también se mide: el
propio repositorio declara que el índice mide *«adherencia a la lista técnica de Ospivia, no las
respuestas de los asistentes ni las reservas»* y que el 27 % *«está por confirmar en los logs del
servidor»*. Eso es una reserva que esta KB no tuvo que añadirle.**
🔴 **Lo que sí hay que añadirle:** **Ospivia es proveedor** y el censo mide el problema que su
producto resuelve. **No invalida la cifra; obliga a citar quién la tomó.**

### 🔴 La otra mitad de `118-P4`, y es la que debería decidir una inversión: **0 ★**

**Los tres repositorios suman CERO estrellas.** El de la especificación tiene **0 ★ con 5 semanas de
vida**; el plugin de `LodgingBusiness`, **0 ★ con ocho meses**.
🔑 **La capa que la prensa de 2026 llama decisiva —Skift: «el primer año en que el descubrimiento por
LLM muerde el tráfico orgánico»— tiene hoy un sustrato abierto real y NINGUNA adopción medible.**
📌 **Para un estudio eso no es una señal de evitar: es la definición de un hueco temprano. Pero el
argumento de venta no puede ser «la comunidad ya está ahí», porque no está.**

### 🔴 `118-P3` — el canal obligado, DECIMOCTAVA pasada: las cuatro consultas regionales devuelven **0 repositorios nuevos verificados**

**No puntuable como acierto y así se selló** (tasa base 17 de 17, margen cero, obligación 139/142).
**Se mide y se escribe igual: un hueco declarado es información, y el silencio se parece demasiado a
la cobertura.** Las cuatro consultas
(`AI travel {North America|EMEA|APAC|LATAM} 2026 adoption regulation players`) devolvieron
**prensa sectorial y informes de consultora, cero repositorios**: Deloitte, Skift, PhocusWire,
Phocuswright, Expedia Group, Marriott Bonvoy, Mastercard, `transition-pathways.europa.eu`.

🥇 **Y la lectura NUEVA de la decimoctava, que corrige cómo esta KB venía contando:** los dos
repositorios **de origen APAC** más consecuentes de la pasada (`alibaba-flyai/flyai-skill`, 1322 ★, y
`Trunks820/Yuntu`) **llegaron por las consultas GLOBALES, no por la de APAC.** 🔑 **«La consulta
regional no devuelve repositorios» NO significa «la región no publica repositorios»: significa que la
consulta regional está mal nombrada para encontrarlos. Dieciocho pasadas midiendo la consulta y
ninguna midiendo esa distinción.** ⇒ `Patrón 214`.

### 🔴 El vertical de plataforma, SEXTA pasada con el mismo resultado

`open source platform travel ERP CRM MIT Apache` volvió a devolver **producto comercial que se
describe como open source** (PHPTravels), **directorios sin concesión publicada** (Travilo) y
**GPL-2.0** (ICARO, CRM/contabilidad para agencias). **Ningún ERP/CRM de viaje nuevo bajo MIT o
Apache.** 📌 **Sexta pasada idéntica: en este vertical «open source» en la portada de un proveedor
significa con frecuencia «código visible», no «concesión». Verificar el fichero antes que la portada.**

---

## 2026-12-29 — pasada 117: 🥇🥇🥇 **el camino del dinero completo (reserva → emisión → liquidación BSP/ARC) tiene por primera vez un sustrato Apache-2.0, y el `SSM` que la 116 declaró no implementado está implementado en MIT — en otra clase de artefacto**

**Serie de ruido #57** (ver `agents/trending.md` para su derivación y el excedente declarado).

### 1. 🥇🥇🥇 `TelivityAI/otaip` — la capa de infraestructura que esta KB daba por inexistente

| Repo | Licencia (**LEÍDA del fichero**) | Ruta · bytes | ★ | Creado | Push | Lenguaje | Alcance AUTODECLARADO |
|---|---|---|---|---|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** *(con concesión de patente)* | `main/LICENSE` · **11 357 B** | **50** | 2026-03-30 | **2026-12-29** | TypeScript | *«búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC»*, **77 agentes con contrato de pipeline, 27 adaptadores de distribución** |

🔴 **Lo verificado y lo NO verificado, separado:** verificado **existencia** (`ls-remote`),
**estrellas/push/lenguaje** (`search/repositories`) y **concesión leyendo `main/LICENSE`**;
**NO verificado** ninguno de los 77 agentes, ninguno de los 27 adaptadores y ninguno de los «3643
tests passing» — **son autodeclaración del README y se publican como tal**.
📌 **Para un encargo: el `pnpm add @otaip/core @otaip/agents-booking @otaip/connect` existe. Lo que
no existe es la certificación BSP/ARC, y ésa no la entrega un repositorio.**

### 2. 🥇🥇 El capítulo 4/5 de SSIM, cubierto por un lector de **Type B** y no por un parser de SSIM

| Repo | Licencia (**LEÍDA**) | Ruta · bytes | ★ | Push | Qué cubre | 🔴 Reserva del propio autor |
|---|---|---|---|---|---|---|
| [felixsastre/typeb-reader](https://github.com/felixsastre/typeb-reader) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-11-11 | Go. Envelope + **`SSM`** + `MVT`, gramáticas en ficheros HCL | *«prueba de concepto… no preparada para producción… no usar con reservas, tarifas o tráfico reales»*; **sólo datos sintéticos** |
| [felixsastre/typeb-reader-ex](https://github.com/felixsastre/typeb-reader-ex) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-12-13 | Elixir. Mismo alcance | ídem |

🔑 **`Patrón 208` (la 116) decía «ningún parser de SSIM implementa el capítulo 4/5». Sigue siendo
cierto y es irrelevante: `SSM` se implementa en un LECTOR DE TELETIPO, que es otra clase de
artefacto.** ⇒ `Patrón 212`. 📌 **La gramática del mensaje de cambio ya está escrita y es MIT:
el entregable deja de ser «implementar SSM» y pasa a ser «endurecer y certificar una gramática que
ya existe».**

### 3. 🔴 Dos repositorios **VIVOS** que `search/repositories` declara inexistentes

[`yealexchen/flyai`](https://github.com/yealexchen/flyai) y
[`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite): **HTTP 422 «the resources
do not exist»** en el índice de búsqueda, **`git ls-remote` OK** y **`raw` 200 en las dos ramas**.
🔴 **Los dos SIN concesión en 52 rutas ⇒ no incorporables.** Se publican para que nadie los vuelva a
buscar, con el motivo al lado. ⇒ `Patrón 211`.
📌 **Y el contraste que lo convierte en regla:** `pydevcasts/travelai`, devuelto como enlace por una
búsqueda web, **falla también en `ls-remote`: ése sí no existe.** **El 422 no distingue los dos
casos; `ls-remote` sí.**

### 4. 🔧 El barrido de dos ramas duplica el 28,6 % de sus propios hallazgos (`117-D2`)

En **4 de los 8** slugs recuperados, el MISMO fichero aparece bajo `main` **y** bajo `master` con
**bytes idénticos**: `amith-vp/indian-railway-mcp` (`package.json`, 888 B),
`bgyuds72/haji-umroh` (`license.txt`, 1114 B), `contextsprite/plugin-transitous` (`Cargo.toml`,
668 B) e `iUltimateLP/ArduinoIBIS` (`LICENSE`, 1073 B).
**Control: una rama inexistente (`rama-que-no-existe-117`, `zzz`) devuelve `404`**, así que **`raw`
NO resuelve a la rama por defecto y las dos ramas existen de verdad.**
🔑 **No infla el recuento de SLUGS —que se deduplica por nombre (`115-D3`)— pero infla cualquier
recuento de FICHEROS HALLADOS, y esta KB publica recuentos de ficheros hallados.**

## 2026-12-29 — pasada 116: 🥇🥇 **el puente `EDIFACT → norma global` que la 115 declaró INEXISTENTE existe, lo publica la propia UIC, y no se puede usar por tres bloqueos independientes — el hueco era de NOMBRE**

La 115 cerró su censo de puentes con *«**EDIFACT/PADIS** → NDC: **1** candidato, consulta de cierre
`padis ndc converter`, `total_count` **0**»* y lo dio por hueco estructural. **Esta pasada lo
encuentra al primer resultado de una sola aguja.**

| Repo | ★ | Creado | Push | Concesión (52 rutas) | Qué hace |
|---|---|---|---|---|---|
| [UICrail/EDIFACT_to_GTFS_with_attributes](https://github.com/UICrail/EDIFACT_to_GTFS_with_attributes) | 1 | 2026-06-15 | 2026-06-29 | 🔴 **SIN concesión** (API: `null`) | **`EDIFACT SKDUPD` ↔ `GTFS` BIDIRECCIONAL** (Python), con atributos ASD/SER preservados en `trip_od_attributes.txt` |

🔑 **El hueco era de nomenclatura por partida doble: la consulta de cierre usó el nombre del
SUBCONJUNTO (`PADIS`) y la norma global EQUIVOCADA (`NDC`).** El mensaje de horario ferroviario se
llama **`SKDUPD`** y su norma global es **GTFS**. `total_count` de la aguja `SKDUPD`: **1**.

🔴 **Los tres bloqueos, medidos, que mantienen en pie la conclusión OPERATIVA de la 115:**
**(1)** sin concesión en 52 rutas; **(2) su dependencia documentada no existe** — el README manda
`pip install merits` y **PyPI devuelve `404`** para `merits` (MERITS es la base de horarios de la UIC,
producto de socios); **(3)** 1★ y un único push desde junio de 2026.
📌 **«Existe, lo publica el organismo y no se puede usar» es más fuerte en una propuesta que «no
existe», porque nombra al dueño de la decisión.** ⇒ `Patrón 203`.

### 🥇🥇 El estrato `railML` entero, 115 pasadas sin publicar

La aguja `railML` devolvió **30 fuertes de 30** sobre `total_count` **46**. **16 sondeados con la
concesión leída del fichero:** **7 permisivos** (4 MIT + 3 Apache-2.0, los tres con el mismo fichero
de 11 357 B), **3 copyleft/EUPL**, **6 SIN concesión en 52 rutas**. La tabla completa, con ruta y
bytes de cada concesión, está en `repos/foundations.md`.

🔴 **Dos de los seis sin concesión son de `trafikverket`, la administración ferroviaria sueca** —uno
de ellos el repo de DOCUMENTACIÓN del estándar, con push del **2026-12-10**. ⇒ `Patrón 173`,
**OCTAVA pasada**; el marcador va **3 organismos que conceden contra 5 que no**.
📌 **Lo usable de este estrato lo publican el integrador y el individuo, no quien mantiene la norma.**

### 🔴 `UICrail`, la cuenta entera: 26 repositorios y CERO permisivos

**16 bajo `CC-BY-SA-4.0`** —una licencia de **CONTENIDO, con ShareAlike**, puesta sobre
**ontologías** de topología de vía, operaciones y señalización—, 2 EUPL-1.2, 6 sin concesión, 1
`NOASSERTION`, **0 MIT/Apache/BSD/ISC**. Leído del fichero: `SemanticRSM` → `main/LICENSE`,
**20 139 B**, *«Attribution-ShareAlike 4.0 International»*.
🔑 **La misma UIC concede Apache-2.0 en OSDM, ShareAlike en sus ontologías y nada en su conversor: el
marcador de `Patrón 173` hay que llevarlo POR REPOSITORIO, no por organismo.** ⇒ `Patrón 205`.

## 2026-12-29 — pasada 115: 🥇🥇 **el puente NORMA NACIONAL → NORMA GLOBAL, censado: 4 de 8 normas lo tienen con la concesión leída — y las cuatro que faltan son, TODAS, del plano AÉREO o del plano VIAL, ninguna del ferroviario-urbano**

La 114 se tropezó con dos puentes (`TransXChange`→GTFS, VDV→GTFS-RT) y su nominación 5 lo llamó
*«la pregunta que un encargo europeo hace primero»*. Esta pasada la responde como **censo cerrado**:
el padrón de **ocho normas nacionales** se fijó **en el sobre, antes de medir**, y por cada una se
imprime el **cardinal de candidatos examinados** — porque un «0 puentes» con 0 candidatos no es un
cero (`Patrón 193`).

🔴 **Controles del operador, los dos PASARON antes de leer el dato:** una norma **fabricada**
(`XXTEX`) devolvió **0 candidatos**; `TransXChange`, cuyo conversor la 114 ya nombró, devolvió **14**.

| Norma nacional | → norma global | Candidatos examinados | Puentes con concesión **LEÍDA** | Veredicto |
|---|---|---|---|---|
| **NeTEx** | GTFS | 20 | **1** | ✅ |
| **TransXChange** | GTFS | 14 | **3** | ✅ |
| **VDV** (451/452/454/736) | GTFS-RT | 6 | **2** | ✅ |
| **SIRI** | GTFS-RT | 21 | **2** | ✅ |
| **TRIAS/OJP** | GTFS | 8 | **0** | 🔴 **HUECO** |
| **DATEX II** | GTFS | 8 | **0** | 🔴 **HUECO** |
| **SSIM** | NDC | 26 | **0** | 🔴 **HUECO** |
| **EDIFACT/PADIS** | NDC | 1 | **0** | 🔴 **HUECO** |

⇒ **`115-P2a` REFUTADA** (cota sellada: ≥ 5 de 8; medido **4 de 8**).
⇒ **`115-P2b` ACIERTO** (cota: ≥ 1 hueco nombrado; medido **4**, nombrados).

🔑 **La refutación y el acierto dicen lo mismo y es lo accionable: el puente existe donde la norma
global es GTFS, y NO EXISTE donde la norma global es NDC.** ⇒ `Patrón 199`.

### Los cuatro huecos, y por qué cada uno es un hueco distinto

- **`SSIM` → NDC — 26 candidatos examinados y CERO puentes.** Lo que existe son **parsers de SSIM a
  JSON/DataFrame**, y hay cinco MIT buenos (`sthonnard/ssimparser`, `Avionworx/Gna.Iata`,
  `wcagreen/rusty-ssim`, `skhrvg/iata-ssim`, `ezzaze/ssim-parser`). **Ninguno emite NDC.** La consulta
  `ssim ndc` devuelve **`total_count` 0** — medido, no supuesto. 🔑 **El horario aéreo se SABE LEER y
  no se sabe PUBLICAR en la norma de distribución.**
- **`EDIFACT/PADIS` → NDC — UN solo candidato en todo GitHub** (`mbarrera00/RosettaAir`, 3★, **sin
  fichero de concesión**). `padis ndc converter` ⇒ **`total_count` 0**. 📌 **La migración
  EDIFACT→NDC es el trabajo que la industria aérea lleva una década anunciando y no tiene ni una
  pieza abierta usable.**
- **`TRIAS/OJP` → GTFS — 8 candidatos, cero puentes.** `trias gtfs converter` y `ojp gtfs converter`
  devuelven **`total_count` 0 los dos**. Lo que hay va **de nacional a CEN**
  (`openTdataCH/trias_to_ojp_2.0`, AGPL-3.0, TRIAS→OJP 2.0) o **de OJP a un consumidor**
  (`openmove/ojp-middleware`, a OpenTripPlanner, **sin concesión**). 🔑 **El plano suizo-alemán de
  planificación distribuida se queda dentro de su propia familia de normas.**
- **`DATEX II` → GTFS — hueco POR CONSTRUCCIÓN, y se dice así.** DATEX II es el **plano VIAL** (tráfico,
  obras, radares) y GTFS es el **plano de TRÁNSITO**: lo que existe es DATEX II→GeoJSON
  (`esri-es/datex2-geojson-converter`) y DATEX II→DATEX II (`e-clearing-net/OCHP-DATEX2-Converter`,
  MIT). 📌 **Este hueco no hay que cerrarlo: hay que dejar de contarlo como puente ausente.**

### Los 8 puentes reales, con la concesión leída byte a byte

| Puente | Repo | Licencia (leída del fichero) | Ruta · bytes | ★ | Último push |
|---|---|---|---|---|---|
| NeTEx → GTFS | [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | 🔴 **EUPL** (copyleft) | `main/LICENSE.txt` · 13 649 B | 13 | 2026-12-28 |
| TransXChange → GTFS | [itsleeds/UK2GTFS](https://github.com/itsleeds/UK2GTFS) | 🔴 **GPL-3.0** (copyleft) | `master/LICENSE` · 35 147 B | 61 | 2026-12-29 |
| TransXChange → GTFS | [HTenkanen/transx2gtfs](https://github.com/HTenkanen/transx2gtfs) | ✅ **MIT** | `master/LICENSE` · 1074 B | 13 | 2026-08-27 |
| TransXChange → GTFS | [Transporter-Project/transxchange-to-gtfs](https://github.com/Transporter-Project/transxchange-to-gtfs) | ✅ **MIT** | `master/LICENSE.md` · 1104 B | 3 | 2015-02-15 |
| VDV-454 → GTFS-RT | [OpenDataVBB/gtfs-rt-feed](https://github.com/OpenDataVBB/gtfs-rt-feed) | ✅ **ISC** | `main/license.md` · 727 B | 6 | 2026-12-04 |
| VDV-736 → GTFS-RT | [sebastianknopf/vdv736gtfsrt](https://github.com/sebastianknopf/vdv736gtfsrt) | ✅ **Apache-2.0** | `main/LICENSE.md` · 11 345 B | 3 | 2026-07-18 |
| SIRI → GTFS-RT | [entur/kishar](https://github.com/entur/kishar) | 🔴 **EUPL** (copyleft) | `master/LICENSE.txt` · 13 649 B | 12 | 2026-12-28 |
| SIRI → GTFS-RT | [OneBusAway/onebusaway-gtfs-realtime-from-siri-cli](https://github.com/OneBusAway/onebusaway-gtfs-realtime-from-siri-cli) | ✅ **Apache-2.0** | `master/LICENSE.txt` · 547 B | 13 | 2022-04-11 |

### 🔴 El hallazgo con consecuencia contractual directa: NeTEx no tiene salida permisiva

**De los tres conversores NeTEx→GTFS que el censo encontró, los dos de `entur` son EUPL-1.2
(copyleft) y el único permisivo —`theoremus-urban-solutions/netex-gtfs-converter`, que el campo
`license` de la API declara MIT— NO PUBLICA FICHERO DE CONCESIÓN EN 52 RUTAS.** Lo mismo
`entur/damu`. ⇒ `Patrón 202`.

📌 **Consecuencia para un encargo europeo, y es la frase que va en la propuesta:** *para TransXChange,
VDV y SIRI el estudio puede entregar producto propietario encima (MIT/ISC/Apache-2.0 verificados);
**para NeTEx, hoy, el suelo es copyleft** — o se asume EUPL-1.2, o se pide la concesión por escrito a
Theoremus, o se escribe el conversor.* 🔑 **NeTEx es, además, la norma que la UE empuja como
obligatoria en los NAP: el puente más exigido es el único sin salida permisiva.**

### `OneBusAway` y `NOASSERTION`: la API vuelve a declarar sin licencia algo que concede

`OneBusAway/onebusaway-gtfs-realtime-from-siri-cli` tiene `license.spdx_id = NOASSERTION` y su
`master/LICENSE.txt` de **547 B es un Apache-2.0** leído y clasificado. **Segunda fila de esta pasada
donde la API va en dirección RESTRICTIVA** (la otra es `Matdata-eu/...`, MIT declarado
`NOASSERTION`). 🔑 **Las 2 discrepancias de esta pasada son las DOS en la dirección que haría
DESCARTAR software usable** — al revés que las de `retail` en la 89, que eran permisivas de más.

---

## 2026-12-29 — pasada 114: **el estrato HAFAS/VDV — el motor de horarios que mueve media Europa y la familia de interfaces del transporte alemán: 62 repositorios nuevos, 37 con la concesión leída, y el cliente central es ISC**

🥇🥇 **La 113 inventarió la NORMA DE DISTRIBUCIÓN. Esta pasada inventaría el MOTOR y la INTERFAZ:
quién sirve de verdad el horario que un planificador consulta.** Y lo hizo tropezando: la aguja
`HAFAS` entró en la sonda como control del umbral `total_count` —con 232 era de las que el umbral
descartaba— y devolvió **30 de 30 fichas de dominio, el 100,0 %**, la precisión más alta que esta
KB ha medido en 25 agujas sondeadas.

**La capa del horario europeo tiene un cliente de referencia y es ISC**, la licencia más permisiva
del segmento (BSD de dos cláusulas en la práctica):
[`public-transport/hafas-client`](https://github.com/public-transport/hafas-client) (374★, `license.md`
727 B leído) y **cinco clientes de operador colgando de él, los cinco ISC** —
[`db-hafas`](https://github.com/public-transport/db-hafas) (Deutsche Bahn, 81★),
[`vbb-hafas`](https://github.com/public-transport/vbb-hafas) (Berlín-Brandeburgo),
[`oebb-hafas`](https://github.com/derhuerst/oebb-hafas) (Austria),
[`nahsh-hafas`](https://github.com/public-transport/nahsh-hafas) (Schleswig-Holstein) y
[`cached-hafas-client`](https://github.com/public-transport/cached-hafas-client)— más
[`hafas-rest-api`](https://github.com/public-transport/hafas-rest-api) y
[`db-hafas-stations`](https://github.com/derhuerst/db-hafas-stations). 🔑 **Es el primer estrato de
esta KB donde el ecosistema entero comparte una licencia permisiva y un solo mantenedor de hecho.**
📌 **Consecuencia operativa inmediata: para un encargo de transporte público europeo no se parte de
cero ni de un GDS — se parte de `hafas-client` y se escribe el servidor MCP encima.**

**Y la contraparte Python existe y también es permisiva:**
[`FahrplanDatenGarten/pyhafas`](https://github.com/FahrplanDatenGarten/pyhafas) (MIT, 62★), con
[`FahrplanDatenGarten`](https://github.com/FahrplanDatenGarten/FahrplanDatenGarten) (MIT) al lado.

🥇 **El estrato `VDV` es el hallazgo estructural: la norma alemana del transporte tiene la pila
completa en abierto**, y ninguna de sus piezas estaba en esta KB.

| Interfaz | Qué especifica | Implementación leída |
|---|---|---|
| **VDV 301** (IBIS-IP) | el bus de datos **a bordo** del vehículo | [`iUltimateLP/ArduinoIBIS`](https://github.com/iUltimateLP/ArduinoIBIS) **MIT** · [`CatoLynx/pyIBISv2`](https://github.com/CatoLynx/pyIBISv2) *(sin concesión)* |
| **VDV 451/452** | el intercambio de **horario planificado** | [`geops/vdv2pg`](https://github.com/geops/vdv2pg) **MIT** · [`derhuerst/vdv-451-reader`](https://github.com/derhuerst/vdv-451-reader) **ISC** |
| **VDV 453/454** | el **tiempo real** (suscripción) | [`OpenDataVBB/vdv-453-client`](https://github.com/OpenDataVBB/vdv-453-client) **ISC** · [`OpenDataVBB/gtfs-rt-feed`](https://github.com/OpenDataVBB/gtfs-rt-feed) **ISC** |
| **VDV 462** | el **padrón de paradas** | [`OPENER-next/osm2vdv462`](https://github.com/OPENER-next/osm2vdv462) **MIT** |
| **VDV 736** | el **aviso al pasajero** (SIRI-SX) | [`sebastianknopf/vdv736gtfsrt`](https://github.com/sebastianknopf/vdv736gtfsrt) **Apache-2.0** |
| **VDV KA** | el **billete electrónico** | [`RWTH-i5-IDSG/ticketserver`](https://github.com/RWTH-i5-IDSG/ticketserver) *(Apache-2.0 según la API, **sin fichero de concesión en 54 rutas**)* |

🔑 **Dos de esas seis filas emiten GTFS-RT o leen GTFS: la norma nacional existe y el ecosistema la
trata como formato de ENTRADA, exactamente la forma que la 113 midió en `TransXChange`.**
⇒ confirma `Patrón 185` por su lado útil: **el estrato nacional es real, está en abierto, y su
salida canónica es la norma global.**

🔴 **LO QUE ESTE ESTRATO NO CONCEDE: 25 de los 62 repositorios nuevos no publican concesión en 54
rutas (2 ramas × 27 nombres, `COPYING.LESSER` incluido).** Entre ellos, **los tres repositorios de
la cuenta oficial del VDV** (`VDV301`, `VDV463`, `VDV-435-IoM`), **los tres de la cuenta oficial de
HTNG** (`htng-express`, `Lightweight-Messaging`, `OpenAPI`),
[`laidig/vdv-453-doc`](https://github.com/laidig/vdv-453-doc),
[`UlmApi/freeVDV421`](https://github.com/UlmApi/freeVDV421) y
[`prazska-integrovana-doprava/VDV301CZ`](https://github.com/prazska-integrovana-doprava/VDV301CZ).
📌 **`Patrón 173` llega a su SEXTA pasada con dos emisores más, y el patrón ya tiene su excepción
medida: UIC (Apache-2.0) e IATA-Cargo (MIT) sí conceden.**

🔧 **Y una refutación propia que conviene leer antes de repetir el ejercicio:** la nominación 4 de
la 113 —re-barrer todo el corpus con `COPYING.LESSER`, *«la corrección con efecto legal más directo
de esta KB»*— se ejecutó sobre **85 de los 104 slugs que este corpus publica como `GPL-*`** y halló
**CERO**. `marcplouhinec/opentravelmate` era un **caso único, no una clase**. ⇒ `Patrón 196`.

*(La serie de ruido de esta pasada es la `#54`, publicada en `agents/trending.md`.)*

## 2026-12-29 — pasada 113: **el estrato de las NORMAS DE DISTRIBUCIÓN con nombre propio (`OSDM` de la UIC, `OpenTravel`/OTA, `TransXChange`, `EDIFACT`): 44 repositorios nuevos con la concesión leída, y 22 de ellos no conceden nada**

🥇🥇 **La 112 inventarió el CONTENEDOR del documento de viaje. Esta pasada inventaría la NORMA DE
DISTRIBUCIÓN: cómo se publica un horario, una tarifa y una disponibilidad.** Doce agujas de
artefacto, 358 fichas, 88 positivos de dominio y **44 filas nuevas con la concesión LEÍDA DEL
FICHERO** (44 rutas por repositorio, sin parar en el primer acierto).

**La capa ferroviaria europea tiene dueño, y es permisiva:** la **UIC** publica el modelo abierto
de venta y distribución **bajo Apache-2.0** —
[`UnionInternationalCheminsdeFer/OSDM`](https://github.com/UnionInternationalCheminsdeFer/OSDM)
(96★) más `OSDM-demo-app`, `OSDM-testing` y `OSDM-Converter`, **las cuatro Apache-2.0 leídas del
fichero**— y hay implementación de tercero:
[`mainmatter/reStations`](https://github.com/mainmatter/reStations) (Apache-2.0) sirve la API de
Places del OSDM sobre el padrón de estaciones de Trainline EU, y
[`MENTZSchweiz/ojp-osdm-calculator`](https://github.com/MENTZSchweiz/ojp-osdm-calculator) **une
OSDM con el OJP que la 110 inventarió** — 🔴 **y no concede nada en 44 rutas.**
🔑 **Es la primera vez que esta KB halla un organismo de norma del vertical que SÍ concede**, tras
`Patrón 173` (el emisor de la norma sin concesión) y los dos repos de la OACI de la 111 y 112.

**El estrato `TransXChange` es el más limpio que esta KB ha medido: 28 de 28 fichas son de
dominio (100,0 %)** — y es también el token más largo de las doce (12 caracteres). Aporta 15 filas
nuevas, entre ellas [`RhinogStudio/txc-suite`](https://github.com/RhinogStudio/txc-suite) (MIT),
[`HTenkanen/transx2gtfs`](https://github.com/HTenkanen/transx2gtfs) y
[`aclong/transx_to_linebyline`](https://github.com/aclong/transx_to_linebyline) (MIT).
📌 **Casi todo el estrato convierte TransXChange → GTFS: la norma nacional existe y el ecosistema
la trata como formato de entrada, no de trabajo.**

🔴 **LO QUE ESTE ESTRATO NO CONCEDE: 22 de los 44 repositorios nuevos no publican concesión en 44
rutas (2 ramas × 22 nombres).** Entre ellos **el sitio de publicación del propio OpenTravel**
([`OpenTravel/OTA-Publication-Site`](https://github.com/OpenTravel/OTA-Publication-Site)),
[`api-evangelist/opentravel-alliance`](https://github.com/api-evangelist/opentravel-alliance),
[`ciaranmccormick/transidate`](https://github.com/ciaranmccormick/transidate) (el único validador
que cubre **TransXChange y NeTEx a la vez**) y
[`EdiFabric/edifabric-examples-edifact`](https://github.com/EdiFabric/edifabric-examples-edifact),
que es el único sitio donde esta pasada vio **ejemplos de IATA PNRGOV**.
📌 **`Patrón 173`, quinta pasada: el emisor de la norma publica el esquema y no la licencia.**

**Y las dos aplicaciones terminadas del estrato vuelven a ser copyleft:**
[`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) es **MPL-2.0** (149★) y
[`enroute-mobi/chouette-core`](https://github.com/enroute-mobi/chouette-core) es **AGPL-3.0**,
frente a los parsers y conversores, permisivos casi sin excepción. 🔑 **Cuarta capa consecutiva con
la misma forma** —tras los libros contables (pasada 15), los lectores de MRZ (111) y el contenedor
del pase (112)—: **el estudio compra la LIBRERÍA y construye el PRODUCTO.**

*(La serie de ruido de esta pasada es la `#53`, publicada en `agents/trending.md`.)*

## 2026-12-29 — pasada 112: **las otras tres capas del documento de viaje — el código de barras (`BCBP`), el chip (`eMRTD`) y el CONTENEDOR (`.pkpass`), que estaba entero sin ver**

🥇🥇🥇 **La 111 inventarió lo IMPRESO en el documento (la banda MRZ). Esta pasada inventaría lo CODIFICADO, lo
que está EN EL CHIP y la caja en que el viajero lo lleva.** Tres agujas, 90 fichas, **74 positivos de dominio
y 26 filas nuevas publicadas con la concesión LEÍDA DEL FICHERO** (44 rutas por repo).

| Aguja | `total_count` en GitHub | Positivos de 30 | Precisión | Nuevos para la KB |
|---|---|---|---|---|
| `pkpass` | 256 | **27** | **90,0 %** | 🥇 **27 — el estrato ENTERO era nuevo** |
| `emrtd` | 92 | **26** | 86,7 % | 14 |
| `bcbp` | **96** (el estrato más pequeño medido en este vertical) | 21 | 70,0 % | 15 |

🥇🥇🥇 **EL CONTENEDOR ERA EL HUECO, Y EL TÉRMINO LLEVABA SEIS PASADAS EN EL FILTRO.** `pkpass` está en el
vocabulario de `capa_de()` desde la pasada 106 y nunca produjo una fila. **Un término filtra; no trae.**
Lo más usable, todo permisivo: [`tschoffelen/php-pkpass`](https://github.com/tschoffelen/php-pkpass) (MIT,
**985★**) · [`tutu-wallet/passes-android`](https://github.com/tutu-wallet/passes-android) (**Apache-2.0**,
197★, push de la semana pasada: parsea el pase **y verifica su firma**) ·
[`tomasmcguinness/dotnet-passbook-validator`](https://github.com/tomasmcguinness/dotnet-passbook-validator)
(MIT, 109★) · [`alvinbaena/passkit`](https://github.com/alvinbaena/passkit) (MIT, 121★, Go) ·
[`oscartrevio/passlet`](https://github.com/oscartrevio/passlet) (MIT, **el único que cubre Apple Wallet Y
Google Wallet**).
🔴 **Las dos APLICACIONES terminadas son copyleft** (`fosswallet` GPL-3.0 489★, `passes` GPL-3.0 111★) y **los
motores son permisivos**: tercera capa del vertical con esa misma forma. *Empotrá el motor, no forkees la
aplicación.*

**`BCBP` — 96 repositorios en todo GitHub.** [`georgesmith46/bcbp`](https://github.com/georgesmith46/bcbp)
(MIT, 65★) es el único que **codifica y decodifica**; hay parser en Rust, Java, C#, Node y Python, y
[`amandeep-oss/BoardingPassScanner`](https://github.com/amandeep-oss/BoardingPassScanner) (Apache-2.0) pone el
extremo de captura en Android con push de ayer. 📌 **El permisivo y el copyleft hacen lo MISMO en este
estrato —parsear 60 caracteres—, así que la licencia no cuesta capacidad.**

**`eMRTD` — el chip, un escalón por encima del MRZ** (el MRZ es la llave: de él se deriva la clave BAC/PACE).
Nuevos y permisivos: [`li0ard/tsemrtd`](https://github.com/li0ard/tsemrtd) (MIT) ·
[`chamnan/emrtd-dotnet`](https://github.com/chamnan/emrtd-dotnet) (MIT, pila completa en .NET) ·
[`juncaffe/android-emrtd-reader`](https://github.com/juncaffe/android-emrtd-reader) (Apache-2.0) ·
[`OVD-Kinegram-AG/emrtd-connector-sdk-android`](https://github.com/OVD-Kinegram-AG/emrtd-connector-sdk-android)
(MIT, **y es un fabricante de documentos de seguridad publicando su SDK**) ·
[`slimani-dev/eid-nfc-bridge`](https://github.com/slimani-dev/eid-nfc-bridge) (MIT).
🔴 **Y el emisor de la norma, otra vez sin conceder:**
[`ICAO-TRIP-ISO-WG3/39794-5-AP`](https://github.com/ICAO-TRIP-ISO-WG3/39794-5-AP) (12★), el perfil de
aplicación de la ISO/IEC 39794-5 publicado por el grupo de trabajo de la **propia OACI**, **no tiene concesión
en 44 rutas** ⇒ `Patrón 173`.

🔴 **LAS 8 AGUJAS-PALABRA: 240 FICHAS, CERO REPOSITORIO DE VIAJE.** `availability`, `inventory distribution`,
`credential`, `wallet`, `ledger`, `refund`, `tile` y `spatial` tienen **precisión 0,0 % las ocho**.
`inventory distribution` devuelve **28 cuadros de mando de Blinkit** (comercio rápido indio) y `tile` devuelve
**gestores de ventanas en mosaico**. **Ninguna plataforma, ningún agente, ninguna fila.** ⇒ `Patrón 180`.

**El canal obligado, 13.ª y 6.ª pasada:** 4 regionales → **0 repositorios**; 4 globales → **0 NUEVOS** (6
candidatos vivos, los 6 ya en la KB). **Las 26 filas de esta pasada salieron de tres agujas de formato.**

## 2026-12-29 — pasada 111: **el estrato de DOCUMENTO DE VIAJE (`MRZ` / ICAO 9303): 27 repositorios de dominio en una sola aguja, 22 nuevos tras 110 pasadas, y los ocho que no conceden nada**

🥇🥇 **El estrato más denso que esta KB ha hallado en una aguja.** `MRZ` (*Machine Readable Zone*, la zona de
lectura mecánica del documento de viaje de la **ICAO 9303**) devolvió **30 fichas: 27 de dominio y 22 nuevas**.
**Precisión del término `mrz` sobre las 420 fichas de las 14 agujas: 96,3 %**, la más alta de las 14.
**Toda concesión LEÍDA del fichero**, 22 nombres × 2 ramas = **44 rutas por repo** (`110-D9`).

**14 con concesión permisiva — base utilizable:** `Mattijah/QKMRZScanner` (MIT, 152★) ·
`Mattijah/QKMRZParser` (MIT) · `image-js/mrz-detection` (MIT, 82★, **detecta** la zona antes de leerla) ·
`life-in-the-air/MRZScanner` + `MRZParser` (MIT) · `olexale/flutter_mrz_scanner` (MIT) ·
`yushulx/cmake-cpp-barcode-qrcode-mrz` (MIT) · `mat2718/vision-camera-mrz-scanner` (MIT) ·
`rakibdevs/mrz-parser` (MIT) · `foxanna/mrz_parser` (MIT) · `snifter/MRZCode.NET` (MIT) ·
`newtondev/mrz-parser` (MIT, ⚠️ **sin push desde 2017**) · `4Lexsss/mrz-parser-js` y
`aitooling9/mrz-ocr-cleanup-tool` (MIT, ⚠️ **0★, empujados este mes**) ·
`mercuriete/android-mrz-reader` (**Apache-2.0**, empujado ayer) ·
🥇 **`Shreeshrii/tessdata_ocrb` (Apache-2.0, 89★): los datos entrenados OCR-B de Tesseract específicos de MRZ
— la pieza que falta en casi toda receta de documento.**

🔴 **LO QUE NO ENTRA EN TABLA USABLE, Y SE PUBLICA COMO HUECO:** `alsenet-labs/mrz-scanner` **AGPL-3.0** (121★,
contamina un SaaS entero) · `uwolfer/mrz-scanner` **GPL-3.0** (45★) ·
**`DoubangoTelecom/ultimateMRZ-SDK` (205★): 177 bytes de AVISO DE COPYRIGHT, que no es una concesión** ·
`jllarraz/AndroidPassportReader` (136★), `ZsBT/mrz-java` (73★) y `deft/mrz-parser` (25★): **nada en 44 rutas**.

**Y la aguja `visa`, el caso que dos pasadas venían nombrando sin medir** — es documento **Y** red de pago
**Y** lista de patrocinio laboral: **21 admitidas, 12 positivos de viaje, precisión 57,1 %**. 🔴 **El repo más
estrellado del estrato (`AwesomeVisa/awesome-immigration`, 1.508★) no concede nada**, como tampoco
`Trinkle23897/tuixue.online-visa` (954★), `uxDaniel/visa_rescheduler` (309★) ni `vxwong/spain-visa-monitor`.

🔴 **CINCO SIGLAS DEL VERTICAL, 150 FICHAS, CERO PLATAFORMA NUEVA:** `pms` devuelve **Plex Media Server**,
`ota` devuelve **Over-The-Air**, `gds` devuelve **GDSII y GDScript**, `crs` devuelve **OWASP Core Rule Set** y
`rms` devuelve **root mean square**. **Las dos plataformas reales de esta capa (`OCA/pms`, `Kamra-PMS`) se
hallaron por NOMBRE, no por sigla**, y eso es una instrucción de búsqueda. ⇒ `Patrón 177`.

**El canal obligado, otra vez:** 4 consultas regionales → **0 repositorios, 12.ª pasada consecutiva**; 4
globales → **0 NUEVOS, 5.ª consecutiva**. **Los 32 de esta pasada salieron de `mrz` y `visa`.**

## 2026-12-29 — pasada 110: **el estrato de la NORMA DE PLANIFICACIÓN DE VIAJE (`OJP` / `TRIAS`): 11 repositorios nuevos con la concesión LEÍDA, y los DOS repos del organismo de norma sin concesión en 44 rutas**

### `110-P2d` — Lo que las dos agujas productivas devolvieron, con la licencia leída DEL FICHERO

**`OJP`** es **CEN/TS 17118** (*Open Journey Planning*) y **`TRIAS`** es **VDV 431-2**, la norma alemana de
información al viajero. **Esta KB tenía 2 de los 16 artefactos reales que las dos agujas devuelven.**
Barrido de concesión: **22 nombres × 2 ramas = 44 rutas por repo**, con control positivo y negativo del canal
`raw` antes de juzgar.

| Repo | Licencia (**leída del fichero**) | ★ | Último push | Qué es |
|------|-----------------|---|-------------|--------|
| [openTdataCH/ojp-demo-app-src](https://github.com/openTdataCH/ojp-demo-app-src) | **MIT** (`LICENSE.txt`@main, 1.121 B) | 20 | 2026-12-11 | GUI de demostración de OJP del open-data suizo |
| [andaryjo/trias-client](https://github.com/andaryjo/trias-client) | **ISC** (`LICENSE.md`@main, 720 B) | 21 | 2023-10-10 | Cliente Node.js ligero para APIs TRIAS de transporte público |
| [openTdataCH/ojp-ios](https://github.com/openTdataCH/ojp-ios) | **MIT** (`LICENSE`@main, 1.122 B) | 10 | 2026-11-03 | SDK de Open Journey Planner para iOS y el resto de plataformas Apple |
| [openTdataCH/ojp-js](https://github.com/openTdataCH/ojp-js) | **MIT** (`LICENSE`@main, 1.068 B) | 7 | 2026-12-04 | SDK JavaScript de OJP |
| [JonasJoKuJonas/homeassistant-trias](https://github.com/JonasJoKuJonas/homeassistant-trias) | **MIT** (`LICENSE`@main, 1.062 B) | 7 | **2026-12-18** | Salidas en tiempo real y planificación de viaje (ÖPNV) vía API TRIAS para Home Assistant |
| [openTdataCH/ojp-sdk](https://github.com/openTdataCH/ojp-sdk) | **MIT** (`LICENSE`@main, 1.068 B) | 6 | 2025-06-06 | Meta-repo del SDK de OJP |
| [openTdataCH/ojp-adapter](https://github.com/openTdataCH/ojp-adapter) | 🥇 **Apache-2.0** (**`LICENCE`**@main, 11.357 B, + `NOTICE` 408 B) | 6 | 2025-03-20 | Librería OJP que simplifica el manejo de petición/respuesta |
| [kiliankoe/Trias](https://github.com/kiliankoe/Trias) | **MIT** (`LICENSE`@master, 1.073 B) | 4 | 2020-12-20 | Librería cliente de TRIAS |
| [bliksemlabs/ojp-java-model](https://github.com/bliksemlabs/ojp-java-model) | **EUPL-1.2** (`LICENSE.txt`@master, 13.793 B) | 3 | 2024-04-19 | Genera las clases Java de los XSD de OJP |
| [openTdataCH/ojp-android](https://github.com/openTdataCH/ojp-android) | **MIT** (`LICENSE`@main, 1.068 B) | 2 | 2026-11-10 | SDK Android de OJP |
| [schlpbch/ojp-rest-api](https://github.com/schlpbch/ojp-rest-api) | **Apache-2.0** (`LICENSE`@main, 11.367 B) | 1 | 2021-07-02 | Expone parte de la API OJP como servicio REST |

⚠️ **Nueve de las once tienen menos de 25 estrellas y se publican igual, con el dato delante:** son
**implementaciones de norma**, no productos. **Cinco tienen push de los últimos dos meses de 2026.**
📌 **Nueve de las once son MIT, ISC o Apache-2.0: el estrato es construible.** La excepción es
`bliksemlabs/ojp-java-model` (**EUPL-1.2**, copyleft europeo con cláusula de compatibilidad).

### 🥇 `110-D9` arreglado ANTES de publicar: `LICENCE` con C, y es la tercera KB de la flota que lo paga

`openTdataCH/ojp-adapter` envía su Apache-2.0 en **`LICENCE`** — **el deletreo británico**. Un barrido de
cuatro nombres lo habría publicado como **sin concesión**, que es exactamente el `89-D9` de `retail`
(*«`gs1/GS1DigitalLinkToolkit.js` ships `LICENCE`, the BRITISH spelling»*). ✅ **Esta pasada barrió 22 × 2
desde el principio y lo cazó.** 🔑 **La lección estaba comprada por otra KB de la flota y esta vez se aplicó
antes de pagarla otra vez.**

### 🔴 Y el hallazgo incómodo: **el ORGANISMO DE NORMA publica y NO concede**, por segunda pasada seguida

| Repo | Qué es | Concesión |
|---|---|---|
| [VDVde/TRIAS](https://github.com/VDVde/TRIAS) | **VDV 431-2 TRIAS**, la norma misma | 🔴 **NINGUNA en 22 nombres × 2 ramas = 44 rutas** |
| [VDVde/OJP](https://github.com/VDVde/OJP) | **CEN/TS 17118:2017**, API abierta de planificación de viaje distribuida | 🔴 **NINGUNA en 44 rutas** |
| [openmove/ojp-middleware](https://github.com/openmove/ojp-middleware) | Middleware de OJP a OpenTripPlanner | 🔴 **NINGUNA en 44 rutas** |

🔑 **Los dos repositorios del `VDVde` —el organismo que PUBLICA las normas— son precisamente los dos sin
concesión.** La 109 encontró lo mismo en `openTdataCH/siri-sx` y `hfjelstad/Profile_Documentation_SIRI`.
📌 **El patrón, ya con cinco casos: en esta industria la NORMA se publica en abierto y NO SE CONCEDE, mientras
las IMPLEMENTACIONES de terceros sí llevan MIT.** ⇒ `Patrón 173`. **Para un encargo: el XSD normativo se lee
del repo del organismo pero NO se redistribuye; lo redistribuible es el SDK de tercero.**

### 📌 El campo `license` de la API, contra el fichero: 11 de 11 de acuerdo

`Patrón 166` advierte que el campo `license` de la API es **una aserción de tercero**. Esta pasada **coincidió
con el fichero en las 11 filas**, y se dice igual que se dicen los desacuerdos. 🔴 **La única discrepancia es
de MI lector, no de la API:** la API resuelve **`EUPL-1.2`** y mi `familia_de()` devuelve **`EUPL`** sin
versión (`110-D8`). **Se publica la versión de la API con la procedencia dicha.**

## 2026-12-29 — pasada 109: **una aguja desambiguada devuelve 7 repositorios nuevos verificados el mismo día en que las OCHO consultas obligadas devuelven CERO por décima vez**

### `109-P4` — `SIRI` desambiguada: de 25.597 resultados a 20, 8 y 2

`Patrón 164` dejó la firma de homonimia: *`total_count` alto con `DOMINIO_sí` = 0 en la primera página*.
La nominación 4 pidió probar tres variantes. **Las tres bajan de 5.000, y las tres devuelven dominio:**

| Variante | `total_count` | devueltos | admite `v2` | admitía `pertenece()` | ya en la KB | **NUEVOS** |
|---|---|---|---|---|---|---|
| `SIRI` (desnuda, pasada 108) | **25.597** | 30 | — | **0** | 0 | **0** |
| **`SIRI NeTEx`** | **20** | 20 | 16 | 3 | 7 | **9** |
| **`SIRI-SX`** | **8** | 8 | 7 | 1 | 1 | **6** |
| **`SIRI realtime transport`** | **2** | 2 | 2 | 1 | 1 | **1** |

🔑 **La norma existía y el inventario también; lo que no servía era el nombre de la aguja.** Tres palabras de
contexto convierten 25.597 resultados inútiles en 30 con 16 de dominio. ⇒ `Patrón 168`.

### Las 7 filas nuevas, con la licencia LEÍDA DEL FICHERO y no del badge

| Repo | Licencia (leída) | ★ | Último push | Qué es |
|------|-----------------|---|-------------|--------|
| [openTdataCH/siri-sx-situation-monitor](https://github.com/openTdataCH/siri-sx-situation-monitor) | **MIT** (`LICENSE`@main, 1.068 B) | 7 | 2026-12-21 | Monitor de *situations* SIRI-SX del open-data suizo |
| [openTdataCH/siri-sx-map](https://github.com/openTdataCH/siri-sx-map) | **MIT** (`LICENSE`@main, 1.068 B) | 2 | 2026-05-12 | Cliente/servidor de mapa SIRI-SX |
| [bozsikarmand/budapest-transit-delays-siri-netex](https://github.com/bozsikarmand/budapest-transit-delays-siri-netex) | **MIT** (`LICENSE`@main, 1.077 B) | 0 | 2026-12-17 | **Convierte GTFS y GTFS-RT a NeTEx y SIRI ET/SX, validado contra los XSD oficiales** |
| [hupe1980/siri-transit](https://github.com/hupe1980/siri-transit) | 🥇 **MIT *Y* Apache-2.0** (reparto DOBLE: `LICENSE-MIT` 1.069 B + `LICENSE-APACHE`) | 0 | **2026-12-29** | SIRI (EN 15531) para **Rust y Python**: llegadas, trayectos, posición de vehículo, incidencias |
| [Henningzen/clj-transmodel](https://github.com/Henningzen/clj-transmodel) | **EPL-1.0** (`LICENSE`@main, 11.219 B) | 0 | 2026-08-25 | NeTEx, SIRI (ET/SX/VM) y Transmodel (EN 12896) en Clojure |
| [gatemezing/netex-siri2lc](https://github.com/gatemezing/netex-siri2lc) | **MIT** (`LICENSE`@main, 1.066 B) | 0 | 2026-02-08 | NeTEx/SIRI a *linked connections* |
| [jasperro/dris_rs](https://github.com/jasperro/dris_rs) | **MIT** (`LICENSE`@main, 1.072 B) | 0 | 2026-03-26 | DRIS (panel de información al viajero) desde NeTEx y SIRI |

⚠️ **Cinco de las siete tienen 0 estrellas y se publican igual, con el dato delante:** son
**implementaciones de norma**, no productos. `bozsikarmand/...` y `hupe1980/...` tienen **push de diciembre de
2026** — `hupe1980/siri-transit`, **del día de esta pasada**.

### 🔴 Tres defectos del lector de concesión, los tres arreglados antes de publicar fila alguna

1. 🥇 **`109-D3` — un reparto DOBLE era invisible por construcción.** El lector paraba en el PRIMER fichero
   hallado. `hupe1980/siri-transit` envía `LICENSE-MIT` **y** `LICENSE-APACHE`: **se habría publicado «MIT»,
   que es la MITAD del permiso.** La API, por su parte, decía `Apache-2.0` — **la otra mitad** (`Patrón 166`).
   ✅ Ahora se barren **todos** los nombres y se publica `REPARTO_DOBLE` con la lista.
2. 🔴 **`109-D4` — rama `EPL` mal especificada, calcada de `108-D4`.** El cuerpo de EPL-1.0 **no empieza por su
   título**: empieza por *«THE ACCOMPANYING PROGRAM IS PROVIDED UNDER THE TERMS OF THIS ECLIPSE PUBLIC
   LICENSE»*. El lector devolvía `None` sobre **11.219 B de EPL-1.0 limpia**, y `None` se lee como *sin
   concesión*. **Es exactamente el defecto que la 108 ya había pagado con `EUPL`, en otra familia.**
3. 📌 **`yealexchen/flyai`: la búsqueda web lo da como MIT; `search/repositories` lo da AUSENTE y `raw` no
   encuentra concesión en 20 nombres × 2 ramas.** **No se publica.** Una aserción de un roundup no es un
   hallazgo, y **un 404 tampoco.**

## 2026-12-29 — pasada 108: **seis agujas de norma devuelven 7 repos donde dos devolvieron 36, y una de las seis es un HOMÓNIMO con 25.597 resultados**

### 🔴 Las tres mitades de `108-P2`, las tres REFUTADAS, y la refutación es el hallazgo

La nominación 3 de la 107 decía *«la aguja es el canal productivo; úsese como tal»* después de que
`TransXChange` e `IATA NDC` dieran **34 repos nuevos de 36 de dominio**. Esta pasada sondeó las **seis normas
que quedaban**:

| Aguja | `total_count` | Devueltos | De dominio | **Nuevos para la KB** |
|---|---|---|---|---|
| `ATOC CIF` | 4 | 4 | **3** | **1** |
| `SIRI` | **25.597** | 30 | **0** | **0** |
| `TransModel` | 40 | 30 | **0** | **0** |
| `DATEX II` | 54 | 30 | **2** | **1** |
| `IATA ONE Order` | 2 | 2 | **1** | 0 |
| `EDIFACT PNR` | 2 | 2 | **1** | 0 |
| **TOTAL** | — | **98** | **7** | **2** |

- **`108-P2a`** bar *clase DECENAS (10–99)* de dominio ⇒ **7** 🔴 **REFUTADA por el lado BAJO.**
- **`108-P2b`** bar *≥ 5 nuevos* ⇒ **2** 🔴 **REFUTADA.**
- **`108-P2c`** bar *entre 1 y 4 de las seis dan < 5 de dominio* ⇒ **6 de 6** 🔴 **REFUTADA por el lado ALTO.**

🔑 **Las tres juntas dicen una cosa: el canal de agujas NO es productivo — fueron productivas DOS AGUJAS.**
**La 107 generalizó de n = 2 y esta pasada lo midió a n = 8: 34 nuevos de dos agujas, 2 nuevos de las otras
seis.** ⇒ `Patrón 164`.

### 🥇🥇 `SIRI` — un modo NUEVO de aguja mal formada, y la abundancia es el síntoma

Esta KB tenía una sola regla para esto: **`total_count = 0` ⇒ aguja mal formada, no inventario ausente**
(obligación 82). **`SIRI` devolvió `total_count = 25.597` y CERO repositorios de dominio.** Los diez primeros
son `homebridge/homebridge` (25.595★), `NSRingo/iRingo`, `omlahore/RemoveMacAI`, `Yue-Yang/ChatGPT-Siri`…
**todos sobre el asistente de voz de Apple.** `TransModel` repite el mecanismo contra la metalurgia:
*«Austenite-ferrite TransModel 2.0 for predicting austenite-ferrite phase transformations in low-alloyed
steels»*.

🔑 **Una aguja puede estar mal formada por HOMONIMIA, y la homonimia NO SE PARECE AL CERO: se parece a la
ABUNDANCIA.** 🔴 **`SIRI` es, además, la norma que el propio léxico de capa de esta KB nombra — estaba en el
vocabulario y nunca se había usado como aguja. El vertical la conoce; el buscador no la puede ver.**
⇒ `Patrón 165`.

### ✅ Los repositorios NUEVOS, con la licencia LEÍDA DE LOS BYTES (no del badge)

**Seis filas nuevas verificadas, y las seis entran por agujas que `pertenece()` habría tirado.** Lector v4 con
`%{http_code}` obligatorio, **15 grafías × 2 ramas**, versión atada y contraste de huella:

| Repo | Licencia (leída del fichero) | Bytes · sha₁₂ | ★ | Último push | Qué es |
|---|---|---|---|---|---|
| [`hupe1980/datex2`](https://github.com/hupe1980/datex2) | **MIT OR Apache-2.0** (dual) | 1.069 B `4c4675e2e656` + 11.343 B `17639e28e922` | 0 | **2026-12-29** | DATEX II (norma europea de tráfico y viaje por carretera) como tipos Rust: leer, *stream* y escribir |
| [`Spillgebees/Transmodel`](https://github.com/Spillgebees/Transmodel) | **EUPL-1.2** | 13.792 B `57fb42fbcd0b` | 3 | 2026-12-03 | *Bindings* XML C# fuertemente tipados para **NeTEx y SIRI** |
| [`cdvcz/datex2`](https://github.com/cdvcz/datex2) | **BSD-3-Clause** | 1.514 B `5a0911deb394` | 11 | ⚠️ 2015-01-26 | DATEX II para Java. **~11,9 años sin push: substrato, no dependencia** |
| [`simonrankine/cifter`](https://github.com/simonrankine/cifter) | **Apache-2.0** | 11.357 B `c71d239df917` | 0 | ⚠️ 2020-09-17 | Parser de ficheros ATOC CIF en Python 3 |
| [`heuristic-pedals/atoc2gtfs`](https://github.com/heuristic-pedals/atoc2gtfs) | **MIT** | 1.073 B `e0d88d87bc0f` | 1 | ⚠️ 2024-03-03 | Conversor ATOC.CIF → GTFS en Rust |
| [`AlanMFortunaR/PNRGOVParser`](https://github.com/AlanMFortunaR/PNRGOVParser) | **Unlicense** | 1.211 B `6b0382b16279` | 0 | ⚠️ 2023-10-04 | Parser EDIFACT/PNRGOV → JSON |

🔴 **Y cuatro de dominio SIN NINGUNA CONCESIÓN, barridas a 15 grafías × 2 ramas y las 30 sondas en 404:**
[`oeg-upm/transmodel-ontology`](https://github.com/oeg-upm/transmodel-ontology) (**13★**, ontología Transmodel
que da soporte al modelo NeTEx, push 2021-02-17),
[`SaturnEclipseUK/DATEXIIToolkitJava`](https://github.com/SaturnEclipseUK/DATEXIIToolkitJava) (3★, consume
DATEX II del National Traffic Information Service del Reino Unido),
[`KoDesigns/open-apis`](https://github.com/KoDesigns/open-apis) (2★, catálogo DATEX II · YR · Ruter/Entur) y
[`DATEX-II-EU/DatexII`](https://github.com/DATEX-II-EU/DatexII) (3★, **el repositorio oficial de incidencias de
la propia norma**). 📌 **Son utilizables como referencia y NO como dependencia: sin concesión no hay permiso.**

### 🔴 DOS VECES LA API ACERTÓ DONDE FALLÓ MI LECTOR, Y UNA VEZ AL REVÉS

- 🔴 **`Spillgebees/Transmodel`: mi lector v4 devolvió `DESCONOCIDA` para 13.792 B de EUPL-1.2 limpia**, porque
  **no tiene rama EUPL**. La API dijo `EUPL-1.2` y tenía razón. 🔑 **Y el agravante: esta KB cita EUPL
  **261 veces** en sus ocho ficheros. No es un hueco de conocimiento, es un lector escrito sin consultar lo que
  la KB ya sabía — exactamente el reproche que la 107 se hizo con `Patrón 153`.** ⇒ `108-D4`.
- 🔴 **Y al revés, en la dirección CONTRARIA a la que `retail` midió:** `hupe1980/datex2` ships **`LICENSE-MIT`
  Y `LICENSE-APACHE`** (la convención dual de Rust) y **la API informa sólo `Apache-2.0`**. **El campo
  `license` es UN valor y no puede representar una concesión DOBLE**, así que elige una y calla la otra.
  🔑 **`retail` midió que la API yerra en dirección PERMISIVA; aquí yerra en dirección RESTRICTIVA — esconde la
  opción MIT, que es justo la que un estudio querría.** ⇒ `Patrón 166`.

## 2026-12-29 — pasada 107: **dos estratos de norma de transporte que veinticuatro pasadas no inventariaron, y la plataforma más real entró marcada como FUERA DE DOMINIO**

### 🥇🥇🥇 `TransXChange` — 8 repositorios de dominio, **cero** en la KB

La aguja rotada de esta pasada devolvió **28 resultados, 8 de dominio y NINGUNO ya publicado aquí**. Todos
verificados con el lector v3 (versión atada, `http_code` 200, contraste de huella):

| Repo | Licencia **de los bytes** | Bytes · sha | ★ |
|---|---|---|---|
| [`itsleeds/UK2GTFS`](https://github.com/itsleeds/UK2GTFS) | **GPL-3.0** | 35.147 B · `8ceb4b9ee5ad` ✅huella | 61 |
| [`HTenkanen/transx2gtfs`](https://github.com/HTenkanen/transx2gtfs) | **MIT** | 1.074 B · `29293eef6f7b` | 13 |
| [`Transporter-Project/transxchange-to-gtfs`](https://github.com/Transporter-Project/transxchange-to-gtfs) | **MIT** | 1.104 B · `ac19b70870ad` | 3 |
| [`aclong/docker_for_transx_to_gtfs_conversion`](https://github.com/aclong/docker_for_transx_to_gtfs_conversion) | **MIT** | 1.067 B · `5fe02029671d` | 0 |
| [`schurch/ferry-timetable-parser`](https://github.com/schurch/ferry-timetable-parser) | **BSD-3-Clause** ⚠️ titular sin rellenar | 1.528 B · `b316b52e2f6b` | 1 |
| [`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) | **MPL-2.0** | 16.725 B · `1f256ecad192` | 149 |
| [`planarnetwork/transxchange2gtfs`](https://github.com/planarnetwork/transxchange2gtfs) | 🔴 **NINGUNA** (13 grafías × 2 ramas) | — | 30 |
| [`danbillingsley/TransXChange2GTFS`](https://github.com/danbillingsley/TransXChange2GTFS) | 🔴 **NINGUNA** | — | 21 |

🔴 **El hallazgo de método, y pesa más que la tabla:** `bustimes/bustimes.org` —**149★, plataforma nacional de
transporte público EN OPERACIÓN**— **lo rechazó el filtro de dominio de esta KB**, porque su descripción
(*«Every bus stop, route and timetable, using (Geo)Django and things»*) **no contiene ni una palabra del
vocabulario del vertical**. 🔑 **`Patrón 154` predijo exactamente esto y aquí se cumple sobre el mejor
candidato del barrido: la capa base no se nombra con las palabras del vertical.**

### 🥇🥇 `IATA NDC` — 28 de dominio, sólo 2 en la KB, sobre un plano que esta KB documenta desde la pasada 50

| Repo | Licencia **de los bytes** | Bytes · sha | ★ |
|---|---|---|---|
| [`airtechzone/ndc-xml-172`](https://github.com/airtechzone/ndc-xml-172) | **MIT** | 1.109 B · `9233b48ab55f` | 13 |
| [`open-ndc/ndc-validator`](https://github.com/open-ndc/ndc-validator) | **GPL-2.0** | 18.047 B · `c03cea027b4b` | 7 |
| [`airtechzone/ndc-json-172`](https://github.com/airtechzone/ndc-json-172) | **MIT** (**sha idéntico al xml-172**) | 1.109 B · `9233b48ab55f` | 6 |
| [`jinahya/iata-ndc-bind-2133-javax`](https://github.com/jinahya/iata-ndc-bind-2133-javax) | **Apache-2.0** | 11.357 B · `c71d239df917` ✅huella | 4 |
| [`chrisstina/ndc-json2xml`](https://github.com/chrisstina/ndc-json2xml) | **MIT** | 1.062 B · `6e2e6b7375fb` | 4 |
| [`damadov/iata-ndc-java-api`](https://github.com/damadov/iata-ndc-java-api) | 🔴 **NINGUNA** — y la API **afirma `GPL-3.0`** | — | 5 |
| [`fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator`](https://github.com/fiu-airlab/Next-Generation-Airline-Data-Exchange-Simulator) | 🔴 **NINGUNA** | — | 7 |
| [`mbarrera00/RosettaAir`](https://github.com/mbarrera00/RosettaAir) | 🔴 **NINGUNA** | — | 3 |

📌 **Lo utilizable para un estudio: `ndc-xml-172` + `ndc-json-172` son los *fixtures* oficiales de mensajes NDC
v17.2 bajo MIT.** **Un integrador NDC deja de ser inauditable en cuanto tiene mensajes de muestra
licenciados** — y esta KB llevaba 57 pasadas nombrando el plano NDC sin tenerlos.

### 🔴 Una corrección real en una fila ya publicada

[`RHerAle/SkiNav`](https://github.com/RHerAle/SkiNav) se publicaba como *«AGPL-3.0 + datos CC-BY-SA-4.0»*.
**Su `main/LICENSE-DATA` existe y es la ODC Open Database License (ODbL), 25.278 B, `607680718977`: 0
menciones de Creative Commons, 8 de ODbL.** La KB sabía que el dato viene de OpenStreetMap y **escribió la
licencia que suele acompañar a ese origen en vez de la que el repositorio declara.** ⇒ corregida y tachada.

## 2026-12-29 — pasada 106: **la clase negativa estaba construida con el vocabulario del instrumento, y la obligación que debía verlo no puede**

### 🔴 `106-D3` / obligación 132 — tres de las cuatro agujas eran vocabulario de la capa que se probaba

`106-P3b` selló *«falsos positivos del clasificador por capa sobre `C_86` ≤ 16»* y midió **39 de 86**:

| Aguja que construyó `C_86` | Comparte con la capa `pms_ota_gds` | FP que aporta |
|---|---|---|
| `hotel channel manager` | 🔴 `channel manager` | 21 |
| `tour operator booking engine` | 🔴 `booking engine` | 12 |
| `revenue management hotel airline` | 🔴 `revenue management` | 5 |
| `flight search agent MCP` | ✅ **nada** | **1** |

**Sobre la única aguja limpia: 1 de 22 = 0,0455, y 0 de 22 quitando los dos artefactos reales — POR DEBAJO del
bar sellado.** 🔑 **Lo refutado fue el CANAL, no el instrumento.**
🔴 **El sello eligió `C_86` porque la obligación 130 la midió DISJUNTA del oro, y la obligación 130 es
estructuralmente incapaz de ver la diferencia: mide intersección de SLUGS, y esto es dependencia de
VOCABULARIO.** ⇒ **Obligación 132: disjunto del oro ≠ independiente del instrumento.** ⇒ `Patrón 157`.

### 🥇 El corte por OWNER caza el 94,1 % del filler; `pertenece()` caza 0 de 32

| Filtro | Descarta | «Real» tirado según `pertenece()` | Ruido cazado según `pertenece()` |
|---|---|---|---|
| **owner ≥ 2 repos** | **34 de 86** | 34 | **0** |
| estrellas < 1 | 41 | 41 | 0 |
| estrellas < 2 | 63 | 62 | 1 |
| estrellas < 5 | 82 | 80 | 2 |

**Al LEER los 34 descartes: 32 son fichas de marketing** (*BookingXML*, *Travelopro*, *FlightsLogic*, *Groupy*)
**y 2 son artefactos reales** ([alivnavc/Gen-AI-Travel-Agent](https://github.com/alivnavc/Gen-AI-Travel-Agent),
[alivnavc/Fligh-Search-MCP-Server](https://github.com/alivnavc/Fligh-Search-MCP-Server)).
**Precisión contra el filler: 32/34 = 0,9412.**
🔴 **`pertenece()` da por buenas las 34 de 34: detección 0 de 32 sobre la clase de ruido DOMINANTE.**
🔑 **No es imprecisión, es ceguera estructural: la copia de marketing SOBRE software de viaje es el vocabulario
de viaje más denso que existe, así que un filtro léxico puntúa el filler POR ENCIMA de la capa base.**

### El reparto por capa de las 670 rechazadas, que es lo utilizable de `106-P3a`

**106 recuperadas de 670 (0,1582):** `documento` **29** · `normas_transporte` **28** · `pago` **21** ·
`geo` **12** · `ruteo` **11** · `pms_ota_gds` **5**.
🔴 **`106-P3a` se REFUTÓ por el lado alto (bar: clase DECENAS, 10–99) y la refutación es de FRONTERA, no de
fenómeno: 7 unidades sobre un borde de 99 con denominador 670. La interpretación que até al lado alto —«recuperar
cientos es un pase libre»— era falsa y se retira; el veredicto se respeta tal como se selló.**

### `MobilityData/gbfs` re-confirmada, y una colisión de acrónimo nueva

**`CC-BY (3.0)` · 19.467 B · `e6bc9e9c4747` · `master/LICENSE` · 19 sondas** — el arreglo de `105-D8` aguanta.
📌 **Para la colección de colisiones de esta KB (`GBFS`/`GBF`/*Greedy Best-First Search*): `NeTEx` ≠
[`Pennyw0rth/NetExec`](https://github.com/Pennyw0rth/NetExec) (**6.174★**, *The Network Execution Tool*), que
domina el ranking de la aguja por estrellas.**
🔴 **Y el repositorio insignia: [motis-project/motis](https://github.com/motis-project/motis) (666★) sale
RECHAZADO por `pertenece()` — y es a la vez el control POSITIVO de la puerta de esta KB.**

---

## 2026-12-29 — pasada 105: 🥇🥇🥇 **el filtro de dominio de esta KB rechaza el 81 % de `repos/foundations.md`**

> **Serie de ruido #45.** Ver `agents/trending.md` de esta misma fecha para las agujas y para la corrección de
> licencia que abre la pasada.

Nominación 1 de la 104, **cerrada, cero red** (`compose/pasada105_falso_negativo.json`).

| conjunto | n | rechazados por `pertenece()` | proporción |
|---|---|---|---|
| **lo que esta KB PUBLICA como fundacional** | 824 | **670** | **0,8131** |
| lo mismo, canal `slug` solo | 824 | 745 | 0,9041 |
| **lo que una AGUJA devuelve** (los 45 de artefacto) | 45 | **1** | **0,0222** |

Reparto: `sin_DOMINIO` **653** · `ANTI` **9** · `sin_VIAJE_PROPIO` **8** · aceptados **154** — **suma 824**.

🥇🥇🥇 **81 % de lo propio contra 2 % de lo ajeno. El filtro no mide pertenencia al vertical: mide si la palabra
de la consulta sobrevivió al nombre del repositorio.** Lo devuelto por `travel agent skill` lleva «travel» en el
slug **por construcción**; `graphhopper`, `valhalla`, `motis`, `photon`, `iata-parser`, `osm-to-netex` y
**`MobilityData/gbfs` (933★)** no llevan ninguna palabra del vertical **porque son infraestructura**.
🔴 **`105-P1b` REFUTADA:** quitar la descripción sólo sube el rechazo **9,1 puntos**, no los 20 sellados ⇒ **lo
decide el SLUG**. ⇒ **`Patrón 154`: no usar un filtro de PALABRA como filtro de DOMINIO cuando la capa base no
se nombra con las palabras del vertical.**

### 🔧 La guardia de concesión vacía, al corpus entero — y dos defectos míos que hubo que arreglar antes

**`105-P2a`: 2 de 414 ficheros distintos = 0,0048** contra el bar **0,043**. ✅ **ACIERTO.** 🔑 **El 4,3 % de la
104 era propiedad de SU estrato, no del corpus, y la diferencia va en dirección SEGURA.**

| concesión vacía | bytes | huella | qué le falta |
|---|---|---|---|
| [salaamalykum/Chinese-Muslim-Travel](https://github.com/salaamalykum/Chinese-Muslim-Travel) | **45 B** | `3c55a9a28a9f` | título + copyright, **sin párrafo que conceda**. Consta ya como **la única de su clase en todo el corpus** |
| [bis-med-it/pysdmx](https://github.com/bis-med-it/pysdmx) | **649 B** | `dd74cd0cfb6f` | **concede POR REFERENCIA** (*«licensed under Apache-2.0»*) sin el texto. **Clase distinta: hay que separarlas** |

🔴 **La primera medición dijo `REFUTADA 0,0626` y era MÍA.** `105-D2`: mi extractor de bytes **no admitía el
ESPACIO como separador de millares** y el corpus usa **dos** (`.` **2.915** veces, ` ` **120**) ⇒ `11 351 B`
casaba como `351`, **65 filas inventadas**. `105-D3`: ligué bytes y huella **por posición en la línea**, lo que
no es una ligadura ⇒ **3 falsos positivos**; y el arreglo por adyacencia **perdió el único verdadero positivo**.
⇒ **Tres ligaduras, tres resultados, ninguna fiable; se fue a los bytes.** ⇒ **`Patrón 155`: una fila de esta KB
NO es un registro** —publica varias cifras de bytes y varias huellas por fila—.

## 2026-12-29 — pasada 104: **el estrato de DATOS existe, son 103 corpus, y 74 de ellos no conceden nada**

> **Serie de ruido #44.** Ver `agents/trending.md` de esta misma fecha para las agujas, para la
> **obligación 124** y para el **falso positivo por prefijo numérico** del chequeo de colisión (`104-M2`).

🥇🥇🥇 **La nominación 4 de la 103 —*la consulta de dataset, que nunca se ha corrido*— se corrió.** `104-P4a`
selló **≥ 5** y midió **103** corpus nuevos. **El riesgo declarado de antemano (*«los datasets viven en Hugging
Face y Kaggle»*) NO se materializó:** seis agujas de dato dieron `total_count` **1.474 · 407 · 219 · 620 · 2 · 2**.

| familia leída del fichero | n | lectura |
|---|---|---|
| 🔴 **SIN CONCESIÓN LEGIBLE** (18 grafías × 2 ramas) | **74 (71,8 %)** | **la clase dominante del estrato** |
| MIT | 20 | **1 de ellas sin párrafo operativo** |
| CC0 · CC-BY-4.0 | 2 · 1 | ✅ la familia que `104-P4b` predijo |
| Apache-2.0 · BSD-3 · GPL-3.0 · MPL-2.0 · sin familia | 2 · 1 · 1 · 1 · 1 | |
| **suma comprobada** | **103** | obligación 118 |

`104-P4b` selló **< 0,50** de permisivas de CÓDIGO y midió **23 de 103 = 0,2233**. **ACIERTO**, y en dirección
contraria al hábito de esta KB: **las 1.012 filas fundacionales se filtraron por MIT/Apache/BSD, y un DATO no
se licencia como un CÓDIGO.**

🥇 **Y el estrato de datos destapa lo que tres idiomas de búsqueda de CÓDIGO no destaparon: EMEA.** Los corpus
nuevos incluyen **árabe** (`AFRD`, reseñas falsas, tres dominios — **sin concesión**), **indonesio**
(`IndoHotelABSA`, primer ABSA hotelero a gran escala — **MIT**) y **chino** (`Chinese-Muslim-Travel` — ver
abajo). 🔑 **La pasada 103 midió que la cobertura es función del IDIOMA del canal; esta mide que también es
función del ESTRATO. EMEA no estaba ausente: estaba en los datos, no en el código.**

🔴 **El hallazgo que ninguna predicción pedía: una concesión puede NO CONCEDER NADA.**
`salaamalykum/Chinese-Muslim-Travel` publica un `LICENSE` de **45 B** con el **título** `MIT License` y una línea
de copyright, **sin el párrafo que concede**. Todos los instrumentos de esta KB lo leen `MIT` porque `FAMILIAS`
casa el **título**. **De las 23 permisivas de este estrato, 22 tienen párrafo operativo y 1 no (4,3 %).** La
firma de tamaño es la guardia: las que conceden miden **1.062–11.357 B**; la vacía, **45 B**. ⇒ `Patrón 148`.

## 2026-12-29 — pasada 103: **la nominación mejor puntuada de la 102 pedía medir contra un conjunto de prueba que NO EXISTE — y el detector de columna que iba a hundir el censo vale 16 celdas**

> **Serie de ruido #43.** Ver `agents/trending.md` de esta misma fecha para las agujas y para la
> **obligación 124** (una forma tipográfica no identifica una serie).

**Plano:** nominaciones **1** y **3** de la 102, las dos de **cero red**, resueltas con `open()` + `os.walk` +
`importlib` sobre el clon local. **Ninguna de las dos salió como su nominación prometía.**

### 🥇🥇🥇 `103-M2` — nominación 3 (`102-D7`): el denominador del censo entero vale **16 celdas de 3.637**

`102-D7` decía: *«una tabla `| BSD | 4 | 4 | 4 | 1 |` bajo una cabecera "Licencia" es un recuento, y hoy entra
en el censo. **El censo entero de esta KB descansa en ese denominador.**»* **Descansa. Y el defecto mide
`103-M2` = 16 celdas, el 0,44 %.**

**Tres variantes, las tres en el fichero** (`compose/pasada103_recuento.py`) **para que el descarte sea
auditable y no silencioso:**

| variante | criterio | tablas | ¿caza la que `102-D7` NOMBRA? |
|---|---|---|---|
| **V1** | vocabulario de cabecera (`n`, `total`, `celdas`, `repos`…) | 1 | 🔴 **NO** |
| **V2** | estructura: sin columna SUJETO y licencia en columna 0 | 2 | ✅ sí |
| **V3** ✅ | V2 + probar **las CELDAS** de la columna sujeto candidata | **3** | ✅ sí |

🔑 **V1 no puede ver la tabla de `102-D7` porque sus cabeceras son `Blobs`, `Longitudes crudas`,
`Normalizadas a LF`: ninguna lista razonable de "palabras que cuentan" las contiene.** 🥇 **Y V2 pierde la que
V1 sí caza** (`| Licencia | Repos |` de `repos/foundations.md`), **porque `Repos` es AMBIGUA** — nombra al
SUJETO en una tabla de declaración y al RECUENTO en una de agregación. **Ninguna de las dos es superconjunto de
la otra.** ⇒ **la ambigüedad no está en el NOMBRE de la columna sino en SUS CELDAS**: una columna sujeto
contiene slugs, una de recuento contiene cifras.

| | celdas |
|---|---|
| en tablas de **RECUENTO** | **16** |
| en tablas de **DECLARACIÓN** | **3.621** |
| **SUMA, contra el denominador heredado** | **3.637** ✅ |

🔴 **Hallazgo de regalo — un CUARTO canal de celda que no es declaración:** la tercera tabla entra porque su
cabecera dice **`clase del campo \`urls.license\``**. **No es una columna de licencias: es una columna de
CLASES DE UN CAMPO llamado `license`.** El detector casa `licen[cs]e` **dentro de un NOMBRE DE CAMPO citado**.
⇒ `103-D8`, declarado, no arreglado.

### 🔴 `103-M2` es la SEGUNDA nominación consecutiva que sobreestima su propio alcance

La 102 tuvo que escribir `102-D8` sobre su propia nominación 1 (*«el defecto es de 1.998 celdas arriba» → son
96 de 3.637*). **Esta pasada escribe lo mismo sobre la nominación 3.** 🔑 **Dos de dos. ⇒ una nominación que
cuantifica su propio alcance sin instrumento es una HIPÓTESIS (obligación 111), y el alcance se mide antes de
decidir el orden de trabajo, no después.**

### 🥇🥇 Nominación 1 — el conjunto de prueba de 122 items **no existe**

Ver `Patrón 146`. El fichero que la nominación designa como *conjunto de prueba* guarda **56 items** y **dos
CIFRAS** (`colision: 31`, `sin_palabra_viaje: 35`). ⇒ **`103-P1a` y `103-P1b` IMPUNTUABLES: su denominador no
existe como items.** **Sólo `103-P1c` —el daño colateral sobre los 56— se pudo medir.**

### 🥇 Y lo que `103-P1c` encontró vale más que su veredicto

El diccionario marca **3 de 56 (0,0536)** como NO-industria, bajo el bar de **< 0,10** ⇒ **ACIERTO**. **Pero
los tres son `DevNoshi/site-ensinamentos` (estudio de la Biblia), `LPSS10/Sao-Miguel-Arcanjo` (portal
litúrgico) y `RogerioLimas/bible-mcp` (servidor MCP del texto bíblico): NINGUNO es un repo de viaje.**
🔴 **El diccionario no se equivocó: se equivocó el *gold standard*.** Y la 102 **ya lo sabía** —`102-D3`
declara en prosa que supervivientes religiosos *«llegaron a mi conjunto de la industria»*— **pero nunca lo
corrigió en el artefacto.**

**Y al cotejar `102-D3` contra los datos, falla en las DOS direcciones:**

| `102-D3` nombró | ¿es religioso? | ¿lo caza mi ANTI? |
|---|---|---|
| `DevNoshi/site-ensinamentos` | ✅ sí | ✅ sí |
| `LPSS10/Sao-Miguel-Arcanjo` | ✅ sí | ✅ sí |
| `WandersonGSantos/compra-de-passagens` | 🔴 **NO — es compra de billetes de avión, travel de verdad** | ✅ lo mantiene, correctamente |
| `RogerioLimas/bible-mcp` | ✅ sí — **y `102-D3` NO lo nombró** | ✅ sí |

🔑 ⇒ **`103-D7`: un defecto declarado en PROSA y no arreglado en el ARTEFACTO se convierte en verdad de campo
para la pasada siguiente.** **La 102 escribió su defecto con honestidad ejemplar y dejó la contaminación en el
dato; una pasada después, esa contaminación es lo que puntúa.** ⇒ **obligación 126 propuesta: un defecto que
afecta a un ARTEFACTO se arregla en el artefacto o se marca DENTRO de él, nunca sólo en la prosa.**

## 2026-12-29 — pasada 102: **el arreglo que la nominación proponía NO era el arreglo, y la cifra de riesgo era 93 % una clase que no puede tener el defecto**

**Plano:** la nominación 1 de la 101 — *arreglar `valor_declarado()` y re-medir todo lo que depende de él*.
**Cero red, resuelta antes de sellar.** Ver `agents/trending.md` §Pasada 102 para el plano de agentes.

### 🥇🥇🥇 Tres lectores, 15 fixturas, y las dos propuestas heredadas fallan

| lector | arreglo | fixturas rojas (10 positivas + 5 negativas) | efecto |
|---|---|---|---|
| heredado (99) | — | **5 de 15** | el defecto |
| **variante A** | lookbehind `(?<![\w.\-])`, **el que la nominación pedía** | **2 de 15** | no salva `CC BY 4.0` ni `PolyForm Noncommercial 1.0.0` |
| **variante B** | separador `[,;]` obligatorio, **el otro que pedía** | **2 de 15** | 🔴 fragmenta **141** celdas; valores distintos **510 → 554** |
| **variante C** ✅ | **la COMA sale de la clase del número** | **0 de 15** | **0 celdas conservan métrica** |

🔑 **El mecanismo que ninguna de las dos propuestas veía:** en `CC BY 4.0` la versión va separada del nombre por
un **ESPACIO**, no por un guion, así que ningún lookbehind sobre `[\w.\-]` la protege. **Lo que la protege es
una propiedad del corpus: una cifra de bytes aquí usa `.` o espacio como separador de millares, NUNCA una coma.**
📌 **Las tres variantes quedan en `compose/pasada102_lector_arreglado.py` para que el descarte sea auditable.**

### 🥇🥇 Y el hallazgo que vale más que el arreglo: **obligación 122**

| magnitud | heredado | arreglado |
|---|---|---|
| celdas bajo columna de licencia (625 tablas) | **3.637** | — |
| valores declarados distintos | **510** | **504** (−6 se fusionan) |
| «familia desnuda», TODAS las familias | **1.348** | **1.264** |
| «familia desnuda», **sólo las 8 VERSIONABLES** | **93** | **10** → **5 tras escribir** |

🔴 **De las 1.264 restantes, 1.215 (96,1 %) son `MIT` — que no tiene versión que declarar.** Con `ISC`,
`Unlicense` y `WTFPL`, **1.252 de 1.264 (92,9 %) son familias que NO PUEDEN tener el defecto medido.**
⇒ **(obligación 122) UNA MÉTRICA DOMINADA POR UNA CLASE QUE NO PUEDE TOMAR EL VALOR MEDIDO NO MIDE NADA.**
🔑 **Es `retail` `89-P1` más afilado: allí una clase RESIDUAL absorbía la concentración; aquí la clase dominante
es DEFINICIONALMENTE incapaz de la propiedad, y por eso la cifra parece un hallazgo en vez de un cajón.**

### 🥇🥇🥇 La concesión partida en el TIEMPO deja de ser una frase y pasa a ser un TAG

| repo | tags | último **MIT** | primer **PolyForm** |
|---|---|---|---|
| [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) | 4 | **`v0.1.0`** | **`v0.1.1`** |
| [`sepehr071/iran-insurance-mcp`](https://github.com/sepehr071/iran-insurance-mcp) | 6 | **`v0.2.0`** | **`v0.2.1`** |

MIT **idéntico** en los dos: `1.071 B`, `beb1c534b373`. PolyForm en `HEAD`: `4.956 B`, `97432b428378`
— **reproduce exacto la huella de la 101** (obligación 117: ruta y rama publicadas).
🔴 **La frontera es DISTINTA en los dos repositorios del mismo autor y con una diferencia de CUATRO releases.**
⇒ **quien aplique `Patrón 140` fijando «la v0.1.1 de los dos» se lleva PolyForm Noncommercial creyéndolo MIT.**
**La frontera se BISECA POR REPOSITORIO.**

### 🆕 El QUINTO canal de declaración de este corpus: **el GEMSPEC**

[`nightingaleproject/ruby-ije`](https://github.com/nightingaleproject/ruby-ije) **no tiene fichero de licencia en
32 sondas** (16 grafías × 2 ramas) **y sí declara concesión**: `master/ije.gemspec` dice
`s.license = 'Apache 2.0'` — **cadena NO-SPDX** (SPDX sería `Apache-2.0`).
🔑 **Canales de declaración medidos ya por esta KB: fichero de licencia · `DESCRIPTION` de R · `pyproject` ·
badge de README · y ahora el GEMSPEC.** 🔴 **«Ausencia de fichero» nunca fue «ausencia de concesión», y esta es
la quinta vez que esta KB lo compra en una forma nueva.**

### 🔴 Y una que NO se puede escribir: `EUPL` desnuda EN LA FUENTE, y la publica Eurostat

[`eurostat/restatapi`](https://github.com/eurostat/restatapi) declara en `master/DESCRIPTION`
(`1.120 B`, `16bc1b8c0d02`) exactamente **`License: EUPL`**, sin versión. **La celda de esta KB era FIEL.**
🔑 **El que no declara versión es el upstream, y es el propio organismo europeo que publica la EUPL.**
⇒ **«desnuda» tiene dos causas opuestas —el lector o la fuente— y hasta hoy esta KB las tenía en el mismo
cajón.** Lo mismo con [`eblondel/rsdmx`](https://github.com/eblondel/rsdmx): declara **`GPL (>= 2)`**, un
**RANGO**, y el lector lo vaciaba porque `RE_PAREN` borra el paréntesis donde vive la versión.

---

## 2026-12-29 — pasada 101: **77 de 95 «familias desnudas» no estaban desnudas: el defecto era del LECTOR, y la coincidencia exacta entre dos pasadas lo escondió**

**Plano:** la nominación 1 de la 100 — *escribir las 83 filas*. **Se escribieron 10 celdas.** No por falta de
presupuesto: **porque sólo 18 de las 95 estaban de verdad sin versión.**

| medida | resultado | bar sellado | veredicto |
|---|---|---|---|
| `101-P1a` celdas escritas | **10 de 78** | ≥ 70 | 🔴 **FALLO** (refutada, y por otro mecanismo — obligación 92) |
| `101-P1b` censo tras escribir | **93** | ≤ 25 | 🔴 **REFUTADA**, *y la mitad funcionó* |
| `101-P1c` celdas tocadas fuera de la lista | **0** | 0 | ✅ **ACIERTO** |
| `101-M5` de las 95, **ya traían versión** | **77 (81,1 %)** · desnudas reales **18** | *no sellado* | 🥇🥇🥇 |

### 🔑 El mecanismo, en una línea

`RE_METRICA = r'[,;]?\s*\b[0-9][0-9.,\xa0 ]*\s*B\b.*$'` — la clase **admite espacios**, así que en
`**Apache-2.0**, 11.357 B` el `[0-9]` engancha **el `2` de la versión** y se lo come todo hasta la `B`:

```
"Apache-2.0, 11.357 B c71d239df917"  →  "Apache-"  →  "Apache"
```

🔴 **Sólo se dispara cuando VERSIÓN y MÉTRICA comparten celda — la convención de publicación de esta KB desde la
pasada 84.** **El lector era correcto el día que se escribió; la convención cambió debajo de él.**
**3 de 7 fixturas fallan, con los 4 controles negativos en pie** (`Apache` desnuda sigue `Apache`, `MIT` sigue
`MIT`): el defecto es exactamente de la clase nombrada y no de otra.

### 🔴 Lo caro: la obligación 116 se cumplió al pie de la letra y no sirvió de nada

La 116 dice *«una cifra heredada de una nominación se RE-DERIVA de los bytes antes de usarse como denominador»*.
Esta pasada la cumplió: re-derivó **95** y publicó *«reproduce `100-M3` exacto»* como un ✅.
🔑 **Re-derivó con el MISMO instrumento. Eso no es re-derivar: es repetir.** 🔴 **Y la reproducción exacta —el
hecho de que saliera 95 y no 94 ni 96— se leyó como CONFIRMACIÓN, cuando era la firma de un defecto
determinista.** ⇒ **obligación 121: una cifra se re-deriva con un INSTRUMENTO DISTINTO, o no se ha re-derivado;
y una coincidencia EXACTA con la pasada anterior es motivo de SOSPECHA, no de confianza.**

### ✅ Las 10 celdas que sí se escribieron, por versión destino, con su suma

`EUPL`→**`EUPL-1.2`** 5 · `AGPL`→**`AGPL-3.0`** 2 · `BSD`→**`BSD-3-Clause`** 2 · `Apache`→**`Apache-2.0`** 1
= **10** ✅ *(obligación 118)*. Cada edición anclada con **conteo de coincidencias = 1** en su propia línea
(obligación 113); **68 celdas se dejaron sin tocar antes que arriesgar una edición ciega**, y 68 de esas 68
resultaron ser **falsos desnudos**.

### 🔴 Obligación 120, nueva de esta pasada y medida ANTES de sellar

De los **83** pares `(fichero, línea, familia, repo)` que la nominación 1 entregó, **sólo 11 anclaban hoy**:
desfase **CONSTANTE de +38 en `agents/trending.md` y +28 en `repos/trending.md`** — **el tamaño del bloque que la
propia pasada 100 antepuso a esos dos ficheros después de medirlos.**
🔑 **Un número de línea publicado en un corpus que crece POR ARRIBA caduca en cuanto se escribe.** 🔴 **Y la
trampa es que no se parece a un fallo: en 50 de los 83 la línea heredada apunta a una fila que nombra el repo
correcto y ya trae versión, así que un corrector apresurado la daría por hecha.**


## 2026-12-29 — pasada 100: **57 de 60 bases con «familia desnuda» recuperan su VERSIÓN leyendo el fichero** — 15 resultan recíprocas fuertes, y la línea de título de una CC BY no dice «Creative Commons»

**Plano:** la nominación 3 de la 99 — *devolver a las filas su versión*. **Filas NOMBRADAS, no narrativa.**

| medida | resultado | bar sellado | veredicto |
|---|---|---|---|
| repositorios con versión **leída en sus bytes** | **57 de 60 = 95,0 %** | ≥ 36 | ✅ **ACIERTO** (158 % del bar) |
| filas **corregibles** nombrando repo + versión | **83 de 87 = 95,4 %** | ≥ 20 | ✅ **ACIERTO** (415 % del bar) |

🔑 **Y se dice lo que eso significa, aplicando `retail` `89-P1` a mí mismo: clearar un bar al 158 % y al 415 %
no es una buena medida, es un bar mal puesto.** **El valor está en las 83 filas nombradas, no en el veredicto.**

**Recuperado:** `Apache-2.0` **29** · `GPL-3.0` **11** · `EUPL-1.2` **5** · `MPL-2.0` **4** · `AGPL-3.0` **4** ·
`CC BY-4.0` **2** · `CC BY-3.0` **1** · `BSD-3-Clause` **1**.
🔴 **15 de 57 (26,3 %) son recíprocas fuertes** publicadas hasta hoy como `GPL` y `AGPL` a secas. **La
`AGPL-3.0` alcanza el uso en red: cuatro filas de inventario eran una decisión de arquitectura.**

🥇 **`100-D1`, defecto mío:** busqué CC BY por `Creative Commons Attribution` y **las tres celdas salieron «sin
línea de título»**. La línea 1 real es **`Attribution 4.0 International`** — **no contiene ni «Creative» ni
«Commons»**; en `MobilityData/gbfs` la línea 1 es `Creative Commons Legal Code`, **un encabezado de serie**, y
la 2 dice `Attribution 3.0 Unported`. **Es `Patrón 130`: busqué la familia por el nombre con que YO la llamo.**
🥇 **El arreglo dio el hallazgo: `gbfs` es CC BY-3.0 y las otras dos CC BY-4.0 — dos versiones en la misma
familia desnuda, y `gbfs` es de los sustratos que esta KB más cita.**

🔴 **Los 3 que no resuelven, con la sonda declarada (obligación 82):** `eblondel/rsdmx`, `eurostat/restatapi`,
`nightingaleproject/ruby-ije` — **«SIN CONCESIÓN LEGIBLE EN 44 SONDAS» (22 grafías × 2 ramas), que no es lo
mismo que «sin licencia»**: los tres existen y `ls-remote` resuelve.

## 2026-12-29 — pasada 99: **la API de GitHub no se EQUIVOCA: se CALLA** — 16 de 16 aciertos donde afirma, 0 discrepancias, 7 silencios; y el único repo nuevo del mes declaraba en `LICENCE`, la grafía británica

### 🥇🥇 `99-P5` REFUTADA, y la refutación corrige el relato de esta propia KB

Sellé que el `license.spdx_id` de la API **discreparía** de la familia leída de los bytes en **≥1** de los
repositorios con huella re-comprobada. **Medido sobre 23 repositorios:**

| estado | n | qué significa |
|---|---|---|
| **COINCIDE** | **16** | la API afirma y acierta |
| **LA API NO AFIRMA** | **7** | `NOASSERTION` (4), sin item en `search` (2), error de la API (1) |
| **DISCREPA** | **0** | 🔴 **ninguna** |

🔑 **La 98 escribió *«el campo `license` de la API sobre `98-M6`: 5 de 5 MAL»* y `retail` `89` lo registró
«equivocado en la dirección permisiva». Sobre este estrato el modo de fallo es OTRO: la API es CIEGA, no
mentirosa.** Y la ceguera es cara igual pero de forma distinta: **tres de los siete silencios
—[slasert/DarkPatternGuard](https://github.com/slasert/DarkPatternGuard),
[muneeb-io/skycargo-oss](https://github.com/muneeb-io/skycargo-oss) y
[rok/ssim](https://github.com/rok/ssim)— llevan en sus bytes un título MIT o GPL perfectamente canónico.**
⚠️ **Se declara el alcance: 23 repositorios de los que esta KB ya tenía huella, no el corpus entero.**
**Y los dos `riege` son el caso inverso que la 98 encontró y que aquí se confirma: `UPL-1.0` por la API y
`UPL-1.0` por el título.**

### 🔴 El defecto más peligroso de la pasada fue MÍO, y apuntaba hacia donde esta KB ya cree

`99-D6`: la primera versión del instrumento dejó un bucle muerto que hacía `api.pop(slug)` **sobre el propio
diccionario de respuestas y lo vaciaba**. Imprimió **«DISCREPAN 23 de 23»**. 🔑 **Una cifra dramática,
verosímil, completamente falsa — y en la dirección que CONFIRMA el prejuicio de esta KB sobre la API.**
**Un fallo que concuerda con lo que ya se cree es el que menos preguntas recibe**, y éste sólo cayó porque
23 de 23 es demasiado redondo. 🔴 **Y un segundo, `99-D7`:** detectaba la familia barriendo **el cuerpo entero
a primera coincidencia**, y los textos de licencia **citan otras licencias** — el apéndice de compatibilidad de
la EUPL-1.2 lista GPL/AGPL/LGPL/MPL/EPL, así que `eurocontrol/pybada` salía **GPL**. **Esta KB YA TIENE un
lector por TÍTULO (`pasada78_licencia_por_titulo.py`) y escribí uno peor teniendo el bueno: `Patrón 130`
otra vez, y van tres pasadas.**

### 🆕 El único repositorio nuevo que sobrevivió al `grep`: `unseen1980/awesome-travel`

De **12 candidatos** devueltos por las ocho consultas, **11 ya estaban publicados aquí** (comprobado con
`grep` ANTES de escribir fila: `flyai` 96 coincidencias, `alibaba-flyai/flyai-skill` 53, `TelivityAI/haip` 46,
`wander-agent` 29, `otaip` 29, `michaelpersonal/trip-optimizer` 25, `Yuntu` 21, `pydevcasts/travelai` 20,
`zero-to-mastery/travel-guide` 15, `Danceiny/gotry` 15, `RajveerSingh-24/ai_travel_agent` 14).

| Repo | Licencia (leída por bytes) | ★ | `pushed_at` | Qué es, y qué NO |
|---|---|---|---|---|
| [unseen1980/awesome-travel](https://github.com/unseen1980/awesome-travel) | **MIT** — `master/LICENCE`, **1.077 B, sha256 `7eabcc6d4b52`**, «Copyright (c) 2022 Christos Koutsiaris» | **421** | 2026-12-03 | Índice curado de APIs y recursos para construir una app de viaje. 🔴 **Es DOCUMENTACIÓN, no código ejecutable** — mismo caso que `ddoeppner/awesome-one-record`. Se publica como índice, no como base |

🔴 **Y trae la lección que esta KB compró y vuelve a pagar: `LICENCE`, LA GRAFÍA BRITÁNICA, en `master`.**
Las tres primeras grafías dieron 404; **apareció en el intento 20 de 38** (19 grafías × 2 ramas). **Una sonda
de 3 grafías habría publicado «sin concesión» sobre un MIT perfectamente válido de 421★.** Es `89-D9` de
`retail` y `98-D9` de aquí, **tercera repetición**. 🥇 **Y en este caso la API acertaba (`MIT`) y una sonda
estrecha propia habría fallado: segundo caso en 23 pasadas en que el mejor de los dos canales es la API.**

### 🔑 Nominación 3 de la 98, medida: **el arreglo de `98-D3` sigue SIN un solo caso que lo ejercite**

Barrido el estrato `99-M2` = **105 repositorios** × 9 manifiestos × 2 ramas:

| magnitud | valor |
|---|---|
| repos con **≥1** manifiesto legible | **65 de 105** |
| repos con **≥2** manifiestos | 🔴 **3** (`99-P3` sellaba ≥8: **REFUTADA**) |
| de ésos, con **licencias que discrepan** tras normalizar | 🔴 **0** (`99-P3b`: **REFUTADA**) |

| repo | manifiestos | qué declara cada uno |
|---|---|---|
| [Danceiny/gotry](https://github.com/Danceiny/gotry) | `package.json` + `pyproject.toml` | **MIT** · *(sin campo)* |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | `package.json` + `pyproject.toml` | *(sin campo)* · **Apache-2.0** |
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | `package.json` + `composer.json` | *(sin campo)* · **AGPL-3.0-only** |

🔑 **El arreglo del `break` sigue siendo una HIPÓTESIS, pero ahora es una hipótesis CON DENOMINADOR, y el
porqué se ve: cuando un repo trae dos manifiestos, sólo UNO lleva el campo de licencia.** **En los tres casos,
exactamente uno declara.** 🔴 **Para que el `break` importara haría falta un repo donde los dos declaren, y en
105 no hay ninguno.** **Dos pasadas afirmando que el arreglo hacía falta; ésta mide que, sobre este estrato,
no tiene a qué aplicarse.**

## 2026-12-29 — pasada 98: **8 de 13 «licencias múltiples» eran UNA licencia escrita dos veces** — el recuento cae de 13 a 5 al normalizar, y la API de GitHub falla en 5 de 5 sobre los que quedan

> Barrido del estrato **COMPLETO** `98-M2` = **105 repositorios** (≥5 ficheros de contenido lo citan, **sin
> tope**, desempate `s.lower()` == `sort -f`) con **3.594 sondas de red**
> (`compose/pasada98_lector_mapa.py` + `compose/pasada98_normalizador.py`).
> Denominadores sellados antes de medir: `98-M1` **1.710** enumerados · `98-M2` **105** · `98-M3` **105**
> existen · `98-M4` **92** resolvieron · `98-M5` **13** múltiples en CRUDO · `98-M6` **5** tras NORMALIZAR.

### 🥇 El recuento que la nominación 1 pedía

| | antes de normalizar | después |
|---|---|---|
| slugs con más de un valor de licencia | **`98-M5` = 13** | **`98-M6` = 5** |
| **disueltos** | — | **8 de 13 = 61,5 %** |

⇒ **`98-P1(a)` ACIERTO** (el sello exigía reducción estricta sobre `98-M4` ≥ 60; salió **92**).
🔑 **La 97 escribió la receta (`Patrón 125`) y midió «7 de 12»; implementarla sobre el estrato completo da
8 de 13 por CUATRO mecanismos distintos**, y la distinción importa porque sólo dos son ruido tipográfico:

| mecanismo | n | ejemplo medido |
|---|---|---|
| **misma licencia, otra GRAFÍA** | 3 | `Apache v2.0` ≡ `Apache-2.0` (`openlr`) · `Apache License, Version 2.0` ≡ `Apache-2.0` (`nfe`) · `GNU GPL v3` ≡ `GPL-3.0` (`pyModeS`) |
| **misma familia, sufijo de ALCANCE redundante** | 2 | `AGPL-3.0` + `AGPL-3.0-only` (`flightfabric-desktop`) · `EUPL-1.2` + `EUPL-1.2 with modifications` (`netex-gtfs-converter-java`) |
| 🥇 **EXPRESIÓN, no dos licencias** | 2 | `Apache-2.0 OR MIT` (`camt053`) → el licenciatario **elige** · `MIT AND LicenseRef-EASA-ANP` (`phonometry`) → la referencia **no es SPDX y hay que leerla** |
| 🔴 **DOS DECLARACIONES DE AUSENCIA leídas como dos licencias** | 1 | `lyestarzalt/x-dispatch`: `LICENSE` dice **PROPIETARIA** y `package.json` dice **UNLICENSED** ⇒ **CERO licencias, no dos** |

🔑 **El cuarto mecanismo es el caro y es el que el paso 3 de `Patrón 125` existe para atrapar:** `UNLICENSED`
es el marcador de npm para **ausencia de concesión**, no una licencia, y un `len(set(...))` lo cuenta como «una
más». **Para un estudio, `PROPIETARIA` y `UNLICENSED` no son dos permisos: son dos maneras de decir que no hay
permiso**, y archivarlas juntas con `MIT` es un error de tipo, no de conteo.

### 🥇🥇 Los 5 que SOBREVIVEN — y por qué ninguno de los tres «nuevos» contesta la pregunta del sobre

| Repo | mapa normalizado | ★ | dirección DATO vs CÓDIGO |
|------|------------------|---|--------------------------|
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | `AGPL-3.0-only` (código) · **`ODbL-1.0`** (`data/LICENSE`) | **1.693** | 🥇 **DATO MÁS PERMISIVO** |
| [public-transport/transitous](https://github.com/public-transport/transitous) | 7 licencias en 12 rutas vía `REUSE.toml` + `LICENSES/` | **794** | **IGUAL** (ambos en clase 0) |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | `AGPL-3.0-only` + `AGPL-3.0-or-later` + **`CC-BY-4.0` sin ruta** | 1 | **SIN RUTA DE DATOS** |
| 🔴 [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) | **CONTRADICCIÓN: `OSL-2.1` vs `EUPL-1.2`** | 3 | **SIN RUTA DE DATOS** |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | `GPL-3.0-only` (`COPYING`) + **`GPL-3.0-or-later`** (el AVISO en `LICENSE.md`) | 17 | **SIN RUTA DE DATOS** |

🔴 **`98-P1(c)` REFUTADA, y el sello cerró esa puerta por adelantado.** Exigía una dirección distinta de `IGUAL`
y de `SIN-RUTA-DE-DATOS` **sin poder usar `openflights` ni `transitous`** (ya leídos y publicados por la 97), y
**los otros tres son los tres `SIN-RUTA-DE-DATOS`.** La respuesta volvió a estar donde ya estaba.

🔴 **`98-P1(b)` REFUTADA, y la refutación mide la COTA, no el mundo.** Sólo **1** de los 13 estaba fuera de las
12 entradas que la 97 ya había leído —**`mgoberfield/GIFTs`**— y **sobrevive** (su `-or-later` es alcance real,
no grafía): **0 de 1 disueltos, contra el ≥ 1/3 sellado.** 🔑 **Una cota cuyo denominador lo decide la lista de
publicaciones de la pasada anterior no es una cota.** Es `89-P1` de `retail` con el signo cambiado: allí la cota
se cumplió al doble y no midió nada; aquí se refuta sobre **n = 1** y tampoco mide nada. **Se puntúa REFUTADA
porque el falsador disparó, y se declara que el denominador es 1.**

### 🥇🥇🥇 `98-D5` — **EL INSTRUMENTO NO SABÍA LO QUE SUS PROPIAS TABLAS SABEN**

Los **dos únicos** cuerpos del estrato que el lector devolvió como `ILEGIBLE` son
[riege/cargoxml-jaxb](https://github.com/riege/cargoxml-jaxb) (2★) y
[riege/one-record-converter](https://github.com/riege/one-record-converter) (13★), los dos del plano de **carga
aérea** (Cargo-XML / IATA ONE Record). Leídos a mano: **los dos son `UPL-1.0`, la Universal Permissive License —
de las más permisivas que existen, más que MIT en materia de patentes.**

🔴 **Y no es una familia nueva: `agents/top.md` y `repos/foundations.md` las publican COMO `UPL-1.0` desde
pasadas anteriores, con tamaño y huella.** El lector de mapa de la 97 y el de esta pasada devolvían `ILEGIBLE`
**sobre los mismos ficheros que las tablas ya tenían resueltos.**

Medida sistemática de la brecha, con el **normalizador** como juez:

| | n | ejemplos |
|---|---|---|
| familias que el lector **reconoce** | **33** | — |
| 🔴 **familias que estas tablas PUBLICAN y el lector NO resolvía** | **6** | **`UPL-1.0` · `MIT-0` · `Etalab-2.0` · `CC-BY-3.0-IGO` · `EUPL-1.1` · `OLFL-1.3`** (+ `BSL-1.1`, grafía de Business Source) |

**Las seis están ahora en `FAMILIAS_DE_TABLA`, con una fixtura por familia y colocadas LAS ÚLTIMAS en la cadena
de resolución, para no cambiar ni un veredicto heredado.** Re-barridos los 15 no-resolutores: **2 resuelven**,
y `98-M4` sube de **90 a 92 de 105 (87,6 %)**.

🔑 **Es `96-D4` por tercera vez consecutiva y en su forma más pura.** La 96 lo dijo así: *«"añádase el canal X"
casi siempre quiere decir "impleméntese la receta X que ya está escrita"»*. **Aquí no era una receta escrita:
era un DATO ya publicado, con huella sha256, que el instrumento no consultaba.**
📌 **La contramedida es barata y queda nominada: sembrar la tabla de familias DESDE lo que las tablas publican,
y que la puerta lo compruebe.** ⇒ `Patrón 130`.

### 🔴 `98-D7` — **UNA HUELLA PUBLICADA QUE NO REPRODUCE, Y ES LA PRIMERA VEZ QUE SE RE-COMPRUEBA UNA**

`agents/top.md:1947-1945` publica los dos ficheros de `riege` como **1.873 B, sha256 `a217930c3503`**, y dice
expresamente *«los mismos bytes»*. **Medido hoy: 1.871 B, sha256 `d4a5559ce0ab`** — los dos ficheros siguen
siendo idénticos **entre sí**, pero **no a lo publicado**.

🔑 **Dos bytes y una huella distinta. No se puede decidir desde aquí si el fichero cambió o si la medida
anterior estaba mal, y se declara así.** 🔴 **Lo que sí se puede decir es que ésta es la PRIMERA vez en esta KB
que una huella publicada se vuelve a comprobar: una huella sirve exactamente para esto y llevaba pasadas sin
usarse.** ⇒ Nominado: re-comprobar las huellas publicadas, que es **cero descubrimiento y todo verificación**.

### 🔴 El campo `license` de la API sobre los 5 de `98-M6`: **5 de 5 mal, y 2 de ellos CIEGOS**

| Repo | mapa leído | API dice | veredicto |
|---|---|---|---|
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | AGPL-3.0-only **+ ODbL-1.0** | `AGPL-3.0` | **INCOMPLETO** — esconde el dato usable |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | AGPL-3.0-or-later **+ CC-BY-4.0** | `AGPL-3.0` | **INCOMPLETO** — y pierde el `-or-later` |
| [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) | **OSL-2.1 vs EUPL-1.2** | `EUPL-1.2` | **INCOMPLETO** — elige una de una contradicción y no dice que eligió |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | GPL-3.0-or-later | `NOASSERTION` | 🔴 **CIEGO** |
| [public-transport/transitous](https://github.com/public-transport/transitous) | 7 licencias en 12 rutas | `null` | 🔴 **CIEGO** |

⇒ **`98-P6` ACIERTO** (el sello pedía > 50 % mal reportados sobre un `98-M6` ≥ 4; salió **5 de 5 = 100 %**).
🔴 **Las tres incompletitudes van TODAS en la dirección cara: ocultan la licencia MÁS PERMISIVA del repositorio.**

🥇 **Y la inversión que esta pasada tiene que declarar contra sí misma: sobre los dos `riege`, la API acertó
(`UPL-1.0` en los dos) y el lector de esta KB estuvo CIEGO.** Veintidós pasadas midiendo que el campo de la API
es un aserto de tercero incompleto, y **el primer caso en que uno de los dos canales es claramente mejor que el
otro, el mejor es la API.** **Se publica porque es verdad, no porque convenga.**

## 2026-12-29 — pasada 97: **los cinco locus nuevos resolvieron 0 de 60 y los dos heredados 50 de 50** — el «séptimo paso» que la 96 nominó añade cero cobertura sobre el sustrato que esta KB más cita

> Barrido de **siete locus** sobre **104 repositorios** con **1.596 sondas de red**
> (`compose/pasada97_lector_mapa.py`). Denominadores sellados antes de medir: `97-M1` 1.699 enumerados ·
> `97-M2` 60 sorteados · `97-M3` 60 existen · `97-M4` **50 resolvieron** · `97-M5` 2 con más de una licencia.

| locus | resolvió sobre `97-M3` = 60 | |
|---|---|---|
| 1 — fichero de concesión en la raíz | **50** | heredado |
| 2 — manifiesto del ecosistema | **22** | heredado (`96-D4`) |
| 3 — `REUSE.toml` | **0** | **nuevo** |
| 4 — `.reuse/dep5` | **0** | **nuevo** |
| 5 — `LICENSES/<SPDX>.txt` | **0** | **nuevo** |
| 6 — subpaquete con fichero propio | **0** | **nuevo** |
| 7 — directorio de datos con fichero propio | **0** | **nuevo** |

⇒ **`97-P2` REFUTADA.** 🔴 **Y el sello ya había medido el mecanismo antes de empezar:** en los 6.966.380 B del
corpus, **fuera** de la ventana de procedencia de la 96, `REUSE.toml` pega **39** veces, `LICENSES/` **36** y
`.reuse/dep5` **13**. **El canal estaba nombrado, tabulado y medido desde la 96; lo que no estaba era en el
instrumento.** Es `96-D4` por segunda vez, y la lección es la misma: **con 7 MB y veintiún pasadas de
vocabulario propio, «añádase el canal X» casi siempre quiere decir «impleméntese la receta X que ya está
escrita».**

### 🥇 El control positivo, y por qué el 0 de 60 es una medida y no un instrumento roto

[public-transport/transitous](https://github.com/public-transport/transitous) (**794★**, push de hoy) devuelve
**7 licencias en 12 rutas** vía `REUSE.toml` + `LICENSES/`: `feeds/**.json` y `website/data/*.json` en
**CC0-1.0**, y siete ficheros en `LICENSES/`. ✅ **El parser lee REUSE.** 🔴 **REUSE es REAL y es RARO: 2 de 104
repositorios del sustrato lo usan.**

### 🥇 Repos nuevos publicados esta pasada — los que el mapa resolvió y el escalar no habría visto

| Repo | Licencia (leída, por ruta) | ★ | Último push | Por qué importa |
|------|---------------------------|---|-------------|-----------------|
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | **código AGPL-3.0** (`LICENSE`) · 🥇 **datos ODbL-1.0** (`data/LICENSE`) | **1.693** | 2026-12-03 | Aeropuertos, aerolíneas y rutas. **El único caso del sustrato donde el dato es más permisivo que el código** — y la API publica `AGPL-3.0` a secas, escondiendo la mitad usable |
| [gtfs-zone/gtfs-zone-feed-list](https://github.com/gtfs-zone/gtfs-zone-feed-list) | **AGPL-3.0-or-later** el código vía `REUSE.toml`; **CC-BY-4.0 declarada en `LICENSES/` y SIN RUTA** | 1 | 2026-12-28 | Segundo usuario de REUSE del sustrato. Su `REUSE.toml` dice literal que `data/` *«keeps each source catalog's license»* ⇒ **el mapa apunta FUERA del repositorio** |
| [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | **`MIT AND LicenseRef-EASA-ANP`** (`pyproject.toml`) + **MIT** (`LICENSE`) | 148 | 2026-12-29 | Ruido aeroportuario con el modelo ANP de EASA. **Conjunción, no disyunción: las dos aplican**, y `LicenseRef-` no es un identificador SPDX registrado |
| 🔴 [datex2-tools/datex2-xml2json](https://github.com/datex2-tools/datex2-xml2json) | 🔴 **CONTRADICCIÓN: `LICENSE.md` = OSL-2.1 · `pyproject.toml` = EUPL-1.2** | 3 | 2026-12-19 | DATEX II a JSON. **No es un mapa de rutas: es un defecto del repositorio**, y las dos son copyleft de familias distintas. **No incorporar sin preguntar al autor cuál rige** |
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | 🥇 **CC-BY-3.0** (corregido: estaba como «ilegible») | **933** | 2026-12-17 | **La especificación GBFS.** La API dice `NOASSERTION`; el fichero dice `Creative Commons Legal Code / Attribution 3.0 Unported` en dos líneas |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | 🥇 **GPL-3.0-or-later** (corregido: estaba como «ilegible») | 17 | 2025-12-29 | IWXXM desde TAC meteorológico. **El `-or-later` sólo vive en el AVISO; el título de una GPL nunca lo dice** |

🔴 **`gbfs` llevaba publicada como «fichero sin concesión legible» siendo CC-BY-3.0, que es incorporable con
atribución.** Es una especificación de 933★ de la que cuelga medio plano de movilidad de esta KB, y **la
clasificación errónea iba en la dirección que hace descartar algo usable.**

## 2026-12-29 — pasada 96: **el espejo del censo mundial no es un canal con una tasa: es una FUNCIÓN ESCALÓN en el id del feed** — 0 % de fallo por debajo de `mdb_source_id 2600`, **97,9 % a partir de 3200**

> La 95 midió el canal espejo (`urls.latest`) en **97,73 %** y recomendó construir contra él.
> Esta pasada lo midió sobre una **muestra aleatoria estratificada de 166 feeds sorteada del
> catálogo entero (semilla 96, declarada en el sobre)** y obtuvo **66,87 %**. La diferencia no
> es ruido: es **qué feeds se miraron**.

### 🥇🥇🥇 El hallazgo: la cobertura del espejo depende del id, no de la región

| corte | descargas 200 | 404 | tasa de fallo | n |
|---|---|---|---|---|
| `mdb_source_id < 2600` | **89** | **0** | **0,00 %** | 89 |
| `mdb_source_id < 3000` | 99 | 8 | 7,48 % | 107 |
| `mdb_source_id ≥ 3000` | 12 | 47 | 79,66 % | 59 |
| **`mdb_source_id ≥ 3200`** | **1** | **46** | **97,87 %** | 47 |

Mediana del id entre los **200**: **1.195**. Mediana entre los **404**: **3.499**. **Los dos
grupos casi no se solapan.**

🔑 **`urls.latest` del censo mundial es una PROMESA, no un canal: el bucket espejo contiene la
mitad vieja del catálogo y prácticamente ninguno de los ~600 feeds más nuevos.**

🔴 **Y por eso el 97,73 % de la 95 no era una propiedad del canal, sino de su muestra.** Esta
pasada no lo deduce: lo mide con un sorteo aleatorio sobre el catálogo completo.

### Cómo se descartó que fuera un error de dirección (y no de objeto)

Obligación heredada de `95-D4` —*«un código que no distingue «no existe» de «rechazado» no es
un control»*— aplicada en la dirección contraria:

1. **Las dos formas del endpoint de GCS dan el MISMO resultado** sobre el mismo objeto:
   `storage.googleapis.com/mdb-latest/<nombre>.zip` → **404** y
   `storage.googleapis.com/storage/v1/b/mdb-latest/o/<nombre>.zip?alt=media` → **404**;
   sobre un objeto que sí está, **200** y **200**. **La dirección no es el problema.**
2. **El cuerpo del 404 lo dice literalmente**: `No such object: mdb-latest/us-mississippi-biloxi-coast-transit-authority-gtfs-3525.zip`.
3. **Los 55 fallos son `404`, no `000`.** 🔑 **Un `404` con cuerpo SÍ es un control: distingue
   «el objeto no está» de «el proxy me cortó», que es justo lo que `95-D4` denunció que `000`
   no puede hacer.**

### Los cinco denominadores de esta pasada, por región

| región | `E1` enumerados | `E2` sorteados | `E3` descargados | `E4` abiertos | `E5` con `feed_info.txt` |
|---|---|---|---|---|---|
| North America | 968 | 45 | 37 | 37 | **31** |
| EMEA | 771 | 45 | 24 | 23 | 12 |
| APAC | 93 | 45 | 33 | 33 | 21 |
| LATAM | **31** | **31** | 17 | 16 | 13 |
| **muestra (NO el mundo)** | 1.863 | 166 | 111 | 109 | **77** |

🔴 **El total es DE LA MUESTRA.** Las fracciones de muestreo son **0,046** (NA), **0,058**
(EMEA), **0,484** (APAC) y **1,000** (LATAM): la muestra **sobre-representa a propósito** las
regiones pequeñas y **ninguna cifra se agrega a un total mundial sin re-ponderar**.

### 🥇🥇 El repositorio-dato de la pasada, y por qué cambia la cuenta de LATAM

**[MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs)**
(358★) publica su censo como CSV en
`storage.googleapis.com/storage/v1/b/mdb-csv/o/sources.csv?alt=media` (**200**, 1.261.170 B,
`text/csv`, 3.794 filas de datos, 29 columnas). **Trae `location.country_code` como columna de
primera clase**, que es lo que hace posible un corte regional MEDIDO y no inferido
(obligación 59).

🔑 **Y contestado desde ahí: LATAM tiene 31 feeds GTFS elegibles EN TODO EL CENSO MUNDIAL.** No
31 en la muestra: **31 en el mundo**, contra 968 de North America y 771 de EMEA. **Cuatro
pasadas llamando «hueco» a LATAM y el hueco es la POBLACIÓN, no la medida.** Por eso LATAM se
muestreó al **100,0 %** y aun así queda por debajo del `n_min_adopcion = 30` sellado en `E5`.

🔴 **Dos defectos de calidad del PROPIO censo, medidos y declarados:**
- **`'US '` con espacio final es un valor de país distinto de `'US'`**, con **4 feeds** reales
  detrás (City of Miami Beach, City of Miami Gardens, Bustang Outrider, Pahto Public Passage).
  **Un pipeline que agrupe por el valor crudo parte Estados Unidos en dos cubos.**
- **`'unknown'` es un literal de 25 filas** en la columna de país. No es nulo: es la cadena.
- Y el censo trae **3.794 filas de datos** donde la 95 registró **3.795**: una fila de
  diferencia que esta pasada **no explica** y no presenta como hallazgo.

### El locus del manifiesto, por fin EJECUTADO (`96-D4`) — seis repositorios resueltos

| repo | concesión | locus que la decide |
|---|---|---|
| [UrbanAnalyst/gtfsrouter](https://github.com/UrbanAnalyst/gtfsrouter) | **GPL-3** | `main:DESCRIPTION` (R) — **sin fichero de licencia** |
| [tilltnet/mobilityfeed](https://github.com/tilltnet/mobilityfeed) | **MIT** | `main:DESCRIPTION` (R) — **sin fichero** |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | **MIT** | `master:package.json` — **sin fichero** |
| [gs-ysingh/travel-mcp-server](https://github.com/gs-ysingh/travel-mcp-server) | **ISC** | `main:package.json` — **sin fichero** |
| [prakashsanker/flights-mcp-server](https://github.com/prakashsanker/flights-mcp-server) | **MIT** | `master:package.json` — **sin fichero** |
| [tanayshah11/travel-mcp-server](https://github.com/tanayshah11/travel-mcp-server) | **MIT** | `main:pyproject.toml` — **sin fichero** |

🔴 **Seis filas que un barrido de ficheros de licencia devuelve como «sin licencia», y cuatro
de ellas esta KB ya las tenía archivadas así.** Ver `96-D4`: el procedimiento estaba escrito
desde la pasada 75 y **no estaba en el instrumento**.

### 🔴 Dos defectos del lector, cazados por fixtura ANTES de publicar

- **`96-D6`** `re.DOTALL` convierte `^License:\s*(.+)$` en un patrón de **fichero entero**:
  el valor capturado medía 1.200 B, fallaba la guarda de longitud y la función devolvía `None`.
  **`gtfsrouter` y `mobilityfeed` salieron AMBOS como «sin concesión en 9 manifiestos».**
  🔑 Es `89-D6` de `retail` al revés —allí fue escribir `[^\n]` creyendo que era «cualquier
  carácter menos salto de línea»; aquí es **encender DOTALL donde hacía falta semántica de
  línea**— y **falló en la MISMA dirección cara**.
- **`96-D7`** 🔴🔴 **La sección 13 de la GPL-3.0 se titula literalmente «Use with the GNU
  Affero General Public License»**, y la frase aparece **tres veces** en el cuerpo de toda
  GPL-3.0 (líneas 552, 556 y 559 de `AIS-catcher`). ⇒ **un test de subcadena para `Affero`
  clasifica mal el 100 % de las GPL-3.0, no un caso raro.**
  [jvde-github/AIS-catcher](https://github.com/jvde-github/AIS-catcher) salió **AGPL-3.0** y es
  **GPL-3.0**. 🔑 **La 95 era inmune POR ACCIDENTE** (su patrón exigía mayúsculas exactas y la
  referencia va en capitalización normal): **mi «mejora» de añadir `re.I` introdujo el
  defecto.** **Una mejora sin fixtura de regresión es una apuesta.** La familia GNU pasa a
  resolverse **por TÍTULO**, con `Version N` pegado al nombre.

### Límites de canal medidos en esta pasada

✅ **FUNCIONA:** `storage.googleapis.com` en sus **dos** formas · el CSV del censo
(`mdb-csv/sources.csv`, 200) · `raw.githubusercontent.com` (200) ·
`gh api search/repositories` · `git ls-remote --symref` —**que resolvió `trunk` como rama por
defecto de `apache/ofbiz`**, donde suponer `main`/`master` habría dado «no existe»— ·
`WebSearch` (las 8 consultas obligadas).
🔴 **NO FUNCIONA:** `files.mobilitydatabase.org` y `bit.ly` (**403 del proxy**, con traza
`[agent-proxy]` explícita) · `curl -sI` (**403, 18.ª pasada**) · la cabecera `Range`
(`95-D3`) · `gh api repos/{slug}` (403) · **`search/repositories` para un NOMBRE DE FICHERO**
(tres consultas, `total_count` 0 las tres).

## 2026-12-28 — pasada 95: **`licenses.txt` existe en la norma y en 0 de los 80 feeds ABIERTOS (`D3'`)**, mientras un campo que la norma NO define viaja en 6 de los 17 (`D3''`) que traen `feed_info.txt` — y el canal del operador está 20 veces más cerrado que el del espejo

**Nueve repositorios con la concesión LEÍDA AL CUERPO** (18 grafías × 2 ramas por `raw.githubusercontent.com`),
y **dos** cuya concesión **no estaba en ningún fichero de concesión sino en el manifiesto del ecosistema**
(`95-D2`). **Nunca el campo `license` de la API**, que esta pasada vuelve a pillar fallando.

### La respuesta a `G94-6`, con los tres denominadores declarados ANTES de medir

| | `D1` enumerados | `D2` descargados | `D3` abiertos | con `licenses.txt` |
|---|---:|---:|---:|---:|
| **canal DIRECTO** (dominio del operador) | 225 muestreados de **6.958** | 🔴 **11 — 4,89 %** | **5** | **0** |
| **canal ESPEJO** (`storage.googleapis.com/mdb-latest`) | 88 muestreados de **2.650** | ✅ **86 — 97,73 %** | **80** | 🔴 **0 — 0,00 %** |

🥇 **`D3' = 80` supera el `n_min_adopcion = 30` SELLADO EN EL SOBRE, así que la cifra es PUBLICABLE: la adopción
de `licenses.txt` en el mundo medible es CERO.**
🔑 **Y la obligación 82 vuelve a pagar la pasada entera: «denegado» era «denegado POR ESA RUTA».** Con el canal
directo, `D3 = 5` y la nominación se quedaba INPUNTUABLE. **La ruta no obvia estaba dentro del propio
artefacto** — `urls.latest`, el espejo que aloja MobilityData — **y multiplica el rendimiento del canal por 20.**

### 🥇🥇🥇 Dónde vive el permiso HOY: un campo que la norma no define

| declaración | presencia (con su denominador PEGADO) | ¿la define la referencia GTFS? |
|---|---:|---|
| **`feed_license`** (columna de `feed_info.txt`) | **6 de 17** feeds con `feed_info.txt` | 🔴 **NO — `0` menciones en 152.127 B** |
| `urls.license` (campo del CATÁLOGO) | **12 de 28** | n/a — no es GTFS |
| **`licenses.txt`** (fichero de la norma) | 🔴 **0 de 80** | ✅ **SÍ — 3 menciones** |
| `attributions.txt` (fichero de la norma) | 🔴 **0 de 28** | ✅ **SÍ — 5 menciones** |

🔑 **DOS mecanismos oficiales a cero y uno extraoficial en uso.** **La industria resolvió el problema antes que
el comité y por otra vía; el comité especificó una vía distinta y todavía no la usa nadie.**
🔴 **`G94-5` se extiende a un TERCER artefacto:** `aiomobilitydatabase` tampoco menciona `licenses.txt`,
`license_spdx_id` ni `licensed_table_name` en ningún fichero. **Tres de tres implementaciones del plano
desconocen el estándar.**

### El censo de ficheros de un feed real, sobre `D3' = 80`

Todas las cifras de este párrafo van sobre el MISMO denominador, **`D3' = 80` feeds ABIERTOS**:
`agency.txt` · `routes.txt` · `stop_times.txt` · `stops.txt` · `trips.txt` **79 de 80 (98,75 %)** · `calendar.txt`
**77** · `calendar_dates.txt` **70** · `shapes.txt` **69** · `feed_info.txt` **58 (72,50 %)** ·
`fare_attributes.txt` **24** · `transfers.txt` **23** · `fare_rules.txt` **21** · `frequencies.txt` **17** ·
`areas.txt` · `booking_rules.txt` · `linked_datasets.txt` **7** · `translations.txt` **4** · `pathways.txt` **3** ·
`levels.txt` · `attributions.txt` · `rider_categories.txt` **2** · **`licenses.txt` 0** · **`timeframes.txt` 0**.
**48 ficheros distintos.**
📌 **`licenses.txt` queda por debajo del opcional más raro que SÍ se usa.** No es «poco adoptado»: **es cero,
en un corpus donde hasta `rider_categories.txt` aparece dos veces.**

### 🔴 `95-D1` — `89-D3` DE `retail`, RENACIDO, Y EN LA DIRECCIÓN CARA

[CUTR-at-USF/gtfs-realtime-validator](https://github.com/CUTR-at-USF/gtfs-realtime-validator) (99★) salió
clasificado **`PROPIETARIA`**. **Es Apache-2.0.** Su `LICENSE` de 620 B dice, en este orden:

```
Copyright (C) 2015-2019 Nipuna Gunathilake, University of South Florida
All rights reserved.

Licensed under the Apache License, Version 2.0 (the "License");
```

🔑 **El clasificador exigía el marcador del TEXTO COMPLETO (`Version 2.0, January 2004`) y esto es la CABECERA
CORTA de Apache-2.0, que no lo lleva.** Al no casar, cayó en la familia residual y **`All rights reserved`
disparó `PROPIETARIA`**. ⇒ **Exactamente el defecto que `retail` compró en su `89-D3` con la OpenLDAP Public
License, y en la misma dirección: una concesión PERMISIVA archivada como PROHIBITIVA.**
🔴 **La lección estaba escrita en la flota y se volvió a pagar.** **Arreglo: resuélvase la familia NOMBRADA
primero, y recuérdese que Apache-2.0 tiene al menos TRES formas de declaración —texto completo, cabecera corta,
y `NOTICE`— y un detector de texto completo sólo ve una.**
📌 **La API decía `NOASSERTION` para esta fila, así que los dos canales fallaron a la vez y en direcciones
distintas.** **Sólo leer los 620 bytes lo resolvió.**

---

## 2026-12-28 — pasada 94: **el permiso se mudó DENTRO del feed** — `licenses.txt` ya es norma GTFS con el diseño exacto que la 93 propuso, y ninguna de las dos implementaciones del plano lo conoce todavía

**Seis repositorios nuevos con la concesión LEÍDA AL CUERPO**, todos salidos de la sonda `#34` sobre nombres
propios del plano, **ninguno de las ocho consultas obligadas** (que dieron cero por undécima pasada).
**Licencia por bytes en `raw.githubusercontent.com`, nunca el campo `license` de la API.**

| Repo | Licencia (bytes) | ★ | push | nota |
|---|---|---:|---|---|
| [`munimtechnologies/gtfs-world-expiry`](https://github.com/munimtechnologies/gtfs-world-expiry) | **Apache-2.0** (11.356 B) | 0 | 2026-11-27 | censo mundial de feeds **activos** |
| [`gtfs-zone/gtfs-zone-feed-list`](https://github.com/gtfs-zone/gtfs-zone-feed-list) | 🔴 **AGPL-3.0** (34.522 B) | 1 | 2026-12-28 | espejo **diario**; copyleft fuerte |
| [`raman325/aiomobilitydatabase`](https://github.com/raman325/aiomobilitydatabase) | **Apache-2.0** (11.341 B, **`master`**) | 0 | 2026-12-16 | cliente async del catálogo |
| [`optgeo/mmx-gtfs`](https://github.com/optgeo/mmx-gtfs) | **CC0-1.0** (7.047 B) | 1 | 2024-05-02 | **31 meses sin push** |
| [`KristjanESPERANTO/MMM-PublicTransportHub`](https://github.com/KristjanESPERANTO/MMM-PublicTransportHub) | **MIT** (1.075 B) | 10 | 2026-12-04 | punta cliente |
| [`philbob500/transitous-cli`](https://github.com/philbob500/transitous-cli) | 🔴 **SIN CONCESIÓN** (6 grafías × 2 ramas) | 0 | 2026-06-26 | **no usable** |

🔧 **`89-D9` cobrada otra vez: `aiomobilitydatabase` concede en `master` y NO en `main`.** Con una rama sola
habría salido publicado como «sin concesión».
🔑 **Dos censos del MISMO sustrato con licencias OPUESTAS** (Apache-2.0 y AGPL-3.0): **se elige por la
licencia, no por la calidad del dato.**

**Y el hallazgo de la pasada, leído en la referencia GTFS (`200`, 152.412 B), no en prensa:**

| campo de `licenses.txt` | tipo | presencia |
|---|---|---|
| `licensed_table_name` | Text | Optional — **licencia POR TABLA** |
| `license_spdx_id` | **`SPDX ID`** (tipo de primera clase en la norma) | **Conditionally Forbidden** — requerido si el otro está vacío |
| `custom_license_url` | URL | **Conditionally Forbidden** — requerido si el otro está vacío |

🥇 **Es EXACTAMENTE el `Patrón 113` que la 93 dedujo y propuso aguas arriba — «dos campos y una URL» — y la
norma lo adoptó antes, añadiendo granularidad por tabla que esta KB no había concebido.**
🔴 **`G94-5`: `grep -rl` sobre los dos clones da CERO menciones de `licenses.txt` en
`mobility-database-catalogs` y en `transitous-licenses`.** **El estándar existe; las implementaciones aún no.**

## 2026-12-28 — pasada 93: **el esquema PROHÍBE la respuesta** — el campo de licencia del catálogo mundial exige un patrón de URL desde su primer commit de 2022, y la capa que SÍ resuelve el 100 % la mantiene un TERCERO

**Censo del ESQUEMA, no del dato, reconstruido desde la historia git de los artefactos que la 92 nombró, SIN
UNA SOLA LLAMADA DE RED tras el clon** (`compose/pasada93_lector_esquema.py`, **10 familias de autotest
verdes en dos funciones**; `compose/pasada93_bimodalidad.py`, **11 familias**; y
`compose/pasada93_lector_concesion.py`, **22 familias**, que hereda `GRAFIAS`, `FAMILIAS`, `titulo_de()` y
`familia()` **spliceadas por código desde la 90, no reescritas a mano**).

### 🥇🥇🥇 El hallazgo central: no es que no lo pidan, es que **NO SE PUEDE CONTESTAR**

`MobilityData/mobility-database-catalogs` define `urls.license` así, **literal**, en `HEAD`:

```json
{ "type": "string",
  "description": "The transit provider’s license information.",
  "pattern": "^(http|https|ftp)://[a-zA-Z0-9.,~#{}():&/%='?_+/-]+$" }
```

| valor que un aportante podría querer escribir | ¿lo acepta el esquema? |
|---|---|
| `MIT` · `Apache-2.0` · `CC0-1.0` · `etalab-2.0` (**clases SOFTWARE las dos primeras, BASE DE DATOS las dos últimas**) | 🔴 **RECHAZADO POR EL ESQUEMA** (los cuatro) |
| `https://spdx.org/licenses/MIT.html` | ✅ válido |
| `https://cualquier-portal.example/terminos` | ✅ válido |

🔴 **Y no es un documento inerte: `tests/test_integration.py` llama a `jsonschema.validate` sobre CADA ficha,
y `.github/workflows/integration_tests.yml` lo dispara en `pull_request` contra `main`.** ⇒ **Un PR que
escribiera `MIT` en ese campo FALLARÍA EL CI.** 📌 **Las 92 pasadas anteriores de esta KB midieron que el
campo está a cero. Esta mide POR QUÉ, y la respuesta no es desidia: es validación.**

### La historia del esquema: **31 puntos, cero enumeraciones SPDX, y el patrón estaba en el PRIMER commit**

| fichero de esquema | commits | primero | último | clase en TODOS los puntos |
|---|---:|---|---|---|
| `schemas/gtfs_schedule_source_schema.json` | **17** | 2022-02-23 | 2026-08-10 | 🔴 **`PROHIBE_SPDX` en los 17** — el patrón de URL entró con el fichero |
| `schemas/gtfs_realtime_source_schema.json` | **14** | 2022-02-22 | 2026-08-10 | **`NO_EXISTE_EL_CAMPO` en los 3 primeros**, luego **`PROHIBE_SPDX` en los 11** desde 2022-05-25 |

⇒ **`93-P1(b)` ACIERTA: en ninguno de los 31 puntos hay enumeración, `const`, `oneOf` ni descripción que
nombre SPDX.** 🔴 **Y `93-P1(a)` queda REFUTADA, por el técnico y en la dirección opuesta a la prevista:**
el sobre afirmó *«ninguna enumeración, ningún patrón de formato y ninguna validación»* y **hay un patrón** —
sólo que apunta **en contra**. 📌 **Un falsador redactado como «define patrón o formato» no distingue
*restringe HACIA* de *restringe EN CONTRA*, y son mundos opuestos. Ver `93-D2`.**

### Los aportantes YA están rodeando el esquema, y se puede contar

De las fichas con `urls.license` relleno, **las que apuntan a un dominio que ES la licencia** (no al portal
de un proveedor):

| dominio | fichas |
|---|---:|
| `creativecommons.org` | 82 |
| `opendatacommons.org` | 14 |
| `etalab` (`transport.data.gouv.fr` y afines) | 13 |
| `opendefinition.org` | 9 |
| `spdx.org` | **1** |
| **TOTAL** | **119/1.858 = 6,40 % del campo relleno** |

🔑 **Ciento diecinueve aportantes quisieron declarar una LICENCIA y el esquema sólo les dejó declarar una
DIRECCIÓN.** ⇒ **La demanda existe y está medida; lo que falta es el campo.**
🔴 **Y la petición también existe AGUAS ARRIBA, verificada por `gh api search/issues`:** **#896
*«[REQUEST] Include machine-readable license identifier»*, abierta el 2025-04-30 y CERRADA**, y **#1758
*«Add SPDX license identifier field to spreadsheet»*, abierta el 2026-10-19 y SIGUE ABIERTA**.
⚠️ **Límite declarado: `gh api repos/{slug}/issues/{n}` responde 403 y la extracción del CUERPO de los dos
issues fue DENEGADA en este entorno. Se publican número, estado, fecha y título —que sí se obtuvieron— y NO
se afirma nada sobre su contenido ni sobre por qué se cerró #896** (`G93-1`).

### 🥇🥇 El artefacto que lo resuelve existe, está vivo, es CC0 — y lo mantiene un TERCERO

| artefacto | qué es | concesión LEÍDA AL CUERPO | ★ | último push |
|---|---|---|---:|---|
| [Traewelling/transitous-licenses](https://github.com/Traewelling/transitous-licenses) | **capa de anulación manual del detector de licencias de Träwelling**: `licenses.json` mapea fuentes GTFS a su concesión, con validador en CI y **plantilla de PR dedicada a añadir una licencia** (`.github/PULL_REQUEST_TEMPLATE/license_template.md`) | **CC0-1.0** (`LICENSE` 7.048 B, alta 2026-02-27) — **clase BASE DE DATOS / DEDICACIÓN AL DOMINIO PÚBLICO**; el índice coincide | 5 | **2026-12-28** |
| [Traewelling/transitous-wikidata-operator-matching](https://github.com/Traewelling/transitous-wikidata-operator-matching) | emparejamiento de operadores de transporte contra Wikidata | **CC0-1.0** (`LICENSE` 7.048 B, alta 2025-04-14) — **clase BASE DE DATOS**; el índice coincide | 4 | 2026-12-23 |

**Y lo que mide su `licenses.json`, que es la cifra más importante que publica esta pasada:**

| artefacto | campo | cobertura resoluble |
|---|---|---|
| `MobilityData/mobility-database-catalogs` | `urls.license` (**sólo URL, SPDX rechazado**) | 🔴 **0/2.650 = 0,00 % SPDX** (57 puntos mensuales, medido por la 92) |
| `public-transport/transitous` | `license.spdx-identifier` (**validado contra la lista SPDX**) | **1.514/4.315 = 35,09 %** |
| **`Traewelling/transitous-licenses`** | **`spdx` O `custom_license`, ambos con `url`** | 🥇 **232/232 = 100,00 % — CERO huecos** |

🔑🔑 **Y el desglose explica los otros dos números de un plumazo: de esas 232 fuentes, sólo
24/232 = 10,34 % son expresables como SPDX y 211/232 = 90,95 % son licencias PROPIETARIAS NOMBRADAS**
(«CRTM Madrid», *Otvorena dozvola*, acuerdos de desarrollador), con **45 `proprietary_licenses` definidas**.
📌 **⇒ El dato de transporte público NO es mayoritariamente expresable en SPDX, y un campo SOLO-SPDX habría
capturado como mucho una décima parte de la realidad.** ⇒ **El diseño correcto no es «añadir un enum de
SPDX»: son DOS CAMPOS —identificador SPDX *o* licencia propia nombrada— más la URL.** **Que es exactamente
lo que Träwelling construyó y lo que la clase `License` de `transitous` ya tiene
(`spdx_identifier`, `url`, `attribution_text`, `publisher`).**

### La serie de ruido y lo que delató

**Serie de ruido `#33`** (rótulo `Serie de ruido`, línea viva **#10 … #32 (p92)**, uno por pasada, emitido
desde **max(campo 23, máximo local LEÍDO 32) + 1 = 33**): **`transitous` 10/10 en plano · `transit` 0/10**.
**Quinta medición de la ley del acrónimo (#30): el nombre ACUÑADO es limpio, la palabra común del inglés es
inútil** — los 10 primeros de `transit` son animación de UI, mensajería .NET y máquinas de estados.
🔑 **Y de paso devolvió los SEIS repositorios en plano que las ocho consultas obligadas no vieron
(`93-D4`).**


## 2026-12-28 — pasada 92: **la serie, no la fotografía** — el campo de licencia del catálogo mundial lleva **57 puntos mensuales a CERO SPDX**, y el 65 % de las declaraciones legibles del agregador salen de **un commit y un país**

**Censo TEMPORAL de la capa de datos del plano, reconstruido desde la historia git de los dos artefactos que
la 91 nombró, SIN UNA SOLA LLAMADA DE RED tras el clon** (`compose/pasada92_serie_temporal.py`, **52 familias
de autotest verdes en seis funciones**; `compose/pasada92_serie_transitous.py`, **13 familias**).

### 🆕 Serie de ruido #32 — **el campo de flota mintió por OCTAVA pasada consecutiva**

`noise_series_by_industry.travel` leía **23**; el máximo local de la línea viva del rótulo, **leído en los
ficheros**, era **#31**. **Ocho ids por debajo.** Leer el campo solo habría re-emitido `#24`…`#31`, ocho ids
ya en uso. ⇒ **Publicado `#32` desde `max(23, 31) + 1`, sin colisión comprobada (0 apariciones).**
📌 **Novena confirmación en la flota de la regla de la 84: primero el RÓTULO, después el máximo DENTRO de la
línea, y nunca el campo solo.**

### El movimiento que una fotografía no puede ver

| artefacto | ventana medida | puntos | lo que se mueve | lo que NO se mueve |
|---|---|---:|---|---|
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) **358★** | 2022-02 → 2026-12 (**4 a 10 m**) | **57** | el campo **con algún valor**: 22,96 % → **39,02 %** (**+16,06 pp**) | 🔴 **el identificador SPDX: 0 en los 57 puntos** |
| [public-transport/transitous](https://github.com/public-transport/transitous) **794★** | 2024-02 → 2026-12 (**2 a 10 m**) | **35** | la cobertura `spdx-identifier`: **8/184 = 4,35 %** → **1.514/4.315 = 35,09 %** | la **forma** de crecer: **rampa, no escalón** (`92-P3` REFUTADA) |

🔑 **La frase de la pasada: el ecosistema está aprendiendo a RELLENAR EL CAMPO, no a DECLARAR UNA LICENCIA.**
El campo se llena **5,5× más rápido** (+16,06 pp) de lo que se llena con algo resoluble (+2,93 pp), **y nunca
con un identificador**. De las 1.034 fichas con algo escrito, **887 (85,8 %) no resuelven a ninguna familia**.

### 🥇 El commit que vale un país

| | |
|---|---|
| `c490a518` · **2025-04-14** · ***«Add licenses + regenerate FR (#1064)»*** | **+591 fuentes con `spdx-identifier` en UN SOLO COMMIT** = **591/1.514 = 39,0 %** de las declaraciones de hoy |
| `feeds/fr.json` **hoy** | **985 de 1.080 fuentes declaradas (91,2 %)** = **65,1 % de TODAS las declaraciones legibles del agregador** |

⇒ **La cota de «escalón» (> 50 %) cayó, pero el MECANISMO está demostrado y fechado: una contribución del
tamaño de un PR produjo el 39 % de la concesión legible de la mayor agregación de transporte público abierto
de Europa.** 📌 **Eso es el precio de la palanca, medido y no estimado.**

### 🔴 Dos correcciones de registro que esta pasada deja cerradas

- **La adopción de REUSE de `transitous` es de 2024-02-10 (`.reuse/dep5`), NO de 2025-02-07 (`REUSE.toml`).**
  El commit de 2025 dice *«Fix reuse compliance»*: es una **MIGRACIÓN**. **Fechar por el canal nuevo cuesta
  un año**, y `transitous` fue conforme **seis días después de su commit inicial**.
- **`entur/osm-to-netex` cierra `G91-7`: `NOASSERTION` en el índice y EUPL-1.2 leída al cuerpo** (`LICENSE.txt`
  13.793 B, `cuerpo_b` 13.768 B, título *«EUROPEAN UNION PUBLIC LICENCE v. 1.2»* y *«Licensed under the
  EUPL»* en el cuerpo) — **clase SOFTWARE**. **Decimoquinta vez que el índice miente, y van dos en dirección
  RESTRICTIVA.**

⚠️ **Y una hipótesis propia MEDIDA Y DESCARTADA, que se publica porque descartarla costó una medida
(`92-D4`):** el denominador de `transitous` oscila (3.360 → 2.445 → 3.244 fuentes) y **se supuso que la causa
era `feeds/us-ca.json`**, que la 91 reportó como JSON inválido. **Falso: `us-ca.json` parsea en 33 de los 35
puntos y sólo aporta ~59 fuentes.** La causa real es **`feeds/jp.json`, que pasó de 571 fuentes a 3 en
2025-10 y volvió a 670** (y declara **3 de 670**). 🔑 **La hipótesis era plausible, barata y equivocada; lo
único que la distinguió fue medirla.**


## 2026-12-28 — pasada 91: **el catálogo de 358★ declara CERO licencias por fila y el agregador de 794★ declara 1.514** — y `transitous` llevaba dos pasadas mal archivado como «sin concesión»

**Censo de la capa de DATOS del plano, leído fila a fila con `compose/pasada91_lector_concesion_datos.py`**
(40 familias de autotest verdes en dos funciones antes de tocar un byte de dato):

| | `MobilityData/mobility-database-catalogs` | `public-transport/transitous` |
|---|---|---|
| estrellas · concesión propia | 358 · **Apache-2.0** (11.357 B, `175792518e4a`, **clase: SOFTWARE**) | **794** · **REUSE**: `REUSE.toml` + `LICENSES/{MIT,CC0-1.0,AGPL-3.0-or-later}.txt` |
| fichas / fuentes | **3.795** | **4.315** |
| **con `spdx-identifier` por fila** | 🔴 **0 (0,00 %)** | ✅ **1.514 (35,09 %)** |
| en su lugar | **1.858 URL** a términos + **1.937 sin la clave** | familias nombradas, legibles por máquina |
| dominios a leer uno a uno | **327** | — |

**Lo que declara `transitous`, por SPDX y en un campo estructurado:** `etalab-2.0` **695** · `CC-BY-4.0` 308 ·
`ODbL-1.0` 303 · `CC0-1.0` 152 · `MIT` 21 · `CC-BY-SA-4.0` 19 · `CC-BY-NC-SA-4.0` 9 · `ODC-By-1.0` 2 ·
`Apache-2.0`, `CC-BY-3.0`, `MIT-0`, `NLOD-2.0`, `CC-BY-1.0` 1 cada uno. **2.522 fuentes sin declaración y 279
con URL pero sin SPDX: también se cuentan, también se publican.**
⚠️ **Un fichero de feed del repositorio, `feeds/us-ca.json`, NO ES JSON VÁLIDO** (`Expecting ',' delimiter`,
línea 212): sus fuentes **no entran en ningún recuento de arriba**, y se dice en vez de callarse.

🔴 **LA CORRECCIÓN QUE DEJA ESTA PASADA:** la 89 archivó `transitous` como **SIN CONCESIÓN con 794★** y la 90
lo heredó sin revisar. **Concede: MIT, CC0-1.0 y AGPL-3.0-or-later, por la especificación REUSE.** ⇒ **Quinto
canal de declaración de esta KB: UN MANIFIESTO LEGIBLE POR MÁQUINA QUE APUNTA A UN DIRECTORIO.** **Ninguna
sonda de grafías en la RAÍZ puede verlo, por muchas grafías que barra.**

## 2026-12-28 — pasada 90: **el token `netex` está dominado por un pentest tool de 6.173★**, y la mitad del sustrato obligado europeo no tiene concesión

**Censo completo del plano de los Puntos de Acceso Nacionales (`2017/1926`), mismo canal y método que el
plano voluntario**, con las **34 filas de `netex stars:>=10` LEÍDAS una a una** (obligación 72/84):

### 🆕 Serie de ruido #30 — **`napcore` es el acrónimo más limpio que esta KB ha medido, y `nap` el más sucio**

**Términos nuevos de la serie, no medidos por la 15, la 64, la 69 ni la 84–89: los nombres propios del plano
PAN.** Se publica con **precisión de página**, nunca con el ratio (obligación 11), y por obligación 84 **una
precisión baja autoriza a LEER LAS FILAS, no a descartar el token.**

| token | total del índice | filas del plano | precisión de página | qué lo contamina |
|---|---:|---|---|---|
| **`napcore`** | **14** | **14 de 14** | ✅ **10/10 en las diez primeras** | **nada: nombre propio largo y único** |
| `netex` (≥10★) | 881 (34 con ≥10★) | 16 de 34 | 🟡 **47,1 %** | **`NetExec`, pentesting, 6.173★**; `netext` (WinDbg); `netex` (navegador Android); `NetExtender` (VPN) |
| **`nap`** | **31.170** | **0 de 10** | 🔴 **0/10 — inservible** | `NapCatQQ` (12.990★), `napajs`, `napi-rs`, `napkin-math`, `naps2`, `napari`, `napalm`… **ni uno de transporte** |
| `transmodel` | 39 | limpio | ✅ alta | — |

🔑 **`90-P5` acierta en sus DOS mitades, y el mecanismo es el mismo que `siri` (0/10, pasada 89), `cin`
(0/10, pasada 87) y `sdep` (1/10, pasada 88): la longitud del acrónimo predice su limpieza.** `napcore` son
siete letras y un nombre propio; `nap` son tres y una palabra del inglés corriente. 📌 **Pero `napcore`
limpio NO significa `napcore` útil: 14 repositorios en total y CERO con ≥10★.**

### El sustrato, y la mitad no se puede usar

| Repo | Licencia (CUERPO) | ★ | push |
|---|---|---:|---|
| [TransmodelEcosystem/NeTEx](https://github.com/TransmodelEcosystem/NeTEx) | **GPL-3.0** (34.759 B, `53389460d754`) | 146 | 2026-12-22 |
| [hove-io/transit_model](https://github.com/hove-io/transit_model) | **AGPL-3.0** (34.138 B, `f737833d40ed`) | 74 | 2026-12-28 |
| [public-transport/european-transport-feeds](https://github.com/public-transport/european-transport-feeds) | 🔴 **SIN CONCESIÓN** (40 sondas) | 60 | 2023-11-09 |
| [dbinfrago/openstation-docs](https://github.com/dbinfrago/openstation-docs) | **Apache-2.0** (11.041 B, `6fd8d5f09ee1`) | 39 | 2026-11-30 |
| [etalab/transport-profil-netex-fr](https://github.com/etalab/transport-profil-netex-fr) | 🔴 **SIN CONCESIÓN** (40 sondas) | 27 | 2026-12-24 |
| [entur/tiamat](https://github.com/entur/tiamat) | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | 26 | 2026-12-28 |
| [entur/netex-java-model](https://github.com/entur/netex-java-model) | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | 21 | 2026-12-28 |
| [entur/profile-examples](https://github.com/entur/profile-examples) | **CC-BY-4.0** (18.440 B, `bbc1bc00da26`) | 18 | 2026-12-22 |
| [enroute-mobi/chouette-core](https://github.com/enroute-mobi/chouette-core) | **AGPL-3.0** (34.136 B, `3a73b0faa83f`) | 18 | 2026-12-04 |
| [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | 13 | 2026-12-28 |
| [oeg-upm/transmodel-ontology](https://github.com/oeg-upm/transmodel-ontology) | 🔴 **SIN CONCESIÓN** (40 sondas) | 13 | 2021-02-17 |
| [TransmodelEcosystem/NeTEx-Profile-EPIP](https://github.com/TransmodelEcosystem/NeTEx-Profile-EPIP) | 🔴 **SIN CONCESIÓN** (40 sondas) | 12 | 2026-05-03 |
| [BISONNL/NeTEx-NL](https://github.com/BISONNL/NeTEx-NL) | 🔴 **SIN CONCESIÓN** (40 sondas) | 11 | 2026-12-01 |
| [nick-knowles/NeTEx-XML](https://github.com/nick-knowles/NeTEx-XML) | **GPL-3.0 de CEN** (32.557 B, `e6291d7c4a87`) | 10 | 2017-03-28 |
| [etalab/netex-france-formation](https://github.com/etalab/netex-france-formation) | 🔴 **SIN CONCESIÓN** (40 sondas) | 10 | 2026-05-14 |
| [cefriel/convergo](https://github.com/cefriel/convergo) | **EUPL-1.2** (13.931 B, `09ac4fdb5ce9`) | 3 | 2025-10-23 |

🔴 **Seis de dieciséis SIN CONCESIÓN, y tres las publica un Estado.** **Ninguna permisiva salvo
`openstation-docs`, que es documentación.** ⇒ **El plano obligado europeo publica y no concede.**

## 2026-12-28 — pasada 89: **la obligación NO es necesaria** — y «publicada» se parte en TRES predicados, porque OpenTravel es gratis, pública… y SIN CONCESIÓN

**Los dos planos, medidos con el MISMO canal y las filas LEÍDAS** (`89-P2`, que era el trabajo caro):

| token | plano | bruto | ≥10★ | ≥100★ | filas del plano en las 10/20 primeras |
|---|---|---:|---:|---:|---|
| `gtfs` | voluntario | **7.836** | **421** | **61** | **13 de 20** (4 vías de colisión) |
| `gbfs` | voluntario | 1.318 | 37 | 4 | 6 de 10 |
| `netex` | **obligatorio** (UE 2017/1926) | 881 | 34 | 7 | 🔴 **3 de 10** — lo domina `NetExec`, un pentest de 6.173★ |
| `transmodel` | **obligatorio** | 39 | 2 | **0** | 6 de 10 |
| `opentravel` | voluntario B2B | 63 | 2 | 1 | 4 de 10 — lo domina `OpenTravelData`, que es OTRA cosa |
| `2024/1028` | **obligatorio** | **6** | **0** | **0** | — |

🥇🥇 **EL EXPERIMENTO NATURAL DE EMEA, QUE ES LA COMPARACIÓN MÁS LIMPIA QUE ESTA KB PUEDE HACER:** misma
región, mismo dominio, misma década, **y sólo cambia la obligatoriedad.** El par europeo **exigido por
norma** (`NeTEx`/`SIRI`/`Transmodel`) tiene, descontadas las filas ajenas, **UN repositorio propio de
≥100★** — `TransmodelEcosystem/NeTEx`, **GPL-3.0**, 146★ — contra **~40 del GTFS voluntario dentro de la
propia Europa.** ⇒ **Lo obligatorio pierde en su propio terreno.**

🔑 **Y el caso dirimente no es ninguno de los dos: es OpenTravel.** Voluntaria *igual que GTFS*, armonizada
*igual que GTFS*, **descargable sin coste** *igual que GTFS* — **y 7 estrellas**. Lo único que difiere es
**a quién sirve el mensaje**: GTFS lleva horarios **al viajero**; OTA lleva mensajes **entre aerolínea,
hotel y GDS**. ⇒ **`Patrón 106`: lo que ordena las celdas es la DIRECCIÓN DEL BENEFICIO.**

🔴 **Hallazgo de concesión: los dos repos de `OpenTravel` salen SIN CONCESIÓN en 40 sondas**, y su propio
`README` dice *«Public release of the source libraries requires explicit approval from the OpenTravel Board
and a Board-endorsed open-source license.»* ⇒ **publicada ✅ · recuperable ✅ · CONCEDIDA 🔴.**

🔴 **Y `public-transport/transitous`: 794★, empujado hoy, SIN CONCESIÓN en 40 sondas** — el repositorio más
estrellado sin permiso que esta KB ha censado.

### 🆕 Serie de ruido #29 — **`gtfs` colisiona a CUATRO VÍAS y `siri` da 0 de 10**

`transmodel` **6/10** · `gbfs` **6/10** · **`gtfs` 13 de 20** *(GTF = Gene Transfer Format en genómica:
`AGAT` 587★, `Liftoff` 566★, `gffread` 508★; más fusión de imagen y funciones de plantilla de Go)* ·
`opentravel` **4/10** *(lo domina `OpenTravelData`, que es otra cosa)* · 🔴 **`netex` 3 de 10** *(cinco de
sus siete repos de ≥100★ son `NetExec`, un pentest de 6.173★)* · 🔴🔴 **`siri` 0 de 10 sobre 25.550**
*(Apple, las diez primeras filas)*. **Detalle y consecuencias en `intel/trends.md` §686.**

## 2026-12-28 — pasada 88: **la interfaz publicada, no la forma de la obligación** — el flujo predecía bien porque era un proxy de la interfaz

**La pregunta heredada era si siete meses bastan para que un deber de FLUJO produzca código.** La respuesta
es que **sí, y de sobra** —el `2024/1028` tiene implementación de referencia **en producción**— **pero la
razón no es el flujo ni la edad: es que la interfaz está PUBLICADA Y ARMONIZADA.**

| forma de la interfaz | quién escribe | qué sale | caso medido |
|---|---|---|---|
| **Armonizada supranacional** | **el emisor** | 1 artefacto grande, oficial, **copyleft** | [`SEMICeu/sdep`](https://github.com/SEMICeu/sdep) **EUPL-1.2**, 13,9 MB, API **v1.11.0**, PRD en NL |
| **Nacional con canal publicado** | **el obligado** | muchos artefactos diminutos | `alloggiati`: **28 repos, mayor 4★**, **10 de 10 del plano** |
| **Nacional con API + PMS** | **el integrador** | 1 cliente tipado | [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk), **SIN CONCESIÓN, 8ª pasada** |
| **Sin interfaz** | **nadie** | cero, o un mapa | CIN/BDSR → [`nicolarigolli/affitti-brevi-italia`](https://github.com/nicolarigolli/affitti-brevi-italia) (**MIT**) |

**Auditoría de totales del índice (obligación 72), que esta pasada debía hacer y que corrige a §664:**
`alloggiati` **28 → 10 de 10 filas son del plano**, pero **el mayor tiene 4★ y seis tienen 0★**;
`affitti brevi` **44 → 10 de 10 del sector**, todas con **0–1★**. ⇒ 🔑 **Las celdas de §664 son
VERDADERAS DE DOMINIO y TRIVIALES DE ECOSISTEMA: contaban repositorios reales de una sola persona.**
**El homógrafo no era el problema; la TRIVIALIDAD sí.**

🔴 **Y el homógrafo, cuando apareció, no hizo ruido: hizo CAMUFLAJE.** `sdep` como término suelto da
**371 resultados** y **9 de las 10 primeras filas por estrellas son ajenas** (cálculo estocástico `SdePy`,
`k8sdeploy`, deconvolución espacial `SDePER`). **La décima, en el puesto 4, es `SEMICeu/sdep`: el hallazgo
entero de la pasada, escondido detrás de librerías de ecuaciones diferenciales.** ⇒ **Corrección a la
obligación 72: una precisión de 1 de 10 NO autoriza a descartar el token — autoriza a LEER LAS FILAS.
`cin` (0/10) era inservible; `sdep` (1/10) traía el titular.**

## 2026-12-28 — pasada 87: **no es si el padrón tiene endpoint, es QUÉ SIRVE el endpoint** — Italia publica dato abierto de su padrón y produce cero código

**El hallazgo de infraestructura de esta pasada no es un repositorio: es una distinción que ningún
checklist de diligencia de esta KB tenía.** El padrón italiano de alojamiento (**BDSR**, 694.287
estructuras) **SÍ publica dato abierto** —cuatro conjuntos del Ministero del Turismo en el portal
nacional y en el europeo— **y tiene CERO repositorios**. Lo que publica son **recuentos agregados por
región, provincia y área territorial**: *cuántas* estructuras hay y *cuántos* CIN se emitieron. **No
publica el padrón: publica estadística SOBRE el padrón.** ⇒ **Un dataset agregado pasa cualquier casilla
de «¿tiene datos abiertos?» y no sostiene una sola integración.**

**La comparación que lo prueba, con el país y la población obligada CONSTANTES:**

| obligación italiana | qué sirve el canal | repos |
|---|---|---:|
| **Alloggiati Web** (Polizia di Stato) — transmitir los datos de cada huésped | **fichero descargable + envío programático**; `alloggiatiweb.poliziadistato.it` sirve los CSV de referencia | **28** (`alloggiati`) · **15** (`alloggiati web`) |
| **CIN / BDSR** (Ministero del Turismo) — estar inscrito y exhibir el código | **sólo recuentos agregados** por territorio | **0** |

**Las MISMAS estructuras ricettive están obligadas por las dos.** Mismo país, misma región, misma
población. **Lo único que cambia es qué sirve el canal — y el código entero está de un solo lado.**

### Repos nuevos verificados (concesión leída del CUERPO, 17 grafías × 2 ramas)

| repo | concesión | ★ | push | qué aporta al sustrato |
|---|---|---:|---|---|
| [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** (cuerpo 1.032 B) | **1.320** | 2026-11-30 | Capa de búsqueda y reserva empaquetada como skill reutilizable. |
| [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | ✅ **MIT** (ídem) | 281 | **2026-12-27** | Agente de viaje en TypeScript como plugin. |
| [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** (ídem) | 120 | 2026-12-24 | Sustrato de UI de destino/actividades. |
| [`lob3l/DatiAlloggiatiWeb`](https://github.com/lob3l/DatiAlloggiatiWeb) | *(no leída esta pasada)* | 0 | — | 🔑 **Versión JSON de los datos de referencia de AlloggiatiWeb.** **Que exista prueba que el canal oficial NO los sirve en JSON** — el trabajo de un tercero es la medida de lo que falta. |
| [`darkrei08/cron-alloggiati-web`](https://github.com/darkrei08/cron-alloggiati-web) *(+5 repos hermanos)* | 🔴 **AGPL-3.0** (por la API, no leída al cuerpo esta pasada) | 0 | — | Superproyecto de archivo de recibos de Alloggiati: backend Laravel, worker Python, CLI, GUI e infra. **Seis repositorios de UNA persona sobre una obligación de FLUJO — y ninguno sobre la de inscripción.** |
| [`nicolarigolli/affitti-brevi-italia`](https://github.com/nicolarigolli/affitti-brevi-italia) | ✅ **MIT** (leída al cuerpo) | 0 | — | 🥇 **EL ÚNICO CONSUMIDOR CONOCIDO DEL BDSR.** *«Atlante affitti brevi»*: mapa por **comune** de las unidades registradas, con corte **con CIN / sin CIN**, cruzado con ISTAT. **GitHub Actions descarga el dato del Ministero cada día y guarda instantánea cuando cambia** ⇒ **fabrica el histórico que el emisor no guarda.** 🔴 **Y pinta recuentos: no integra, porque no hay nada con qué integrar.** |
| [`MinisteroTurismo/OpenData`](https://github.com/MinisteroTurismo/OpenData) | 🔴 **SIN FICHERO DE CONCESIÓN** (4 grafías × 2 ramas) | 0 | 🔴 **último push 2025-01-07** | **El propio obligante tiene repositorio de open data** — y **no concede nada y lleva casi dos años parado**. 🔑 **Salva `87-P6` por sus dos cláusulas: ni permisivo ni reciente.** |

🔴 **`pydevcasts/travelai`, servido por un agregador como proyecto vivo, NO EXISTE** (`git ls-remote`).


## 2026-12-28 — pasada 86: **el país abierto no hace legible al padrón** — Dinamarca y Países Bajos lo demuestran con su propio dato abierto al lado

**La medición que rompe la lectura cómoda de la pasada 85.** La 85 cerró diciendo que lo que fabrica
ecosistema abierto es que el padrón sea legible por máquina, **y dejó servida la lectura de que «Brasil
publica datos abiertos y Europa no».** Esta pasada mide el dato abierto de los países europeos **en el
mismo índice y en la misma sesión** que el cero de sus padrones:

| padrón de garantía de viaje | país | repos del padrón | 🔎 **dato abierto del MISMO país, mismo índice** |
|---|---|---:|---:|
| **Rejsegarantifonden** | Dinamarca | **0** | **`datafordeler denmark` → 6** |
| **SGR reisgarantie** · `garantiefonds reizen` | Países Bajos | **0** · **0** | **`pdok nederland` → 7** |
| `resegarantilagen` · `kammarkollegiet` | Suecia | **0** · 1 (ajeno al viaje) | — |
| `reisegarantifondet` · `pakkereiser` | Noruega | **0** · **0** | — |
| **ATOL** | Reino Unido | **0** (p85) | `org:alphagov travel` → **4, los cuatro MIT** |

🔑 ***!!! **DOS DE LOS ESTADOS CON LA INFRAESTRUCTURA DE DATO ABIERTO MÁS MADURA DEL MUNDO TIENEN CERO
CÓDIGO SOBRE SU PADRÓN DE VIAJE. LA APERTURA DEL PAÍS NO SE PROPAGA AL PADRÓN.*** !!!***
⇒ **La pregunta accionable para un encargo deja de ser «¿este país publica datos abiertos?» y pasa a ser
«¿ESTE registro tiene un endpoint?».** 📌 **Esto es lo que convierte el `Patrón 100` en una pregunta de
diligencia y no en una observación geopolítica.**

### El censo del padrón de Colombia, con las filas CLASIFICADAS antes del denominador (`Patrón 101`)

**10 filas devuelve el índice. Lo que son, leídas una por una** (obligación 6):

| fila | qué es realmente | concesión leída |
|---|---|---|
| [`JEYFAR/datos-abiertos-rnt-mvc`](https://github.com/JEYFAR/datos-abiertos-rnt-mvc) | **código del padrón** | **MIT** |
| [`Guille1996/analisis-registro-nacional-turismo-rnt`](https://github.com/Guille1996/analisis-registro-nacional-turismo-rnt) | **código del padrón** | 🔴 **GPL-3.0** |
| [`martincito306/rnt-turismo-bi`](https://github.com/martincito306/rnt-turismo-bi) | **código del padrón** (ETL + estrella + BI) | 🔴 SIN CONCESIÓN |
| [`LAX0509/prospeccion-datos-abiertos`](https://github.com/LAX0509/prospeccion-datos-abiertos) | **código del padrón** (prospección comercial) | 🔴 SIN CONCESIÓN |
| [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) | 🟡 **código, pero de BRASIL** — SDK de la API FNRH del MinTur | 🔴 SIN CONCESIÓN |
| [`sebasarcilap-svg/RNT_Trabajo_Final_Analisis_Predictivo`](https://github.com/sebasarcilap-svg/RNT_Trabajo_Final_Analisis_Predictivo) | 🟡 **trabajo de curso** | 🔴 SIN CONCESIÓN |
| [`sebasarcilap-svg/RNT_Final_prediccion`](https://github.com/sebasarcilap-svg/RNT_Final_prediccion) | 🟡 **trabajo de curso — el MISMO, duplicado** | 🔴 SIN CONCESIÓN |
| [`jerramirez1/proyectornt`](https://github.com/jerramirez1/proyectornt) | 🔴 **NO ES DEL PADRÓN** — recomendador turístico del Quindío | 🔴 SIN CONCESIÓN |
| [`andreshenao14/RNT_Colombia`](https://github.com/andreshenao14/RNT_Colombia) | 🔴 **no clasificable** — sin descripción ni README legible | 🔴 SIN CONCESIÓN |
| [`desarrollador011/RegistroNacionaldeTurismo`](https://github.com/desarrollador011/RegistroNacionaldeTurismo) | 🔴 **NO EXISTE** | — |

⇒ ***!!! **«10 REPOS» SON 4 DE CÓDIGO DEL PADRÓN COLOMBIANO, 1 DE OTRO PAÍS, 2 TRABAJOS DE CURSO
DUPLICADOS ENTRE SÍ, 1 AJENO, 1 ILEGIBLE Y 1 QUE NO EXISTE — Y SÓLO UNO CONCEDE ALGO PERMISIVO.*** !!!***
**Se publica como «4 de 10 leídos», no como un conteo** (obligación 8).

🔴 **Y el que no existe lo cazó una guarda que esta pasada añadió DENTRO del instrumento**, no un paso
externo: `git ls-remote` antes de buscar la concesión. **Sin ella, `desarrollador011/…` se habría publicado
como «vivo y sin concesión», que es una afirmación sobre un repositorio inexistente.** ⚠️ **El índice de
búsqueda sirve filas muertas con `pushed_at` creíble: `2024-10-23`.**

---
*Append-only. No reescribir las secciones de arriba: agregar una nueva fechada.*

## 2026-12-28 — pasada 85: lo que fabrica código abierto no es que la norma sea gratis, es que **el PADRÓN sea legible por máquina**

**Las cinco celdas, medidas hoy con el MISMO índice, y el censo con control positivo al lado:**

| padrón de población obligada | región | clase | repos (`search/repositories`) |
|---|---|---:|---:|
| **ATOL** — UK CAA, **1.624 titulares** (sept-2026, cifra del obligante) | EMEA | **10³** | **0** |
| **TICO** — Ontario, ~**2.400** agencias y mayoristas (página propia de TICO) | North America | **10³** | **0** |
| *Seller of travel* — California | North America | ⚠️ sin cifra | **0** |
| **SGR reisgarantie** / **Reisegarantie** | EMEA | ⚠️ sin cifra | **0** |
| 🥇 **Cadastur** — Brasil, **50.494 agencias activas** (y **+200.000** registros totales) | **LATAM** | **10⁴–10⁵** | **14** |

✅ **Los ceros llevan su control positivo:** `cadastur` devuelve **14 del mismo índice**, de modo que el
índice **sí sabe encontrar esta clase de artefacto cuando existe**. **Un cero sin control positivo al lado
no es una medición** (`89-D2` de `retail`, aplicada).
🔴 **Y llevan su límite declarado (`85-D2`):** `/search/repositories` indexa **nombre, descripción y
topics, NO el cuerpo de los ficheros** — medido: `"permission is hereby granted"`, que está en **todos**
los `LICENSE` MIT del mundo, devuelve **94**, contra **93.537** de `license` como palabra suelta.
⇒ **Un cero de dos términos es ausencia de los METADATOS, no del concepto.**

🔑 **Lo que distingue la única celda con código no es la región, ni el tamaño, ni que la norma sea
gratis** —el articulado de ATOL lo publica el CAA sin cobrar— **es que el Cadastur expone una API PÚBLICA
PAGINADA y los otros cuatro publican un reglamento o un formulario de búsqueda.** ⇒ **`Patrón 100`.**

## 2026-12-28 — pasada 84: el ecosistema abierto no lo fabrica la obligación ni el tamaño, lo fabrica que **la especificación sea gratis**

**Lo nuevo de esta semana, verificado hoy:**

- 🆕 [`riege/cargoxml-jaxb`](https://github.com/riege/cargoxml-jaxb) — **UPL-1.0** (`LICENSE`, 1.871 B,
  huella `5fea915dc4cf`), **2026-12-15**. Enlaces JAXB de Cargo-XML, de un proveedor comercial.
- 🆕 [`zabidok/php-onerecord-entities`](https://github.com/zabidok/php-onerecord-entities) — **MIT**,
  **2026-12-22**, 6 días. - 🆕 [`kontratek/depos`](https://github.com/kontratek/depos) — **Apache-2.0**,
  **2026-12-22**.
- [`digital-cargo/good-practice-eCommerce`](https://github.com/digital-cargo/good-practice-eCommerce) —
  **CC-BY-4.0**, **2026-12-04**. ⚠️ **`org:digital-cargo` son 5 repositorios y los CINCO son CC-BY-4.0:
  el ecosistema «oficial» de buenas prácticas publica DOCUMENTOS, no código.**
- [`spadrona/airport_ground_handling_dataset`](https://github.com/spadrona/airport_ground_handling_dataset)
  — **Apache-2.0** (11.357 B, huella `948703bcf1cb`). **La única pieza de datos de asistencia en tierra
  con concesión clara de un censo de 23 repositorios.**

### 🥇🥇🥇 `84-R1` — LA ESPECIFICACIÓN DE PAGO NO FABRICA ECOSISTEMA, Y LAS DOS ESTÁN EN EL MISMO GREMIO

El plano de carga aérea tiene **dos formatos de mensaje**, del **mismo emisor**, para **la misma
población obligada**. El ecosistema abierto está **entero** sobre uno de los dos:

| formato | especificación | repos con implementación abierta |
|---|---|---:|
| **ONE Record** | **MIT, publicada en GitHub por IATA** (`IATA-Cargo/ONE-Record`, 149★) | **261** (`one-record in:name`) |
| **Cargo-XML** | **se vende**: *toolkit* **999–4.995 USD** ⚠️ [cifra de proveedor, `G84-3`] | **2**, y las dos del **mismo** proveedor (`riege/*`) |

🔑 **Mismo gremio, misma obligación, mismo tamaño de población, y 261 contra 2.** ⇒ **Lo que fabrica
mundo abierto no es la obligación (patrón 92) ni el tamaño de la población obligada (patrón 96): es que
la ESPECIFICACIÓN SEA GRATIS.** 📌 **Es una corrección a dos patrones publicados por esta KB y se
incorpora en el `Patrón 98`.** ⚠️ **Lo que el patrón 96 acertó y sigue en pie: con 47 obligados (Changi,
clase 10¹–10²) no hay código ni con especificación gratis.** **El tamaño es NECESARIO y no suficiente;
la especificación gratis es lo que lo vuelve suficiente.**

### 🔴 `84-L3` — el guion vuelve a ser una conjunción, y esta vez infla 44 veces

`ground-handling in:name,description` = **753**, cabeza encabezada por `danderfer/Comp_Sci_Sem_2`
(**242★**), `davidedc/Fizzygum` (139★), `Hazrat-Ali9/PHP-Programming` (99★) y
`leggedrobotics/tree_detection` (91★): **0 de 10 son aviación.** Entrecomillado,
`"ground handling" aviation` = **17**, con la cabeza en **2★**. 🔑 **44× de inflación, y «753
repositorios de asistencia en tierra» es una frase que esta KB pudo haber escrito hoy.** Es `mode-s` de
la pasada 77 otra vez. ⇒ **`84-R3`: token con guion, SIEMPRE entrecomillado y con un segundo término de
dominio al lado.**

## 2026-12-24 — pasada 83: el plano se sostiene sobre **dato liberado del regulador**, y la sonda que lo cuenta estaba rota en un 97 %

**Lo nuevo de esta semana, verificado hoy:**

- 🆕 [`data-liberation-project/aphis-inspection-reports`](https://github.com/data-liberation-project/aphis-inspection-reports)
  — **19★**, 🔴 **sin fichero de licencia en la raíz**, empujado **2026-12-23 (ayer)**. Datos y PDF de
  inspección del APHIS liberados. **Es el artefacto de más masa del plano entero y no concede nada.**
- 🆕 [`kat-djc/aphis-inspection-citations-flags`](https://github.com/kat-djc/aphis-inspection-citations-flags)
  — 2★, **2026-12-14**. Citaciones del APHIS marcadas por interés público.
- [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) — **CC-BY, 7.048 B**.
  **El único dato del trámite de NA con licencia abierta** (su contenido sin abrir, `G83-8`).
- [`digital-druid/hoteldruid`](https://github.com/digital-druid/hoteldruid) — **AGPL-3.0** (`COPYING`
  34.520 B), **20★**, **2026-12-01**. ⚠️ **Dos repositorios de explotación de CVE en la misma sonda.**

🥇🥇🥇 **Titular de la semana, y es un defecto PROPIO de la flota: `83-L1`.** `retail` `65-R9` dejó
prescrito a toda la flota el discriminante **`libre ÷ in:name`** para detectar poblaciones de lema. Esta
pasada lo aplicó a `changi`: **8.866 / 8.847 = ratio 1,0 → «término limpio»**. **Leídos los 30 primeros,
UNO contenía `changi`**; el resto eran `changie`, `changing-disk`, `PropertyChanging`, `lane-changing`.
⇒ **`in:name` también encaja por SUBCADENA.** **Precisión de página: 3 %.** 🔑 **El ratio y la precisión son
ejes INDEPENDIENTES —`capq` ratio 1,0 / precisión 37 %; `rabies` ratio 1,3 / precisión 97 %— de modo que
una cota NO es publicable con su ratio, sino con su precisión, y la precisión exige LEER LOS NOMBRES.**
Instrumento: `compose/pasada83_sonda_lema.py`, **VERDE 5 · ROJO 0**.

🆕 **Serie de ruido #23 — `handler`:** libre **67.534**, `in:name` **41.137**. El oficio es residual:
`"animal handler"` **4** · `"pet handler"` **4** · `"cargo handler"` **7** · `"ground handler" aviation`
**1**. ⇒ **El sustantivo de rol lo captura el SOFTWARE (manejadores de eventos), como se selló.**

## 2026-12-23 — pasada 82: el plano del intermediario empuja TODA la semana, y el token `intermediary` lo captura el proxy de red — no la química que predije

**Repos del plano con push en los últimos 7 días**, todos verificados vivos y con licencia leída:

| Repo | Licencia | ★ | push |
|---|---|---|---|
| [italia/iam-proxy-italia-wallet-instance-demo](https://github.com/italia/iam-proxy-italia-wallet-instance-demo) | Apache-2.0 (11.357 B) | 2 | **2026-12-23** |
| [tripledownab/tessio-verifier](https://github.com/tripledownab/tessio-verifier) | Apache-2.0 | 4 | 2026-12-22 |
| [eu-digital-identity-wallet/eudi-srv-verifier-endpoint](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) | Apache-2.0 | 70 | 2026-12-21 |
| [eudi-dev/eudi-dev](https://github.com/eudi-dev/eudi-dev) | Apache-2.0 (10.769 B) | 42 | 2026-12-21 |
| [mosip/esignet](https://github.com/mosip/esignet) | ⚠️ MPL-2.0 | 44 | 2026-12-21 |
| [chokonaira/eudi-trust](https://github.com/chokonaira/eudi-trust) | Apache-2.0 (11.358 B) | 7 | 2026-12-20 |
| [sirosfoundation/siros-wrpac-tool](https://github.com/sirosfoundation/siros-wrpac-tool) | BSD-2-Clause (1.305 B) | 1 | 2026-12-18 |
| [webuild-consortium/wp4-architecture](https://github.com/webuild-consortium/wp4-architecture) | Apache-2.0 (11.357 B) | 20 | 2026-12-18 |
| [a-sit-plus/wallet-relying-party](https://github.com/a-sit-plus/wallet-relying-party) | Apache-2.0 (11.358 B) | 5 | 2026-12-16 |

**Nueve repos, nueve empujes en una semana, ocho permisivos.** 📌 **La víspera de la obligación no está
muerta: es la semana más activa que este plano ha tenido.**

🥇 **SERIE DE RUIDO #22 — `intermediary`: el captor es la INFRAESTRUCTURA, no el comercio ni la química.**
Cota sobre el lema (`81-L2`): **`intermediary` = 3.378**, `intermediaries` = 2.964,
`intermediate` = 67.378. **Cabeza por estrellas: 15 de 15 FUERA DE PLANO**, y el reparto es

- **proxy / middleware de red:** `fideloper/TrustedProxy` (**7.296★**, Laravel), `microsoft/fhir-proxy`,
  `multiversx/mx-chain-proxy-go`, `BuoyantIO/strest-grpc`, `bradrisse/kanban-mcp`;
- **modding de Minecraft, DOS veces:** `architectury/architectury-api` (453★) y `FabricMC/intermediary`
  (128★) — **y un tercero, `OMS-Work/Minecraft-Puzzle`, apareció también en la sonda `usesIntermediary`**;
- **química: CERO en la cabeza.**

🔑 **Ley nueva: en un corpus de código, un sustantivo de ROL lo captura su sentido INFRAESTRUCTURAL, no
su sentido comercial.** La nominación temía el homógrafo comercial y yo sellé química antes que
mensajería: **las dos hipótesis erraron en la misma dirección** —ambas buscaban un captor de DOMINIO
donde el captor es de CAPA.

⚠️ **Contraste que sí aterriza, en la misma pasada:** `relying party intermediary` devuelve **12 y los
12 son ruido** (almacenamiento Storj, trade finance, escrow), mientras que **`usesIntermediary`
—el nombre del CAMPO, no del concepto— devuelve los cinco artefactos reales del plano.**
📌 **Confirma por tercera industria que la sonda que aterriza es la que nombra el ARTEFACTO, no la idea.**


## 2026-12-23 — pasada 81: el censo de GitHub **no cuenta el término que le pides**, y mi propio lector de licencias inventó un defecto en el repositorio de la Comisión Europea

### 🥇🥇🥇 `search/repositories` **LEMATIZA**: `verifier` casa con `verified`, y queda probado, no inferido

La predicción `81-P5` dio que `verifier` estaría diluido **más de 10×** frente a `openid4vp verifier`. Medido:
**365.397 frente a 3 = 121.799×**, veintisiete veces el margen pedido. **Pero la predicción nombró mal la
causa**: predije saturación por **otra disciplina** (prueba formal, zk-SNARK). La cabeza por estrellas es
**herramienta de seguridad** —`trufflehog`, `mvt`, `Aegis`, `OWASP/mastg`— y, mirada de cerca, **la mayoría ni
siquiera contiene la palabra `verifier`**.

**Prueba controlada, no lectura de indicios:**

| sonda | resultado |
|---|---|
| `verifier` | **365.397** |
| `"verifier"` (entrecomillado) | **365.397** — *el entrecomillado no cambia nada en un token único* |
| `repo:cloudflare/security-audit-skill verifier` | **1** ⇐ **casa** |
| …y su `name` es `security-audit-skill`, su `description` dice «independently **verified**», sus `topics` están **vacíos** | **no contiene `verifier` en ningún campo buscable** |
| `repo:cloudflare/security-audit-skill pangolinquixote` (control negativo) | **0** ⇐ el calificador `repo:` no devuelve el repo «porque sí» |

⇒ 📌 **`81-L2`, y alcanza a las 81 pasadas de esta KB: la garantía de ANCLAJE A PALABRA de la obligación 5 vale
para mi sonda local sobre el texto de la KB y NO VIAJA a la API de GitHub.** Todo recuento publicado desde
`search/repositories` es **una cota superior sobre un LEMA**, no un recuento del término.
🔑 **Y esto COMPLETA `63-P2` de `retail` en vez de repetirlo:** allí entrecomillar una FRASE movía el recuento
55,8×; aquí entrecomillar un TOKEN ÚNICO **no lo mueve en absoluto** ⇒ el efecto de la comilla es de
**composición de frase**, y la lematización es un efecto **distinto y anterior** que la comilla no toca.

### 🆕 Serie de ruido #21 — `wrpac` casa con **`WrPace`**: la sigla contra la contracción camelCase de otro dominio

`wrpac` devuelve **8** repositorios y **sólo 4 son del plano** — y los 4 son de **una sola organización**:

| repo | ★ | qué es |
|---|---:|---|
| `sirosfoundation/siros-wrpac-tool` + 3 hermanos | 0–1 | ✅ **el plano**: CA de acceso, registrador, estado de la CA, *workflows* |
| `DThaiPome/WrPace` | 0 | 🔴 **«WR pace»: seguimiento de *speedrunners* en ritmo de récord mundial** |
| `DThaiPome/LiveSplit.WrPaceReporter` | 0 | 🔴 lo mismo, *plugin* de LiveSplit |
| `Haple/wrpack` | 0 | 🔴 «wr map apk» |
| `C0deWiser/wrpac` | 0 | 🔴 el token exacto, otro significado: «workflow + rpac» |

🔑 **ESPECIE NUEVA: la sigla contra la CONTRACCIÓN camelCase de una frase de otro dominio.** No es un homónimo
de una palabra (#18, `DIN`), ni un dígito leído como preposición (#20, `psd2`), ni un prefijo de sigla
(obligación 31, `atpco`): **`WrPace` son DOS palabras —*world record* + *pace*— cosidas en camelCase, y el
buscador las descose por un lado y las cose por el otro.** ⇒ **El 50 % de este censo es ruido, y el término
tiene cinco letras y parece inequívoco.** Controles: `wrpack` **1**, `wrpace` **2**.

### 🔴🔴🔴 Lo más caro de la pasada: **mi lector de licencias fabricó un defecto en el verificador de referencia de la Comisión Europea**

La primera versión de `compose/pasada81_invariante_licencia.py` concluyó que
`eudi-srv-verifier-endpoint` —**ya recomendado por esta KB en `repos/foundations.md:58`**— tenía **el §2
recortado**, sin `publicly display, publicly perform` entre los derechos concedidos. **Habría sido el titular.
Es FALSO:** los bytes crudos lo contienen, línea 57.

**Cuatro defectos propios, de una sola familia, cada uno con una respuesta PLAUSIBLE y distinta:**

| # | defecto | qué respondió de más | lo cazó |
|---:|---|---|---|
| 1 | aviso de copyright borrado **por líneas** | el digest dependía del **ajuste de línea** del fichero | releer los bytes |
| 2 | fronteras de sección **ancladas a línea** | un fichero reflujado **perdía la frontera** y el apéndice volvía a contar | el control **C7** (añadido para el 1) |
| 3 | `[^.]{0,80}` sobre un flujo **sin puntos** | comía **80 caracteres del articulado**, tantos como largo el nombre del titular ⇒ **153 palabras en dos ficheros y digests distintos** | el control **C10** |
| 4 | un **«404: Not Found»** entró como licencia | dos ficheros de error presentados como **«✅ COLAPSAN»** | el control **C12** |

⇒ 📌 **`81-L1`: un instrumento de digest «casi correcto» no falla en silencio — FABRICA defectos de licencia en
proyectos reales, y los fabricó contra el repositorio más institucional de la muestra.** Los cuatro los cazaron
**controles, no lecturas**. El instrumento cierra con **13 controles, 5 negativos**, y **cada corrección trae el
control que la volvería a hacer fallar**.

### 🥇🥇 `80-L3` REFUTADA, y la refutación está ORDENADA

Ya arreglado el instrumento, **Apache-2.0 colapsa 7 de 9 a `c876a853e383` / 1.414 palabras operativas**:

| fichero | desviación cruda | operativas | especie | ¿toca la concesión? |
|---|---:|---:|---|---|
| `amadeus-travel-toolkit` | **−1 palabra** | **1.414 ⇒ colapsa** | hueco `[yyyy]` del apéndice relleno | **NO** |
| `tessio-verifier` | **−9 palabras** | **1.407** | **§§6, 8 y 9 reescritos** | 🔴 **SÍ** |
| `eudi-srv-verifier-endpoint` | **−169 palabras** | **1.410** | apéndice suprimido + marcadores `(a)–(d)` | **NO** |

⇒ **La desviación más pequeña y la más grande son las INOCUAS; la única que toca la concesión es la
intermedia.** `80-L3` («pocas palabras = variante de título; más de cien = texto añadido») **no es un predictor
débil: en esta muestra está ANTICORRELACIONADO con la gravedad.** El discriminador correcto es **DÓNDE**: del
`APPENDIX:` abajo son instrucciones, los §§1–9 son términos.

### ⚖️ La insignia gana **9 de 10** — y por primera vez en nueve pasadas **PIERDE una**

La obligación 6 llevaba **8 de 8** a favor de la insignia de GitHub. Esta pasada la pone a prueba dos veces:

- **`eudi-srv-verifier-endpoint`:** la insignia dice `Apache-2.0` y **acierta**; mi lectura por bytes **falló**.
  ⇒ **noveno acierto consecutivo**, y el desacuerdo **localizó el error en MI instrumento**, exactamente como
  la obligación predice.
- 🔴 **`tessio-verifier`:** la insignia dice `Apache-2.0` y el fichero tiene **tres cláusulas operativas
  alteradas**. ⇒ **PRIMERA derrota de la insignia en nueve pasadas.**

🔑 **La formulación que reconcilia las dos y que debe heredarse: LA INSIGNIA IDENTIFICA LA FAMILIA Y ES CIEGA A
LA EDICIÓN.** El clasificador casa por semejanza, así que 7 palabras cambiadas siguen leyéndose `Apache-2.0`.
⇒ **Para «¿qué licencia es?» créele a la insignia. Para «¿qué dice esta licencia?» NO existe atajo: hay que
leer los §§1–9.**

## 2026-12-19 — pasada 80: el peor blob de la flota para un lector de subcadenas lo publica la Unión Europea, y la insignia vuelve a ganar

### 🥇🥇🥇 La EUPL-1.2 **enumera a nueve licencias hermanas dentro de su propio texto**

`eu-digital-identity-wallet/eudi-app-android-wallet-ui` (**245★**, la cartera de referencia del propio EU),
`LICENSE.txt`, **13.961 B / 2.212 palabras**. Las tres lecturas dieron **tres respuestas distintas**:

| lectura | resultado | por qué |
|---|---|---|
| **Insignia de GitHub** | `EUPL-1.2` | ✅ **CORRECTA** |
| **Por LÍNEA DE TÍTULO** (el lector de la 78/79) | `SIN LÍNEA DE TÍTULO` | la EUPL no estaba en la tabla de títulos |
| **Por BLOB** (subcadena, la lectura mala) | 🔴 `AGPL-3.0` | la línea **177** dice «GNU Affero General Public License (AGPL) v. 3» |

La causa está en el **Apéndice** de la propia EUPL, que lista las «Compatible Licences» del artículo 5:
**GPL v2 y v3, AGPL v3, LGPL v2.1 y v3, EUPL v1.1 y v1.2**, entre otras. ⇒ 📌 **La obligación 1 («el articulado
de una licencia NOMBRA a sus hermanas») llega aquí a su forma extrema: no es una mención de pasada en un §13,
es una ENUMERACIÓN EXPLÍCITA de nueve familias.** Cualquier lector de subcadenas sobre este fichero puede
devolver casi cualquier copyleft.
🔑 **Y la obligación 6 se confirma por OCTAVA vez consecutiva: la insignia acertó, mis dos lecturas por bytes
fallaron de formas distintas. El desacuerdo LOCALIZÓ el error — en MI tabla de títulos — y no lo atribuyó.**
⚠️ **Defecto propio registrado, no disimulado:** `EUROPEAN UNION PUBLIC LICENCE` no estaba en `TITULOS`, y el
fichero además empieza con **BOM**. Se registra como **defecto del instrumento**, no de la licencia: la cartera
del EU es EUPL-1.2 y así debe publicarse.

### 🥇🥇 `curl -sI` devuelve **200 para un repositorio que NO EXISTE**

Control corrido en esta pasada: `curl -sI https://github.com/gmilano/repo-que-no-existe-80` →
**`HTTP/1.1 200 Connection Established`**, exactamente igual que para un repo vivo. Es la respuesta del **túnel
del proxy**, no del recurso. ⇒ **Reproduce `financial` `T256` en su forma MÁS PELIGROSA: en `retail` 62 el fallo
fue un 403 uniforme (dirección conservadora); aquí es un 200 uniforme, que falla en dirección PERMISIVA y
publicaría repos muertos como vivos.** 🟢 **`git ls-remote` sí discrimina: 31 de 31 slugs vivos, 2 de 2 controles
inventados correctamente MUERTOS.**

### 🥇 La desviación de la constante MIT, y esta vez la MAGNITUD es el diagnóstico

Dos desviaciones sobre 13 ficheros MIT, **y las dos se leyeron** (obligación 10):

- **+2 palabras** (`BlinkTagInc/node-gtfs`, **167**): la línea de título dice `The MIT License (MIT)` en vez de
  `MIT License`. **Cosmética, jurídicamente idéntica.**
- **+163 palabras** (`LetsFG/LetsFG`, **328**): un `COMMERCIAL USE ADDENDUM` completo con tarifa del 1 %.
  **Sustantiva en lo comercial, NO operativa en lo jurídico.**

⇒ 📌 **`80-L3`: la MAGNITUD de la desviación discrimina su especie. Una desviación de pocas palabras es una
variante de TÍTULO; una de ciento y pico es TEXTO AÑADIDO. La obligación 10 decía «léelo»; ahora dice además
«y el tamaño te adelanta qué vas a encontrar».**

### Ruido medido — serie local de `travel` #246–#252

🔴 **`travel` NO toma del contador de flota.** Leído `noise_series_by_industry.travel` = **245**, usados
**#246–#252**, guardado **252**, y `noise_series_next` = **400 INTACTO**.

| # | término | mina | proporción | discriminador que funcionó |
|---|---|---|---|---|
| **#246** | `qwac` | 🔴 **onomatopeya mal escrita** (`qwack`, pato) | **8 de 10 de la cabeza fuera de plano** | co-ocurrencia con `eidas\|psd2\|certificate` |
| **#247** | `etias` | subcadena de `ETIAssignment` | 3 de 10 son una asignatura | co-ocurrencia con `schengen\|carrier` |
| **#248** | `aisp` | hereda la mina de `ais` marítimo (`AisParser`) | — | **BARRADA como sonda de cobertura** |
| **#249** | `eidas` | ya presente en la KB en **otro sentido** (credencial del viajero) | 6 aciertos, 2 preexistentes | lectura manual de las 6 |
| **#250** | `qsealc` | — | **0 limpio** | — |
| **#251** | `dcr` | sigla de 3 letras | no sondeada desnuda | se usó `dynamic client registration` (254) |
| **#252** | `tpp` | sigla de 3 letras | no sondeada desnuda | se usó `third party provider` |

Controles inventados: `qwac pangolin quantum` **0**, `icp-brasil narwhal obsidian` **0**,
`etias quetzal obsidiana` **0**.

## 2026-12-19 — pasada 79: la «ley del normalizador que no publica» era una ley de `travel`, y el que SÍ publica lo hace con cuatro licencias que ningún lector de blobs clasifica

Esta KB lleva **seis industrias consecutivas** publicando que el organismo que define el formato no publica el
código. **`79-P5` predijo lo contrario para la celda de control y el falsador no se disparó ni de lejos.**

| cuerpo | organización | repos | lo mejor que publica |
|---|---|---:|---|
| Open Banking Limited (OBIE), UK | `org:OpenBankingUK` | **16** | `conformance-suite` **MIT**, empuje **2026-12-16** |
| Open Bank Project | `org:OpenBankProject` | **94** | `OBP-API` **1.746★**, AGPL-3.0 |
| adorsys | `org:adorsys` | **108** | `open-banking-gateway` 342★, AGPL-3.0 |
| **IATA** | `org:iata` | **2** | **0 con fichero de licencia** (pasada 78) |
| **ATPCO** | `org:atpco` | **no existe** | — |

⇒ **Las seis pasadas que publicaron la ley como general quedan ACOTADAS A SU INDUSTRIA, no refutadas.**
⚠️ **Cota obligatoria: banca es OTRA industria y sus cifras NO se heredan. Lo que viaja es el contraste.**

### 🔴 El regulador que escribió la obligación publica 76 repositorios y CERO sobre ella

`org:ec-europa dma` = **0**, sobre **76 repositorios** de la organización, encabezados por
[`ec-europa/europa-component-library`](https://github.com/ec-europa/europa-component-library) (**164★, EUPL-1.1,
empuje 2026-12-18**). 📌 **No es que la Comisión no publique código: publica, publica mucho y publicó ayer. No
publica ESTO.** Es una versión más dura de la ley del normalizador, porque mata la hipótesis barata.

### 🥇 Cuatro licencias, cuatro patologías distintas, y la INSIGNIA ganó las cuatro

| repo | fichero | bytes | `sha256₁₂` | POR TÍTULO | por_blob | patología |
|---|---|---:|---|---|---|---|
| `ec-europa/europa-component-library` | `LICENSE` | 13.135 | `d1ff2b198cc0` | SIN LÍNEA DE TÍTULO | **`GPL`** | 🔴🔴 **el apéndice de la EUPL es una LISTA de otras licencias**: GNU GPL (línea 292), OSL (293), EPL (295) |
| `not-a-bank/open-banking-tracker-data` | `LICENSE.md` | 19.088 | `1f6aeb4a6186` | SIN LÍNEA DE TÍTULO | DESCONOCIDA | **CC BY-NC-SA 4.0** con el EMISOR en una cabecera POR ENCIMA de la familia |
| `OpenBankingUK/conformance-suite` | `LICENSE.md` | 1.068 | `5f3737c783e9` | SIN LÍNEA DE TÍTULO | DESCONOCIDA | **MIT sin línea de título**: empieza en `Copyright 2019 Open Banking Limited` |
| `getmanfred/linkedin-api-lambda` | `LICENCE` | 20.139 | `2003829cf643` | SIN LÍNEA DE TÍTULO | **CC-BY-SA-4.0** | 🔴 **defecto de la comprobación que AÑADÍ en esta misma pasada** |

🔴 **La autopsia del defecto propio, y no se repara.** Añadí `CC-BY-SA-4.0` al lector por este repo **y lo añadí
mal**: el patrón exigía `Creative Commons Attribution-ShareAlike` y la línea de título dice sólo
`Attribution-ShareAlike 4.0 International`; «Creative Commons» aparece por primera vez en la **línea 5**, dentro
del párrafo que advierte que Creative Commons **no es un despacho de abogados**. ⇒ **obligación 35: el EMISOR de
una licencia no vive en la línea de la FAMILIA.** Tercera arista de la obligación 27, y se deja **sin reparar**
según «re-medir, nunca reparar».

🔑 **Sumado a las 3 de la pasada 78: la insignia de GitHub va 7 de 7 contra el lector de bytes. La obligación 3
deja de ser una precaución y pasa a ser la lectura por defecto.**

### La constante MIT, tercera industria y ahora 7 de 7

Siete ficheros MIT de esta pasada normalizan a **165 palabras exactas** y sus bytes crudos van de **1.065 a
1.082**. **El recuento de palabras viaja; el tamaño en bytes NO.** Reconfirma `media` 125 y `retail` 62 sobre un
plano nuevo. ⚠️ **Ningún par (longitud, hash) identifica una licencia** (obligación 22).

### 🆕 Serie de ruido #20 — `psd2` es `PSD` + `2` leído como «to»

`psd2` devuelve **1.475 repositorios** y **4 de los 10 primeros por estrellas son herramientas de Photoshop**:
`psd2live` (1.387★), `quick_psd2ugui` (647★), `PSD2UGUI_X` (270★), `psd2fgui` (222★). **Especie nueva: el dígito
como PREPOSICIÓN**, no cubierta ni por la obligación 30 (homógrafo de la lengua anfitriona) ni por la 31
(prefijo de sigla). Controles: `photoshop psd2` = **30**, `psd2 banking` = **295**. ⇒ **la capa de pagos es como
mucho una quinta parte del número bruto.** **`79-L2`: toda sigla terminada en `2` o en `4` se sondea con control
de cabeza antes de publicar su recuento.**

### Hygiene de la puerta de existencia

⚠️ **`curl -sI https://github.com/<slug>` devolvió 403 en 8 de 8** — rechazo UNIFORME del proxy, **no** 8 repos
muertos; reproduce `retail` 61/62 y `travel` 78. Puerta sustituta **declarada**: `raw.githubusercontent.com` en
la rama medida más `search/repositories` con el calificador `repo:`, porque
**`gh api repos/{owner}/{repo}` está fuera del alcance de GitHub de esta sesión** (`G79-3`).
**5 de 10 ramas medidas no son `main`** (50 %, muestra CURADA no aleatoria), frente a 22,2 % en la pasada 78,
25,0 % en `retail` 62 y 18,2 % en `media` 125.


## 2026-12-19 — pasada 78: cuatro defectos del MEDIDOR en una sola pasada, y la INSIGNIA de GitHub ganó tres veces

La regla más vieja de la flota es «leer el blob, no la insignia». La 77 la corrigió por primera vez
(obligación 1: **la línea de título decide la familia, el blob entero no**). **Esta pasada la corrige otra vez, y
en la dirección incómoda: el instrumento falló CUATRO veces y la insignia acertó TRES.**

| # | Defecto del medidor | Cómo se descubrió | Qué habría publicado | Estado |
|---|---|---|---|---|
| 1 | La línea de título da la **FAMILIA**, no la **VERSIÓN** | Desacuerdo con la insignia en [`vmavromatis/hotel-api-sdk-python`](https://github.com/vmavromatis/hotel-api-sdk-python) | `LGPL-3.0` donde la línea 2 dice literalmente `Version 2.1, February 1999` | **REPARADO** y convertido en control permanente |
| 2 | Sufijo de versión sin normalizar (`AGPL-3` ≠ `AGPL-3.0`) | Recuento de divergencias inflado a 3 | **Dos divergencias FALSAS de cosecha propia** | **REPARADO** |
| 3 | La tabla de títulos **no contenía la OSL** | [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps), 14.655★, salía `SIN LÍNEA DE TÍTULO` | «sin línea de título» cuando su línea 2 dice `Open Software License ("OSL") v. 3.0` | **REPARADO** |
| 4 | La puerta de existencia buscaba sólo README/LICENSE/COPYING/package.json | [`polachok/atpco-types`](https://github.com/polachok/atpco-types) daba 404 en los 6 nombres | 🔴🔴 **UNA MUERTE FALSA**: el repo está VIVO (`Cargo.toml` y `src/lib.rs` responden 200) | **REPARADO antes de publicar** |

🥇🥇🥇 **El defecto 4 es el grave y es de otra especie que los tres primeros: los tres primeros habrían publicado
una licencia equivocada; el cuarto habría publicado que un repositorio ajeno está MUERTO cuando está vivo.** La
causa es una presunción de convención: una *crate* de Rust de 2018 no tiene README ni LICENSE, y una puerta
que da por supuesto que todo proyecto los tiene **convierte la ausencia de una convención en la ausencia de un
repositorio.** 📌 Es la obligación 8 (**«un 422 no es inexistencia»**) en una forma nueva: **un 404 en seis
nombres de fichero tampoco lo es.**

🔑 **Y la lección transportable va contra la regla de la casa: «leer el blob, no la insignia» presupone que el
lector es mejor que el emisor de la insignia, y esta pasada mide que NO LO ERA — 3 de 3 desacuerdos los ganó la
insignia.** La obligación 2 de la 77 («un desacuerdo insignia/blob LOCALIZA el error, NO lo atribuye») es lo
único que impidió publicar tres licencias falsas. **Se confirma como la obligación más rentable de la flota.**

### Y con el instrumento ya reparado, la divergencia REAL del plano es exactamente UNA de diez

`vmavromatis/hotel-api-sdk-python`: **por línea de título + línea de versión = `LGPL-2.1`; por blob entero =
`LGPL-3.0`.** La causa es la de la 77, reproducida en vivo: **el cuerpo de la licencia nombra a su hermana — «GNU
General Public License» aparece 4 veces dentro de un fichero LGPL.** `78-P5` queda **CONFIRMADA**, y se declara
que sólo se vio **después** de reparar el defecto 1, no antes.

## 2026-12-18 — pasada 77: el organismo que diseñó la norma **escondió el algoritmo**, y por eso el ecosistema abierto de esta señal es un acto de **ingeniería inversa**

**Censo de ruido #241–#245, con sus patas negativas y sus controles publicados.** *(Serie LOCAL; cabeza previa
**#238**, esta pasada toma **#239–#245**.)*

| # | Token | Repos | Lectura |
|---|---|---|---|
| **#241** | `vdl2` | **26** | Plano casi muerto por nombre: la cabeza por estrellas tiene **máximo 1★** y contiene `Vdl2juris` (sistema jurídico), `VDL2-Portfolio` y dos «config files for my GitHub profile». El trabajo real de VDL-2 vive en **`dumpvdl2`** (6) y dentro de los repos de `acars` |
| **#242** | `数字集群` | **63** | 🔴 **10 de 10 FUERA DEL PLANO ordenando por `updated`**: réplicas y *sharding* de MongoDB, plataformas corporativas, humanidades digitales. **Causa: DESCOMPOSICIÓN MORFÉMICA** — `数字`=«digital» + `集群`=«clúster». **`sort=updated` NO lo arregla** (sí arregla la captura por estrellas: son averías independientes, y `Dujltqzv/Some-Many-Books` 27.451★ **aparece igualmente** en una lista por `updated`) |
| **#243** | `spire` | **6.381** | Contaminación **DENTRO DE ESTA KB**: 9 apariciones de subcadena, **4 ancladas a palabra**, y lo que casaba era **`aspire`** (motor de tarifación de seguros) e **`inspired`**. Anclado a palabra, el operador satelital **Spire** tiene **cero** antecedentes aquí |
| **#244** | `etsi` | **1.126** | **5 de 5 ruido en cabeza**: `etsis` (información estudiantil), `etsi-ai` (organización de IA sin relación), `Portada-UPM-ETSIINF` (escuela de informática). **`org:etsi` = 1 repositorio.** El único implementador real de norma ETSI es **`ika-rwth-aachen/etsi_its_messages`** (MIT, 84★), de una **universidad** |
| **#245** | `satellite ais` | **14** | 🥇 **0 de 12 filas es recepción de AIS satelital.** Lo que aparece son receptores SDR genéricos y **detección de buques sobre imagen SAR** (`Ship-Detection-…-YOLOV4`, `satellite-oilSpill-detection` sobre **Sentinel-1**) ⇒ **el ecosistema no murió al cerrarse la radio de pago: MIGRÓ al sensor abierto más cercano** |

### Repos del plano verificados POR BYTES esta pasada (21 de 21 existencia-comprobados, 0 muertos)

| Repo | Licencia **leída por bytes** | ★ | Capa | Región |
|---|---|---|---|---|
| [`MidnightBlueLabs/TETRA_crypto`](https://github.com/MidnightBlueLabs/TETRA_crypto) | **Apache-2.0** (`LICENSE` 10.174 B / `0d542e0c8804`) | 220 | criptoanálisis | EMEA *(secundaria)* |
| [`MidnightBlueLabs/TETRA_burst`](https://github.com/MidnightBlueLabs/TETRA_burst) | **Apache-2.0** (10.174 B / `0d542e0c8804` — **BYTE-IDÉNTICO** al anterior) | 76 | criptoanálisis | EMEA *(secundaria)* |
| [`MidnightBlueLabs/tetra-bluestation`](https://github.com/MidnightBlueLabs/tetra-bluestation) | **Apache-2.0** (11.357 B / `c71d239df917`) | 92 | pila TETRA / estación base | EMEA *(secundaria)* |
| [`osmocom/osmo-tetra`](https://github.com/osmocom/osmo-tetra) | **AGPL-3.0** (`COPYING` 34.520 B / `57c8ff33c9c0`, título Affero leído) | 84 | MAC/PHY | EMEA *(secundaria)* |
| [`sq5bpf/osmo-tetra-sq5bpf`](https://github.com/sq5bpf/osmo-tetra-sq5bpf) | **AGPL-3.0** (34.520 B / `57c8ff33c9c0` — **BYTE-IDÉNTICO al padre**) | 65 | MAC/PHY + SDS | **sin ubicar** |
| [`cropinghigh/sdrpp-tetra-demodulator`](https://github.com/cropinghigh/sdrpp-tetra-demodulator) | **GPL-3.0** (35.149 B / `3972dc9744f6`) 🔴 *mi lector dijo AGPL; lo corrigió el título* | 179 | demodulación | **sin ubicar** |
| [`vgpastor/SDR-Tetra-Plugin`](https://github.com/vgpastor/SDR-Tetra-Plugin) | **MIT** (1.072 B / `8c32eb5270fb`) | 96 | demodulación (SDR#) | **sin ubicar** |
| [`syrex1013/TetraEar`](https://github.com/syrex1013/TetraEar) | **SIN FICHERO en 12 rutas, ambas cajas** | 128 | decodificación + voz | **sin ubicar** |
| [`rats-ry/HamTetra`](https://github.com/rats-ry/HamTetra) | **SIN FICHERO en 12 rutas** | 83 | repetidor DMO / estación TMO | **sin ubicar** (`G77-4`) |
| [`TLeconte/acarsdec`](https://github.com/TLeconte/acarsdec) | 🥇 **LGPL-2.0 SÓLO EN CABECERAS DE FUENTE y README** (insignia `none`, 0 ficheros en 12 rutas) — **7.º estado** | 384 | decodificador ACARS | **sin ubicar** |
| [`f00b4r0/acarsdec`](https://github.com/f00b4r0/acarsdec) | **GPL-2.0** (`LICENSE.md` 17.895 B / `aef8b4222b79`) — *fork MÁS ESTRICTO que el original* | 100 | decodificador (fork) | **sin ubicar** |
| [`sdr-enthusiasts/docker-acarshub`](https://github.com/sdr-enthusiasts/docker-acarshub) | **GPL-3.0** (35.129 B / `605e9047a563`) | 122 | agregación / UI | **sin ubicar** (`G77-2`) |
| [`sdr-enthusiasts/acars_router`](https://github.com/sdr-enthusiasts/acars_router) | **MIT** (1.072 B / `54b7d742d157`) — *misma longitud, otro hash* | 19 | enrutado de mensajes | **sin ubicar** |
| [`airframesio/acarsng`](https://github.com/airframesio/acarsng) | **MIT** (1.171 B / `2ea5d1ad5512`) | 7 | cliente ACARS/VDL/HFDL | **sin ubicar** |
| [`airframesio/acars-decoder-typescript`](https://github.com/airframesio/acars-decoder-typescript) | **MIT sólo en `package.json`** — 5.º estado de media 124, **UN NOMBRE, NO UNA CONCESIÓN** | 24 | decodificación de texto | **sin ubicar** |
| [`szpajder/dumpvdl2`](https://github.com/szpajder/dumpvdl2) | **GPL-3.0** (35.147 B / `8ceb4b9ee5ad`) 🔴 *mi lector dijo AGPL* | 266 | VDL Mode 2 | **sin ubicar** |
| [`szpajder/libacars`](https://github.com/szpajder/libacars) | **MIT** (`LICENSE.md` 1.076 B / `68b6a54b7c64`) | 156 | librería de *payloads* | *ya estaba en esta KB* |
| [`TLeconte/acarsserv`](https://github.com/TLeconte/acarsserv) | **GPL-2.0** (18.092 B / `8177f9751321`) | 21 | servidor / almacenamiento | **sin ubicar** |
| [`ika-rwth-aachen/etsi_its_messages`](https://github.com/ika-rwth-aachen/etsi_its_messages) | **MIT** (insignia; *no leída por bytes esta pasada, declarado*) | 84 | mensajes ETSI ITS (V2X) | EMEA *(universidad, declarada en el nombre)* |
| [`Kentaro1043/koudaisai2025-grafana`](https://github.com/Kentaro1043/koudaisai2025-grafana) | **sin licencia** | 0 | monitorización de radio aeronáutica | **APAC** *(japonés, por lengua)* |
| [`haxitas/koukuu-quiz`](https://github.com/haxitas/koukuu-quiz) | **sin licencia** | 0 | examen 航空無線通信士 | **APAC** *(japonés, por lengua)* |

🔴 **Las tres filas marcadas «mi lector dijo AGPL» son el hallazgo de método de la pasada, no una errata:
la GPL-3.0 nombra a la AGPL en su sección 13, y sólo la LÍNEA DE TÍTULO discrimina.** Detalle en
`intel/trends.md` §575.

## 2026-12-17 — pasada 76: el emisor de la norma no publica NADA, y el ecosistema entero lo sostiene el aficionado con un receptor de 20 €

**Censo de ruido #233–#238, con sus patas negativas y sus controles inventados publicados.**

| # | Token | Repos | Lectura |
|---|---|---|---|
| **#233** | `nmea` | **2.153** | el token del **transporte** (NMEA 0183/2000), no del plano: mide la trama serie, no el AIS |
| **#234** | `vessel` | **8.473** | 🔴 ruido por **framework de despliegue** homónimo (`vessel` CI/CD) y por **vasos sanguíneos** en imagen médica |
| **#235** | `emsa` | **967** | 🔴 **0 de los primeros resultados es la Agencia Europea de Seguridad Marítima**; `emsa` es apellido y acrónimo genérico |
| **#236** | `navcen` | **4** | **0 de 4** son el NAVCEN del USCG: un chatbot aeronáutico, un `navCenter` CSS chino y un `Navcenter.html` de Bootstrap |
| **#237** | `safeseanet` | **0** | **cero limpio**: el sistema europeo de notificación marítima **no tiene ni un repositorio con su nombre** |
| **#238** | `marinetraffic` / `vesselfinder` | **87 / 22** | el token mide **clientes no oficiales del proveedor de pago**, no el proveedor |

**Controles inventados, correctamente a cero:** `buque pangolin cuantico` **0**, `ais zebra quixote` **0**.

### 🥇🥇🥇 LA CLÁUSULA DE INMEDIBILIDAD SE «ROMPIÓ» Y AL LEERLA QUEDÓ CONFIRMADA — EL CASO INVERSO

Compuestos inventados: `ais message decoder compliance` **0**, `vessel position obligation tracking` **0**,
`solas carriage audit` **0**, y **`port state control tracking` = 10**. 🔴 **La pasada 53 mandó LEER las filas
de todo término de control que «falle». Leídas las 10: CERO son marítimas.** Son
`chrisneagu/FTC-...-Romania-2020` (SDK de robótica FTC, 330★), `subgraph/roflcoptor` (**filtro del puerto de
control de Tor**, 27★), `ManojKumarPatnaik/Major-project-list`, `srinithi-raghunath/TrafficControlFirewall`…
⇒ 🥇 **GitHub casó las cuatro palabras por separado. La cláusula se rompió en el RECUENTO y se CONFIRMÓ en el
FONDO: 0 de 10 en plano.** 📌 **Y es el reverso exacto de la lección de la 53, que decía que leer las filas de
un control que falla ENCUENTRA artefactos: aquí leerlas SALVÓ la cláusula. La regla real no es «leer porque
encontrarás algo», es LEER PORQUE EL RECUENTO NO ES LA MEDICIÓN.**

### 🔴 EL EMISOR, MEDIDO CON SU DENOMINADOR: 0 DE 4

**IMO** → `org:imo` existe pero sus **3** repos son de otra «imo» (`cassandra`, `imoxml` —un fork de
ElementTree—, `dir-watcher`): **0 en plano**. **ITU** → ningún activo del M.1371. **USCG/NAVCEN** → **0 de 4**.
**EMSA** → `org:emsa` devuelve **HTTP 422**. ⚠️ **Y un 422 NO es inexistencia (obligación 4, que esta KB ya
pagó en la 74): se declara como NO RESUELTO, no como ausente**; la pata independiente `safeseanet` **= 0**
apunta en la misma dirección sin cerrarla.
⇒ **`G75-7` se extiende a una SEXTA familia de organismos: EUROCONTROL 0/2, ATA/A4A 0, ASD/AIA 0, IATA 0, y
ahora IMO 0/3 + ITU 0 + USCG 0/4, con EMSA NO RESUELTO.**

## 2026-12-17 — pasada 75: `adexp` es el PRIMER token de esta KB cuya cabeza es 30/30 ruido Y cuyo plano real tiene CERO implementaciones — las dos cosas a la vez

**Censo de ruido, #638–#646, con denominador y unidad (repositorios):**

| consulta | total | cabeza leída | en plano | lectura |
| --- | --- | --- | --- | --- |
| `asterix in:name` | **1.036** | 30 | **17** | 🟢 **56,7 % EN PLANO** |
| `asterix radar in:name,description` | **24** | — | — | canal estrecho |
| `adexp in:name` | **132** | 30 | **0** | 🔴 **30/30 FUERA** |
| `adexp icao in:name,description` | **1** | 1 | **0** | ni siquiera implementa ADEXP |
| `s1000d in:name` | **100** | 30 | **~30** | 🟢 token limpio |
| `spec2000 in:name` | **6** | 6 | **0** | 🔴 **6/6 FUERA** (SPEC CPU2000) |
| `ispec2200 in:name` | **0** | — | — | población vacía |

🥇🥇🥇 **TITULAR, Y REFUTA UNA PREMISA QUE ESTA KB LLEVA DOS PASADAS CONSTRUYENDO: `ASTERIX` ES UN CÓMIC DE
MASAS Y AUN ASÍ SU CABEZA ES MAYORITARIAMENTE EN PLANO.** Sellé en `75-P1` que ≥80 % estaría fuera, por
analogía con `fixm` (100 % ruido) y `datex` (60 %). **Medido: 43,3 % fuera, 56,7 % DENTRO.** `75-P1` **FALLA**.

📌 **Y la causa explica por qué la analogía era mala.** El ruido de `asterix` **no lo aporta el cómic**: lo
aportan **`apache/asterixdb` y su satélite `asterixdb-hyracks`** (2 de 13 fuera de plano), más usos sueltos
como nombre de producto. **Nadie llama a su repositorio como un personaje de tebeo; sí llaman a su base de
datos `AsterixDB`.** ⇒ **Se confirma la ley de `healthcare` c44 —quien contamina un canal es el mayor
producto de software ajeno que comparta la cadena— y se REFUTA el corolario que esta KB estaba a punto de
asumir: que la FAMA CULTURAL de una palabra predice su ruido. No lo predice. Predice el ruido la existencia de
un PRODUCTO DE SOFTWARE homónimo.** `Asterix` es famosísimo y limpio; `adexp` no lo conoce nadie y es 100 %
ruido, porque `ADEx…` es el prefijo de la familia **ADExplorer / ADExport / ADExpiring** de Active Directory.

🔴 **`adexp` estrena una categoría: ruido por PREFIJO, no por palabra.** Los 30 primeros son herramientas de
Active Directory y un modelo de neurona (`adexpsim`, AdEx). **Ningún significado comparte raíz con el buscado**:
la colisión es de los 5 primeros caracteres, no del término.

🔴 **Y el segundo titular es el silencio: `spec2000` devuelve 6 repositorios y los 6 son suites de benchmark de
CPU (SPEC CPU2000). `ispec2200` devuelve 0.** ⇒ **ATA Spec 2000 / iSpec 2200 —la norma de comercio electrónico
de aviación más antigua en vigor— tiene CERO implementaciones abiertas**, mientras su hermana del mismo gremio
(`S1000D`) tiene ~100. `75-P9` **ACIERTA**.

**`org:asterix` — sonda declarada en el sobre y resuelta: 10/10 proyectos de electrónica de aficionado**
(RGB-MatrixDriver, 8051, STM32, PIC32, AVR). **NO es EUROCONTROL.** El canal `org:` no sirve para este plano,
como se predijo antes de mirarlo.

## 2026-12-16 — pasada 74: el peor ruido de token que esta KB ha medido — **`fixm` devuelve 4.897 repositorios y su cabeza de 30 es 30/30 FUERA DE PLANO**

**El censo de ruido, #632–#637, con su denominador y su unidad (repositorios):**

| # | Token | Población | En plano, cabeza de 30 | Qué devuelve en realidad |
| --- | --- | --- | --- | --- |
| #632 | `fixm` | **4.903** | — | el token no acota nada |
| #633 | `fixm in:name` | **4.897** | **0 / 30 = 0,0 %** | `fixmatch` (1.217★, Google Research), `fixmyjs` (962★), `fixme`, `fixmystreet` (631★, mySociety), `FixMath`, `FixMorph`, `fixminer` |
| #634 | `fixm in:name,description` | **4.902** | — | idem |
| #635 | `fixm flight in:name,description` | **3** | **3 / 3 = 100 %** | **los únicos tres repositorios FIXM del mundo visible** |
| #636 | `ff-ice in:name` | **34** | **1 / 12** | flip-flops de Icestudio (`iceFF`), `ffmpeg`+Icecast, mods de Final Fantasy, un `IceWynd-FFA` |
| #637 | `aixm in:name` | **171** | — | control positivo del gremio: el token hermano SÍ acota |

🥇🥇🥇 **100 % de ruido bate el récord anterior de esta flota (`datex`, 60 %, pasada 73) y lo bate por el mismo
mecanismo pero llevado al extremo: GitHub casa `fixm` como PREFIJO de `fixmatch`, `fixmyjs`, `fixme`,
`fixmystreet`.** 📌 **Y confirma desde una tercera industria la `R102-2` de `media`: un recuento de token
estima el TOKEN, nunca el PLANO.** 🔴 **Aquí el daño habría sido máximo: un censo que confiara en 4.897
habría declarado FIXM «un plano enorme» cuando tiene TRES repositorios.** El error no es de un factor 2 ni de
un orden de magnitud: es de **1.632×**.

⚠️ **Nótese la asimetría con el token hermano:** `aixm in:name` da **171** y sí acota, porque *aixm* no es
prefijo de ninguna palabra corriente del inglés. **La regla de `healthcare` c44 —el riesgo está en que la
cadena sea adoptable como nombre— se amplía aquí: también lo está en que sea PREFIJO DE UN VERBO CORRIENTE.**
*fix* lo es; *aix* no. 📌 **Antes de censar un acrónimo, compruébese si sus 3–4 primeras letras son el
comienzo de una palabra inglesa frecuente.** Es una comprobación de un segundo que habría ahorrado la pasada.

### `git ls-remote` vuelve a ser la única prueba de existencia — y esta vez CONTRA la API

🥇🥇 **CONTROL POSITIVO NUEVO, y refuta una premisa cómoda:** `repo:yealexchen/flyai` devuelve **HTTP 422**
(*«the listed users and repositories cannot be searched either because the resources do not exist or you do not
have permission to view them»*) **y `git ls-remote https://github.com/yealexchen/flyai` lo resuelve SIN
ERROR.** ⇒ **El repositorio EXISTE y la API de búsqueda no lo indexa.** 🔴 **Consecuencia directa sobre el
hallazgo principal de esta pasada: el «cero repositorios oficiales de FIXM» se redacta como *no observable por
los canales abiertos*, no como *no existe*.** La rama indecidible estaba pre-declarada en el sobre y **aquí
tiene su control, que es lo que la separa de una excusa.**

⚠️ **Y de paso cae una fila que venía de `WebSearch`:** un resultado describía `yealexchen/flyai` como
*«fully open source under the MIT license»*. **La existencia se confirma; la licencia MIT NO se pudo
confirmar por bytes** y por eso **el repositorio no entra en ninguna tabla de esta pasada**. 📌 **Un resultado
de buscador no es una fila: es un candidato a verificar.**

### Correcciones de metadato publicadas (el metadato NO es la licencia, 5.ª industria seguida)

| Repo | Insignia de la API | **Bytes** | Dónde estaba |
| --- | --- | --- | --- |
| `valhalla/valhalla` (6.566★) | `NOASSERTION` | **MIT** | `COPYING` — `LICENSE.md` son **44 B** y dicen *«For license information see [here](COPYING)»* |
| `opentripplanner/OpenTripPlanner` (2.803★) | `NOASSERTION` | **LGPL** (2.195 B) | `LICENSE` |
| `openscope/openscope` (849★) | `NOASSERTION` | **MIT con *rider*** (1.184 B) | `LICENSE.md`, con *«unless specifically mentioned below»* |
| `aixm/browser` (5★) | `NOASSERTION` | **BSD-3-Clause** (1.733 B, `3ae6688fb755`) | `LICENSE` |
| `aixm/symbols` (2★) | `NOASSERTION` | **BSD-3-Clause** (1.641 B, `de5ffa40b9d6`) | `LICENSE` |
| `opentraveldata/opentraveldata` (303★) | `NONE` | **sin fichero; CC-BY-4.0 en prosa** | README, línea 67 |

🥇🥇 **EL PAR (LONGITUD, HASH) SE CONFIRMA Y SE EXPLICA POR MECANISMO.** Dentro de `org:aixm`,
**`Business-Rules-Grammar` y `Donlon_2025` pesan los DOS exactamente 1.293 B y tienen hashes DISTINTOS**
(`79b0a40ab192` contra `bf3831a8ee51`). El `diff` da **una sola línea**: `Copyright (c) 2023, aixm` contra
`Copyright (c) 2025, aixm`. 📌 **La plantilla BSD-2-Clause lleva un campo por proyecto —`AÑO, TITULAR`— y
cuando el titular es el mismo y los dos años tienen 4 dígitos, las longitudes COLISIONAN POR CONSTRUCCIÓN.**
⇒ La obligación 8 heredada (*«la longitud no identifica una licencia»*) **se endurece: dentro de un mismo
dueño la longitud es CONSTANTE y por tanto transporta CERO información.** Y `ADM-XSLT-Report-Templates`
(1.293 B, `bf3831a8ee51`) es **byte-idéntico** a `Donlon_2025` porque comparte año **y** titular.

**Licencia modal de la cohorte, leída por bytes (`74-P10` ACIERTA):** **BSD-2-Clause 7 de 12** ·
sin fichero **3 de 12** · BSD-3-Clause **2 de 12**. 🔴 **Invierte la constante de `healthcare` c44**, donde el
estado modal era la AUSENCIA (81,3 % sin fichero). 📌 **Un organismo de norma europeo licencia por defecto;
el plano clínico no. La licencia modal es propiedad del GREMIO, no del software.**


## 2026-12-14 — pasada 73: dos censos del mismo plano, 46 contra 37.792 — y el oficial más vivo no aparecía en ninguno de los dos por su nombre

**La obligación 2 que dejó la pasada 72 —*decidir el canal del censo ANTES de contar*— cobró inmediatamente y
en la misma dirección.** DATEX II es a la vez un **formato que se nombra** en el nombre del repositorio y un
**identificador que se escribe dentro del código** (el espacio de nombres `http://datex2.eu/schema/`). Los dos
canales, medidos:

| Canal del censo | Consulta | Resultado |
| --- | --- | --- |
| **por nombre** | `search/repositories` `datex2` | **46 repositorios** |
| por nombre, variantes | `datex ii` · `datex` | 51 · 301 |
| **por código** | `search/code` `"datex2.eu/schema"` | 🥇 **37.792 ficheros** |
| por código, control | `DATEX2 language:XML` | 33.568 ficheros |
| por código, control | `datex2 extension:xsd` | 666 ficheros |

🥇🥇 **821× entre los dos denominadores, y la diferencia no es de escala: es de CONTENIDO.** En la cabeza de
100 resultados del censo por código hay **21 repositorios distintos**, y entre ellos aparecen cosas que el
censo por nombre **no puede ver**, porque no llevan «datex» en el nombre:

| Repositorio hallado SÓLO por código | Quién es | Por qué importa |
| --- | --- | --- |
| [`tmfg/digitraffic-road`](https://github.com/tmfg/digitraffic-road) | 🥇 **Fintraffic** (empresa estatal finlandesa) | **5.083 commits, vivo el 2026-12-11.** Es el repositorio **más activo de todo el plano** y el censo por nombre lo daba por inexistente |
| [`NDW-Realtime/ndw-ocpi-receiver`](https://github.com/NDW-Realtime/ndw-ocpi-receiver) | **NDW**, el NAP neerlandés | 1 commit (2022-04-04): el NAP publica, pero publica una semilla |
| [`openTdataCH/ojp-nova`](https://github.com/openTdataCH/ojp-nova) | Open Transport Data CH (oficial) | 164 commits, vivo hoy, **sin licencia** |
| [`tomtom-international/openlr`](https://github.com/tomtom-international/openlr) | TomTom | la referenciación de localización sin la que el incidente no se cruza con otro mapa |

### Lo que se movió esta semana, por nombre

| Repositorio | Licencia (bytes) | `git log` | Nota |
| --- | --- | --- | --- |
| [`datex2-tools/datex2-xml2json`](https://github.com/datex2-tools/datex2-xml2json) | **EUPL-1.2**, 13.818 B / `15ccc20698d9` | 2026-03-09 → **2026-12-14** | ⚠️ **parece oficial y no lo es**: sus committers son `mfdz.de` y `binary-butterfly.de`, sociedad civil alemana. El nombre de la organización y la licencia europea **no** acreditan a nadie |
| [`JannikHerter/openwebmap`](https://github.com/JannikHerter/openwebmap) | **AGPL-3.0**, 34.523 B / `0d96a4ff68ad` | 2026-11-19 → **2026-12-14**, **1.287 commits** | alternativa web a Google Maps sobre OSM **con tráfico en vivo de fuentes públicas**; el repo más rápido del plano |
| [`CarregaErvilhas/nap-dashboard`](https://github.com/CarregaErvilhas/nap-dashboard) | NOASSERTION (insignia; **sin leer**) | 2026-08-16 → **2026-12-14**, 290 commits | análisis de la red portuguesa: NAP **MOBI.E** (DATEX II), tarifas y registro DGEG |
| [`OpenChargingCloud/WWCP_DatexII`](https://github.com/OpenChargingCloud/WWCP_DatexII) | AGPL-3.0 (insignia) | 2025-02-19 → **2026-12-14**, 98 commits | puente entre protocolos de recarga y DATEX II v3 |
| [`rneubauer/apx`](https://github.com/rneubauer/apx) | NOASSERTION (insignia) | 2026-08-06 → 2026-11-17, 210 commits | norma complementaria abierta a **APDS 4.1** para API de aparcamiento |

### Censo de ruido del plano, #226–#231 — el token `datex` es 60 % otra cosa

| # | Token | Población | Ruido medido en la cabeza leída |
| --- | --- | --- | --- |
| **#226** | `datex` | **301** | 🔴 **18 de 30 no son tráfico (60 %)**: [`mumuy/datex`](https://github.com/mumuy/datex) **79★**, una biblioteca china de **formateo de fechas**, es la posición 1 del token |
| **#227** | `datex` (familia `unyt-org`) | — | **8 de los 30** son [`unyt-org/datex-specification`](https://github.com/unyt-org/datex-specification) y hermanos: **otro protocolo llamado DATEX**, sin relación con el tráfico. *«The official DATEX Specification»* — y no es ésta |
| **#228** | `datex` (salud) | — | 🥇 [`anaesthetic-health-chart/anaesthetic-adaptor-vscapture`](https://github.com/anaesthetic-health-chart/anaesthetic-adaptor-vscapture): **DATEX es también un monitor de anestesia** (Datex-Ohmeda). Cuarto significado distinto del mismo token |
| **#229** | `datex` (juegos) | — | [`QuantumApprentice/DatExplorer-II`](https://github.com/QuantumApprentice/DatExplorer-II): empaquetador de ficheros `.DAT` de **Fallout 1/2** |
| **#230** | `capufe` | **22** | 🔴 **0 de 4 en plano**: la posición 1 es [`vnt87/capufeed`](https://github.com/vnt87/capufeed), *«una app para seguir las tomas de mi bebé Capu»*. El operador federal de autopistas de México comparte token con un diario de lactancia |
| **#231** | `datex brasil` · `uoct chile` · `vics japan traffic` | **0 · 0 · 0** | los tres devuelven **cero repositorios**: fuera de EMEA el token no nombra nada, y eso se mide, no se supone |

⚠️ **Lectura para quien compre por token:** las cuatro consultas más obvias de este plano (`datex`, `capufe`,
`datex brasil`, `uoct chile`) llevan a una biblioteca de fechas, a un diario de lactancia y a dos ceros — y
**ninguna de ellas encuentra el repositorio de 5.083 commits que es el plano de verdad**.

## 2026-12-14 — pasada 72: contar repositorios dijo CERO y contar código dijo 1.144 — el censo por nombre se invirtió

**Lo que se movió, medido por dos censos distintos sobre el MISMO plano.** El Reglamento (UE) 692/2011 obliga a
los institutos nacionales a transmitir la estadística de turismo a Eurostat; Eurostat la disemina por su API.
La pregunta de la nominación era quién publica la proyección que de verdad se consume. **Antes de llegar a la
respuesta, el instrumento falló de una manera que hay que registrar.**

| Censo | Instrumento | Resultado |
| --- | --- | --- |
| Por **nombre de repositorio** | `search/repositories q=tour_occ` | **15 repositorios, y 15 son ruido** |
| Por **contenido de código** | `search/code q=tour_occ` | 🥇 **1.144 ficheros** |
| Idem, una tabla concreta | `search/code q=tour_occ_nin` (pernoctaciones) | **526 ficheros** |
| Idem, otra tabla | `search/code q=tour_occ_arm` (establecimientos) | **81 ficheros** |

🥇🥇 **El censo por nombre no se queda corto: dice lo CONTRARIO. Cero contra 1.144.** La pasada 71 midió que en
un plano con regulador contar repositorios **SOBREESTIMA** la adopción ~3× porque el regulador publica su propio
expediente. Esta pasada mide el error en la otra dirección y por otra causa: **cuando el artefacto del plano es
un CÓDIGO DE CONJUNTO DE DATOS y no un formato, nadie bautiza su repositorio con él — lo escribe dentro.**
🔧 **Obligación nueva para la pasada 73: antes de citar cualquier recuento, decídase si el artefacto del plano
es un FORMATO (se nombra el repo) o un IDENTIFICADOR DE DATO (se escribe en el código), y cénsese por el canal
que corresponda. Las dos direcciones del error ya están medidas; no hay excusa para elegir mal el canal.**

**Quién consume de verdad el conjunto regulado, leído del código y no del README:**

| Repositorio | Qué hace con el dato de turismo regulado |
| --- | --- |
| [`eurostat/eurostat-map`](https://github.com/eurostat/eurostat-map) | 🥇 **la librería de mapas de EUROSTAT**: `test/manual/GISCO/tourism/map.js` pide `format=JSON` contra `api/dissemination/statistics/1.0/data/` |
| [`atanasster/electionsbg`](https://github.com/atanasster/electionsbg) | `scripts/watch/sources/eurostat_tourism.ts` — vigilante en TypeScript del dato de turismo |
| [`KrishJaidka/tourism-analytics`](https://github.com/KrishJaidka/tourism-analytics) | cuaderno `02 Dataset Cleaning [estat_tour_occ_arm].ipynb` |
| [`lorenzo-ruffino/data-viz`](https://github.com/lorenzo-ruffino/data-viz) | `Turismo Estate 2026/input/eurostat_tour_occ_arm.query.yaml` — la consulta versionada como dato |
| [`vpicouet/maps`](https://github.com/vpicouet/maps) | `svgs_eurostat_maps/_info/TOUR_OCC_ARM.json` |
| [`MalcolmJSimpson/EuroTourismOccupancy`](https://github.com/MalcolmJSimpson/EuroTourismOccupancy) | 🥇 **5 ficheros, y uno es `tour_occ_anor.tsv` COMETIDO AL REPOSITORIO** |
| [`LorelizDev/analysis_tourist_occupancy_spain`](https://github.com/LorelizDev/analysis_tourist_occupancy_spain) | 🥇 **analiza ocupación turística española contra `ine.es`, NO contra Eurostat** |

🥇🥇 **`EuroTourismOccupancy` destapa un QUINTO modo de consumo que la nominación no nombraba:** ni SDMX-ML, ni
SDMX-CSV, ni JSON-stat, ni TSV-por-API, sino **TSV COPIADO DENTRO DE GIT**. Para el consumidor pequeño el
contrato de facto no es un extremo: **es un fichero en un repositorio, fechado por su commit.** Es el mismo
patrón de *datado por contenido* que esta KB midió en OPTD y OurAirports (pasadas 67 y 68), reaparecido en un
plano sin ninguna relación.

🥇 **Y `analysis_tourist_occupancy_spain` parte EMEA por dentro:** el obligado a transmitir (el INE) publica su
propia proyección, y el ecosistema local consume ÉSA, saltándose al regulador que recibió el dato. **La escala
de tres valores (H1/H2/H3) del sobre resultó demasiado gruesa para una sola región, y la rama (i) se
pre-declaró justo para esto.**

### Censo de ruido — series #220 a #225 (obligación: todo recuento de ausencia con su listado crudo)

| # | Token | Hits | Qué hay de verdad |
| --- | --- | --- | --- |
| **#220** | `tour_occ` (nombre de repo) | **15** | 🥇🔴 **ruido del 100 %: 15 de 15.** `OccitanieTourGuide`, `OcculusVirtualTour`, `occation-tour`, `occusense-smart-tourniquet`, `negros-occidental-tourism`, `occ-accessibility-tour` (un tour vocal de un *college*), `32_tour_occupational_hazards`, y un volumen de *Le Tour du Monde: Indes Occidentales* de 1860 en Project Gutenberg. **El código de un conjunto de datos oficial es el PEOR token de censo que esta KB ha medido** |
| **#221** | `sdmx` | **551** | 🥇 **limpio: 13 de los 14 primeros son estadística.** Único intruso: `jjmontesl/cubetl` (28★ MIT), un marco de ETL genérico. **Espejo de `iwxxm` en la pasada 71: el acrónimo de la norma no colisiona** |
| **#222** | `json-stat` contra `jsonstat` | **1.981 / 80** | el guion multiplica el recuento por **24,8×** sobre el mismo estándar. **Un censo que elija una de las dos grafías se equivoca en un orden de magnitud** |
| **#223** | `eurostat` | **1.550** | limpio en cabeza, pero **mide el EMISOR, no el plano**: mezcla turismo, asilo, NACE y demografía |
| **#224** | `mcp ibge` · `mcp inegi` · `mcp indec argentina` | **55 · 14 · 11** | limpios, y **son el control de capacidad de LATAM**: 80 repositorios de agente sobre dato oficial, **cero de una agencia** |
| **#225** | `mcp estadistica oficial` | **0** | 🔴 **cero en español.** El token que un comprador hispanohablante teclearía primero no devuelve NADA, mientras `mcp ibge` devuelve 55. **La población existe y el idioma del buscador la esconde** |

🔧 **Regla de censo que sale de #220 contra #221, y vale para cualquier vertical: la limpieza de un token no
depende de lo especializado que sea, sino de si es una PALABRA INVENTADA (`sdmx`, `iwxxm`: limpios) o una
ABREVIATURA DE PALABRAS REALES (`tour_occ`: 100 % ruido). Los códigos de conjunto de datos oficiales son
siempre lo segundo, porque se construyen truncando inglés.**

## 2026-12-14 — pasada 71: el formato que la ley exige tiene 34 repos en todo GitHub, y 9 son traductores

**Lo que se movió, medido por bytes y por censo completo.** El Anexo 3 de OACI exige **IWXXM** —XML/GML con XSD
y Schematron— para el intercambio internacional de meteorología aeronáutica **desde noviembre de 2020**
(Enmienda 78, aplicabilidad con la 79; la retirada del TAC se propone para **2030**, Enmienda 83 con
aplicabilidad prevista en **nov-2027**). **El censo de su ecosistema público cabe en una pantalla.**

| Token | Hits | Qué hay realmente en la cabeza |
| --- | --- | --- |
| `iwxxm` | **34** | 🥇 **población mundial completa y 100 % limpia: cero ruido.** 9 traductores, 16 artefactos de la propia norma, 1 validador, 3 de datos de ejemplo, **5 aplicaciones y las cinco con 0★** |
| `metar parser` | **175** | los 12 primeros son analizadores reales de TAC, **10 de 12 MIT** |
| `bufr` | **295** | 🔴 **4 de 12 son herramientas de BÚFER**: `bufresize.nvim` 175★, `mini.bufremove` 115★, `uber/bufrw` 32★, `super-bufrd` 29★ |
| `metar` | **4.513** | 🔴 **9 de 12 son colisiones con `meta-`**: `metarank` 2.464★, `MetaRadar` 1.608★, `metarget` 1.429★, `metaRTC` 1.165★, `MetaRocq` 575★, `MetaRec` 308★, `metareflect` 262★, `MetaR-CNN` 202★, `metarest` 191★ |

**La capa que de verdad existe, con licencia leída por bytes:**

| Repo | Licencia (blob) | ★ | Último push | Qué aporta |
| --- | --- | --- | --- | --- |
| [wmo-im/iwxxm](https://github.com/wmo-im/iwxxm) | 🔴 **sin fichero de licencia** | 63 | 2026-10-30 | los esquemas normativos que la ley exige usar |
| [mgoberfield/GIFTs](https://github.com/mgoberfield/GIFTs) | 🔴 GPL-3.0 (32.473 B / `1b3782ccad7b`), insignia `NOASSERTION` | 17 | 2025-12-29 | el traductor TAC→IWXXM de referencia |
| [moryakovdv/iwxxmConverter](https://github.com/moryakovdv/iwxxmConverter) | Apache-2.0 (9.158 B / `7406c86c7a8e`) | 9 | 2026-07-24 | JAXB embebible |
| [fmidev/fmi-avi-messageconverter-iwxxm](https://github.com/fmidev/fmi-avi-messageconverter-iwxxm) | MIT (1.077 B / `bfa952289df9`) | 6 | **2026-12-14 (hoy)** | el módulo del servicio meteorológico finlandés |
| [EMPIRIC2/TAC-to-IWXXM](https://github.com/EMPIRIC2/TAC-to-IWXXM) | Apache-2.0 *(insignia)* | 4 | 2026-12-11 | web + microservicios, el más nuevo del plano |
| [0neTX/Iwxxm.Net](https://github.com/0neTX/Iwxxm.Net) | MIT *(insignia)* | 2 | 2026-12-11 | procesador .NET, activo este mes |

🥇 **El hallazgo que hay que llevarse: el ecosistema del formato obligatorio ES la capa de adaptación.** Lo que
está vivo esta semana (`fmidev` hoy, `EMPIRIC2` y `0neTX` el día 11) son **convertidores**, no aplicaciones.

### Censo de ruido — series #214 a #219 (obligación: todo recuento de ausencia con su listado crudo)

| # | Token | Hits | Patología medida |
| --- | --- | --- | --- |
| **#214** | `metar` | 4.513 | **colisión de prefijo con `meta-`**: 9 de los 12 primeros. El token del formato más consumido del plano es inservible para censar el plano |
| **#215** | `bufr` | 295 | **colisión con «buffer»**: 4 de 12 son plugins de Neovim y utilidades de JavaScript |
| **#216** | `aviation weather` | 1.060 | 🥇 **posiciones 3 y 7 son el guion de la película *Bee Movie*** (`danderfer/Comp_Sci_Sem_2` 234★, `MarkipTheMudkip/in-class-project-2` 99★) — **el mismo artefacto que `retail` encontró en `nicotine` y travel en la pasada 53** |
| **#217** | `metar json api` | **9** | población entera de nueve, y **uno de los nueve es una plataforma de datos musicales** (`yashhooda1/soundpulse`) |
| **#218** | `iwxxm` | **34** | 🥇 **ruido CERO: precisión del 100 %.** El espejo exacto de `#214` — un token tan especializado que no colisiona con nada, y por eso mismo delata que su población es pequeña, no que su búsqueda sea mala |
| **#219** | `redemet` | **27** | limpio; **es el control intra-región de LATAM** (`intel/trends.md` §537): la región construye lectores de meteorología aeronáutica, contra la API JSON de su agencia, no contra el formato de la norma |

🔧 **Regla de censo que sale de #214 contra #218, y vale para cualquier vertical: un token con MUCHOS hits y
mucho ruido y un token con POCOS hits y ninguno pueden describir el mismo plano. El recuento no mide adopción;
mide cuántas cosas se llaman parecido. Antes de citar un ratio entre dos tokens hay que clasificar qué HACE
cada repositorio** — en este plano, 25 de los 34 de `iwxxm` son el expediente del propio regulador y no consumo.

## 2026-12-14 — pasada 70: el emisor que EMITE dos tipos y DOCUMENTA uno, en su propio repositorio

**Lo que se movió, medido por bytes.** El emisor del fichero que todo el ecosistema ADS-B consume,
[`flightaware/dump1090`](https://github.com/flightaware/dump1090), publica en `README-json.md` (**13.303 B /
`257bd2cc2720`**), línea 51, literal: *«alt_baro: the aircraft barometric altitude in feet»*. **Un número.**
Y en `net_io.c` (**103.581 B / `e8146ab62cfb`**), dos líneas que no se tocan nunca:

```c
1769:  p = safe_snprintf(p, end, ",\"alt_baro\":\"ground\"");
1772:  p = safe_snprintf(p, end, ",\"alt_baro\":%d", a->altitude_baro);
```

🔴 **El mismo repositorio emite una CADENA y un NÚMERO en el mismo campo, y su documentación describe sólo el
número.** El fork vivo, [`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) (`README-json.md`,
**22.058 B / `abb581d94e5c`**), línea 56, sí lo dice: *«in feet **as a number OR "ground" as a string»***.

🥇🥇 **Control INTRA-EMISOR del tipo más limpio que este KB ha conseguido: no hay que comparar dos proyectos,
dos países ni dos licencias. Es el MISMO repositorio contradiciéndose entre su `README` y su `.c`.** Mata de
entrada *«no lo documentaron porque es un proyecto pequeño»* (es el de FlightAware) y *«el fork es menos
riguroso»* (el fork es el que lo documenta bien).

### Y el mismo emisor publica las DOS soluciones de diseño, en dos serializaciones

| Serialización del mismo dato | Cómo lleva el estado de suelo | Consecuencia para el consumidor |
| --- | --- | --- |
| **JSON** (`aircraft.json`) | 🔴 **sobrecarga `alt_baro`** con la cadena `"ground"` | el tipo cambia bajo el mismo nombre |
| **Binario** (`/re-api`, leído por `tar1090/html/formatter.js:541`) | ✅ **campo aparte**: `ac.airground = u8[68] & 15`, y `alt_baro` siempre numérico (`s16[10] * 25`) | imposible confundirlos |
| **Protobuf** ([`Mictronics/readsb-protobuf`](https://github.com/Mictronics/readsb-protobuf) `readsb.proto:31,43-49`) | ✅ **`int32 alt_baro` + `enum AirGround air_ground = 15`** | **el tipo PROHÍBE la cadena** |

🥇🥇 **El hallazgo que viaja a una reunión: el mismo proyecto, con el mismo dato, resolvió el problema bien dos
veces y mal una, y la mala es la que todo el mundo consume.** La culpa no es del equipo: es que **JSON no tiene
cómo declarar «este entero a veces es una palabra», y protobuf sí, así que en protobuf la pregunta ni se
plantea.** 🔧 **Regla de elección de formato que sale de aquí, y es vendible: si el contrato tiene un estado
especial, el formato que no sabe tiparlo lo acabará metiendo DENTRO de un campo de datos.**

🔴 **Y la copia del contrato se llevó la mitad equivocada.** `readsb.proto:31` declara
`int32 alt_baro = 5; // The aircraft barometric altitude in feet.` — **el comentario es la frase del
`README` del ORIGEN, la que omite la cadena**, pegada encima de la declaración de tipo que la prohíbe.
**Quien escribió el `.proto` copió la documentación incompleta y, por suerte, el tipo correcto.**

### Movimiento del plano del horario (GTFS), que es el plano permisivo del vertical

- [`MobilityData/awesome-transit`](https://github.com/MobilityData/awesome-transit) — **1.880★**, **CC0-1.0**,
  empuje **2026-12-03**: sigue siendo el índice de entrada del vertical.
- [`motis-project/motis`](https://github.com/motis-project/motis) — **654★**, **MIT**, C++, empuje
  **2026-12-12**: enrutamiento multimodal + geocodificación + teselas. **La base MIT más seria del plano.**
- [`public-transport/transitous`](https://github.com/public-transport/transitous) — **783★**, empuje
  **2026-12-14**, 🔴 **sin licencia ninguna**. Es el repo más activo del grupo y **no es importable**.
- [`BlinkTagInc/node-gtfs`](https://github.com/BlinkTagInc/node-gtfs) — **506★**, **MIT**, empuje
  **2026-11-23**: GTFS Schedule y Realtime a SQLite/PostgreSQL/MySQL.
- [`hove-io/navitia`](https://github.com/hove-io/navitia) — **457★**, 🔴 **AGPL-3.0**, rama por defecto `dev`,
  empuje **2026-12-14**: plataforma entera; **se despliega como servicio, no se embebe**.

### 🔎 Censo de ruido #208–#213 — el acrónimo del estándar vuelve a ser basura, y esta vez con genómica dentro

| # | Token | Hits | Qué devuelve la cabeza | Lección |
| --- | --- | --- | --- | --- |
| **#208** | `adsb` | **3.383** | 🔴 **`adsbypasser` (1.798★, BSD-3)** es un **BLOQUEADOR DE ANUNCIOS** — casa por `ads`+`b`. El resto: decodificadores, receptores y alimentadores | **0 de 12 son aplicaciones de viaje** |
| **#209** | `gtfs` | **7.607** | 🔴 **`NBISweden/AGAT` 587★, `agshumate/Liftoff` 564★ y `gpertea/gffread` 505★ son GENÓMICA** — *Gene Transfer Format* | **3 de 12 de la cabeza son biología molecular** |
| **#210** | `travel ai agent` | **8.525** | 🔴 `Continuum-AI-Corp/OrcaReplay` **1.311★** es *«time travel for AI agents»* (depuración), `LC044/TrailSnap` **973★** es un **álbum de fotos** | *travel* casa con *viaje en el tiempo* y *fotos de viaje* |
| **#211** | `travel agency management system` | **770** | cabeza en **50★**, y son **proyectos de asignatura**: PHP y Java de 2015-2024, **9 de 12 sin licencia** | 🥇 **el tier de ERP de agencia NO EXISTE en abierto** |
| **#212** | `booking engine open source` | **30** | el token entero devuelve **30 repositorios** | un token casi vacío: no se puede censar un plano con él |
| **#213** | controles negativos inventados | **0 refs** | `gmilano/altbaro-type-audit-70`, `flightaware/aircraft-json-schema-registry` | ambos muertos, como debían |

🥇 **La lección confirma y AMPLÍA la de la pasada 69.** Aquélla dijo: *el acrónimo del estándar colisiona, el
nombre del operador no*. Ésta añade el caso peor: **`gtfs` no colisiona con otro software de transporte, colisiona
con BIOINFORMÁTICA, y los tres repositorios genómicos tienen más estrellas que el validador canónico del
estándar** (587/564/505 frente a **436** de `MobilityData/gtfs-validator`). 🔧 **Un comprador que ordene por
estrellas el token del estándar se lleva tres herramientas de análisis de genes antes que el validador
oficial.** Y **#211** da el caso contrario y más caro: **un token perfectamente descriptivo, 770 repositorios, y
ni uno sirve.** Buscar con el nombre del problema no encuentra la solución; encuentra los deberes de quien
estudió el problema.

## 2026-12-14 — pasada 69: el `cron` de los lunes que mantiene el dato FRESCO y la atribución AÑOS VIEJA

**Lo que se movió, medido por bytes.** El emisor de micromovilidad del vertical,
[`MobilityData/gbfs`](https://github.com/MobilityData/gbfs), publica `systems.csv` (**187.528 B /
`fb72de065db3`**, **1.289 filas de datos, 10 columnas, 48 países**) bajo **CC-BY 3.0 Unported** — licencia
leída por bytes en `LICENSE`, **19.467 B / `e6bc9e9c4747`**, **no 4.0**. Su `HEAD` al medir era
`317e57f633760a` del **2026-12-11**.

**El consumidor vendorizado, datado por CONTENIDO (obligación 3) — y la obligación se REFUTA a sí misma:**

| Medida | Valor |
| --- | --- |
| Copia vendorizada en [`jakehadar/gbfs-client`](https://github.com/jakehadar/gbfs-client) | 187.261 B / `c6c618ec884b`, 1.287 filas |
| `git blob` de esa copia | `e84ed4c2af65b922367278d641c9c9d0339cafc6` |
| Commit del emisor con ese blob EXACTO | `4164ad3dd448` del **2026-11-30** |
| Commit del consumidor que la vendorizó | `0856f72a5942` del **2026-11-30** |
| **Desfase contenido ↔ commit** | ✅ **0 días** |
| Desfase frente al `HEAD` del emisor | **11 días**, 267 B, 2 filas |

🥇 **`R69-5` — condición de frontera sobre una obligación PERMANENTE de la flota.** La obligación 3 dice *«la
edad de una copia es por CONTENIDO, no por commit»*, y la pasada 68 la midió con **+95 d** y **+216 d** de
divergencia. Aquí el desfase es **exactamente 0**, y la causa es estructural: la vendorización está
**AUTOMATIZADA**. El fichero `.github/workflows/update-systems-csv.yml` corre
`cron: '0 6 * * 1'` —**todos los lunes a las 06:00 UTC**— con una compuerta de cordura previa
(`if [ "$lines" -lt 100 ]` ⇒ `::error::` y no reemplaza). **La obligación 3 sólo muerde cuando la
vendorización es MANUAL; donde la hace un workflow, las dos fechas coinciden por construcción y la obligación
no devuelve nada.** 🔧 **Y es diagnosticable DESDE FUERA sin clonar nada: la presencia de un workflow
programado PREDICE que contenido ≈ commit.**

🔴 **`R69-6` — pero el mismo `cron` congela la IDENTIDAD DEL EMISOR mientras mantiene el dato fresco.** La
línea que descarga dice, literal:
`curl -sSLf -o /tmp/systems.csv https://raw.githubusercontent.com/NABSA/gbfs/master/systems.csv`
— **`NABSA`, el dueño ANTERIOR.** El repositorio es hoy de `MobilityData`; GitHub redirige, así que la tubería
**sigue funcionando en silencio** y el commit resultante se titula *«Update bundled systems.csv from upstream
NABSA/gbfs»*. **Dato con 11 días; atribución con años.** 🥇 **Y no es cosmético: la licencia del emisor es
CC-BY 3.0, que EXIGE atribución. Una tubería automática que nombra al dueño equivocado es un defecto de
cumplimiento de licencia, no un detalle de estilo.**

**Repos de plataforma verificados este ciclo** (existencia por `git ls-remote --symref`, que da la rama por
defecto en la misma llamada; estrellas y licencia por `search/repositories` con `repo:`):

| Repo | ★ | Insignia | Blob leído | Rama por defecto |
| --- | --- | --- | --- | --- |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **14.633** | **OSL-3.0** | no leído | 🔴 `develop` |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | **2.802** | 🔴 `NOASSERTION` | ✅ **LGPL-3.0**, 2.195 B / `c06d1c949652` | 🔴 `dev-2.x` |
| [`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs) | **356** | **Apache-2.0** | no leído | `main` |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | — | CC-BY-3.0 | ✅ 19.467 B / `e6bc9e9c4747` | `master` |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | — | — | no leído | 🔴 `dev` |

🥇🥇 **`R69-7` — ESTA PASADA MIDIÓ LAS DOS DIRECCIONES DE `NOASSERTION` EN EL MISMO PLANO, y tienen
consecuencias comerciales OPUESTAS:**

- ✅ [`cascadiacollections/citibike.php`](https://github.com/cascadiacollections/citibike.php) — insignia
  `NOASSERTION`, blob = **MIT ÍNTEGRA**, 1.093 B / `7fe9bfc4de53`. La única desviación es **una línea de
  nombre de proyecto antepuesta** antes del copyright (`Citibike-PHP Copyright (c) 2013 Kevin Coughlin`), y
  eso basta para que el detector no case. **Falla PERMISIVAMENTE: es usable y la insignia lo oculta.**
- 🔴 `opentripplanner/OpenTripPlanner` — insignia `NOASSERTION`, blob = **aviso de LGPL-3.0**. **Falla
  RESTRICTIVAMENTE: quien lea «NOASSERTION, pero es un proyecto grande y serio» se mete copyleft en un
  entregable de cliente.**

🔧 **La misma insignia, 2.802★ y 2★, y la insignia no distingue cuál es cuál. Léase el blob, en las DOS
direcciones — undécima y duodécima causa de desacuerdo que caza esta flota.**

**Ramas por defecto NO estándar añadidas al censo de la flota (4 nuevas):** `OpenTripPlanner` = `dev-2.x`,
`navitia` = `dev`, `QloApps` = `develop`, `Dolibarr/dolibarr` = `develop`. Se suman a `odoo` = `20.0`,
`bagisto` = `2.5`, `unopim` = `3.x`. **Clonar con `-b main` falla en las siete.**

⚠️ **Hueco declarado:** de los repos de plataforma de la tabla sólo se leyeron por bytes **2 de 5** licencias;
`QloApps`, `mobility-database-catalogs` y `navitia` van con su insignia **y así se marcan**.

## 2026-12-14 — pasada 68: un emisor DIARIO, 6 consumidores, y el 98,9 % de las «bajas» que no eran bajas

**Lo que se movió, medido por bytes.** El segundo emisor de referencia aeroportuaria del vertical,
[`davidmegginson/ourairports-data`](https://github.com/davidmegginson/ourairports-data) (**543★, 83 forks**,
insignia y blob coincidentes: **Unlicense**, 1.211 B), publica **volcado diario**: **1.842 commits**, de los
que **1.819 tocan `airports.csv`** (12.781.953 B, **86.529 filas**, 19 columnas). Es el primer emisor de esta
KB con histórico suficiente para **fechar cualquier copia por contenido** en vez de creérsela.

**El reparto real del cambio, con los dos denominadores (obligación 14):**

| Ventana | Altas aparentes | Bajas aparentes | **Re-clave** | **Altas reales** | **Bajas reales** | Cierres en sitio |
| --- | --- | --- | --- | --- | --- | --- |
| 2024-12-15 → 2025-12-15 | 9.206 | 6.360 | **6.288** | **2.870** | **69** | 710 |
| 2026-04-09 → `HEAD` (249 d) | 1.454 | 41 | 0 | **1.454** | **41** | 521 |

🔴 **El 98,9 % de las «bajas» de la primera ventana no eran bajas: eran cambios de `ident` con el `id` interno
intacto** (`00AR` → `US-9352`, `00CO` → `US-9353`, …; **5.428 de ellas códigos locales de EE. UU. de 4
caracteres**). **Un comparador que mida «claves que desaparecen» miente por un factor de 92 en este fichero.**

🥇🥇 **Y el hallazgo que ordena el plano: la asimetría altas/bajas NO es del emisor, es del PREDICADO del
consumidor.** La misma ventana de 249 días, leída a dos niveles:

| Nivel | Altas | Bajas | Ratio |
| --- | --- | --- | --- |
| **FILA** (quien copia el fichero entero) | 1.454 | 41 | **35,5 : 1** |
| **FILTRO** `large+medium` con ident ICAO (lo que ve `pyModeS`) | 17 | 10 | **1,7 : 1** |

**Amplificación = 20,9×.** Y **ninguna de las 10 salidas del filtro es una fila borrada**: las 10 **siguen en
el emisor** y salieron por cambio de `type` —4 a `closed` (Coventry `EGBE`, Stephenville `CYJT`, Gävle `ESSK`,
Hohhot `ZBHH`), 4 a `small_airport`, 2 a `heliport`—. Simétricamente, **sólo 2 de las 17 entradas son
aeropuertos nuevos**: 14 son ascensos y 1 es una reapertura. ⇒ **Cuando la pertenencia de una fila depende de
un campo MUTABLE, una reclasificación ES un alta o una baja.**

**El datado por contenido, que vuelve a desmentir las fechas (`R67-3` sobre otro corpus):**
la base de [`junzis/pyModeS`](https://github.com/junzis/pyModeS) (**678★**) casa con **diferencia simétrica
EXACTAMENTE 0** contra la revisión `e04df920f399` del **2026-04-09**. Pero el último commit **del propio
fichero** es del **2026-07-13** (y se titula `perf(pipe): restore high-volume streaming throughput` — **un
commit de rendimiento que no regeneró el dato**) y la publicación vigente es **`v3.7.0` del 2026-11-11**.
🔴 **El dato lleva 249 días detrás de una etiqueta de hace 33. La edad es POR CONTENIDO, no por commit ni por
release.**

**El censo, con su suelo dicho:** `ourairports` = **38.912** y `ourairports-data airports.csv` = **3.120** en
`search/code`, **pero son scripts, no copias** — el CSV de 12,7 MB **no se indexa** (`R67-1`). **El censo
honesto son los 6 consumidores leídos por árbol**, y se publica como suelo.
🔴 **Y `filename:airports.csv` (3.144) está envenenado: 10 de los 10 primeros son de OTRO emisor** —5 son el
fichero de **vega-datasets**, uno el padrón **FAA** de `tidyverse/nycflights13`, uno el de demoras del **US
DOT**—. **Cero de los diez traen el esquema de 19 columnas. El nombre del fichero no identifica al emisor: la
cabecera sí.**

**Cero código de terceros ejecutado: 29.ª pasada consecutiva.** Existencia y ramas por
`git ls-remote --symref`; bytes por `clone --filter=blob:none` + `ls-tree` + `cat-file`.
🔴 **`gh api repos/{o}/{r}`, `users/{login}` y `repos/.../contents/...` NO funcionan fuera del alcance de la
sesión** —el tercero devuelve **cadena vacía sin error**—: estrellas e insignias sólo por
`search/repositories` con el calificador `repo:` (`G68-1`).
## 2026-12-14 — pasada 67: el canal que descubre vendorizaciones SÓLO VE LAS PEQUEÑAS, y lo prueba un repo contra sí mismo

**Lo que se movió, medido por bytes y no por insignia.** El emisor de referencia aeroportuaria de este
vertical, [`opentraveldata/opentraveldata`](https://github.com/opentraveldata/opentraveldata) (**301★**,
insignia `NONE`, licencia real **CC-BY-4.0 sólo en el README** — `R66-5`), **empujó `HEAD`
`d8d1ca110acc` el 2026-12-14T13:56:43+01:00**, es decir **durante esta misma pasada**. Se mueve a diario:
**3.332 revisiones** de `optd_por_public.csv` desde el 2014-10-28.

🥇🥇 **EL HALLAZGO DE INFRAESTRUCTURA DE LA SEMANA, Y ES UN EXPERIMENTO CONTROLADO DE UNA SOLA LÍNEA.**
[`benct/iata-utils`](https://github.com/benct/iata-utils) (**24★, MIT**) vendoriza **DOS** ficheros del mismo
emisor, **en el mismo commit, en el mismo directorio `data/`, del mismo dueño**:

| Fichero vendorizado | Bytes | ¿lo devuelve `search/code` con `filename:`? |
| --- | --- | --- |
| `data/optd_airline_best_known_so_far.csv` | **172.157** | ✅ **SÍ** |
| `data/optd_por_public.csv` | **12.577.584** | 🔴 **NO** |

**Un repo, un commit, un directorio, un emisor, un mismo acto de vendorización. LA ÚNICA VARIABLE ES EL
TAMAÑO.** ⇒ **la recall del canal de descubrimiento es función del TAMAÑO DEL FICHERO, no de que la
vendorización haya ocurrido.**

🔴 **Y la confirmación llega por el otro lado, que es la parte bonita.** `filename:optd_por_public.csv`
devuelve **4 resultados, los 4 en UN SOLO repositorio ajeno**
([`yayayapanterrra/prioritization-tests`](https://github.com/yayayapanterrra/prioritization-tests), un corpus
de `defects4j`). **Se leyó el blob: 132 B, 3 líneas, `version https://git-lfs.github.com/spec/v1`.
ES UN PUNTERO DE GIT LFS, NO EL DATO.** ⇒ 🥇 **precisión 0/4 y recall que se deja fuera un positivo
verificado por bytes. Lo único que el índice SÍ ve es un puntero de 132 B al dato — y lo ve precisamente
PORQUE un puntero es pequeño. Mismo mecanismo, confirmado en las dos direcciones.**

⚠️ **Consecuencia que invierte el riesgo:** cuanto MÁS GRANDE es el valor normativo, MÁS INVISIBLE es su
vendorización — y un fichero grande es un pasivo mayor, no menor. **Todo censo de vendorización construido
sobre búsqueda de código es un SUELO, y está sesgado justo contra las copias que importan.**

**Los 3 vendorizadores reales del emisor, verificados fila a fila contra su histórico** (ninguno modificó
nada; los detalles y la tabla de frescura están en `intel/trends.md` §498):

| Repo | ★ | Licencia (blob) | Qué vendoriza | Revisión del emisor que casa |
| --- | --- | --- | --- | --- |
| [`alexprengere/neobase`](https://github.com/alexprengere/neobase) | 18 | Apache-2.0 | `src/neobase/optd_por_public.csv` | **`HEAD` de hoy, 13:56** — copiado a las 13:59 |
| [`Travelin-ai/airline-codes`](https://github.com/Travelin-ai/airline-codes) | 0 | 🔴 **ninguna** | `optd_airlines.csv` | `acf7edd52776` (2026-11-08) = también `HEAD` |
| [`benct/iata-utils`](https://github.com/benct/iata-utils) | 24 | MIT | `optd_por_public.csv` + `optd_airline_best_known_so_far.csv` | `14bdfa18a807` (**2024-06-20**) y `7fd732203acd` (**2024-05-30**) |

🔴 **Descartados tras LEER EL ÁRBOL, y es un defecto de sonda que se publica:** mi primer clasificador casó
RUTAS por nombre y contó 4 vendorizadores de 14 sondeados. **[`antoncuranz/kompass`](https://github.com/antoncuranz/kompass)
sólo tiene `…/repo/opentraveldata/opentraveldata.go`, un FICHERO GO en un directorio con el nombre del
emisor**, y [`trep/opentrep`](https://github.com/trep/opentrep) (14★, **LGPL-2.1**) sólo una herramienta
`.py` y dos `test-optd-por-*.csv` de prueba. ⇒ **2 de 4 falsos positivos, 50 %. «Tener una ruta con el
nombre del emisor» y «vendorizar su dato» son DOS COSAS, y mi medida las sumaba (obligación 3).**

**Cimientos del plano, con licencia leída y no inferida:** `opentraveldata` **CC-BY-4.0 (en README)**,
[`mwgg/Airports`](https://github.com/mwgg/Airports) **814★ MIT**,
[`datasets/airport-codes`](https://github.com/datasets/airport-codes) **385★, ODC-PDDL-1.0 en
`datapackage.json`**, [`ip2location/ip2location-iata-icao`](https://github.com/ip2location/ip2location-iata-icao)
**275★, CC-BY-SA-4.0 en README**, [`lxndrblz/Airports`](https://github.com/lxndrblz/Airports)
**247★ CC-BY-SA-4.0**. 🔴 **Tres de cinco son copyleft de DATO y ninguna insignia lo dice.**

**Cero código de terceros ejecutado: 28.ª pasada consecutiva, es política.** Todas las URL reverificadas
vivas con `git ls-remote` DESPUÉS de escribir.
## 2026-12-14 — pasada 66: AGPL-3.0 rompe la regla de hashabilidad de la flota con 6 bytes, y a LONGITUD IDÉNTICA

**Lo que se movió en la infraestructura de datos de viaje.** Nueve árboles de repositorio leídos por bytes
(`--filter=blob:none --no-checkout` + `ls-tree` + `cat-file`), **cero código de terceros ejecutado — 27.ª
pasada consecutiva, es política.** Todas las URL **reverificadas vivas con `git ls-remote` después de
escribir**.

🥇🥇 **El hallazgo de licencia de la semana corrige una regla que esta flota lleva doce pasadas dando por
buena.** La pasada 54 de `retail` estableció: *«una licencia es hasheable si y sólo si su plantilla canónica
NO contiene ningún campo por proyecto; GPL-3.0 no lo tiene ⇒ toda copia fiel es idéntica».* **AGPL-3.0 tampoco
tiene campo por proyecto. Y falla igual:**

| Fichero | Longitud | `sha256₁₂` (crudo = LF = sin espacios finales) |
| --- | --- | --- |
| [`jpatokal/openflights`](https://github.com/jpatokal/openflights) `LICENSE` | **34.523 B** | `8486a10c4393` |
| [`RHerAle/SkiNav`](https://github.com/RHerAle/SkiNav) `LICENSE` | **34.523 B** | `0d96a4ff68ad` |

🔴 **Longitud EXACTAMENTE IGUAL, hash distinto, y los dos leídos por bytes en esta misma pasada.** Difieren en
**6 bytes**, todos en el offset 33.212–33.218, dentro del apéndice *«How to Apply These Terms»*: uno escribe
`…as published by\n    the Free Software Foundation…` y el otro `…as published\n    by the Free Software
Foundation…`. **La palabra `by` cruzó el salto de línea.** Mismo número de saltos (661), cero CR, cero
espacios en final de línea en ambos.

🥇 **Mecanismo, `R66-6`: la ausencia de campo por proyecto es NECESARIA pero NO SUFICIENTE para la
hashabilidad. Una plantilla sin campo por proyecto sigue siendo inestable en bytes si contiene PROSA
RE-AJUSTABLE — y GPL/AGPL llevan un apéndice de notificación en prosa que los aguas-arriba re-maquetan. El
re-ajuste mueve una palabra de línea sin cambiar el recuento de bytes.** ⇒ **Y explica por qué esta flota ha
promovido una longitud a constante CUATRO veces y se ha equivocado las cuatro: la longitud es INVARIANTE bajo
re-maquetado y el hash no. La longitud es, en esta familia, el peor discriminador posible.**

**Resto de longitudes de esta pasada, con sus tres normalizaciones (obligación 7), y NINGUNA promovida a
constante:** `mwgg/Airports` **MIT 1.072 B / `685b4a7b0fba`** (titular *mwgg*, 2014) — 🥇 **otro par
misma-longitud/distinto-hash: esta KB ya tenía 1.072 B con `5a68e24ea16a` en `prathammukewar/delay-pay`**,
que es la regla de que MIT no puede casar entre dueños, confirmada una vez más; `ourairports-data`
**Unlicense 1.211 B / `6b0382b16279`** (idéntico crudo/LF/sin-espacios); `amadeus-open-api-specification`
**MIT 1.092 B crudo `ffbb9a8778bf` → 1.085 B `0602aecbfdb4`** al quitar los **7 espacios en final de línea**
que la 65 identificó. 🔴 **Pero ojo al cruce de pasadas: la 65 registró otro cuerpo MIT de 1.085 B con hash
`2a000f317ab8` (`amadeus-python`, año 2018). Mi 1.085 B normalizado da `0602aecbfdb4`. ⇒ Quitarle los
espacios finales al cuerpo de 2017 NO reproduce el cuerpo de 2018: los 7 bytes no eran la única diferencia, y
una longitud compartida sigue sin ser una identidad.**

🔧 **Corrección de canal, y afecta a una afirmación heredada de la flota.** `retail` 54 publicó que un
repositorio inventado *«muere también en la capa de API con HTTP 422 — un segundo certificado de defunción
independiente»*. 🔴 **Falso: `yealexchen/flyai` responde 422 a `search/repositories` con el calificador
`repo:` y sin embargo `git ls-remote` devuelve su `HEAD` (`214bfcc62740`). Un 422 de búsqueda NO es un
certificado de defunción.** La única prueba de existencia que esta KB debe aceptar sigue siendo
`git ls-remote`.

## 2026-12-14 — pasada 65: MIT se parte DENTRO de un mismo dueño por ESPACIOS EN FINAL DE LÍNEA, y `NOASSERTION` esconde LGPL dos veces

**Lo que se movió en la infraestructura de especificación de viaje.** Todas las filas **leídas por bytes**
(clon `--filter=blob:none --no-checkout` + `ls-tree` + `cat-file`): **20 árboles medidos, cero código de
terceros ejecutado — 26.ª pasada consecutiva, es política.**

🥇 **El hallazgo de licencia de la semana es el primero que esta flota mide DENTRO de un mismo dueño.**
`amadeus4dev` publica MIT en **dos cuerpos distintos**: **1.092 B / `ffbb9a8778bf`** (titular *Amadeus IT
Group SA*, año **2017**) en `amadeus-java` **y** en `amadeus-open-api-specification`; **1.085 B /
`2a000f317ab8`** (año **2018**) en `amadeus-python` **y** en `amadeus-node`. 🔴 **Los 7 bytes de diferencia NO
son el año** —«2017» y «2018» miden igual—: **son SIETE ESPACIOS EN FINAL DE LÍNEA**, verificados con `diff`
sobre los bytes (`…sociated ` vs `…sociated`). ⇒ **Entre dueños, MIT se parte por el titular; dentro de un
dueño, se parte por espacio en blanco invisible — y la normalización CRLF→LF que esta flota arrastra desde la
pasada 59 no toca ese eje.** Crudo y LF coinciden **20/20**: no hay un solo CRLF en el corpus.

🥇 **Cúmulo de longitud-igual/hash-distinto más grande publicado por esta KB: CINCO ficheros MIT en
exactamente 1.065 B, cinco hashes** — `52c0f5b1820f` · `971c514b8546` · `ab5109aafdb8` · `83373688918f` ·
`f7b70afaf3b7`. **Quinta vez que la flota se recuerda que una longitud es una INSTANCIA, no una constante.**

🔴 **Y `NOASSERTION` vuelve a mentir, ahora en la dirección PERMISIVA y por una causa nueva (la sexta).**
Las dos plataformas más grandes del plano la llevan y **las dos son LGPL-3.0 de verdad**:

| Repo | Insignia | Bytes · `sha256₁₂` | Lo que dicen los bytes | Rama |
| --- | --- | --- | --- | --- |
| [`odoo/odoo`](https://github.com/odoo/odoo) | `NOASSERTION` | 43.529 · `abc09dad5f84` | *«published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3»* + puntero a `COPYRIGHT` | **`20.0`** |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) | `NOASSERTION` | 2.195 · `c06d1c949652` | el **AVISO** LGPL, no el texto canónico | **`dev-2.x`** |

**Causa: un escáner casa PLANTILLAS.** Un aviso, una frase en prosa o un puntero a otro fichero son
declaraciones perfectamente válidas y **no casan ninguna plantilla** ⇒ salen `NOASSERTION`. Quien lea eso
como *«desconocida, probablemente inocua»* se mete copyleft en el entregable.

**Repos de infraestructura que sostienen el plano, verificados vivos esta semana:**

| Repo | Licencia | ★ | Rama | Papel |
| --- | --- | --- | --- | --- |
| [`OAI/OpenAPI-Specification`](https://github.com/OAI/OpenAPI-Specification) | Apache-2.0 | 31.358 | `main` | La norma del peldaño. |
| [`swagger-api/swagger-ui`](https://github.com/swagger-api/swagger-ui) | Apache-2.0 | 29.115 | `main` | Render, acepta los dos peldaños. |
| [`OpenAPITools/openapi-generator`](https://github.com/OpenAPITools/openapi-generator) | Apache-2.0 | 26.903 | `master` | **La pieza que paga el catálogo en dos peldaños.** |
| [`Redocly/redoc`](https://github.com/Redocly/redoc) | MIT | 26.062 | `main` | Documentación de referencia. |
| [`OAI/sig-travel`](https://github.com/OAI/sig-travel) | 🔴 **SIN LICENCIA** | 10 | `main` | El grupo de viaje de la propia OAI. Se lee, no se importa. |
| [`traveltime-dev/traveltime-openapi-specification`](https://github.com/traveltime-dev/traveltime-openapi-specification) | 🔴 **SIN LICENCIA** | 0 | `master` | Un emisor publicando su spec **sin licencia**. |

🔴 **Dato de salud del plano, y es incómodo:** `amadeus4dev/amadeus-open-api-specification` está
**ARCHIVADO desde el 2024-09-30** con **43 estrellas**. La especificación canónica del mayor GDS del mundo
está congelada y casi nadie la mira. **Entorno (`G65-1`): ningún host de proveedor resuelve desde aquí**
—décima pasada consecutiva sin fuente primaria—, así que todo portal de desarrollador queda sin leer y
marcado como hueco.
## 2026-12-14 — pasada 64: Apache-2.0 es HASHEABLE A MEDIAS, y el campo por proyecto explica quién NO puede casar, nunca quién casa

**Lo que se movió en la infraestructura de micromovilidad.** Todas las filas **leídas por bytes**: 17 árboles
clonados con `--filter=blob:none --no-checkout`, `timeout` en todos, **17 de 17 terminaron**, y las licencias
leídas con `git checkout HEAD -- LICENSE` + `sha256sum`. **Ningún código de terceros ejecutado: 26ª pasada,
es política.** `git-lfs` **sí está instalado** (3.4.1) pero **el proxy niega el lote LFS** de un repositorio
fuera del conjunto autorizado (`G64-1`), así que los 175 ficheros LFS se midieron **por sus rutas**, que
nombran operador y versión, y **no por su contenido** — y se dice aquí porque es la diferencia entre un dato
y una inferencia.

| Repo | Licencia (leída por bytes) | Bytes | `sha256₁₂` | ★ | Qué es |
|---|---|---|---|---|---|
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | **CC BY 3.0** | 19.467 | `e6bc9e9c4747` | 933 | La especificación en prosa. Badge: `NOASSERTION` |
| [MobilityData/gbfs-json-schema](https://github.com/MobilityData/gbfs-json-schema) | **Apache-2.0** | 11.358 | `cfc7749b96f6` | 33 | Esquema JSON de 9 versiones + `testFixtures` |
| [MobilityData/gbfs-validator](https://github.com/MobilityData/gbfs-validator) | Apache-2.0 | 11.357 | `c71d239df917` | 24 | **El validador canónico. CERO fixtures de feed en el árbol** |
| [MobilityData/gbfs-validator-java](https://github.com/MobilityData/gbfs-validator-java) | Apache-2.0 (`LICENSE.txt`) | 11.323 | `283ea6cc2997` | 4 | Alternativa Java. **94 ficheros de feed en 9 versiones** |
| [sargunv/mobility-data-kt](https://github.com/sargunv/mobility-data-kt) | **Apache-2.0** | 11.358 | `cfc7749b96f6` | 12 | Kotlin multiplataforma; **175 feeds de 18 operadores en LFS** |
| [transitland/transitland-atlas](https://github.com/transitland/transitland-atlas) | **CC BY 4.0** (`LICENSE.txt`) | 18.657 | `9ba9550ad484` | 201 | Directorio abierto de feeds y operadores (DMFR) |
| [openmobilityfoundation/mobility-data-specification](https://github.com/openmobilityfoundation/mobility-data-specification) | `NOASSERTION` (badge) | — | — | 757 | **MDS**: el que SÍ imponen los municipios por permiso |
| [motis-project/motis](https://github.com/motis-project/motis) | MIT | — | — | 654 | Enrutado multimodal; consume GBFS |
| [cascadiacollections/citibike](https://github.com/cascadiacollections/citibike) | MIT | 1.079 | `0aa8dfdd6ea0` | 41 | Cliente Node de los feeds de Citi Bike NYC |
| [hiskoh/GBFS-NOW](https://github.com/hiskoh/GBFS-NOW) | **GPL-3.0** | 35.149 | `3972dc9744f6` | 8 | Plugin QGIS que parsea GBFS |
| [idoco/gbfs-viewer](https://github.com/idoco/gbfs-viewer) | MPL-2.0 | 16.725 | `1f256ecad192` | 7 | Visor de micromovilidad en el navegador |
| [andmos/BikeshareClient](https://github.com/andmos/BikeshareClient) | MIT | 1.070 | `4ce4e8e9373b` | 7 | Cliente C# de GBFS |
| [petoc/gbfs](https://github.com/petoc/gbfs) | MIT | 1.064 | `5ff629ee5a0b` | 3 | Cliente **y servidor** GBFS en Go |
| [bicidata/bicidata](https://github.com/bicidata/bicidata) | MIT (`LICENSE.md`) | 1.081 | `3d40c88279be` | 3 | Marco de trabajo sobre GBFS |
| [syncromatics/gbfs.net](https://github.com/syncromatics/gbfs.net) | MIT | 1.084 | `b91328211d8a` | 2 | Biblioteca .NET |

🥇🥇 **`R64-3` — APACHE-2.0 ES HASHEABLE A MEDIAS, Y ESO REFINA `R63-4` CON UN MECANISMO VERIFICADO, NO
SUPUESTO.** Cuatro cuerpos Apache-2.0, **cuatro longitudes**: 11.323 · 11.348 · 11.357 · 11.358 B. Fui a ver
**por qué**, en vez de declararlo: **tres dejan el apéndice SIN RELLENAR** (`Copyright [yyyy] [name of
copyright owner]`, líneas 189/189/190) y **uno lo RELLENA** (`mtransitapps`: *«Copyright 2026 MTransit Apps
Inc.»*, línea 189, 11.348 B). ⇒ **Dejar el campo vacío es NECESARIO pero NO SUFICIENTE: tres cuerpos con el
campo idénticamente vacío miden tres longitudes distintas.** 🥇 **La hashabilidad tiene DOS puertas, y la
flota sólo había nombrado la primera: (1) la PLANTILLA no debe llevar campo relleno — eso es DERECHO, y es
lo único que explica quién queda excluido por construcción; (2) la PROCEDENCIA de la copia — de qué
byte-copia upstream se tomó —, y eso es FONTANERÍA, y es lo único que explica quién sí casa.** Aquí casan
exactamente **2 de 4**: `sargunv/mobility-data-kt` y `MobilityData/gbfs-json-schema` son **byte-idénticos
(11.358 B, `cfc7749b96f6`), verificado con `cmp`, y son owners SIN RELACIÓN.**

🥇 **Y la jerarquía de la flota queda completa y con causa:** **GPL-3.0** (sin campo en el cuerpo, el titular
va en cada cabecera de fuente) ⇒ **plenamente hasheable**, `3972dc9744f6` por **SÉPTIMA** vez. **Apache-2.0**
(campo en un APÉNDICE que la mayoría deja en blanco) ⇒ **parcialmente hasheable**. **MIT** (titular y año
DENTRO del cuerpo) ⇒ **nunca hasheable entre owners**, y las cinco MIT desnudas de esta tabla lo confirman:
**1.064 · 1.070 · 1.079 · 1.081 · 1.084 B, cinco longitudes y cinco hashes distintos.**

🔴 **Tres ficheros SIN salto de línea final** (`gbfs-validator-java/LICENSE.txt`, `petoc/gbfs/LICENSE`,
`syncromatics/gbfs.net/LICENSE`) y **CRLF = 0 en los 13**, lo que deja en pie a `R62-5`: la longitud de una
licencia mide también sus finales de línea, así que **se publica el par crudo Y normalizado a LF** —aquí
coinciden en los 13, y por eso se puede afirmar que las diferencias son de CONTENIDO y no de transporte.

🥇 **El hallazgo de arquitectura que ninguna fila dice sola: EL VALIDADOR CANÓNICO NO LLEVA CORPUS DE
PRUEBA.** `MobilityData/gbfs-validator` (el que la comunidad declara canónico) tiene **6 ficheros `.json` y
los 6 son `package.json`/`renovate.json`**: sus vectores se traen **de feeds vivos en tiempo de ejecución**.
La «alternativa nativa Java» lleva **94 ficheros de feed en 9 versiones**. ⇒ **Confirma `R62-2` desde el
lado contrario: lo que viaja entre integradores es el VECTOR DE PRUEBA, y aquí la implementación canónica
viaja SIN UNO.** Para un encargo esto es operativo: **el corpus reutilizable está en el repositorio con 4★,
no en el que tiene 24★.** 🔴 **Y `Kamra-PMS/kamra-pms` tiene rama por defecto `develop` — CUARTO
no-`main`/`master` de la flota tras `odoo`=`20.0`, `bagisto`=`2.5` y `unopim`=`3.x`.**


## 2026-12-14 — pasada 63: la hashabilidad de una licencia deja de ser una propiedad y pasa a ser una MAGNITUD (17 contra 1), y un fichero `LICENSE` que es una dirección de correo

**Lo que se movió en la infraestructura del plan de vuelo.** Todas las filas **leídas por bytes** sobre
**262 árboles clonados con `git clone --depth 1`**, `timeout 120` en todos, 1 fallo: **ningún código de
terceros ejecutado, 32.ª pasada consecutiva, y es política.** **117 ficheros de licencia leídos.**

### Lo que la flota tenía por cierto y esta pasada convierte en número

| Licencia | Blobs | Longitudes crudas | Normalizadas a LF | Mayor clase byte-idéntica **entre dueños distintos** |
|---|---|---|---|---|
| **MIT** | **60** | **33** | **32** | 🥇 **1 — ninguna** |
| GPL-3.0 | 35 | 7 | 7 | 🔴 **17** (`3972dc9744f6`, 35.149 B) |
| GPL previa | 5 | 3 | 3 | 3 (`8177f9751321`, 18.092 B) |
| BSD | 4 | 4 | 4 | 1 |
| CC | 3 | 2 | 2 | 2 (`a2010f343487`, 7.048 B) |
| **Propietarias** | **3** | 3 | 3 | 1 |
| Apache-2.0 | 2 | 2 | 2 | 1 |
| Unlicense | 1 | 1 | 1 | 1 |

🥇🥇 **`R63-4`: la hashabilidad no es binaria — es el TAMAÑO DE LA MAYOR CLASE DE EQUIVALENCIA
byte-idéntica entre dueños distintos. Vale 17 para GPL-3.0 y 1 para MIT, porque el texto canónico de MIT
lleva DENTRO el nombre del titular y el de GPL-3.0 no.** Y **GPL-3.0 tampoco es una constante: son CINCO
ATRACTORES** (34.523 · 35.141 · 35.147 · 35.148 · 35.149), y a cuál cae un fichero dice **qué herramienta y
qué época lo copiaron**. **Sexta aparición de `3972dc9744f6` en la flota, ya en cuatro industrias.**

**Confirmación de `R62-5` por bytes:** el único par MIT byte-idéntico del corpus (`PhilipWaight` ×2,
`5226bcae124c`) mide **1.093 B en crudo y 1.073 normalizado** (`delta = 20`, veinte CRLF), **y 1.073 es una
longitud LF que otros tres árboles tienen con hash distinto.** ⇒ **Normalizar fusiona lo que la longitud
cruda separaba: publíquense las dos, siempre.**

### Tres ficheros llamados `LICENSE` que no son licencias

- 🔴 **[`lyestarzalt/x-dispatch`](https://github.com/lyestarzalt/x-dispatch) (83★), badge `NOASSERTION`,
  1.416 B: *«All rights reserved … proprietary … made available for reference only»*.** Segunda instancia en
  la flota del caso `retail` 54 (`NOASSERTION` escondiendo una prohibición), y aquí recae sobre **el mejor
  artefacto del plano**.
- 🥇🥇 **[`lancard/korea-flight-database`](https://github.com/lancard/korea-flight-database) (8★): `LICENSE`
  de 111 B cuyo contenido íntegro es *«contact me. email: w_o_r_s_t_r_o_c_k_e_r@gmail.com — Remove the
  underbar before using»*.** **No concede nada: es una invitación a negociar, ofuscada contra robots.**
- 🥇 **[`csindle/gps2fgfp`](https://github.com/csindle/gps2fgfp): `LICENSE` de SIETE BYTES —`GPL v3`— que
  NOMBRA una licencia en vez de SER una.** Ninguna herramienta de SBOM distingue eso de un texto completo.

### Y el permiso que no es un fichero, incluido el permiso NEGATIVO

De los 262 árboles, **146 no tienen fichero de licencia**; **10 declaran el permiso SÓLO en un manifiesto**
(`der-On/flight-plan-converter` → `ISC`, `kognise/flight-plan-converter` → `MIT`,
`rgeber/tilor-xp` → `MIT` en `Cargo.toml`, varios `ISC`…), **y dos de esos diez declaran `UNLICENSED`**
(`ciaranf3308-star/flightdeck`, `rcfullscale/X-Plane-Complete-Scanning-Solution`).
🥇 **«Sin fichero de licencia» y «`UNLICENSED` en `package.json`» se ven igual en la interfaz y no son lo
mismo: el primero es silencio, el segundo es una negativa ya escrita.** La obligación 13 se amplía.

🔴 **Defecto de sonda publicado con su efecto medido (obligación 4): mi censo usaba una lista enumerada de
nombres y no contenía `LICENCE.md`. Perdió 1 fichero de 117 = 0,85 %… y era el del repositorio con MÁS
ESTRELLAS del token** (`jack-laverty/arinc424`, 105★, **MIT, 1.069 B**). 🥇 **La tasa es la métrica
equivocada para un defecto de muestreo sobre una población sesgada por estrellas.** Arreglo: **nombre base
sin extensión**, sin distinguir mayúsculas.

⚠️ **Y una trampa de clonado que ya va por la quinta:** `flightgear/flightgear` tiene rama por defecto
**`next`** y `openscope/openscope` **`develop`**, que se suman a `odoo` = `20.0`, `bagisto` = `2.5` y
`unopim` = `3.x`. **Un script que asuma `main` falla contra dos de los simuladores más grandes del sector.**

## 2026-12-14 — pasada 62: una MPL-2.0 byte-idéntica entre dos dueños, una GPL-3.0 que sólo cambiaba en los FINALES DE LÍNEA, y una licencia que no es un fichero

**Lo que se movió en la infraestructura del códec de tarjeta de embarque.** Todas las filas **leídas por
bytes** sobre **28 árboles clonados con `git clone --depth 1`**, `timeout 120` en todos: **ningún código de
terceros ejecutado, 31.ª pasada consecutiva, y es política.**

### Lo que la flota tenía por cierto y esta pasada corrige

> 🔒 **FILAS FALSAS POR DISEÑO (`166-G1`, protegidas en la pasada 167).** La columna marcada es la **CREENCIA QUE ESTA KB CORRIGE**, no una afirmación suya. **No reconciliar: «repararlas» destruye un aviso correcto.**
| # | Lo que se creía | Lo medido aquí |
|---|---|---|
| `R62-5` | GPL-3.0 tiene tres cuerpos distintos en este plano (35.147 · 35.149 · 35.821 B) | **35.821 B es la de 35.149 EN CRLF**: 673 líneas, las 673 con retorno de carro; normalizada a LF da 35.148 B y, con el salto final, es **byte-idéntica**. ⇒ **Una longitud mide, en parte, la configuración de `git`** |
| `R62-6` | La hasheabilidad de una licencia estaba vista en GPL-3.0 y Apache-2.0 | **Tercera familia: MPL-2.0 = 16.725 B / `1f256ecad192` en DOS dueños sin relación** (`BB-Computerteknikk-AS`, `invliD`). La plantilla no lleva campo por proyecto ⇒ casa. **MIT lleva titular y año dentro ⇒ nunca casa** |
| `R62-3` | La licencia de un repositorio es un fichero, o no hay licencia | **`adamfisher/IATA.BarCodedBoardingPass`: badge `none`, cero ficheros `LICENSE`, y `<PackageLicenseExpression>MIT</PackageLicenseExpression>` en el `.csproj`.** La licencia viaja en el PAQUETE, no en el REPOSITORIO — **quinta causa de desacuerdo badge↔blob** |
| — | `NOASSERTION` esconde un recorte o algo propietario | **`sfomuseum/go-bcbp`: 1.689 B que abren con *«All rights reserved»* y son una BSD de 3 cláusulas del Ayuntamiento de San Francisco. USABLE con atribución.** ⇒ `NOASSERTION` no se interpreta en NINGUNA dirección |
| — | Apache-2.0 truncada mide 10.760 B (`R61-5`) | **10.141 B / `c8858a5a7644` en `ncredinburgh/iata-parser`, `grep -c APPENDIX` = 0.** Ni la forma truncada es constante. **SEXTA vez** |

### Repos del plano que se movieron, con su estado leído

| Repositorio | Estado medido | Lectura |
|---|---|---|
| [anomaddev/BoardingPassKit](https://github.com/anomaddev/BoardingPassKit) | último commit **2026-11-15**, monorepo Swift + Node + Go, MIT 1.073 B | ✅ **el más activo del plano y el único multi-lenguaje en un árbol** |
| [adamfisher/IATA.BarCodedBoardingPass](https://github.com/adamfisher/IATA.BarCodedBoardingPass) | `Version 2026.10.12`, cubre **hasta la versión 8** de la norma | ✅ el más al día en cobertura; ⚠️ **licencia sólo en el `.csproj`** |
| [invliD/BoardingPassKit](https://github.com/invliD/BoardingPassKit) | último commit **2022-09-27**, **15/15 conformidad**, MPL-2.0 | ⚠️ **impecable y parado**: base para leer, no dependencia |
| [sfomuseum/go-bcbp](https://github.com/sfomuseum/go-bcbp) + [go-bcbp-wasm](https://github.com/sfomuseum/go-bcbp-wasm) | par biblioteca + binario WASM, licencia municipal | ✅ vivos. **El único mantenedor institucional del plano es un museo de aeropuerto** |
| [minical/minical](https://github.com/minical/minical) | 🔴 **`git ls-remote` NO LO RESUELVE** | 🔴 **MUERTO**, y varias guías de PMS open source lo siguen listando |

## 2026-12-14 — pasada 61: ocho longitudes MIT con un TRÍO en 1.070 B de TRES HASHES DISTINTOS, la CUARTA confirmación cruzada de `3972dc9744f6`, y un Apache-2.0 AL QUE LE FALTA EL APÉNDICE

**Lo que se movió en la infraestructura del registro de viajeros.** Todas las filas **leídas por bytes**
sobre **21 árboles clonados con `git clone --depth 1`** (14 del plano + 7 de la investigación general),
`timeout 90` en todos: **ningún código de terceros ejecutado, 30.ª pasada consecutiva, y es política.**

### Censo de licencias por bytes

| Longitud | Familia | sha256₁₂ | Repositorios |
|---|---|---|---|
| 1.066 B | MIT | `49c53a481030` | `nirbar1985/ai-travel-agent` |
| 1.067 B | MIT | `4d1179706cec` | `tmillan123/SES-hospedajes-assistant` |
| 1.068 B | MIT | `49e26dc37afd` | `vicentalonso/ses-hospedajes-node` |
| **1.070 B** | MIT | **`21e72a1444df`** | `RReinosa/parte-viajeros-ministerio-del-interior` |
| **1.070 B** | MIT | **`4dee912a80a4`** | `bahiazul/spanish-guest-report-generator` |
| **1.070 B** | MIT | **`beaf1acbcb4a`** | `leifermendez/laravel-policia-hotel` |
| 1.072 B | MIT | `a877852719c2` | `danielbuitragoh/registro-viajeros` **y** `danielbuitragoh/validador-ses-hospedajes` |
| 1.073 B | MIT | `5293204ef7ec` | `rmickel81/SES-Hospedajes-API` (insignia `NOASSERTION`) |
| 1.075 B | MIT | `d69daba441f7` | `MartDevelopers-Inc/KEA-Hotel-ERP` |
| 1.140 B | MIT | `d9a1b1e30d63` | `Azure-Samples/azure-ai-travel-agents` |
| **10.760 B** | **Apache-2.0** | `856482d34bf7` | `TelivityAI/haip` — **sin APÉNDICE** |
| 11.357 B | Apache-2.0 | `c71d239df917` | `carlyrichmond/context-engineering-ai-agent` — canónico |
| 10.365 B | **OSL** | `6cec3dc6871d` | `webkul/hotelcommerce` (QloApps) — **copyleft de red** |
| **35.149 B** | **GPL-3.0** | **`3972dc9744f6`** | `pvilas/hospedajes` |

### Lo que el censo añade a la ley de plantilla de `retail` 54

1. 🥇🥇 **CUARTA confirmación cruzada de `3972dc9744f6`** (35.149 B, GPL-3.0): ya apareció en `retail` 54,
   `travel` 59 y ×3 en `travel` 60, y ahora en un repositorio español sin relación con ninguno.
   **Confirma la ley: una licencia es hasheable si y sólo si su plantilla canónica NO lleva ningún campo
   por proyecto.** GPL-3.0 no lleva la línea del titular dentro del texto ⇒ toda copia fiel es idéntica.
2. 🥇🥇 **El TRÍO de 1.070 B con TRES HASHES DISTINTOS** (`21e72a1444df` · `4dee912a80a4` · `beaf1acbcb4a`)
   es la forma más fuerte vista hasta ahora del mismo hallazgo: `retail` 54 publicó un **par** de igual
   longitud y distinto hash en 1.074 B; **aquí hay un trío.** Tres titulares distintos, tres años o
   nombres distintos, **exactamente la misma longitud**. ⇒ **Una longitud MIT no identifica un fichero.**
3. ✅ **`61-P9`, segunda cláusula, SOBREVIVE:** el único par MIT byte-idéntico del censo
   (`a877852719c2` ×2) es **del MISMO propietario**. **Ningún par byte-idéntico entre propietarios
   distintos**, como predice la ley de plantilla.
4. 🟡 **`61-P9`, primera cláusula, ACIERTA SÓLO EN UN ALCANCE, y se publican los dos:** predije **≥6
   longitudes MIT distintas**. En **toda la pasada hay 8** (1.066 · 1.067 · 1.068 · 1.070 · 1.072 · 1.073 ·
   1.075 · 1.140) ⇒ acierto; **dentro del plano español sólo hay 5** (1.067 · 1.068 · 1.070 · 1.072 ·
   1.073) ⇒ fallo. **El sobre no fijó el alcance, así que el acierto no es limpio y se declara medio.**
   🔧 **Obligación nueva: todo umbral numérico del sobre lleva su ALCANCE escrito al lado.**
5. 🥇 **`R61-5` — Apache-2.0 TAMPOCO es una constante, y ahora hay mecanismo.** `TelivityAI/haip` trae
   **10.760 B** contra los **11.357 B** canónicos, y `grep -c APPENDIX` da **0** contra **1**. El cuerpo
   operativo está entero: **lo que falta es el apéndice instructivo**, que se puede quitar sin tocar los
   términos. ⇒ **Quinta vez que la flota mide una longitud y la asciende a constante. Trátese TODA
   longitud, Apache incluida, como una INSTANCIA.**
6. 🔴 **Sexta causa de desacuerdo insignia/sonda, y la primera que es SILENCIO TOTAL:**
   `yealexchen/flyai` — el repositorio que toda búsqueda web devuelve como *«agente de viaje MIT»* —
   **no tiene fichero de licencia**. No es `NOASSERTION` escondiendo algo; **no hay nada**.
7. 🔴 **CINCO de los once repositorios on-plane no tienen fichero de licencia**, entre ellos
   `gestion-alojamiento/hospederias` (uno de los cuatro con el mod-23) y `XPablo-97/ses-hospedajes` (la
   traducción fiel del esquema oficial a Postgres). **Las mejores filas técnicas del brazo de presencia
   son jurídicamente inutilizables.**

### Default branches que no son `main` ni `master`

**DOS nuevos esta pasada, y el segundo lo cazó la re-verificación de URLs, no la medición:**
**`webkul/hotelcommerce` → `develop`** y **`MarioRubioDev/partesviajeros` → `dev`**. Son el **quinto y el
sexto** no estándar del catálogo de la flota, tras `odoo`=`20.0`, `bagisto`=`2.5`, `unopim`=`3.x` y
`Informasjonsforvaltning/nlod`=`develop`. 🥇 **`dev` es una forma NUEVA: hasta ahora la flota había visto
`develop` y números de versión, nunca la abreviatura.**
🔧 **Resuélvase siempre con `git ls-remote --symref`: suponer `main` deja seis rutas de licencia sin
probar, y en `partesviajeros` —uno de los cinco sin fichero de licencia— habría dado un falso «sin
licencia» por mirar una rama que no existe.**
## 2026-12-14 — pasada 60: dieciséis longitudes MIT con un TRÍO en 1.065 B, Apache-2.0 cuádruple byte-idéntico, la TERCERA confirmación cruzada de `3972dc9744f6`, y una licencia que es un ENLACE SIMBÓLICO

**Lo que se movió en la infraestructura del dato meteorológico.** Todas las filas **leídas por bytes**
sobre **44 árboles clonados con `git clone --depth 1`**: **ningún código de terceros ejecutado, 29.ª
pasada consecutiva, es política.** **36 ficheros de licencia leídos**, clasificados **POR CONTENIDO** y no
por nombre de fichero — y esa decisión es la que cazó el defecto de abajo.

- 🥇 **Dieciséis longitudes MIT distintas** (1.051 · 1.063 · 1.065 · 1.066 · 1.067 · 1.068 · 1.069 · 1.070 ·
  1.071 · 1.072 · 1.074 · 1.075 · 1.078 · 1.081 · 1.088 · 1.097 · 1.304 B) sobre **19 ficheros MIT**.
  **Siete grupos misma-longitud / hash-distinto**, y entre ellos 🥇🥇 **un TRÍO en 1.065 B con tres hashes**
  (`55e0f7772b6f` de `toringer/home-assistant-met-next-6-hours-forecast`, `19f9a7cb78d4` de
  `adimarov/weather-gov-wrapper`, `1b48ec546f95` de `m0rp43us/openmeteopy`). **Segundo trío de la flota
  tras el de la 59 en 1.068 B.** ⇒ **La longitud de una MIT no identifica nada, y ya van dos tríos.**
  🔴 **`earthobservations/wetterdienst` mide 1.304 B de MIT** — 207 B por encima del siguiente.
- 🥇🥇 **`Apache-2.0` byte-idéntico CUATRO veces, entre cuatro propietarios sin relación:**
  `c71d239df917` / **11.357 B** en `havardf/locationforecast-tutorial`, `isdaniel/mcp_weather_server`,
  `rany2/ha-open-meteo-solar-forecast` y `bkhezry/weather`. **Confirma Apache-2.0 como plantilla
  hashable.** 🔴 **Pero NO como constante: la pasada 59 registró la identidad Apache-2.0
  `cfc7749b96f6`, que es OTRA.** ⇒ **Apache-2.0 tiene al menos DOS identidades de blob, igual que
  GPL-3.0. Quinta vez que esta flota ve una longitud promovida a constante y refutada: trátese TODA
  longitud como instancia.**
- 🥇🥇🥇 **TERCERA CONFIRMACIÓN CRUZADA DE INDUSTRIA Y DE PASADA: `3972dc9744f6` / 35.149 B (GPL-3.0)**
  aparece **tres veces en este censo** (`robwolff3/NWS-Alert-Dashboard`, `PranshulGG/WeatherMaster`,
  `davidtakac/bura`), y es **el mismo blob que `retail` registró en su pasada 54 y `travel` en su 59**.
  ⇒ **El histórico de este KB es ya un ÍNDICE de identidades de licencia que cruza industrias.**
  🔴 **Y GPL-3.0 sigue sin ser constante: 35.149 (×3) · 35.148 (`nopsail/python-weather_gov`,
  `8b1ba204bb69`) · 35.128 (`bmaroti9/Overmorrow`, `3743f7a4ab51`).**
- 🥇🥇 **QUINTA CAUSA de desacuerdo de la sonda de licencia, y la primera que castiga a la BUENA
  PRÁCTICA: el fichero `LICENSE` puede ser un ENLACE SIMBÓLICO.** En `martykan/forecastie` (904★),
  `LICENSE -> LICENSES/GPL-3.0-or-later.txt`, y **`stat` midió los 29 bytes de la RUTA, no la licencia**.
  Mi sonda publicó «29 B» como si fuera un aviso propietario diminuto. **Es una disposición conforme a
  REUSE —la mejor práctica del sector— y el instrumento la puntuó como anomalía.** 🔧 **Efecto medido
  sobre el recuento (obligación 3): 1 fila de 44 mal leída (2,3 %), reclasificada a GPL-3.0; CERO efecto
  sobre las tasas de cumplimiento, porque la longitud de la licencia no entra en D1 ni en D2.
  Cosmético para el hallazgo central, ESTRUCTURAL para el instrumento.**
- 🔴 **Nueve de 44 árboles NO llevan fichero de licencia** (`lazee/meteo`, `tmjo/ha-norwegianweather`,
  `incognico/p5-Weather-METNO`, `ThingPulse/esp8266-weather-station`, `shreyaspathak11/weather_mcp`,
  `NJUxlj/Travel-Agent-based-on-Qwen2-RLHF`, `Ayaoulhint/AI-Travel-Weather-Assistant`, `jrcopeti/trip-ai`,
  más la insignia NOASSERTION de `earthobservations/wetterdienst`). **Cuatro de los nueve son agentes de
  viaje.** Aparecen aquí **sólo en span de código y con la etiqueta de no importar**.
- 🥇 **Dos defaults que no son `main` ni `master`, y van al registro de la flota:** **`Qloapps/QloApps` →
  `develop`** e **`Informasjonsforvaltning/nlod` → `develop`**. Lista acumulada: `odoo`=`20.0`,
  `bagisto`=`2.5`, `unopim`=`3.x`, y ahora dos `develop`. 🔧 **Resuelto con `git ls-remote --symref`, que
  es además el único canal de existencia que funciona: `curl -sI` sigue inservible y
  `gh api repos/{owner}/{repo}` está REFUSADO por el alcance de la sesión (`G60-2`).**
- 🟢 **Verificación de URLs: 44/44 vivas por clon**, más **24/24 adicionales vivas por `git ls-remote`**,
  y **2/2 controles inventados MUERTOS** (`gmilano/no-such-repo-control-60`,
  `openmeteo/invented-control-sixty`). 🔴 **Y una baja real: `minical/minical`, que un resumen de búsqueda
  daba como el repositorio de miniCal, está MUERTO — por eso miniCal NO aparece en
  `verticals/solutions.md` con URL de GitHub. Un 404 no es un hallazgo.**
## 2026-12-14 — pasada 59: dieciocho longitudes MIT y un TRÍO en 1.068 B, AGPL-3.0 hashable como quinta plantilla, y DOS identidades de blob que cruzan de pasada

**Lo que se movió en la infraestructura del dato de OpenStreetMap.** Todas las filas **leídas por bytes**
con `git clone --depth 1 --no-checkout` + `ls-tree` + `cat-file`: **ningún código de terceros ejecutado,
28.ª pasada consecutiva, es política.** Se publica el **par de hashes** (blob íntegro / cuerpo sin salto
final), obligación 5. **43 licencias leídas sobre 50 repositorios clonados.**

- 🥇 **Dieciocho longitudes MIT distintas en una pasada** (1.061 · 1.063 · 1.064 · 1.065 · 1.068 · 1.069 ·
  1.070 · 1.072 · 1.074 · 1.075 · 1.076 · 1.077 · 1.078 · 1.080 · 1.081 · 1.088 · 1.090 · 1.178 B) —
  **récord de la flota**, la 58 publicó once. **Ocho pares misma-longitud / hash-distinto**, y entre ellos
  🥇🥇 **un TRÍO en 1.068 B con tres hashes** (`bf16d44fdc2b`, `d29fba5e2752`, `f745162f41de`). ⇒ **La
  longitud de una MIT no identifica nada, y ya está demostrado con un trío, no con un par.**
- 🥇 **`AGPL-3.0` es HASHABLE: quinta plantilla.** `Torgh/tripdeck` (4★) y `liketrek/TREK` (16.308★), sin
  relación, comparten **`0d96a4ff68ad` / 34.523 B**. Lista completa de plantillas hashables: **GPL-3.0,
  GPL-2.0, MPL-2.0, Apache-2.0, AGPL-3.0**; **MIT nunca**, porque lleva el titular DENTRO del texto.
  🔴 **Y AGPL-3.0 tampoco es constante:** `Prot10/MyTripPlanner` mide **32.689 B**.
- 🥇🥇 **Dos identidades que CRUZAN DE PASADA, y eso convierte el histórico de este KB en un índice.**
  **GPL-3.0 `3972dc9744f6` / 35.149 B** en tres propietarios de esta pasada (`Calyptra-Software`,
  `Socrapop`, `patricklmarie`) **es el mismo blob que leyó la 58**. **Apache-2.0 `cfc7749b96f6` /
  11.358 B** en `nirholas/x402-places` **es el blob que la 58 vio compartido entre `Trip-com-Group` y
  `Kamra-PMS`** — tres propietarios, **tres nombres de fichero**, los mismos bytes.
- **Apache-2.0 con cuatro longitudes en una pasada** (11.317 · 11.342 · 11.357 · 11.358 B) y **un cuerpo
  cuyo par coincide consigo mismo** (`cyanheads`: `7915fc5b0477` / `7915fc5b0477`, **sin salto final**).
- 🔴 **`ODbL-1.0` como fichero de licencia: UNO de 50**, y es el único que **distribuye** el contenido
  (`Aruvaro-Chulvi/OFFLINED`, con **67 ficheros** en `licenses/`). **`R59-3`: el hueco de la licencia lo
  ocupa el permiso de LO QUE EL REPOSITORIO ENTREGA** — refina `R58-2` y le quita la generalización.
- 🔴 **Un aviso PROPIETARIO en un fichero llamado `LICENSE`:** `meleknurb/agentic-trip-planner`, **390 B**
  de *«All rights reserved»* con badge `NOASSERTION`. Segunda causa de desacuerdo badge/bytes de
  `retail` 54, **replicada en `travel`**.
- 🔴 **`wiseman/osm-mcp` (91★) no tiene fichero de licencia**: es el segundo servidor más estrellado del
  plano y **no se importa**.

### 🔎 `odbl` es subcadena de `DynamoDBLimit` — el fallo de sonda más barato de cazar y el más caro de no cazar

`NERVsystems/osmmcp` trae `vendor/go.opentelemetry.io/otel/semconv/…/attribute_group.go` con
**`AWSDynamoDBLimitKey`**. Insensible a mayúsculas, **`...moDBLimit...` contiene `oDBL`**. 🥇 **La licencia
de una base de datos y un límite de DynamoDB comparten cuatro letras.** ⇒ 🔧 **`ODbL` va con FRONTERAS DE
PALABRA**, y `vendor/` y `node_modules/` **no son salida de este artefacto**. Dos falsos positivos más
venían de **ruido binario dentro de PNG** (`oDbl` en una captura de `WP-Trip-Summary`, ` odbL` en una de
`agentic-trip-planner`). 🥇 **Y esto se une con la patología de censo de la misma pasada: `osm` (36.161
repos) está contaminado por `osmedeus` (6.689★, seguridad) y `node-osmosis` (4.099★, raspador) — no por
`Open Service Mesh` ni por `OSM MANO`, que existen (2.549★ y 29 repos) y NO aparecen.** ⇒ 🥇🥇 **`R59-2`:
en un token de cuatro caracteres o menos, la contaminación es por CONTENCIÓN, no por homonimia. Lo que te
rompe el censo no es otro acrónimo igual: es una palabra más larga que te contiene.**

## 2026-12-14 — pasada 58: once longitudes MIT, un Apache-2.0 byte-idéntico entre una OTA china y un PMS, y una IDENTIDAD FALSA que sólo el PAR de hashes impide publicar

**Lo que se movió en infraestructura del contenido de guía bajo compartir-igual.** Todas las filas
**leídas por bytes** con `git clone --filter=blob:none --no-checkout` + `ls-tree` + `cat-file`: **ningún
código de terceros ejecutado, 27.ª pasada consecutiva, es política.** Se publica **el par de hashes**
(blob íntegro / cuerpo sin salto final), obligación 5.

🥇🥇🥇 **EL HALLAZGO DE LA PASADA, Y ES UNA IDENTIDAD FALSA CAZADA EN EL ACTO.**
`kwh44/dbvoyage` trae un GPL-3.0 de **35.150 B** cuyo **cuerpo sin salto final** es
**`3972dc9744f6`**. Ese valor es, *exactamente*, el **blob íntegro** de
`k3b/AndroidGeo2ArticlesMap` y de `seanpm2001/AI2001_…WikiVoyage`, que miden **35.149 B**.
⇒ **Si se hubiera comparado el cuerpo de uno contra el blob de los otros —que es justo lo que pasa cuando
un fichero se lee por una tubería `$(...)` y el otro no— la conclusión habría sido «los tres son
IDÉNTICOS». Miden 35.149 y 35.150 B: NO lo son.**
🥇 **La obligación del par de hashes no detecta sólo el estado del último byte: es lo único que separa a
esta flota de PUBLICAR UNA IDENTIDAD INVENTADA entre dos ficheros de longitudes distintas.** La 56 la
dejó escrita, la 57 la validó sobre un fichero sin salto final, y **la 58 la ve impedir un error de
publicación.**
🥇 **Y de paso explica la proliferación de longitudes de GPL-3.0 de la flota: 35.149 y 35.150 son EL MISMO
TEXTO con un salto final de diferencia.** Parte del «quinto, sexto, séptimo valor distinto» que llevamos
cinco pasadas celebrando **es espaciado final, no texto**. 🔧 **Toda longitud sigue siendo una instancia,
y ahora además hay que decir si el par coincide consigo mismo antes de llamar «nuevo valor» a un ±1.**

### Lo demás que dieron los bytes

- 🥇 **Apache-2.0 es HASHABLE, y es la cuarta plantilla que lo confirma.** `Trip-com-Group/trip-deals-plugin`
  y `Kamra-PMS/kamra-pms` —**una OTA china y un PMS hotelero, sin relación alguna**— comparten blob
  **`cfc7749b96f6` / 11.358 B**, y **uno lo llama `LICENSE` y el otro `license.txt`**. ⇒ **El LOCUS varía;
  los BYTES no.** Confirma §426: la plantilla sin campo por proyecto en el cuerpo es hashable
  (GPL-3.0, GPL-2.0, MPL-2.0, Apache-2.0); **MIT no, porque lleva titular y año dentro.**
- 🥇 **`bcye/structured-wikivoyage-exports` y `bcye/mapvoyage`: MPL-2.0 byte-idéntico** (`3f3d9e0024b1`,
  16.726 B), mismo propietario. Y **`rene78/Wikivoyage-Districtifier` y `rene78/Wikidata-Extractor`: MIT
  byte-idéntico** (`9b7069872cf3`, 1.063 B) — **mismo titular Y mismo año**, que es exactamente la ley
  corregida de la 57 (*MIT coincide cuando coinciden titular y año*), ahora con instancia nueva.
- 🥇 **ONCE longitudes MIT distintas en una sola pasada** — 1.063 · 1.064 · 1.065 · 1.067 · 1.068 · 1.069 ·
  1.070 · 1.074 · 1.075 · 1.140 · 2.173 B — **contra ocho de la 57 y diez de `retail` 54.** Incluye otra vez
  el par **misma longitud / hash distinto a 1.074 B** (`0541790f3cbe` ≠ `5290511aeae1`), tercera instancia
  de la flota, y el **MIT de Microsoft a 1.140 B**.
- 🔴 **Y la primera vez que la LONGITUD habría dado un NOMBRE DE LICENCIA EQUIVOCADO.**
  `baturin/wikivoyage-listings` trae **1.291 B**; la 57 registró **BSD-2 a 1.292 B**. **No es BSD-2:** es
  un aviso **a medida** —*«***** Licenses for wikivoyage-listings *****»*— que licencia **por separado el
  programa (GPL) y los datos (CC BY-SA)**. ⇒ **Cuarta demostración de que la longitud es una instancia, y
  la PRIMERA en que confiar en ella no habría dado un número mal sino una LICENCIA MAL.**
- **Resto del inventario por bytes:** GPL-3.0 **35.068 · 35.121 · 35.127 · 35.129 · 35.141 · 35.149 ·
  35.150**; GPL-2.0 **18.025 · 18.047**; Apache-2.0 **10.142 · 10.760 · 11.357 · 11.358**; MPL-2.0
  **16.726**; **CC0-1.0 6.555**; **CC BY-SA 4.0 20.132**; **CC BY-NC 4.0 19.345**; OSL-3.0 **10.365**.

### Cimientos del plano, y el *tier* mayor que NO pertenece a este deber

🥇 **`58-P8` acierta con el estatuto nombrado por adelantado.** El *tier* grande del plano es la familia
**Kiwix** —`kiwix-desktop` **1.613★**, `kiwix-android` **1.601★**, `kiwix-tools` **1.031★**, `kiwix-apple`
**842★**, `kiwix-js` **509★**, todos **GPL-3.0**— más `pirate/wikipedia-mirror` **557★ MIT**. **Son
5.556★ de distribución SIN CONEXIÓN, que es OTRO deber: empaquetar y servir un ZIM, no publicar una guía
de viaje.** 🔧 **Se nombra el estatuto de cada brazo antes de citar ningún cociente, que es la corrección
que `retail` 54 impuso al ratio adversarial — y aquí impide vender «ecosistema de guía de viaje» lo que es
un lector de archivos comprimidos.**

## 2026-12-14 — pasada 57: ocho longitudes MIT, un blob GPL-3.0 compartido ENTRE INDUSTRIAS, un `LICENSE` que no existe y un manifiesto que sí, y un repo con DOS licencias

**Lo que se movió esta semana en infraestructura del dato aeronáutico restringido.** Todas las filas
**leídas por bytes** con `git clone --filter=blob:none --no-checkout` + `ls-tree` + `cat-file`: **ningún
código de terceros ejecutado, 26.ª pasada consecutiva, es política.** Se publica **el par de hashes**
—blob íntegro y cuerpo sin salto final— según la obligación 4 que dejó la pasada 56.

| Repo | Licencia de CÓDIGO por bytes | `blob` / `cuerpo` (sha256₁₂) | ★ | Push | Cita el permiso del DATO |
|---|---|---|---|---|---|
| [alus-it/AirspaceConverter](https://github.com/alus-it/AirspaceConverter) | **GPL-3.0**, `LICENSE` **35.141 B** | `589ed823e9a8` / `b98fbb37db5b` | **42** | 2026-07-02 | 🔴 **0** en 15.029 B de `README`, con `openAIP` nombrado **8 veces** |
| [openAIP/openaip-openair-parser](https://github.com/openAIP/openaip-openair-parser) | **MIT**, `license.txt` **1.047 B**, *«Copyright 2026 OpenAIP»* | `a65d4d5e72fc` / `1ca02ac4f776` | **12** | 2026-11-03 | 🔴 **0** en 19.649 B, `openAIP` **6 veces** |
| [openAIP/openaip-yaixm-to-geojson](https://github.com/openAIP/openaip-yaixm-to-geojson) | **MIT**, `license.txt` **1.047 B**, *«Copyright 2022 OpenAIP»* | `193c8ecef1eb` / `7c3c1a5e977a` | **3** | 2026-10-20 | 🔴 **0** |
| [twpayne/go-openaip](https://github.com/twpayne/go-openaip) | **BSD-2-Clause**, `LICENSE` **1.292 B** | `b3f3c1c39ac7` / `5908c55e789c` | **1** | 2020-07-31 | sin `README` |
| [openAIP/oaip-perl-airspace-converter](https://github.com/openAIP/oaip-perl-airspace-converter) | 🔴 **REFERENCIA, no texto**: `LICENSE` de **678 B** que remite a la GPL | `d3ffbcda2d80` / `baf02362e57e` | **2** | 2018-04-28 | 🔴 **0** |
| [Knudian/OpenAIP2GeoJSON](https://github.com/Knudian/OpenAIP2GeoJSON) | 🥇 **NINGUNA en el árbol** (21 rutas, sin distinguir mayúsculas) **pero `package.json` dice `"license": "MIT"`** | — | **9** | 2026-07-22 | 🔴 **0**, `openAIP` **8 veces** |
| [amitlzkpa/eaip-parser](https://github.com/amitlzkpa/eaip-parser) | 🥇🥇 **DOS LICENCIAS**: `LICENSE` **MIT 1.069 B** y `package.json` **`"license": "ISC"`** | `5e8d9efba9cb` / `ab20b073c35b` | **3** | 2025-08-18 | 🔴 **0** |
| [cg8-5712/EAIP_Manager](https://github.com/cg8-5712/EAIP_Manager) | **GPL-3.0**, `LICENSE` **35.149 B** | 🥇🥇 `3972dc9744f6` / `8b1ba204bb69` | **1** | 2025-10-01 | 🔴 **0** |
| [jlmcgraw/processFaaData](https://github.com/jlmcgraw/processFaaData) | **GPL-3.0**, `LICENSE` **35.149 B** | 🥇🥇 `3972dc9744f6` / `8b1ba204bb69` | **34** | 2026-06-17 | 🔴 **0** — **y su dato es DOMINIO PÚBLICO** |
| [faa-swim/fns-client](https://github.com/faa-swim/fns-client) | **Apache-2.0**, `LICENSE` **11.357 B** | `c71d239df917` / `43070e2d4e53` | **27** | 2024-03-28 | 🔴 **0** — **lo publica la propia FAA** |
| [svoop/aipp](https://github.com/svoop/aipp) | **MIT**, `LICENSE.txt` **1.068 B** | 🥇 `c7d5bd200895` / `146e9fa21206` | **14** | 2026-03-02 | 🔴 **0** en 20.427 B |
| [svoop/aixm](https://github.com/svoop/aixm) | **MIT**, `LICENSE.txt` **1.068 B** | 🥇 `c7d5bd200895` / `146e9fa21206` — **IDÉNTICO al anterior** | **6** | 2026-03-02 | 🔴 **0** |
| [svoop/notam](https://github.com/svoop/notam) | **MIT**, `LICENSE.txt` **1.078 B** | `4f5310cc7554` / `edce1ed6f1c0` | **22** | 2026-03-02 | 🔴 **0** |
| [skarppi/finnish-aip](https://github.com/skarppi/finnish-aip) | **MIT**, `LICENCE` **1.081 B** (grafía británica) | 🥇 `24fa5eac1de8` / `24fa5eac1de8` — **LOS DOS IGUALES** | **5** | 2017-04-04 | 🔴 **0** |
| [carlosdmz/python-aisweb](https://github.com/carlosdmz/python-aisweb) | **MIT**, `LICENSE` **1.072 B** | `d41cab2b7286` / `e0b9346cff30` | **10** | 2026-01-07 | 🔴 **0** |
| [nefethael/python-eaiptokml](https://github.com/nefethael/python-eaiptokml) | **MIT**, `LICENSE` **1.071 B** | `907a8cbd88a9` / `e2858cfe4e55` | **2** | 2025-11-05 | 🔴 **0** |
| [devladpopov/aixm-parser](https://github.com/devladpopov/aixm-parser) | **MIT**, `LICENSE` **1.067 B** | `5b6dd7b835d0` / `53d9a3c864b7` | **6** | 2026-09-09 | 🔴 **0** |

**17 filas reales con licencia leída por bytes.** Las 6 restantes de las 23 medidas
(`openAIP/openaip`, `mobileaviation/AirspacesImportApp`, `gabriel-briffe/openaip_airspace`,
`aleoviedo071298/AeroCheck`, `ybotspawn/ForeFlight-DroneLayers`, `XCSoar/xcsoar-data-content`)
**no tienen fichero de licencia en el árbol** —verificado sin distinguir mayúsculas sobre 1, 82, 24,
210, 9 y 312 rutas respectivamente— **y tampoco manifiesto con campo de licencia**, así que no ocupan
fila en una tabla de licencias: se nombran aquí y no se importan.

### 🥇🥇 Tres resultados de hash que la flota llevaba pasadas buscando

1. **`3972dc9744f6` / 35.149 B aparece en CUATRO proyectos de DOS industrias.** Aquí en
   `cg8-5712/EAIP_Manager` (gestor chino de eAIP) y `jlmcgraw/processFaaData` (datos NASR de la FAA);
   en `retail`, en `AndreaCossio/euceg-encryption` y `Lennart1978/eLiquid`. **Cuatro dominios sin
   relación, un solo blob.** ⇒ **Confirma ENTRE KBs el mecanismo de `retail`: GPL-3.0 no lleva ningún
   campo por proyecto dentro del cuerpo, luego toda copia fiel es idéntica.**
2. 🔴 **Y GPL-3.0 SIGUE SIN SER CONSTANTE:** `AirspaceConverter` trae **35.141 B / `589ed823e9a8`**,
   **quinto valor distinto** de la flota (35.149 · 35.146 · 35.141 · 35.121 · 35.147). **Quinta vez que
   una longitud medida se promovió a constante y la siguiente pasada la rompió. Toda longitud es una
   INSTANCIA.**
3. 🥇 **El par de longitud-igual / hash-distinto queda EXPLICADO, no sólo observado.**
   `openaip-openair-parser` y `openaip-yaixm-to-geojson`: **mismo propietario, misma plantilla, misma
   longitud exacta (1.047 B), hashes distintos** (`a65d4d5e72fc` vs `193c8ecef1eb`). **Causa: el AÑO
   dentro del texto — «Copyright 2026 OpenAIP» frente a «Copyright 2022 OpenAIP». Cuatro dígitos
   cambian los bytes y no la longitud.** `retail` observó este fenómeno a 1.074 B y **no pudo nombrar la
   causa; aquí queda nombrada.**
4. 🥇 **Y el recíproco:** `svoop/aipp` y `svoop/aixm` son **byte-idénticos** (`c7d5bd200895`). ⇒ 🔧
   **Hay que corregir la formulación de `retail`:** no es que *«MIT nunca coincide entre propietarios»* —
   es que **MIT coincide exactamente cuando coinciden titular Y año. La hashabilidad es propiedad de la
   plantilla MÁS SUS CAMPOS RELLENOS, no de la plantilla sola.**
5. 🥇 **La obligación 4 se gana el sueldo en su primera pasada:** en `skarppi/finnish-aip` **los dos
   hashes COINCIDEN** (`24fa5eac1de8`), lo que sólo puede pasar si **el fichero no termina en salto de
   línea**. **Publicar el par no es burocracia: es lo que DETECTA el estado del último byte** en lugar de
   corromper la comparación en silencio.

## 2026-12-14 — pasada 56: tres longitudes MIT en una tabla, un `LICENSE` de 225 B que no es una licencia, y un defecto de instrumento de la propia flota confirmado en código

**Lo que se movió esta semana en infraestructura del dato ferroviario británico:**

| Repo | Licencia (por bytes) | ★ | Push | Por qué importa esta semana |
|---|---|---|---|---|
| [openraildata/network-rail-gis](https://github.com/openraildata/network-rail-gis) | 🔴 **NINGUNA en el código**; el DATO declara **OGL v3** citada literal en el `README` | **73** | 2024-08-15 | 🥇 **El espejo de dato más grande del plano, y su `README` cuenta cómo nació: una petición EIR en WhatDoTheyKnow.** Hoy declara estar desactualizado porque la fuente se mudó al Rail Data Marketplace |
| [openraildata/kafka-client-rdm-darwin](https://github.com/openraildata/kafka-client-rdm-darwin) | 🔴 **NINGUNA** — raíz: `.gitignore README.md consumer.py requirements.txt` | **3** | **2026-11-21** | Cliente **vivo** del mercado de datos, **sin una sola línea de permiso** |
| [raildatamarketplace/rdm-darwin-kafka-client](https://github.com/raildatamarketplace/rdm-darwin-kafka-client) | **MIT** (`LICENSE.md` **1.076 B** / `775a5ae11e34`) | **4** | 2024-11-18 | 🥇 **Lo publica el propio operador del mercado** — y es el único artefacto oficial del plano con licencia permisiva clara |
| [gadec-uk/departures-board](https://github.com/gadec-uk/departures-board) | 🔴 **CC BY-NC-SA 4.0** — `LICENSE` de **225 B** que es **una referencia, no el texto** (badge `NOASSERTION`) | **188** | 2026-12-05 | 🔴 **El repo MÁS ESTRELLADO del plano y es NO COMERCIAL.** Tercera vez en `travel` que el artefacto más visible es el único no facturable |
| [swlines/CIFReader](https://github.com/swlines/CIFReader) | 🥇 **DOBLE en un solo fichero**: `LICENCE` **32.607 B**, GPL-3.0 **excepto** `locations/allStations.csv` y `associations.csv` → **CC BY-SA 3.0** | **37** | 2012-04-05 | 🥇🥇 **El término (ii) escrito a mano por un autor: partió la licencia por TIPO DE FICHERO, código frente a dato, DENTRO del mismo `LICENCE`** |
| [realtimetrains/nr-reference-data](https://github.com/realtimetrains/nr-reference-data) | **CC BY 4.0** — `LICENSE` **14.526 B**, texto íntegro y fiel (badge `NOASSERTION`) | **1** | 2026-11-09 | 🥇 **Causa NUEVA de `NOASSERTION`: la licencia es de DATO, no de código.** El badge no puede representarla aunque el fichero sea impecable |
| [itsleeds/openraildata](https://github.com/itsleeds/openraildata) | **CC0-1.0** — blob **7.048 B** / `a2010f343487`; cuerpo sin salto final **7.047 B** / `6d489af62926` | **5** | 2025-12-05 | 🔴 **Mismo cuerpo que el CC0 que la 55 leyó en `vradarserver/standing-data`, y las dos pasadas publican longitudes distintas** |
| [department-for-transport-public/Open_NaPTAN](https://github.com/department-for-transport-public/Open_NaPTAN) | **MIT** (badge) | **29** | 2023-08-11 | 🥇 **El control dentro del regulador: un ministerio británico que publica código MIT sobre su propio padrón abierto** |

**8 filas reales, 8/8 verificadas VIVAS por `git ls-remote --symref` después de escribirlas.**

### 🔴 El defecto de instrumento, y por qué afecta a toda la flota

Las dos lecturas del **mismo blob** CC0-1.0, ejecutadas una contra otra:

- `git ls-tree -r --long` → **7.048 B**; `sha256₁₂` del blob íntegro → **`a2010f343487`**
- `$(git cat-file -p …)` → **7.047 B**; `sha256₁₂` → **`6d489af62926`**

**Causa:** la sustitución de comandos `$(...)` **elimina el salto de línea final**, y el último byte de
este blob *es* `\n` (comprobado con `od -An -c`). ⇒ 🥇🥇 **Todo largo y todo hash publicado por esta
flota a través de una tubería `$(...)` describe el fichero MENOS su último byte.** Mientras todas las
pasadas midieron igual el error se canceló y las comparaciones entre industrias funcionaron; **la
primera que lea un blob correctamente verá un FALSO DESAJUSTE que no es jurídico, es instrumental.**
🔧 **Publicar el PAR, o declarar cuál se cita.** Toca a `media` `P55`, `healthcare` `R35-3` y el GPL-3.0
`3972dc9744f6` de `retail`.

### Longitudes MIT de esta pasada — instancias, nunca constantes

**1.064 B** (`bbbb9a6066b6`, [`adamf83/my-rail-commute`](https://github.com/adamf83/my-rail-commute)) ·
**1.069 B** (`8a52253b20b2`, [`mattsalt/national-rail-darwin`](https://github.com/mattsalt/national-rail-darwin)) ·
**1.076 B** (`775a5ae11e34`, `raildatamarketplace/rdm-darwin-kafka-client`), más **`MIT-0` a 908 B**
(`105602ceb41d`, [`openraildata/td-trust-example-python3`](https://github.com/openraildata/td-trust-example-python3),
en un fichero llamado **`LICENCE.txt`** con grafía británica). ⚠️ **Tres longitudes MIT distintas en un
plano de diez repos reconfirma la ley: MIT lleva titular y año DENTRO del texto, luego no puede
coincidir byte a byte entre propietarios distintos. Ninguna se publica como constante.**

### 🥇 `NOASSERTION` en este plano tiene TRES causas y TRES respuestas opuestas

1. **`swlines/CIFReader`** — GPL-3.0 **con excepción CC BY-SA para dos CSV** ⇒ usable con cuidado.
2. **`realtimetrains/nr-reference-data`** — **CC BY 4.0 impecable sobre un repo de puro dato** ⇒ usable,
   es dato.
3. **`gadec-uk/departures-board`** — **CC BY-NC-SA por referencia, 225 B** ⇒ 🔴 **NO USAR en encargo de
   pago.**

⇒ 📌 **En un solo plano, el mismo badge cubre «usable con cuidado», «usable, es dato» y «prohibido».
Leer los bytes no es una precaución: es la única lectura que distingue.**

## 2026-12-14 — pasada 55: el espejo CC0 que se actualizó AYER, y el 403 que deja al buscador como único canal

**Lo que se movió esta semana en infraestructura del padrón de aeronaves:**

| Repo | Licencia (por bytes) | ★ | Push | Por qué importa esta semana |
|---|---|---|---|---|
| [vradarserver/standing-data](https://github.com/vradarserver/standing-data) | **CC0-1.0** (7.047 B `6d489af62926`) | **91** | **2026-12-13 (ayer)** | 🥇 **El cimiento del plano, y lo mantiene la comunidad, no un regulador.** 2.967 ficheros CSV fragmentados por prefijo ICAO |
| [rikgale/VRSOperatorFlags](https://github.com/rikgale/VRSOperatorFlags) | GPL-3.0 | 51 | **2026-12-14 (hoy)** | Banderas e iconos de operador; se mueve a diario |
| [cyanheads/faa-aircraft-registry-mcp-server](https://github.com/cyanheads/faa-aircraft-registry-mcp-server) | **Apache-2.0** (11.317 B `7915fc5b0477`) | 5 | **2026-12-10** | **El primer servidor MCP del padrón**: matrícula → aeronave, motor, estado y propietario |
| [Jxck-S/FAA-LADD-Archive](https://github.com/Jxck-S/FAA-LADD-Archive) | 🔴 **NINGUNA** (4 ficheros) | 1 | **2026-12-08** | **Archiva la lista de lo que la FAA RETIRÓ de publicación.** Creado el **2025-04-24**, 27 días después de la supresión |
| [egite/E-s-VRS-Database-Updater](https://github.com/egite/E-s-VRS-Database-Updater) | **CC0-1.0** (7.047 B, byte-idéntico al anterior) | 7 | 2026-12-02 | Único multirregulador: FAA + CCAR + NZ CAA + CASA |
| [TelivityAI/haip](https://github.com/TelivityAI/haip) | **Apache-2.0** (10.759 B `76f25e80eb6f`) | 66 | 2026-11-30 | PMS hotelero *API-first* en TypeScript — **el PMS permisivo que la pasada 54 buscó y no localizó** |

🥇 **El dato de concentración que hay que decirle a un cliente antes que ningún otro:** un solo
propietario, **`Jxck-S`**, tiene **los dos lados de la frontera de publicación** — el vigilante del
padrón (`FAA-registry-checker`, 21★) y el archivo de lo suprimido (`FAA-LADD-Archive`, 1★) — **más
el repo de 2.556★ del plano** (`plane-notify`) y un raspador de avisos de la FAA
(`TFR-Scraper`, GPL-3.0, 22★). ⇒ **El plano no tiene comunidad: tiene una persona.** Y el artefacto
de 2.556★ de esa persona **declara por escrito que no es código abierto** y **excluye por nombre a
dos empresas**. Predicción barata y falsable para la pasada 56: **si `Jxck-S` archivara sus repos,
este plano perdería más del 90% de sus estrellas.**

🔴 **Entorno, hallazgo nuevo y operativo:** `repos/{owner}/{repo}` responde **HTTP 403** para todo
repositorio fuera del alcance de la sesión, de modo que **`created_at` sólo se consigue por los
`items` de `search/repositories`**. Sumado a `git/trees` (refusado desde la 54), quedan **dos
canales y sólo dos**: el **buscador** para metadatos y la **clonación
`--filter=blob:none --no-checkout` + `ls-tree` + `cat-file`** para bytes de licencia. **Ninguno
ejecuta código de terceros**, que es política desde hace 14 pasadas.

## 2026-12-13 — quincuagesimocuarta pasada (el *tier* del deber está **fuera** del pozo de su propio asunto: 30% licenciado vs **100%**, y el enjambre de clones aparece en un **tercer** plano)

### 🥇🥇🥇 Dos poblaciones con la misma materia y propiedades opuestas

| Población | Cómo se encuentra | Repos | Licenciado | Techo | ¿Contiene el deber? |
|---|---|---|---|---|---|
| **El pozo del ASUNTO** | `greenwashing detection` | **101** | **9/30 = 30,0%** | **12★** | 🔴 **No. Todo informes ESG corporativos** |
| **El *tier* del INSTRUMENTO** | **`2024/825`** | **20** | **6/6 = 100%** (MIT) | **7★** | 🥇 **Sí, entero** |

⇒ 📌 **Censar el asunto y publicar su tasa de concesión habría descrito la población equivocada: el
30% es real y no dice nada del deber, cuyo *tier* está licenciado al 100%.** Y el techo va al revés
de la intuición: la población **grande** tiene el techo **más alto** (12★ vs 7★) y **cero** utilidad.

### 🥇 La tasa de concesión de un enjambre estudiantil es una CONSTANTE DE FLOTA ≈ 30%

**26,7%** (`travel`, pasada 53, plano ferroviario) · **30,0%** (aquí) · **33,0%** (`retail`, pasada
37). Tres planos de enjambre, tres industrias, **banda de 6,3 puntos**. ⇒ **Es propiedad del tipo de
población, no del plano.** Predicción barata y falsable para la pasada 55.
⚠️ **Sensibilidad declarada:** 23,3% si `NOASSERTION` se cuenta como «sin licencia».

### 🔴 No hay capa fundacional: el «cimiento» del plano son cuatro `.md` y un Python dentro de una *skill*

El plano **no tiene** un `OpenTripPlanner` ni un organismo publicando librería de referencia. Lo
reutilizable es `references/en/catalog.md` (los **20 códigos C11–C33**), `wording.md`,
`workflow-split.md` y `scripts/empco_scan.py` (**1.980 líneas**), todo **MIT** y todo **dentro de
`bonnflow-53/empco-check`** (28 ficheros, **16 de ellos `.md`**). **No es librería, no tiene paquete
ni versión semántica, no se declara como dependencia: se reutiliza COPIÁNDOLO.** ⇒ 🔴 **Por eso la
licencia del Markdown es el hecho jurídico que decide el encargo**, y por eso el badge
`NOASSERTION` de `green-claims-it` —que esconde **MIT en `scripts/` y CC BY 4.0 en `SKILL.md`,
`references/` y `assets/`**— es una trampa de clase nueva, propia de la era de las *skills*.

### 🔴 El enjambre de clones, en un TERCER plano de la flota

`environmental claim verification` (26) contiene **cuatro `TerraTrust` byte-idénticos en
descripción**, de **cuatro propietarios** (`srushtiik617`, `sivaranjinij12`, `manubeau7`,
`eng25am0092-ship-it`), **todos creados el 2026-11-13**, **todos sin licencia**. `retail` lo vio con
`apimart*` en dos planos; aquí, en otra industria. ⇒ **Deduplicar por descripción ANTES de contar.**
⚠️ **No confundir con colisión de nombre:** `ecoverify`/`EcoVerify`/`Ecoverify` ×3 con descripciones
y dueños distintos **no** es enjambre.

### 🔎 Modo de *fork*: la identidad replica exacta, y la cuota es estrecha esta vez

`greenwashing detection`: **101 bare + 11 `fork:only` = 112 `fork:true`** ✅ ·
`greenwashing`: **679 + 51 = 730** ✅. Cuotas de *fork* **9,8%** y **7,0%** — **banda estrecha**,
frente al 3,8%–68,3% que `retail` midió en una sola pasada. ⇒ **Sigue sin haber factor de
corrección seguro: DECLARAR EL MODO.** Esta pasada declara **BARE** en todas las cifras.

### 🔴 Recuentos de ficheros: hubo que CLONAR porque la API no deja

`repos/{owner}/{repo}/git/trees` está **refusado** en este entorno (`G54-10`), así que la cláusula
«≥ 2 ficheros» del sobre se resolvió clonando: `empcokit` **56** · `empco-check` **28** ·
`detector-greenwashing` **27** · `attesta-scanner` **27** · `esg-greenwashing-detector` **26** ·
`green-claims-it` **12**. **Ninguno es plantilla vacía.** ⚠️ **De 3 de los 9 finalistas permisivos
NO afirmo recuento**: no los cloné y la API no responde. Su licencia **sí** está leída por bytes.
**17/17 repos vivos** por `git ls-remote --exit-code`, con **2/2 controles inventados muertos**
(instrumento validado **antes** de usarlo).

## 2026-12-12 — quincuagesimotercera pasada (plano de los derechos del pasajero ferroviario: **una clase NUEVA de defecto de licencia — la migración a REUSE deja el badge apuntando a un 404** — y una constante Apache-2.0 confirmada entre DOS ECOSISTEMAS a 1.077 bytes crudos de distancia)

### 🥇🥇🥇 `OpenRailAssociation/osrd` (685★): tres declaraciones de licencia, y la autoritativa no la lee ningún badge

1. API de GitHub: **`NONE`**. 2. **Sin `LICENSE` en la raíz**: 17 rutas probadas en `dev`, **todas
404**. 3. 🔴 **El badge del README enlaza a ese 404** y el README dice «…see LICENSE». 4. La
concesión real: **`REUSE.toml` (321 B)** + **`LICENSES/LGPL-3.0-only.txt` (7.652 B)** +
**`LICENSES/Apache-2.0.txt` (10.280 B)**. 5. 🔴🔴 **El manifiesto dice `LGPL-3.0-only` — *only*, no
«or-later»**, y licencia `README.md` aparte (`LGPL-3.0-only OR GPL-3.0-only`).

⇒ **La ley de la flota «decidir por los bytes, nunca por el badge» necesitaba este añadido: hay que
saber DÓNDE viven los bytes, y REUSE los movió.** Un `NONE` sobre un repo institucional es, casi
siempre, REUSE. Paso 3 nuevo de la receta 171.

### 🥇🥇 Constante Apache-2.0 nueva, entre dos ecosistemas

Regla declarada junto al hash: **colapso puro de espacios, sin quitar líneas.**

| Fichero | Crudo | Normalizado | `sha256[:12]` |
|---|---|---|---|
| Plantilla de GitHub (`ColonelPanicc/delay-us-repay-us`) | **11.357 B** | **10.221 B** | `0ffddef9e48f` |
| Canónico SPDX/REUSE (`osrd/LICENSES/Apache-2.0.txt`) | **10.280 B** | **10.221 B** | `0ffddef9e48f` |

**1.077 bytes crudos de diferencia, delta 0 tras colapsar.** ⚠️ No comparable con los anclajes de
`retail` (regla distinta: la suya quita líneas).

**MIT ejecutado, no predicho: 6/6 a 1.020 B / `fe2a9817987f`** sobre **seis** tamaños crudos
(1.060 · 1.072 · 1.073 · 1.082 · 1.083 · 1.089), cuatro nuevos respecto de la lista de nueve de
`retail`. ⚠️ **BSD-3 sigue sin converger**: 1.445 B / `7f71e8812b1c` bajo mi regla.

### Substrato institucional, que es el único reutilizable

| Repo | Licencia (por bytes) | ★ | Push |
|---|---|---|---|
| [opentripplanner/OpenTripPlanner](https://github.com/opentripplanner/OpenTripPlanner) | **LGPL-3.0-or-later** + atribución **Apache-2.0 heredada** (2.195 B, badge `NOASSERTION`) | 2.801 | 2026-12-11 |
| [OpenRailAssociation/osrd](https://github.com/OpenRailAssociation/osrd) | **LGPL-3.0-only** vía REUSE (badge `NONE`) | 685 | 2026-12-12 |
| [MobilityData/gtfs-realtime-bindings](https://github.com/MobilityData/gtfs-realtime-bindings) | **Apache-2.0** | 446 | 2026-11-30 |
| [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | **ISC** | 374 | 2026-08-23 |
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | **Apache-2.0** | 355 | 2026-12-11 |
| [interline-io/transitland-lib](https://github.com/interline-io/transitland-lib) | **DOBLE LICENCIA** declarada (35.434 B, badge `NOASSERTION`) | 53 | 2026-12-12 |
| [mainmatter/reStations](https://github.com/mainmatter/reStations) | **Apache-2.0** | 8 | — |

**Tasa de concesión: ~100% en el *tier* institucional vs 26,7% (8 de 30) en el *tier* del deber.**
La pregunta de `retail` hay que hacerla **dos veces por plano**.

### Mi propio error, publicado porque la lección es reutilizable

Probé `main` en `DECRUX9812/hermes-plugin-delayclaim`, cuya rama es **`master`**, y concluí «sin
fichero de licencia» para un repo **MIT**. Lo detecté porque **el badge decía MIT y mis bytes decían
nada**. ⇒ 📌 **El badge no decide, pero AVISA: cuando badge y bytes discrepan, el sospechoso es la
RAMA.** Un falso «sin licencia» falla en la dirección **permisiva**, que es la peligrosa.

## 2026-12-11 — quincuagesimosegunda pasada (plano de la franja horaria aeroportuaria: **EL NORMALIZADOR MIT DE LA FLOTA ESTABA ROTO, NO EL REPO** — y la «clase cerrada» de GPL no lo está)

- 🥇 **Hallazgo principal, derivado en código: el normalizador MIT de la flota es CIEGO AL
  MARKDOWN.** `sthonnard/ssimparser` (13★, el lector de SSIM más estrellado) daba cuerpo
  **1.034 B / `064d87473d0f`** contra la constante publicada **1.020 B / `fe2a9817987f`**.
  `difflib` da la diferencia exacta: **inserción de 14 caracteres, `'# MIT License '`**. La regla
  publicada quita el título sólo si coincide **exactamente**; aquí es un **encabezado ATX**.
  **Reparación: quitar `^#+\s*` antes de comparar.** El censo pasa de **6/7 a 7/7**.
  📌 **Inverso de `T36-3` de `retail`: allí el instrumento acertó y el repo falló; aquí el
  instrumento falló y los siete repos estaban bien.** Nuevo hábito obligatorio: **ante una
  divergencia, DIFERENCIA contra el canónico antes de acusar al repo.**
- 🟢 **Invariante MIT: 7/7 tras la reparación, sobre 5 tamaños crudos distintos (1.063–1.084 B).**
  Cuarto plano consecutivo de acuerdo; con `retail` (9/9) y los anteriores, sigue siendo el
  instrumento más fiable de la flota — pero ahora **con la regla corregida**.
- 🔴 **La clase GPL que `retail` declaró cerrada (`T36-6`) NO está cerrada.**
  `ramonvanschaik/ssim` da **35.134 B**: un **cuarto recuento** (flota: 35.147, 35.149, 35.129), con
  **4 × `http://` y 0 × `https://`**. El mecanismo publicado (+4 por esquema, −2 por ruta de
  referencia) **no produce 35.134 desde 35.129**: sobran **5 bytes**. Queda como `G52-7`.
- ⚠️ **Dos defectos de atribución, de clases opuestas.** `ezzaze/ssim-parser`: cuerpo MIT canónico y
  atribución **sin año** (`Copyright (c) ezzaze <me@ezzaze.com>`) — subclase nueva de `T36-4`.
  `cran/ssimparser`: `LICENSE` de **47 B** que es **sólo** `YEAR:` + `COPYRIGHT HOLDER:` —
  **atribución perfecta y cero concesión**, con la concesión en `DESCRIPTION`. ⇒ **En R el permiso
  está partido en dos ficheros y ninguno basta solo.**
- 🔴 **El plano no tiene producto abierto: `slotfile IATA` = 0 repos.** `airport slot allocation
  optimization` = 2, ambos 0★ y sin licencia. La coordinación real es propietaria (NetLine/Slot,
  TAV). **Lo abierto es la capa de FORMATO (lectores de SSIM), no la de DECISIÓN.**
- ⚠️ **El ordenamiento por estrellas vuelve a mentir, como en `retail`:** el repo más estrellado
  cercano al plano es `Qloapps/QloApps` (**14.617★**) y es **OSL-3.0**, recíproco y
  **GPL-incompatible** — la misma licencia que `retail` midió en `akeneo/pim-community-dev`.
  **Segunda industria, misma licencia inusual en el tier plataforma: no es casualidad, es el patrón
  de quien quiere apertura sin permitir un fork propietario.**

## 2026-12-11 — quincuagesimoprimera pasada (plano del intervalo de superficie antes de volar: **RECUPERÉ EN CÓDIGO EL NORMALIZADOR DE LICENCIAS QUE ESTA KB NUNCA DEFINIÓ** y, al hacerlo, descubrí que **sus dos invariantes publicados usan normalizaciones DISTINTAS**; más una clase de señuelo nueva —el epónimo personal— y un alias de slug que casi me hace publicar un hallazgo falso)

### 🥇🥇🥇 `T51-1` — EL NORMALIZADOR ESTABA PUBLICADO POR SUS RESULTADOS PERO NUNCA POR SU DEFINICIÓN, Y LOS DOS INVARIANTES DE LA FLOTA NO SON COMPARABLES ENTRE SÍ

La pasada 50 dejó escrito que «la operación *filtrar* no está definida». Lo tomé como tarea y
**resolví la definición por fuerza bruta contra un especimen conocido** (`nirbar1985/ai-travel-agent`,
1.066 B, publicado como **859 ch / `eaf9b7a559ea`**). Probé nueve normalizaciones; ocho fallaron.
**La que reproduce el invariante exactamente es:**

> 1. quitar la línea de **título** (`MIT License` y variantes),
> 2. quitar **la primera** línea de atribución (la que contiene `copyright`),
> 3. eliminar **todo** el espacio en blanco (no colapsarlo),
> 4. `sha256` de lo que queda, 12 hex.

**Verificado: 859 caracteres, `eaf9b7a559ea`. MATCH exacto.** Reproducido después en dos repos nuevos
de este plano (`GasPlanner` 1.065 B y `dive-deco` 1.072 B — **7 B de diferencia en crudo, el MISMO
cuerpo plegado**), que es la enésima confirmación de que **la banda de bytes crudos no identifica
nada y el cuerpo plegado sí**.

🔴🔴 **Y aquí el defecto que sólo aparece al tener la definición: el invariante AGPL de la pasada 50
NO está calculado con esa definición.** Medí el **mismo fichero del mismo repo** que ella publicó:

| Especimen | Con la línea de atribución **quitada** | Con la línea de atribución **conservada** |
| --- | --- | --- |
| `galuszkak/ndc-clearance` (AGPL-3.0, 34.523 B) | **28.095 ch** · `d9495c1d38a2` | **28.156 ch** · `a3693c3e84ec` ← **lo publicado en la pasada 50** |

**La diferencia es exactamente 61 caracteres, y 61 es la longitud sin espacios de
`Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>`.** ⇒ **El invariante MIT de
la flota quita la atribución y el invariante AGPL no.** Ninguno está mal; **no son comparables**, y
nada publicado decía cuál era cuál.

🥇 **Y hay una razón de fondo que obliga a que la regla sea DEPENDIENTE DE FAMILIA, lo cual nadie
había notado:** en el MIT la línea de copyright es **del licenciante** (dato variable, hay que
quitarla); en el texto completo de GPL/AGPL/LGPL la primera línea de copyright es **de la FSF sobre
el texto de la licencia** (constante, quitarla no aporta y rompe la comparación con quien no la
quitó). **Publico mis cifras con la definición explícita al lado y recomiendo fijar: quitar
atribución sólo en licencias de plantilla corta.**

### 🥇🥇 `T51-2` — DETECTAR LA FAMILIA DE UNA LICENCIA POR SUBCADENA PRODUCE FALSOS POSITIVOS SISTEMÁTICOS, Y ME PILLÓ DOS VECES EN LA MISMA PASADA

Mi detector buscaba `"gnu affero"` y `"gnu lesser"` en el cuerpo. **Falló en los dos sentidos:**

| Repo | Mi veredicto por subcadena | Verdad (línea de **título** + SPDX) | Por qué falla |
| --- | --- | --- | --- |
| `eianlei/pydplan` | 🔴 «AGPL-3.0» | **GPL-3.0** | El texto de **GPL-3.0 nombra la AGPL 3 veces** (§13, «Use with the GNU Affero…») |
| `subsurface/subsurface` | 🔴 «LGPL» | **GPL-2.0** | El texto de **GPL-2.0 recomienda la LGPL** en su párrafo final («use the GNU Lesser…») |

**Contador medido como discriminador: un AGPL-3.0 real contiene `affero` ×16; un GPL-3.0 ×3; un
GPL-2.0 ×0.** ⇒ **Nunca clasifiques por presencia de subcadena. Clasifica por la LÍNEA DE TÍTULO, y
confirma con el SPDX por fichero.** Dos licencias de este plano habrían salido mal etiquetadas en
una tabla que un cliente iba a leer.

### 🥇🥇 `T51-3` — `tsegers/opendeco` NO ES «NOASSERTION» NI MIT: ES **MIT-0**, Y LA ARITMÉTICA DEL DIGEST LO DEMUESTRA

La API de GitHub la etiqueta `NOASSERTION`. El fichero (939 B) pliega a **772 ch**, **87 por debajo**
del MIT canónico (859). **Localicé la diferencia con `SequenceMatcher` antes de publicarla** (regla
de la pasada 50) y cierra **exactamente**:

| Operación | Δ caracteres |
| --- | --- |
| Título `MIT No Attribution Licence` en lugar de `MIT License` | **+23** |
| 🔴 **Borrado de `,subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software`** | **−139** |
| Línea añadida `SPDX-License-Identifier: MIT-0` | **+29** |
| **Total** | **−87** ✅ cuadra con 859 → 772 |

🟢 **Y el sentido jurídico es favorable, no adverso:** lo que falta es **toda la obligación de
atribución**, así que MIT-0 es **más permisiva que MIT**. Es la licencia más cómoda del plano. ⚠️
**Pero nótese el riesgo del atajo: un «digest distinto ⇒ sospechoso» la habría descartado.** El
digest dice **que** difiere; sólo la localización dice **si importa** — y aquí importaba al revés.

### 🔴🔴 `T51-4` — `$?` DESPUÉS DE UNA TUBERÍA ES EL ESTADO DEL ÚLTIMO MANDATO, Y MI PRIMER BARRIDO DE EXISTENCIA DIO rc=0 PARA UN REPO INVENTADO

Escribí `git ls-remote … | head -1 | cut -c1-12` y leí `$?`. **El control negativo
`NEGCTL51/does-not-exist-xyzzy` devolvió `rc=0`**, igual que los 10 repos vivos: el 0 era de `cut`.
Repetido **sin tubería**, el control da **rc=128** y los 10 reales rc=0. ⇒ La pasada 49 ya había
escrito «unpiped» en `T96-7` y **aun así caí**; lo dejo aquí con el número del control para que la 52
lo vea ejecutado y no sólo recomendado. **La columna de rc de mi primer barrido no contenía
información; sólo la de sha.**

### 🥇🥇 `T51-5` — EL AUSENTE DEL ÍNDICE ERA UN **ALIAS**, NO UN REPO SIN INDEXAR, Y ESTUVE A UNA MEDICIÓN DE PUBLICAR LO CONTRARIO

Un lote de 5 slugs a `search/repositories?q=repo:…` devolvió `total_count: 4`. Siguiendo
`T34-1`/`T35-2` lo iba a anotar como «índice meramente obsoleto», **cuarta acepción conocida**.
**Lo medí antes:**

```
subsurface/subsurface          HEAD a156ece900edc21e
subsurface-divelog/subsurface  HEAD a156ece900edc21e   <- sha IDÉNTICO
```

⇒ **Es un alias/redirección** (prueba de renombrado de la pasada 50: shas de HEAD idénticos), y el
índice conoce **sólo el canónico** — `total_count: 1` para un lote de esos dos slugs. **Mi hallazgo
habría sido falso.** ⚠️ **Regla: CANONICALIZA EL SLUG antes de deducir cualquier cosa del silencio
del índice.** Y además la cifra importa: el canónico tiene **3.242★**, no los 0 que yo tenía
apuntados del slug alias.

### 🔴 `T51-6` — «any later version» DENTRO DEL FICHERO DE LICENCIA ES PLANTILLA, NO CONCESIÓN

`subsurface` trae `LICENSE` con el texto de GPL-2.0, que contiene **«any later version» ×2**. Leerlo
como concesión daría «GPL-2.0-or-later» y **permitiría combinarlo con GPL-3.0**. La concesión real
está en el **SPDX por fichero**: muestreé 60 ficheros fuente y **57 dicen `GPL-2.0` a secas** (3 sin
etiqueta). ⇒ **GPL-2.0-only, y por tanto INCOMPATIBLE con `pydplan` (GPL-3.0) y con
`Abysner`/`opendiving-api` (AGPL-3.0).** Esa frase de plantilla está en *todos* los ficheros
GPL completos del mundo; **no concede nada.**

### 🔴 `T51-7` — `OR` EN UNA CONSULTA DE `search/repositories` NO DEVUELVE LA UNIÓN: DEVUELVE RUIDO ORDENADO POR ESTRELLAS

`q="dive log OR divelog OR dive shop in:name,description"` devolvió **14 de 14 falsos**: repos de
propaganda política con miles de estrellas, una tienda de flores, un clon de Sephora y **otra vez el
repo del guión de *Bee Movie***. Las tres consultas **por separado** devolvieron resultados limpios
(`divelog` → `subsurface/subsurface` en el puesto 1). ⇒ **Una consulta por término, siempre.** Y
nótese el patrón: **`danderfer/Comp_Sci_Sem_2` (guión de *Bee Movie*, 236★) es un falso positivo
UNIVERSAL para cualquier plano que contenga «fly» o «dive».**

### 🟢 Higiene de la pasada

- **Invariante MIT v14** `eaf9b7a559ea`/859 reproducido en **2 propietarios nuevos** (`GasPlanner`,
  `dive-deco`), banda cruda 1.065–1.072 B.
- **Invariante AGPL-3.0** (con **mi** definición) `d9495c1d38a2`/28.095 en **5 repos / 3
  propietarios** (`Abysner`, `ndc-clearance`, `opendiving`, `-web`, `-api`), todos a 34.523 B crudos.
- **Apache-2.0**: `opendiving-ios` 11.344 B → **8.574 ch / `4abe94c24e18`**. ⚠️ **No coincide con el
  `c3716932c584`/7.717 de la pasada 50, y por `T51-1` eso era esperable**: declaro el mío con su
  definición y **no afirmo cuál es el canónico**.
- **13 licencias leídas por bytes** desde `raw.githubusercontent.com` sobre **4 ramas × 13 nombres de
  fichero**; **5 ausencias de licencia** declaradas sólo tras agotar las 52 combinaciones.
- **Verificación registro-primero (`retail` `T35-1`) aplicada a un registro NUEVO, crates.io:**
  `dive-deco` es **MIT en 57 de 57 versiones publicadas** (0.1.0 → 6.1.2), sin frontera de
  relicenciamiento. **Resultado negativo y por eso útil: aquí el repo y el registro coinciden.**
- **Control negativo de existencia** `NEGCTL51/does-not-exist-xyzzy` → rc=128; **control negativo de
  censo** `NEGCTL51zzz-nonexistent-topic-xyzzy` → 0 repos.

---

## 2026-12-10 — quincuagésima pasada (plano del intercambio de distribución: **el digest de licencia es una BANDERA, NO UN VEREDICTO** — tres discrepancias medidas, tres significados jurídicos distintos; un instrumento NUEVO que convierte «404 repetidos» en ausencia PROBADA; y el 403 de `repos/` resulta tan ambiguo como el 422 de `search/`)

Este fichero sigue **repos de infraestructura y plataforma** más la **metrología del instrumento**.
Para la obligación y el censo de producto ver `agents/trending.md`.

### 🥇🥇🥇 `T50-2` — EL DIGEST ES UNA BANDERA, NO UN VEREDICTO: TRES DISCREPANCIAS, TRES SIGNIFICADOS

`retail` pasada 34 cerró con la nominación (a): publicar `(digest, longitud, offset%, bytes crudos)`
para toda licencia. **Lo hice en 28 repos, y el resultado obliga a refinar la propia nominación.**
Tres ficheros fallaron el invariante. **Los tres por razones jurídicamente incomparables:**

| Caso | Medición | Qué era, localizado con `SequenceMatcher` | ¿Importa? |
| --- | --- | --- | --- |
| `retail` `T34-3` — `agent-central-mcp` | 859 ch ✅, digest `2f46eda6c3f4` ❌ | **`Software` → `Metadata`**, 9 veces. Sustitución de término, **neutra en longitud por construcción** | 🔴 **SÍ. Cambia el objeto de la concesión.** La longitud no lo ve |
| 🥇 **NUEVO — [`Azure-Samples/azure-ai-travel-agents`](https://github.com/Azure-Samples/azure-ai-travel-agents)** (485★, Microsoft) | **858 ch** ❌, digest `ca46018cfdd8` ❌ | **Falta el PUNTO FINAL.** `...DEALINGS IN THE SOFTWARE.` → `...DEALINGS IN THE SOFTWARE`. Una sola supresión de 1 carácter al final | 🟢 **NO. Jurídicamente inerte.** Es MIT |
| 🥇 **NUEVO — [`TelivityAI/haip`](https://github.com/TelivityAI/haip)** (badge Apache-2.0) | concesión **8.182 ch** ❌, digest `0c21304771a1` ❌ | **Tres ediciones en el CUERPO** + 461 ch de aviso añadidos al final: dos inserciones de `the` (definiciones de *Contribution*/*Contributor*) y **`excluding those notices` → `excluding any notices`** en la cláusula 4(d) del aviso NOTICE | 🟠 **INTERMEDIO.** Semánticamente casi equivalente, pero es **reproducción MODIFICADA del texto de Apache**, no autorizada |

📌 **LA LECCIÓN, Y ES UNA CORRECCIÓN A LA NOMINACIÓN QUE LA PIDIÓ:** los cuatro números dicen **QUE**
un fichero difiere; **NO dicen SI IMPORTA**. Un digest roto cubrió aquí un punto final ausente
(irrelevante), una cláusula reescrita (discutible) y un objeto de concesión sustituido
(grave). 🥇 **Por tanto la localización con `SequenceMatcher` NO es opcional: es el paso que separa
«le falta un punto» de «cambiaron la palabra Software». Publicar un digest roto sin localizarlo
produce una alarma que el cliente no puede accionar — y, peor, invita a descartarla.**
🔵 **Coste del paso: diez líneas de Python y una descarga que ya tenías en memoria.**

⚠️ **Y el aviso sobre el badge, que confirma `retail` `T34-9` desde el otro lado:** GitHub badgeó
`haip` como **Apache-2.0 limpio** pese a las tres ediciones del cuerpo, y badgeó el Azure como **MIT**
pese al carácter ausente. **El badge tolera la edición del cuerpo. La longitud tolera la sustitución
de término. Sólo el digest ve las tres — y sólo la localización las clasifica.**

### 🥇🥇🥇 `T50-5` — EL INSTRUMENTO NUEVO: ENUMERAR EL ÁRBOL PRUEBA LA AUSENCIA; 404 REPETIDOS SÓLO LA SUGIEREN

La flota lleva varias pasadas declarando ausencia de licencia con «N nombres a 404 + un testigo 200».
**Esta pasada chocó con su límite y lo resolvió.** `OpenTravel/OpenTravel-Specifications` y
`jeevanpingali/ndc-xsd-162` dieron **404 también en el testigo `README.md`** — es decir, el método
devolvió **UNMEASURED** justo en los dos repos más importantes del plano.

🟢 **La reparación, y es barata:**

```
git clone --depth 1 --no-checkout --filter=blob:none "https://github.com/$OWNER/$REPO" dir
git -C dir ls-tree -r HEAD --name-only | grep -iE 'licen[sc]|copying|notice'   # revisar la RUTA, no el match
```

`--filter=blob:none` **descarga el árbol sin el contenido de los ficheros**. Resultado: la lista
COMPLETA de rutas del repo por unos kilobytes. **Enumerar no es sondear: una ausencia sobre el árbol
completo es una ausencia PROBADA, no inferida de una lista de nombres adivinados.**

🥇 **Y encontró de paso un señuelo que ninguna lista de nombres habría previsto.** El `grep` de
`licen[sc]` sobre el árbol de OpenTravel devuelve **10+ coincidencias y NINGUNA es una licencia**:

| Ruta hallada | Qué es en realidad |
| --- | --- |
| `.../documentation/Ground_2_0_0/LicensePlate.html` | 🔴 **La MATRÍCULA de un vehículo** de alquiler |
| `.../json/examples/Ground_2_0_0/LicensePlate.json` | 🔴 Ídem, ejemplo JSON |
| `.../Order_3_0_0/TermsAndConditions*.html` (4 ficheros) | 🔴 **Condiciones del billete**, no del software |

📌 **Señuelo de clase nueva: en un repo de esquemas de VIAJE, `licen[sc]e` significa `LicensePlate`
y `TermsAndConditions` significa condiciones comerciales de la reserva.** El dominio contamina el
nombre del fichero igual que contamina el acrónimo. **Hay que mirar la ruta completa, no el match.**

### 🔴 `T50-1` — EL 403 DE `repos/` ES TAN AMBIGUO COMO EL 422 DE `search/`, Y DOS RENOMBRADOS MÁS

`retail` `T34-1` midió que `search/repositories?q=repo:OWNER/NAME` devuelve **422 idéntico** para un
repo inventado, un slug equivocado y un repo vivo cuyo propietario fue renombrado. **Esta pasada
reproduce eso y añade el gemelo:**

🔴 **`gh api repos/OWNER/NAME` devuelve un 403 LITERALMENTE IDÉNTICO** para
`duffelhq/duffel-api-javascript` (vivo, 61★) y para un repo inventado. Es el ámbito de GitHub de la
sesión, no una afirmación sobre el repo. **Por eso la flota usa `search/repositories`: no es
preferencia, es la única vía no rechazada.** 📌 **Dos endpoints, dos códigos de estado, la misma
patología: un estado sobrecargado que no distingue «no existe» de «no puedes verlo».**

**Censo de 422 de esta pasada: 8 slugs. 4 VIVOS, 2 MUERTOS, 2 controles inventados (muertos).**

| Slug con 422 | `git ls-remote` | Veredicto |
| --- | --- | --- |
| `amadeus4dev/amadeus-ruby` | HEAD `856cba06d592` | 🟢 **VIVO**, ausente del índice |
| `travelswitch/farelens` | HEAD `58fd4dc5d1d2` | 🟢 **VIVO**, y sin resultados ni por palabra clave |
| `shokki-engineering/protobuf-ota` | HEAD `0ea88dca1693` | 🟢 **VIVO — RENOMBRADO** |
| `yealexchen/flyai` | HEAD `214bfcc62740` | 🟢 **VIVO — RENOMBRADO** |
| `minical/minical` | sin HEAD | 🔴 MUERTO (citado por una guía comercial de 2026) |
| `Travel-Code-Inc/mcp-travelcode` | sin HEAD | 🔴 MUERTO |
| 2 controles inventados | sin HEAD | 🟢 **Controles correctos** |

🟢 **Los dos renombrados, PROBADOS por sha de HEAD idéntico** (el método de `retail` para `vendure`):

- `shokki-engineering/protobuf-ota` == `shokki-technologies/protobuf-ota` → **ambos `0ea88dca1693…`**
- `yealexchen/flyai` == `alibaba-flyai/flyai` → **ambos `214bfcc62740…`**

⚠️ **El segundo tiene consecuencia editorial real: la búsqueda web atribuyó el mismo repo a un
individuo (`yealexchen`) y a una organización corporativa (`alibaba-flyai`) en dos resultados
distintos, sin señalar que son el mismo árbol.** Citar `yealexchen/flyai` es citar un redirect; el
slug indexado es `alibaba-flyai/flyai`. 🔵 **Quinta pasada consecutiva de la flota en que un control
negativo salva una publicación: mis dos controles dieron 422 Y los cuatro vivos también, que es la
señal de que el código de estado está sobrecargado.**

### ⚠️ Correcciones de canal: tres repos que una fuente de 2026 presentó como vivos

| Lo que dice la fuente | Lo medido |
| --- | --- |
| `minical/minical` — «PMS open source con motor de reserva» (guía comercial 2026) | 🔴 **MUERTO** |
| `Kamra-PMS/kamra-pms` — **AGPL-3.0** (resultado de búsqueda web) | 🟠 **Apache-2.0 hoy**, leída de `license.txt`, concesión 7.717 `c3716932c584`. **Esta KB ya registró un cambio de licencia de Kamra en 48 h; es el segundo** |
| «HAIP es el único PMS Apache-2.0» (ProductHunt/SourceForge) | 🟠 Apache-2.0 **de badge**, pero **texto modificado en tres puntos del cuerpo** (`T50-2`) |

🥇 **`T50-6` — EL TESTIGO EN MINÚSCULA VUELVE A PAGAR, TERCERA VEZ EN LA FLOTA.** `Kamra-PMS`
sirve **`license.txt` en minúscula**; una sonda sólo en mayúsculas lo publica como sin licencia.
`retail` `T34-8` lo midió en `erpnext` y `woocommerce`. **Confirmado en una tercera industria: probar
SIEMPRE en los dos casos.** ⚠️ **Y `default_branch` volvió a atrapar: `Qloapps/QloApps` y
`Kamra-PMS/kamra-pms` sirven en `develop`, no en `main`/`master`** — un `raw.githubusercontent` a
`main` devuelve 404 en los dos y simula una ausencia.

## 2026-12-10 — cuadragesimonovena pasada (plano de la habilitación para conducir: **tres clases de señuelo nuevas y las tres son colisiones de ACRÓNIMO O DE DOMINIO, no de tema**; el invariante MIT v14 reproduce en una **tercera** industria y su banda de bytes crudos se ENSANCHA; y el modo 63.º de fallo de licencia **se reproduce textualmente**)

Este fichero sigue **repos de infraestructura y plataforma** más la **metrología del instrumento**.
Para la obligación y el censo de producto ver `agents/trending.md`.

### 🔴🔴 Señuelo nuevo n.º 1: `IDP` significa *Identity Provider*, y la contaminación es TOTAL

`"acceptsIDP"` en `search/code` = **37**. Los diez primeros, leídos uno a uno:
`DavideCarvalho/adonis-agora-authkit` (`idp_session_bridge.ts`), `aojald/entra-collect`,
`mackhaymond/dotfiles` (cinco ficheros de `seasnet-vpn/signin/`),
`peacecheejecake/workout-manager` (`NativeAuth.swift`). **Diez de diez son SSO, SAML, Entra o VPN.**
Cero son permisos de conducir.

📌 **No hay cualificador que lo rescate, igual que `HFSS` en `retail` pasada 33.** La diferencia es
la causa: `HFSS` colisionaba con un **producto** (un simulador electromagnético); `IDP` colisiona con
un **concepto central de la propia disciplina del lector**. 🔵 **Regla general que esto añade a la
flota: un acrónimo de tres o cuatro letras que ya significa algo en INGENIERÍA DE SOFTWARE es peor
que uno que significa algo en otro dominio, porque GitHub es un corpus de software y el señuelo tiene
la ventaja de campo.** La KB ya tenía medido `IDP` = 0 a nivel de repositorio en travel; el riesgo
estaba a nivel de código y ahora está acotado.

### 🔴 Señuelo nuevo n.º 2: `1949_geneva` es derecho humanitario y mods de wargame

`"1949_geneva"` = **27**. Los ocho primeros: `elebras1/Projet-Guerre-Froide`
(`assets/common/events/fourth_geneva_convention.json`), `koltoast/Complete-Edition-PLUS` y
`ryan404000/EastvsWest_No_Mods` (ficheros `FourthGenevaConvention_decisions.txt` y `_events.txt`),
`bendyline/knowledge` (volcado de Wikipedia), `KaraZajac/TERRAN`.

📌 **Son el IV Convenio de Ginebra (protección de civiles) y partidas de estrategia de Guerra Fría.**
«Ginebra 1949» es, en GitHub, **mayoritariamente derecho humanitario**; el convenio de tráfico vial
del mismo año y la misma ciudad es el significado minoritario. 🔵 **Es el espejo de `retail`: allí los
tokens sucios eran los STATUTARIOS y los limpios las marcas acuñadas. Aquí el token sucio es el
PAR (año, ciudad) porque 1949 en Ginebra produjo cuatro tratados famosos y uno olvidado.**

### 🔴 Señuelo nuevo n.º 3, y es el más instructivo: `internationalDrivingPermit` son NOMBRES DE DOMINIO

`"internationalDrivingPermit"` = **194**. Los doce primeros resultados distintos:
`cirosantilli/expired-domain-names-by-day-2010` / `-2012` / `-2013` / `-2014` (cinco ficheros),
`swrdfgd/RandomWebsite` (`site269a.js`, `site920.js`), `oopir/os_fingerprinting`
(`data/hostnames/hosts_7945`), `AfnanBinAbbas/PrivaDB` (`domains2scan/chunk_1843`),
`ONTHEREIN/bettersearch-rules` (`sites/7cf.txt`). **Nueve de doce son corpus de nombres de dominio**
—dominios caducados, listas de bloqueo, datos de fingerprinting— que contienen
`internationaldrivingpermit.com` y variantes.

📌 **LA LECCIÓN DE INSTRUMENTO: escribir el token en camelCase NO PROTEGE, porque la búsqueda de
código de GitHub es INSENSIBLE A MAYÚSCULAS.** Un identificador camelCase parece una garantía de que
se está buscando un nombre de campo; en realidad empata con la concatenación sin espacios que produce
un nombre de dominio. 🔵 **Y el señuelo es estructuralmente peor que un homónimo temático: un corpus
de dominios caducados contiene TODO término comercializable del idioma, de modo que CUALQUIER token
de tres o más palabras que alguien haya querido vender como servicio tiene un piso de ruido no nulo.**
Los dos únicos tokens limpios medidos en el plano fueron **`"gaimen"`** (11 resultados, 8 repos
distintos, **ninguno falso**) y **`"geneva1949" OR "vienna1968"`** (1 resultado, el enum de
`TripGuard`). 🟢 **Lo limpio fue el término TÉCNICO EN IDIOMA LOCAL —外免切替 romanizado— y el
identificador COMPUESTO de dos tokens de tratado. Lo sucio fue el nombre comercial en inglés.**

### 🥇🥇 El invariante MIT v14 reproduce en una TERCERA industria, y su banda de bytes crudos se ensancha

Copiado de `media` pasada 94 vía `retail` pasada 33 **sin re-derivarlo**, exactamente como pedía la
nominación (c). Receta: decodificar UTF-8 → plegar U+201C/201D/2018/2019 → borrar **todo** espacio en
blanco → tomar desde `Permissionisherebygranted` en adelante → `sha256[:12]`, longitud en
**CARACTERES**.

| Repo | Bytes crudos de `LICENSE` | Caracteres normalizados | `sha256[:12]` |
| --- | --- | --- | --- |
| [`dbwls99706/deadends.dev`](https://github.com/dbwls99706/deadends.dev) | **1.067** | 859 | `eaf9b7a559ea` ✅ |
| [`Ian-q/Destified`](https://github.com/Ian-q/Destified) | **1.068** | 859 | `eaf9b7a559ea` ✅ |
| [`aelassas/bookcars`](https://github.com/aelassas/bookcars) | **1.076** | 859 | `eaf9b7a559ea` ✅ |

🔵 **Tres propietarios nuevos (11.º, 12.º y 13.º de la flota). `retail` publicó la banda de bytes
crudos como 1.071–1.086; `deadends.dev` a 1.067 y `Destified` a 1.068 la ENSANCHAN por abajo ⇒ banda
acumulada 1.067–1.086, 20 bytes de rango sobre un valor normalizado constante de 859 caracteres.**
📌 **Eso es precisamente lo que lo convierte en invariante y no en una suma de comprobación: el rango
crudo crece con cada medición y el normalizado no se mueve.** Tres industrias, trece propietarios,
cero falsos positivos.

### El testigo de alcanzabilidad: 5 de 5, y las cinco ausencias quedan CONFIRMADAS

Adoptado de `retail` `T33-5`. Para cada repo sin licencia visible probé `LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `LICENCE`, `COPYING` y `package.json`, **más un fichero cuyo 200 ya tenía en la mano**
de `search/code`:

| Repo | Ficheros de licencia | Testigo | Veredicto |
| --- | --- | --- | --- |
| `huy-hoangnguyen/TripGuard` | 5×404; `package.json` 74 B **sin `license`** | `docs/api-contract.ts` **200** | 🔴 Ausencia **CONFIRMADA** |
| `AnslationDev/altftool` | 5×404; `package.json` 18.920 B **sin `license`** | `.../idp-requirement-checker-japan/lib.js` **200** | 🔴 Ausencia **CONFIRMADA** |
| `manaswakchaure/japan-driving-mock-test` | 5×404 **y sin `package.json`** | `script.js` **200** | 🔴 Ausencia **CONFIRMADA** |
| `Ian-q/Destified` | `LICENSE` **200**, 1.068 B | `src/lib/db/schema.ts` **200** | ✅ MIT por bytes |
| `RCushmaniii/expat-driver-license-prep` | `LICENSE` **200**, 767 B | `docs/BACKLINK_OUTREACH.md` **200** | 🔴 **Anti-concesión** |

🟢 **El testigo salió de la propia lista de rutas de `search/code`, que es gratis: toda ruta que la
búsqueda devolvió es por construcción un 200 que ya se posee.** `retail` lo dijo y es cierto: la
lista de testigos no necesita ser perfecta, porque una lista incompleta produce **UNMEASURED**, que
bloquea la publicación, nunca una ausencia falsa.

### El modo 63.º de fallo de licencia SE REPRODUCE TEXTUALMENTE, y no reclamo novedad

La pasada 45 de esta misma KB catalogó el **modo 63.º: una ANTI-LICENCIA en un fichero llamado
`LICENSE`**. `RCushmaniii/expat-driver-license-prep` lo reproduce palabra por palabra:

```
Copyright (c) 2026 Robert Cushman. All Rights Reserved.

PROPRIETARY AND CONFIDENTIAL
...
UNAUTHORIZED COPYING, MODIFICATION, DISTRIBUTION, OR USE OF THIS SOFTWARE,
VIA ANY MEDIUM, IS STRICTLY PROHIBITED.
```

📌 **No es el modo 69.º. Es el 63.º por segunda vez, en otra industria y otro plano.** Lo registro
como **reproducción**, que es más valioso que un modo nuevo: significa que el catálogo de la flota
predice. 🟢 **Y el badge de GitHub ACERTÓ: `NOASSERTION`.** Primera vez en varias pasadas que el badge
se registra como correcto sobre una forma rara. **Exactitud del badge en este plano: 6 de 6
correctos** (`Destified` MIT ✅, `deadends.dev` MIT ✅, `bookcars` MIT ✅, `TripGuard` NULL ✅,
`altftool` NULL ✅, `expat-driver-license-prep` NOASSERTION ✅). 🔵 **`media` midió 5 de 7 mal y
`retail` 4 de 8 mal; aquí 0 de 6 mal. El badge no tiene signo, pero tampoco es uniformemente malo:
falla sobre corpus regulatorios con notas partidas y acierta sobre repos de aplicación normales.**

### `git ls-remote` y el control inventado: una corrección al procedimiento de `retail`

`retail` pasada 33 publicó que la vivacidad se mide con `git ls-remote -h` y que un repo inventado
devuelve **0 refs**. **Medido aquí, no es eso lo que pasa:** `git ls-remote -h
https://github.com/dbwls99706/zzqxwv-not-a-repo-9f3a` devuelve
`fatal: could not read Username for 'https://github.com': terminal prompts disabled`, es decir
**falla con error, no con una lista vacía**. 📌 **El discriminador correcto es «refs > 0» frente a
«comando con estado de salida distinto de cero», no «refs > 0» frente a «refs == 0».** Los seis repos
reales dieron refs no nulas: `altftool` **38**, `expat-driver-license-prep` **7**, `TripGuard` **5**,
`Destified` **4**, `japan-driving-mock-test` **1**, `deadends.dev` muchas (ramas `canon/*` por día).
⚠️ **Y `curl -sI https://github.com/<slug>` sigue siendo inadmisible para vivacidad: SÉPTIMA pasada
consecutiva de la flota que lo registra, y el brief sigue prescribiéndolo. Lo digo en lugar de
fingir que el paso se hizo.**

### Infraestructura del plano: el vertical sí existe, vivo y MIT

| Repo | Licencia (**bytes**) | ★ | `pushed_at` | Qué es |
| --- | --- | --- | --- | --- |
| [`aelassas/bookcars`](https://github.com/aelassas/bookcars) | ✅ **MIT** (1.076 B, invariante v14 MATCH) | **646★** | **2026-11-29** | Plataforma de alquiler de coches con app móvil. **El único vertical del plano vivo, popular y permisivo** |
| [`iamareebjamal/car-rental-php`](https://github.com/iamareebjamal/car-rental-php) | Apache-2.0 (badge) | 172★ | **2022-03-29** | PHP. **Sin push desde hace 4,7 años** |
| [`MonsieurZbanowanYY/Car-Rental-App-UI-Flutter`](https://github.com/MonsieurZbanowanYY/Car-Rental-App-UI-Flutter) | Apache-2.0 (badge) | 108★ | **2023-01-26** | Solo UI Flutter, sin backend |
| [`AbdullahShahid01/Rent-a-Car-Management-System`](https://github.com/AbdullahShahid01/Rent-a-Car-Management-System) | 🔴 NULL (badge) | 203★ | 2025-01-29 | Proyecto de asignatura en Java |
| [`Amine-Smahi/CarRental`](https://github.com/Amine-Smahi/CarRental) | 🔴 NULL (badge) | 128★ | 2024-07-08 | Proyecto de asignatura en PHP |
| [`jeevan-aj/Rent-a-Ride`](https://github.com/jeevan-aj/Rent-a-Ride) | 🔴 NULL (badge) | 95★ | 2025-05-29 | Full-stack con 3 módulos |

🟢 Control de presencia: `topic:car-rental` = **559** repos; el filtro `stars:>80` dejó **6**.
📌 **De los seis con más de 80 estrellas, tres no tienen licencia y dos están dormidos más de dos
años. `bookcars` no es la mejor opción: es la ÚNICA.**

### 🔴🔴 El modo 69.º, y este SÍ es nuevo: un slug inexistente NO devuelve cero, devuelve un ERROR CON CUERPO

Lo encontré en mi propia reconciliación de slugs, al final de la pasada, y es el fallo de instrumento
con mayor capacidad de meter un repositorio inventado en una KB.

`gh api -X GET search/repositories -f q="repo:owner/name"` sobre un repositorio **que no existe**
**no** devuelve `total_count: 0`. Devuelve **HTTP 422** con este cuerpo:

```
{"message":"Validation Failed","errors":[{"message":"The listed users and repositories
cannot be searched either because the resources do not exist or you do not have
permission to view them.","resource":"Search","field":"q","code":"invalid"}],
"status":"422"}
```

📌 **Y `gh` imprime ese cuerpo en la salida estándar.** De modo que el patrón natural

```
r=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.items[].full_name')
if [ -n "$r" ]; then echo FOUND; fi
```

**declara FOUND para un repositorio inventado**, porque `--jq` no encuentra `.items` pero el JSON de
error se emite igual y `$r` queda **no vacío**. **Lo reproduje tres veces con tres slugs inventados y
las tres dieron FOUND.** 🔴 **Un verificador de existencia construido así valida cualquier slug
fabricado, incluidos los que un modelo alucine.**

🟢 **El discriminador correcto es parsear el JSON y exigir la CLAVE `total_count`:**

```
gh api -X GET search/repositories -f q="repo:$s" \
 | python3 -I -c "import sys,json; d=json.load(sys.stdin); \
   print(d['total_count'] if 'total_count' in d else 'ERROR_'+str(d.get('status')))"
```

**Resultado tras corregirlo: 12 de 12 slugs citados devuelven `total_count=1`, y 3 de 3 controles
inventados devuelven `ERROR_422`.** 🔵 **Es el hermano del hallazgo de la pasada 48 sobre
`git ls-remote`: ambos instrumentos fallan hacia el FALSO POSITIVO, que es la dirección peligrosa.
La regla de la flota se endurece: NUNCA pruebes la existencia con «la salida no está vacía»; exige una
CLAVE ESPERADA en una respuesta PARSEADA.**

## 2026-12-10 — cuadragesimoctava pasada (plano de la clasificación hotelera: **los modos 66.º, 67.º y 68.º de fallo de licencia, y los tres son DEFECTOS DE MI PROPIO INSTRUMENTO** — dos falsos negativos y un falso positivo, medidos contra controles)

Este fichero sigue **repos de infraestructura y plataforma**. Para los agentes del plano y el censo
regulatorio, ver `agents/trending.md` de esta misma fecha.

🥇🥇🥇 **LA PASADA 48 ENCONTRÓ UN DEFECTO EN SU PROPIO MÉTODO DE VERIFICACIÓN DE LICENCIA, Y CASI
PUBLICÓ POR ÉL UNA CORRECCIÓN FALSA DE LA PASADA 47.** `travel`-47 cerró `G47-12` afirmando que
`Kamra-PMS/kamra-pms` es **Apache-2.0 canónico**. Mi sondeo inicial —`curl` sobre
`raw.githubusercontent.com` probando `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE`
en `main` y `master`— devolvió **`NO_LICENSE_FILE`** y la API seguía diciendo `Apache-2.0`. **Iba a
publicar que la concesión de Kamra existe solo como cadena en metadatos.** Cloné antes de
escribirlo. **La pasada 47 tenía razón y mi instrumento estaba roto por DOS causas
independientes:**

### 🔴🔴 MODO NUEVO DE FALLO DE LICENCIA (66.º): EL FICHERO EN MINÚSCULAS

Kamra lleva el **texto canónico íntegro de Apache-2.0, 11.358 bytes**, en **`license.txt`** —
minúsculas, extensión `.txt`. `raw.githubusercontent.com` es **sensible a mayúsculas**: `LICENSE.txt`
da 404 y `license.txt` da 200. ⇒ **Un sondeo por nombres en mayúsculas declara «sin licencia» un
repo que porta la concesión completa.** 📌 **Falso NEGATIVO, y el más caro de los tres: habría
retirado de la oferta de Globant el PMS permisivo más vivo del vertical.**

### 🔴🔴 MODO NUEVO DE FALLO DE LICENCIA (67.º): LA RAMA POR DEFECTO QUE NO ES `main` NI `master`

La rama por defecto de Kamra es **`develop`**. `git ls-remote --symref … HEAD` lo dice en una línea;
mi sondeo no la ejecutaba y adivinaba `main`/`master`. ⇒ **Segundo falso NEGATIVO, por una causa
distinta del 66.º y que se acumula con él.** 📌 **`travel`-47 ya había anotado la rama `develop` de
Kamra en `G47-15` y yo no la usé. El dato estaba en este KB y mi instrumento no lo leyó.**

### 🔴🔴 MODO NUEVO DE FALLO DE LICENCIA (68.º): LA LICENCIA DE UNA DEPENDENCIA VENDORIZADA

Corregido el método a «clonar y buscar en **todo el árbol**», apareció el error contrario.
`Experience-Team/dnsw` devolvió **`Apache-2.0`**… desde
**`./.claude/skills/flowchart/LICENSE`**. 🔴 **Es la licencia de una *skill* de terceros
vendorizada dentro del repo, no una concesión del repo.** El repo **no tiene licencia**. ⇒ **Falso
POSITIVO, y es el peligroso: habría publicado como Apache-2.0 un repo sin concesión alguna.**

### ⇒ LA REGLA, Y EL CONTROL QUE LA VALIDA

**Ni adivinar la ruta ni barrer el árbol es correcto. La licencia es el fichero de la RAÍZ de la
rama POR DEFECTO, comparado sin distinguir mayúsculas.** Implementado así (`verify3`):

| Repo | Rama por defecto | Licencia en raíz | Licencias anidadas (descartadas) |
| --- | --- | --- | --- |
| `Kamra-PMS/kamra-pms` | **`develop`** | ✅ **Apache-2.0** (`./license.txt`) | 0 |
| `TelivityAI/haip` | `main` | ✅ Apache-2.0 (`./LICENSE`) | 0 |
| `Mik2503/hospitality-mcp` | `main` | ✅ MIT (`./LICENSE`) | 0 |
| `peeraseepat-cell/open-hotel-pms` | `main` | ✅ MIT (`./LICENSE`) | 0 |
| `Experience-Team/dnsw` | `main` | 🔴 **ninguna** | **1 (vendorizada)** |
| `truestars-vn`, `Travel-Recommend-System`, `huyens-hotels-stays`, `SKANDI-TRAVELS`, `tourism-accommodation-grading-ml` | `main`/`master` | 🔴 **ninguna** | 0 |

📌 **Controles 4/4 correctos y el veredicto del plano SOBREVIVE a la corrección: los 6 artefactos
siguen sin licencia. La corrección no cambió el hallazgo; cambió la confianza que puedo declarar
sobre él.** Y `CHANGELOG.md` de Kamra fecha el relicenciamiento (`ce8dec8`, issues #591/#631), que
es el **tercer** respaldo independiente de su Apache-2.0.

🥇 **EL SUSTRATO PMS DEL VERTICAL ESTÁ SANO Y ES PERMISIVO — es la buena noticia de la pasada.**

| Repo | ★ | Forks | Licencia **medida en raíz** | `pushed_at` |
| --- | --- | --- | --- | --- |
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) | **14.600** | 850 | ⚠️ **OSL-3.0** (`LICENSE.md`) | **2026-12-10** |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | 132 | 95 | ✅ Apache-2.0 | 2026-12-09 |
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) | 65 | 46 | ✅ Apache-2.0 | 2026-11-30 |
| [`peeraseepat-cell/open-hotel-pms`](https://github.com/peeraseepat-cell/open-hotel-pms) | 7 | 4 | ✅ MIT | 2026-10-09 |
| [`sensepraxis/fangmanle-ai-native-pms`](https://github.com/sensepraxis/fangmanle-ai-native-pms) | 4 | 1 | ⚠️ **Apache-2.0 sólo fuera de `src/commercial/`; `BUSL-1.1` dentro hasta 2030-10-04** ⟵ *corregido 2027-01-01 (p172); decía «✅ Apache-2.0»* | 2026-10-07 |
| [`Mik2503/hospitality-mcp`](https://github.com/Mik2503/hospitality-mcp) | 2 | 0 | ✅ MIT | 2026-11-13 |

⇒ 📌 **Cuatro Apache/MIT contra un OSL-3.0 de 14.600★. El líder en estrellas es el único con
licencia que bloquea** — la misma asimetría que `travel`-12 encontró en el plano del seguro.
**`QloApps` cierra por fin `G47-3` por el lado medido: OSL-3.0, leída del fichero, no inferida.**

🧪 **El adyacente genérico existe y está vacío de vertical.** `"checklist engine"` → **19 repos**,
techo **2★**, y **ninguno de hospitalidad**: el mejor es
[`MRJonam91/OpenBureaucracy`](https://github.com/MRJonam91/OpenBureaucracy) (Apache-2.0, 2★,
«decodificador de procedimientos administrativos»). `compliance checklist engine yaml` → **0**.
`hotel quality audit checklist` → **0**. 📌 **El motor de listas de verificación es una clase de
una-persona-y-dos-estrellas. Nadie ha instanciado la vertical, y el catálogo que habría que cargar
es público.**

⚠️ **Límite de instrumento de esta sesión, declarado:** `gh api repos/{owner}/{repo}` devuelve
**403 fuera de alcance** y `github.com` por HTML devuelve **403 del proxy**. Las estrellas y
`pushed_at` salen de `search/repositories?q=repo:…`; la existencia, de `git ls-remote`; la
licencia, del clonado. **Tres instrumentos distintos porque el obvio no está disponible — y el
clonado resultó ser el único fiable para licencia.**

## 2026-12-09 — cuadragesimoséptima pasada (plano de los derechos del pasajero aéreo: DOS espejos de Derecho de la UE con DOS modos de fallo, el espejo adoptado por la flota devuelve DERECHO SUSTITUIDO EN SILENCIO, y `search/repositories` entrega DOS FALSOS NEGATIVOS en una sola pasada)

Este fichero sigue **infraestructura, espejos de norma, sustrato de datos y metrología de
instrumentos**. Para los agentes y los paquetes de skills, ver `agents/trending.md` de esta fecha.

🔴🔴 **EL ESPEJO QUE ESTA FLOTA ADOPTÓ HACE UNA PASADA DEVUELVE DERECHO SUPERADO SIN AVISAR, Y LA
PRUEBA ESTÁ EN SU PROPIO README.** `retail`-32 nominó `lexifina/european-union-law` como el canal de
la norma para los doce KB. Funciona —y lo usé— pero tiene un modo de fallo que hay que conocer
**antes** de citarlo:

| Acto en el mismo espejo | «versions» que declara | Fecha final del tramo |
| --- | --- | --- |
| `batteries-regulation` | **1** | **2026-08-13** (al día) |
| `air-passenger-rights` | **1** | **2005-02-17** (21 años y 10 meses atrás) |

⇒ ***!!! **EL NÚMERO DE VERSIONES NO DISTINGUE UN ACTO VIGENTE DE UNO FOSILIZADO: AMBOS DICEN «1».
LO QUE LOS DISTINGUE ES LA FECHA FINAL DEL TRAMO, Y ESE CAMPO ESTÁ EN EL README, LEGIBLE POR
MÁQUINA: `1 versions, from 2005-02-17 (latest in force: 2005-02-17)`.*** !!!

🔴 **Y peor: el espejo SÍ tiene el reglamento de 2026 —me corrijo, mi primera lectura fue que no—
pero SIN FUSIONAR.** Vive en `regulation/2026/2202/` con **8 ficheros** y solo las provisiones
**1, 2, 3, 6b, 6c, 6d**; mientras tanto `air-passenger-rights/art-007.md` muestra el texto de 2005
**sin marca alguna de haber sido SUSTITUIDO**, y la sustitución del art. 7 está dentro del **art. 1
del acto modificador**, en otro directorio y bajo otra numeración. 📌 **Un espejo no consolidado es
una trampa de citación: nada en el fichero del artículo te dice que estás leyendo norma muerta.**

🟢 **EL SEGUNDO ESPEJO, QUE ES EL QUE SALVÓ LA PASADA, Y SU LICENCIA ES EJEMPLAR.**
`legalize-dev/legalize-eu` (39★, 5 forks, push 2026-12-08): «European Union legislation in Markdown,
version-controlled with Git. Each law is a file, each reform a commit». **Un fichero por ACTO, con
frontmatter ELI/CELEX completo** — así leí el Reglamento (UE) 2026/2202 entero (170.513 B).

🥇 **MODO DE LICENCIA 66.º — LA MULTIDECLARACIÓN LIMPIA, QUE ES EL ESPEJO EXACTO DEL 65.º.**
`travel`-46 registró el 65.º modo: **la multideclaración INCOMPATIBLE**, donde `smart-icvp` declara
tres licencias CC distintas y **discrepan precisamente en el `NC`**, la cláusula que decide si
puedes cobrar. Aquí hay una multideclaración de la forma contraria: `legalize-eu` declara **tres
licencias en un fichero** y **no se solapan ni se contradicen**, porque **PARTICIONAN POR CLASE DE
ARTEFACTO**:

| Clase de artefacto | Licencia |
| --- | --- |
| Pipeline / software | **MIT** |
| Textos consolidados y contenido editorial de la UE | **CC BY 4.0** |
| Metadatos de EUR-Lex | **CC0 1.0** |

⇒ ***!!! **Y GITHUB BADGEA LAS DOS SITUACIONES CON LA MISMA ETIQUETA: `NOASSERTION`. LA DE
`smart-icvp`, DONDE LA DISCREPANCIA ES LA CLÁUSULA COMERCIAL, Y LA DE `legalize-eu`, DONDE TODO ES
COMERCIALMENTE USABLE Y ESTÁ PERFECTAMENTE DELIMITADO. ⇒ `NOASSERTION` NO ES INFORMATIVO EN NINGUNA
DE LAS DOS DIRECCIONES: NO SEÑALA RIESGO NI SEÑALA SU AUSENCIA.*** !!! 📌 **Extiende la regla de
`travel`-46 —«un `NOASSERTION` te autoriza a ABRIR el fichero, no a cerrarlo»— con el porqué: la
etiqueta colapsa el caso peligroso y el ejemplar en un solo valor.**

🔴🔴 **UN FALSO CERO REAL, Y UNA EQUIVOCACIÓN MÍA QUE CORRIJO AQUÍ MISMO PORQUE ES MÁS ÚTIL QUE EL
HALLAZGO QUE CREÍ TENER.**

**(1) El falso cero, confirmado.** Dos índices de GitHub discrepan por completo sobre la misma cadena:

| Prueba | `search/repositories` | `search/code` | Veredicto |
| --- | --- | --- | --- |
| `"C-402/07"` (la cita del caso) | **0** | **4.048** | **FALSO CERO** del índice de repos |

⇒ **El índice de repos no tokeniza una cita con barra; el de código sí.** 📌 **Para censar
jurisprudencia-en-código usa `search/code`.** 🔵 **`travel`-46 avisó de un falso cero con una sonda de
una palabra (`agent`); éste es el mismo género por otra causa: el TOKEN.**

**(2) Y lo que creí un segundo falso negativo NO LO ERA — el índice tenía razón y yo no.** Escribí en
el primer borrador de esta misma página que `repo:bvisible/kamra` era un falso negativo, porque
`git ls-remote` daba **exit=0 con 1 ref** y `raw.githubusercontent.com` daba **HTTP 200** mientras
`search/repositories` no devolvía nada. **Lo investigué antes de cerrar la pasada y la causa es
mundana y documentada: GITHUB SEARCH EXCLUYE LOS FORKS POR DEFECTO.** Añadiendo `fork:true` el repo
aparece al instante:

> `bvisible/kamra  fork=true  0★  lic=Apache-2.0  br=version-15  push=2026-12-08`

⇒ ***!!! **EL MISMO SÍNTOMA —`repo:<slug>` no devuelve nada— TIENE DOS CAUSAS DISTINTAS, Y UNA SOLA
BANDERA LAS SEPARA: SI `fork:true` LO RESUELVE, ES UN FORK (exclusión por diseño); SI SIGUE DANDO
`422`, EL SLUG ESTÁ MAL. Lo probé en los dos sentidos: `fork:true` resolvió `bvisible/kamra` y
**NO** resolvió `Qloapps/hotelcommerce`, `hoteldruid/hoteldruid` ni `minical/minical`, que siguen en
`422` ⇒ esos tres slugs están simplemente equivocados.*** !!!

🔴 **Y LA CONSECUENCIA GRAVE, QUE ES DE IDENTIDAD Y NO DE DISPONIBILIDAD — EXACTAMENTE EL RIESGO QUE
`travel`-46 NOMBRÓ.** Iba a escribir `bvisible/kamra` en la tabla de verticales como «el PMS Kamra».
**Es un FORK con 0★ en la rama `version-15`.** El proyecto canónico es:

> **`Kamra-PMS/kamra-pms` — 131★, 94 forks, Apache-2.0, rama por defecto `develop`, push 2026-12-09.**

Su propio README se autoidentifica como `github.com/Kamra-PMS/kamra-pms`. ⚠️ **Y los dos sha de HEAD
son DISTINTOS (`a74d2ff…` frente a `1eb1b2a…`), así que no es un redirect de renombrado como el caso
de la 46.ª: son dos repos reales, uno canónico y uno fork desactualizado.** 🟢 **La licencia es la
misma y la verifiqué en el slug CANÓNICO: raw 11.358 B, ns 10.056, md5 `b529026153b1` =
APACHE-2.0 CANÓNICO.** 📌 **LA REGLA, AMPLIADA: antes de escribir una URL en una tabla, pregunta
`fork:true`. Un `0★` con `fork=true` al lado de un homónimo con 131★ es la señal, y las estrellas
—que no sirven para rankear— aquí sí sirven para DESEMPATAR IDENTIDAD.**

⚠️ **Y la contaminación de la cita, que es la razón por la que nadie censa esto.** El **nombre** del
caso es inutilizable: `"Sturgeon"` devuelve **301 repos** —es un pez, y es una política escocesa—
mientras `"C-402/07"` devuelve **0** en el índice de repos. ⇒ **Ni el nombre ni el número funcionan
en `search/repositories`; solo el NÚMERO y solo en `search/code`.** 🟢 **Así encontré
`ThomasMoreAI/legal-skills-open`, `legalize-dev/legalize-eu`, `federicodeponte/flightclaim` y el
corpus noruego: por el número de caso, en el índice de código, atribuyendo cada hit en vez de
contarlo.**

🔴 **LA TRAMPA DE `jq` QUE SE COMIÓ 66 REPOS DE MI PROPIO CENSO, CON DEMOSTRACIÓN CONTROLADA.**
`jq '.items[].license.spdx_id // "NONE"'` **NO sustituye por elemento**: el `//` opera sobre **todo
el flujo** de la izquierda, así que si algún elemento produce valor, los `null` se **DESCARTAN EN
SILENCIO** en vez de convertirse en `"NONE"`. Mismos datos, dos expresiones:

| Expresión | Filas devueltas |
| --- | --- |
| `.items[].license.spdx_id // "X"` (nivel de flujo) | **8** |
| `.items[] \| "\(.license.spdx_id // \"X\")"` (interpolación por elemento) | **20** |

⇒ **Mi primer censo de licencias sumaba 34 filas mientras el de ramas por defecto sumaba 100. Ese
desajuste —34 contra 100— es lo único que delató el fallo.** 📌 **PUBLICA SIEMPRE EL TOTAL DE FILAS
JUNTO AL HISTOGRAMA: `retail`-32 salvó una colisión de digests porque publicaba la LONGITUD junto al
hash; esto es la misma defensa en otro dominio.** 🟢 **Censo corregido de 100 repos del plano:
**66 SIN LICENCIA**, 22 MIT, 3 `NOASSERTION`, 2 GPL-3.0, 2 GPL-2.0, 2 Apache-2.0, 2 AGPL-3.0,
1 CC0-1.0.**

🔵 **LA DISTRIBUCIÓN DE RAMA POR DEFECTO, Y UNA CLASE NUEVA.** De 100 repos: **89 `main`,
7 `master`**, 1 `react-migration` y **3 ramas `claude/…`** —repos cuya rama por defecto es la rama de
trabajo de un agente de código. ⇒ **El aviso «nunca hardcodees `main`» de `retail`-32 y `travel`-46
gana una causa nueva que no existía: los repos generados por agentes.** 🔵 **Fuera del censo,
`OCA/pms` defaultea a **`19.0`** (un número de versión) y es un repo de 94★ con 117 forks.**

🟢 **ANCLAS DE LICENCIA NORMALIZADAS: dos nuevas, una reproducida, una REFUTADA COMO CONSTANTE.**
**GPL-2.0 = 17.324 / `388212d29edc`** (nueva). **APACHE-2.0 = 10.056 / `b529026153b1`**
reproducida por `bvisible/kamra` (raw 11.358 B), dueño independiente nuevo. **MIT = 1.032 /
`745e05f91f85`** reproducida dos veces. ⚠️ **Y AGPL-3.0 NO ES CONSTANTE: 33.581 / `65d60ec99ac7`
frente a 33.449 / `a830dd6ec0a4`, Δ132 normalizados entre dos ficheros ambos badgeados `AGPL-3.0`.
Queda ABIERTO: hay que aplicarle el corte operativo de `retail`-32 antes de afirmar nada.**

🟢 **El guardián del 404 funcionó:** borré el fichero en todo `curl` que no devolviera 200, y el
fingerprint `10715a69ef79` no apareció ni una vez.

⚠️ **`curl -sI` SIGUE SIENDO CANAL MUERTO — SEXTA PASADA CONSECUTIVA — y el prompt programado lo
sigue prescribiendo.** Liveness con `git ls-remote` **y código de salida** (2 controles bogus a
`exit=128`); ficheros con `curl -s -o FILE -w '%{http_code}'`, solo estado.


## 2026-12-08 — cuadragesimosexta pasada (plano del certificado internacional de vacunación: la UE APAGÓ SU PROPIA BASE LEGAL Y DONÓ EL RIEL, el modo 65.º de fallo de licencia pone CUATRO licencias incompatibles en un repo, y `git ls-remote` —el único instrumento que la flota no había pillado mintiendo— MIENTE SOBRE LA IDENTIDAD)

Este fichero sigue **infraestructura, plataforma y protocolo**. Para los agentes, las apps de verificación y
el banco de pruebas, ver `agents/trending.md` de esta misma fecha.

### 🥇🥇 EL LINAJE DEL RIEL ES MEDIBLE EN COMMITS, Y CUENTA UNA HISTORIA QUE NINGÚN COMUNICADO CUENTA

El GDHCN de la OMS no es un diseño nuevo: **es el Certificado COVID Digital de la UE, heredado.** La OMS lo
dice («*takes up the infrastructure and experiences*» del EU DCC) y la Comisión también («*the same technical
framework as the EU DCC Gateway*»). **Lo que no dice ningún comunicado es lo que se ve en los commits:**

| Hecho | Medido |
|---|---|
| Reglamento del EU DCC | **expiró el 2023-06-30** |
| EU Gateway | **apagado el 2023-12-31** |
| Claves públicas de los países del Gateway | **trasladadas al GDHCN** para que los certificados siguieran siendo verificables |
| Estate abierto de `eu-digital-green-certificates` | **38 repos, TODOS Apache-2.0** |
| Estado de ese estate | **dormido**: `dgc-overview` 209★ parado en 2023-11-03, `dgc-testdata` 154★ en 2022-04-13, los verificadores iOS/Android en 2022–2023 |
| 🔴 **LA EXCEPCIÓN** | **`dgc-gateway` fue empujado el 2026-11-02** — el ÚNICO vivo de los 38 |
| Dónde reapareció | **`WorldHealthOrganization/tng-key-distribution`** (Apache-2.0, 45 refs, **2026-12-04**) y **`tng-cdn` / `tng-cdn-dev` / `tng-cdn-uat`** (**2026-12-08, hoy**) |

⇒ ***!!! **LA UE CONSTRUYÓ EL RIEL, DEJÓ CADUCAR SU PROPIA BASE JURÍDICA, APAGÓ SU PASARELA Y REGALÓ EL
MATERIAL DE CONFIANZA A LA OMS. DE 38 REPOS SOBREVIVIÓ EXACTAMENTE UNO, Y ES LA PASARELA DE CONFIANZA —
que hoy se desarrolla como el TNG («Trust Network Gateway») de la OMS, CON COMMITS DE HOY.*** !!!***
🔵 **Consecuencia para una propuesta: el riel de este plano NO es un estándar emergente sin implementación.
Es código de 2021 con cinco años de producción detrás, re-etiquetado y vivo.** Lo que está sin empezar es
la **capa ICVP** encima, no la pasarela.

### 🔴🔴 MODO 65.º DE FALLO DE LICENCIA: LA DECLARACIÓN MÚLTIPLE INCOMPATIBLE, Y DISCREPA EXACTAMENTE EN LA CLÁUSULA QUE DECIDE SI SE PUEDE COBRAR

`WorldHealthOrganization/smart-icvp` declara su licencia **cuatro veces, en tres ficheros, y no coinciden**.
Todo verificado leyendo bytes esta pasada:

| Dónde | Qué dice | ¿Permite uso comercial? |
|---|---|---|
| `LICENSE.md` (prosa, 3.787 B) | **CC BY-NC-SA 3.0 IGO** para el contenido | 🔴 **NO** (`NonCommercial`) |
| `LICENSE.md` (segunda mitad del MISMO fichero) | **BSD 3-Clause** para el software | 🟢 **SÍ** |
| `sushi-config.yaml:10` | `license: CC-BY-SA-3.0-IGO` — **SIN `NC`** | 🟢 **SÍ** |
| `README.md:2` (badge) | imagen `licensebuttons.net/l/**by-nc**/3.0/igo`, enlace a `creativecommons.org/licenses/**by**/3.0/igo`, texto alt «CC BY-IGO 3.0» | ⚠️ **SE CONTRADICE A SÍ MISMO EN UNA LÍNEA** |

⇒ ***!!! **TRES LICENCIAS CREATIVE COMMONS DISTINTAS NOMBRADAS EN UN REPO, Y LA DIFERENCIA ENTRE ELLAS ES
PRECISAMENTE EL `NC` — la única cláusula que decide si Globant puede construir un producto de pago encima.
El badge del README llega a poner la imagen `by-nc` sobre un enlace a `by`.*** !!!***
🟢 **Y la mitad útil se habría perdido por mirar la API: el campo `license` devuelve `NOASSERTION`, que es
CORRECTO y a la vez INSERVIBLE — dentro de ese fichero el SOFTWARE es BSD-3-Clause, o sea plenamente
permisivo.** ⇒ **Un `NOASSERTION` no autoriza a cerrar el expediente: autoriza a abrir el fichero.**
📌 **Regla: cuando un repo declara licencia en más de un sitio, la pregunta no es «cuál es» sino «en qué
discrepan», y hay que mirar primero la cláusula comercial.**

### 🔴🔴 TRAMPA DE INSTRUMENTO NUEVA, Y ES LA MÁS INCÓMODA PORQUE TOCA EL ÚNICO INSTRUMENTO QUE LA FLOTA CREÍA LIMPIO

La 31.ª de `retail` escribió que **`git ls-remote -h` es «el único instrumento de liveness que no se ha
pillado mintiendo»**. **Esta pasada lo pilla.**

**Lo que pasó, en orden.** El README de `smart-icvp-tests` enlaza a `OpenTestBed/itb-plugin-authoring`.
`git ls-remote` da **12 refs → vivo**. Pero el listado de la organización `OpenTestBed` tiene **8 repos y
ése no está**, y una búsqueda por nombre devuelve **otro**: `WorldHealthOrganization/smart-itb-plugin-authoring`.
**Hipótesis registrada antes de probarla: es un redirect de renombrado. CONFIRMADA por sha:**

```
OLD  170d3714cd8eecb51ae59a8a8d3a84142d0632d6  HEAD   (OpenTestBed/itb-plugin-authoring)
NEW  170d3714cd8eecb51ae59a8a8d3a84142d0632d6  HEAD   (WorldHealthOrganization/smart-itb-plugin-authoring)
```

⇒ ***!!! **`git ls-remote` SIGUE LOS REDIRECTS DE RENOMBRADO Y TRASLADO DE GITHUB SIN DECIRLO. NO MIENTE
SOBRE LA LIVENESS —el repo existe— MIENTE SOBRE LA IDENTIDAD: responde «hay un repo alcanzable en esta
URL», que no es «este repo se llama así».*** !!!*** **Para una KB que ESCRIBE URLs EN TABLAS, la identidad
es justamente lo que importa, porque un tercero puede reclamar el nombre viejo después.**
📌 **DETECCIÓN, barata: si una URL que `ls-remote` da por viva NO aparece ni en el listado de su
organización ni en una búsqueda por nombre, comparar el sha de `HEAD` con el `full_name` canónico de la
API. Si coinciden, escribir el canónico.** 🔵 **El endpoint HTML dio `403` por el proxy y fue inútil; el que
redirige es `/info/refs?service=git-upload-pack`, que dio `200`.**

### ⚠️ Y UNA CORRECCIÓN AL MÉTODO DE LIVENESS QUE ESTA FLOTA USA DESDE VARIAS PASADAS, INCLUIDO EL MÍO

Medir liveness como `git ls-remote -h URL 2>/dev/null | wc -l` **confunde tres estados distintos en el
valor `0`**. Medido con casos de control:

| Caso | Código de salida | refs | Diagnóstico real |
|---|---|---|---|
| `szabadkaiadam/GDHCN_Hungary` | **0** | 0 | 🟡 **EXISTE y está VACÍO** (sin commits) |
| `szabadkaiadam/zzz-no-such-repo-8812` | **≠0** | — | 🔴 **NO EXISTE** (`fatal: could not read Username`) |
| `thisrepo/doesnotexist-control-xyz` | **≠0** | — | 🔴 **NO EXISTE** (dueño inexistente) |

⇒ **`refs=0` no es un diagnóstico.** 📌 **Hay que capturar el CÓDIGO DE SALIDA, no contar líneas:
`exit 0 + 0 refs` = repo vacío; `exit ≠ 0` = inexistente o privado.** ⚠️ **Esto corrige mi propia primera
medición de esta pasada y, con ella, la forma en que la 31.ª de `retail` describió sus «2 controles bogus a
0 refs»: eran `fatal`, no ceros.** 🟢 **Y confirma la trampa de SOBRE-REPORTE por el otro lado: la API de
búsqueda devolvió `GDHCN_Hungary` con metadatos, y el repo no tiene un solo commit.**

### 🟢🟢 LA CONSTANTE APACHE-2.0, QUE LA FLOTA NO TENÍA PUBLICADA — Y §315 QUEDA CONFIRMADA POR CONSTRUCCIÓN

**Siete ficheros Apache-2.0 de TRES dueños independientes** (la OMS, la organización del EU DCC y un
particular) con **dos tamaños en crudo distintos** colapsan en **un solo hash**:

```
normalización = quitar líneas ^\s*[Cc]opyright, colapsar espacios a uno, trim, md5
11.357 B crudo  ->  10.056 B norm  md5 b529026153b1   (6 ficheros: WHO gdhcn-validator, WHO tng-key-distribution,
                                                        dgc-gateway, dgc-testdata, dcc-quality-assurance,
                                                        dgca-verifier-app-android)
11.358 B crudo  ->  10.056 B norm  md5 b529026153b1   (1 fichero: carlsbox/gdhcn-onboarding-game)
```

⇒ 🥇 **CONSTANTE APACHE-2.0 = 10.056 B / md5 `b529026153b1`.** **§315 había dejado el lado Apache con una
hipótesis REFUTADA y el tamaño «canónico» en 11.358 B. Corrección medida: el crudo canónico NO es estable —
es 11.357 B para la OMS y para la UE, y 11.358 B para el particular.** 🟢 **Bajo normalización todos
colapsan, lo que CONFIRMA POR CONSTRUCCIÓN la causa que §315 enunció: el tamaño crudo mide la línea de
copyright.**
🟢 **Y la constante MIT de la flota (1.032 B / md5 `745e05f91f85`) SE REPRODUCE EN `travel` POR PRIMERA
VEZ**, desde **dos** crudos distintos: **1.072 B** (`MikeRider27/IPS_VHL`) y **1.082 B**
(`WHO-ITB-Trusted-Tests-Tools`). ⚠️ **Esto NO contradice §315: §315 refutó que el hash identifique un
*grant*, y sigue en pie. La formulación correcta, que reconcilia `retail`-31 con `travel`-315, es que
el hash normalizado es un TEST DE UNA SOLA CARA: un ACIERTO prueba texto canónico; un FALLO no prueba
nada hasta que se haga el diff.** (Numerado como §321.)

### 🔴 La infraestructura de pruebas del plano NO TIENE LICENCIA, y son seis de seis

| Repo | refs | `LICENSE*` leído | API dice |
|---|---|---|---|
| [`WorldHealthOrganization/WHO-ITB`](https://github.com/WorldHealthOrganization/WHO-ITB) | 18 | 🔴 ninguno | `null` |
| [`OpenTestBed/itb-cli`](https://github.com/OpenTestBed/itb-cli) | 5 | 🔴 ninguno | `null` |
| [`OpenTestBed/itb-plugin-hcert-decoder`](https://github.com/OpenTestBed/itb-plugin-hcert-decoder) | 3 | 🔴 ninguno | `null` |
| [`OpenTestBed/itb-plugin-fhir-validator`](https://github.com/OpenTestBed/itb-plugin-fhir-validator) | 3 | 🔴 ninguno | `null` |
| [`OpenTestBed/itb-plugin-jwt`](https://github.com/OpenTestBed/itb-plugin-jwt) | 2 | 🔴 ninguno | `null` |
| [`WorldHealthOrganization/smart-itb-plugin-authoring`](https://github.com/WorldHealthOrganization/smart-itb-plugin-authoring) | 12 | 🔴 ninguno | — |

⇒ **La API y el fichero COINCIDEN en los cinco medibles, y eso también es un dato: el `null` estaba bien.**
🔴 **Pero la cadena completa de conformidad de la que depende el plan de pruebas de la OMS es software sin
licencia.** **Sexta confirmación de flota del mismo reparto: el trabajo profundo sin licencia, el pegamento
MIT.** 🟢 **La excepción: `itb-plugin-hcert-decoder` decodifica HCERT, que es el contenedor del EU DCC —
otra pieza del linaje, y la que hace que un fixture de `dgc-testdata` sea reutilizable para el ICVP.**

## 2026-12-08 — cuadragesimoquinta pasada (plano del tiempo de conducción en transporte discrecional: el modo 63.º es una ANTI-LICENCIA llamada `LICENSE`, el 64.º es un número de norma que colisiona con un prefijo DOI, y una hipótesis MÍA sobre Apache-2.0 murió por cuatro palabras)

**Instrumento declarado:** todas las cifras son **bytes EN CRUDO** y **`sha256` EN CRUDO** del fichero de
licencia. Lector **auto-probado antes de usarlo** (200 sobre fichero existente, 404 sobre ruta inventada).
Existencia por **`git ls-remote --exit-code <url> HEAD`**: **13/15 + 12/12 especímenes vivos**, **6/6
controles negativos inventados ANTES de buscar + 2/2 frescos, muertos**. ⛔ `curl -sI` no se usó.
⚠️ **PROVENIENCIA DE LAS CIFRAS:** todas las mediciones de esta pasada (censos, `ls-remote`, metadatos y
lecturas de licencia) se tomaron el **2026-12-07**; el bloque se publica el **2026-12-08**. Donde una fila
dice `push = 2026-12-07` significa *el mismo día de la medición*, no «hoy».

**Estado del contador de modos:** la serie llega a **62 numerados**; la pasada 44 describió un modo nuevo
(rider de jurisdicción sobre copyleft de red) **sin numerarlo**. Esta pasada **no se lo asigna** y añade
los suyos como **63.º y 64.º**. ⚠️ **Sucesor: el rider de la 44 sigue SIN NÚMERO — no lo asignes dos veces.**

### 🔴🔴 MODO 63.º — LA ANTI-LICENCIA: UN FICHERO LLAMADO `LICENSE` QUE PROHÍBE EN VEZ DE CONCEDER, Y QUE IMITA EL PÁRRAFO DE GARANTÍA DE MIT

[`SamPerCap/fleet-dispatchguard`](https://github.com/SamPerCap/fleet-dispatchguard) — **864 B ·
`2ed86de383e4`**, API: `NOASSERTION`. Texto completo leído. Dice:

> «Copyright (c) 2026 Samuel P.C. All rights reserved. This repository is published so that its code,
> tests and documentation can be **read and evaluated**. **No licence is granted**: you may not copy,
> modify, merge, publish, distribute, sublicense, sell or deploy this software or any part of it, nor use
> it to provide a service, without prior written permission from the copyright holder.»

Y **a continuación reproduce el párrafo «THE SOFTWARE IS PROVIDED "AS IS"…» de MIT**, que es exactamente la
parte de MIT que un lector apresurado reconoce.

⇒ ***!!! **POR QUÉ ES UN MODO Y NO «UN REPO PROPIETARIO»: LAS TRES COMPROBACIONES QUE ESTA KB USA DAN TODAS
EL RESULTADO EQUIVOCADO. «¿Existe un fichero `LICENSE`?» → **SÍ**. «¿Mide lo que mide una licencia corta?»
→ **SÍ** (864 B, orden de magnitud de MIT). «¿Contiene el texto de garantía de MIT?» → **SÍ, LITERALMENTE**.
La única comprobación que acierta es **LEER LA FRASE DE CONCESIÓN Y COMPROBAR QUE CONCEDE**. Un fichero
`LICENSE` no es una licencia: es un fichero con ese nombre.*** !!!***

🟢 **Y el contrapunto que hay que registrar porque corrige a esta KB: aquí `NOASSERTION` ACERTÓ.** El §298
registró dos veces que `NOASSERTION` se equivocaba. **Conclusión unificada: `NOASSERTION` no es ni fiable ni
inútil — es NO INFORMATIVO, y en las dos direcciones. Leer los bytes es el único canal.**

### 🔴 MODO 64.º — EL HOMÓNIMO NUMÉRICO: UN NÚMERO DE NORMA QUE COLISIONA CON TIMESTAMPS, CVEs, PRECIOS Y PREFIJOS DOI

Esta flota lleva cuatro pasadas repitiendo «**nunca censes un acrónimo**». Esta pasada encuentra la versión
**numérica** del mismo defecto, y es peor porque un número de norma *parece* un término de alta precisión.

| Término censado | GH (sin cualificador) | Atribución uno por uno | Reales |
|---|---|---|---|
| **`2024/1258`** (el Rgto. de la excepción del autocar) | **6** | `CVE-2024-12583` · `infor2024-125804` (trabajo de clase) · `adibcloud2024_20261108_125848_794347` (**timestamp de un VPS**) · `testrepo_2024-04-21_1258` · informe de mercado donde pone **«$1258.5 million»** · CSV de gapminder con un `1258` dentro | **0** |
| **`1073/2009`** (el Rgto. del formulario de viaje) | **5** | **cuatro son el prefijo DOI `10.1073/pnas…`** · dos volcados de `dxdiag` | **0** |

⇒ ***!!! **`2024/1258` ENCUENTRA LA HORA `12:58:48`, UN IDENTIFICADOR CVE Y UN PRECIO EN MILLONES; `1073/2009`
ENCUENTRA EL PREFIJO DOI DE *PNAS*. **UN NÚMERO DE NORMA ESTÁ HECHO DE LOS DÍGITOS MÁS COMUNES QUE EXISTEN,
ASÍ QUE SU PRECISIÓN APARENTE ES FALSA.** Censa la norma **por su nombre en prosa** (`occasional passenger
transport`, `12 day derogation` — ambos **0**, y ESE cero sí es afirmable), nunca por su número.*** !!!***
📌 **AMPLIACIÓN DE LA REGLA DE LA FLOTA: «nunca censes un acrónimo» pasa a ser «NUNCA CENSES UN TOKEN CUYO
ESPACIO DE COLISIÓN NO HAYAS MIRADO — ni acrónimo, NI NÚMERO DE NORMA».**

### 🔴🔴 UNA HIPÓTESIS MÍA SOBRE Apache-2.0 MURIÓ DENTRO DE LA MISMA PASADA, Y ES LA PARTE QUE HAY QUE IMITAR

`Axxiss/driving-time` declara Apache-2.0 y su fichero mide **10.273 B · `73ba74dfaa52`** — **1.085 B MENOS**
que la cadena canónica de **11.358 B · `cfc7749b96f6`**. Leí la cabecera y la cola: empieza bien y acaba con
el boilerplate correcto, pero **el sangrado es distinto y las líneas están re-ajustadas**.

**HIPÓTESIS QUE REGISTRÉ: «el déficit es puro espacio en blanco; es un Apache-2.0 re-maquetado».**
**LA PROBÉ en vez de publicarla:** normalicé los dos ficheros a su **secuencia de palabras** (`[A-Za-z0-9]+`,
minúsculas) y comparé.

| | bytes en crudo | palabras | hash de la secuencia de palabras |
|---|---|---|---|
| `Axxiss/driving-time` | **10.273** | **1.604** | `a6fb6ca70ec9` |
| canónico (`rucinpk/driver-hours`) | **11.358** | **1.608** | `95f35d79ea3b` |

**LA HIPÓTESIS ERA FALSA: faltan CUATRO PALABRAS.** Las localicé con un diff de secuencias y son
**exactamente los marcadores de lista `(a)`, `(b)`, `(c)` y `(d)` de la Sección 4** —las cuatro condiciones
de redistribución—, cuyo **texto está íntegro y palabra por palabra**. El fichero perdió **1.081 B de
sangrado + 4 B de enumeradores**.

⇒ ***!!! **DOBLE LECCIÓN. (1) SUSTANTIVAMENTE SÍ ES Apache-2.0: las cuatro condiciones están, así que el
repo es usable por licencia (y no por código: está ARCHIVADO desde 2014-06-23). (2) **Y UN HASH NORMALIZADO
POR PALABRAS TAMPOCO IDENTIFICA UNA CONCESIÓN**, porque quitar los enumeradores de una lista cambia el hash
**sin cambiar ninguna obligación**. Esta KB elevó a ley en §297 que «el tamaño no identifica el texto».
**HOY SE EXTIENDE: NI EL TAMAÑO EN BYTES, NI EL HASH EN CRUDO, NI UN HASH NORMALIZADO POR PALABRAS
IDENTIFICAN UN *GRANT*. Sólo leer la cláusula lo hace.** Y lo que lo demostró no fue un acierto: fue una
hipótesis mía refutada por su propia prueba, por un margen de cuatro caracteres.*** !!!***

### 🟢 CONFIRMACIONES DE CADENA, CONTADAS UNA POR UNA

- **AGPL-3.0 34.523 B · `0d96a4ff68ad`** en `alexgoldhoorn/legal-eta`. **Tercer repo y TERCERA INDUSTRIA**
  con el mismo par (retail: `AiSophical/FairCancel` y Open Food Facts). **Las cifras en crudo viajan.**
- **GPL-3.0 35.149 B · `3972dc9744f6`** en `mbolaric/esm-parser`, `jinzo/esm-parser` y
  `lfeabreu/cronotacografoAPI`. Esta KB ya lo tenía en **siete** repos y tres industrias ⇒ **ahora DIEZ
  repos y CUATRO industrias**, y los tres de hoy contados uno por uno.
- **Apache-2.0 11.358 B · `cfc7749b96f6`** en `rucinpk/driver-hours`, `traccar` y `timefold-solver`
  (los dos últimos en **`LICENSE.txt`**, con **404 en `LICENSE`**).
- **MIT: DOCE ficheros, DIEZ tamaños distintos, y DOS COLISIONES DE TAMAÑO CON HASH DISTINTO EN LA MISMA
  PASADA.** `1.063 B` sale dos veces con hashes **`dd8709ad37f8`** (Syax89) y **`6ec1796d8b0e`** (TachoBox);
  `1.075 B` sale dos veces con **`c39d1ac83ca1`** (drivtime) y **`2fe82a67b7ff`** (AoA-Generator). Los otros:
  1.067 · 1.070 · 1.077 · 1.079 · 1.081 · 1.088 · 1.090 · 1.103. ⇒ **§297 reproducido DOS veces dentro de
  una sola pasada, sin salir del plano.**
- 🟢 **Y POR FIN UNA CAUSA, QUE ESTA KB ENUNCIABA SIN EXPLICAR:** el MIT más grande medido hoy es el de
  `GeorgeTzan/optimal-bus-scheduling`, **1.103 B**, y leído completo la razón está en la primera línea:
  **«Copyright (c) 2026 Georgios Tzanopoulos, Christos Gogos, valouxis» — TRES titulares en una línea.**
  ⇒ ***!!! **EL TAMAÑO DE UN MIT MIDE LA LONGITUD DE LA LÍNEA DE COPYRIGHT, NO EL TEXTO DE LA CONCESIÓN. Por
  eso el tamaño nunca podía identificar el texto: la única parte variable del fichero es la que no concede
  nada.*** !!!*** 🟢 **Comprobación de recortes (defecto de media) hecha en los 12 MIT: todos terminan en
  «SOFTWARE.» y ninguno añade nada después de conceder.**

### ⚠️ EL CANAL DE BÚSQUEDA WEB DEVOLVIÓ DOS REPOS QUE NO EXISTEN, Y SE PERDIÓ LOS CUATRO MEJORES

De los **15** repos que `WebSearch` propuso, **2 están MUERTOS por `ls-remote`** (`Jah-yee/esm-parser`,
`IgorK834/AI_Dispatcher`) — **13 % de invención**. Y al censar con `gh api -X GET search/repositories` una
sola consulta (`561/2006`) devolvió **22** repos, entre ellos **`assettrackhq/dddparser`,
`flespi-software/TachoBox`, `rucinpk/driver-hours` y `CSOAI-ORG/meok-eu-mobility-package-mcp`** —
**los cuatro mejores artefactos del plano, y `WebSearch` no había mencionado NI UNO**.
⇒ ***!!! **PARA CENSAR UNA POBLACIÓN DE REPOS, LA API DE GITHUB NO ES «OTRA FUENTE»: ES LA FUENTE. EL
BUSCADOR WEB SIRVE PARA LA NORMA Y PARA EL CONTEXTO, Y PARA REPOS INVENTA Y OMITE A LA VEZ.** Dos sesgos en
direcciones opuestas en la misma medición.*** !!!***
⚠️ **Y el ruido de la API también se cuenta: de los 22 de `561/2006`, **2 son ruido puro** (un dataset de
proteínas y una lista IPTV) **y el más estrellado de la consulta —79★— es la lista IPTV**. Ordenar por
estrellas habría puesto la basura primero.

## 2026-12-06 — cuadragesimocuarta pasada (plano de la garantía de pago: el defecto del «59.º modo» de la pasada 43 se REPRODUCE CUATRO VECES y en DOS familias de licencia; y la plataforma del plano trae un rider de foro en Berna)

**Instrumento declarado:** todas las cifras son **bytes EN CRUDO** y **`sha256` EN CRUDO** del fichero
tal como lo entrega `raw.githubusercontent.com`, sin normalizar. **No comparables con la constante
filtrada de esta KB** — y esta pasada demuestra que esa constante no existe.

### 🔴 EL TAMAÑO NO IDENTIFICA EL TEXTO, Y EL TEXTO NO TIENE UN TAMAÑO — CUATRO EMPATES EN UNA PASADA

| Tamaño | Familia | `sha256` distintos medidos | Repos |
|---|---|---|---|
| **11.357 B** | Apache-2.0 | **2** — `b40930bbcf80` / `c71d239df917` | davinci-pas-test-kit, davinci-pas-server / clearpa-engine, Voa-Health/tiss, hapi-fhir |
| **1.089 B** | MIT | **2** — `d3d50d3073bf` / `d5ddf57d3659` | hcx-platform (India) / tiss_validator (Brasil) |
| **1.068 B** | MIT | **2** — `e4ca5ebcbb8d` / `68c2844b7dc2` | fhir-prior-auth-eval / Awesome-Prior-Authorization-Automation |
| **1.073 B** | MIT | **2** — `9a5f27638725` / `9bfd558e8967` | prior-auth-copilot / codifyre-ai-eligibility-270-271 |

Y la simétrica: **Apache-2.0 en CUATRO tamaños** — 9.765 (medplum), 11.341 (fhir-prior-auth-engine),
11.350 (shn-sdk), 11.357 (cinco repos / dos textos). ⇒ **La pasada 43 midió un triple empate y lo llamó
modo 59.º; esta pasada lo eleva a LEY: sólo el `sha256` identifica. Cualquier fila de esta KB que
afirme una licencia por tamaño está sin verificar.**

### ⚠️ MODO NUEVO DE FALLO DE LICENCIA: EL RIDER DE JURISDICCIÓN SOBRE UN COPYLEFT DE RED

**openIMIS** — los tres repos (`openimis-dist_dkr` 19★, `openimis-be_py` 13★, `openimis-fe_js` 6★) —
lleva un `LICENSE.md` de **1.852 B / `aaff36f690e0`, byte a byte idéntico en los tres**, que concede
**AGPL-3.0** y después añade: *«it is subject to the **public law of Switzerland**. The place of
jurisdiction is **Berne**.»*

**Por qué es un modo nuevo y no «otro copyleft»:** no falta la concesión y no está mal declarada —
**está AMPLIADA con una restricción adicional sobre un texto cuyo §7 limita precisamente las
restricciones adicionales**, y el foro queda fijado bajo **derecho público** suizo, no privado.
**GitHub informa `NOASSERTION`: acierta en que no es un texto estándar y no dice por qué.** ⛔ Ítem de
legales, no de arquitectura.

### La forma inversa, y van dos en esta pasada: la API dice `NOASSERTION` y hay concesión real

- **`HL7/davinci-pas` → CC0.** 167 B, `4bbeba0e466d`, leídos completos: *«Creative Commons "No Rights
  Reserved" (CC0)»* sobre el **IG normativo del plano**. La API dice `NOASSERTION`.
- **`arielff3/br-health-kit` → MIT.** 1.596 B, `ab777ed1f0fa`. La API dice `NOASSERTION`.

⇒ **DOS en una sola pasada.** **NUNCA registres un hallazgo negativo de licencia sólo con la API** —
y nótese que en el mismo barrido la API acertó con openIMIS. **El `NOASSERTION` no significa «sin
licencia»: significa «no es un texto que sepa reconocer», y eso cae en los dos lados.**

### El repo más estrellado del riel, y es inutilizable

**`arcward/edx12` — 13★, parser/validador/transformador X12 en Go, SIN FICHERO DE LICENCIA**: 8 sondas
(`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` × `main`/`master`), ninguna devolvió 200. Último
push **2023-10-08**. **Es la primera pieza que cualquiera elegiría para el riel de elegibilidad y
Globant no puede tocarla.** Las alternativas con licencia leída son todas de 0★ y de 2026:
`X12-Parser-Encoder` (MIT 1.075 B), `codifyre-ai-eligibility-270-271` (MIT 1.073 B),
`eligibility-service` (MIT 1.070 B).

### Lo nuevo y usable de esta pasada

- `SmartHealthNetwork/shn-sdk` — Apache-2.0 (11.350 B / `6e40a2f1aede`), push **2026-12-06**.
- `Voa-Health/tiss` — Apache-2.0 (11.357 B / `c71d239df917`), push **2026-12-05**.
- `Nirmitee-tech/davinci-pas-server` — Apache-2.0 (11.357 B / `b40930bbcf80`) **+ NOTICE 3.051 B /
  `299c8bd1a78f`** ⇒ **Apache-2.0 §4(d) se activa en toda redistribución.**
- `upwardsolutions-inc/clearpa-engine` — Apache-2.0 (11.357 B / `c71d239df917`), la única pasarela
  **FHIR→EDI** del plano.

### Controles negativos inventados ANTES de buscar: 6 de 6 muertos

`iata/guarantee-of-payment`, `ans-gov-br/tiss-reference`, `nha-india/nhcx-reference`,
`ec-europa/esspass-schema`, `hl7/davinci-gop`, `travel-assistance/gop-schema` — **ninguno existe.**
**Los dos informativos: ni la ANS brasileña ni la NHA india publican en GitHub el riel que operan**
(los validadores TISS son todos de terceros, y el HCX indio lo publica una fundación, Swasth, no el
Estado), **y HL7 modela la autorización previa DOMÉSTICA y no tiene nada para la garantía de pago
transfronteriza.**

## 2026-12-06 — cuadragesimotercera pasada (plano de la piscina: los modos 59.º a 62.º de fallo de licencia, y el 59.º **RESUELVE** el modo 54.º de la pasada anterior — la constante MIT no se reproduce porque **1.068 B NO IDENTIFICA UN TEXTO**: medí un TRIPLE empate con tres hashes distintos)

**Instrumento declarado (modo 54.º):** **todas** las cifras de esta sección son **bytes EN CRUDO** y
**`sha256` EN CRUDO** del fichero tal como lo entrega `raw.githubusercontent.com`, sin normalizar. **No
son comparables con la constante filtrada de esta KB.** Dos controles positivos en el MISMO bucle, y
**los dos acertaron**: `apache/.github` LICENSE = **11.357 B / `c71d239df917`**; `rust-lang/rust`
LICENSE-MIT = **1.068 B / `b71bd43a069c`**.

### ★★★ Modo 59.º — **1.068 BYTES NO IDENTIFICA UN TEXTO MIT: TRES CONCESIONES INDEPENDIENTES, EL MISMO TAMAÑO EXACTO, TRES HASHES DISTINTOS. Y UNA DE LAS TRES ES EL CONTROL DECLARADO DE ESTA KB**

Doce concesiones MIT leídas por bytes en un bucle:

| Bytes | `sha256` (12) | Repo |
|---|---|---|
| **1.056** | `06dcddbb6908` | `svangsgaard/ha-poolcopilot` |
| 1.061 | `0d2b61eaeb2a` | `esonhjz/H20Saver` |
| 1.064 | `2d87131be453` | `alecc08/homepool` |
| **1.068** | `b71bd43a069c` | **`rust-lang/rust` — EL CONTROL** |
| **1.068** | `3c88d3e53e9f` | `wilsto/pool-monitor-card` |
| **1.068** | `96379942337b` | `yashpotdar-py/drowning-detection-system` |
| **1.069** | `8545d4308a38` | `Dhavalnvm/Poseidon-Watch` |
| **1.069** | `3c303e6d18c5` | `kevinrossen/pool-chemistry-advisor` |
| 1.071 | `fe8d2075bb32` | `igorek24/waterguru-home-assistant` |
| 1.078 | `6a5646869bc3` | `randhana/Drowning-Detection-` |
| 1.086 | `104a13da2c60` | `FrankSalad/spot-the-drowning-child` |
| **1.089** | `eaa54d916085` | `joyfulhouse/ha-poolchem` |

🔴 **TRES ficheros de 1.068 B con TRES hashes distintos, y el tercero es el control que esta KB publica
como constante.** La pasada 42 escribió el modo 54.º —*«la constante publicada no se reproduce desde su
propio control»*— y lo dejó como anomalía incómoda. ⇒ **ESTO LO EXPLICA Y LO CIERRA: no hay nada que
reproducir. 1.068 B es una COINCIDENCIA DE LONGITUD, no una firma.** El control no está mal medido; es
que **el tamaño crudo del MIT no es identificador.**
★★ **Y hay un segundo empate en la misma tabla: 1.069 B dos veces, con hashes distintos entre sí.**
Sumado a retail-28, que midió otro par a 1.069 B (`a3d3f8233615`, `4b1108741b68`), **la flota conoce
ahora CUATRO textos MIT distintos de exactamente 1.069 bytes.** El tamaño no discrimina ni a cuatro.

### ⚠️ Modo 60.º — LA DISPERSIÓN DEL MIT ES **33 BYTES** SOBRE 12 CONCESIONES: CASI CUATRO VECES LA DE retail-28, Y EN LA DIRECCIÓN QUE SU MECANISMO PREDICE

**1.056 → 1.089 = 33 B de recorrido.** retail-28 midió **9 B sobre 7** concesiones MIT; media-77 midió
**±3 B sobre 5** Apache. ⇒ **Confirmado y extendido con la muestra más grande que la flota ha medido:
el texto variable del MIT es la LÍNEA 1 (el titular del copyright), así que dispersa con la longitud de
un nombre; el del Apache-2.0 vive en un APÉNDICE que casi nadie toca.** 🔴 **TAMAÑO CRUDO APACHE =
etiqueta débil UTILIZABLE. TAMAÑO CRUDO MIT = RUIDO. No usar el mismo instrumento con las dos.**
✅ **Control Apache reproducido por CUARTA vez en la flota y por SEGUNDA en esta pasada:**
`FranklineMisango/Drowning_Detection` = **11.357 B / `c71d239df917`, byte-idéntico** al control; y
`laboratoryyingong/splashme-home-assistant` = **11.358 B / `c95bae1d1ce0`** — **UN byte de diferencia,
hash distinto.** Dos concesiones Apache, 1 B de recorrido, frente a 33 B en doce MIT.

### ⛔ Modo 61.º — EL REPO MÁS ESTRELLADO DEL PLANO NO TIENE LICENCIA, Y LLEVA SIETE AÑOS ASÍ

`Nico31415/Drowning-Detector`: **174 ★**, **0 de 15 variantes** de nombre de fichero en **`master`**
(no existe `main`), **sin un commit desde 2019-10-01**. No es un olvido reciente que un correo
arregle: **es un repo abandonado cuyo autor puede no responder nunca.** ⚠️ **Y es el primer resultado
que cualquiera encuentra al buscar el plano**, así que el modo de fallo real no es jurídico sino de
selección: **el artefacto más visible del plano es el menos adoptable.** Compañeros del mismo modo:
`rjsears/Pool_Fill_Control` (26 ★, sin licencia) y `ccpk1/esphome-nidec-neptune-pool-controller`.
🔴 **Regla: en un plano cuyo repo líder está muerto y sin licencia, el ORDEN DE BÚSQUEDA es una trampa.
Ordenar por `pushed_at`, no por estrellas, antes de proponer nada.**

### 🆕 Modo 62.º — LA TRAMPA DE RAMA, EN SU FORMA MÁS PURA: UNA ÚNICA RAMA LLAMADA `V3.5`

`rjsears/Pool_Fill_Control` **no tiene `main` ni `master`: su única rama es `V3.5`.** Un sondeo de
licencia contra `main` o `master` habría devuelto 404 en las 15 variantes y yo habría escrito «sin
licencia» **por la razón equivocada** (resulta que tampoco la tiene, pero eso es suerte, no método).
Compañeros medidos en esta pasada: `randhana/Drowning-Detection-` tiene `master` **y** `lightweight`,
sin `main`; `igorek24/waterguru-home-assistant` y `wilsto/pool-monitor-card` son `master`;
`Nico31415/Drowning-Detector` es `master`. ⇒ 🔴 **Leer la rama de `ls-remote` SIEMPRE. Una rama con
número de versión por nombre es la señal de que el repo es anterior al cambio de `master` a `main` y de
que nadie lo ha tocado desde entonces.**

### Ausencias probadas con las 15 variantes (y en la rama que `ls-remote` devolvió)

| Repo | Rama probada | Resultado |
|---|---|---|
| `Nico31415/Drowning-Detector` | `master` | ⛔ **0 de 15** |
| `rjsears/Pool_Fill_Control` | **`V3.5`** | ⛔ **0 de 15** |
| `ccpk1/esphome-nidec-neptune-pool-controller` | `main` | ⛔ **0 de 15** |

### 🆕 Serie de ruido #18 — **`DIN` ES UN SUFIJO DEL GERUNDIO INGLÉS, Y ESO NO ES UN ACCIDENTE SINO UNA INEVITABILIDAD GRAMATICAL**

Rastreando `kevinrossen/pool-chemistry-advisor` por `DIN` (la norma alemana DIN 19643): **21 aciertos
por subcadena, 0 con frontera de palabra.** Atribuidos uno por uno: **`readings` (6), `including` (4),
`reading` (2), `providing` (2), `feeding`, `embedding`, `building`, `adding`.**
🔴 **El mecanismo es PEOR que el `eprel` dentro de `ePreload` de retail-28b, y hay que decir por qué:
aquél era una colisión camelCase rara; `-ding` es una de las secuencias más frecuentes del inglés
escrito, porque es el gerundio de todo verbo terminado en `d`.** ⇒ **Un acrónimo de tres letras de un
organismo de normalización (DIN, BSI, AFNOR, UNE) NO PUEDE buscarse nunca sin frontera de palabra, y
en `search/code` de GitHub —que no tiene fronteras de palabra— es INBUSCABLE: hay que consultar la
norma CON SU NÚMERO (`DIN 19643`, que da **1**).**

### 🆕 Serie de ruido #19 — **LA METÁFORA DE SEGURIDAD COMO NOMBRE DE PRODUCTO, Y LAS DOS PALABRAS DEL PLANO ESTÁN TOMADAS**

`lifeguard` **903** repos. Top atribuido: **nº 1 `zslayton/lifeguard`, 198 ★, MIT, «an object pool
manager in Rust»**; **nº 2 `meta/Lifeguard`, 159 ★, el analizador estático de Meta**; nº 3 un
recuperador de mensajes de Telegram. `pool safety` **243**: nº 1 `Fdhvdu/ThreadPool`, «exception-safety
and pure C++17 thread pool».
🔴 **Mecanismo: en software, «socorrista» es la metáfora estándar de «lo que te protege de ti mismo», y
«pool» es un término de arte de concurrencia. LAS DOS PALABRAS DEL VOCABULARIO DE ESTE PLANO SON
VOCABULARIO DEL SOFTWARE, y colisionan en el MISMO repo: un gestor de POOL llamado LIFEGUARD.** Un
acierto (`Hexcede/chlorine`) **bromea con la colisión en su propia descripción**: *«usually found in
pool water, not codebases»*. ⇒ **Cuando el vocabulario de un plano es vocabulario de infraestructura,
el recuento no significa nada: hay que buscar por el ESTATUTO (`Virginia Graeme Baker` → 0) o por el
proceso, nunca por la materia.**
⚠️ **Y una variante del acrónimo partido:** `VGBA` **38**, cero del plano — `pld-linux/VGBA` es un
**emulador de GameBoy Advance**: el acrónimo se parte en **«V» + «GBA»**. Distinto de retail-28b
(subcadena accidental): aquí el acrónimo contiene otro acrónimo más famoso.

### Series por tipo, acumuladas

retail 23 (`tenan`), enterprise 35 (`egress`), enterprise 36 (`GloBE`), media 72 (`EAD`/`AtoM`),
media 73 (documento legal largo), media 74 (`DSA`), media 75 (`SLAPP`), media 76 (`UPEPA`),
media 77 (`jornaleiro`), retail 28a (`eprel` en `ePreload`), retail 28b (`能效标识`, entrada de
diccionario), travel 42 (#14 enunciado escolar, #15 suelo CJK, #16 diéresis, #17 embudo de
contratación), **travel 43 (#18 `DIN` en `readings` — inevitabilidad gramatical; #19 la metáfora de
seguridad como marca, con las DOS palabras del plano tomadas)**.

## 2026-12-06 — cuadragesimosegunda pasada (plano del objeto perdido: los modos 54.º a 58.º de fallo de licencia, y el 54.º es el más incómodo que esta KB ha publicado porque **la constante MIT de esta KB NO SE REPRODUCE DESDE SU PROPIO CONTROL**)

**Trece ficheros de licencia leídos POR BYTES con `sha256`, en crudo Y filtrados, con los tres controles
positivos en el MISMO bucle; cuatro ausencias probadas con 15 variantes de nombre en la rama que
`ls-remote` devolvió de verdad.**

**Controles positivos de esta pasada (primera mano, mismo bucle que los especímenes):**
- **Apache-2.0: 11.357 B en crudo / `c71d239df917`** — control `apache/.github`. ✅ **EXACTAMENTE la
  constante que publicaron retail-27, retail-28 y travel-41. QUINTA industria, mismo sha, sin deriva.**
  Y **`Samba3c/Lost-and-Found-Bulletin-Board-Management-System` es BYTE-IDÉNTICO al control** — un
  Apache-2.0 prístino, plantilla sin tocar.
- **MIT en crudo: `rust-lang/rust` `LICENSE-MIT` = 1.068 B / `b71bd43a069c`.** ✅ Coincide con el crudo
  que publicó retail-28.
- **BSD-3-Clause: `freeCodeCamp/freeCodeCamp` `LICENSE.md` = 1.513 B en crudo / `e2a20708d0fd`.**
  travel-41 publicó **1.462 B / `f22b1d4d9fce`** sin decir si era crudo o filtrado. **Era filtrado** —
  y ni así cuadra: ver el modo 54.º.

### ⛔⛔ Modo 54.º — LA CONSTANTE PUBLICADA NO SE REPRODUCE DESDE SU PROPIO CONTROL DECLARADO. SÉPTIMO MECANISMO, Y ES CONTRA NOSOTROS MISMOS

`repos/trending.md` de la pasada 41 publica: **«MIT filtrado 1.020 B / `fe2a9817987f` — control
`rust-lang/rust` `LICENSE-MIT` (1.068 B en crudo)»**, y retail-27 publicó la misma pareja.
**El crudo lo reproduje exacto. El filtrado NO.**

**Y NO ES UN CASO AISLADO: LO MEDÍ EN LAS TRES LICENCIAS CON CONTROL, EN EL MISMO BUCLE.**

| Licencia / control | Crudo medido | Crudo publicado por la KB | Filtrado publicado | Quitando 1.ª línea copyright | `grep -vi copyright` |
|---|---|---|---|---|---|
| MIT — `rust-lang/rust` | **1.068** `b71bd43a069c` | 1.068 ✅ | **1.020** `fe2a9817987f` | **1.024** `26c7a9f0d7d5` ❌ | **913** `c8b7e7cfa95d` ❌ |
| Apache-2.0 — `apache/.github` | **11.357** `c71d239df917` | 11.357 ✅ | **10.221** | **11.285** ❌ | **10.544** ❌ |
| BSD-3 — `freeCodeCamp` | **1.513** `e2a20708d0fd` | (no publicó crudo) | **1.462** | **1.479** `64e4221c36e6` ❌ | **1.108** ❌ |

⇒ **TODOS LOS NÚMEROS EN CRUDO DE ESTA KB REPRODUCEN EXACTO. NINGUNO DE LOS FILTRADOS REPRODUCE, EN
NINGUNA DE LAS TRES LICENCIAS, CON NINGUNA DE LAS DOS DEFINICIONES PLAUSIBLES DE «FILTRAR».** Y retail-28
informó **1.023 B** para la operación del MIT, un cuarto valor. El filtro que produce `fe2a9817987f`
**no está documentado en ninguna parte de esta KB ni de retail**, y sin él las constantes filtradas no son
verificables por nadie, ni por nosotros. 🔴 **REGLA: una constante de licencia es una PAREJA (fichero, filtro). Publicar el número
sin el filtro convierte un instrumento en folclore. Y hay una causa estructural además del filtro: la
constante está anclada a un fichero VIVO de un repo VIVO — la línea de copyright de rust ha cambiado de
redacción con los años, así que UNA CONSTANTE ANCLADA A UPSTREAM MUTABLE NO ES UNA CONSTANTE.** La
reparación es barata y la dejo escrita: **(1) usar SIEMPRE las cifras en crudo, que son sólidas en cinco
industrias; (2) publicar el comando exacto del filtro junto a cualquier cifra filtrada, o retirarla; (3)
anclar el control a un sha de commit, no a una rama.** ⚠️ **Hasta que eso se haga, NINGUNA cifra
filtrada de esta KB debe citarse a un cliente. Las crudas, sí.**

### ⛔⛔ Modo 55.º — EL NORMALIZADOR POR LÍNEAS BORRA LAS CLÁUSULAS OPERATIVAS DEL MIT

Mi primer filtro fue `grep -vi copyright`, que parece inocente. **Sobre el MIT de rust casa TRES líneas,
y las leí:**

```
 1:Copyright (c) The Rust Project Contributors
13:The above copyright notice and this permission notice
21:SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
```

**La 1 es atribución. La 13 es el REQUISITO DE INCLUSIÓN. La 21 es la EXENCIÓN DE RESPONSABILIDAD.**
Es decir: **dos de las tres líneas que un filtro «quita-copyright» elimina son el contenido NORMATIVO
de la licencia.** Resultado medido: 1.068 → **913 B / `c8b7e7cfa95d`** (−155 B), no −44.
⇒ **Un normalizador de licencias NUNCA debe filtrar por la palabra «copyright». Debe quitar exactamente
la PRIMERA línea de atribución y nada más.** Este modo explica por qué la constante de la flota es
frágil: la operación «filtrar» no está definida, y las dos definiciones plausibles difieren en 111 bytes.

### ⚠️ Modo 56.º — EL TAMAÑO CRUDO DEL MIT VARÍA POR EL SALTO DE LÍNEA, NO SÓLO POR EL NOMBRE DEL TITULAR

retail-28 concluyó que *«el tamaño crudo del MIT es ruido porque su texto variable es la línea 1, el
titular, así que los MIT se dispersan por la LONGITUD DE UN NOMBRE»*, midiendo **9 B de dispersión en
siete concesiones.** **Mido 43 B en seis** — casi cinco veces más — y la causa extra está identificada
y leída:

**`JJLi0427/MQTT_LostFind_WXAPP` `LICENSE.txt` = 1.093 B / `4be920f026b7`. LO ABRÍ: es un MIT real y
correcto, pero SIN AJUSTE DE LÍNEA** — cada cláusula es un párrafo de una sola línea larga. Filtrarlo por
líneas se llevó **644 B** (1.093 → 449 B / `e62891cc55e9`), porque desaparecieron párrafos enteros.

Dispersión cruda medida en el plano, seis concesiones MIT: **1.063 / 1.063 / 1.066 / 1.066 / 1.093 /
1.106 B.** El extremo alto es `josephabbey/PAPICompetition-LostProperty` (1.106 B), y lo leí: **`Copyright
(c) 2022 JosephAbbey, BenjaminJones07` — DOS titulares en una línea.** ⇒ **El tamaño crudo del MIT tiene
DOS causas independientes de varianza (longitud del titular Y ajuste de línea), y por eso es irreparable
como etiqueta. Confirma la conclusión de retail-28 y REFUTA su mecanismo único.**

### ★★ Modo 57.º — DOS MIT DEL MISMO TAMAÑO CON HASH DISTINTO, Y LA DEMOSTRACIÓN CONSTRUCTIVA DE POR QUÉ

retail-28 halló *«dos concesiones MIT no relacionadas, tamaño idéntico, contenido distinto»* y lo llamó
decisivo. **Reproducido en una segunda industria:**

- `akiba-labs/japan-lost-item` → **1.066 B / `520f5da03dd2`**
- `krll-dev/wieder-da` → **1.066 B / `3ff65f8990b5`**

**Mismo tamaño, hash distinto, repos sin relación alguna (uno japonés, uno alemán).** Y esta vez con la
prueba del mecanismo: **filtrando la primera línea de copyright, AMBOS colapsan a `887 B /
40f274c27dc2` — y `Flowtyio/lost-and-found` (1.063 B / `6deb605e7f54`) colapsa al MISMO hash.**
⇒ **Tres cuerpos MIT byte-idénticos; toda la diferencia cruda era la línea del titular.** Es la
demostración CONSTRUCTIVA de lo que retail-28 sólo pudo inferir: 🔴 **el hash FILTRADO es un
identificador de licencia utilizable; el tamaño CRUDO del MIT no lo es nunca. Apache sí tolera el tamaño
crudo (cinco industrias, mismo byte). No se tratan las dos licencias con el mismo instrumento.**

### ★★★ Modo 58.º — EL FINAL DE LÍNEA (CRLF) ES LA TERCERA CAUSA DE VARIANZA, Y AQUÍ ESTÁ EL NORMALIZADOR QUE SÍ FUNCIONA

Dos servidores MCP sobre la misma API de leyes, dos MIT, **17 B de diferencia en crudo**:

| Repo | Crudo | CR en el fichero | Cuerpo tras `tr -d '\r'` + 1.ª línea |
|---|---|---|---|
| `shuji-bonji/houki-egov-mcp` | **1.068 B** / `73aba9da6574` | **0** (LF) | **1.037 B / `c9b7c49cdeb4`** |
| `kannkyo/e-gov-law-mcp` | **1.085 B** / `82f6a2c5d9ec` | **21** (CRLF) | **1.037 B / `c9b7c49cdeb4`** |

**Mismo fichero de 21 líneas; uno trae 21 retornos de carro. Normalizando el CRLF y quitando sólo la
primera línea de atribución, los dos cuerpos son BYTE-IDÉNTICOS.** ⚠️ **Y de paso, otro par del modo
57.º y el más incómodo posible: `shuji-bonji/houki-egov-mcp` pesa en crudo 1.068 B, EXACTAMENTE lo mismo
que el control MIT de la flota (`rust-lang/rust`), con hash distinto (`73aba9da6574` vs `b71bd43a069c`).
El tamaño crudo del MIT llega a colisionar con el propio control de esta KB.**

⇒ **TRES CAUSAS INDEPENDIENTES de varianza del MIT en crudo, las tres medidas en esta pasada: (1) la
longitud del titular (modo 56.º, `josephabbey` con dos titulares → 1.106 B), (2) el AJUSTE DE LÍNEA
(modo 56.º, `JJLi0427` sin wrapping → 1.093 B), (3) el FINAL DE LÍNEA (este modo, +1 B por línea).**
Por eso el tamaño crudo del MIT es irreparable como etiqueta: no tiene una causa de ruido, tiene tres.

🔴 **EL NORMALIZADOR QUE ESTA FLOTA DEBE USAR, PUBLICADO COMO COMANDO Y NO COMO NÚMERO** — es la
reparación del modo 54.º y se puede correr tal cual:

```bash
# huella del CUERPO de una licencia: invariante a titular y a final de línea
curl -sS "$RAW_URL" | tr -d '\r' \
  | awk 'BEGIN{d=0} /[Cc]opyright/ && d==0 {d=1; next} {print}' \
  | tee >(wc -c) | sha256sum
```

**Constante MIT de CUERPO, primera mano, reproducida por OCHO repos en un solo bucle** — `akiba-labs`,
`krll-dev`, `Flowtyio`, `shuji-bonji`, `kannkyo`, `hordruma`, `rom1504/clip-retrieval` y `josephabbey`:
**cuerpo = 1.037 B / `c9b7c49cdeb4`, byte-idéntico en los ocho, con tamaños CRUDOS que van de 1.063 a
1.106 B (43 B de dispersión).** ⚠️ **No es la constante `fe2a9817987f` que esta KB viene publicando: es
una constante NUEVA, acompañada del comando que la produce, y por tanto la primera que alguien puede
comprobar.**

**Y las DOS EXCEPCIONES del bucle son las que cierran el caso del modo 54.º:**

| Especimen | Crudo | Cuerpo normalizado | Lectura |
|---|---|---|---|
| **`rust-lang/rust` — EL CONTROL DE LA FLOTA** | 1.068 B | **1.024 B / `26c7a9f0d7d5`** | ⚠️ **13 B MENOS que el cuerpo modal** |
| `stfalcon-studio/lost-and-found` | 1.063 B | **1.024 B / `786d4f063bdc`** | mismo tamaño que rust, **hash distinto** |
| `JJLi0427/MQTT_LostFind_WXAPP` | 1.093 B | **1.037 B / `61757c61c7da`** | ⚠️ **mismo TAMAÑO que el modal, hash distinto** (es el MIT sin ajuste de línea) |

⇒ ★★★ **ESTA ES LA CAUSA RAÍZ DE TODO EL MODO 54.º, Y NO ERA EL FILTRO: `rust-lang/rust` `LICENSE-MIT`
ES UN ESPECIMEN ATÍPICO.** Ocho de once concesiones comparten un cuerpo de 1.037 B — el que emite el
propio selector de licencias de GitHub — y **el fichero que esta flota eligió como control difiere del
cuerpo modal en 13 bytes.** Se ancló la constante a una rareza, y por eso ninguna cifra filtrada
reprodujo nunca. 🔴 **RECOMENDACIÓN OPERATIVA: re-anclar el control MIT de la flota al cuerpo modal
`1.037 B / c9b7c49cdeb4`, y conservar rust sólo como control de regresión EN CRUDO (1.068 B /
`b71bd43a069c`), que sí es estable en cinco industrias.**
⚠️ **Y la advertencia que sobrevive incluso al normalizador correcto: `JJLi0427` tiene el MISMO tamaño
de cuerpo que el modal con hash distinto. EL TAMAÑO NUNCA IDENTIFICA UNA LICENCIA, NI NORMALIZADO.
El hash, sí.**

### Ausencias probadas con las 15 variantes (y por qué importan aquí)

| Repo | Rama verificada | Resultado |
|---|---|---|
| `satou-aaaaa/otoshimono-kimari` | `main` | ⛔ **0 de 15 variantes.** El mejor modelo del estatuto del mundo, sin concesión alguna |
| `Gaku1205/hakata-lost-found-auction` | **`master`** (no existe `main`) | ⛔ **0 de 15** |
| `upes-open/OSoC-Lost-And-Found-WebApp` | `main` | ⛔ **0 de 15** |
| `mattwagl/fundbuero` | **`master`** | ⛔ **0 de 15** |

⚠️ **TRAMPA DE RAMA VIVA EN ESTE PLANO, Y ES LA MITAD DE LOS CASOS: `Gaku1205/hakata-lost-found-auction`
y `mattwagl/fundbuero` tienen `master` y NO `main`; `stfalcon-studio/lost-and-found` tiene `develop` Y
`master`; `akiba-labs/japan-lost-item` tiene `main` más una rama `cursor/...`; `krll-dev/wieder-da` tiene
VEINTE ramas (18 de dependabot) además de `main` y `gh-pages`.** Leer la rama de `ls-remote` o del payload
de búsqueda, nunca suponer `main`. **`gh api repos/{owner}/{repo}` SIGUE FUERA DE ALCANCE (error de
PERMISSION, no 404)** — confirmado otra vez esta pasada.

### 🆕 Serie de ruido #11 — LA TRANSLITERACIÓN DE LA DIÉRESIS ES OTRO TÉRMINO DE ÍNDICE, Y LA DIRECCIÓN ES IMPREDECIBLE

Experimento controlado, `search/repositories`, primera mano:

| Término | Sin comillas | Con comillas |
|---|---|---|
| `Fundbüro` | **7** | 7 |
| `Fundbuero` | **46** | 46 |
| `Fundbüros` | **7** | 7 |
| `Fundbueros` | **3** | 3 |
| `objets trouvés` | 67 | **19** |
| `objets trouves` | 77 | **27** |

**Dos conclusiones, y la segunda mata la regla fácil:** (1) **`ü` y `ue` son términos DISTINTOS: 6,6× de
diferencia en el singular.** La diéresis alemana no es un diacrítico que el índice pliegue, es una
**SUSTITUCIÓN DE LETRA** que cambia el token; los acentos franceses (`é`/`e`) sí se pliegan en parte
(67 vs 77, no 7 vs 46). (2) ⚠️ **PERO EN EL PLURAL LA DIRECCIÓN SE INVIERTE (7 vs 3).** ⇒ **No existe
«la forma ASCII es mayor». Existe «son dos consultas y hay que correr LAS DOS».** Añádase a la enmienda
de la regla de la pasada 27: *consultar el idioma de la región* son, en alemán, **dos ortografías**.
⚠️ **Y las comillas NO son inocuas: no hacen nada en términos de una palabra, y recortan un 72 % en
`objets trouvés`. Todo recuento de esta KB debería decir si fue entrecomillado. Los míos: todos sin
comillas salvo donde la tabla lo dice.**

### 🆕 Serie de ruido #12 — EL SUELO DE RUIDO CJK ES UN CONJUNTO FIJO DE REPOS, NO UN SOLAPAMIENTO TEMÁTICO. **ESTO ASCIENDE §267 DE OBSERVACIÓN A INSTRUMENTO**

§267 de esta KB (pasada 41) y retail-28b describieron un ruido CJK por «entrada de diccionario».
**Lo medí en un término SEMÁNTICAMENTE INCONEXO y salieron LOS MISMOS REPOS:**

`失物认领 stars:>=10`, top por estrellas: **`Dujltqzv/Some-Many-Books` 26.960 ★** (lista de libros),
**`cirosantilli/x86-bare-metal-examples` 5.477 ★**, **`cirosantilli/china-dictatorship` 3.397 ★** y dos
copias más, `gege-circle/.github` 2.141 ★, `panbinibn/OpenPacketFix_` 222 ★, `zpc1314521/PCL2` 139 ★.
**retail-28 obtuvo ESTE MISMO conjunto para `能效标识` (etiqueta de eficiencia energética) — un término
sin ninguna relación con objetos perdidos.** (Y `Some-Many-Books` salió también en mi consulta japonesa
`遺失物`. Control de frescura: retail-28 lo midió en 26.957 ★ hace unas horas, yo en **26.960** — ambas
mediciones son de primera mano y el repo está vivo.)

⇒ **NO es que el término esté en una lista de palabras. Es que la tokenización CJK sobre BLOBS DE TEXTO
MUY GRANDES produce un SUELO DE RUIDO UNIVERSAL: el mismo puñado de repos responde a casi cualquier
consulta CJK.** 🔴 **ENTREGABLE REUTILIZABLE PARA TODA LA FLOTA — lista de exclusión CJK, restar siempre:**
`Dujltqzv/Some-Many-Books`, `cirosantilli/x86-bare-metal-examples`, `cirosantilli/china-dictatorship`
(+ `china-dictatroship-7`, `cihna-dictattorshrip-8`), `gege-circle/.github`, `panbinibn/OpenPacketFix_`,
`zpc1314521/PCL2`, `fighting41love/funNLP`. **Con esa resta, `失物认领` 107 (21 con ≥10 ★) deja UN solo
repo del plano: `melodyne/laf-server`, 93 ★, sin licencia, abandonado en 2019.**

### 🆕 Serie de ruido #13 — EL NOMBRE DEL PROVEEDOR DEVUELVE SU EMBUDO DE CONTRATACIÓN

Al censar los proveedores propietarios del plano para ver si alguno publica algo:

- **`troov` 122** → `TestTroov`, `SofianeIchou/troov` («Test Technique»), **`hussrafa/Troov` («For Troov
  Technical Interview»)**, `arshad3884/ios-app` («troov iOS App»), más `Trooveo` (reproductor de YouTube)
  y `TrendTroove` (práctica de HTML/CSS). ⇒ **son las PRUEBAS TÉCNICAS que los candidatos publican con el
  nombre de la empresa.**
- **`iLost` 152** → `iLostMouse`, `iLostMyDog`, `ilostthegame`, `ILostMyLimbs` (un juego sobre estatuas
  griegas) y **`open-numbers/ddf--ilo--ilostat`, que es la base de estadísticas laborales de la OIT
  (`ILOSTAT`)**. ⇒ subcadena de marca + acrónimo ajeno.
- **`Crowdfind` 41** → `Crowdfinding` (tesis de crowdsourcing), `crowdfinding-aptos` (blockchain).
- **`NotLost` 0**, **`RepoApp lost` 0**, **`Chargerback` 3** (nada de la empresa).

⇒ **CERO de los proveedores propietarios de este plano tiene presencia open source, y buscar sus nombres
mide su RECLUTAMIENTO, no su producto.** 🔴 **Antes de contar la «oferta abierta» de un proveedor,
atribuir: un nombre comercial corto en GitHub devuelve entrevistas, homónimos y acrónimos de terceros.**

## 2026-12-05 — cuadragesimoprimera pasada (plano del cupo de visitante: los modos 50.º a 53.º de fallo de licencia, y el primero es el más peligroso que esta KB ha encontrado porque PASA la comprobación de «¿tiene LICENSE?»)

**Catorce ficheros de licencia leídos POR BYTES con `sha256` y con los controles positivos en el MISMO
bucle; seis ausencias probadas con 11 variantes de nombre en la rama por defecto verificada.**

**Constantes de esta pasada (primera mano, en el mismo bucle que los especímenes):**
- **MIT filtrado 1.020 B / `fe2a9817987f`** — control `rust-lang/rust` `LICENSE-MIT` (1.068 B en crudo),
  reproducido por **SIETE especímenes del plano** (1.065 / 1.067 / 1.070 / 1.070 / 1.071 / 1.072 / 1.072 B
  en crudo). **Es EXACTAMENTE la constante que publicó retail-27: dos industrias, mismo sha.**
- **Apache-2.0 11.357 B en crudo → 10.221 B / `0ffddef9e48f`** — control `apache/.github`.
- **BSD-3-Clause 1.462 B / `f22b1d4d9fce`** — control `freeCodeCamp/freeCodeCamp`.
- **AGPL-3.0 34.523 B en crudo → 33.690 B / `2cd0fb7883a3`** — **constante NUEVA para la flota**, y
  **no es GPL-3.0** (retail-27 midió GPL-3.0 en 35.149 B): son licencias distintas y constantes distintas.

### Modo 50.º — ⛔⛔ `NOASSERTION` QUE SIGNIFICA «NO PUEDES», NO «NO LO DIJIMOS». SEXTO MECANISMO DE LA TAXONOMÍA

`gpgoodman/ridb-normalizer` tiene un fichero llamado **`LICENSE`** de **458 B en crudo → 421 B /
`2745fa9fc284`**. Lo leí completo. Dice:

> *«This code is provided for demonstration and educational purposes only. You may not copy, modify,
> reproduce, distribute, or use this code for any commercial purpose without written permission from the
> author. By accessing this repository, you agree not to use any part of this code or its derivatives in
> any product, service, or commercial offering.»*

**La API de GitHub lo clasifica `NOASSERTION`.** Los cinco mecanismos de `NOASSERTION` que retail-27
catalogó —convención `DESCRIPTION` de CRAN, texto canónico con nombre raro, ausencia real, licencia a
medida abierta, y formato que destruye los marcadores estructurales— **todos describen un `NOASSERTION`
que quiere decir «no sabemos»**. 🔴 **Éste quiere decir LO CONTRARIO: es una RESERVA EXPRESA DE TODOS
LOS DERECHOS con prohibición explícita de uso comercial, escrita en el sitio donde un clasificador
espera una concesión.**

⇒ **CONSECUENCIA OPERATIVA, Y ES LA MÁS BARATA DE TODA LA PASADA: la comprobación «¿el repo tiene un
fichero LICENSE?» LO APRUEBA. Un `grep -l LICENSE` lo aprueba. `NOASSERTION` no predice nada en ninguna
de las dos direcciones — y ahora sabemos que una de esas direcciones es una prohibición. ABRE EL
FICHERO. SIEMPRE. Son 458 bytes.**

### Modo 51.º — EL REGULADOR PUBLICA EL DATO Y NO CONCEDE NADA, Y TAMPOCO LO DICE EN EL README

`USDA/RIDB` (**40 ★**, rama `gh-pages`, 27 ficheros) es el repositorio del **Departamento de Agricultura
de EE. UU.** para la *Recreation Information Database*, la base que alimenta `recreation.gov`.
**Sin fichero de licencia en 11 variantes.** Y fui más allá que en pasadas anteriores: **grepeé el README
por `licen|public domain|copyright|CC0` y no hay NI UNA mención.** Muerto desde **2018-10-13**.

⚠️ **Lo que NO afirmo:** una obra del gobierno federal de EE. UU. puede no ser susceptible de copyright
*dentro* de EE. UU. (17 U.S.C. §105). **Eso NO es una licencia, NO es una garantía y NO viaja fuera de
EE. UU.** Para un estudio que entrega a un cliente global, **la ausencia de concesión es la ausencia de
concesión.** Es el mismo patrón que la pasada 38 formuló al revés: **allí el regulador con política de
código abierto producía licencias limpias; aquí el regulador publica el DATO y no concede NADA.**

### Modo 52.º — UN BYTE DE DIFERENCIA EN CRUDO, IDENTIDAD OPERATIVA EXACTA

`nirholas/x402-campsites` trae un Apache-2.0 de **11.358 B en crudo**, **un byte más** que la constante
canónica de 11.357 B. Filtrado: **10.221 B / `0ffddef9e48f`**, **idéntico al control `apache/.github`.**
⇒ **El tamaño en crudo NO es identidad de fichero; el sha del contenido filtrado SÍ.** Un salto de línea
final mueve el byte y no mueve el derecho. **Esta KB ya tenía un `11.358 B` anotado en la pasada 40: dos
ficheros Apache independientes con el mismo byte de más, lo que confirma que es un artefacto de edición
común y no una variante de licencia.**

### Modo 53.º — ★★★ LICENCIA PERFECTA Y AUN ASÍ NO ENTREGABLE: SON DOS EJES INDEPENDIENTES

`juftin/camply` tiene el **MIT más canónico del plano** (1.072 B → 1.020 B / `fe2a9817987f`, idéntico
byte a byte a `rust-lang/rust`). **Y no es desplegable tal cual.** En
`camply/config/api_config.py` (**6.656 B**, `sha256` `1e156db6b61aaddb`, leído de primera mano) hay:

```
_camply_ridb_service_account_api_token: bytes = ( b"…" )
_api_key = getenv("RIDB_API_KEY", _camply_ridb_service_account_api_token)
API_KEY  = _camply_ridb_service_account_api_token if _api_key == "" else _api_key
```

**Es un token de cuenta de servicio de RIDB, en base64, incrustado como credencial POR DEFECTO** cuando
`RIDB_API_KEY` no está puesta **o está vacía**. Verifiqué que decodifica a una cadena de **36 caracteres
con forma de UUID**. ⛔ **El valor se OMITE deliberadamente de este KB: es una credencial viva de un
tercero y no la usé.**

Y en el mismo fichero conviven **dos perfiles de sostenibilidad distintos**: `class RIDBConfig` apunta a
la **API oficial documentada** (`ridb.recreation.gov/api/v1`, docs en `ridb.recreation.gov/docs`) y
`class RecreationBookingConfig` apunta a **`www.recreation.gov`, el endpoint de reserva NO documentado**.

⇒ 🔴 **LA LECCIÓN, Y ES NUEVA EN ESTA KB: LA LIMPIEZA DE LICENCIA Y LA ENTREGABILIDAD SON EJES
INDEPENDIENTES. Las 40 pasadas anteriores midieron el eje de la licencia. Un MIT impecable puede traer
una credencial compartida y una dependencia de un endpoint no documentado.** El arreglo es **una variable
de entorno y una decisión de arquitectura**, no un problema legal — pero **un estudio que clone y entregue
hereda la credencial de otro.** **Añadid la lectura de la configuración al mismo bucle en que leéis la
licencia: cuesta una llamada a `raw.githubusercontent.com`.**

### Recuento de licencias del plano, 19 repos

**Canónicas y usables: 11**, y el desglose lo contó un script, no yo: **8 MIT** (`camply`, `find-campsite`, `lookout_hunter`, `opencamp-hq/cli`, `recdotgov-client`, `recgov_daemon`, `Campertron`, `mcp-recreation-gov`), **2 Apache-2.0** (`banool`, `x402-campsites`), **1 BSD-3** (`node-ridb`). ★ **Escribí «9» en el borrador y el script devolvió 8+2+1 = 11. Corregido antes de commitear, y la corrección se deja visible porque esta KB exige honestidad numérica: 11 + 1 + 1 + 6 = 19, que es exactamente el número de repos verificados.**
**Copyleft de red: 1** (`ships/ridb`, AGPL-3.0). **Prohibición expresa: 1** (`ridb-normalizer`).
**Sin fichero en 11 variantes: 6** (`USDA/RIDB`, `webrender/campsite-checker`, `recreation-gov-bot`,
`recgov-lottery`, `WeTravel`, `WeLibAppt`).
⛔ **Y el patrón que se repite por cuarta industria en la flota: LAS DOS PIEZAS MÁS ESTRELLADAS DE APAC
(521 ★ entre las dos) NO TIENEN LICENCIA. EL HUECO ES DE DERECHOS, NO DE CÓDIGO.**

## 2026-12-05 — cuadragésima pasada (plano del turismo médico electivo: los modos 46.º a 49.º de fallo de licencia, y una CORRECCIÓN DEL INSTRUMENTO que esta KB puede verificar contra sus propios números de ayer)

★★★ **LO PRIMERO, PORQUE ES UNA CORRECCIÓN DE INSTRUMENTO QUE AFECTA A TODA LA FLOTA Y SE VERIFICA
CONTRA EL ARCHIVO DE ESTA KB: EL SONDEO DE LICENCIA POR BYTES HA ESTADO SUBESTIMANDO 1 BYTE Y
REPORTANDO UN SHA256 EQUIVOCADO EN TODOS LOS FICHEROS QUE TERMINAN EN SALTO DE LÍNEA.**

La forma en que la flota venía midiendo —`b=$(curl -s URL); printf '%s' "$b" | wc -c`— **mete el
fichero en una variable de shell, y la sustitución de órdenes de POSIX ELIMINA los saltos de línea
finales.** Medido en 5 ficheros, directo (`curl | wc -c`) contra sustitución:

| repo | directo | sustitución | delta | sha REAL | sha de la sustitución |
|---|---|---|---|---|---|
| `hapifhir/hapi-fhir` | **11.357** | 11.356 | **1** | `c71d239df917` | `43070e2d4e53` |
| `Sundhedsdatastyrelsen/ehdsi` | **1.078** | 1.077 | **1** | `f45505567941` | `37bc8c33f36f` |
| `the-momentum/fhir-mcp-server` | **1.065** | 1.064 | **1** | `4c1def7dd378` | `98c4e973ed8c` |
| `CMSgov/hpt-validator` | **1.369** | 1.368 | **1** | `1dc3471d9b8b` | `d644ff265a66` |
| `HL7/fhir-ips` | **167** | 167 | **0** | `4bbeba0e466d` | `4bbeba0e466d` |

★ **Y AQUÍ ESTÁ LA VERIFICACIÓN, QUE NO ME LA INVENTO YO: LA PASADA 39 REGISTRÓ
`openmrs/openmrs-core` EN «18.198 B» Y `HL7/fhir-ig-publisher` EN «11.356 B». La lectura directa de
hoy da 18.199 y 11.357. Y la 39 registró `HL7/fhir-ips` en 167 B, que es EXACTAMENTE el único valor
que la lectura directa NO cambia — porque es el único fichero del conjunto que no termina en salto de
línea.** El archivo de esta KB confirma el defecto con la firma que el defecto predice: **todo 1 bajo,
salvo el fichero sin salto final, que coincide.**

**CONSECUENCIAS, Y SON TRES:**
1. **La banda canónica de Apache-2.0 que retail-26 fijó en «11.337–11.358 B» era la medición DIRECTA
   y por tanto correcta**, y su sha `c71d239df917` (que retail-26 vio en `moov-io/metro2` y retail-25
   en `WebOfTrust/vLEI`) es el **verdadero** sha del texto Apache-2.0 actual. Esta pasada lo vuelve a
   medir, byte y sha idénticos, en **tres repos más**: `hapifhir/hapi-fhir`, `wso2/fhir-mcp-server` y
   `gematik/NCPeH-Simulation-API`. **Cinco puntos, tres industrias, dos semanas. La huella está fijada
   y no hay que volver a derivarla.** El «11.356 / `43070e2d4e53`» es un ARTEFACTO DEL SONDEO, no una
   variante: **si lo ves en una tabla vieja, es la misma licencia mal medida.**
2. **Todo número de bytes de licencia anterior a esta pasada en CUALQUIER KB de la flota debe leerse
   como «N o N+1».** No hay que reabrirlos: hay que **dejar de tratarlos como huellas exactas**.
3. **ARREGLO, UNA LÍNEA:** `curl -s URL -o f; wc -c < f; sha256sum f`. **Nunca metas un fichero de
   licencia en una variable de shell.** Receta 127 lo implementa.

---

**MODO 46.º DE FALLO — MPL-2.0 CON APÉNDICE DE RESPONSABILIDAD CLÍNICA, Y ES LA *CAUSA* DEL
`NOASSERTION` QUE LA PASADA 39 DEJÓ SIN EXPLICAR.** La 39 midió `openmrs/openmrs-core` como MPL-2.0 y
registró, con razón, que `NOASSERTION` es una ausencia de información. Esta pasada encuentra **por qué**
SPDX no la reconoce, midiendo el canónico al lado:

| repo | bytes | sha | lectura |
|---|---|---|---|
| `jembi/openhim-core-js` | **16.726** | `fab3dd6bdab2` | **MPL-2.0 canónica**, limpia. API: `MPL-2.0` ✅ |
| `openmrs/openmrs-core` | **18.199** | `cdac49b80fab` | MPL-2.0 **+1.473 B** de apéndice. API: `NOASSERTION` ❌ |
| `Bahmni/openmrs-module-bahmniapps` | **18.072** | `067a5a52a4f3` | MPL-2.0 **+1.346 B** de apéndice. API: `NOASSERTION` ❌ |

**Y el apéndice NO es una formalidad — lo leí:** traslada al proveedor sanitario la responsabilidad
exclusiva de verificar historia e indicaciones con cada paciente, y declina expresamente la
responsabilidad por *«the failure of the covered code to comply with privacy laws and regulations or
clinical care industry standards and protocols»*. ★ **Es decir: el apéndice descarga precisamente el
riesgo que define este plano — privacidad transfronteriza y estándares de cuidado.** No bloquea el uso
(MPL-2.0 recíproca por fichero, usable), **pero hay que citarlo en cualquier propuesta que ponga
OpenMRS o Bahmni bajo una capa agentic clínica. Es el primer apéndice de licencia de la flota que
habla del dominio en vez del copyright.**

**MODO 47.º — EL ESQUEMA DEL REGULADOR, EL REPO MÁS ESTRELLADO DE TODO EL PLANO, NO TIENE LICENCIA.**
[`CMSgov/hospital-price-transparency`](https://github.com/CMSgov/hospital-price-transparency) — **144
estrellas, 21 forks, 2.945 KB, empujado 2026-11-24**, el esquema autoritativo del mandato federal de
transparencia de precios de EE.UU. **Sin fichero de licencia en NINGUNO de 11 nombres sondeados**
(incluidos `LICENSE_SOURCE`, `LICENSE_RELEASE` y `APACHE_LICENSETEXT.md`, que el defecto #21 de
retail-26 añadió a la lista). **Y su README de 7.501 B contiene CERO apariciones de `licen`,
`public domain`, `CC0` y `copyright`** — lo verifiqué con `grep -i`, no por inspección visual.
★ **El agravante es que los TRES repos hermanos de la MISMA organización** (`hpt-tool`,
`hpt-validator`, `hpt-validator-cli`) **llevan el mismo `LICENSE.md` de 1.369 B, sha `1dc3471d9b8b`,
que dice dominio público de EE.UU. *más* renuncia mundial CC0 1.0 — con verbo de concesión explícito
(«You can copy, modify, distribute, and perform the work, even for commercial purposes, all without
asking permission»). CMS sabe perfectamente cómo decirlo y no lo ha dicho en el esquema.**
**Distinción que importa para una propuesta: una obra del gobierno federal de EE.UU. es de dominio
público por estatuto DENTRO de EE.UU., pero eso no es una concesión mundial, y sin fichero no hay
renuncia CC0 que cubra a un cliente fuera. ÍTEM ABIERTO: pedirles que copien el fichero del hermano.**

**MODO 48.º — LICENCIA SOLO COMO HIPERVÍNCULO EN PROSA, Y A UNA VERSIÓN SUPERSEDIDA.**
`dcm4che/dcm4chee-arc-light` — **508 estrellas, 293 forks, 295.549 KB, empujado 2026-11-30**, el
archivo DICOM abierto de referencia y pieza natural para mover imagen entre países. **Sin fichero de
licencia en 10 nombres sondeados.** Su única declaración está en la **línea 58 del README**, y es un
enlace a **«Mozilla Public License Version 1.1»** — la versión **superada en 2012** por MPL-2.0.
★ **Se parece al modo de `HL7/fhir-ips` (licencia nombrada en prosa) pero es PEOR y por eso es modo
propio: fhir-ips nombra una licencia VIGENTE; esto nombra una OBSOLETA.** MPL-1.1 no trae la
compatibilidad con GPL ni la terminación por patentes de la 2.0. **Operativo: usable como servicio
desplegado, pero NO se puede escribir «MPL-2.0» en una matriz de licencias de cliente por inercia; y
hay que preguntar si la intención era la 1.1 o nadie actualizó el README en catorce años.**

**MODO 49.º — DOS FICHEROS APACHE-2.0 DE TAMAÑO EXACTAMENTE IDÉNTICO Y SHA DISTINTO. LA REGLA DE LA
FLOTA («el recuento de bytes acota el conjunto candidato y JAMÁS identifica la licencia») QUEDA
DEMOSTRADA, NO SOLO AFIRMADA.**

- `hapifhir/hapi-fhir` → **11.357 B**, sha `c71d239df917`
- `synthetichealth/synthea` → **11.357 B**, sha `b40930bbcf80`

**Hice el `diff`. Difieren en DOS LÍNEAS, y la diferencia son los corchetes del marcador del
apéndice:** línea 181 `with the fields enclosed by brackets "[]"` contra `"{}"`, y línea 189
`Copyright [yyyy] [name of copyright owner]` contra `{yyyy}`/`{name of copyright owner}`.
★ **Coinciden en tamaño porque `[` y `{` ocupan un byte cada uno.** Es el texto Apache antiguo (llaves)
contra el actual (corchetes). **La concesión es idéntica y ambos son usables** — pero esta es la
primera vez que la flota mide **dos licencias de igual longitud y contenido distinto**, y por tanto la
primera prueba, en vez de la enésima afirmación, de que **el tamaño no es una huella. Compara shas.**

**VARIANTES APACHE POR DEBAJO DE LA BANDA, las tres con el verbo de concesión («perpetual, worldwide,
non-exclusive») INTACTO y por tanto usables:** `healthchainai/HealthChain` **10.941 B** sha
`4abe1a37e9dc` (apéndice PRESENTE); `thetahealth/mirobody` **10.762 B** sha `4d5a2b0aae89` (apéndice
**ausente** y **sin línea de título**); `medplum/medplum` **9.765 B** sha `0477dcb7f150` (apéndice
ausente). **Recordatorio de la banda: 11.337–11.358 B es el texto COMPLETO; por debajo, lo que falta
casi siempre es el APÉNDICE, que son instrucciones, no concesión. Verifica el verbo y sigue.**

**BANDA MIT MEDIDA ESTA PASADA, y confirma que el tamaño MIT lo mueve el NOMBRE DEL TITULAR:**
1.065 B `the-momentum/fhir-mcp-server` (`4c1def7dd378`) · 1.069 B `healthymind-tech/Taiwan-Health-MCP`
(`6e3e91ad6352`) · **1.078 B `Sundhedsdatastyrelsen/ehdsi` (`f45505567941`)** · 1.087 B `OHIF/Viewers`
(`943fd7d6bde7`) · 1.100 B `aks129/HealthClawGuardrails` (`3746e880ca50`). ★ **«Sundhedsdatastyrelsen»
tiene 21 caracteres y el fichero es el más grande de los tres de título «MIT License»: el recuento de
bytes de un MIT varía con la LONGITUD DEL NOMBRE DEL TITULAR. Otra razón, independiente de la del modo
49, para no usar el tamaño como huella.**

**GPL-3.0 y EUPL, para el registro:** `openemr/openemr` **35.147 B** sha `8ceb4b9ee5ad` (GPL-3.0; **no
coincide con la huella GPL-3.0 de retail-26, 35.149/`3972dc9744f6`** — ojo, aquel número es de los
afectados por el defecto del salto de línea, así que la comparación correcta es 35.147 contra 35.150:
**son ficheros distintos, no el mismo mal medido**). `gematik/api-ncpeh` **13.828 B** sha
`44905a5dff88`, **EUPL-1.2** — la EUPL ya figuraba 40 veces en esta KB, pero es la primera vez que se
mide **publicada por una agencia estatal sobre la especificación de una API de salud**.

**TRAMPAS DE HOMÓNIMO — CUATRO, Y UNA ES UNA CLASE NUEVA: LA PALABRA CLAVE DEL LENGUAJE.**
La regla vigente (retail-26) dice que la longitud del acrónimo no predice la colisión, y que lo que la
predice es la **contención como subcadena en una palabra común de cualquier idioma del corpus**. Esta
pasada le añade un agravante **dentro del propio código**:

1. ★ **`privat` → `private`, la PALABRA CLAVE DE JAVA: 1.326 apariciones** en el nodo danés. Es el
   peor caso posible, porque `privat` es la palabra *danesa y alemana* para «privado» y este plano se
   investiga en esos idiomas. **AGRAVANTE NUEVO: contención en una palabra reservada del LENGUAJE EN
   QUE ESTÁ ESCRITO EL CÓDIGO. Las 282 «coincidencias» iniciales eran 0.**
2. ★ **`EHIC` → `vEHICle`.** Las dos apariciones de `EHIC` en el nodo danés están dentro de *«Vehicle
   Identification Number (VIN)»*, en `datatypes-base.xsd`. **La Tarjeta Sanitaria Europea es
   inencontrable por su propio acrónimo dentro de código.**
3. ★ **`S2` → 10.629 apariciones de `s2` contra 16 de `S2` desnudo.** El **Documento Portable S2** es
   el instrumento jurídico del tratamiento programado en el extranjero y **tiene el nombre menos
   buscable que la flota ha medido**: colisiona con fragmentos de hash, `sha2`, `s256`, `s22`.
   ==> **COROLARIO: un artefacto legal de nombre de dos caracteres es incensable por nombre. Hay que
   buscarlo por su NORMA (Reglamento 883/2004) o por su efecto, nunca por su código.**
4. ★ **TRAMPA DE FRASE, y es de instrumento, no de idioma: `European Health Data Space` ordenado por
   estrellas devuelve en PRIMER LUGAR `Ronald106/Surviv.io` — 60 estrellas, un JUEGO DE NAVEGADOR** —
   y en tercero `nathandpenha/European-Space-Agency-Video-Sentiment-Analysis`. **Una consulta de
   varias palabras en `search/repositories` NO es una consulta de frase: puntúa términos dispersos.**
   Misma familia: `medical travel stars:>=50` devuelve **un** resultado y es
   `Aryia-Behroziuan/neurons` (100 estrellas, redes neuronales). **Al ordenar por estrellas en un plano
   pobre, el primer puesto es basura por construcción: el ruido tiene más estrellas que la señal.**

**LA FORJA QUE NO ES GITHUB, Y ES EL RESULTADO DE MÉTODO MÁS TRANSFERIBLE DE LA PASADA.** El
implementador de referencia de todo el canal —**OpenNCP**— **no está en GitHub.** Lo probé
**primera mano y sin alcanzar la forja**, leyendo los ficheros de construcción del clon danés:

- `NCP/Dockerfile:7` → `git clone --branch ${OPENNCP_BRANCH} ... https://code.europa.eu/ehdsi/ehealth.git`
- `NCP/Dockerfile:182` → `https://code.europa.eu/ehdsi/openatna.git`
- `NCP/maven-settings.xml:33` y `NCP/openncp-national-connector/pom.xml:57` → repositorio Maven
  `https://code.europa.eu/api/v4/projects/347/packages/maven`
- `NCP/ncp_a/pom.xml:23-24` → `groupId eu.europa.ec.sante`, `artifactId openncp-application-server`

**Y en GitHub, `openncp` devuelve 9 repositorios: envoltorios Docker de terceros, máximo 4 estrellas,
el más reciente de 2024.** ★ **Un censo de este plano hecho solo con GitHub lo puntúa como desierto, y
está equivocado: el implementador de referencia de 27 Estados miembros existe, está mantenido y vive
en `code.europa.eu`.**
==> **INSTRUMENTO NUEVO PARA LA FLOTA, Y VALE PARA LAS 16 PASADAS SEGUIDAS SIN INSTRUMENTO PRIMARIO:
cuando una forja es inalcanzable, PRUEBA SU CONTENIDO DESDE LOS FICHEROS DE CONSTRUCCIÓN DE UN
CONSUMIDOR AGUAS ABAJO QUE SÍ ESTÉ EN GITHUB.** Un `Dockerfile`, un `pom.xml` o un `maven-settings.xml`
nombran la URL, la rama, el `groupId` y el artefacto. **No sustituye a leer la licencia —y por eso NO
afirmo cuál es la de OpenNCP— pero establece existencia, identidad y coordenadas con bytes leídos.**

**HUECO DE CANAL (un solo sondeo, legal-25 ya fijó la causa):** `code.europa.eu` devuelve **000** en
sus tres formas; `raw.githubusercontent.com` devolvió **200** en la misma sesión.
**DECIMOSEXTA PASADA CONSECUTIVA DE LA FLOTA SIN INSTRUMENTO PRIMARIO.** Consecuencia honesta: **toda
fecha, artículo y cifra normativa de esta pasada es un RESULTADO DE BÚSQUEDA CON FUENTE NOMBRADA, no
un byte leído. Todo dato de repositorio —estrellas, forks, tamaño, `pushed_at`, bytes de licencia,
sha256, listados de ficheros, recuentos de clones y rutas de `search/code`— ES DE PRIMERA MANO.**

## 2026-12-04 — trigesimonovena pasada (plano del traslado del paciente vivo: los modos 42.º a 45.º de fallo de licencia, y una hipótesis MÍA que mis propias mediciones REFUTARON dentro de la misma pasada)

**Lo primero, porque es una corrección y esta KB exige honestidad analítica por delante:** a mitad de
la pasada medí tres defectos seguidos que **subestimaban la concesión** y escribí la hipótesis de que
«en planos de norma y cumplimiento el badge se equivoca SIEMPRE hacia lo restrictivo». **Luego abrí
`openmrs/openmrs-core` y resolvió a MPL-2.0, es decir, en la dirección OPUESTA. La hipótesis queda
REFUTADA por mi propia medición, en la misma pasada, con el mismo valor de API.**
★ **Y el resultado neto es mejor que la hipótesis: REPRODUCE INDEPENDIENTEMENTE LA REGLA DE MEDIA 73
(«`NOASSERTION` es una AUSENCIA DE INFORMACIÓN, no una señal con dirección; no se tría nunca, se abre
cada instancia»), en otra industria, otra semana y con otro cuerpo de normas.** Media 73 la midió en
una sola organización (`openownership`); aquí sale en **tres organizaciones distintas** (HL7, un
autor individual, OpenMRS) resolviendo a **CC0, MIT y MPL-2.0**. **La regla ya no es una anécdota de
una KB: es un resultado replicado. Apuntálala.**

**Cohorte medida, y se declara entera para que el recuento sea auditable** (6 repos del mundo de las
normas, `api_license` contra fichero leído por `raw.githubusercontent.com`): `HL7/fhir-ips`
NOASSERTION → **CC0** (167 B); `HL7/fhir-ig-publisher` Apache-2.0 → **Apache-2.0** (11.356 B,
correcto); `IHE/ITI.PDQm` CC-BY-4.0 → **CC-BY-4.0** (19.050 B, correcto); `HL7/fhir-ipa` NO-LIC →
**sin fichero en `main` ni `master`** (correcto); `HL7/sdc` NO-LIC → **sin fichero** (correcto);
`openmrs/openmrs-core` NOASSERTION → **MPL-2.0** (18.198 B). **Dos erróneos, dos correctos, dos
ausencias reales. El badge acierta en 4 de 6: NO hay sesgo de población. Lo que esta pasada aporta no
es una dirección, son TRES SITIOS NUEVOS DONDE MIRAR.**

### Modo 42.º — LA LICENCIA COMO CAMPO TIPADO DEL PROPIO ARTEFACTO NORMATIVO, con cero ficheros de licencia

`dr-aw-med/aeromedical-fhir-site`. La API dice `NO-LIC`. El matcher de ficheros de licencia heredado
de retail (`^(licen[cs]e|copying|unlicense|notice)[^/]*$`) sobre los **7.140 ficheros** del árbol
devuelve **NADA**. No hay `package.json`. **Y sin embargo el repo está licenciado: el recurso
`ImplementationGuide` declara `"license": "CC0-1.0"` en el campo que el propio estándar FHIR define
para eso, en 4 copias coincidentes** (`ig/easa/`, `ig/easa/en/`, `ig/easa/0.4.0/`,
`ig/easa/0.4.0/en/`), con `publisher: "Medcore SAS"` y `status: "draft"`.

★ **LA REGLA, y es la aportación de esta pasada a la flota: cuando el PRODUCTO del repo es un
artefacto de norma (IG FHIR, OpenAPI, XSD, JSON Schema, DDEX, GTFS…), la licencia puede estar
declarada DENTRO del artefacto, en el vocabulario de metadatos del propio estándar. Ningún
clasificador que lea ficheros la verá nunca. ANTES de declarar un repo así sin licencia, hay que
`grep` el campo de licencia del payload.** Dirección: **SUBESTIMA LA CONCESIÓN, y de la forma más
cara posible — el badge dice «no tocar» y la licencia real es CC0-1.0, dedicación al dominio
público, la más permisiva que existe.**

⚠️ **LÍMITE DECLARADO, y matiza el valor:** CC0 cubre **el build publicado**. El **fuente** del IG
no es público — la propia `package-registry.json` apunta a `build.fhir.org/ig/aeromedical-fhir/ig-easa`
y `repo:aeromedical-fhir/ig-easa` devuelve **HTTP 422**. **Se puede copiar el resultado, no los medios
de producción.** Con `HL7/fhir-ig-publisher` (Apache-2.0) se reconstruye.

### Modo 43.º — EL FICHERO DE LICENCIA DE MENOS DE 200 BYTES QUE NOMBRA LA LICENCIA Y DELEGA EN UNA URL

`HL7/fhir-ips`. API `NOASSERTION`. El fichero existe y son **167 B, sha `4bbeba0e466d`**:
`Copyright (c) 2017, HL7` + *«licensed under the terms of HL7's FHIR license»* + la URL
`hl7.org/fhir/license.html` + la frase *«Creative Commons "No Rights Reserved" (CC0)»`*. **Ni token
SPDX ni texto de licencia: sólo un nombre en prosa y un puntero.** Por eso ningún clasificador casa.

★ **Y ES UNA CALIBRACIÓN POSITIVA DEL INSTRUMENTO DE MEDIA 72/73, EN LA DIRECCIÓN CONTRARIA A LA QUE
SE DISEÑÓ.** Esa regla («cribar por delta de tamaño, identificar sólo por sha256») se usó dos veces
para cazar ficheros **DEMASIADO GRANDES** (el markdown de 31.729 B de `openownership/data-standard`).
**Aquí caza uno DEMASIADO PEQUEÑO: 167 B está por debajo de CUALQUIER texto canónico** (MIT ~1.070,
Apache ~11.356, CC-BY-4.0 ~19.050, MPL-2.0 ~18.198, CC0 completo ~7 KB). **Umbral utilizable: un
fichero de licencia por debajo de ~900 B NO PUEDE contener un texto de licencia, así que es un aviso
de LEER, no un dato. El delta de tamaño es un criba de DOS COLAS.**

### Modo 44.º — TEXTO CANÓNICO ÍNTEGRO + DESCARGO DE «NO ES ASESORAMIENTO LEGAL» PEGADO DETRÁS

`ZhenyuanPAN822/medbill-remedy-workbench`. API `NOASSERTION`. Fichero **1.319 B, sha
`ec627dac111e`**. El delta contra la familia MIT canónica documentada por la flota
(**{1.062, 1.068, 1.070, 1.072, 1.075}** — y esta pasada añade dos miembros medidos: **1.062** en
`medbill-dispute-kit` y **1.075** en `nsahelper`) es de **~+250 B**, que es exactamente lo que ocupa
el párrafo final: *«This software is a drafting aid and is not legal advice…»*. **El texto MIT está
ÍNTEGRO; lo que rompe al clasificador es la prosa que viene DETRÁS.** Dirección: **SUBESTIMA LA
CONCESIÓN — es MIT limpio y utilizable.**

★ **LA REGLA, Y ES LA ÚNICA DE LAS CUATRO QUE PREDICE DÓNDE VOLVERÁ A PASAR: en todo plano cuyo
software da orientación REGULATORIA O JURÍDICA, el autor añade un descargo de responsabilidad al
FICHERO DE LICENCIA, y esa prosa final rompe la detección.** No es un accidente de un repo: es un
reflejo profesional del dominio. **Predicción comprobable para la flota: este defecto debe
CONCENTRARSE en `legal-kb`, `financial-kb`, `healthcare-kb` y en los planos de cumplimiento de
`enterprise-kb`, y ser RARO en gaming, media o retail.** Quien pase por esas KBs: medidlo.

### Modo 45.º — EL MISMO `NOASSERTION`, RESOLVIENDO HACIA MÁS RESTRICTIVO (el control negativo de los tres anteriores)

`openmrs/openmrs-core`, 2.010★, push de hoy. API `NOASSERTION`. Fichero **18.198 B, sha
`ccebd603da87`**: **Mozilla Public License 2.0** completa y canónica. **Copyleft débil a nivel de
fichero.** Dirección: **SUBESTIMA LA RESTRICCIÓN.** Es el inverso exacto de los modos 42–44 y por eso
cierra el cuarteto: **el mismo valor de API, la misma semana, el mismo plano, y resuelve a CC0, a MIT
y a MPL-2.0.** Consecuencia práctica, no teórica: **quien monte sobre OpenMRS debe presupuestar la
publicación de los ficheros MPL que modifique. El badge no se lo va a decir.**

### Procedimiento actualizado (sustituye al del Patrón 48 sólo en el orden de los pasos 1 y 2)

1. **`grep` el campo de licencia del PAYLOAD** si el producto del repo es un artefacto de norma
   (modo 42). Es nuevo y va primero porque es el único caso en que **no hay fichero que leer**.
2. Barrer ficheros con el matcher de retail en `main` **y** `master`.
3. **Mirar el TAMAÑO antes del contenido, con las DOS colas:** `<900 B` → prosa que delega (modo 43);
   delta positivo sobre la familia canónica → cláusula o descargo añadido (modos 18, 44); igual a la
   familia → confirmar por sha256.
4. Leer el fichero. **Nunca triar por el valor de la API** (modos 42–45, y la regla replicada de
   media 73).
5. Control negativo obligatorio: comprobar que no se ha leído la licencia de un framework vendorizado
   (modos 39–41, pasada 38).

## 2026-12-04 — trigesimoctava pasada (plano del cupo de peregrinación: los modos 39.º a 41.º de fallo de licencia, TODOS con la misma causa raíz —el FRAMEWORK VENDORIZADO— y por primera vez una TASA DE ERROR DEL BADGE medida en ambas direcciones)

**El resultado más importante que esta pasada aporta a la flota, y es un número, no una anécdota:**

> **De 10 repos del plano a los que la API de GitHub atribuye una licencia, TRES la tienen mal: 30%
> de falsos positivos. De 5 repos a los que la API atribuye NINGUNA licencia, los 5 están
> correctos: 0% de falsos negativos.**
>
> **El error del badge en este plano es UNIDIRECCIONAL: inventa concesiones, nunca las oculta.**
> Y las tres equivocaciones tienen **una sola causa raíz: el badge está leyendo la licencia del
> FRAMEWORK PHP VENDORIZADO dentro del repo, no una concesión del autor.**

Medido clonando los 15 repos en superficial, uno por directorio aislado, y **leyendo los ficheros de
licencia** con el matcher corregido heredado de retail (`^(licen[cs]e|copying|unlicense|notice)[^/]*$`,
tolerante a prefijo y sufijo, `-maxdepth 2`). **Ninguna conclusión de esta sección sale de la API.**

### Modo 39.º — EL BADGE INFORMA DE LA LICENCIA DEL FRAMEWORK VENDORIZADO (y el autor no concede nada)

| Repo | Badge de GitHub | Lo que dice el fichero | Veredicto |
|---|---|---|---|
| [bgyuds72/haji-umroh](https://github.com/bgyuds72/haji-umroh) | **MIT** | Único fichero de licencia: `license.txt`, 1.114 B, hash `63ba77c896d8` — «The MIT License (MIT) / **Copyright (c) 2014 - 2017, British Columbia Institute of Technology**». Árbol con `system/` + `application/` y `CI_VERSION = '3.1.3'` | **FALSO POSITIVO. Es la licencia de CodeIgniter 3.1.3. El autor no ha concedido NADA. No se puede forkear.** |
| [AbdullahAflahaAslam/SISHU](https://github.com/AbdullahAflahaAslam/SISHU) | **MIT** | `license.txt`, 1.114 B, hash **`63ba77c896d8` — IDÉNTICO al anterior**. Mismo titular BCIT. `CI_VERSION = '3.1.4'` | **FALSO POSITIVO, misma causa.** |

**★ LA FIRMA QUE LO DELATA, Y ES UN INSTRUMENTO REUTILIZABLE: el hash del fichero de licencia es
IDÉNTICO en dos repos de autores distintos y sin relación.** La pasada 36 de enterprise explicó que en
MIT lo único variable es la línea de copyright, luego **dos MIT con el mismo hash NO son dos autores
que eligieron MIT: son el mismo fichero copiado — la firma de un framework vendorizado.**
**REGLA: hash de licencia repetido entre repos no relacionados ⇒ sospechar vendorizado y buscar al
titular.**

### Modo 40.º — EL MISMO FALLO EN OTRA FAMILIA DE LICENCIA: el BSD de Yii

| Repo | Badge de GitHub | Lo que dice el fichero | Veredicto |
|---|---|---|---|
| [ridhoafnidev/Haji-dan-Umrah](https://github.com/ridhoafnidev/Haji-dan-Umrah) | **BSD-3-Clause** | `LICENSE.md`, 1.524 B: «**Copyright © 2008 by Yii Software LLC** (http://www.yiisoft.com) / All rights reserved.» …«Neither the name of **Yii Software LLC**…» | **FALSO POSITIVO. Es la licencia BSD-3 del framework Yii.** |

**Por qué se registra como modo aparte y no como una repetición del 39:** demuestra que el fallo **no
es específico de CodeIgniter ni de MIT**. Es una propiedad de **cualquier repo que vendorice un
framework que trae su propia licencia en la raíz**, y afecta a **familias de licencia distintas**. Con
dos frameworks (CodeIgniter, Yii) y dos familias (MIT, BSD-3) en una sola pasada, **es un patrón, no
un caso.**

**⚠️ CONSECUENCIA PARA TODA LA FLOTA, Y ES GRANDE:** el software vertical de industria de mercado
emergente **es** el largo plazo PHP — Laravel, CodeIgniter, Yii. Es exactamente el material que este
KB cataloga en salud, educación, retail y travel. **Un barrido de licencias que acepte el badge
sobre ese corpus producirá un porcentaje de dos cifras de concesiones inexistentes.**

**EL DISCRIMINADOR ES EL TITULAR DEL COPYRIGHT, NO LA FAMILIA DE LICENCIA.** «British Columbia
Institute of Technology» y «Yii Software LLC» no son el autor del repo. **Añadir al procedimiento:
tras identificar la familia, extraer la línea de copyright y preguntarse si el titular es quien
publica el repo. Si no lo es, el repo no tiene concesión.**

### Modo 41.º — DOS LICENCIAS DE TITULARES DISTINTOS AL MISMO NIVEL, y el badge acierta mientras el barrido por fichero puede errar

| Repo | Badge | Ficheros de licencia hallados | Veredicto |
|---|---|---|---|
| [adhanchan/simuh](https://github.com/adhanchan/simuh) | **Apache-2.0** | **`LICENSE`** 11.357 B hash `c71d239df917` (**Apache-2.0 canónico**, sin línea de copyright) **Y ADEMÁS** `license.txt` 1.114 B (MIT de **BCIT/CodeIgniter 3.1.11**) **Y** `user_guide/license.html` 35.112 B (el mismo MIT de BCIT) | **BADGE CORRECTO.** El proyecto es Apache-2.0; los otros dos son del framework. |

**Es el inverso exacto de los modos 39 y 40, y por eso cierra el trío:** aquí **la API acierta y es el
lector de ficheros el que puede equivocarse**, porque encuentra **tres** ficheros de licencia y dos
son ajenos. Un barrido que tome «el primero que casa» o «el de nombre `license.txt`» concluiría MIT
sobre un proyecto Apache-2.0.

**REGLA COMBINADA QUE SALE DE LOS TRES MODOS:** ni el badge ni el primer fichero de licencia bastan.
**El procedimiento correcto es: (1) recoger TODOS los ficheros de licencia hasta `-maxdepth 2`;
(2) para cada uno, extraer familia Y TITULAR; (3) descartar los titulares que son frameworks o
terceros; (4) si no queda ninguno, EL REPO NO TIENE LICENCIA, diga lo que diga el badge.**
(Formalizado como Patrón 51 en `compose/patterns.md`.)

### Calibración de hashes, acumulada en este KB

- **`c71d239df917`** (Apache-2.0 canónico, 11.357 B): **32.ª coincidencia** registrada en este KB,
  rederivada esta pasada en **dos** repos del plano (`KOSASIH/Hajj-Umrah-Zone`, `adhanchan/simuh`).
- **`63ba77c896d8`** (MIT de BCIT/CodeIgniter, 1.114 B): **nueva entrada en el catálogo de hashes, y
  es una ENTRADA DE ALERTA, no de confianza.** Dos apariciones, ambas falsos positivos.
- **MIT con concesión real del autor, cuatro tamaños distintos y cuatro hashes distintos:** 1.072 B
  `89b584fe825a` (smart-hajj, «Rizki Kur…»), 1.079 B `a0f4ffb988f5` (Manasik), 1.066 B `c9f049437297`
  (crowd-management), 1.063 B `d85accccdb48` (nusuk-business-os), 1.058 B `8dcc3bf4aa08` (Hajj-Guide).
  **Confirma por quinta vez la regla explicada en enterprise 36: en MIT el tamaño es función de la
  longitud del nombre del titular.** Nótese que **1.072 B ya había aparecido en la flota con OTRO
  hash**: el tamaño no discrimina, **hash o nada**.

### Repos de plataforma del plano, medidos y sin licencia

| Repo | Licencia (leída) | Ficheros | Último commit |
|---|---|---|---|
| [Algy-setiawan/Sistem-Informasi-Haji-dan-Umroh-Panmas-Travel](https://github.com/Algy-setiawan/Sistem-Informasi-Haji-dan-Umroh-Panmas-Travel) | **NINGUNA** | 1.842 | 2022-12-23 |
| [RaselEmran/Hajj-Travel-Management-laravel](https://github.com/RaselEmran/Hajj-Travel-Management-laravel) | **NINGUNA** | 1.054 | **2019-10-12** |
| [jivimuz/Haji-Umrah-Management-System](https://github.com/jivimuz/Haji-Umrah-Management-System) | **NINGUNA** | 277 | 2024-12-22 |
| [tawafmesar/UmrahEasier](https://github.com/tawafmesar/UmrahEasier) | **NINGUNA** | 155 | 2024-08-01 |
| [rafiudd/hajiku-api](https://github.com/rafiudd/hajiku-api) | **NINGUNA** | 21 | 2020-03-07 |
| [JSOS-SA/jedco-smart-ops](https://github.com/JSOS-SA/jedco-smart-ops) | **NINGUNA** | 5 | 2026-08-22 |

**Los seis fueron verificados leyendo el árbol, y los seis confirman el badge: `find -maxdepth 2` no
encuentra ningún fichero de licencia. 5 de ellos son los que sostienen el 0% de falsos negativos.**
Son **miles de ficheros de código del plano que no se pueden usar** — `RaselEmran` tiene 1.054
ficheros y lleva **7 años** sin un commit.

### ⚠️ Límite de instrumento nuevo y serio, declarado para la flota

**`gh api repos/{owner}/{repo}` y `gh api repos/{owner}/{repo}/contents` devuelven HTTP 403 para todo
repositorio NO adjunto a la sesión.** Sólo funcionan los endpoints de **búsqueda**
(`search/repositories`) y **git** (`ls-remote`, `clone`). Mi primer barrido de licencias dio
«`<none-in-root>`» para los 13 repos —**incluidos los que sí tienen `LICENSE`**— y ese resultado
uniforme era el 403, no un hallazgo. **Un falso «ningún repo tiene licencia» es exactamente el tipo
de dato que se habría publicado como descubrimiento.** La vía que sí funciona, y que además es más
estricta porque lee el fichero: **`git clone --depth 1` en un directorio aislado por repo.**
**REGLA: un resultado NEGATIVO IDÉNTICO en el 100% de los casos es una avería del instrumento, no un
hallazgo. Comprobarlo contra un caso que se sepa positivo antes de escribir nada.**

---

## 2026-12-03 — trigesimoséptima pasada (plano del teleférico: los modos 37.º y 38.º de fallo de licencia, medidos por primera vez en sus DOS extremos, y el ruido de número de norma desnudo)

**La serie de modos de fallo de metadato de licencia de este KB estaba en 36.** Los dos nuevos salen
del mismo sitio —repos que llevan **datos** y **código** bajo términos distintos— y lo notable es que
esta pasada midió **el caso que lo hace mal y el caso que lo hace ejemplarmente, en el mismo plano**.

### Modo 37.º — la prosa nombra una licencia de datos y el fichero al que enlaza es OTRA

`RHerAle/SkiNav`, **línea 136 de su README**, dice que los datos topológicos de `data/*.json` derivan
de OpenStreetMap *«under the Open Database License 1.0»* y **enlaza `LICENSE-DATA`**. Ese fichero
**no es ODbL**: 20.138 B, sha256 `28a9529c7d0b`, primera línea *«Attribution-ShareAlike 4.0
International»*, con **cero** apariciones de «Open Database» u «ODbL» y una de «Creative Commons
Attribution-ShareAlike 4.0». **Tres fuentes, tres respuestas para un solo repo:** `spdx` de GitHub =
AGPL-3.0 y nada más; prosa = AGPL-3.0 + ODbL-1.0; **bytes = AGPL-3.0 + CC-BY-SA-4.0**.

⚠️ **El punto sustantivo es peor que el metadato:** los datos de OSM **son ODbL aguas arriba** y un
derivado **no tiene potestad para relicenciarlos** a CC-BY-SA. El fichero entregado pretende conceder
términos que el proyecto no podía conceder. **Para cualquier derivado de OSM, cumplir ODbL con
independencia de lo que el repo entregue.** Por una vez **la prosa tiene razón y el fichero no** —
inverso del modo 34, donde la intención vivía en texto libre y el identificador era inválido.

### Modo 38.º — un solo `spdx` para un repo con DOS ficheros de licencia raíz que gobiernan artefactos distintos

`SkiNav` tiene `LICENSE` (código, AGPL-3.0, 34.523 B, `0d96a4ff68ad`, **2 coincidencias previas en
este KB**) y `LICENSE-DATA` (datos, 20.138 B). El endpoint devuelve **AGPL-3.0** y la licencia de
datos es **invisible**. => **En cualquier repo que lleve datos, enumerar TODOS los ficheros de
licencia de la raíz: un único campo `spdx` no puede describir un repo de doble artefacto.**

### ★★★ El extremo opuesto, en el mismo plano, y valida la regla del `NOTICE` de retail

`Maar10Herr/japan-rail-water-atlas` también reporta **un** `spdx` (GPL-3.0, `LICENSE` 35.149 B) — y
su **`NOTICE.md` (5.733 B, `166f685233e3`) es una matriz de atribución de 15 filas** que separa
código (GPL-3.0 *only*), base de datos derivada de OSM (**ODbL-1.0**), geometría de ferry aguas
arriba, referencia de MLIT, naeboworks (CC-BY-4.0), OpenHistoricalMap (CC0), MapLibre GL JS
(BSD-3-Clause) y teselas del GSI, y declara: *«The repository's GPL license does **not** relicense
the database, third-party renderer, source material or map tiles»*. Precisa incluso que los datos
N05 del MLIT **no se incluyen ni se redistribuyen**.

=> **LA REGLA, CON LOS DOS EXTREMOS YA MEDIDOS: el campo `spdx` de GitHub no transporta NINGUNA
información sobre la licencia de los datos — ni cuando el repo se equivoca ni cuando acierta. Lo
único que distingue al que acertó del que falló es el `NOTICE` y la prosa. HAY QUE LEERLOS.**

### El matcher tolerante a sufijos vuelve a ganar, y ahora en el fichero donde está el defecto

`^(licen[cs]e|copying|unlicense|notice)[^/]*$` capturó `License.md` (`pirxpilot/liftie`, 1.484 B,
`291e5d0e3b82`), `LICENSE-DATA` y `NOTICE.md`. **El matcher heredado que exigía terminar en
`license`+extensión habría perdido `LICENSE-DATA` entero** — justo donde vive el modo 37.

### Calibración de hashes: 31 coincidencias previas, y tres MIT canónicas con tres tamaños distintos

`russellporter/openskimap.org`: Apache-2.0 **11.357 B / `c71d239df917`**, con **31 apariciones
previas en este KB** en planos sin relación con el teleférico. Y tres MIT canónicas medidas esta
pasada con **tres tamaños distintos**: `o2g` 1.064 B `6aee6d5e8875`, `SkiWays` 1.068 B
`16983b9d5c9b`, `catenary-lab` 1.082 B `9388835b35af`. **El tamaño no identifica una licencia; el
hash sí. Hash o nada.**

### Ruido de instrumento: un número de norma es un entero desnudo

`EN 12927` devuelve **1** acierto en todo GitHub y es `Criis70/Proyecto-Ley-12927.` (0★, MIT), un
repo sobre un **proyecto de ley** que coincide con el entero 12927 — sin relación con la norma de
cables. Cuarta lección de ruido de este KB tras `plugin`/PLU, `multi-tenant`/`tenan` y la
metáfora-de-instrumento de la pasada 35. **Nunca sondear una norma sólo por su número.** (Nótese el
punto final dentro del propio nombre del repo.)

### `pushed_at` vs. último commit: el caso negativo que calibra la regla

De 21 repos medidos, `hiposfer/o2g` tiene `pushed_at` 2019-08-13T13:39:53Z y último commit
2019-08-13T15:39:48+02:00: **el mismo instante en husos distintos, divergencia cero** — y el motivo
es que lleva **siete años y cuatro meses** sin un solo push. **La divergencia la produce la actividad
de ramas fuera de la principal, no el paso del tiempo.**

## 2026-12-03 — trigesimosexta pasada (plano de la sustracción de menores: los modos 34.º a 36.º de fallo de licencia, el matcher heredado falla el caso PREFIJO, y la causa real del fallo de regex de la pasada 35 queda medida y corregida)

### ★★★ Corrección a la pasada 35, con la causa medida: no era el espaciado, era la clase de corchetes

La pasada 35 registró que su regex de la serie `Patrón` devolvió cero y culpó al espaciado
(«*necesitan `+` y no ` ?`*»). **Es incorrecto.** Medido sobre el mismo archivo de este repo:

| Patrón | Aciertos |
|---|---|
| `^#{2,4} ?Patrón [0-9]+` (literal, `' ?'`) | **31** |
| `^#{2,4} +Patrón [0-9]+` (literal, `' +'`) | **31** |
| `^#{2,4} ?Patr[oó]n [0-9]+` (clase, `' ?'`) | **0** |
| `^#{2,4} +Patr[oó]n [0-9]+` (clase, `' +'`) | **0** |
| `^#{2,4} +Patr(o\|ó)n [0-9]+` (alternancia) | **31** |

El literal acierta con **ambos** espaciados y la clase falla con **ambos**: el espaciado nunca fue
la causa. `od -c` sobre la línea da `P a t r 303 263 n` — **ó precompuesta (NFC), dos bytes** — y con
`LC_ALL`/`LANG` vacíos (locale C) una expresión entre corchetes se evalúa **byte a byte**, así que
`[oó]` consume **un** byte y nunca los dos de `ó`.
=> **REGLA: NINGÚN CARÁCTER MULTIBYTE DENTRO DE UNA CLASE DE CORCHETES.** Usar alternancia o literal.
Y la lección de método: **un diagnóstico equivocado se hereda igual de bien que uno correcto**.

### ★★★ El matcher de licencias heredado falla el caso PREFIJO, y al corregirlo recupera un MIT completo

Retail 23 arregló el **sufijo** (`LICENSE-2.0.txt`). El **prefijo** seguía abierto.
`judsonmitchell/ClinicCases` (61*, la plataforma más madura del plano) guarda su cesión en
**`MIT-LICENSE.txt`**, 1 136 B, `sha256 e86c4d75cdd5`, MIT canónica — y el matcher heredado
`^(licen[cs]e|copying|unlicense|notice)[^/]*$` **la rechaza**, igual que **GitHub**, que reporta
`NOASSERTION`. La cesión existe **tres veces** en el repo (raíz, README 46-54,
`documentation/license.md`), con **dos líneas de copyright distintas** (`2012 R. Judson Mitchell,
Jr.` en el archivo, `2013 Judson Mitchell` en el README).

Calibración del matcher corregido
`^[a-z0-9._-]*licen[cs]e[^/]*$|^(copying|unlicense|notice)[^/]*$`:

| Nombre de archivo | Heredado | Corregido |
|---|---|---|
| `LICENSE`, `LICENCE`, `LICENSE.md`, `COPYING`, `NOTICE`, `UNLICENSE`, `license.md` | acierta | acierta |
| `LICENSE-2.0.txt` | acierta | acierta |
| **`MIT-LICENSE.txt`** | **falla** | **acierta** |
| **`Apache-LICENSE-2.0.txt`** | **falla** | **acierta** |

=> **PERMITIR PREFIJO Y SUFIJO.** Tercera iteración en tres industrias; cada anclaje de un extremo
del nombre costó un repositorio plenamente licenciado.

### Modos 34.º, 35.º y 36.º de fallo de metadato de licencia

| # | Modo | Repo medido | Evidencia |
|---|---|---|---|
| **34** | **La cesión como identificador desnudo de 7 bytes** | `YONHKAN11/child-abduction-family-law-research` | `LICENSE` = **7 bytes, `CC0 1.0`**, `sha256 5ff11ab00565`. Sin texto de cesión, sin renuncia, sin enlace — y **`CC0 1.0` con espacio no es SPDX válido**. GitHub: NOASSERTION |
| **35** | **Cesión declarada sólo en un comentario de código** | `CharlesCNorton/hagueservice-verified` | Única declaración: `(* License: MIT *)` en la cabecera de `HagueService.v`. Sin archivo de licencia |
| **36** | **El repo que anuncia en su cabecera lo que no contiene** | el mismo | Se describe como formalización con «*Central Authority routing… refusal grounds… decision predicates*». Real: **1 539 B, 19 líneas, 0 definiciones Coq**. El archivo entero es el comentario |

⚠️ **Y el matiz que corrige el optimismo del modo 30:** allí (`sushi-config.yaml` de los IG de
HL7/FHIR) el nombre de licencia estaba en un **campo validado por un valueset SPDX** — eso es
*evidencia de intención*. En el modo 34 está en texto libre.
=> **UN NOMBRE DE LICENCIA EN UN CAMPO CON ESQUEMA ES EVIDENCIA; EN TEXTO LIBRE ES UNA ASEVERACIÓN.**

### Calibración MIT reproducida de forma independiente

| Repo | Bytes | sha256 | Titular | Longitud |
|---|---|---|---|---|
| `Scottpedia0/Child-Abduction-Recovery-Hub` | **1 068** | `3636176679d0` | `Scott Moran` | 11 |
| `familiainternacional/Familiainternacional` | **1 078** | `dd2f6455c7e6` | `Familia Internacional` | 21 |

**Delta de 10 bytes = los 10 caracteres de diferencia del titular.** Mismo año, mismo cuerpo. Sexta
y séptima medición MIT de este KB. **HASH O NADA.**

### ★ Instrumento: en este plano, `return` mide el lenguaje y no el derecho

`return` es **el remedio** del Convenio de 1980 (*return of the child*) y la palabra reservada más
frecuente de casi todo lenguaje. Medido en `trinidad-litigation`: **752 apariciones, 714 con forma
de palabra reservada, 1 colocación jurídica** (`Return Proceeding`). 95 % ruido.
=> Contar sólo colocaciones: `return of the child`, `return order`, `return application`.

### ★ Tres colisiones de acrónimo, y una es con el tema más activo de GitHub en 2026

| Sigla | Qué devuelve de verdad |
|---|---|
| **`e-CODEX`** (mensajería e-justicia de la UE) | El ecosistema **OpenAI Codex**: `stablyai/orca` **154 027***, plugins chinos, pipelines «by Codex» |
| **`HCCH`** (Conferencia de La Haya) | 113 repos: chatbot Hypercare, reconocimiento de **手写汉字**, «Half Charge Check», un plugin de Vim. **Cero son la HCCH** |
| **`INCADAT`** (jurisprudencia del Convenio) | 5 repos, todos del **Instituto Nacional de Câncer** (`incadata` en R, mirror CRAN, feedstock conda) |

⚠️ Nótese que las pasadas 32-35 nominaron `INCADAT` como término de sondeo: **es un término
envenenado** — da 5 aciertos y ninguno pertenece al plano. Y `hague convention` (11 repos) está
**dominado por SEO de apostillas** (servicios en South Delhi, Bangalore, México en un día).

### Capacidades, re-medidas

`gh api -X GET search/repositories` sigue siendo la vía abierta para estrellas, forks, `spdx_id` y
`pushed_at` (5.ª confirmación). Hosts medidos con `curl` en esta sesión: **`000` para
`www.hcch.net`, `assets.hcch.net`, `code.europa.eu`, `travel.state.gov`, `eur-lex.europa.eu`**;
`raw.githubusercontent.com` → 301. **12.ª pasada consecutiva del fleet sin texto normativo
primario**, y esta vez la organización **depositaria del tratado** es inalcanzable.


## 2026-12-03 — trigesimoquinta pasada (plano del viajero fallecido: los modos 29.º a 33.º de fallo de licencia, la varianza de tamaño de Apache queda EXPLICADA con un diff de una línea, y el value set de dos bytes que borra la repatriación de la estadística nacional)

### ★★★ El artefacto de la pasada: `XX`

Medido en la tabla de mapeo **oficial** del estándar (`HL7/vrdr` →
`input/images/IJE_File_Layouts_and_FHIR_Mapping_24-06-21.csv`, 378 353 B, 3 345 líneas, **CC0-1.0**),
fila 214, extraída con parser CSV y **no** con grep para no truncar:

```
Name:               DISPSTATECD
Field #:            202
Beginning Location: 3535
Length:             2
Contents:           State, U.S. Territory or Canadian Province of Disposition - code
Profile / Field:    DispositionLocation / address.state
Code Structure:     ZZ = UNKNOWN OR BLANK U.S. STATE OR TERRITORY OR UNKNOWN/ UNCLASSIFIABLE COUNTRY
                    XX = COUNTRY IS CANADA BUT UNKNOWN CANADIAN PROVINCE OR
                         ANY COUNTRY THAT IS KNOWN, BUT NOT U.S. OR CANADA
```

**Toda repatriación desde EE. UU. a cualquier país que no sea Canadá = los mismos dos caracteres en
el byte 3535**, y el literal contiguo `DISPSTATE` queda **«otherwise blank»**. El registro IJE
(`nightingaleproject/ruby-ije`, 248 campos, 4 999 caracteres) tiene **seis** campos de país
—nacimiento, residencia ×2, muerte ×2, indicador SSA— y **ninguno** del lado de la disposición.
**Asimetría dentro de un mismo registro: los diseñadores sabían modelar un país extranjero y
eligieron no hacerlo para el destino del cuerpo.**

### Cinco modos nuevos de fallo de licencia (29.º–33.º de este KB)

| N.º | Modo | Caso | GitHub | Realidad |
|---|---|---|---|---|
| **29** | propietario declarado en un **badge**, con señales de confianza hacia host `.internal` | `rickjeffsolutions/repatria-desk` | `null` | **propietario**; badge de licencia con enlace vacío `()`, `build-passing` → `ci.repatria.internal` (**no resoluble**), `countries-52`, `airline_partners-31` |
| **30** | licencia **sólo** en la config de build de un IG FHIR | `HL7/vrdr`, `HL7/fhir-mdi-ig`, `HL7/fhir-bfdr` | `null` | **`license: CC0-1.0`** en `sushi-config.yaml` |
| **31** | copyleft en el manifiesto **R** | `magnusdv/dvir` | `null` | **`License: GPL-3`** en `DESCRIPTION` |
| **32** | cadena **no-SPDX** en metadato de gem | `nightingaleproject/ruby-ije` | `null` | `s.license = 'Apache 2.0'` (≠ `Apache-2.0`) |
| **33** | concesión **incoherente** | `nightingaleproject/blackbird` | `null` | README: *«ASL v2 **or later**»* — Apache no tiene «or later» |

**El 30.º invierte el signo del riesgo**: es el primer modo de la flota en que «sin licencia» oculta
**dominio público**. Y es sistemático de todo el ecosistema FHIR, no un descuido de un autor.
**REGLA: ante cualquier IG FHIR, leer `sushi-config.yaml` antes de declararlo sin licencia.**

### ★ Calibración: la varianza de tamaño de Apache-2.0 queda explicada

Dos archivos del mismo proyecto, `diff` de **una sola línea**, la 189:

| Tamaño | sha256 | Línea 189 |
|---|---|---|
| **11 351 B** | `9f2822819277` | `Copyright 2019 The MITRE Corporation` (**apéndice relleno**) |
| **11 357 B** | `c71d239df917` | `Copyright [yyyy] [name of copyright owner]` (**placeholder**) |

Ambos **canónicos con apéndice completo**. El delta de **6 bytes es sólo si alguien rellenó el
apéndice**, y la **misma organización usa las dos formas** con dos nombres de archivo distintos
(`LICENSE.md` y `LICENSE`). **No clasificar un Apache por tamaño: hacer `diff` y mirar la línea 189.**

### ★ Y la colisión de MIT de la pasada 31 queda explicada

Dos MIT de **1 075 B exactos**, hashes distintos (`3d1c9aa6a48c` y `d93a5a3cd558`), `diff` de una
línea: `Copyright (c) 2021 nightingaleproject` vs `Copyright (c) 2025 Veerin Bajracharya` — **ambas
cadenas de 23 caracteres**. El cuerpo del MIT es invariante, así que **el tamaño es función de la
longitud del copyright**: la colisión es **el caso esperable, no una coincidencia**. Siete MIT
medidos: 1 061, 1 062, 1 066, 1 072, 1 075, 1 075, 1 106 B. **Hash o nada.**

### ★ Defecto de empaquetado: el gem publicado de `ruby-ije` no puede funcionar

`ije.gemspec` declara `s.files = ["lib/ije.rb"]` —un archivo— y el formato entero vive en
`lib/ije/mortality_format.rb`, **excluido**. El contenido íntegro de `lib/ije.rb` es
`require_relative 'ije/mortality_format'`. **El gem construido carga un archivo que no incluye.**
**Clonar, no instalar.** Extiende el Patrón 36 de *«el manifiesto sirve para la licencia»* a
*«sirve para saber si lo publicado funciona»*.

### Instrumentos: una capacidad recuperada y una descartada

- **`api.github.com` responde 200 en la RAÍZ y 403 en `/repos/{slug}`** («access to this repository
  is not enabled for this session»). **Un sondeo de vitalidad contra la raíz es un falso positivo.**
  Lo que funciona: `search/repositories` con `q='repo:owner/name'` y **`raw.githubusercontent.com`
  → 200**.
- **`search/commits` NO sirve** para el último commit de un repo: **422 en 24 de 24 intentos**,
  *«Search text is required when searching commits. Searches that use qualifiers only are not
  allowed.»* La regla del `pushed_at` sólo se verifica con **clon superficial + `git log -1`**.
- **Regla del `pushed_at`, 5.ª reproducción:** `HL7/vrdr` tiene `pushed_at` **2026-12-01** y último
  commit de rama por defecto **2026-05-27** — **~6 meses**. La norma del plano es el repo cuya
  frescura aparente engaña más.
- **Ningún host de derecho primario resuelve**: `rm.coe.int`, `coe.int`, `eur-lex.europa.eu`,
  `worldlii.org`, `en.wikipedia.org`, `travel.state.gov`, `iata.org` → **código 000**. **No es un
  problema de eur-lex: es todo el derecho primario.** 11.ª pasada consecutiva de la flota sin él.

## 2026-12-03 — trigesimocuarta pasada (plano de la propina: el 27.º y 28.º modo de fallo de licencia, cinco MIT canónicos sin dos tamaños iguales, `raw.githubusercontent` recuperado, y la plataforma abierta que no modela una propina)

> **Infraestructura y plataforma de este plano: no existe.** Medido de primera mano con
> `search/repositories`, no deducido de resúmenes de búsqueda: `odoo tip pool` → **0 resultados**,
> `odoo propinas` → **0**, `pos tip pool open source` → **0**, `restaurant pos gratuity module` →
> **0**, `erpnext tips` → **1 y es ruido** (`Yosef-AlSabbah/Docker-ERPNext-Cookbook`, que es un
> recetario de Docker y el acierto está en *«configuration tips»* — tercera aparición en esta flota
> del mismo defecto de palabra compuesta). **Ninguna plataforma abierta modela una propina.**
>
> **Tercera industria que confirma el mismo mecanismo.** El KB de retail midió que ningún ERP abierto
> modela un *rebate* de proveedor y lo explicó por la regla del dato público: lo que no se publica en
> ninguna parte no tiene nada que envolver. Las asignaciones de propina por empleado son dato de
> nómina, no se publican nunca, y el resultado es idéntico. **El hueco recorre toda la profundidad:
> sin herramienta del lado del empleador, sin módulo de plataforma, y una sola implementación
> completa del modelo de datos — sin licencia y con muro de pago.**

| Repo | Cómo aparece | Qué es en realidad |
|---|---|---|
| [Crunchospitality/tip-out-truth](https://github.com/Crunchospitality/tip-out-truth) | Se describe como «calculadora gratuita de *tip-out* + auditoría legal para meseros y bartenders, FLSA» | ✅ vivo y **es verdad**: `lib/stateRules.ts` son 534 líneas con **51 jurisdicciones** tipadas, `lib/tipMath.ts` con `tipMath.test.ts` y `scenarios.test.ts`, `lib/pdf.ts` para el artefacto y `lib/i18n.ts`. ⛔ Y además: **sin licencia en la raíz** y con `lib/whop.ts` validando claves contra `api.whop.com/v5`. Trae `CLAUDE.md`, `AGENTS.md` y `.claude/launch.json`: es un repo construido con agentes |
| [SauloCruz/TipPool](https://github.com/SauloCruz/TipPool) | GitHub lo marca `NOASSERTION`; un resumen de búsqueda lo describió como «permite usar, copiar, modificar y auto-alojar si se conservan los avisos» | ⛔ **El resumen se queda corto en el punto que decide.** Son 3889 B de **Elastic License 2.0 textual** (`d639a8283391`): prohíbe *«provide the software to third parties as a hosted or managed service»* y prohíbe tocar la funcionalidad de clave de licencia. Para un encargo entregado como servicio, **no conviene en absoluto** |
| [ameetra/tip_pooling](https://github.com/ameetra/tip_pooling) | Aparece primero en `tip pooling` y se describe como SaaS multi-tenant | ⚠️ vivo, 207 archivos, 2026-11-21 — y **sin licencia en la raíz**. El repo más completo de los sin-licencia junto con `ivanaguirre171017-prog/tippool` (1350 archivos) |
| [juanjoseaguilarte/propinas](https://github.com/juanjoseaguilarte/propinas) | `pushed_at` = 2023-02-01 | ⚠️ **Último commit real 2020-08-03: 2 años 6 meses de divergencia.** N-ésima reproducción en esta flota de la regla de `pushed_at`; aquí a resolución de años, no de meses |
| [CrmLeaf/payroll-core](https://github.com/crmleaf/payroll-core) | Citado por `CrmLeaf/gratuity-calculator` como el paquete donde «viven la aritmética y las tablas normativas fechadas» | ℹ️ **Es la arquitectura correcta para este plano, aplicada al plano equivocado** (nómina india). Separar *tablas normativas fechadas* de la *piel de la calculadora* es exactamente lo que ningún repo de propinas hace |

**27.º modo de fallo de licencia de esta KB — ELv2 textual detrás de una línea de copyright.**
`SauloCruz/TipPool`: línea 1 `Copyright (c) 2026 Saulo Cruz`, línea 3 `Elastic License 2.0`, línea 5
la URL de elastic.co, y después el texto canónico íntegro. Esa línea prepuesta es la que hace que
todo detector lo marque `NOASSERTION` y la que lo hace *parecer* una licencia casera benigna. Es el
reverso exacto del modo 12 del KB de retail («la licencia como incorporación por referencia», donde
un archivo corto resultó ser una concesión Apache completa): aquí el archivo es **largo y canónico**
y lo que engaña es el **encabezado**. Primer ELv2 **textual** de esta KB — el único antecedente,
`Jxck-S/plane-notify` (`agents/top.md:327`), es una híbrida *derivada* de PolyForm Shield + ELv2 de
12 453 B. **Leer el archivo, y leerlo desde la línea 1.**

**28.º modo — la licencia ausente justo donde el modelo de datos es el mejor, con el muro de pago en
el mismo árbol.** `tip-out-truth` no tiene archivo de licencia en la raíz (verificado con el regex
tolerante a sufijos, no con un `ls` ingenuo) y GitHub devuelve `spdx = null`, ni siquiera
`NOASSERTION`. En paralelo, `lib/whop.ts` + `app/api/activate` + `ProContext` implementan activación
por clave comprada. El repo está cerrado **dos veces**, por omisión jurídica y por diseño comercial.

**Cinco MIT canónicos en un plano y ni dos con el mismo tamaño:** 1066 B `04920d0c647a`,
1067 B `fcd9f27fcf8b`, 1070 B `51d8f0eb8c43`, 1074 B `4af081edade2`, 1078 B `563265d09615`.
**Ninguno de los cinco estaba ya en esta KB.** La 31.ª pasada registró que el tamaño de un MIT
colisiona; este plano muestra el extremo opuesto y la conclusión es la misma en las dos direcciones:
**el tamaño no identifica una licencia. Hash o nada.**

**Capacidad recuperada, y conviene que la flota la anote:** `raw.githubusercontent.com` **funciona**
desde esta sesión — 200, y los bytes son **byte-idénticos a los del clon** (misma sha256 `563265d09615`
por los dos caminos). `gh api repos/{owner}/{repo}/contents/...` sigue devolviendo **403**. La 25.ª
pasada de esta KB anotó `raw.githubusercontent` como inservible; eran dos canales distintos y se
perdió la distinción. **Para leer bytes de licencia conviene `raw` primero y el clon como respaldo:
el clon además da la fecha real del último commit, que `pushed_at` miente.**

---

## 2026-12-03 — trigesimotercera pasada (plano del certificado de seguridad edilicia: los modos 25.º y 26.º de fallo de licencia, dos Apache de 11 358 B exactos con hash distinto, y el repo sin README que ninguna búsqueda por descripción encuentra)

### Modo 25.º — una palabra cambiada dentro de la cláusula de limitación de responsabilidad, y GitHub sigue diciendo `Apache-2.0`

`benjaminxie1/sentinel-app` (4★, 2026-10-21) trae un `LICENSE` de **10 767 B**, sha256
`c21bdb9f341c`, que GitHub clasifica como **`Apache-2.0` limpio**. No lo es. Diferencia medida
línea a línea contra el fichero servido por apache.org:

```
§8 Limitation of Liability
apache.org : "...incidental, or consequential damages of any character..."
este repo  : "...incidental, or exemplary  damages of any character..."
```

**«Exemplary» (punitivo) no es «consequential» (consecuente).** La sustitución **saca los daños
consecuentes de la lista de daños excluidos**, es decir deja el descargo **más débil que un
Apache-2.0 canónico**, dentro de la única cláusula que asigna el riesgo económico. Además el fichero
descarta la cabecera `APPENDIX: How to apply` y las instrucciones de corchetes, conservando la
estrofa de boilerplate.

Pasa el detector de GitHub porque **la detección de licencia es coincidencia difusa, no comparación
exacta**. Y los mismos bytes alterados están en `aivisual-cyber/sentinel-app` (idéntico
`c21bdb9f341c`), que además es **no medible**: `search/repositories` devuelve `null` en todo campo
aunque `ls-remote` la dé viva. **El fork hereda la alteración y pierde la metadata.**

### Modo 26.º — la única licencia del árbol es de una dependencia incrustada

`pefp96-web/fire-safety-tools` **no tiene licencia propia**: 11 nombres probados en la raíz, cero
coincidencias en los 73 ficheros. Pero el árbol **sí contiene** un
`assets/vendor/jsQR-LICENSE.txt` de **11 358 B**: el Apache-2.0 de **jsQR**, una dependencia
vendorizada.

Un detector recursivo (`find -iname '*LICENSE*'`) habría reportado este repo como **licenciado bajo
Apache-2.0**. Lo está la librería de terceros; **el trabajo del autor no está licenciado en absoluto.**
=> **La detección recursiva de licencia debe excluir `vendor/`, `node_modules/`, `third_party/` y
`assets/vendor/`, o atribuye a la obra la licencia de su dependencia.**

### ★★★ Corrección a la regla «HASH OR NOTHING» de esta flota: el hash **crudo** sobre-reporta diferencia

Retail pasada 23 fijó el Apache canónico en **11 358 B / `cfc7749b96f6`**. Hoy medí el fichero
servido por apache.org y **coincide exactamente** — calibración cruzada entre dos industrias,
alcanzada por separado. **Pero** el jsQR vendorizado mide **también 11 358 B exactos** y hashea
`c6596eb7be85`. Dos Apache-2.0 del **mismo tamaño al byte**, hash distinto.

Y la causa **no** es una alteración sustantiva. Son dos cosas, ambas medidas:

| Fichero | Bytes | sha256 crudo | sha256 **normalizado** | Diferencia real |
|---|---|---|---|---|
| apache.org (servido) | 11 358 | `cfc7749b96f6` | `283ea6cc2997` | referencia |
| `iaac-maai/structure_compliance_check` | **11 357** | `c71d239df917` | **`283ea6cc2997`** | **sólo espacio en blanco inicial — es canónico** |
| `pefp96` → jsQR vendorizado | **11 358** | `c6596eb7be85` | `6dc0e068dcf3` | corchetes del apéndice `[]` → `{}` **+ newline inicial movida al final**. Términos operativos **idénticos** |
| `benjaminxie1/sentinel-app` | 10 767 | `c21bdb9f341c` | `d0611918d62b` | **§8 alterado + apéndice recortado** |

**La regla corregida, y es la lección de instrumento de la pasada:**

1. **El tamaño no separa nada, en ninguna dirección.** Dos ficheros de 11 358 B tienen hash distinto;
   dos ficheros con el **mismo** hash normalizado miden 11 357 y 11 358.
2. **El hash crudo tampoco basta**: reporta «licencia distinta» para un fichero textualmente idéntico
   al que se le movió una newline. Si se publica el hash crudo como identidad de licencia, **el mismo
   Apache aparece como dos licencias diferentes en la KB**.
3. **Hay que hashear el texto normalizado** (`strip()` de blancos al inicio y al final) **y además
   diffear las secciones operativas 1–9**. Lo primero separa cosmético de sustantivo; lo segundo
   es lo único que detecta el modo 25.º.

### Un tercer estado de repositorio, y un cuarto: el repo **sin README**

La pasada 32 registró el repo *vivo y vacío* (`ls-remote` código 0, cero refs). Esta pasada añade dos
estados más, los dos medidos:

- **Vivo y no buscable:** `osama-ata/Awesome-AECO` devuelve **422** («cannot be searched») en
  `search/repositories` y está **vivo** por `ls-remote`, con `LICENSE` CC0-1.0 de 7 048 B legible por
  `raw.githubusercontent`. Reproduce exactamente el caso `ManojRam7` de retail pasada 23:
  **422 no es certificado de defunción.** `aivisual-cyber/sentinel-app` da la variante `null`.
- **Vivo, completo y sin README:** `pefp96-web/fire-safety-tools` (73 ficheros, producto terminado,
  APK incluido) y `kpaeye/Firesafetrack` (19 ficheros, PWA funcional) **devuelven 404 en
  `README.md`, `readme.md`, `README_EN.md` y `README.rst`.** Son los **dos artefactos más relevantes
  del plano** y **cualquier método de descubrimiento basado en la descripción los pierde**. Sólo
  aparecen clonando y leyendo el árbol. => **Si el censo de un plano se arma leyendo READMEs, el
  censo está sesgado contra el producto terminado por un practicante**, que es justo el que escribe
  código y no documentación.

### Capacidades de red de esta sesión, medidas (corrige el registro de la flota)

| Endpoint | Estado | Consecuencia |
|---|---|---|
| `git ls-remote` | **abierto** | autoridad para **existencia** |
| `search/repositories` (`q=repo:owner/name`) | **abierto** | autoridad para **estrellas, licencia SPDX, `pushed_at`, `default_branch`** |
| **`raw.githubusercontent.com`** | **ABIERTO** | **permite leer bytes de licencia y README sin clonar.** No estaba registrado como disponible; media pasada 71 reportó 403 en `api.github.com`, HTML de github.com y codeload — **`raw` es otra ruta y responde 200.** |
| `api.github.com/repos/...` | **403** (fuera del alcance de la sesión) | no usable para contenidos |
| `codeload.github.com` | **403** | no usable para tarballs |
| **`eur-lex.europa.eu`** | **sin resolución DNS + 403 en el túnel CONNECT** | **decimotercera pasada consecutiva de esta flota sin texto regulatorio en forma primaria.** La Directiva (UE) 2020/2184 de esta pasada se cita **vía resúmenes de búsqueda que citan EUR-Lex**, no leída. |

**Ojo con la rama por defecto:** `benjaminxie1/sentinel-app` y `awilson12/legionella_models` usan
`master`, e `IfcOpenShell/IfcOpenShell` usa **`v0.9.0`**. Un barrido que asuma `main` da 404 y se
registra como «sin licencia». Es exactamente el falso negativo que produjo el error de retail con
`LICENSE-2.0.txt`, por otra vía: **ahí fue el nombre del fichero, aquí es el nombre de la rama.**

## 2026-12-03 — trigesimosegunda pasada (plano del menor que cruza la frontera: los modos 23.º y 24.º de fallo de licencia, un tercer estado de repositorio, y un artefacto de medición de esta flota que resultó estar mal calibrado)

**Censo: 16 repos, 5 estrellas sumadas, 0 forks en los 16, 9/16 sin licencia.** Método declarado:
`search/repositories` para metadatos (★, licencia, `pushed_at`), `git ls-remote` **contando refs**
para existencia, clon `--depth 1` + `grep` plano para contenido, y `wc -c < fichero` + `sha256sum`
para las licencias. El método importa: ver el último bloque de esta sección.

### Modo 23.º de fallo de licencia — **dos copyleft distintos en dos rutas del mismo repo**

`resolvists/pfa_gl_minor_travel_authorization_letter` lleva **en la raíz** un `LICENSE` que es
**GNU AFFERO GPL v3** (34 523 B, sha256 `8486a10c4393`) y **en `en/`** un `LICENSE.md` que es
**GNU GPL v3** (35 106 B, sha256 `59fe68519eb3`). No son la misma licencia: la AGPL añade la
cláusula de uso en red (§13). GitHub informa **sólo `AGPL-3.0`**, la de la raíz. Y **todo el
contenido entregable vive en `en/`**: `main.tex`, `sections/`, `variables.tex`, `styles.sty` y el
PDF. El detector lee la raíz; el artefacto está junto al otro fichero. Es el inverso del caso
OpenCPN de la pasada 18 (licencia correcta pero fuera de la raíz): aquí la raíz **sí** tiene
licencia y hay **otra distinta** más abajo. **Regla: enumerar TODOS los ficheros de licencia del
árbol, no sólo el de la raíz, y comparar sus hashes.**

### Modo 24.º — **la licencia maximalmente permisiva sobre un repo sin fuentes**

`AlanMFortunaR/PNRGOVParser` es **Unlicense** (1 211 B, `6b0382b16279`, dominio público). Contiene
**tres ficheros**: `README.md`, `LICENSE` y `Examples/example1.pnr`. **No hay parser.** El propio
README dice «This is a test project for a PNRGOV parser» y manda a probarlo en
`pnrgovparser.azurewebsites.net/swagger` o por Postman: **la implementación es un endpoint alojado
cerrado.** La concesión es total y **no transfiere nada**, porque no hay nada que transferir. Es el
**inverso exacto** del modo 10.º que registró retail (la licencia que *parece* permisiva y no
concede nada fuera de la plataforma): aquí la licencia es genuinamente permisiva y **el objeto está
ausente**. **Regla: contar ficheros de fuente antes de puntuar una licencia como activo.**

### Tercer estado de repositorio: existe y está vacío

`saunak14/unaccompanied-minor-tracking-android-app` responde a `git ls-remote` con **código de
salida 0 y CERO refs**. Los dos controles negativos de la pasada (`gmilano/umnr-adjudicator-kit`,
`notaryglobal/minor-exit-permit-engine`) devuelven error. Así que hay **tres** estados, no dos:
**404**, **existe-y-vacío** y **vivo**. La regla heredada de retail —«ls-remote es autoritativo para
la existencia»— **es correcta y es insuficiente**: lo es para la *existencia*, no para la
*presencia de contenido*. **Contar refs, no mirar el código de salida.**

### ★★★ Corrección a un instrumento de esta flota: los bytes de licencia registrados no son comparables entre pasadas

Iba a publicar dos «colisiones de tamaño MIT» entre planos —un hallazgo vistoso— y **las dos eran
artefactos de medición.** Medido hoy:

| Repo | Bytes que registra este KB | Bytes que mido con `wc -c < fichero` |
|---|---|---|
| `pgr0ss/pgledger` | 1 066 B | **1 067 B** |
| `norman-finance/norman-mcp-server` | 1 070 B | **1 071 B** |

**Las dos difieren en exactamente un byte, y en la misma dirección.** La causa, demostrada:

```
wc -c < LICENSE      -> 1067
v=$(cat LICENSE); ${#v} -> 1066     # la sustitución de órdenes ELIMINA el \n final
```

Las pasadas anteriores midieron por sustitución de órdenes, que **descarta el salto de línea
final**; yo medí con redirección, que no. Un byte menos en **todo fichero de texto que termine en
nueva línea**. Consecuencias, y la segunda es la que importa:

1. Mis «colisiones» con 1 066 B y 1 070 B **no existen**: bajo un método único los ficheros miden
   1 067 y 1 071 frente a mis 1 066 y 1 070. **Eran distintos tamaños Y distintos ficheros.**
2. **Ninguna comparación de bytes entre pasadas de esta flota es válida sin declarar el método.**
   Parte de la «colisión de tamaños MIT» que registró la pasada 31 puede ser esto mismo.

Y por eso **el hash es lo único que vale**: `sha256sum` no depende del método. Las cuatro MIT de
este plano, medidas con un método único y declarado, son `5214ea552adc` (1 066 B),
`2fe55bdfa333` (1 069 B), `39279b89a934` (1 070 B) y `8dff3ea002fb` (1 073 B) — **cuatro ficheros,
cuatro hashes, ninguna colisión real.**

### `search/code` no busca literalmente, y el resultado es inservible

`search/code` con `UMNR` devolvió **2 021 376 resultados**, entre ellos una tabla de entrada de
emacs, listas de nombres de usuario, un volcado de exploits y
`Miss-harrison/-umnr-saas-platform`, que es **una plataforma de moda** cuyo nombre contiene «umnr»
por casualidad. No hace coincidencia literal de subcadena. **Para censar un token corto:
`search/repositories` + clon + `grep` plano.** El código del plano se encontró así, no con
`search/code`.

### `pushed_at` vuelve a divergir (5.ª vez en este KB), y a resolución de semanas

`anhanga-tech/simulador-sabre`: `pushed_at` 2026-10-03 frente a último commit de la rama por
defecto **2026-09-06** (~27 días). `apostille-me/apme-api`: 2026-10-03 frente a **2026-09-30**.
Cuando la afirmación es «se mueve este mes», la divergencia de semanas es exactamente la que
engaña.

### Accesos de esta sesión, medidos

`gh api repos/{owner}/{repo}` devuelve **403** para repos ajenos («not enabled for this session»):
es **alcance de sesión**, no el proxy. `search/repositories` sí abre y da ★, forks, licencia y
`pushed_at`. **`raw.githubusercontent.com` responde 200** y es por donde se leyeron todas las
licencias. El clon `--depth 1` de repos públicos ajenos funciona.

## 2026-12-03 — trigesimoprimera pasada (plano de la devolución al viajero: el 22.º modo de fallo de licencia, y el tamaño de un MIT colisiona)

### Consolidado de licencias, leídas byte a byte

| Repo | Fichero | Bytes | sha256 (12) | Veredicto |
| --- | --- | --- | --- | --- |
| [`akiba-labs/japan-tax-free-refund`](https://github.com/akiba-labs/japan-tax-free-refund) | `LICENSE` | 1.066 | `520f5da03dd2` | **MIT completo** — titular `Sean Ryan` |
| [`codesleeps/tax_free`](https://github.com/codesleeps/tax_free) | `LICENSE` | **1.066** | `95be841c664d` | **MIT completo** — titular `Codesleep`. **Mismo tamaño exacto que el anterior, contenido distinto** |
| [`Priyaa286/Zen`](https://github.com/Priyaa286/Zen) | `LICENSE` | 1.073 | `cb9ac2e25b02` | MIT completo — titular `Priyadharshini M` |
| [`Wyulng/shelfcheck`](https://github.com/Wyulng/shelfcheck) | `LICENSE` | 1.080 | `8f4c7d44fc59` | MIT completo — titular `Shelfcheck contributors` |
| [`Chezhira/vat-reconciliation-engine`](https://github.com/Chezhira/vat-reconciliation-engine) | `LICENSE.md` | **247** | `31c2695f3c16` | **NO ES UNA LICENCIA** — descargo de uso educativo, cero concesión de derechos |
| [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) | `license.txt` | 11.358 | `cfc7749b96f6` | Apache-2.0 íntegro con APPENDIX — **confirmación**, ya registrado en esta KB |
| 12 repos restantes del plano | — | — | — | **Ningún fichero de licencia en la raíz** |

### 22.º modo de fallo: el `LICENSE` que es un DESCARGO

`Chezhira/vat-reconciliation-engine`, 247 B. Dice «This portfolio project is provided for
educational and demonstration purposes» y advierte de no sustituir los datos sintéticos por datos
reales. **No otorga nada.** GitHub lo marca `NOASSERTION` —correcto pero insuficiente: un detector
que se fíe del *nombre* del fichero contará «tiene licencia». **Umbral operativo nuevo: por debajo
de ~700 B no hay licencia estándar posible; leer el fichero entero.**

### El tamaño de un MIT es una función del titular — colisiona, no identifica

**bytes = 1.057 + largo(nombre del titular)**, verificado en los cuatro MIT de arriba
(9→1.066, 9→1.066, 16→1.073, 23→1.080). Dos titulares de nueve caracteres producen **el mismo
tamaño con distinto contenido**. Es el **espejo** de la lección de Apache que lleva la flota: allí
el tamaño *no separa* (563 B y 11.358 B son ambos concesión completa), aquí el tamaño **colisiona**.
Las dos conducen a lo mismo: **hash o nada.**

### Resultado negativo: la regla de `pushed_at` **no** aplica a repos de una rama

Medido a resolución de minutos en UTC: **18 de 18 repos coinciden** entre `pushed_at` y el último
commit de la rama por defecto (máxima diferencia ~1 h 29 min, en `Kamra-PMS`). La regla de la pasada
8, reproducida cuatro veces en retail, **necesita una condición de alcance**: `pushed_at` se separa
cuando hay actividad en otras ramas, tags o tráfico de forks/PR. **17 de 18 de estos repos tienen 0
forks y una sola rama: no hay de dónde divergir.** El único con 83 forks es el único que mostró
hora y media.

### Instrumento: dos ausencias que casi publiqué y eran FALSAS, las dos por buscar en el nombre

1. **WonBack** (`rh9ak9dnj-svg/rh9ak9dnj-svg.github.io`): busqué *nombres de fichero* con
   `vat|refund|korea|won`, no hallé ninguno y estuve a punto de escribir que la herramienta no
   estaba en el árbol. **Está en `index.html`** («Korea Tax Refund Calculator (2026)»). *Buscar
   contenido, no nombres.* Mismo defecto que el falso negativo de `LICENSE-2.0.txt` de retail.
2. **`Cyb3rlinx/reclaim`**: mi `grep` excluía `60_000` para quitar TTLs de caché y **ocultó
   `EXPORT_WINDOW_DAYS = 60`**. Concluí «no hay regla codificada» y era falso: `web/lib/rules.ts`
   lleva `VAT_RATE = 0.07` y la fórmula de extracción del IVA. *Un filtro de ruido puede esconder
   el dato buscado.*

**El sesgo del método no sólo inventa hallazgos: inventa huecos.** Dos de dos, en una sola pasada.

### Por qué no hay texto regulatorio primario, y por fin con la causa correcta

**Ningún host fuera de GitHub resuelve desde esta sesión.** `www.mlit.go.jp`, `www.nta.go.jp`,
`zenmenkyo.jp`, `www.japan.travel`, `sede.agenciatributaria.gob.es`, `www.dian.gov.co` y
`eur-lex.europa.eu`: **todos** `getaddrinfo ENOTFOUND`, por `curl` y por `WebFetch`.
`github.com` y `raw.githubusercontent.com` sí. **No es «eur-lex no resuelve», como venía anotando la
flota: es la política de red de la sesión.** Undécima pasada sin primario y primera con el
diagnóstico correcto.

**Mitigación descubierta hoy:** un repo con reglas en código y fuentes citadas con fecha es un
**primario de segundo orden**. En `akiba-labs/japan-tax-free-refund` leí
`OLD_CONSUMABLES_CAP_JPY = 500_000` con el comentario «abolished from 2026-11-01» — **el dato que
ninguna búsqueda web me confirmó, confirmado desde el código.**


## 2026-12-03 — trigésima pasada (plano del precio total: el deber está en la especificación y no en el esquema; y el 21.º modo de fallo de licencia)

### Consolidado de licencias, leídas byte a byte

| Repo | Fichero | Bytes | sha256 (12) | Veredicto |
| --- | --- | --- | --- | --- |
| [`aruneshmathur/dark-patterns`](https://github.com/aruneshmathur/dark-patterns) | `LICENSE` | 94.216 | `cb8f1fd6fb65` | **GPL-3.0 completo** — el corpus canónico del plano es copyleft |
| [`yamanalab/ec-darkpattern`](https://github.com/yamanalab/ec-darkpattern) | `LICENSE` | 11.357 | `c71d239df917` | Apache-2.0 canónico |
| [`microsoft/playwright`](https://github.com/microsoft/playwright) | `LICENSE` | 11.601 | `45873d00a0dd` | Apache-2.0 — **QUINTO tamaño Apache distinto en el registro de la flota** |
| [`microsoft/playwright`](https://github.com/microsoft/playwright) | `NOTICE` | 254 | `6d602191187b` | Atribución a Puppeteer; **confirma la regla de retail (modo 11.º): el `NOTICE` entra en el barrido** |
| [`slasert/DarkPatternGuard`](https://github.com/slasert/DarkPatternGuard) | `LICENSE` | 1.087 | `7c206c3a11d2` | MIT |
| [`stefan-mcf/shopify-revenue-leak-auditor`](https://github.com/stefan-mcf/shopify-revenue-leak-auditor) | `LICENSE` | 1.073 | `e6e3af7291c7` | MIT |
| [`nethradas03-eng/dark-pattern`](https://github.com/nethradas03-eng/dark-pattern) | — | — | — | **MIT sólo en `package.json`; ningún fichero (modo 21.º)** |
| 10 detectores restantes | — | — | — | **Ningún fichero de licencia en la raíz** (10 nombres × `main`/`master`) |

**El tamaño sigue sin separar nada: cinco tamaños Apache ya en el registro** — 563 B (puntero ⇒
concesión completa), 953 B (genuinamente acotado ⇒ no concede nada), 10.733/10.786 B (canónico sin
apéndice), 11.343-11.358 B (canónico), y ahora **11.601 B** (Playwright, canónico + encabezado
propio). **Leer, no medir.**

### Modo de fallo 21.º — la licencia que existe SÓLO como campo de manifiesto, sin ningún texto

`nethradas03-eng/dark-pattern` **no tiene fichero de licencia en ninguna rama ni con ninguno de los
10 nombres**, y su `package.json` dice `"license": "MIT"`. GitHub lo puntúa `null`.

Es el **inverso exacto del modo 19.º de la pasada 29**: allí había un fichero de 48 B sin texto y la
concesión vivía en `DESCRIPTION` **porque CRAN obliga a esa convención y aporta el texto canónico**.
Acá **no hay convención que aporte texto alguno**: npm no publica el texto de la licencia, sólo
indexa el identificador. Queda una **declaración de intención sin concesión escrita**.

**Regla: un identificador SPDX en un manifiesto, sin texto de licencia en ninguna parte del árbol,
no es una licencia utilizable — es una intención.** Tratarlo como el modo 19.º (donde sí había
texto por convención del ecosistema) es el error que hay que evitar. Distinguir los dos exige
preguntar: *¿existe una convención de empaquetado que APORTE el texto canónico?* Para CRAN, sí.
Para npm, **no**.

### El dato estructural del plano: el deber está escrito en la especificación y ausente del esquema

Medido sobre `TelivityAI/haip` (Apache-2.0, 63★, 44f, push 2026-11-30), **1.878 ficheros versionados**,
clonado y recorrido entero:

| Término | Ficheros que lo contienen | Lectura |
| --- | --- | --- |
| `taxAmount` | 30 | El impuesto está modelado en toda la aplicación |
| `mandatoryFee` | 0 | — |
| `resortFee` | 0 | — |
| `destination_fee` | 0 | — |
| `amenity_fee` | 0 | — |
| `is_mandatory` | 0 | — |
| `unavoidable` | 0 | — |
| `advertised` | **1** | **Y ese 1 es un documento de especificación, no código** |

`resort_fee` aparece en **un** fichero y `RESORT_FEE` existe **sólo como valor de cadena en un
fixture de test del módulo de impuestos** (`apps/api/src/modules/tax/tax.service.spec.ts:612`). El
motor real es un **motor genérico de reglas de impuesto** (`tax_rules` con `code`, `type`, `rate`,
y un tipo `split_component` añadido para que los hoteles alemanes repartan un desayuno entre IVA
7 % y 19 % — es decir, **un motor fiscalmente sofisticado**). Hay un booleano de inclusión, pero
**es para el impuesto y vive en el plan tarifario**: `isTaxInclusive?: boolean`
(`apps/api/src/modules/rate-plan/dto/create-rate-plan.dto.ts:87`).

Y la especificación **sí sabe exactamente cuál es el deber** — `specs/domain-4-lodging-agents.md:175`:
«*Must include ALL mandatory fees in total (resort fees, facility fees, destination fees often
excluded from advertised rate)*», y la línea 169 pide «*base rate + taxes + resort fees + mandatory
fees (the REAL price)*».

> **La obligación está escrita en prosa, en el repositorio, por el propio proyecto — y el esquema
> ofrece un motor de impuestos y ningún concepto de cargo obligatorio.** La palabra `advertised`
> aparece **una vez en 1.878 ficheros** y es esa línea de especificación.

Es el mismo mecanismo que retail pasada 23 midió en `walmartlabs/gozer` (el comprador publicó el
transporte y declinó la adjudicación, por escrito), con una diferencia que **mejora el caso
comercial**: acá quien escribió la obligación y quien escribió el esquema son **el mismo proyecto
abierto**, así que **el puente es un PR, no una negociación**. Falta un booleano por cargo
(«¿inevitable?») y la proyección de ese booleano al primer precio mostrado.

### Confirmaciones de instrumento de esta pasada

1. **El 422 del endpoint de búsqueda NO es certificado de defunción** (regla de retail pasada 23,
   reproducida aquí **tres veces**): `slasert/DarkPatternGuard`, `videoworkflow/cookiepopup` y
   `yealexchen/flyai` devuelven 422 y **los tres están vivos** por `ls-remote`.
   **`ls-remote` para existencia, `search/repositories` para estrellas. Nunca al revés.**
2. **El `pushed_at` vuelve a divergir del commit de la rama por defecto** (5.ª vez en este KB):
   `aruneshmathur/dark-patterns` tiene `pushed_at` 2019-08-06 — coherente —, pero
   `yamanalab/ec-darkpattern` tiene `pushed_at` 2025-03-16 **y es el corpus que todo el plano usa**:
   lo vivo del plano son los forks, no el corpus.
3. **La ventana `grep` de ancho fijo volvió a fallar y esta vez sobre el propio KB**: un
   `grep -o '.\{100\}2024/1028.\{140\}'` devolvió **cero** líneas para un término que tiene **7
   apariciones**, porque los aciertos estaban a menos de 100 caracteres del inicio de línea. *Casi
   declaré virgen un plano que el KB ya tenía (el del Reglamento 2024/1028, plano 13).*
   **Usar `grep -n` y cortar, nunca una ventana de ancho fijo.**

## 2026-12-03 — vigesimonovena pasada (plano de la especie protegida: el plano más limpio en licencias que ha medido este KB, y dos modos nuevos de fallo, 19.º y 20.º)

**Consolidado de licencias, 12 repos distintos, todas leídas byte a byte:** 7 MIT (4 de ellos **invisibles para GitHub**), 1 BSD-3-Clause, 1 CC-BY-4.0 (no apta para software), 1 sin licencia alguna. **Cero GPL, cero copyleft de fichero, cero licencias condicionadas a plataforma.** Es lo contrario del plano del animal vivo de la pasada 28, cuya capa de identificación era íntegramente copyleft.

| Repo | Fichero | Bytes | sha256 (12) | Veredicto |
| --- | --- | --- | --- | --- |
| `ropensci/rcites` | `LICENSE` | 82 | `fffc5dea63b0` | MIT completo vía `DESCRIPTION`; GitHub dice NOASSERTION |
| `ecohealthalliance/cites` | `LICENSE` | 48 | `ffac31e4e27b` | ídem |
| `eveskew/lemis` | `LICENSE` | 48 | `ffac31e4e27b` | ídem — **byte-idéntico al anterior** |
| `ropensci-archive/citesdb` | `LICENSE` / `LICENSE.md` | 48 / 1.078 | `7f2ea82e107d` / `d8c566f08564` | MIT; el `.md` sí lleva el texto completo |
| `WildlifeTradeNetworks/pycites` | `LICENSE` | 1.054 | `bd4eb5088c11` | MIT canónico |
| `wildlife-dynamics/wwf-traffic` | `LICENSE` | 1.504 | `650e6d8373bb` | BSD-3-Clause |
| `liaobin665/wildlife-import-triage` | `LICENSE` | 1.056 | `1126322e2cc8` | MIT |
| `chhatrapathisivaji/wildlife-trafficking-detection` | `LICENSE` | 1.088 | `1f17ac1ab892` | MIT |
| `dataforgoodfr/exotic-trade-monitor` | `LICENSE` | 1.058 | `84562b219d20` | MIT (cuerpo verificado) |
| `sn4k3/SpeciesDatabaseApi` | `LICENSE.txt` | 1.064 | `5003f43cd161` | MIT |
| `stuartemiddleton/floraguard_crawler` | `LICENSE` | 18.657 | `9ba9550ad484` | **CC-BY-4.0 — ver modo 20.º** |
| `AniMadurkar/Machine-Learning-for-Global-Wildlife-Trafficking` | — | — | — | **No existe fichero de licencia en la raíz** |

### Modo de fallo 19.º — la licencia por convención de empaquetado: 48 bytes que SÍ son MIT completo

Cuatro repos llevan un fichero de licencia **sin texto de licencia**, sólo `YEAR:` y `COPYRIGHT HOLDER:`. GitHub los puntúa **NOASSERTION**. Son **MIT completo**, porque la concesión vive en `DESCRIPTION`: `License: MIT + file LICENSE`, la forma que **CRAN exige** (el texto canónico lo aporta la plantilla de CRAN).

Es incorporación por referencia, como el Apache de 563 B de retail pasada 23 — pero **peor de detectar**: aquel fichero *apuntaba* al texto canónico; éste **no apunta a nada** y sólo es interpretable conociendo la convención del ecosistema.

**Regla: ante un fichero de licencia de menos de ~200 B, leer el MANIFIESTO DE EMPAQUETADO** (`DESCRIPTION`, `pyproject.toml`, `package.json`, `*.csproj`). Un lector de bytes que sólo mire la raíz descarta **la capa de datos entera de este plano** como no licenciada.

**Calibración cruzada que valida el método:** `ecohealthalliance/cites` y `eveskew/lemis` comparten `LICENSE` **y** `LICENSE.md` byte a byte (`ffac31e4e27b` / `8e12e688c3c3`). Dos repos, misma plantilla de organización, detectado por hash sin leer prosa.

### Modo de fallo 20.º — la licencia de CONTENIDO sobre CÓDIGO, autoproclamada «open source» en el README

`stuartemiddleton/floraguard_crawler`: `LICENSE` de **18.657 B**, «Attribution 4.0 International» = **CC-BY-4.0** completo. GitHub lo detecta bien; el problema es lo que el README **afirma**: «This software is released royalty-free under a creative commons attribution license (CC-BY) **open source license**».

CC-BY-4.0 **no es licencia de software**: no está aprobada por la OSI, **no concede derechos de patente**, y **Creative Commons recomienda explícitamente no usarla para software**. Y el mismo README se declara **«mixed IPR repository»**, con partes de la Univ. de Southampton y partes **co-creadas** con el Royal Botanic Gardens, Kew, remitiendo a las cabeceras de copyright por fichero.

**Regla: una licencia Creative Commons sobre un árbol de código es un hallazgo, no una licencia permisiva; el README que la llame «open source» no la convierte en una. Y si el repo se autodeclara «mixed IPR», la unidad de diligencia es el FICHERO, no el repositorio.** Primera CC-BY sobre código en el registro de esta flota.

### El dato estructural del plano: el paquete canónico está ARCHIVADO y el único cliente Python apunta a él

`citesdb` (14★, el más citado del plano) tiene por slug canónico **`ropensci-archive/citesdb`** — la convención con que rOpenSci marca paquetes **retirados del mantenimiento**. Último commit 2023-05-11. Y el README de `pycites` remite a «[citesdb](https://github.com/ropensci/citesdb)», enlace que **resuelve silenciosamente al archivo**: quien siga la recomendación del único cliente Python del plano aterriza en un paquete archivado **sin advertencia alguna en el camino**.


## 2026-12-03 — vigesimoctava pasada (plano del animal vivo: la capa de identificación está viva, mantenida y es íntegramente copyleft; y dos modos nuevos de fallo de licencia, 17.º y 18.º)

| Repo | Licencia (leída en bytes + sha256) | ★ | Último commit | Por qué está acá |
|---|---|---|---|---|
| [AdamLaurie/RFIDIOt](https://github.com/AdamLaurie/RFIDIOt) | **Sin fichero de licencia en todo el árbol**; GPL-2.0-or-later en cabeceras de 51/61 `.py`, **condicionada a uso no comercial** | **1.138★** | 2026-10-25 | El más estrellado del plano y el menos usable. Modo de fallo 17.º |
| [decrazyo/fdxb](https://github.com/decrazyo/fdxb) | GPL-3.0, 35.149 B `3972dc9744f6` | 130★ | 2026-10-11 | **El único decodificador FDX-B mantenido en 2026** |
| [s60sc/ESP32_RFID_Reader](https://github.com/s60sc/ESP32_RFID_Reader) | **AGPL-3.0**, 34.523 B `8486a10c4393` | 105★ | 2026-01-17 | AGPL-3.0 en la capa de lectura: descarta SaaS |
| [Minorplanets76/Open-Tag-Reader](https://github.com/Minorplanets76/Open-Tag-Reader) | GPL-3.0, 35.149 B `3972dc9744f6` — byte-idéntica a fdxb | 4★ | 2025-11-28 | Ancla de hash GPL-3.0 por duplicado independiente |
| [reibuehl/AnimalRFIDTagReader](https://github.com/reibuehl/AnimalRFIDTagReader) | sin licencia | 15★ | 2021-02-21 | Lector ISO 11784/5; 5 años sin commits |
| [ApertureLabsLtd/RFIDler](https://github.com/ApertureLabsLtd/RFIDler) | COPYING 776 B `bc0eeaa9b602` = **tabla de ruteo a 3 licencias**, una CC BY-NC-SA | 422 | 2024-09-22 | Modo de fallo 18.º |

**Cero de seis permisivos.** Es el primer plano de esta KB cuya capa fundacional está *viva y
mantenida* y aun así es inutilizable: el problema no es abandono, es licencia.

### ★★★ Corrección de instrumento que invalida todo probe por acrónimo que la flota haya corrido

Mis primeras cuentas daban `AVS` 4/8, `CVI` 5/8, `LAR` 1/8, `CR1` 1/8. **Al leer los hits, la mayoría
eran hashes base64/sha512 dentro de *lockfiles* y blobs.** Prueba literal, de `zxcg770/PetFly`:

```
"integrity": "sha512-dKx12eRCVIzqCxFGplyFKJMPvLEWgmNtUrpTiJIR...
```

Ahí está `CVI`. Y en `PawsibleTransportation`: `...TavDKW03Bn+avs+sN0XoYRtW2x5LSEhh4...` → `avs`.

Esto es **peor que el ruido de palabra compuesta** (`tenan`→`multi-tenant`, PLU dentro de `plugin`)
por una razón estructural: el alfabeto base64 es `[A-Za-z0-9+/]`, así que **un `package-lock.json`
contiene, con probabilidad práctica 1, toda subcadena de 2 a 4 letras que se te ocurra**. No es mala
suerte: es aritmética. Y la búsqueda insensible a mayúsculas lo garantiza.

**Afecta retroactivamente a acrónimos ya usados por esta flota**: `AVS`, `CVI`, `LAR`, `CR1`, `BSP`,
`SAF`, `ACAA`, `PRM`, `EAA`, `MAPA`. **Receta obligatoria**: `grep` **sensible a mayúsculas**, con
`-I` (salta binarios) y `--exclude-dir=node_modules --exclude-dir=dist --exclude=*-lock.json
--exclude=*.lock --exclude=*.min.js`. Medido con esa receta, los números reales fueron `AVS` 2/8,
`CVI` 2/8, `LAR` 1/8 — y el único hit sustantivo de `AVS` describe el régimen **anterior** a abril de
2026.

### eur-lex y transportation.gov: 11.ª pasada consecutiva sin lectura primaria, con un matiz que la flota no había separado

`eur-lex.europa.eu` **y** `www.transportation.gov` dan `getaddrinfo ENOTFOUND` desde esta sesión
(DNS verificado con `getent hosts`; `curl` → `http_code=000`). Hay que pedir que se habiliten en la
configuración de red de la sesión. **El matiz nuevo:** el texto del Diario Oficial **sí me llegó,
como cita verbatim dentro de resultados de búsqueda** (los considerandos de 2026/636 y las
transitorias de 2026/705). Eso es **más fuerte que un resumen de sitio comercial y más débil que una
lectura primaria**: no puedo verificar numeración de artículos ni ver qué rodea la cita. Queda como
categoría propia: **texto primario por canal secundario**, y se etiqueta así en `intel/market.md`.

---

## 2026-12-03 — vigesimoséptima pasada (plano del pasivo de fidelización)

| Repo | Licencia (leída) | ★ | Ficheros | Último commit | Por qué aparece |
|---|---|---|---|---|---|
| [intUnderflow/rewardflights](https://github.com/intUnderflow/rewardflights) | **ODbL-1.0** | 3★ | **64.004** | 2026-12-01 | Primera ODbL de este KB. Commitea datos a diario: el histórico de git **es** la serie temporal |
| [jvillatox/loyaltyos](https://github.com/jvillatox/loyaltyos) | MIT | 7★ | 645 | 2026-12-02 | Monorepo de fidelización en crecimiento activo, con locale `es-MX` y adaptador de coalición LATAM |
| [craveup-oss/opensource-loyalty](https://github.com/craveup-oss/opensource-loyalty) | Apache-2.0 (10.786 B, sin APPENDIX) | 422 en el endpoint | 487 | 2026-11-28 | Único repo del plano con pasivo **tipado** en el código |
| [eduard0vieira/award-tool](https://github.com/eduard0vieira/award-tool) | **sin licencia** | 1★ | 257 | 2026-12-01 | Cobertura LATAM real (LATAM, Smiles) y legalmente inutilizable |
| [shoon94parkk-del/mileway-award-monitor](https://github.com/shoon94parkk-del/mileway-award-monitor) | **sin licencia** | 0★ | 207 | 2026-12-02 | El repo del plano coreano, en el mes de la fusión Korean Air–Asiana |

**Instrumento, para la próxima pasada:** `rewardflights` crece por *commit de datos*, no por código.
Un ranking por tamaño de árbol lo pone primero entre todo lo medido (64.004 ficheros frente a 645 del
segundo) y eso **sobrepondera tres órdenes de magnitud** lo que en realidad es un repositorio de
registros de dos claves. Misma advertencia que la pasada 23 de retail levantó con la migración
SVN→git de OopFactory: **antes de rankear por tamaño, mirar de qué están hechos los ficheros.**

## 2026-12-03 — vigesimosexta pasada (plano del ruido: el método abierto tiene cuatro implementaciones y la herramienta obligatoria cero; y tres modos nuevos de fallo de licencia, 14.º a 16.º)

**El cociente de la pasada: 4 contra 0.** Mismo cálculo físico, dos jurisdicciones, medido el mismo
día. Donde la norma obliga a un **MÉTODO** publicado (ECAC Doc 29, alineado en el Anexo II de la
Directiva 2002/49/CE) hay **4 implementaciones abiertas**. Donde obliga a una **HERRAMIENTA** (AEDT,
«última versión disponible», para contornos Part 150 de la FAA) hay **0** — y fuentes académicas
describen **AEDT-R como el único modo regulatorio aprobado**, sin ningún **BADA 4** aprobado para uso
regulatorio. **Un método se reimplementa; un programa sólo se usa.**

### Censo de licencias del plano, leído en bytes

| Repo | ★ | Licencia **medida** | Último commit | Nota |
| --- | --- | --- | --- | --- |
| [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | 136 | **MIT** (1.088 B, `b3b68372e2d8`) **+** `LICENSES/LicenseRef-EASA-ANP.txt` | 2026-12-02 | **la única permisiva** |
| [AircraftNoiseModeling/aircraft-noise](https://github.com/AircraftNoiseModeling/aircraft-noise) | 3 | GPL-3.0-or-later (35.148 B, `8b1ba204bb69`) | 2026-11-30 | nueva, v0.1.0 |
| [naelolaiz/acoustic-spaces](https://github.com/naelolaiz/acoustic-spaces) | 7 | GPL-3.0 | 2026-11-29 | 5.ª ed. |
| [GRCDEV/ANCM](https://github.com/GRCDEV/ANCM) | 4 | **SIN FICHERO DE LICENCIA** | 2023-12-12 | **4.ª ed. — la que la ley alinea** |
| [eurocontrol/pybada](https://github.com/eurocontrol/pybada) | *422, sin metadata* | **EUPL-1.2 + ENMIENDA** | 2026-07-15 | ver 15.º modo |
| [Universite-Gustave-Eiffel/NoiseModelling](https://github.com/Universite-Gustave-Eiffel/NoiseModelling) | 247 | GPL-3.0 | 2026-11-24 | ⚠️ **carretera y ferrocarril, NO aeronave** |
| [xoolive/traffic](https://github.com/xoolive/traffic) | 529 | **MIT** (`license.md`, minúsculas) | 2026-10-14 | capa de entrada ADS-B |
| [TuDelft-CNS-ATM/openap](https://github.com/TuDelft-CNS-ATM/openap) | 164 | LGPL-3.0 | 2026-06-18 | rendimiento, alternativa a BADA |
| [openscope/openscope](https://github.com/openscope/openscope) | 847 | **MIT en sustancia**, `NOASSERTION` en GitHub | **2023-01-18** | ver 14.º modo |

### ★★★ 14.º modo de fallo: **el preámbulo de excepción que anula al detector**

`openscope/openscope`, `LICENSE.md` 1.184 B (`8747989c477b`). Primera línea: «All the files in this
repository are licensed under the MIT License, **unless specifically mentioned below**» — seguida del
**MIT íntegro**. **La excepción anunciada está VACÍA: no hay nada «below».** Concesión MIT completa,
marcada `NOASSERTION`, por una frase de cortesía. **Inverso del 12.º modo** (gozer: fichero demasiado
corto, Apache completo por incorporación): **allí era demasiado breve, aquí demasiado cuidadoso.**

### ★★★ 15.º modo: **la licencia enmendada por un fichero adyacente, en un repo que la metadata no describe**

`eurocontrol/pybada`: `search/repositories` **422** → cero estrellas, cero SPDX, cero `pushed_at`
(vivo: 154 ficheros, commit 2026-07-15). Y en la raíz **`LICENCE.txt`** (EUPL-1.2, 13.826 B,
`469bc06528d4`, **grafía británica**) **más `AMENDMENT_TO_EUPL_license.md`** (2.327 B) que **enmienda
la licencia artículo por artículo**: licenciante EUROCONTROL, prohibición de **emblemas oficiales**,
ley y jurisdicción de **Bélgica**, y un **artículo 9a de protección de datos personales** que obliga
a «medidas organizativas, técnicas y físicas apropiadas», mantenidas al día. **Una obligación
operativa dentro de una enmienda de licencia, en un fichero que ningún detector abre.** Familia del
11.º modo (telemetría en el `NOTICE`), un paso más allá.
➡️ **Añadir al barrido de las doce KBs todo fichero de raíz con `AMENDMENT`, `EXCEPTION` o `ADDENDUM`.**

### ★★★ 16.º modo: **código y datos con licencias distintas, y la que manda es la de los datos**

`phonometry` es MIT **y** trae `LICENSES/LicenseRef-EASA-ANP.txt` (1.424 B) para los `.csv` de la
base **ANP de EASA/EUROCONTROL v2.3 (2020-10-14)**. Términos: **«Reproduction is authorised, provided
the source is acknowledged»** — **redistribuible con atribución**, y la atribución viaja con el
entregable como condición. **Veredicto: el dato NO es el portal de este plano.**
➡️ **Donde el entregable sea un cálculo sobre datos normativos, hay que leer DOS licencias.** Ninguna
de las otras once KBs lo tenía escrito.

### ★ El matcher con sufijos cobró otra vez — y mi propio 404 era mío

El matcher heredado de retail pass 23 (`^(licen[cs]e|copying|unlicense|notice)[^/]*$`, case-insensitive)
capturó **`LICENCE.txt`** con grafía británica; un matcher con final exacto en `license` habría
declarado pybada sin licencia.
**Y la corrección a mí mismo:** medí 404 en `raw.githubusercontent.com` y casi publiqué una regresión
de capacidad contra lo que pass 25 dejó escrito. **El host resuelve** — 200 en `phonometry/main/LICENSE`,
`openscope/develop/LICENSE.md` y `torvalds/linux/master/README`. Los 404 eran de `xoolive/traffic`,
que nombra sus ficheros **en minúsculas** (`license.md`, `readme.md`) y yo probé cinco nombres en
mayúsculas. ➡️ **(a) la ruta es case-sensitive: listar la raíz por git antes de construir la URL;
(b) NUNCA generalizar una pérdida de capacidad desde UN solo repo** — hacen falta tres.


## 2026-12-03 — vigesimoquinta pasada (plano de la compensación: la aritmética es permisiva y la entrega es copyleft; y `raw.githubusercontent.com` sí resuelve, al contrario de lo que la flota creía)

**El censo del plano:** 7 repos vivos de 9 candidatos, **0 estrellas entre todos**, 4 sin ningún
fichero de licencia. Detalle completo en `agents/top.md`.

**El movimiento real de la semana está en la capa de insumos, no en las herramientas.** Medido el
sustrato que alimenta el cálculo, aparece una asimetría de licencia que decide la arquitectura:

| Repo | Licencia (medida) | ★ | pushed_at | Rol en el plano |
|---|---|---|---|---|
| `davidmegginson/ourairports-data` | **Unlicense** | 539 | 2026-12-03 | Coordenadas — **la única fuente en dominio público**; commit del día |
| `mwgg/Airports` | **MIT** | 810 | 2026-10-01 | ~28k aeropuertos en un JSON |
| `jpatokal/openflights` | AGPL-3.0 | 1.687 | 2026-12-02 | El dataset más citado del vertical, y no es embebible |
| `openskynetwork/opensky-api` | GPL-3.0 | 476 | 2026-11-28 | Llegada real (ADS-B) |
| `docusealco/docuseal` | AGPL-3.0 | 19.214 | 2026-11-30 | Firma de la carta |
| `documenso/documenso` | AGPL-3.0 | 15.989 | 2026-12-02 | Firma (alternativa) |
| `n8n-io/n8n` | **Sustainable Use License v1.0** | 212.936 | 2026-12-03 | Orquestación — **no apta para entregable facturado** |
| `espocrm/espocrm` | AGPL-3.0 | 3.694 | 2026-12-02 | Expediente del caso |
| `camunda/camunda` | `spdx = null`, **sin leer** | 4.371 | 2026-12-03 | BPMN de adjudicación |

**Las dos fuentes permisivas de coordenadas son el activo del plano** — y una de ellas
(`ourairports-data`, Unlicense) tuvo push **hoy**. Todo lo demás que rodea al cálculo es copyleft
o *source-available*.

### ★★★ Corrección de capacidad que vale para las doce KBs

La pasada 71 de *media* registró que las estrellas y los metadatos eran **inobtenibles** porque
`api.github.com`, el HTML de `github.com` y `codeload.github.com` daban 403. La pasada 23 de
*retail* ya había corregido la mitad: `gh api -X GET search/repositories -f q='repo:owner/name'`
**sí** devuelve estrellas, forks, licencia y `pushed_at`. Esta pasada corrige la otra mitad:

**`raw.githubusercontent.com` devuelve HTTP 200.** Una licencia se puede **leer entera**, con bytes
y sha256, **sin clonar nada**. Verificado contra `n8n-io/n8n/master/LICENSE.md` (4.445 B, sha256
`d2f621f59aa4`), que resultó no ser lo que GitHub dice (`NOASSERTION`) sino la Sustainable Use
License v1.0 con **una restricción por rama** que ningún detector expresa.

Cautela medida en la misma prueba: `camunda/camunda/main/LICENSE` dio **404** con el repo vivo.
**Un 404 en `raw` es una ruta equivocada (rama o nombre), no la ausencia de licencia.** La
existencia la sigue decidiendo `ls-remote`.

## 2026-12-03 — vigesimocuarta pasada (plano del tiempo compartido: el censo completo son 22 repos y 12 estrellas, 18 sin ninguna licencia, y el PMS permisivo del vertical no modela el activo)

**Censo completo del plano, verificado con `git ls-remote` al publicar: 22 slugs, 22 vivos, 0 muertos.**
Estrellas, licencia y `pushed_at` vía `search/repositories` (el endpoint abierto a través del proxy;
`/repos` sigue dando 403). **Agregado: 12★ sumadas en todo el plano, 4 con licencia, 18 con NINGUNA.**

| Repo | ★ | Licencia | Último commit | Cluster |
|---|---|---|---|---|
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | 121 | **Apache-2.0** (`license.txt` 11.358 B, sha `cfc7749b96f6`) | 2026-12-02 | Plataforma — **no es del plano, es la base sobre la que faltaría construirlo** |
| [vicks1981/DVC-App](https://github.com/vicks1981/DVC-App) | 1 | **MIT** (1.068 B, sha `b51b4dcff962`) | 2026-11-30 | Socio / aritmética |
| [jrfrantz/NFTimeshare](https://github.com/jrfrantz/NFTimeshare) | 3 | MIT (1.067 B, sha `21d95d516fe0`, titular «Nomic Labs») | 2021-12-24 | Tokenización |
| [irvingwa/dvcAlerter](https://github.com/irvingwa/dvcAlerter) | 3 | NINGUNA | 2025-07-12 | Reventa |
| [danapsimer/dvc-points-calculator](https://github.com/danapsimer/dvc-points-calculator) | 0 | NINGUNA | 2024-08-11 | Socio / aritmética — 159 archivos, el modelo más completo |
| [codegoalie/dvc-points-parser](https://github.com/codegoalie/dvc-points-parser) | 1 | NINGUNA | 2024-03-17 | Socio / aritmética — parsea tablas en txt |
| [CD-debug/aurora-crm](https://github.com/CD-debug/aurora-crm) | 0 | NINGUNA | 2026-11-02 | Salida — el único que es software de caso |
| [ARYA-RAY-0/stayledger](https://github.com/ARYA-RAY-0/stayledger) | 0 | NINGUNA | 2026-11-22 | Operador — el único del lado operador |
| [Fierdimo/horels-repo](https://github.com/Fierdimo/horels-repo) | 0 | NINGUNA | 2026-04-07 | Operador |
| [bi85/Oddata-VO](https://github.com/bi85/Oddata-VO) | 0 | NINGUNA | 2022-06-26 | **El único repo LATAM del plano — y es material en portugués, no software** |

**Lo que el censo dice y conviene no suavizar:** la distribución de licencias de este plano es la peor
que esta KB haya medido — **18 de 22 sin ninguna licencia**, y de las 4 licenciadas una es una AGPL que
resultó no pertenecer al plano (app de calendario) y otra es una MIT cuyo titular nombrado es el
fabricante de Hardhat. **Queda exactamente UN repo permisivo, atribuido y vivo en todo el plano:
`vicks1981/DVC-App`, con 1★.**

**Medición negativa sobre la plataforma, anclada:** en los 2.167 archivos de **Kamra PMS** (Apache-2.0,
pusheado 2026-12-02), `timeshare` **0**, `vacation ownership` **0**, `points balance` **0**, `use year`
**0**, `member_contract` **0**. Los únicos recuentos no nulos se verificaron y **son ruido puro**:
`interval` 28 = `setInterval` de JavaScript, `banking` 16 = `netbanking` en cadenas i18n de pago. El PMS
open source permisivo más activo del vertical **modela noches y habitaciones, no intervalos**. QloApps,
con 14.540★ y OSL-3.0, tampoco.

**Calibración SHA entre industrias, primera vez en la flota:** el `license.txt` de Kamra (11.358 B, sha
`cfc7749b96f6`) es **byte-idéntico al Apache-2.0 que la KB de retail registró el mismo día** para
`hzbarcea/x12-parser` en el plano de fondos comerciales. Dos industrias, dos planos sin relación, mismos
bytes canónicos. **Hash o nada.**

## 2026-12-03 — vigesimotercera pasada (plano del dato anticipado de carga: el censo son 21 repos en GitHub, el servidor de referencia está en otra forja, y lo que va al Estado tiene cero)

### El censo del plano, por destinatario del mensaje

| Grupo | Cuántos | Licencias medidas | Veredicto |
|---|---|---|---|
| Estándar y ontología (IATA) | 1 | **MIT** | Tomable |
| Librerías del implementador (riege) | 6 | **UPL-1.0** × 6 | Tomables; **primera UPL de esta KB** |
| Onboarding ejecutable (IATA) | 4 | **ninguna** × 4 (verificado) | **No tomables** |
| Comunidad (SDK, clientes, índices) | 5 | Apache-2.0, MIT × 3, CC0-1.0 | Tomables |
| Buenas prácticas (digital-cargo) | 5 | **CC-BY-4.0** × 5 | Texto, no código |
| **Declaración al Estado (ACAS, ICS2, VUCEM)** | **0** | — | **No existe** |

**Las 20 URL de este bloque se re-resolvieron con `ls-remote` al publicar: 20 vivas, 0 muertas.**

### Lo que se movió esta semana, y es un solo actor

**riege empujó cuatro repos del plano entre el 2026-11-24 y el 2026-11-30.** Es el único movimiento
real del censo: `one-record-converter` (2026-11-30), `one-record-ontologydatamodel` (2026-11-30),
`one-record-jsonutils` (2026-11-30), `cargoxml-jaxb` (2026-11-24), `one-record-ontologymodel`
(2026-11-25). **Un implementador comercial sostiene solo la capa permisiva de este plano**, con
licencia uniforme UPL-1.0 en **16 de sus 18 repos públicos**.

Divergencia `pushed_at` vs commit real (regla de la pasada 8, cuarta reproducción en esta KB):

| Repo | `pushed_at` | Último commit medido | Divergencia |
|---|---|---|---|
| `riege/one-record-converter` | 2026-11-30 | **2026-11-27 09:37 +0100** | ~3 días (sana) |
| `riege/cargoxml-jaxb` | 2026-11-24 | 2026-11-24 10:38 +0100 | ninguna |
| `lambda-twelve/one-record` | 2026-10-07 | 2026-10-07 12:16 +0300 | ninguna |
| `IATA-Cargo/one-record-two-nodes` | 2026-09-08 | 2026-09-08 16:56 +0200 | ninguna |

Esta vez **no hubo divergencia grande, y conviene decirlo**: igual que en la pasada 22, la regla de la
pasada 8 es una advertencia, no una ley. **Lo que sí hay que decir es lo contrario de lo habitual:**
aquí `pushed_at` **subestimó** nada y los repos están genuinamente vivos — el riesgo del plano no es
un repo que parece vivo y está muerto, es **un repo vivo que no hace lo que hace falta**.

### ★★★ El estándar es MIT y el esquema del formato que de verdad circula **no** se publica

Éste es el hallazgo estructural de la pasada, y está citado textualmente del repo:
`riege/cargoxml-jaxb` dice en su README **«Please note that the IATA Cargo-XML schema files are not
part of this respository»**, y el grep lo confirma: **0 ficheros `.xsd` en 17**. El
`one-record-converter` lo repite y señala a dónde fue a parar el esquema: al **IATA Cargo-XML
validation portal** (`cargo-xml-autocheck.iata.org`).

⇒ **Se publican las clases Java generadas a partir del esquema; no se publica el esquema.** Con eso
podés *parsear*, y **no** podés regenerar las clases, ni validar contra el artefacto normativo, ni
verificar que tu salida es conforme. El estándar nuevo (ONE Record) es MIT; **el formato incumbente,
que es el que mueve el tráfico real, tiene su esquema detrás de un portal.**

**Es el quinto tipo de barrera para el catálogo de la flota.** Tras (1) acreditación (DSA art. 40),
(2) incorporación/nacionalidad (CAC), (3) certificación/lista de dispositivos aprobados (DPP/AMWA) y
(4) el incumbente a honorario de éxito (retail), éste es **el esquema propietario del estándar de
pago**: no hay barrera legal para escribir el código, pero **el documento normativo contra el que
habría que validar no es redistribuible**. Es la más barata de rodear de las cinco —se rodea
comprando el toolkit— y la más fácil de no ver, porque **el repo se ve permisivo y lo es**: lo que no
es abierto está *fuera* del repo.

### La trampa del vertical, reproducida por segunda pasada consecutiva

Pasada 22: el PMS abierto más estrellado del vertical (`Qloapps/QloApps`, 14.538★) es **OSL-3.0** y no
se puede empaquetar. Pasada 23, mismo patrón en la capa de logística:

| Plataforma | ★ | Licencia | ¿Empaquetable? |
|---|---|---|---|
| [`frappe/erpnext`](https://github.com/frappe/erpnext) | **41.815** | **GPL-3.0** | No |
| [`fleetbase/fleetbase`](https://github.com/fleetbase/fleetbase) | **5.050** | **AGPL-3.0** | No — copyleft de red |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | 1.155 | **Apache-2.0** | **Sí** |
| [`mdambro/dambro-freightbroker`](https://github.com/mdambro/dambro-freightbroker) | 0 | **Apache-2.0** | Sí, pero 0★ |

⇒ **Los dos más estrellados de la capa de plataforma suman 46.865★ y ninguno es tomable; el único
Apache con tracción tiene 1.155★ y no trae módulo de carga aérea.** Es la misma forma que el plano de
la franja encontró en hotelería, y van **dos planos consecutivos**: en este vertical, la tracción y la
permisividad están anticorrelacionadas en la capa de plataforma. **Propiedad candidata de la KB, no
ley: hace falta un tercer plano para sostenerla.**

## 2026-12-03 — vigesimosegunda pasada (plano de la franja: el censo son 13 repos, el mejor activo es un corpus de fixtures y el más estrellado del vertical es OSL-3.0)

### El censo completo del plano, por licencia

| Grupo | Cuántos | Licencias medidas | Veredicto para un entregable |
|---|---|---|---|
| Formato de cable SSIM | 4 | 2 × **GPL-3.0**, 2 × **MIT** | Los MIT **no** hablan SCR; los GPL sí |
| Optimización (franja/puerta/pista) | 7 | **0 licencias**, 7 sin fichero | **Ninguno tomable** |
| Plataforma PMS abierta | 3 vivos + 1 muerto | **Apache-2.0**, Apache-2.0, **OSL-3.0** | Dos tomables, el más estrellado no |

### Los permisivos del formato de cable: dos, y ninguno hace lo que hace falta

- [`skhrvg/iata-ssim`](https://github.com/skhrvg/iata-ssim) — **MIT**, 2★, 75 ficheros, commit
  2026-05-14. TypeScript, tipado, con validación y vocabulario de Chapter 2. **Es el mejor código
  del plano y sólo cubre el capítulo 7.** Su hoja de ruta promete SSM (cap. 4), ASM (cap. 5) y
  **SCR (cap. 6)** como submódulos; hoy `src/` sólo tiene `src/sds/`.
- [`ezzaze/ssim-parser`](https://github.com/ezzaze/ssim-parser) — **MIT**, 3★, 31 ficheros, commit
  2026-04-03. PHP, extrae horarios. Curiosidad de metadato: su `LICENSE.md` dice
  `Copyright (c) ezzaze <me@ezzaze.com>` **sin año**, con lo que el cómputo de plazos es
  indeterminable desde el fichero.

### El copyleft, que es donde está la capacidad

- [`rok/ssim`](https://github.com/rok/ssim) — **GPL-3.0**, 23 ficheros, commit **2023-03-08**,
  estrellas **no obtenibles (422)** y **vivo**. Añade `ssim/regexes.py` (que el original no tiene)
  con los ocho tipos de mensaje `SAL|SAQ|SCR|SHL|SIR|SMA|WCR|WIR`, más fixtures de tres
  coordinadores.
- [`ramonvanschaik/ssim`](https://github.com/ramonvanschaik/ssim) — **GPL-3.0**, **0★ / 28 forks**,
  20 ficheros, commit **2017-05-23**. La relación 0★/28f es el dato: **la gente lo forkea para
  usarlo y no lo marca**. En este plano las estrellas no miden adopción.
- Licencia **byte a byte idéntica** entre original y fork: 35.134 B, sha256 `8cb3fb032c19`, texto
  canónico GPL-3.0 «Version 3, 29 June 2007». Una sola sha para los dos.

### ★★★ Calibración de sha **entre industrias**, y es la primera de la flota

El `license.txt` de [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms) mide
**11.358 B, sha256 `cfc7749b96f6`** — **los mismos bytes exactos** que la KB de **retail** registró
de forma independiente en `hzbarcea/x12-parser` (plano de fondos comerciales) y, antes, en su plano
de valor almacenado. **Dos industrias, tres planos, tres caminos independientes, una sha.** Hasta
ahora la calibración cruzada se había logrado *dentro* de una KB; ésta es **entre KBs**, y confirma
el método: **hash o nada**.

Y confirma además el arreglo del matcher que retail dejó anotado: el fichero se llama
`license.txt` **en minúscula y con sufijo**. Un matcher que exija `LICENSE` exacto lo pierde. El
patrón correcto, que usé: `^(licen[cs]e|copying|unlicense|notice)[^/]*$`.

### Quinta talla de Apache-2.0 en el registro de la flota, y hay que leerla

[`TelivityAI/haip`](https://github.com/TelivityAI/haip) — **Apache-2.0**, 63★, 1.878 ficheros,
commit 2026-11-29. Su `LICENSE` mide **10.760 B, sha256 `856482d34bf7`**: talla **nueva**, no
vista antes en la flota. `grep APPENDIX` = **0** (sin apéndice) pero **sí** trae la estrofa
«you may not use this file except in compliance with the License» incorporada. Buscadas
expresamente cláusulas de alcance añadido (`you may not use ... except in connection with`,
`customer`, `consent`, `telemetry`): **ninguna**. ⇒ **concesión completa.** Quinta talla distinta en
el registro y la talla **sigue sin separar nada**: hay que leer por dos cosas, alcance añadido y si
apunta al texto canónico.

### Refinamiento de la lección 11 de retail (NOTICE), porque genera falsos positivos

Retail dejó dicho: «añadir `NOTICE` a todo barrido de licencias». Correcto, **pero hay que anclarlo
a la raíz**. En `Kamra-PMS/kamra-pms` el barrido por ruta encontró **12 ficheros con «notice»** y
**nueve con lenguaje de consentimiento** — y **ninguno es un NOTICE de licencia**: son
`PrivacyNotice.tsx` y sus traducciones i18n (`bn`, `hi`, `kn`, `ml`, `mr`, `ta`, `te`), es decir
**avisos de privacidad del producto**. No hay NOTICE en la raíz. ⇒ **barrer `^notice[^/]*$` en la
raíz; un `notice` en cualquier ruta es interfaz de producto, no término vinculante.**

### El más estrellado del vertical, y la trampa

[`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) — **14.538★ / 847 forks**, `pushed_at`
2026-11-20, y **OSL-3.0**. *Open Software License 3.0*: copyleft fuerte, con disparador por **uso
en red**. **Primer OSL-3.0 del registro de esta KB** y **fuera** del conjunto MIT/Apache/BSD.
El PMS abierto con más tracción del vertical no se puede empaquetar en un entregable, y los dos
que sí (Apache-2.0) suman 184★ entre ambos.

### Divergencia `pushed_at` vs último commit real (regla de la pasada 8, reproducida)

| Repo | `pushed_at` | Último commit en la rama por defecto | Divergencia |
|---|---|---|---|
| `ezzaze/ssim-parser` | 2026-04-04 | 2026-04-03 | ~1 día (sano) |
| `skhrvg/iata-ssim` | 2026-05-14 | 2026-05-14 | ninguna |
| `Kamra-PMS/kamra-pms` | 2026-12-02T17:28 | 2026-12-02 22:58 +0530 | ninguna; **vivo hoy** |
| `TelivityAI/haip` | n/d (no leído) | 2026-11-29 | no medida |
| `ramonvanschaik/ssim` | 2017-05-23 | 2017-05-23 | ninguna |

Esta vez **no** hubo divergencia grande, y conviene decirlo: la regla de la pasada 8 es una
advertencia, no una ley. Lo que **sí** se repitió es el otro riesgo: `Kamra-PMS` tenía `pushed_at`
de **hace horas** y estuve a punto de escribir «commiteado hoy» sin comprobar la rama.

## 2026-12-03 — vigesimoprimera pasada (plano del tributo de pernoctación: el censo completo son 23 repos, el mejor es un dataset alemán CC-BY y el más estrellado no tiene licencia)

**El censo, no una muestra.** Barrido `in:name` sobre catorce términos en cinco idiomas
(`soggiorno`, `tourist-tax`, `touristtax`, `lodging-tax`, `occupancy-tax`, `visitor-levy`,
`city-tax`, `alloggiati`, `hospedajes`, `stay-tax`, `kurtaxe`, `visitax`, `pernottamento`,
`ricestat`), más el barrido `in:name,description,readme` que descarté por ruido. **Licencias
leídas del fichero con el emparejador corregido de retail** —`^(licen[cs]e|copying|unlicense|notice)[^/]*$`—
y último commit tomado de la **rama default** de un clon `--depth 1`, no de `pushed_at`.

### Los permisivos: ocho, y uno vale más que los otros siete juntos

| Repo | Licencia (**fichero leído**) | ★ | Rama | Último commit | Qué es |
|---|---|---|---|---|---|
| [`keysethq/kurtaxe-daten`](https://github.com/keysethq/kurtaxe-daten) | **CC-BY-4.0** (18.657 B `9ba9550ad484`) | 0★ | `main` | **2026-12-01** | **351 localidades alemanas** medidas, JSON y CSV, con cita literal de la Satzung, sha256 del PDF y fecha de verificación por tarifa |
| [`benstaydev/japan-stay-tax`](https://github.com/benstaydev/japan-stay-tax) | **MIT** (1.069 B `4db239105de4`) | 1★ | `main` | **2026-12-02** | 宿泊税 japonés por municipio. **Se movió desde la pasada 20**, que lo registró al 2026-11-03 |
| [`tmillan123/SES-hospedajes-assistant`](https://github.com/tmillan123/SES-hospedajes-assistant) | **MIT** (1.067 B) | 1★ | `main` | 2026-08-21 | Valida datos de registro de huéspedes y genera el envío a **SES.HOSPEDAJES** (RD 933/2021 español) |
| [`fracabu/tassa-soggiorno-calculator`](https://github.com/fracabu/tassa-soggiorno-calculator) | **MIT** (1.074 B `2dca8c8d0f29`) | 1★ | `main` | 2025-12-19 | Imposta di soggiorno de Roma, 70 ficheros |
| [`fracabu/tassa_soggiorno_app`](https://github.com/fracabu/tassa_soggiorno_app) | **MIT** (1.074 B `2dca8c8d0f29`, **bytes idénticos al anterior**) | 1★ | `main` | 2025-12-19 | La misma cuenta, en Streamlit, 6 ficheros |
| [`zumatt/generatore-schedine-alloggiati-web`](https://github.com/zumatt/generatore-schedine-alloggiati-web) | **MIT** (1.069 B `714b499b936c`) | 1★ | `main` | 2025-04-18 | Genera las *schedine* en txt para el portal de la Questura. **Nada sale del navegador** |
| [`casazen/backend`](https://github.com/casazen/backend) | **MIT** (1.063 B `be850e8d4cfc`) | 0★ | **`develop`** | **2026-12-02** | Backend de gestión de alojamiento con imposta por comune. 107 MB de árbol |
| [`dxw/visitor-levy-prototypes`](https://github.com/dxw/visitor-levy-prototypes) | **MIT** (`LICENCE.txt` 1.105 B `6dc768320ae8`) | 0★ | `main` | 2025-09-18 | **ARCHIVADO.** Diseño del levy galés por la Welsh Revenue Authority |

### El copyleft y los sin licencia: donde está la masa y por qué no sirve

| Repo | Licencia (**fichero leído**) | ★ | Último commit | Qué es |
|---|---|---|---|---|
| [`connectis/ricestat`](https://github.com/connectis/ricestat) | **NINGUNA** (0 ficheros de licencia en 159) | **13★**, 8 forks | 2026-08-27 | **El protocolo XML** del movimiento turístico: Istat **e imposta di soggiorno** |
| [`pvilas/hospedajes`](https://github.com/pvilas/hospedajes) | **GPL-3.0** (35.149 B `3972dc9744f6`) | 6★ | 2023-05-12 | Sistema español de información de hospedajes y alquiler de vehículos |
| [`SergioArc69/invio_schedine-alloggiatiweb`](https://github.com/SergioArc69/invio_schedine-alloggiatiweb) | **GPL-3.0** (35.149 B `3972dc9744f6`, **idéntico al anterior**) | 4★ | 2026-03-31 | Envío de schedine y descarga del recibo |
| [`darkrei08/cron-alloggiati-web-worker`](https://github.com/darkrei08/cron-alloggiati-web-worker) | **AGPL-3.0** (34.523 B `0d96a4ff68ad`) | 0★ | **2026-12-02**, rama `dev` | Worker Python de recuperación y archivo de recibos |
| [`marcuson/alloggiatiweb-helpers`](https://github.com/marcuson/alloggiatiweb-helpers) | **GPL-3.0 ALTERADA** (34.887 B `45f905a3ad35`) | 0★ | 2023-10-06 | Helpers. **Documento de licencia modificado**, ver `agents/trending.md` |
| [`gianpietrocollavini/tassa-soggiorno`](https://github.com/gianpietrocollavini/tassa-soggiorno) | **NINGUNA** (0 en 11 ficheros) | 0★ | 2026-10-25 | PWA offline: registra estadías, calcula, **emite el Modello 21** y el resumen trimestral |
| [`ettorepuccetti/ricestat-integration`](https://github.com/ettorepuccetti/ricestat-integration) | **NINGUNA** | 0★ | 2024-01-30 | Cliente de ricestat: lee un XML y llama al webservice |
| [`Timon-max/City-Tax-Checker---Programming-Foundations-Project`](https://github.com/Timon-max/City-Tax-Checker---Programming-Foundations-Project) | **NINGUNA** (0 en 20) | 0★ | **2026-12-02** | Proyecto de curso: cruza el listado del PMS contra las fichas. **La tarifa de 4,20 CHF está marcada como supuesto a confirmar por el propio autor** |
| [`craftdesignweb/swiss-tourist-tax`](https://github.com/craftdesignweb/swiss-tourist-tax) | **NINGUNA** | 0★ | 2026-10-14 | Tasa suiza, 25 ficheros |
| [`rudrakashsinghsolanki1931-cmdi/Tourist-Tax`](https://github.com/rudrakashsinghsolanki1931-cmdi/Tourist-Tax) | **NINGUNA** | 0★ | 2026-04-11 | «Auto-collects tourist tax per night for municipal governments», 10 ficheros |
| [`nicolapiccolboni/verona-tassa-soggiorno`](https://github.com/nicolapiccolboni/verona-tassa-soggiorno) | **NINGUNA** | 0★ | 2026-01-24 | Verona. **2 ficheros** |
| [`MicheleCoppola17/TouristTaxManager`](https://github.com/MicheleCoppola17/TouristTaxManager) | **NINGUNA** | 0★ | 2026-01-21 | 22 ficheros |
| [`2scocx/TouristTaxVenice`](https://github.com/2scocx/TouristTaxVenice) | **NINGUNA** | 0★ | 2024-04-18 | Calcula la tasa de un alojamiento concreto en Venecia |
| [`Kenneth-Rakentine/30_Night_Occupancy_Tax_Calculator`](https://github.com/Kenneth-Rakentine/30_Night_Occupancy_Tax_Calculator) | **NINGUNA** (3 ficheros) | 0★ | 2026-02-12 | **El único repo de NA del plano**: elegibilidad de la exención de 30 noches parseando el folio |
| [`AOP90/canton-lodging-tax-redesign`](https://github.com/AOP90/canton-lodging-tax-redesign) | **NINGUNA** (**1 fichero**) | 0★ | 2026-10-26 | — |
| [`csabasidor/occupancy_tax_payers_identifier`](https://github.com/csabasidor/occupancy_tax_payers_identifier) | **NINGUNA** | 1★ | pushed 2019-10-14 | **Del lado de la autoridad**: scripts Python y pgsql para detectar alojadores no declarados |

**Lectura de las dos tablas juntas: 23 repos vivos, 8 permisivos, y el techo de estrellas de todo
el plano es 13★ — que es justamente el que no tiene licencia.** La masa de forks (8, todos sobre
`ricestat`) está sobre el único artefacto que no se puede reutilizar legalmente.

### ★★★ El artefacto de la pasada: alguien construyó el dataset que la flota venía declarando imposible

`keysethq/kurtaxe-daten` resuelve el problema duro del plano, y lo resuelve con **exactamente la
disciplina que esta KB predica**. Medido, no citado:

- **351 localidades** en `v1/orte.json` (el README dice «más de 340»; el conteo real es 351).
- Campos por localidad: `slug`, `name`, `ags` (clave oficial del municipio), `state`, `district`,
  `sources`, `levy`, `lodgingTax`, `registration`, `checked`, `url`, `calculation`.
- **`sources` es un mapa de documentos tipados**, y cada uno trae `title`, `url`,
  `kind` (`municipality` / `gazette` / `federal`), `inForce`, **`sha256`**, `verifiedOn` y
  `changedOn`. Binz tiene **seis**: la Satzung consolidada, tres Änderungssatzungen del boletín
  oficial, la lista federal de la Bundesnetzagentur y la Fremdenverkehrsabgabe.
- **Cada tarifa y cada exención llevan la frase literal de la Satzung** en un campo `quote`:
  «Die Kurabgabe beträgt pro kurabgabepflichtiger Person und Aufenthaltstag: 3,40 EUR», y la
  exención de menores «Kinder bis zur Vollendung des 3. Lebensjahres (3. Geburtstag - 1 Tag)».
- **`calculation`** es la reducción ejecutable de esa prosa: `countsDepartureDay`, `maxDays`,
  `maxPerStay`, `childLimits`, periodos con rangos `MM-DD` y montos **en céntimos**.
- **`aenderungen.json` trae 24 cambios YA DECIDIDOS con fecha futura**, con `before`/`after` en
  céntimos y la cita del boletín: p. ej. Bad Bocklet 280→290 céntimos **desde 2027-01-01** por la
  Verordnung bávara del **2026-09-03** (Bayerisches GVBl. 18/2026, p. 593).
- El `v1/orte.csv` baja al grano operativo: una fila **por localidad Y temporada**, con
  `bezirk` (Kurzone I / Kurzone II), `zeitraeume`, `erwachsene_eur`, bandas de edad
  (`0-11: 0.00; 12-17: 1.31`), `an_und_abreisetag_zaehlen`, `hoechstens`, `gilt_ab` y
  `geprueft_am`.
- **Es un espejo diario** de `keyset.cloud/kurtaxe/v1/` por GitHub Action que **commitea sólo si
  algo cambió**, así que el historial de git **es** el registro de cambios normativos.
- Sin clave, sin registro, **CORS para cualquier origen**, servible por jsDelivr.
- **CC-BY-4.0, comercial permitido**, atribución «Keyset, keyset.cloud/kurtaxe».

**Esto refuta localmente la regla de la pasada 8 de retail** («sin dataset público no hay nada que
envolver»): aquí el dataset público **no existía y alguien lo fabricó**, documento por documento,
con hash. **Para Globant es la pieza de partida más valiosa de cualquier plano de cumplimiento de
esta KB** — y cubre **un** país.

### El protocolo que ya resolvió el problema hace diez años, y no se puede usar

`connectis/ricestat` nació del proyecto **UPI Toscana** para unificar el intercambio del
movimiento turístico con Questura, Istat y Comuni. Lo medido en el repo:

- **`webci.xsd`, 41.586 B**, con tipos `ImpostaSoggiornoType`, `ValoreImpostaUnitaria` y
  `CodiceImpostaSoggiorno`.
- Las especificaciones de **AlloggiatiWeb** son «la ossatura» de la que parte, y las
  codificaciones de naciones y comuni son las de AlloggiatiWeb.
- **El primitivo que nadie más tiene:** `esempio_lettura_regolamento_imposta` contiene una
  consulta cuyo criterio es `<ImpostaSoggiorno Comune="409052015" />` — es decir, **se le pide al
  servidor EL REGLAMENTO del tributo de un comune**, indexado por código ISTAT de nueve cifras.
  Nadie codifica 8.000 tarifas: **se pregunta por la norma.**
- Y modela la **tardanza**: el `CriterioEventiType` documenta que la respuesta trae la fecha en
  que cada declaración mensual fue registrada, «che è ciò che distingue una dichiarazione
  tempestiva da una tardiva».
- «Il protocollo è in esercizio da oltre dieci anni.»

**Dos razones por las que, pese a todo eso, no es una dependencia:** no tiene **ninguna
licencia** —nada en 159 ficheros— y su propio README **declara obsoleto el material del repo** y
manda la documentación viva a un portal (`ws.unicom.uno`). **El formato de cable del plano existe,
está tipado, lleva diez años en producción, y está fuera de alcance legal.**

### La capa horizontal, que sí es usable

[`invopop/gobl`](https://github.com/invopop/gobl) — **Apache-2.0** (`LICENSE` 11.357 B
`c71d239df917`), **323★**, 92 forks, commit en `main` **2026-12-02** — es la librería de
documentos fiscales (GOBL, Go Business Language) con modelo de impuestos por jurisdicción. **No
sabe nada de pernoctaciones**, igual que en la pasada 10 los motores de precio horizontales no
sabían de viajes. Es el sustrato correcto para **emitir** el comprobante con la línea de tributo;
no resuelve **qué** tributo.

**Y su `NOTICE` (1.130 B `27d6d5d23524`) es el contraejemplo limpio del modo 11 de retail:** sólo
atribución y lista de componentes de terceros, **sin un solo término vinculante**. Retail halló un
consentimiento de telemetría escondido en un `NOTICE`; aquí el `NOTICE` hace exactamente lo que
debe. **La regla «barrer siempre el NOTICE» queda confirmada con los dos signos.**

### Controles de bytes de la pasada

**Siete ficheros MIT, cinco tamaños, seis hashes.** La calibración más fina que ha hecho esta KB:

| Bytes | sha256 | Repo | Titular |
|---|---|---|---|
| 1.063 | `be850e8d4cfc` | `casazen/backend` | — |
| 1.067 | — | `tmillan123/SES-hospedajes-assistant` | `2026 tmillan123` |
| **1.069** | `4db239105de4` | `benstaydev/japan-stay-tax` | `2026 Ben Stay Dev` |
| **1.069** | `714b499b936c` | `zumatt/generatore-schedine-alloggiati-web` | `2025 Matteo Subet` |
| 1.074 | `2dca8c8d0f29` | `fracabu/tassa-soggiorno-calculator` | `2025 Francesco Capurso` |
| 1.074 | `2dca8c8d0f29` | `fracabu/tassa_soggiorno_app` | `2025 Francesco Capurso` |
| 1.105 | `6dc768320ae8` | `dxw/visitor-levy-prototypes` | `2014 Crown Copyright (GDS)` |

**Las dos filas de 1.069 B son la prueba más limpia que esta flota va a conseguir de que el tamaño
no identifica una concesión:** el `diff` entre ambas es **una sola línea**, la del titular, y
coincide en longitud por casualidad —«2026 Ben Stay Dev» y «2025 Matteo Subet» miden lo mismo—.
Y las dos filas de 1.074 B son **bytes idénticos en dos repos distintos**, lo que valida el método
por el otro lado. **Hash o nada**, quinta pasada consecutiva.

**La cadena AGPL gana un cuarto eslabón, y es una identidad entre industrias.** El `LICENSE` de
`darkrei08/cron-alloggiati-web-worker` mide **34.523 B** `0d96a4ff68ad` y es **byte-idéntico** al
AGPL-3.0 que la KB de automotive registró en `OCA/fleet`. Contra `liketrek/TREK` (34.522 B
`4df3c306ddda`, registrado por la pasada 20 de esta misma KB) hay **un byte y un hash distinto**.
Cuatro ficheros AGPL-3.0, tres tamaños en un rango de 263 B, **y dos de ellos idénticos a través
de dos industrias, alcanzados por separado.**

**GPL-3.0:** 35.149 B `3972dc9744f6` **repetido exacto** en un repo italiano de la Questura y en
un sistema español de hospedajes —dos repos sin relación, mismos bytes— frente a los 34.887 B
`45f905a3ad35` del documento alterado.

### Ruido de instrumento: `soggiorno` es un homógrafo, y arruina el conteo

**`soggiorno` significa «estadía» en *imposta di soggiorno* y «residencia» en *permesso di
soggiorno*.** De los diez primeros resultados de `soggiorno in:name`, **cuatro son herramientas
de permiso de residencia** y no tienen nada que ver con el tributo. Misma clase de defecto que el
`tenan` → «multi-tenant» de retail y el PLU dentro de «plugin»: **anclar las dos mitades del
término y no fiarse del conteo crudo.** Con el ruido descontado, el plano es más virgen de lo que
el barrido sugiere.

## 2026-12-02 — vigésima pasada (plano del ancla de confianza: el ecosistema rico está del lado doméstico y el hueco está del lado internacional)

**Lo que mide esta sección.** El plano del ancla de confianza parte la infraestructura de
identidad del viajero en **dos mitades con la misma criptografía y masas de código opuestas**:
la credencial **internacional** (pasaporte, ICAO Doc 9303, autenticación pasiva contra CSCA) y
la credencial **doméstica** (mDL, ISO/IEC 18013-5, mdoc). Las dos resuelven «verificar una
credencial emitida por un Estado». Una tiene 8★ en su capa de ancla. La otra tiene 383★ en su
capa de verificación, toda Apache-2.0.

### Mitad doméstica: el ecosistema que sí existe (todo permisivo, todo vivo)

| Repo | Licencia (leída por bytes) | ★ | Forks | Push | Issues | Lenguaje |
|---|---|---|---|---|---|---|
| [procivis/one-core](https://github.com/procivis/one-core) | Apache-2.0 (`LICENSE`, 11.340 B, `d3685c06c1d8`) | 164 | 16 | 2026-11-25 | 2 | Rust |
| [auth0-lab/mdl](https://github.com/auth0-lab/mdl) | Apache-2.0 (`LICENSE`, **10.176 B** recortado, `1c46d7b2bed9`) | 91 | 19 | 2026-05-21 | 24 | TypeScript |
| [a-sit-plus/vck](https://github.com/a-sit-plus/vck) | Apache-2.0 (`LICENSE`, 11.358 B, `cfc7749b96f6`) | 79 | 13 | 2026-12-01 | 34 | Kotlin |
| [IdentityPython/pyMDOC-CBOR](https://github.com/IdentityPython/pyMDOC-CBOR) | Apache-2.0 (`LICENSE`, 11.357 B, `c71d239df917`) | 23 | 21 | 2026-12-01 | 3 | Python |
| [spruceid/isomdl](https://github.com/spruceid/isomdl) | MIT *O* Apache (`LICENSE-MIT`, 1.077 B, `676754eca7ae`) | 18 | 20 | 2026-10-26 | 39 | Rust |
| [stelauconseil/mdoc-web-verifier](https://github.com/stelauconseil/mdoc-web-verifier) | Apache-2.0 (`LICENSE`, 11.356 B, `ad9379625a97`) | 8 | 7 | 2026-11-13 | 0 | JavaScript |

**Seis repos, 383★, seis licencias permisivas leídas por bytes, cuatro pusheados en las últimas
tres semanas.** Tres son europeos (A-SIT Plus es austríaco, Procivis suizo, Stelau francés): **la
mitad doméstica de este plano es un activo EMEA.**

### Mitad internacional: la capa del ancla, completa, en cinco filas

**Esto no es una muestra: son todos los repos que existen.** `csca masterlist` = 3,
`icao pkd` = 2, y la unión es exactamente esto:

| Repo | Licencia (leída por bytes) | ★ | Push | Qué hace |
|---|---|---|---|---|
| [Eginn-33/csca-masterlist-tools](https://github.com/Eginn-33/csca-masterlist-tools) | MIT (`LICENSE`, 1.065 B, `7b35ff80ecf7`) | 4 | 2026-09-18 | Abre una `.ml` y exporta los CSCA como PEM + manifiesto TSV |
| [nicocha/CSCA-masterlist](https://github.com/nicocha/CSCA-masterlist) | **SIN FICHERO DE LICENCIA** (árbol de raíz) | 3 | 2025-05-07 | Decodifica el LDIF de ICAO |
| [li0ard/icaopkd](https://github.com/li0ard/icaopkd) | MIT (`LICENSE`, 1.073 B, `217a4e04fe38`) | 0 | 2025-12-06 | Helper de *master lists* del PKD, en TS |
| [ciarancarolan/eMRTD-PKD](https://github.com/ciarancarolan/eMRTD-PKD) | MIT (`LICENSE`, 1.070 B, `ca7a3be0d20a`) | 1 | **2020-11-10** | Ejemplos de manejo de claves públicas |
| [theinfinityway/csca](https://github.com/theinfinityway/csca) | **SIN FICHERO DE LICENCIA** (árbol de raíz) | 0 | 2025-08-25 | Volcado de la *master list* del BSI |

**Suma: 8★. Dos sin licencia. Uno muerto desde 2020. Permisivos y vivos: DOS.** Y la capa de la
credencial del futuro —`digital travel credential`— tiene **un (1) repo**:
`aatudoz/Digital-Travel-Credential-PKI-Simulation`, **0★, sin licencia**, descrito por su autor
como «PKI/DTC ymmärtämistyö» (*trabajo de comprensión* en finés). **El estándar que ICAO propone
para reemplazar el pasaporte tiene, hoy, como única implementación pública localizable, el
ejercicio de clase de una persona.**

### Los lectores: donde sí hay masa, y la mitad no se puede usar

| Repo | Licencia (leída por bytes) | ★ | Forks | Push | Apto para entregable cerrado |
|---|---|---|---|---|---|
| [AndyQ/NFCPassportReader](https://github.com/AndyQ/NFCPassportReader) | MIT (`LICENSE`, 1.065 B, `a7a07ad69b68`) | 869 | 338 | 2026-11-16 | **Sí** |
| [bettse/passy](https://github.com/bettse/passy) | GPL-3.0 (`LICENSE`, 35.149 B, `3972dc9744f6`) | 111 | 37 | 2026-12-01 | **No** (copyleft) |
| [ZeroPass/dmrtd](https://github.com/ZeroPass/dmrtd) | **LGPL-3.0 (7.626 B `cdf5f28bf70c`) *o* Comercial de pago (2.097 B `7086b0d2a725`)** | 98 | 82 | 2025-07-22 | **No sin negociar** |
| [E3V3A/JMRTD](https://github.com/E3V3A/JMRTD) | **SIN FICHERO DE LICENCIA** (probado por árbol de raíz) | 88 | 76 | 2021-06-23 | **No** |
| [frankmorgner/openpace](https://github.com/frankmorgner/openpace) | GPL-3.0 (`COPYING`, **36.092 B**, `0a4eb9f09317`) | 86 | 36 | 2026-11-03 | **No** (copyleft) |
| [aveao/passauf](https://github.com/aveao/passauf) | MIT **sin título** (1.048 B `e2eff7937de1`) | 21 | 1 | 2026-10-25 | **Sí** |
| [beaujeant/pypassport](https://github.com/beaujeant/pypassport) | MIT (1.066 B `53da33214b2e`) | 19 | 5 | 2026-09-07 | **Sí** |
| [gmrtd/gmrtd](https://github.com/gmrtd/gmrtd) | MIT (1.062 B `608cc57354cf`) | 41 | 16 | 2026-11-29 | **Sí** |

**De los cinco lectores más estrellados, CUATRO no entran en un entregable propietario** (uno
GPL, uno LGPL-o-pago, uno sin licencia, uno GPL). **El más estrellado del mundo
(`NFCPassportReader`, 869★, MIT) sí entra — y es iOS solamente.** Para Go y servidor, el único
permisivo con mantenimiento visible del ancla es `gmrtd/gmrtd`, con 41★.

### Sellos visibles (VDS): la capa de papel, y el único gobierno que publicó código

| Repo | Licencia (leída por bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [tsenger/vdstools](https://github.com/tsenger/vdstools) | Apache-2.0 (`LICENSE`, 11.357 B, `58d1e17ffe51`) | 16 | 2026-11-14 | **Parsea Y GENERA** VDS. El único que genera. |
| [li0ard/vds](https://github.com/li0ard/vds) | MIT (`LICENSE`, 1.073 B, `217a4e04fe38`) | 2 | 2026-09-28 | Navegador, node, bun |
| [kurzdigital/vds-jvm](https://github.com/kurzdigital/vds-jvm) | MIT (1.093 B, `2a763383096c`) | 2 | 2026-03-02 | VDS y VDS-NC |
| [australian-passport-office/vds-nc-reader-library-android](https://github.com/australian-passport-office/vds-nc-reader-library-android) | Apache-2.0 (`LICENSE.txt`, 11.355 B, `3a4fc044197d`) | 1 | **2022-03-20** | **La Oficina de Pasaportes de Australia publicando Apache-2.0** |

**El hallazgo de gobierno abierto, con su matiz:** la **Australian Passport Office** es el único
organismo emisor del censo que publicó una librería permisiva. Pero es **VDS-NC solamente** (el
sello de papel/QR, **no el chip**) y **no se toca desde 2022-03-20**: es un artefacto
**publicado y abandonado**, útil como referencia y no como dependencia.

### Controles de bytes, y uno rompe la última regla que quedaba

- **Apache-2.0 con el MISMO TAMAÑO y HASHES DISTINTOS, por primera vez en el registro de la
  flota:** `tsenger/vdstools` da **11.357 B `58d1e17ffe51`** y `IdentityPython/pyMDOC-CBOR` da
  **11.357 B `c71d239df917`**. **El pase 21 de legal concluyó que «ni la etiqueta ni el tamaño
  identifican una concesión»; esto lo prueba del modo más fuerte posible: dos ficheros del mismo
  tamaño exacto con bytes distintos.** Formas de Apache-2.0 vistas sólo en esta pasada: 11.358
  `cfc7749b96f6` (canónica, coincide con la de legal/automotive/education; aquí en `vck` **y** en
  `passport-chip-verify`), 11.357 `c71d239df917`, 11.357 `58d1e17ffe51`, 11.356 `ad9379625a97`,
  11.355 `3a4fc044197d`, 11.345 `b01977b823af`, 11.343 `c840a44f6f30`, 11.340 `d3685c06c1d8`,
  11.338 `c43d026e4570`, 11.334 `0da952158533` y 10.176 `1c46d7b2bed9` (recortada).
- **MIT repite el fenómeno, y en dos tamaños llega a TRES hashes distintos:** 1.077 B con
  `676754eca7ae` y `53a298a1bb28`; **1.065 B con `7b35ff80ecf7`, `c9a8e681039d` y `a7a07ad69b68`**;
  **1.070 B con `dd8be56280b3`, `ca7a3be0d20a` y `a072a0e937ed`**. **Tres ficheros del mismo tamaño
  exacto y bytes distintos, dos veces.**
- **Mismo autor, bytes idénticos:** `li0ard/icaopkd` y `li0ard/vds` comparten `217a4e04fe38`
  (1.073 B). **Misma organización, año distinto, hash distinto:** `gmrtd/gmrtd` es
  `608cc57354cf` (c. 2024) y sus dos repos iOS son `0ba8d2951149` (c. 2026), **los tres de 1.062
  B exactos**.
- **El GPL-3.0 de 35.149 B `3972dc9744f6` CRUZA AHORA TRES INDUSTRIAS:** esta pasada lo registra
  en **tres** repos nuevos —`mgdx/Sceau` (DE), `hddotdev/passport-emu` y `bettse/passy`— y ya
  estaba en `digidigital/openXJV` (DE) y `openjustice-in/ecourts` (IN) por legal, y en
  `mbolaric/esm-parser` (IT) y `lfeabreu/cronotacografoAPI` (BR) por automotive. **Siete repos,
  tres industrias, el mismo hash — y los tres de esta pasada se contaron uno por uno, no por
  impresión.**
- **Segunda forma de bytes de GPL-3.0:** `frankmorgner/openpace` usa `COPYING` de **36.092 B**
  `0a4eb9f09317` — **943 bytes más** que la canónica.

### Una herramienta de prueba que casi nadie tiene y este plano necesita

[`hddotdev/passport-emu`](https://github.com/hddotdev/passport-emu) (GPL-3.0, 2★, push
2026-11-24) **emula un chip eMRTD por NFC host card emulation** para probar lectores sin
documentos reales. Es **copyleft, así que no entra en el entregable** — pero como **banco de
pruebas fuera de proceso es exactamente lo que falta** cuando el equipo no puede andar con
pasaportes ajenos en el bolsillo. Mismo rol que `openXJV` en el pase 21 de legal: **oráculo de
pruebas, no dependencia.**

## 2026-12-01 — decimonovena pasada (plano de la batería en cabina: la mitad del plano con formato publicado tiene ecosistema; la mitad con umbrales es un desierto)

**Medido hoy por API de GitHub y byte-read de licencias (primera mano).** Reglas y fechas
regulatorias de este plano: **fuente secundaria** — `icao.int` e `iata.org` dan `ENOTFOUND`.

**El substrato del dato de batería — y es la única parte del plano con comunidad real:**

| Repo | Licencia (byte-read) | ★ | `pushed_at` | Nota |
|---|---|---|---|---|
| [`batterypass/BatteryPassDataModel`](https://github.com/batterypass/BatteryPassDataModel) | **CC-BY-4.0 declarada SÓLO en README; `LICENSE` AUSENTE (probado)** | **71** | 2026-09-14 | El esquema del pasaporte de baterías (Reg. UE 2023/1542). **Borrador autodeclarado.** |
| [`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass) | **Apache-2.0** 11.504 B `33255181dfdb` | 50 | 2025-09-18 | **Único con custodio institucional** (Eclipse Tractus-X) |
| [`astepe/sds_parser`](https://github.com/astepe/sds_parser) | **MIT** 1.066 B `23a86317e7c8` | **35** | 2023-10-04 | El permisivo más estrellado de la cadena DG/SDS. **Frío desde 2023.** |
| [`aarushkx/batris-project`](https://github.com/aarushkx/batris-project) | **MIT** 1.069 B `1e5eaad05a91` | 13 | 2026-09-10 | Trazabilidad de batería para DPP |
| [`ODATANO/NIGHTPASS`](https://github.com/ODATANO/NIGHTPASS) | **AUSENTE (probada)** | 10 | 2026-11-26 | App DPP del Reg. 2023/1542. Inservible como base. |
| [`satiesh-sheriff/sds-parser`](https://github.com/satiesh-sheriff/sds-parser) | **MIT** 1.071 B `ff7eda45ae1e` | 0 | 2026-11-19 | Parser SDS **sin IA**, por reglas. La capa viva. |
| [`sovietlabs/vak-laskuri`](https://github.com/sovietlabs/vak-laskuri) | **MIT** 1.079 B `19608d570a37` | 0 | 2026-10-13 | ADR por carretera (Finlandia), con datos e instantánea citados |
| [`kish210/airload`](https://github.com/kish210/airload) | **"All rights reserved"** 3.457 B `f096632405d0` (API: `NOASSERTION`) | 0 | 2026-08-20 | Peso y balance / AHM 560. **Listado para que nadie lo tome por abierto.** |

**Y el desierto, medido con `total_count` (no es silencio, es medición):**
`lithium battery watt hour calculator` **0** · `dangerous goods aviation` (`sort=updated`) **0** ·
`emergency response guidebook hazmat` **0** · `NOTOC notification to captain` **0** ·
`dangerous goods IATA DGR` **1** (0★, sin licencia) · `UN 38.3 lithium battery` **1** (2023, sin
licencia) · `airline baggage allowance api` **1** (un *mock*).

> **EL HALLAZGO DE LA PASADA, Y ES UN EXPERIMENTO NATURAL DENTRO DE UN SOLO PLANO.** La misma
> obligación física —esta batería, en este avión— cae en **dos regímenes de publicación**: el
> **deber en puerta**, donde las autoridades publican umbrales, un boletín y una marca de
> certificación → **cero oferta abierta**; y el **dato del dispositivo**, donde la UE publica un
> **formato y un modelo de datos** → **71★, Apache-2.0 con gobernanza Eclipse y cuatro repos**.
> Esto **confirma** la lección de automotive (*"el formato publicado es el foso"*) sin repetirla:
> allá se comparaban cuatro regiones, **acá se comparan las dos mitades de un mismo plano**, con
> todo lo demás constante.

**Control de bytes.** El Apache-2.0 de Tractus-X mide **11.504 B** y **NO** es el canónico de la
flota (**11.358 B** `cfc7749b96f6`, byte-idéntico en `traccar`, `timefold`, `rucinpk/driver-hours`
y `nadirnet/nadir-core`): **146 bytes de diferencia, misma etiqueta**. Del lado MIT se observaron
**diez tamaños distintos** todos etiquetados MIT (1.064 … 2.172 B). Y
[`liketrek/TREK`](https://github.com/liketrek/TREK) —**16.071★**, pusheado hoy— es **AGPL-3.0 de
34.522 B** `4df3c306ddda`, a **un (1) byte** del AGPL de `OCA/fleet` que midió automotive
(34.523 B, hash distinto). **Ni la etiqueta ni el conteo de bytes identifican una concesión:
quinta pasada consecutiva.**
## 2026-12-01 — decimoctava pasada (plano del crucero: dos repos del substrato pusheados hoy, y cero en las dos obligaciones que la ley sí exige)

**Lo que entra: el substrato de navegación, vivo y permisivo.** Signal K tiene **dos repos
pusheados hoy mismo** —[`signalk-server`](https://github.com/SignalK/signalk-server)
(Apache-2.0, 10172 B, 452★/231f) y [`freeboard-sk`](https://github.com/SignalK/freeboard-sk)
(Apache-2.0, 11562 B, 70★/60f)— y `org:SignalK` tiene **61 repos** con los primeros todos
Apache-2.0. La familia de cartas electrónicas es el movimiento real del trimestre y es **toda
MIT**: [`s57-parser`](https://github.com/devladpopov/s57-parser) (20★, push 2026-11-25, cubre
**S-57 y S-101**), [`tile57`](https://github.com/beetlebugorg/tile57) (14★, Zig, 2026-09-23) y
[`chartplotter`](https://github.com/beetlebugorg/chartplotter) (7★, Go, 2026-11-01).

**Y la contracara, medida el mismo día: cero.** `IMO DCS MRV` = **0 repos en todo el mundo**.
`SafeSeaNet maritime single window` = **0**. `EMSA maritime` = **0**. `MLC seafarer` = **0**.
`EU ETS maritime emissions` = **3** en total, con el primero a 7★ y **sin archivo de licencia**.
El substrato que dice *dónde está el buque* está mantenido al día; la capa que dice
*cuánto debe y a quién se lo reporta* no existe. **Las dos cosas se midieron en la misma hora.**

**Corrección de método que vale para toda la flota de KBs: el chequeo de licencia en la raíz
tira activos.** [`OpenCPN/OpenCPN`](https://github.com/OpenCPN/OpenCPN) —1520★/656f, push
2026-11-30, el chartplotter de referencia del mundo marino— **no tiene archivo de licencia en
la raíz**: 4 ramas × 7 nombres devuelven 404. El texto existe, es GPL-2.0 y está en
**`data/license.txt`** (29486 B leídos, «This program is distributed under the terms of the
GPL v2», GNU GPL Version 2, June 1991). GitHub lo detecta igual. Octava forma de la puerta de
licencia y **la segunda vez que el error va en la dirección cara** (descartar algo bueno),
después de `louisaxel-ambroise/epcis` en el pase 16 de la KB de healthcare.

**La colisión de la semana, para que nadie la vuelva a pagar.** `marina management` = 74 y el
primero, con **2.453★**, es un **temporizador Pomodoro para Chrome**
([`schmich/marinara`](https://github.com/schmich/marinara)). `port community system` = 154 con
los tres primeros siendo un port de Node.js, un `.config` de OpenWrt y el SDK de robótica FTC.
`port call optimization` = 34, encabezado por **snes9x**. En GitHub, *port* casi nunca es un puerto.

## 2026-11-30 — decimoséptima pasada (plano de la liquidación interlineal: la capa de neteo nació en 2026 y ninguno pasa de 2★)

**Lo que entra: cinco motores de neteo, cuatro creados este año.** El neteo multilateral —resolver
el círculo «A debe a B, B a C, C a A» en un movimiento— es exactamente lo que hace la ICH, y es
matemática pública. Esto es todo lo que hay:

| Repo | Licencia (archivo leído) | Stars | Creado | Último push | Nota |
|------|--------------------------|-------|--------|-------------|------|
| [SetOff-Org/setoff-engine](https://github.com/SetOff-Org/setoff-engine) | Apache-2.0 (11.357 B) | 1 | 2026-10-06 | 2026-11-03 | Entra primero por licencia y claridad. Neteo multilateral determinista, multi-lenguaje |
| [kilimanelson/smart-clearing-settlement-engine](https://github.com/kilimanelson/smart-clearing-settlement-engine) | MIT (1.103 B) | 2 | 2026-10-23 | 2026-10-23 | Entra. Obligaciones interbancarias a escala. Creado y pusheado el mismo día |
| [raldisk/iso20022-settlement-engine](https://github.com/raldisk/iso20022-settlement-engine) | MIT (`LICENSE`@**master**) | 1 | 2026-05-16 | 2026-05-22 | Entra. Neteo **bilateral** en PyFlink — no multilateral, leer antes de proponer |
| [yashish/NetSettlr](https://github.com/yashish/NetSettlr) | **GPL-3.0** (35.148 B) | 0 | 2026-05-24 | 2026-05-30 | Entra con advertencia: **copyleft fuerte**, no embeber en producto cerrado |
| [antoniokuo/fx-multilateral-netting-engine](https://github.com/antoniokuo/fx-multilateral-netting-engine) | **ningún archivo de licencia** | 1 | 2026-06-03 | 2026-07-06 | Entra sólo como referencia de diseño (grafos, multi-divisa). **Sin derecho de uso** |

**La cifra de madurez de la semana.** `multilateral netting` devuelve **34** repos y **ninguno pasa
de 2★**. Es la diferencia con el pase 15: el **libro contable** está resuelto y es permisivo
(TigerBeetle 17.516★ Apache-2.0), el **neteo** no. *Un libro registra; una cámara decide quién le
paga a quién, y eso no está escrito en abierto.*

**ISO 20022 es el único estándar del plano que se publica, y por eso es el único con librerías:**
[`camt053`](https://github.com/sebastienrousseau/camt053) (dual Apache-2.0 OR MIT, 3★, **push de
hoy**) para leer extractos `camt.052/053/054`, [`Mbanq/iso20022`](https://github.com/Mbanq/iso20022)
(Apache-2.0, 6★) para generar Fedwire/FedNow — **pero sin push desde 2025-07-30, ~16 meses**, hay
que decirlo. Dirección: `camt` **entra** (conciliar), `pain` **sale** (ordenar); ninguna librería
abierta del conjunto hace las dos.

**Lo vertical, para que quede registrado el cero.** [`airsim/airrac`](https://github.com/airsim/airrac)
es **el único software de contabilidad de ingresos aéreos en open source del mundo**: LGPL-2.1
(`COPYING`@**master**, 26.418 B), **5★**, creado el **2011-10-15**, último push 2026-05-06. Quince
años, cinco estrellas, y es simulación, no producción. `IATA DISH`, `RET file`, `IS-XML`,
`GDS billing reconciliation`, `payment netting library`: **cero repos cada uno**. No existe
organización de GitHub para la ICH, la ACH ni ARC.

**Tendencia de fondo, y es la del plano:** este año nació la capa de neteo genérica y **no nació
nada vertical**. El dinero del interlineal se mueve por sistemas de membresía cuya especificación
se pide por mail; la aritmética es pública pero el manual no, así que el open source se detuvo en
la capa de abajo.

## 2026-11-30 — decimosexta pasada (plano del deber de cuidado: la infraestructura de aviso está madura, la de viaje no existe)

Este archivo sigue **repos de infraestructura**; los agentes y MCP de esta misma pasada están en
`agents/trending.md`. En este plano la división importa más que nunca, porque el resultado de la
pasada es precisamente que **la capa de agente está vacía y la de infraestructura está madura.**

### Lo trending de verdad: notificación, y es la pieza mejor mantenida del plano

Las tres piezas con push de esta misma semana, medidas hoy:

| Repo | ★ | Licencia | Push | Nota |
|---|---|---|---|---|
| [`binwiederhier/ntfy`](https://github.com/binwiederhier/ntfy) | **35.824** | **Apache-2.0** | 2026-11-27 | Pub-sub de notificaciones HTTP, self-hosted. Licencia limpia y verificada. |
| [`caronc/apprise`](https://github.com/caronc/apprise) | **17.913** | **BSD-2-Clause** | **2026-11-30** | Una API para ~100 servicios de notificación. Push de hoy. Licencia limpia y verificada. |
| [`dodopayments/chimely`](https://github.com/dodopayments/chimely) | 49 | AGPL-3.0 | 2026-11-29 | Bandeja de notificación in-app, un binario Rust + Postgres. Nuevo. **AGPL: contaminante para producto cliente.** |

| Repo | ★ | API dice | Push | Por qué NO entra en la receta |
|---|---|---|---|---|
| [`novuhq/novu`](https://github.com/novuhq/novu) | 40.440 | `NOASSERTION` | 2026-11-30 | Licencia **NO VERIFICADA** esta pasada (ver abajo). Es el repo más grande del plano y queda afuera por eso. |
| [`gotify/server`](https://github.com/gotify/server) | 16.243 | `NOASSERTION` | 2026-11-29 | Licencia **NO VERIFICADA** esta pasada. |

**Por qué quedaron afuera las dos más grandes:** no pude leer sus LICENSE. `curl -sI` a github.com
devuelve **403** y WebFetch devuelve **503** — los dos caminos de egreso a github.com están cerrados
en esta sesión. `NOASSERTION` en la API significa «hay licencia y el clasificador no la mapeó a un
SPDX», **no** «permisiva». Se registran como NO VERIFICADAS, no como MIT. **Resolver el LICENSE
antes de adoptarlas** es una tarea de media hora para quien tenga acceso directo a github.com, y
hasta que alguien la haga, la receta usa `ntfy` o `apprise`, que sí están verificadas.

### CAP (Common Alerting Protocol): el estándar está vivo, las librerías grandes están archivadas

CAP es el estándar OASIS con el que los Estados emiten alertas de emergencia, y es el formato
natural al que normalizar cualquier señal de riesgo de este plano. El problema es el mantenimiento:

| Repo | ★ | Licencia | Push | Estado |
|---|---|---|---|---|
| [`google/cap-library`](https://github.com/google/cap-library) | 88 | Apache-2.0 | 2019-09-23 | **ARCHIVADO** |
| [`morrissimo/NWS-CAP-parser`](https://github.com/morrissimo/NWS-CAP-parser) | 31 | MIT | **2012-11-05** | vivo nominalmente, muerto de hecho (14 años) |
| [`kelvinn/capparselib`](https://github.com/kelvinn/capparselib) | 30 | `NOASSERTION` | **2026-11-28** | **el único con mantenimiento real**, licencia NO VERIFICADA |
| [`farrel/RCAP`](https://github.com/farrel/RCAP) | 26 | sin licencia | 2020-12-27 | Ruby, sin licencia |
| [`AT-backbone/Cap-PHP-library`](https://github.com/AT-backbone/Cap-PHP-library) | 22 | GPL-2.0 | 2021-03-30 | GPL |
| [`IBM/cap`](https://github.com/IBM/cap) | 21 | Apache-2.0 | 2019-04-29 | **ARCHIVADO** |
| [`infoBMKG/data-cap`](https://github.com/infoBMKG/data-cap) | 15 | MIT | 2025-10-13 | datos CAP de la agencia meteorológica de Indonesia (APAC) |

**La lectura honesta de esta tabla:** de siete implementaciones de CAP, dos están archivadas, una
tiene catorce años, una es GPL, una no tiene licencia, y **la única mantenida tiene licencia sin
verificar**. Para un cliente que necesita CAP en producción, la recomendación defendible hoy es
**parsear el esquema XML de CAP directamente contra la especificación OASIS** — es un formato
estable y documentado — en vez de heredar una dependencia archivada. Es más trabajo y es menos
riesgo.

### La familia de clientes de feeds oficiales — el hallazgo fundacional de la pasada

Una familia completa, un autor, **Apache-2.0 en los trece repos**, todos con push de mediados de
2026. Está detallada en `repos/foundations.md`; acá va sólo lo trending y el hueco:

- **Vivos y permisivos:** INGV Italia (48★), **GDACS de la Comisión Europea** (5★), NRCan Canadá
  (2★), IGN Sismología España, Queensland Bushfire, WA DFES, y las bases genéricas GeoRSS/GeoJSON
  sync y async.
- **Archivado, y hay que decirlo:**
  [`exxamalte/python-georss-tfs-incidents-client`](https://github.com/exxamalte/python-georss-tfs-incidents-client)
  (Tasmania Fire Service, Apache-2.0, **ARCHIVADO**, último push 2025-11-01).
- **El hueco:** **cero miembros de LATAM.** Cuatro consultas lo confirman —
  `sismologia API cliente` → 0, `SSN sismos Mexico API` → 0, `SENAPRED Chile alerta` → 3 (los tres
  de 0★), `defesa civil alerta API` → 2 (ninguno es librería). El miembro LATAM de una familia
  Apache-2.0 ya existente es el aporte más barato y más defendible de todo el plano.

### Lo que el conteo de este plano enseña, al revés de las pasadas anteriores

En custodia, tripulación y equipaje el conteo **sobreestimaba** la oferta porque los términos eran
palabras corrientes. Acá los conteos son chicos *y* los hits son basura, y las dos señales
coinciden: `ISO 31030` → **0 repos**, `duty of care MCP server` → **0 repos**,
`lone worker safety app` → 2, `mass notification emergency` → 7 (el primero por estrellas es un
repo de índice de criminalidad de 2022), `reliefweb humanitarian API` → 2 (los dos son tableros de
búsqueda de empleo, no de riesgo), `panic button SOS app` → 17 (todos apps personales, ninguno
corporativo).

**La excepción instructiva:** `notification infrastructure open source` → 43, y el **primer hit por
estrellas es `terramate-io/terramate` (3.648★, MPL-2.0), que es orquestación de IaC**, seguido por
`Sfedfcv/redesigned-pancake` (284★), que es **una página de documentación de GitHub scrapeada a un
README**. Y `conflict event data` → 252, encabezado por un SDK de robótica de competencia escolar y
por el mismo *redesigned-pancake*. **La regla de la pasada 15 se sostiene: en un plano cuyos
términos son palabras corrientes, un conteo no es una medición hasta leer los primeros hits.**

## 2026-11-29 — decimoquinta pasada (plano de la custodia: 6 de 6 motores permisivos contra 3 de 3 aplicaciones copyleft)

El plano vertical está vacío (0 repos para todos los fondos nacionales de insolvencia del mundo),
así que lo trending acá es la **capa horizontal del libro de doble entrada**, que está muy viva:
de los 16 repos medidos, **9 recibieron push en los últimos 4 días**.

| Repo | Licencia (bytes leídos) | ★ | Push | Tier |
|---|---|---|---|---|
| [`firefly-iii/firefly-iii`](https://github.com/firefly-iii/firefly-iii) | **AGPL-3.0** (34522 B) | 25.368 | 2026-11-29 | Aplicación |
| [`tigerbeetle/tigerbeetle`](https://github.com/tigerbeetle/tigerbeetle) | Apache-2.0 (10173 B) | 17.516 | 2026-11-27 | Motor |
| [`beancount/beancount`](https://github.com/beancount/beancount) | GPL-2.0 (18342 B) | 6.217 | 2026-08-23 | Texto plano |
| [`ledger/ledger`](https://github.com/ledger/ledger) | **BSD-3-Clause** (1491 B) — API decía `NOASSERTION` | 6.079 | 2026-11-29 | Texto plano |
| [`hledgerorg/hledger`](https://github.com/hledgerorg/hledger) | GPL-3.0 (35148 B) | 4.840 | 2026-11-29 | Texto plano |
| [`formancehq/ledger`](https://github.com/formancehq/ledger) | MIT (1082 B) | 1.490 | 2026-11-29 | Motor |
| [`arrobalytics/django-ledger`](https://github.com/arrobalytics/django-ledger) | GPL-3.0 (35148 B) | 1.399 | 2026-11-25 | Aplicación |
| [`bex-co/beancount-io`](https://github.com/bex-co/beancount-io) | MIT (1077 B) | 808 | 2026-11-29 | Texto plano |
| [`deb-sig/double-entry-generator`](https://github.com/deb-sig/double-entry-generator) | Apache-2.0 (11357 B, **con** `APPENDIX`) | 739 | 2026-11-10 | Texto plano |
| [`blnkfinance/blnk`](https://github.com/blnkfinance/blnk) | Apache-2.0 (10748 B) | 607 | 2026-11-27 | Motor |
| [`ledgersmb/LedgerSMB`](https://github.com/ledgersmb/LedgerSMB) | **GPL-2.0-or-later** (12337 B) — API decía `NOASSERTION` | 579 | 2026-11-29 | Aplicación |
| [`pgr0ss/pgledger`](https://github.com/pgr0ss/pgledger) | MIT (1066 B) | 513 | 2026-11-28 | Motor |
| [`howeyc/ledger`](https://github.com/howeyc/ledger) | ISC (725 B, genuino) | 504 | 2026-11-28 | Texto plano |
| [`rustledger/rustledger`](https://github.com/rustledger/rustledger) | GPL-3.0 (35148 B) | 440 | 2026-11-29 | Texto plano |
| [`flash-oss/medici`](https://github.com/flash-oss/medici) | MIT (1077 B) | 364 | 2026-07-29 | Motor |
| [`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge) | Apache-2.0 (10748 B) | 212 | 2026-10-16 | Motor |

**La forma de licencia de la semana: los motores embebibles son permisivos 6/6; las aplicaciones
terminadas son copyleft 3/3; los CLI de texto plano son copyleft 3 de 4.** La estrella más grande
del plano (Firefly III, 25.368 ★) es la menos usable: AGPL alcanza el uso en red.

**Dos correcciones de `NOASSERTION` esta pasada, ambas por sub-declaración y ninguna por
sobre-declaración** —consistente con la pasada 11 (comprobante fiscal), que midió 5/5 en el mismo
sentido—: `ledger/ledger` es BSD-3-Clause (tiene la tercera cláusula de no-endoso) y
`ledgersmb/LedgerSMB` es GPL-2.0-or-later («Version 2, June 1991»).

**Corrección de un error de inferencia que este network viene cometiendo:** `simonmichael/hledger`
—el slug que cita toda la documentación del ecosistema— devuelve **422** en
`search/repositories` («no existe o no tenés permiso») y sin embargo `git ls-remote` dice **LIVE**.
Fue renombrado/transferido (canónico hoy: `hledgerorg/hledger`) y el buscador no indexa el slug
viejo aunque redirija. **Un 422 del buscador no es un repo muerto. `ls-remote` es el árbitro.**
Las pasadas anteriores contaron «slugs muertos» con este método; al menos éste no lo era.

**Nota de spelling británico, refinando la regla de retail pasada 10:**
`alphagov/travel-advice-publisher` tiene su archivo llamado `LICENCE` (británico) — confirma la
regla en una industria nueva — **pero contiene texto MIT completo (1083 B), no un puntero a OGL**.
Entonces: *el spelling británico predice el NOMBRE DEL ARCHIVO, no el tipo de licencia.* Hay que
leerlo igual.

## 2026-11-29 — decimocuarta pasada (plano de la tripulación: 14.470★ de solver contra 0 de evaluador)

**La medición de la pasada, en una línea:** el solver con el que se resuelve el problema tiene
**14.470 estrellas y Apache-2.0**; el evaluador que dice si la solución es **legal** no existe en
ninguna parte.

| Capa | Pieza líder medida | Licencia | ★ | Estado |
|---|---|---|---|---|
| Solver horizontal | [google/or-tools](https://github.com/google/or-tools) | Apache-2.0 (12.419 B) | 14.470★ | push 2026-11-27 |
| Plataforma de planificación | [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | Apache-2.0 (11.358 B) | 1.886★ | **push 2026-11-28** |
| Rostering genérico desplegable | [galojix/roster-wizard](https://github.com/galojix/roster-wizard) | MIT (1.068 B) | 65★ | **push 2026-11-28** |
| Vertical aeronáutico | [mani-mal/crewml](https://github.com/mani-mal/crewml) | MIT (1.063 B) | 19★ | **muerto desde 2021-06-25** |
| Ontología de reglas | [crewlm/crew-rules](https://github.com/crewlm/crew-rules) | Apache-2.0 (11.357 B) | 1★ | creado 2026-09-06 |
| Ciencia de fatiga | [humanfactors/FIPS](https://github.com/humanfactors/FIPS) | **AGPL-3.0** (34.497 B) | 21★ | muerto desde 2023-08-07 |
| **Evaluador FTL** | **ninguna pieza en el mundo** | — | — | `FAR 117 flight duty` = **0** |

**El repo más estrellado del piso de solvers es un cartel de redirección.**
[apache/incubator-kie-optaplanner](https://github.com/apache/incubator-kie-optaplanner)
(Apache-2.0, 16.989 B, 3.512★/972f) dice en su propia descripción que OptaPlanner **se movió** a
`incubator-kie-drools`. La vía viva es Timefold, fork de sus propios autores. Y el binding Python
([optapy/optapy](https://github.com/optapy/optapy), Apache-2.0, 307★) **murió en 2023-10-02**: en
este plano Python se hace con OR-Tools, no con OptaPlanner.

**Defecto de licencia nuevo y en dirección inédita:** la API de GitHub declara
[betaiotazeta/AutoShiftPlanner](https://github.com/betaiotazeta/AutoShiftPlanner) (72★) como
**GPL-3.0** y el archivo es **AGPL-3.0 íntegra, 35.147 B**. Todos los defectos de licencia que esta
red de KBs había medido eran *sub*-declaraciones (NOASSERTION sobre licencia real); **esta nombra
una familia menos restrictiva que la real**, y en una app web de rostering eso es justo la
diferencia entre poder alojarla cerrada y no poder. **Leer la licencia del archivo, siempre, y en
las dos direcciones.**

**Sin licencia pese a estar vivo y valorado:** `weiran-aitech/shift_schedule` (48★/4f, push
2026-05-11, modela turnos y nurse rostering) **no tiene archivo de licencia** en 9 nombres × 2 ramas
ni en el clon. Y `jonaspoelmans/crew_rostering_open_source` (4★, CP-SAT, 2025-12-18) es **el código
más pertinente del plano** —una implementación real de rostering de tripulación— y es **inusable**:
sin licencia, y creado y abandonado el mismo día.

**La inversión del plano respecto de los trece anteriores:** aquí **el regulador es el mejor
publicador de datos**. EASA entrega eRules en XML con XSD oficial (ZIP de 64.645.041 B, Rev 24 de
marzo de 2026, 3.658 *topics*) y la FAA entrega Part 117 en XML por GovInfo/eCFR (44.437 B) con API
de desarrollador. **CASA no publica XML**: sólo PDF y DOCX. El insumo duro es gratis y auténtico en
EMEA y NA; lo que falta es el programa.


## 2026-11-28 — decimotercera pasada (plano de la unidad regulada: la capa de operación está sana y la de cumplimiento no existe)

**La medición de la pasada.** Este plano parte la infraestructura en dos capas con diagnósticos
opuestos, y la frontera entre ellas **es exactamente la línea donde empieza la obligación legal**.

**Capa 1 — operar la unidad: viva, permisiva y grande.** Licencias leídas del archivo, último
commit tomado de la **rama default** de un clon `--depth 1` (no de `pushed_at`, que cuenta pushes a
cualquier rama):

| Repo | Licencia (**archivo leído**) | ★ | Rama default | Último commit | Qué es |
|---|---|---|---|---|---|
| `Qloapps/QloApps` | **OSL-3.0** (`LICENSE.md`, 10.365 B) | **14.525★** | `develop` | 2026-11-20 | PMS hotelero con motor de reservas, channel management, inventario y pagos. **Copyleft fuerte y recíproco en red** |
| `open-condo-software/condo` | **MIT** (1.077 B, © 2020 8IQ Software Company) | 437★ | `main` | **2026-11-28 (hoy)** | SaaS de gestión de propiedades: tickets, residentes, cobros. **Permisivo, grande y con push de hoy** |
| `senatroxx/OpenKos` | **Apache-2.0** (11.357 B) | 130★ | `main` | 2026-09-28 | Gestión de pensiones (*kos*), alquileres y departamentos. Indonesio: **el único repo del plano nacido en APAC** |
| `Kamra-PMS/kamra-pms` | **Apache-2.0** (`license.txt`, 11.358 B) + `TRADEMARK.md` | 116★ | **`develop`** | **2026-11-28 (hoy)** | PMS hotelero sin licencia por habitación. **Corrige el README de esta KB, que lo daba por AGPL-3.0** |
| `Gribadan/RentTools.io` | **MIT** (1.065 B) | 34★ | **`master`** | **2026-11-28 (hoy)** | Sincroniza calendarios de Airbnb, Booking.com, Vrbo e iCal; agenda de limpieza; **extrae datos de pasaporte del huésped** |
| `viljemd-hub/channel-manager` | **AGPL-3.0** (34.523 B) | 7★ | `main` | 2026-11-22 | «CM Free V1.0», autoalojado, guarda estado en archivos JSON |
| `OceansCreative/oceans-minpaku-demo` | **Apache-2.0** (11.358 B) | 0★ | `main` | 2026-06-07 | Demo de reservas minpaku (Next.js 15). Su `NOTICE` (708 B) **se declara «portfolio»**: no es producto |

**Tres repos con commit de hoy en la rama default, dos de ellos permisivos y uno de 437★.** Esta
capa no necesita que nadie la financie.

**Capa 2 — cumplir con el registro de la unidad: ocho búsquedas en cero.** `short term rental
compliance registration` 0 · `registration number listing accommodation compliance` 0 · `codice
identificativo nazionale CIN affitti` 0 · `ventanilla unica digital alquiler` 0 · `lodging tax
occupancy tax calculator` 0 · `guest registration police report hotel` 0 · `str regulation scraper
housing` 0 · `open travel accommodation registry api` 0.

**Capa 2b — lo único que sí existe, y viene de fuera del turismo.** El reporte fiscal de
plataformas (DAC7) sí tiene herramientas, y las publicó **una empresa de e-commerce, no una de
viajes**:

| Repo | Licencia (**archivo leído**) | ★ | Último commit | Nota |
|---|---|---|---|---|
| `backmarket-oss/dac7` | **tres licencias** — Apache-2.0 el CLI Python (`cli/LICENSE.md`), **Etalab-2.0** los `schemas/` y los `examples/` | 4★ | 2026-11-13 | Construye, valida, nombra, comprime y cifra la declaración DAC7 **francesa**. La API de GitHub dice `NOASSERTION` y **se equivoca** |
| `tyclipso/dac7_reporter` | **EUPL-1.2** (13.826 B) | 5★ | **2025-02-07** | Envía los archivos firmados de reporte DAC7 a la API del DIP. **Dormido ~21 meses**, y copyleft europeo |
| `benstaydev/japan-stay-tax` | **MIT** (1.069 B) | 1★ | 2026-11-03 | Calcula el impuesto de alojamiento japonés (宿泊税) para cualquier municipio: Tokio, Osaka, Kioto, Niseko y 20+. **Lo más cercano a una tasa turística abierta que existe** |

**La trampa de licencia de `backmarket-oss/dac7`, y es honesta pero importante:** decir «es
Apache-2.0» es media verdad. El **código** es Apache-2.0; los **esquemas y ejemplos** —la parte que
codifica el requisito del regulador— son **Etalab-2.0**, porque están tomados y adaptados del
*cahier des charges DPI-DAC7 v1.6* de la DGFiP (publicado el **2025-11-05**). Etalab-2.0 es
permisiva pero **exige atribución** y **no es Apache-2.0**. Es el mismo patrón que la pasada
undécima encontró en InvoicePlane, con la diferencia de que acá **el repo lo documenta él mismo, en
un `LICENSE.md` de tres secciones**.

**Y el dato estructural que sale de ahí:** su propio README dice que el DAC7 francés difiere del
estándar OCDE *«on a couple of points that are small yet enough to break compatibility»*. Ese es el
plano entero en una frase — **el artefacto es común y cada jurisdicción lo rompe lo justo para que
no sirva el de al lado**.

## 2026-11-28 — duodécima pasada (plano del seguro: la capa horizontal viva es copyleft, y la permisiva no sabe de viajes)

**La medición de la pasada, y es la inversa exacta de la undécima.** En el plano del comprobante la
capa horizontal era **permisiva, enorme y con push de hoy** (`wmixvideo/nfe` 770★ Apache-2.0,
`mustangproject` 497★ Apache-2.0) y el problema era la ausencia de un campo. Acá la capa horizontal
también está viva —tres repos con **push del 2026-11-28, hoy**— pero **la que está viva es
copyleft**, y la permisiva que está viva **no sabe nada de seguros de viaje**:

| Repo | Licencia **leída del archivo** | ★ / forks | Push | Qué es, y qué significa la licencia acá |
|---|---|---|---|---|
| `openl-tablets/openl-tablets` | **LGPL-3.0** (`main/LICENSE.md`) | 215★ 57f | **2026-11-28** | BRMS de reglas de negocio en tablas Excel, el estándar de facto abierto para tarifación y reglas de póliza. LGPL: enlazable desde producto cerrado, **modificaciones del propio motor hay que liberarlas** |
| `OasisLMF/OasisLMF` | **BSD-3-Clause** (`main/LICENSE`) | 174★ 78f | **2026-11-28** | Framework de modelado de pérdidas. **Permisivo y vivísimo — y es modelado de catástrofes: no sabe qué es un vuelo demorado** |
| `OasisLMF/OasisPlatform` | **BSD-3-Clause** | 47★ 24f | **2026-11-28** | La plataforma sobre el framework anterior. Misma licencia, misma distancia del vertical |
| `openimis/openimis-be_py` | **AGPL v3** (`main/LICENSE.md`) ⚠️ la API dice `NOASSERTION` | 13★ **86f** | 2026-11-27 | Núcleo de gestión de seguro (salud, financiado por cooperación al desarrollo). **86 forks contra 13★**: no se mira, se despliega. AGPL: se corre como servicio, **no se embebe** |
| `bhavek-jamnadas/open-rating-engine` | **Apache-2.0** | 1★ | 2026-11-16 | Motor de tarifación nuevo (creado 2026-10-24). Permisivo, pero es un recién nacido de un solo autor |
| `nemmons/aspire` | MIT | 13★ | **2021-03-01** | «A Simple Python Insurance Rating Engine». Permisivo, legible… y **dormido hace cinco años** |
| `aposin/CalculusPrime-PnC` | Apache-2.0 | 6★ | **2019-11-28** | Motor de tarifas corporativo liberado por un banco. Permisivo y **muerto hace siete años** |

**La regla que sale de la tabla, y es nueva:** en este plano **lo permisivo y vivo está lejos del
problema, y lo cercano al problema está copyleft o dormido.** Las dos únicas piezas horizontales
permisivas y vivas que uno querría embeber —`open-rating-engine` (1★, un autor) y OasisLMF (catástrofes)—
no cubren tarifación de viaje. La que sí la cubre bien, `openl-tablets`, es **LGPL-3.0**: utilizable,
pero obliga a decidir *antes* de arquitecturar, no después.

**El tramo EU261, que es el vecino de pared del plano.** El mismo evento —un vuelo que llega tarde—
dispara **dos derechos distintos**: la compensación del transportista (EU261, obligación) y el pago
del seguro (contrato, indemnizatorio). Lo que hay de código, medido:

| Repo | Licencia (archivo) | ★ | Creado / push | Nota |
|---|---|---|---|---|
| `DECRUX9812/hermes-plugin-delayclaim` | **MIT** (`master/LICENSE`) | 7★ | 2026-11-10 / 2026-11-10 | «EU261/UK261 flight compensation, computed and tracked». El más estrellado del tramo, y tiene **18 días de vida** |
| `MRJonam91/eu261-claim` | **AGPL-3.0** | 2★ | 2026-09-27 | Checker + generador de carta de reclamo. Copyleft de red: como servicio, no embebido |
| `isitanand/airtruth` | ⚠️ **sin licencia** | 1★ | 2026-11-17 | «forensic audit engine» que cruza las excusas de la aerolínea. Sin licencia = inusable |

Los tres fueron creados **en los últimos tres meses**. El tramo de derechos del pasajero en código
abierto es tan joven como el del seguro, y el principio indemnizatorio que los liga —**no se cobra dos
veces la misma pérdida**— no está implementado en ninguno de los seis repos de los dos tramos.

**LATAM, y repite el patrón de la undécima pasada con una diferencia.** `open insurance brazil opin`
devuelve **un (1) repo**: `luciano-coelho/opin-doctor-ppgcc-ufsc` (MIT, creado 2026-07-20, push
2026-11-24), un entorno local completo de Open Insurance Brasil —gateway mTLS, Authorization Server—
publicado desde un posgrado de la UFSC. Brasil vuelve a ser la única región con una implementación
abierta de su propio régimen. **La diferencia con el comprobante:** allí la pieza brasileña tenía
770★ y respaldo de mercado; acá tiene **0★ y es una tesis**. Y su archivo MIT dice «Copyright (c)
2025 Open Insurance Brasil», una entidad que no es la que publica el repo (ver trampa 3 de
`agents/top.md`).

**El estándar del sector no tiene implementación abierta, por tercera vez en esta KB.**
`ACORD insurance standard` → **3 repos, cero con licencia**, el más nuevo es un perfil de API de
directorio. Es el mismo hallazgo que OpenTravel (accesibilidad) y que el organismo de estándares del
plano de visibilidad: **el vocabulario del sector existe, es la pieza que todos citan, y nadie lo
publicó de forma usable.** Tres planos, tres organismos, idéntico resultado.

## 2026-11-23 — undécima pasada (plano del comprobante: 770★ brasileños contra un repo de 2017)

**La medición de la pasada.** Por primera vez en once planos, **el repo más estrellado de la capa
horizontal es de LATAM** (`wmixvideo/nfe`, 770★, Apache-2.0, push de hoy), y por primera vez la
capa horizontal **es el artefacto que el regulador publica**, no una reimplementación.

| Capa | Repos | Estrellas | Licencias | Estado |
| --- | --- | --- | --- | --- |
| Horizontal fiscal (emisión y validación) | `nfe`, `mustangproject`, `e-invoice-eu`, `nfewizard-io`, `eInvoicing-EN16931`, `factur-x`, `phive-rules`, `quittio`, `e-invoice-validator`, `verifactu-php`, `esj` | **770 + 497 + 383 + 330 + 271 + 154 + 55 + 47 + 21 + 9 + 4** | Apache-2.0 ×5, MIT ×3, EUPL-1.2, GPL-3.0, WTFPL | Cuatro con push del 2026-11-23 |
| Normativa oficial (artefactos de la Comisión Europea) | `eInvoicing-EN16931` | 271 | **EUPL-1.2** | Viva (2026-10-26). ⚠️ copyleft recíproco |
| MCP por jurisdicción | 12 repos de `cmendezs` + 5 de otros autores | **0–5 cada uno** | **Apache-2.0 ×12**, MIT ×4 | **10 de 12 con push en los últimos 7 días** |
| **Vertical de viaje** | `tour-invoices` | **0** | GPL-3.0 | **Último push 2017-02-27** |
| Red de EE. UU. (DBNAlliance) | 1 repo de transferencia de archivos | 0 | **ninguna** | De 2023. **No hay biblioteca** |

### Lo nuevo y usable de esta pasada

| Repo | Licencia (archivo leído) | Stars | Último push | Qué aporta |
| --- | --- | --- | --- | --- |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | Apache-2.0 (`master/LICENSE`) | 770 | **2026-11-23** | NF-e en Java. El más estrellado del plano y el más permisivo de los grandes |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | Apache-2.0 (`master/LICENSE`) | 497 | **2026-11-23** | Factur-X/ZUGFeRD/CII/XRechnung: biblioteca, validador y CLI en una |
| [phax/phive-rules](https://github.com/phax/phive-rules) | Apache-2.0 (`master/LICENSE`) | 55 | **2026-11-23** | Reglas de validación de muchas jurisdicciones para un solo motor |
| [bsnsoft/esj](https://github.com/bsnsoft/esj) | Apache-2.0 (`main/LICENSE`) | 4 | **2026-11-22** | EN 16931 como **JSON por paths**: la forma en que un agente puede leer y escribir una factura sin XML |
| [atgp/factur-x](https://github.com/atgp/factur-x) | MIT (texto leído) | 154 | 2026-08-18 | Incrusta y extrae el XML dentro del PDF — el PDF/A-3 es el entregable que el huésped ve |
| [backoffice-plus/e-invoice-validator](https://github.com/backoffice-plus/e-invoice-validator) | Apache-2.0 | 21 | 2026-10-20 | Validador para usar como gate de CI |
| [NemonInvocash/verifactu-php](https://github.com/NemonInvocash/verifactu-php) | MIT | 9 | 2026-07-09 | Verifactu + TicketBAI. Lo único permisivo del régimen español |
| [OCA/l10n-brazil](https://github.com/OCA/l10n-brazil) | **AGPL-3.0** | 376 | **2026-11-23** | Localización fiscal brasileña de Odoo, mantenida por la OCA. ⚠️ AGPL: el patrón de módulo de la pasada cuarta |
| [OCA/l10n-mexico](https://github.com/OCA/l10n-mexico) | **AGPL-3.0** | 20 | 2026-11-09 | Ídem para México. 20★ contra 376★: **la brecha BR–MX dentro de LATAM, medida** |

### La trampa de licencia de esta pasada: dos repos que dicen «free» y son propietarios

No es un badge que miente ni un archivo ausente —las trampas de las pasadas octava y décima.
Acá **el archivo existe, se leyó, y dice lo contrario de la descripción del repo**:

| Repo | Stars | Descripción propia | Texto del LICENSE |
| --- | --- | --- | --- |
| [causa-prima-ai/scribo](https://github.com/causa-prima-ai/scribo) | 18 | «**free**, AI-native EN 16931-compliant e-invoicing» | *All rights reserved… proprietary and confidential* |
| [causa-prima-ai/scribo-mcp](https://github.com/causa-prima-ai/scribo-mcp) | 7 | Servidor MCP, misma descripción | Ídem |
| [causa-prima-ai/scribo-skill](https://github.com/causa-prima-ai/scribo-skill) | 7 | **Skill de Claude/Codex**, misma descripción | Ídem |

El tercero es el peligroso: **un skill propietario tiene la forma de un archivo que se copia a un
agente**, y nadie abre el LICENSE de un skill.

### Y la trampa inversa, que apareció cinco veces en esta sola pasada

`phive-rules`, `quittio`, `PyNFe`, `brasilnfe-mcp` y `zatca-mcp`: la API de GitHub dice
`NOASSERTION` en los cinco y **los cinco tienen archivo de licencia** (Apache-2.0, MIT, LGPL-3.0,
MIT, Apache-2.0). Causa medida: el archivo está en `master` y no en `main`, o arranca con una línea
de encabezado antes del nombre de la licencia. **Sobredeclaraciones: cero.** Filtrar por el campo
de la API en este plano descarta cuatro repos permisivos usables.

## 2026-11-23 — décima pasada (plano del precio: 20.000★ horizontales contra 2★ verticales)

**La medición de la pasada, y es la brecha más grande de los diez planos de este KB:**

| Capa | Repos | Estrellas | Licencias | Estado |
| --- | --- | --- | --- | --- |
| Horizontal (optimización y pronóstico) | `or-tools`, `statsforecast`, `pymc-marketing`, `prophet` | **14.433 + 4.984 + 1.314** (+ `prophet`, no medido) | Apache-2.0 ×3, MIT ×1 | Todas con push de los últimos 5 días |
| Vertical permisiva (RM de viajes) | **`revmng`** | **2** | MIT | Un solo día de pushes, 2026-06-17 |
| Vertical sin licencia | 5 de 8 repos de RM de viajes | 0, 0, 0, 0, 1 | **ninguna** | Inusables |
| Divulgación de precio | **ninguno** | — | — | **La categoría no existe** |

### Lo nuevo y usable de esta pasada

| Repo | Licencia (archivo leído) | Stars | Último push | Qué aporta |
| --- | --- | --- | --- | --- |
| [arikanatakan/revmng](https://github.com/arikanatakan/revmng) | MIT (`main/LICENSE`) | 2 | 2026-06-17 | Littlewood, EMSR-a/b, DP exacto, overbooking, newsvendor, bid prices de red, grupos, LOS, RevPAR/yield/ROM. **Core sin dependencias** y **procedencia en cada resultado** (versión, *hash* de entradas, *timestamp*). |
| [google/or-tools](https://github.com/google/or-tools) | Apache-2.0 | 14.433 | 2026-11-23 | El solver para bid prices de red como LP. |
| [Nixtla/statsforecast](https://github.com/Nixtla/statsforecast) | Apache-2.0 | 4.984 | 2026-11-19 | El pronóstico de demanda que EMSR necesita de entrada. |
| [pymc-labs/pymc-marketing](https://github.com/pymc-labs/pymc-marketing) | Apache-2.0 | 1.314 | 2026-11-23 | Elasticidad bayesiana: permite declarar la incertidumbre del precio. |
| [seanbabalala/hotelrate-crawl](https://github.com/seanbabalala/hotelrate-crawl) | MIT | 14 | 2026-04-28 | Dato competitivo hotelero (con reserva de ToS). |
| [borzelo/hotel-price-aggregator](https://github.com/borzelo/hotel-price-aggregator) | MIT | 11 | 2026-06-04 | Agregación de precio multi-fuente. |
| [ashenclock/airline-revenue-management-lab](https://github.com/ashenclock/airline-revenue-management-lab) | MIT | 0 | 2026-10-23 | 0★ pero **con licencia y vivo**, a diferencia de los cinco de abajo. |
| [hpi-epic/pricewars](https://github.com/hpi-epic/pricewars) | MIT (`master/LICENSE.md`) | 56 | **2018-10-16** | Simulador de competencia algorítmica del HPI. Dormido ~8 años; sirve para estudiar la colusión implícita que el PL 1635/2024 quiere tipificar. |

### La trampa de licencia de esta pasada: cinco repos, cero archivos

No es una licencia mal leída ni un badge que miente —las dos trampas de las pasadas séptima y
octava—. Es **ausencia total de archivo de licencia** en cinco de los ocho repos de RM de viajes, y
en los dos repos más estrellados del campo:

| Repo | Stars | Último push | Licencia |
| --- | --- | --- | --- |
| [tule2236/Airbnb-Dynamic-Pricing-Optimization](https://github.com/tule2236/Airbnb-Dynamic-Pricing-Optimization) | **243** | 2018-11-14 | **ninguna** |
| [DallasBuyer/awesome-dynamic-pricing](https://github.com/DallasBuyer/awesome-dynamic-pricing) | 127 | 2022-10-27 | **ninguna** |
| [jdautell/hotel-revenue-management-engine](https://github.com/jdautell/hotel-revenue-management-engine) | 0 | 2026-09-11 | **ninguna** |
| [normanlrasmussen/airline-revenue-optimizer](https://github.com/normanlrasmussen/airline-revenue-optimizer) | 0 | 2026-09-17 | **ninguna** |
| [shashank0208/airline_revenue_management](https://github.com/shashank0208/airline_revenue_management) | 0 | 2026-10-26 | **ninguna** |
| [Naresh1401/hotel-revenue-management](https://github.com/Naresh1401/hotel-revenue-management) | 0 | 2026-10-11 | **ninguna** |
| [adhikariprajitraj/AirLine-Revenue-Managment-OR](https://github.com/adhikariprajitraj/AirLine-Revenue-Managment-OR) | 1 | 2025-06-06 | **ninguna** |

Verificado por `curl` de `LICENSE`, `LICENSE.md`, `LICENSE.txt` y `COPYING` en `main` y `master`:
HTTP 404 en todas las combinaciones. **Sin archivo no hay permiso**: son todos los derechos
reservados, y para un estudio que entrega código son inusables, no «grises».

### La quinta colisión de palabra de industria, y la gana energía

`dynamic pricing stars:>=50` devuelve **21 repos en todo GitHub**, y los dos con tracción y
mantenimiento real son de **tarifas eléctricas**:
[martinarva/dynamic_energy_cost](https://github.com/martinarva/dynamic_energy_cost) (MIT, 207★,
push 2026-11-21) y [corneel27/day-ahead](https://github.com/corneel27/day-ahead) (Apache-2.0, 188★,
push 2026-11-22). Y `pricing mcp server` devuelve **1.619 repos** encabezados por costo de nube
(`aws-samples/sample-aws-pricing-calculator-mcp`, MIT-0, 161★) y finanzas. Las cuatro colisiones
anteriores (`trip`, `gate`, `review`, `baggage`) eran ruido o un estándar del W3C; **esta la pierde
el vertical frente a otro vertical de este mismo KB.**

### Error de método propio, encontrado y corregido

`git ls-remote` me dio **DEAD** en `pymc-devs/pymc-marketing`. No era un repo muerto: **era mi owner
equivocado** — es `pymc-labs/pymc-marketing`, vivo, Apache-2.0, 1.314★, push del 2026-11-23. Un
`ls-remote` que falla prueba que *ese slug* no existe, no que el proyecto no exista. Queda anotado
junto al error de la novena pasada (`[ -n "$code" ]` sobre JSON de error) como el segundo defecto de
método de verificación detectado por el propio ciclo.


## 2026-11-23 — novena pasada (plano del equipaje: 72.163 líneas MIT que ninguna búsqueda encuentra)

Noveno ciclo del mismo día, lado infraestructura. **Append-only**: las ocho pasadas anteriores
quedan intactas debajo. Los agentes de esta misma pasada están en `agents/trending.md`.
Verificación: existencia por `git ls-remote` (21/21 vivos), métricas por `search/repositories`,
**licencia leída del archivo byte a byte**, y el repo central **clonado y leído**.

**El titular: empecé esta pasada concluyendo que el plano del equipaje estaba vacío y era falso.**
`BSM baggage source message` devuelve **0 repos en todo GitHub**; `bag tag IATA` devuelve **0**.
La implementación existe de todos modos — en `pkg/baggage` de un repo cuya descripción nunca dice
*baggage*, encontrado clonando un resultado de otra consulta y haciendo `grep` del árbol.
**Una búsqueda que devuelve cero es evidencia sobre el índice, no sobre el mundo.**

| Repo | Licencia (archivo leído) | Stars | Forks | Último push | Por qué entra |
|------|--------------------------|-------|-------|-------------|---------------|
| [adamf/jetway](https://github.com/adamf/jetway) | **MIT** (`LICENSE` 1070B) | 17 | 5 | **2026-11-23** | **El hallazgo de la pasada.** Gateway de mensajería de reservas aerolínea/GDS en Go, 72.163 líneas, creado 2026-08-29. Habla Type B/AIRIMP, EDIFACT/PADIS y NDC. `pkg/baggage` implementa **BSM, BPM, BUM** y `tracing.go` los expedientes **AHL/OHD/FWD** emparejados por etiqueta. Push el día del ciclo |
| [adamf/wholesky](https://github.com/adamf/wholesky) | **MIT** (`LICENSE` 1070B) | 4 | 0 | **2026-11-23** | Un día-Tierra de aviación simulado sobre Jetway. Es el **plan de pruebas** del anterior: permite ejercitar una integración de equipaje contra tráfico global sintético antes de tocar un carrier |
| [jf-tech/omniparser](https://github.com/jf-tech/omniparser) | **MIT** (1070B) | 1085 | 82 | 2026-10-11 | Entra por primera vez. PADIS es EDIFACT: el sobre es commodity y permisivo aunque el mensaje aeronáutico no lo sea |
| [indice-co/EDI.Net](https://github.com/indice-co/EDI.Net) | **MIT** (1074B) | 491 | **172** | 2025-12-01 | Entra por primera vez. EDIFACT/X12/TRADACOMS en .NET. 172 forks: la capa más integrada del plano |
| [michaelachrisco/Electronic-Interchange-Github-Resources](https://github.com/michaelachrisco/Electronic-Interchange-Github-Resources) | **MIT** (1072B) | 353 | 58 | 2026-11-19 | Entra por primera vez. Índice curado de EDI: el atajo para encontrar un dialecto concreto sin re-medir |
| [nerdocs/pydifact](https://github.com/nerdocs/pydifact) | **MIT** (1081B) | 191 | 54 | **2026-11-23** | Entra por primera vez **con push del día del ciclo**. EDIFACT en Python |
| [szpajder/libacars](https://github.com/szpajder/libacars) | **MIT** (`LICENSE.md` 1076B) | 156 | 33 | 2026-11-22 | Entra por primera vez. Decodifica payloads ACARS: complementa el plano de vuelo en curso con el **canal** por el que esos mensajes llegan |
| [php-edifact/edifact](https://github.com/php-edifact/edifact) | **LGPL-3.0** (7632B) | 289 | 89 | 2025-10-30 | Entra **con cautela de licencia**: copyleft débil. Se enlaza; no se embebe modificado sin publicar |
| [seemoo-lab/openhaystack](https://github.com/seemoo-lab/openhaystack) | **AGPL-3.0** (32387B) | 14264 | 719 | 2026-08-17 | Entra como **medición de la asimetría**, no como componente: 14.264★ del lado del pasajero que espera su maleta. AGPL: inembebible |
| [hybridgroup/go-haystack](https://github.com/hybridgroup/go-haystack) | **MIT** (1071B) | 1546 | 50 | 2026-10-13 | Entra por primera vez. Rastreo Find My en Go. **El único de esa capa que es permisivo** |
| [Lex-van-Os/Beltline](https://github.com/Lex-van-Os/Beltline) | **NO HAY ARCHIVO** | 0 | 0 | 2026-11-18 | Entra **solo como descarte documentado**: el **único repo en todo GitHub que nombra la Resolución 753 de IATA**, simulación .NET 10 dirigida por eventos, creado hace un mes — y sin licencia es inusable |
| [samdengler/verified-air](https://github.com/samdengler/verified-air) | **NO HAY ARCHIVO** | 1 | 0 | 2026-11-10 | Entra como descarte: reglas de oferta y orden de aerolínea **en Lean, con demostraciones formales**. Lo más interesante del plano y contractualmente inservible |
| [w3c/baggage](https://github.com/w3c/baggage) | **W3C Software and Document License** (reports) ***y*** **W3C 3-clause BSD** (tests) — GitHub dice `NOASSERTION` | 62 | 15 | 2026-06-30 | Entra **como colisión y como caso de licencia**: no es de viajes, es *distributed tracing*. Y es el **séptimo dual licensing invisible a la API** de esta KB — el primero partido **por tipo de artefacto** y no por elección del usuario |
| [OpenTravel/OTM-DE](https://github.com/OpenTravel/OTM-DE) | **NO HAY ARCHIVO** | 22 | 11 | **2020-11-23** | Entra como descarte: su propia descripción dice *"Maintenance Release ONLY"*. **Seis años exactos sin push** el día de esta medición |

**Ley estructural re-medida en un segundo vertical, con cifras propias:** el ciclo 9 de retail
encontró que el rastreo de paquetes que existe es de **consumidor** (GPL-3) y del lado del
comerciante no hay nada. En travel: **15.810★ combinadas** del lado del pasajero que espera su
maleta (`openhaystack` + `go-haystack`) contra **11★ y cero mantenidas** del lado del operador
que debe responder dónde está. Tres órdenes de magnitud. **El rastreo es una comodidad y la
custodia es un pasivo**, y el open source produce comodidades.

## 2026-11-23 — octava pasada (plano de la reseña: la cohorte de 4535★ con un solo push en 2026)

Octavo ciclo del mismo día, lado infraestructura. **Append-only**: las siete pasadas anteriores
quedan intactas debajo. Este archivo sigue **repos de infraestructura**; los agentes y skills de
esta misma pasada están en `agents/trending.md`. Verificación: existencia por `git ls-remote`,
métricas por `search/repositories`, **licencia leída del archivo byte a byte**.

| Repo | Licencia (archivo leído) | Stars | Forks | Último push | Por qué entra |
|------|--------------------------|-------|-------|-------------|---------------|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT *o* Apache-2.0** (`LICENSE-MIT` 1083B + `LICENSE-APACHE`) | 454 | 208 | 2026-11-23 | Núcleo Rust de procedencia de contenido. Push el día del ciclo. 208 forks: la capa tiene integradores reales. |
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | **CC-BY-4.0** (18650B) | 215 | 35 | 2026-11-16 | La norma. **Licencia de contenido**: se cita, no se copia a un repo propio. |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 | 174 | 47 | 2026-11-20 | CLI de firma y verificación. Entra como herramienta de piloto. |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Apache-2.0 | 110 | 41 | 2026-11-18 | Binding Python: el que encaja en pipeline de datos. |
| [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | MIT | 44 | 30 | 2026-11-23 | Verificación en browser, push del día. |
| [contentauth/c2pa-swift](https://github.com/contentauth/c2pa-swift) | **MIT *o* Apache-2.0** (ambos archivos) | 28 | 16 | 2026-11-21 | Firma en el dispositivo del huésped. La API muestra solo Apache. |
| [contentauth/c2pa-cpp](https://github.com/contentauth/c2pa-cpp) | **MIT *o* Apache-2.0** (ambos archivos) | 20 | 14 | 2026-11-16 | Para incrustar en PMS o kiosco existente. |
| [ScalaConsultants/Aspect-Based-Sentiment-Analysis](https://github.com/ScalaConsultants/Aspect-Based-Sentiment-Analysis) | Apache-2.0 (11357B) | 585 | 94 | 2026-09-07 | **El único de su cohorte con push en 2026.** Trae pesos de atención por aspecto: interpretable, que es lo que pide un expediente regulatorio. |
| [songyouwei/ABSA-PyTorch](https://github.com/songyouwei/ABSA-PyTorch) | **NO HAY ARCHIVO** — GitHub declara `MIT` | 2112 | 516 | 2023-06-12 | **ARCHIVADO.** 516 forks de un repo sin licencia verificable: la trampa ya se propagó. Ver abajo. |
| [HSLCY/ABSA-BERT-pair](https://github.com/HSLCY/ABSA-BERT-pair) | MIT (1062B) | 519 | 132 | 2022-01-04 | NAACL-2019. Licencia limpia, 5 años dormido. |
| [howardhsu/BERT-for-RRC-ABSA](https://github.com/howardhsu/BERT-for-RRC-ABSA) | Apache-2.0 (11357B) | 461 | 110 | 2021-02-05 | Post-entrenado **sobre reseñas**: lo más cercano al dominio de toda la cohorte, y el más viejo. |
| [jiangqn/Aspect-Based-Sentiment-Analysis](https://github.com/jiangqn/Aspect-Based-Sentiment-Analysis) | MIT (1067B) | 457 | 83 | 2024-03-27 | Colección de implementaciones, licencia limpia. |
| [lixin4ever/BERT-E2E-ABSA](https://github.com/lixin4ever/BERT-E2E-ABSA) | Apache-2.0 (11357B) | 401 | 88 | 2023-07-09 | Extracción y clasificación del aspecto en un paso. |
| [bretthollenbeck/fake-reviews-data](https://github.com/bretthollenbeck/fake-reviews-data) | MIT (1073B) | 12 | 0 | 2026-03-15 | **El único dato de reseñas falsas con licencia permisiva y push en 2026.** 12★. Es el piso real de la capa de detección. |
| [kavgan/OpinRank](https://github.com/kavgan/OpinRank) | **NINGUNA** | 44 | 12 | 2021-05-28 | Entra a la tabla de trampas: único corpus de reseñas **de hotel** del plano, y sin licencia no se redistribuye. |

### La trampa de licencia de esta pasada: la inversa de todas las anteriores

Esta KB lleva registrados tres casos de **`NOASSERTION` escondiendo una licencia permisiva
real** (`valhalla`, `odoo`, `airportsdata`): GitHub no reconocía el archivo y había que leerlo
para descubrir que el repo *sí* era usable. `ABSA-PyTorch` invierte el error y lo vuelve
peligroso:

- No hay `LICENSE`, `LICENSE.md`, `LICENSE.txt` ni `COPYING` en su rama default (`master`,
  comprobado ruta por ruta, todas 404).
- Su `README.md` muestra un badge de licencia cuya URL es
  `https://img.shields.io/packagist/l/doctrine/orm.svg` — **el badge consulta Packagist y
  devuelve la licencia de Doctrine ORM, un ORM de PHP sin ninguna relación con el proyecto.**
- La API de GitHub devuelve, pese a todo, `"spdx_id": "MIT"`.
- El repo está **archivado** y tiene **516 forks**.

**La regla que esta KB saca de acá:** `NOASSERTION` obliga a leer el archivo, y **una licencia
afirmada también**. Las dos direcciones del error existen y la segunda es la cara: en la
primera se pierde una oportunidad, en la segunda se construye sobre un derecho que nadie
otorgó. Y con 516 forks, la afirmación ya se copió 516 veces.

### Lo que esta pasada mide como tendencia

La cohorte de lectura de reseñas suma **4535★ y tiene un solo push en 2026**: se publicó entre
2019 y 2021 al calor de los papers de ABSA, y se detuvo. La cohorte de procedencia tiene
**menos de la mitad de estrellas (1045★ en siete repos) y dos push el día de este ciclo**.
**Las estrellas miden el pasado de un plano; `pushed_at` mide si se puede construir sobre él
mañana** — y en este plano las dos métricas apuntan en direcciones opuestas. Elegir por
estrellas acá lleva directo a un repo archivado y sin licencia.

## 2026-11-23 — séptima pasada (plano de accesibilidad: el badge que miente en las dos direcciones)

| Repo | Licencia (archivo) | Stars | Push | Por qué entra hoy |
|---|---|---|---|---|
| [GIScience/openrouteservice](https://github.com/GIScience/openrouteservice) | **LGPL-3.0** | 1996 | 2026-11-23 | **Badge de GitHub: GPL-3.0. Wiki de OSM: Apache-2.0. Archivo: LGPL-3.0.** Relicenciado Apache → LGPL3 el 2018-09-20 (`d81d11794`). 27 archivos `Wheelchair*`. |
| [sozialhelden/wheelmap-frontend](https://github.com/sozialhelden/wheelmap-frontend) | **MIT** | 57 | 2026-11-16 | Wiki de OSM: GPLv3. **Archivo: MIT.** La wiki se equivoca para el otro lado. |
| [sozialhelden/a11yjson](https://github.com/sozialhelden/a11yjson) | MIT | 115 | 2026-10-07 | Vocabulario tipado de accesibilidad física (`Room`, `Door`, `Shower`, `GrabBars`, `Slope`). Lo que schema.org no tiene. |
| [IBMa/equal-access](https://github.com/IBMa/equal-access) | Apache-2.0 | 788 | 2026-11-13 | Único motor de reglas de accesibilidad de escala totalmente permisivo. |
| [ryersondmp/sa11y](https://github.com/ryersondmp/sa11y) | **GPL-2.0** | 338 | 2026-11-19 | **Era MIT hasta v2.0**; hoy GPL-2.0. GitHub: `NOASSERTION`. |
| [TaskarCenterAtUW/AccessMap](https://github.com/TaskarCenterAtUW/AccessMap) | GPL-3.0-or-later | 2 | 2026-10-14 | AccessMap **se mudó**: la org original (`AccessMap/*`) está dormida desde 2023 y casi sin licencias. |
| [OpenSidewalks/OpenSidewalks-Schema](https://github.com/OpenSidewalks/OpenSidewalks-Schema) | **CC BY-ND 4.0** | 63 | 2026-11-16 | El esquema de veredas accesibles **no admite derivados**. |

### La métrica de la pasada

De los **7 repos de esta tabla, en 4 la licencia que muestra GitHub o la wiki
de OSM no coincide con el archivo**: 2 equivocadas (`openrouteservice`,
`wheelmap-frontend`) y 2 `NOASSERTION` (`sa11y`, `AccessMap`). En este plano,
el badge no alcanza: hay que leer el archivo.

### El estándar de la industria, medido por primera vez para este plano

`OpenTravel/OpenTravel-Specifications` (sin archivo de licencia, último commit
2024-11-26) contiene `DisabilityFeature_Enum` con ~163 etiquetas en OTA 2.0
2020A y `wheelchair` 974 veces. **El vocabulario existe en la industria; la
licencia no.**

## 2026-11-23 — sexta pasada (plano de emisiones: modelo, dato y la licencia que no cierra)

Licencias leídas en el `LICENSE` del repo tras `git clone --depth 1`. Fecha =
último commit de `HEAD`. **Columna de estrellas eliminada a propósito en esta
sección: la API de GitHub estaba bloqueada y las estrellas fabricadas son el
defecto que el ciclo 9 encontró en los ciclos 5, 6 y 8.**

| Repo | Licencia (archivo leído) | Último commit | Por qué entra |
|---|---|---|---|
| https://github.com/dupontcyborg/flightyco2 | MIT | 2026-11-16 | Port fiel de TIM 3.0.0, validado contra el ejemplo publicado de Google **dentro del 0,07%**. Es la única implementación permisiva del modelo de referencia del vertical. |
| https://github.com/davidmegginson/ourairports-data | Dominio público (Unlicense) | 2026-11-23 | Commit del día. Aeropuertos con IATA/ICAO/país: el join key de todo cálculo de distancia. |
| https://github.com/google/travel-impact-model | **CC BY 4.0 en `LICENSE`, CC BY-SA 4.0 en el README** | 2026-11-04 | El modelo de referencia — y un repo que **se contradice sobre su propia licencia**. No contiene código. |

Tres filas. Son los tres repos de infraestructura del plano que son reales y
relevantes; el resto del espacio se descartó por licencia o por estar muerto, y
está tabulado en `repos/foundations.md`.

**⚠️ El hallazgo de licencia de este ciclo.** `google/travel-impact-model` dice
dos cosas distintas: el archivo `LICENSE` es **CC BY 4.0**; el `README.md`,
línea 694, dice **CC BY-SA 4.0**. ShareAlike es vírico sobre el dato derivado y
la otra lectura no. Además **no es Apache-2.0**: el único Apache-2.0 del repo
está en las notas al pie 2 y 4 y cubre **los íconos de las figuras**. Un filtro
"Google ⇒ Apache" lo clasifica mal y nadie lo revisa.

**Corrección de dato propio:** la línea 517 de `repos/foundations.md` daba
`J0ANMM/carbon-calculator` como "sin push desde 2023-05-21". El commit real de
`HEAD` es **2022-05-28**. Corregido en origen.

## 2026-11-23 — quinta pasada (plano terrestre: venta y distribución del tramo no aéreo)

| Repo | Licencia (archivo leído) | Stars | Push | Por qué entra |
|------|--------------------------|-------|------|---------------|
| [UnionInternationalCheminsdeFer/OSDM](https://github.com/UnionInternationalCheminsdeFer/OSDM) | **Apache-2.0** (11374B) | 95 | 2026-11-20 | El estándar de **venta** ferroviaria y multimodal (UIC IRS 90918-10), publicado como código. Reconocido por la TSI de telemática de la UE. **Y sin una sola implementación cliente open source.** |
| [entur/netex-gtfs-converter-java](https://github.com/entur/netex-gtfs-converter-java) | **EUPL-1.2** (13793B) | 13 | **2026-11-23** | Push hoy. NeTEx → GTFS, mantenido por el operador estatal noruego. Trae una familia de licencia nueva para esta KB. |
| [entur/kishar](https://github.com/entur/kishar) | EUPL-1.2 | 12 | **2026-11-23** | Push hoy. SIRI → GTFS-Realtime. |
| [OpendataCH/Transport](https://github.com/OpendataCH/Transport) | MIT (1060B) | 269 | 2026-11-22 | API de transporte suizo, viva esta semana. La referencia de API limpia del segmento. |
| [schildbach/public-transport-enabler](https://github.com/schildbach/public-transport-enabler) | **GPL-3.0** (32473B) | 456 | 2026-11-22 | El equivalente Java de `hafas-client`, con más redes. Muy vivo — y copyleft. |
| [transitland/transitland-atlas](https://github.com/transitland/transitland-atlas) | CC BY 4.0 (18657B) | 200 | 2026-11-22 | Directorio abierto de feeds y operadores. Licencia de **dato**, no de código. |
| [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator) | Apache-2.0 (11327B) | 434 | 2026-11-19 | El validador canónico de GTFS. Higiene antes de que el agente lea. |
| [MobilityData/mobility-database-catalogs](https://github.com/MobilityData/mobility-database-catalogs) | Apache-2.0 (11357B) | 354 | 2026-11-19 | Dónde está el feed de cada operador del mundo. |
| [MobilityData/gbfs](https://github.com/MobilityData/gbfs) | **CC BY 3.0** (19467B) | 928 | 2026-11-18 | Micromovilidad compartida. La API de GitHub dice `NOASSERTION`; el archivo es Creative Commons. |
| [dbinfrago/openstation-docs](https://github.com/dbinfrago/openstation-docs) | Apache-2.0 (11344B) | 38 | 2026-11-16 | API OpenStation de DB InfraGO: datos de estaciones alemanas. |
| [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | ISC (`license.md`, 727B) | 372 | 2026-08-23 | El cliente que habla con decenas de operadores europeos. **El repo más grande del plano.** Ver la advertencia de endpoint. |
| [public-transport/db-vendo-client](https://github.com/public-transport/db-vendo-client) | ISC (777B) | 209 | 2026-09-10 | Sucesor de `db-hafas` tras la migración de Deutsche Bahn. |

**Lo que está dormido y hay que decirlo:** `mainmatter/reStations` (Apache-2.0, 8★), **la única
implementación de una API OSDM que existe en el mundo**, no tiene push desde **2025-04-02** — y
además cubre solo la Places API (estaciones), no la venta. `public-transport/db-hafas` (81★)
quedó obsoleto por `db-vendo-client`. `TransitApp/gtfs-fares-v2-validator` (MIT, 7★) está
**archivado**: el único validador del modelo abierto de tarifas está formalmente muerto.

**Dos lecturas de licencia que no se ven desde la API de GitHub, ambas registradas hoy:**
`interline-io/transitland-lib` reporta `NOASSERTION` y es **GPL-3.0 con opción comercial de
pago**; el `LICENSE.txt` de OneBusAway son 547 bytes cuya primera línea es el token sin
expandir `COPYRIGHT_SECTION`. Detalle completo en `repos/foundations.md`.

**El titular del plano:** el estándar de venta es Apache-2.0, está en GitHub, tiene 95
estrellas — y `osdm client implementation` devuelve **0 repositorios**. La consulta
`fare engine open source` también devuelve **0**. Hay con qué **consultar** un tren en Europa
y no hay con qué **venderlo** en ninguna parte.

## 2026-11-23 — cuarta pasada (plano de visibilidad agentic)

| Repo | Licencia | Stars | Push | Por qué entra |
|------|----------|-------|------|---------------|
| [webmachinelearning/webmcp](https://github.com/webmachinelearning/webmcp) | W3C Software and Document License | 5012 | **2026-11-23** | WebMCP: el sitio le **declara funciones** al agente en vez de que el agente lea la pantalla. Push hoy; incubación W3C, **no es estándar**. |
| [schemaorg/schemaorg](https://github.com/schemaorg/schemaorg) | Apache-2.0 | 6316 | 2026-11-20 | El vocabulario que los motores sí consumen. Vivo. |
| [AnswerDotAI/llms-txt](https://github.com/AnswerDotAI/llms-txt) | Apache-2.0 | 2700 | 2026-09-24 | La propuesta `/llms.txt`. Entra **con la evidencia en contra pegada** (abajo). |
| [OvertureMaps/schema](https://github.com/OvertureMaps/schema) | CC-BY-4.0 | 219 | 2026-11-22 | Donde aterriza la alineación OpenTravel↔Overture (GERS IDs). Licencia **de contenido**: obliga a atribuir. |
| [AdamBenDev/hospitality-geo-standard](https://github.com/AdamBenDev/hospitality-geo-standard) | MIT | **0** | 2026-11-21 | Creado hace 7 días. Primer intento MIT de estandarizar GEO de hospitality. |

### El estándar más recomendado del año tiene la evidencia de uso en contra

`llms.txt` aparece en casi todas las guías de "hotel AI-friendly" de 2026. Lo medido *[fuentes
secundarias]*: adopción **9,3%** en top-1000 dominios (Rankability, sep-2026), y —el dato que
importa— **97% de los ~38.000 dominios con un `llms.txt` válido no recibieron ni una petición
del archivo en mayo de 2026** (Ahrefs), con 96% de las peticiones que sí hubo provenientes de
bots. **Ningún proveedor grande confirma usarlo para decidir citas.**

Se deja publicado como apuesta barata; **no se vende como palanca.** La palanca con evidencia
es el JSON-LD del tipo correcto.

### El generador de `llms.txt` más estrellado no tiene licencia y está quieto

`firecrawl/llmstxt-generator` — **540★, sin archivo de licencia** (`LICENSE`, `LICENSE.md` y
`LICENSE.txt` devuelven 404), **sin push desde 2025-06-17** (17 meses). Mismo caso en
`amplifying-ai/awesome-generative-engine-optimization` (542★, sin licencia). **No usar como
dependencia**: sin licencia no hay permiso de uso, por más público que sea el repo.

### El organismo de estándares del vertical, medido

`OpenTravel` —que se sumó a Overture Maps (Linux Foundation) en agosto de 2025 bajo el título
*"AI-ready travel infrastructure"*— tiene **12 repos en GitHub, máximo 22 estrellas, 8 sin
licencia declarada y ningún push desde enero de 2025**. El detalle repo por repo está en
`repos/foundations.md`. **La capa que la prensa llama infraestructura del vertical es, otra vez,
la que está quieta** — el mismo patrón que la tercera pasada encontró en el plano de pago, con
un agravante: acá además falta el permiso legal de uso.

## 2026-11-23 — tercera pasada (plano de pago agentic)

Tercer ciclo del mismo día; las dos secciones anteriores quedan intactas debajo. **El hallazgo
de esta pasada es una inversión de la regla que esta KB venía midiendo hace cuatro ciclos.**

En travel la regla era *plataforma copyleft, infraestructura permisiva*. El plano de pago
agentic **no tiene una sola pieza copyleft**: las cinco especificaciones con tracción son
Apache-2.0 o MIT. La causa es estructural —es una guerra de estándares entre consorcios, y ahí
la licencia restrictiva es una desventaja— y la consecuencia es que **en esta capa la pregunta
deja de ser legal y pasa a ser de apuesta de arquitectura**.

| Repo | Licencia (leída) | Stars | Último push |
|------|------------------|-------|-------------|
| [x402-foundation/x402](https://github.com/x402-foundation/x402) | Apache-2.0 (11324B) | 6822 | 2026-11-20 |
| [Universal-Commerce-Protocol/ucp](https://github.com/Universal-Commerce-Protocol/ucp) | Apache-2.0 (11358B) | 3517 | 2026-11-21 |
| [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) | Apache-2.0 (11359B) | 3283 | **2026-06-17** |
| [agentic-commerce-protocol/agentic-commerce-protocol](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | Apache-2.0 (10947B) | 1609 | **2026-07-18** |
| [forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol) | MIT (1062B) | 180 | 2026-07-08 |

### La capa que la prensa llama central es la que está quieta

Las dos especificaciones de **autorización e interacción** (AP2, ACP) llevan cuatro y cinco
meses sin commit. Las dos de **rieles y comercio** (x402, UCP) empujaron esta semana. Es el
mismo tipo de hallazgo que la segunda pasada registró con las licencias de dato: **lo que se
cita no siempre es lo que se mantiene.** Detalle y cautelas en `intel/trends.md` → 18.

### Brecha travel medida en la misma pasada

`airline payment agent protocol`, `hotel booking payment mandate`, `AP2 mandate implementation`
y `travel refund chargeback agent`: **0 resultados cada una**. El plano de pago es horizontal y
sólido; **su aterrizaje en travel no existe en abierto** (`repos/foundations.md` → *Brechas del
plano de pago*).

## 2026-11-23 — segunda pasada (plano operativo de vuelo)

Segundo ciclo del mismo día; la sección de la mañana queda intacta debajo. **El hallazgo de
esta pasada no es un repo ni un cambio de licencia: es una licencia que no está en el repo.**

| Repo | Licencia (archivo leído) | Stars | Último push | Qué cambió |
|------|--------------------------|-------|-------------|------------|
| [wiedehopf/tar1090](https://github.com/wiedehopf/tar1090) | **GPL-2.0-or-later** (18339B) — GitHub dice `NOASSERTION` | 1979 | 2026-11-21 | Entra por primera vez. El repo más estrellado del plano de datos de vuelo. |
| [jpatokal/openflights](https://github.com/jpatokal/openflights) | AGPL-3.0 (34523B) | 1686 | 2026-11-22 | Entra por primera vez. El dataset de rutas y aerolíneas más citado del mundo, bajo copyleft de red. |
| [wiedehopf/readsb](https://github.com/wiedehopf/readsb) | **GPL-3.0-or-later** (2155B → `COPYING`) — GitHub dice `NOASSERTION` | 707 | 2026-11-11 | Entra por primera vez. El decodificador ADS-B de producción. |
| [junzis/pyModeS](https://github.com/junzis/pyModeS) | GPL-3.0 (35140B) | 674 | 2026-11-11 | Entra por primera vez. El puente hacia un stack de datos de vuelo en Python. |
| [sdr-enthusiasts/docker-adsb-ultrafeeder](https://github.com/sdr-enthusiasts/docker-adsb-ultrafeeder) | GPL-3.0 (35149B) | 608 | 2026-11-22 | Entra por primera vez. Contenedor todo-en-uno para levantar un receptor propio. |
| [openskynetwork/opensky-api](https://github.com/openskynetwork/opensky-api) | GPL-3.0 (35147B) **+ términos de dato no comerciales** | 476 | 2026-11-05 | Entra por primera vez, **y es el caso que da nombre a esta pasada**. Ver abajo. |
| [dirkhh/adsb-feeder-image](https://github.com/dirkhh/adsb-feeder-image) | GPL-3.0 (35149B) | 407 | 2026-11-22 | Entra por primera vez. Imagen de sistema lista para alimentar redes ADS-B. |
| [rsadsb/adsb_deku](https://github.com/rsadsb/adsb_deku) | MIT (1071B) | 732 | 2026-01-04 | Entra por primera vez. El decodificador permisivo más estrellado — y **~10 meses sin push**. |

### La licencia que no está en el repo

Todo el método de verificación que esta KB construyó en noviembre —no confiar en el badge de
GitHub, abrir el archivo de licencia, anotar su tamaño y la fecha en que se leyó— **da el
resultado correcto y aun así insuficiente** en este plano.

`openskynetwork/opensky-api` es GPL-3.0: el archivo está donde debe, dice lo que dice, y
cumplirlo es cuestión de correr el binding como proceso separado. Pero **OpenSky Network es
una asociación suiza sin fines de lucro**, y sus **términos de dato** —según las fuentes
secundarias consultadas— conceden el uso para investigación y educación sin fines de lucro,
evaluación interna no comercial y fines gubernamentales, **sin licenciar el uso comercial**.
El archivo de licencia del repositorio **no dice nada de eso**, porque no es su trabajo
decirlo.

**Regla nueva para esta KB, que vale para todas las industrias de la red:** cuando un repo es
un **cliente de un servicio de datos** —y no una librería autocontenida— hay **dos**
documentos que leer, y el segundo no vive en GitHub. Los repos de esta tabla que son
decodificadores (`readsb`, `pyModeS`, `adsb_deku`, `tar1090`) operan sobre señal que uno mismo
recibe: ahí la licencia del código es toda la historia. Los que son **clientes de red**
(`opensky-api`, y `FlightRadarAPI` en `agents/top.md`) traen una segunda condición que el
badge de GitHub, el archivo de licencia y esta KB **no pueden verificar solos**.

⚠️ **Límite declarado:** `opensky-network.org` y `zenodo.org` no resuelven DNS desde el
entorno de ingesta, igual que los dominios de la UE registrados en la pasada de la mañana. Lo
anterior está corroborado por fuentes secundarias concordantes pero **no leído en la fuente
oficial**, y así debe presentarse a cualquier cliente hasta que se verifique desde una red sin
esta restricción.

## 2026-11-23

**El hallazgo del ciclo es un cambio de licencia, no un repo nuevo.**

| Repo | Licencia | Stars | Último push | Qué cambió |
|------|----------|-------|-------------|------------|
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | **Apache-2.0** (era AGPL-3.0) | 113 | 2026-11-23 | **Relicenciado de AGPL-3.0 a Apache-2.0.** Commit `ce8dec8`, *"chore: relicense Kamra core to Apache-2.0 (#591) (#631)"*, fechado **2026-11-21** — el mismo día en que el ciclo anterior leyó el archivo y encontró AGPL-3.0. Verificado hoy clonando el repo y siguiendo el historial de `license.txt` (11358B, texto Apache completo, en `main` y en `master`). Convierte al único PMS diseñado para ser operado por agentes en **el PMS permisivo más grande del vertical**. |
| [eu-digital-identity-wallet](https://github.com/eu-digital-identity-wallet) (org) | **tres licencias distintas, a propósito** | 780 / 309 / 243 / 66 / 64 / 47 / 43 | 2026-11-17 … 2026-11-23 | Entra a la KB por primera vez. Ver *Estratificación de licencia* abajo: la especificación, las apps de referencia y las librerías **no comparten licencia**, y la diferencia decide la arquitectura. |
| [sivakumar-mahalingam/fastmrz](https://github.com/sivakumar-mahalingam/fastmrz) | Apache-2.0 | 174 | 2026-11-23 | Push hoy. Infraestructura de lectura de documento bajo licencia permisiva. |
| [liketrek/TREK](https://github.com/liketrek/TREK) | AGPL-3.0 | 15881 | 2026-11-22 | +39★ en dos días. Sigue siendo el repo de travel más grande y sigue siendo copyleft de red. |
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | OSL-3.0 / AFL-3.0 | 14509 | 2026-11-20 | +9★. Estable. |
| [headwaymaps/headway](https://github.com/headwaymaps/headway) | Apache-2.0 | 3022 | 2026-11-22 | Sin cambio de estrellas en dos días, push activo. |
| [motis-project/motis](https://github.com/motis-project/motis) | MIT | 630 | 2026-11-21 | +2★. |

### Estratificación de licencia del EU Digital Identity Wallet

Leídos los archivos de licencia el 2026-11-23, la organización oficial de la Comisión Europea
usa **tres licencias según la capa**, y esto no es desprolijidad, es diseño:

| Capa | Repos | Licencia (archivo leído) | Qué implica para un engagement |
|------|-------|--------------------------|-------------------------------|
| Especificación (ARF) | [`eudi-doc-architecture-and-reference-framework`](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework) (780★) | **CC BY 4.0** (`LICENCE`, 249B) | Documentación con atribución. **Se puede citar, derivar y usar comercialmente.** GitHub la reporta como `NOASSERTION`. |
| Apps de referencia | [`eudi-app-android-wallet-ui`](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) (243★), [`eudi-app-ios-wallet-ui`](https://github.com/eu-digital-identity-wallet/eudi-app-ios-wallet-ui) (93★), [`av-app-android-wallet-ui`](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui) (309★) | **EUPL-1.2** (`LICENSE.txt`, 13961B) | Copyleft europeo con cláusula de compatibilidad. **Forkear la app arrastra la obligación al producto del cliente.** |
| Librerías y servicios | [`eudi-lib-android-wallet-core`](https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-core) (64★), [`eudi-srv-pid-issuer`](https://github.com/eu-digital-identity-wallet/eudi-srv-pid-issuer) (43★), [`eudi-srv-verifier-endpoint`](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) (66★), [`eudi-lib-jvm-openid4vci-kt`](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt) (47★), [`eudi-lib-ios-wallet-kit`](https://github.com/eu-digital-identity-wallet/eudi-lib-ios-wallet-kit) (43★) | **Apache-2.0** (`LICENSE`, 9425–11357B) | Permisivas. **Acá se construye.** |

**Regla operativa, en una línea: integrar contra las librerías y servicios Apache-2.0; tratar
las apps EUPL-1.2 como referencia de UX para leer, no como base para forkear.**

Esto **invierte** el hallazgo que la KB de retail registró el mismo mes sobre beckn/ONDC, donde
la especificación era la pieza restrictiva (CC BY-NC-SA, *NonCommercial*) y las
implementaciones eran permisivas. Acá la especificación es la pieza **más** libre de las tres.
La lección generaliza a las 12 industrias y ya se cumplió en las dos direcciones:
**la licencia de una especificación y la de su implementación son variables independientes —
hay que leer las dos, y no se puede predecir una desde la otra.**

**Nota de método, la más cara de este ciclo.** El ciclo anterior leyó el archivo de licencia de
Kamra correctamente, y **48 horas después el dato era falso**. No fue un error de medición: fue
una medición con fecha de vencimiento. De acá en más, **toda licencia citada en esta KB lleva
la fecha en que se leyó el archivo**, y una licencia verificada hace más de una semana se
vuelve a verificar antes de comprometerla en una propuesta. Un repo puede relicenciarse entre
el kickoff y la firma.

---

## 2026-11-21

Movimiento en la capa de plataforma, no de agente. Verificado hoy.

| Repo | Licencia | Stars | Último push | Qué cambió |
|------|----------|-------|-------------|------------|
| [liketrek/TREK](https://github.com/liketrek/TREK) | AGPL-3.0 | 15842 | 2026-11-20 | **El repo de travel más grande del ecosistema open source hoy.** Planificador completo con colaboración en tiempo real, bookings, presupuestos, packing list y MCP server "AI-ready". Creado 2026-03-19: 15.8k★ en ocho meses. AGPL-3.0 verificado (34524B) — copyleft de red, decisivo para un SaaS. |
| [Qloapps/QloApps](https://github.com/Qloapps/QloApps) | OSL-3.0 (core) / AFL-3.0 (módulos) | 14500 | 2026-11-20 | Sigue siendo el PMS + booking engine open source más maduro, y sigue activo. |
| [punitarani/fli](https://github.com/punitarani/fli) | MIT | 3510 | 2026-11-11 | Se consolidó como el acceso de facto a inventario aéreo sin contrato de GDS. |
| [headwaymaps/headway](https://github.com/headwaymaps/headway) | Apache-2.0 | 3022 | 2026-11-21 | Push hoy. Stack de mapas self-hosted completo: relevante cuando el cliente no puede enviar ubicaciones de huéspedes a una API de terceros. |
| [Kamra-PMS/kamra-pms](https://github.com/Kamra-PMS/kamra-pms) | AGPL-3.0 | 109 | 2026-11-21 | Push hoy. Se presenta como "el primer PMS open source agentic-AI-ready". 109★ desde julio 2026. Licencia en `license.txt` (minúscula) — el probe habitual de `LICENSE` no la encuentra. |
| [motis-project/motis](https://github.com/motis-project/motis) | MIT | 628 | 2026-11-20 | Ruteo multimodal + geocoding + tiles en un binario, bajo MIT. La salida permisiva frente a OTP (LGPL) y Nominatim (GPL). |
| [BlinkTagInc/node-gtfs](https://github.com/BlinkTagInc/node-gtfs) | MIT | 506 | 2026-11-17 | Mantenimiento activo del puente GTFS → SQL. |
| [TelivityAI/haip](https://github.com/TelivityAI/haip) | Apache-2.0 | 60 | 2026-11-19 | PMS hotelero API-first en TypeScript/NestJS. 60★ (no ~300★ como registraron ciclos previos). La licencia Apache está completa aunque el archivo pese 10760B en lugar de 11357B — es espaciado, no texto faltante. |

**Observación del ciclo:** el crecimiento está en **plataforma vertical con MCP incorporado**
(TREK, Kamra, HAIP, OTAIP), no en frameworks de agentes nuevos. El patrón que se repite es:
sistema operativo real + servidor MCP propio. Para Globant esto es favorable — significa que
la capa agentic se enchufa en lugar de construirse.

**Nota de licencia del ciclo:** los tres repos con más tracción del vertical (TREK 15.8k AGPL-3.0,
QloApps 14.5k OSL-3.0, Kamra 109 AGPL-3.0) son **todos copyleft**. Los permisivos son las piezas
de infraestructura (graphhopper, valhalla, photon, motis, fli). Esa asimetría define la
arquitectura: plataforma copyleft como servicio separado, lógica propietaria del cliente en los
componentes permisivos.

---

## 2026-07-02 *(historia — conservada, con auditoría al 2026-11-21)*

Esta sección era idéntica a la de `agents/trending.md`, lo que significa que el pipeline escribía
el mismo query en dos archivos. Se conserva por integridad del historial.

| Repo | Licencia registrada | Stars registrados | Estado 2026-11-21 |
|------|--------------------|-------------------|-------------------|
| [voyant-travel/voyant](https://github.com/voyant-travel/voyant) | Apache-2.0 | 5 | ❌ **MUERTO** |
| [s6s8/provodnik.app](https://github.com/s6s8/provodnik.app) | ? | 0 | ❌ **MUERTO** |
| [UjjwalSaini07/Wander-Desk](https://github.com/UjjwalSaini07/Wander-Desk) | MIT | 1 | ✅ vivo |
| [liu-dongfang/flight-deal-finder-showcase](https://github.com/liu-dongfang/flight-deal-finder-showcase) | MIT | 0 | ✅ vivo |
| [DIDA-AI/Dida-hotel-MCP-CN](https://github.com/DIDA-AI/Dida-hotel-MCP-CN) | MIT | 0 | ❌ **MUERTO** → rebrand a `RollingGo-AI/RollingGo-hotel-MCP-CN` |
| [SilasUTK/siam-on-cloud](https://github.com/SilasUTK/siam-on-cloud) | ? | 0 | ❌ **MUERTO** |
| [PAC0119/staywisee](https://github.com/PAC0119/staywisee) | ? | 0 | ✅ vivo, sin licencia |
| [atlasforcn/startup-luggage-guardian](https://github.com/atlasforcn/startup-luggage-guardian) | ? | 0 | ✅ vivo, sin licencia |
| [thatskiff33/AlpineClubBookingsNZ](https://github.com/thatskiff33/AlpineClubBookingsNZ) | MIT | 3 | ✅ vivo |
| [jdpangilinan02/family-book](https://github.com/jdpangilinan02/family-book) | MIT | 0 | ❌ **MUERTO**, y nunca fue travel |

Además, las dos filas que `repos/foundations.md` traía del mismo ciclo:

| Repo | Registrado como | Estado 2026-11-21 |
|------|-----------------|-------------------|
| [nicolv23/OpenHotelFR](https://github.com/nicolv23/OpenHotelFR) | "fundacional", MIT, 1★ | ✅ vivo, pero 1★ no es una base fundacional |
| [MewsSystems/fiscalizations](https://github.com/MewsSystems/fiscalizations) | "fundacional", MIT, 62★ | ✅ vivo. Es una librería .NET de **facturación fiscal** de Mews — real y útil para compliance hotelero, pero no es una base de plataforma |

---
*Append-only. No reescribir las secciones de arriba: agregar una nueva fechada.*
