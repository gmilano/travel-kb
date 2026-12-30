# Sobre de predicciones — pasada 120 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`,
ANTES del primer `git ls-remote`, ANTES del primer `git clone` de un repositorio de TERCEROS y ANTES
del primer byte de `raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `git clone --depth 1` del propio `gmilano/travel-kb`
**primero** y `add_repo(access:push)` **en la misma vuelta** — el clon salió sin esperar a la
credencial, así que **el orden difiere del de la 117, la 118 y la 119** y se dice en vez de copiar la
frase heredada. **Ni el clon ni el `add_repo` leen un byte de dominio de terceros:** uno copia el
repositorio de esta misma KB, el otro acuña credencial de empuje. **Ninguno es sonda.** Cero
búsquedas, cero `search/repositories`, cero `ls-remote`, cero `raw` antes de esta línea.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `awk`, `grep -n`,
`find`, `wc`, `git log`) el marcador y el sobre de la 119, las cabeceras y colas de los ocho ficheros
de contenido, las **nominaciones para la 120** al final de `intel/trends.md`, el `rotation.json` de la
flota y la FORMA (no el contenido agregado) de `pasada119_cobertura_v2.json`,
`pasada119_hermanos.json`, `pasada119_resondeo.json` y `pasada119_wallet_dos_sentidos.json`. Se
escribió y se corrió **un** instrumento propio con `python3 -I`: `compose/pasada120_medida_local.py`
(**108-D2**: instrumento PROPIO; el de la 119 se leyó, no se ejecutó). **Leer un artefacto no es
ejecutar una sonda. Cero red antes de este sello.**

🟢 **LA 120 NO COMPARTE FECHA CON LA 119: es `2026-12-30` y las tres anteriores (117, 118, 119) eran
`2026-12-29`.** Se dice porque el sobre de la 119 tuvo que advertir lo contrario —*«quien lea estos
ficheros por fecha leerá tres pasadas como una»*— y esta vez la fecha **sí** discrimina. El año se
calcula (`date +%Y` = **2026**), nunca se escribe a mano.

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

Tres cosas se midieron aquí, sin red, y **ninguna se convierte en predicción**: una cota sobre un
número que ya está en mi pantalla no es una cota (regla de la 118, aplicada por tercera pasada).

> **`120-M1` — PUNTERO REGIONAL: DESFASE CERO, RACHA HONESTA 20.**
> La 119 publicó `562 · 4544 · 9472 · 13892 · 18783` y `git show HEAD:intel/market.md` devuelve
> **exactamente** `562 · 4544 · 9472 · 13892 · 18783`. **Y el control de `116-D9` se reproduce por
> séptima vez: la subcadena `### EMEA` da 22 y la cabecera anclada a línea sigue siendo UNA.**

> **`120-M2` — 🥇🥇🥇 LAS 17 AFIRMACIONES DE AUSENCIA PUBLICADAS POR ESTA KB USAN, LAS 17, UN
> DENOMINADOR PAR. CERO RED, Y ES LA MITAD DE LA NOMINACIÓN 1 RESUELTA ANTES DE SONDEAR NADA.**
> `pasada120_medida_local.py` ancla el operador en la ETIQUETA SEMÁNTICA (*«ausente/sin ningún
> fichero … en N rutas»*, obligación 143) y encuentra **17 afirmaciones** con
> **N ∈ {10 (×3), 12 (×3), 52 (×7), 54 (×1), 62 (×3)}**. **Los cinco valores son pares**, y cada uno
> factoriza como *nombres × 2 ramas*: 5×2, 6×2, 26×2, 27×2, 31×2. 🔑 **La paridad no es una
> curiosidad: es la FIRMA del producto cartesiano. `Patrón 219` dijo que `master` es alias de `main`;
> la paridad dice que el 100 % de las cifras publicadas de esta KB llevan la dimensión de rama
> dentro, y que para un repositorio *main-only* el denominador verdadero es N/2 exacto.** **Lo que
> esta medida NO decide es cuántos son main-only: eso es `120-P1` y exige red.**
> **Controles en los dos sentidos antes de usar el recuento (obligación 140):** *«61 de 65 sin ningún
> fichero en 62 rutas»* → **sí**; *«se publica como ausente en 10 rutas»* → **sí**; *«el planificador
> calcula 62 rutas multimodales»* → **NO** (es contenido del vertical con la forma exacta de la
> afirmación). 🔴 **Y el excedente de la marca tipográfica es 155:** `\b\d{1,3} rutas\b` devuelve 172
> coincidencias donde la etiqueta devuelve 17 — **diez veces más**, incluidas `44 rutas` (×40) y
> `52 rutas` (×43) que son filas de tabla y prosa de itinerarios. **Contar por la marca habría
> inflado la nominación 1 en un orden de magnitud.**

> **`120-M3` — EL CAMPO DE FLOTA SIGUE 36 IDS POR DEBAJO, Y YA ES LA QUINTA VEZ EN LA FLOTA.**
> `rotation.json` dice `travel: 23`; el máximo **ETIQUETADO** en los ficheros es **#59**
> (83 lecturas, huecos `25–28` y `31`). Leer el campo solo habría re-emitido **36 ids ya en uso**.
> ⇒ **esta pasada es `#60`**, y su operador de marca tipográfica llega a **#1902** (contenido del
> vertical: números de ley modelo, issues, normas). **Control + (`#59`) y − (`#1758`, `#632`)
> verificados antes de usar el valor; `#60` aparece 0 veces en el corpus.**

---

## Denominadores conocidos AL SELLAR (obligación 133), RE-DERIVADOS aquí (obligación 116)

| Denominador | Valor al sellar | Fuente | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros | **1983** (la 119 selló 1979 ⇒ **+4**) | `pasada120_medida_local.py`, `github\.com/<owner>/<repo>` | CORPUS |
| Los mismos en minúsculas | **1978** ⇒ **5 difieren sólo en la caja** (`114-D4`, **séptima** reproducción exacta) | ídem | CORPUS |
| Filas de tabla que citan un slug | **4221** (la 119 selló 4214 ⇒ **+7**) | ídem | CORPUS |
| 🥇 Afirmaciones de ausencia publicadas, ancladas a etiqueta | **17**, con **N par las 17** | ídem — **es la base de `120-P1`** | CORPUS |
| Excedente de la marca `N rutas` sobre la etiqueta | **155** (172 vs 17) | ídem | CORPUS |
| Censo de ausencias de la 117 a re-sondear | **56** de 65 | `pasada117_p1_resultado.json`, LEÍDO | ARTEFACTO |
| 🥇 Adaptadores de `otaip` SIN `money-path` propio | **20**, **sellados por NOMBRE abajo** (la 119 publicó sólo el cardinal) | `pasada119_cobertura_v2.json`, LEÍDO; coherencia 7+20=27 y disjuntos: **True** | ARTEFACTO |
| Hermanos leídos a mano por la 119 | **8** filas | `pasada119_hermanos.json`, LEÍDO | ARTEFACTO |
| Serie de patrones | máximo **219**, **204 distintos** ⇒ el siguiente es **`Patrón 220`** | ídem, `Patr.{0,4}n\s+(\d+)`, control **+** (`['219','143']`) y **−** (vacío) | CORPUS |
| Serie de obligaciones | máximo **143** ⇒ la siguiente sería la **144** | ídem | CORPUS |
| Serie de ruido | máximo ETIQUETADO **#59** ⇒ **esta pasada es `#60`** | ídem, anclado en la etiqueta (obligación 143) | CORPUS |
| Campo de flota `travel` en `rotation.json` | **23** ⇒ **36 ids POR DEBAJO** del máximo local | `rotation.json`, LEÍDO, **nunca usado como fuente** | ARTEFACTO |
| Línea de prepend de los dos `trending.md` | **17** y **16** | `pasada120_medida_local.py` | CORPUS |

### Los 20 adaptadores de `otaip`, SELLADOS POR NOMBRE antes de abrir su árbol

`accelya` · `airgateway` · `apaleo` · `beds24` · `booking-demand` · `channex` · `cloudbeds` ·
`expedia-rapid` · `hostaway` · `kyte` · `mews` · `mystifly` · `nuitee-liteapi` · `opera-cloud` ·
`pkfare` · `priceline` · `ratehawk` · `siteminder` · `travelport` · `verteil`

**Los 7 con `money-path` propio, también sellados:** `amadeus` · `booking-connectivity` · `ean` ·
`hotelbeds` · `sabre` · `tbo` · `webbeds`. 🔴 **Se sellan los NOMBRES porque `Receta P119-1` manda
citar «20 sin money-path propio» en una propuesta y un cardinal sin nombres no es auditable: la 119
descubrió exactamente así que la cifra anterior («17 sin probar») era falsa.**

---

## Las cotas de esta pasada

🔴 **El marcador de la 119 cerró 4-ACIERTO-2-REFUTADA y dijo que TRES de los cuatro aciertos estaban
huecos por dentro.** Esta pasada sella en contra de ese modo de fallar: **cada cota de abajo nombra
el operador con el que se medirá y la condición de NO PUNTUABLE**, y tres (`P1a`, `P2a`, `P3`)
predicen contra algo que esta KB ya ha escrito como si estuviera resuelto.

### `120-P1` — nominación 1: ¿cuánta de la «ausencia en N rutas» era un ALIAS?

`120-M2` ya midió que las 17 afirmaciones usan denominador par. Lo que falta es la otra mitad y exige
red. **Operador declarado: `git ls-remote --heads <url>`, UNA llamada por slug, 56 llamadas, y se
leen los nombres de rama — nunca `HEAD` simbólico, nunca la API.**

- **`120-P1` (cota principal):** de los **56** slugs del censo, **≥ 40 serán *main-only*** (existe
  `refs/heads/main` y **no** existe `refs/heads/master`). ⇒ **REFUTADA por debajo de 40.**
  Si acierta, **la dimensión de rama de esas afirmaciones era un alias en ≥ 71 % de los casos y el
  denominador verdadero es N/2.**
- **`120-P1a` (la incómoda, y va contra la corrección que la propia nominación propone):** **≥ 1 de
  los 56 será *master-only*** (existe `master`, **no** existe `main`). ⇒ **REFUTADA en 0.** 🔑 **Si
  acierta, «sondear `main` en vez del producto cartesiano» introduce una ceguera NUEVA donde hoy hay
  inflación, y la nominación 1 pide justo eso. La corrección correcta sería `HEAD`, no `main`.**
- **`120-P1b`:** **≥ 1 de los 56 tendrá AMBAS** ramas como cabezas distintas ⇒ **el alias no es
  universal y la inflación no se puede corregir dividiendo por 2 en todas partes.**
  ⇒ **REFUTADA en 0.**
- **NO PUNTUABLE declarado:** si `git ls-remote` está bloqueado en este entorno (la 119 lo usó con
  éxito; **no se hereda como garantía**), `120-P1` entero **no puntúa** y se publica el error exacto.
  **No se sustituye por la API:** `search/repositories` devuelve `default_branch`, que es UNA rama y
  no responde si la otra existe. 🔴 **Y toda ausencia que esta pasada publique seguirá diciendo
  «ausente en N rutas», nunca «sin concesión» (`118-D1`, `117-D1`).**

### `120-P2` — nominación 2: los 20 adaptadores × capacidad × ensayo, que es un anexo de propuesta

- **`120-P2` (cota principal):** de los **20 sellados por nombre arriba**, **≥ 15 tendrán la capacidad
  `Book` declarada IMPLEMENTADA (no `Pending`)** en `docs/architecture/ADAPTER_STATUS.md`.
  ⇒ **REFUTADA por debajo de 15.**
- **`120-P2a` (la incómoda, contra la autodeclaración que la 118 auditó entera y dio por buena):** el
  fichero **NO cubrirá a los 20**: la 119 leyó **12 celdas `TCK verified` + 2 `Pending` = 14**, que no
  alcanza para 27 adaptadores. ⇒ **≥ 1 de los 20 estará AUSENTE del fichero.**
  **REFUTADA si los 20 aparecen.** 🔑 **Si acierta, el «cuarto canal de autodeclaración» que la 119
  celebró tiene cobertura parcial, y citarlo como si cubriera el catálogo es el mismo error que la
  119 encontró en el scorecard.**
- **Entregable comprometido:** una tabla **adaptador × capacidad × ensayo** sobre los 20, en
  `verticals/solutions.md`. **Si `P2` se refuta, la tabla se publica igual** — el entregable no
  depende del veredicto.
- **NO PUNTUABLE declarado:** si `git clone --depth 1` de `TelivityAI/otaip` falla (la 118 y la 119 lo
  lograron; no se hereda), `120-P2` **no puntúa**. **No se sustituye por el README ni por la API:
  medir el árbol exige el árbol.**

### `120-P3` — nominación 3: el umbral de homónimos, puntuado contra las 8 filas leídas a mano

La nominación manda *«fijar un umbral (p. ej. ≤ 3 homónimos) y medir su precisión contra las 8 filas
leídas a mano»*, y añade: **«no re-nominar *busca hermanos* sin este umbral: el operador sin él
fabrica parentescos»**. 🔴 **El reparto de homónimos de los 8 NO se agregó en
`pasada120_medida_local.py` A PROPÓSITO** (ver `AVISO_P3` en su JSON): se puntúa en
`compose/pasada120_umbral.py`, **después** del commit de este sobre. **Lo único que ya estaba a la
vista al abrir el artefacto se declara aquí: la PRIMERA fila, `0chu0/Triply-travel-planner`, tiene
5 homónimos y 1 que concede ⇒ el umbral ya la rechaza. La cota es, en realidad, sobre las otras 7.**

- **`120-P3`:** aplicando **≤ 3 homónimos**, **≥ 4 de las 8 filas quedarán RECHAZADAS** (> 3
  homónimos) ⇒ contando la fila ya vista, **≥ 3 de las 7 restantes**. Es decir: **el operador tal como
  lo corrió la 119 admitió colisión de nombre en al menos la mitad de sus hallazgos.**
  ⇒ **REFUTADA por debajo de 4.** **Cero red.**
- **`120-P3a`:** **≥ 1** de las 8 tendrá **exactamente 1** homónimo ⇒ existe el extremo limpio y el
  umbral no es una línea arbitraria en un continuo. ⇒ **REFUTADA en 0.**

### `120-P4` — nominación 4: el medidor de REFERRALS, que la 119 declaró entregable

- **`120-P4`:** **NO existe** repositorio abierto que cruce los **DOMINIOS CITADOS por un asistente**
  con el **log de referrers** de un sitio. ⇒ **ACIERTO en 0; REFUTADA con 1 solo repositorio que lo
  haga y cuya concesión se LEA del fichero.** **Si acierta, el hueco ES el entregable y se escribe
  con su alcance acotado, no como «tendencia».**

### `120-P5` — las dos mitades del canal obligado, medidas POR SEPARADO (`Patrón 214`)

- **`120-P5` (mitad regional):** las cuatro consultas regionales devolverán **0** repositorios que no
  estén ya entre los **1983** slugs del corpus. ⇒ **ACIERTO en 0.** 🔴 **Declarado antes de verlo: un
  cero aquí se publica como «cero resultados de prensa para esta consulta literal», JAMÁS como «la
  región no produce software» — `Patrón 214` midió que esta consulta mide cobertura de prensa.**
- **`120-P5a` (mitad global, puntuable):** **≥ 1** repositorio nuevo para el corpus, **con su
  concesión LEÍDA DEL FICHERO** (nunca del campo `license`: falló en dirección restrictiva en
  `118-D4` y permisiva en la 89). ⇒ **REFUTADA en 0.**

### `120-P6` — el hueco de ERP/CRM de travel, VIGÉSIMA pasada consecutiva

- **`120-P6`:** la consulta de plataformas verticales **no** devolverá ningún ERP/CRM específico de
  travel bajo **MIT / Apache-2.0 / BSD**. ⇒ **ACIERTO; REFUTADA con uno solo cuya concesión se lea
  del fichero.** **Si acierta por vigésima vez, el argumento de `Odoo` + módulos deja de ser una
  recomendación y pasa a ser una medida con veinte repeticiones.**

---

## Lo que esta pasada declara y NO promete

- **Nominación 5 (canal `package.json` sobre los 1983 slugs, agrupado por lenguaje): NO se
  intentará. QUINTA pasada declarándolo.** **Sigue viva y sigue siendo la más grande.** 📌 **Son 1983
  peticiones mínimas y no caben en una pasada; lo que SÍ cabría es acotarla a un estrato por lenguaje
  y decir cuál — se deja nominado con esa forma, no con la genérica.**
- **Nominación 6 (ceguera de la API sobre los 236 de `99-M3`): VIGESIMOQUINTA pasada sin medir.**
  Declarado, no prometido.
- 🔴 **`*.europa.eu` (decimoséptima pasada), `camara.leg.br`, `senado.leg.br`,
  `www.phocuswright.com` (décima) y `www.labeline.com`: mientras sigan bloqueados, «no hay regulación
  hallada» en EMEA y LATAM significa «no la he podido leer».** Se re-comprobará **una vez** y se
  publicará el código HTTP, no una impresión.
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA OCTAVA pasada sin concesión.**
  Decenas de miles de filas bajo ninguna concesión. **Bloqueo nombrado, decisión del dueño.**
- **`curl -sI` es 403 en este entorno (18.ª pasada consecutiva):** se usa
  `curl -s -o /dev/null -w '%{http_code}'`. **La obligación del prompt de verificar toda URL se
  cumple con ese operador, y se dice que el operador es otro.**

## Las ocho consultas obligadas

Se correrán las cuatro globales y las cuatro regionales del prompt con el **año calculado**
(`date +%Y` = **2026**), nunca escrito a mano, y **se publicarán literalmente** junto a su recuento.
**Las dos mitades se puntúan por separado (`120-P5` / `120-P5a`), nunca como un solo número.**
