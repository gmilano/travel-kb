# Sobre de predicciones — pasada 119 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`,
ANTES del primer `git ls-remote`, ANTES del primer `git clone` de un repositorio de TERCEROS y ANTES
del primer byte de `raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `add_repo(access:push)` sobre `gmilano/travel-kb`
**primero**, `git clone --depth 1` del propio `gmilano/travel-kb` **después** — **el mismo orden que
la 117 y la 118**, y se dice que es el mismo en vez de presentarlo como novedad. **Ni el clon ni el
`add_repo` leen un byte de dominio:** uno acuña credencial de empuje, el otro copia el repositorio de
esta misma KB. **Ninguno es sonda.** Cero búsquedas, cero `search/repositories`, cero `ls-remote`,
cero `raw` antes de esta línea.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `sed -n`, `grep -n`,
`find`, `wc`) el marcador de la 118, el sobre de la 118, `pasada117_p1_resultado.json`,
`pasada117_p1_corregido.json`, `pasada118_medida_local.py`, las cabeceras y colas de los ocho
ficheros de contenido, las **nominaciones para la 119** al final de `intel/trends.md` y el
`rotation.json` de la flota. Se escribió y se corrió **un** instrumento propio con `python3 -I`:
`compose/pasada119_medida_local.py` (**108-D2**: instrumento PROPIO; el de la 118 se leyó, no se
ejecutó). **Leer un artefacto no es ejecutar una sonda. Cero red antes de este sello.**

🔴 **LA 119 COMPARTE FECHA CON LA 118 Y CON LA 117: las tres son `2026-12-29`.** Se dice porque el
`updated:` de los ocho ficheros ya decía `2026-12-29` **antes** de que esta pasada tocara nada, así
que **la fecha no distingue a esta pasada de la anterior y el único discriminante fiable es el
número de pasada y el commit.** Quien lea estos ficheros por fecha leerá tres pasadas como una.

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

Tres cosas se midieron aquí, sin red, y **ninguna se convierte en predicción**: una cota sobre un
número que ya está en mi pantalla no es una cota (regla de la 118, aplicada de nuevo).

> **`119-M1` — EL ESTRATO `wallet` NO ES «0 DE 17»: SU DENOMINADOR ES HOY 20, Y AVERIGUARLO COSTÓ
> CERO RED Y UNA REGEX.**
> Ocho pasadas (115, 116, 117, 118 y las tres anteriores) escribieron *«estrato `wallet`, 0 de 17:
> N-ésima pasada sin medir»* y lo declararon *«la mejor nominación sin tocar»*.
> `pasada119_medida_local.py` cuenta **57 filas de tabla** que dicen `wallet` con límite de palabra,
> y **20 slugs distintos** en ellas — **17 era el denominador de la pasada 114 y nadie lo volvió a
> contar en ocho pasadas**. 🔑 **El «0 de 17» no era la medida pendiente: era el RECALL de una aguja
> genérica contra un estrato cuyo tamaño también había cambiado. Declarar algo «sin medir» ocho
> veces seguidas no es lo mismo que no poder medirlo; una de las dos mitades costaba una regex.**
> ⇒ **La parte que SÍ necesita red —el recall con token de OBJETO— es lo que sella `119-P5`.**

> **`119-M2` — LA LISTA CERRADA DE 16 FAMILIAS VUELVE A FALLAR EN LOS DOS CASOS QUE YA LA ROMPIERON,
> REPRODUCIDO AL SELLAR.**
> Con anclaje por límite de palabra (**118-D3**: `MIT` vive dentro de `transmit`, `limited` y
> `permitted`), la lista devuelve `None` para el cuerpo de **`117-D4`** (licencia a medida: *«granted
> to the Client for internal use only»*) y `None` para el de **`118-D4`** (`CC0`: *«has waived all
> copyright»*), mientras el control positivo (MIT real) devuelve `MIT` y el control negativo
> (*«transmit limited copies as permitted»*) devuelve `None`. **Los cuatro controles en los dos
> sentidos, antes de usar el operador.** ⇒ **lo que esta pasada puede sellar no es que la lista
> falle —eso ya está medido— sino si falla sobre cuerpos NUEVOS: `119-P3`.**

> **`119-M3` — PUNTERO REGIONAL: DESFASE CERO, RACHA HONESTA 19.**
> La 118 publicó `562 · 4515 · 9412 · 13806 · 18666` y `git show HEAD:intel/market.md` devuelve
> **exactamente** `562 · 4515 · 9412 · 13806 · 18666`. **No se sella como cota por la misma regla.**
> **Y el control de `116-D9` se reproduce por sexta vez: la subcadena `### EMEA` da 21 y la cabecera
> anclada a línea sigue siendo UNA.**

---

## Denominadores conocidos AL SELLAR (obligación 133), RE-DERIVADOS aquí (obligación 116)

| Denominador | Valor al sellar | Fuente | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros | **1979** (la 118 selló 1977 ⇒ **+2**) | `pasada119_medida_local.py`, `github\.com/<owner>/<repo>` | CORPUS |
| Los mismos en minúsculas | **1974** ⇒ **5 difieren sólo en la caja** (`114-D4`, **sexta** reproducción exacta) | ídem | CORPUS |
| Filas de tabla que citan un slug | **4214** (la 118 selló 4187 ⇒ **+27**) | ídem | CORPUS |
| Censo de ausencias de la 117 | **65**, de los cuales **9 recuperaron** en la 117 ⇒ **56 a re-sondear** | `pasada117_p1_resultado.json`, LEÍDO | ARTEFACTO |
| De esos 65, sin NINGÚN fichero de concesión en 62 rutas | **61** | ídem | ARTEFACTO |
| 🥇 Estrato `wallet` | **20 slugs distintos** en **57 filas** (la 114 midió **17**) | `pasada119_medida_local.py` — **es la cota de `119-P5`** | CORPUS |
| Serie de patrones | máximo **215**, **200 distintos** ⇒ el siguiente es **`Patrón 216`** | ídem, `Patr.{0,4}n\s+(\d+)`, control **+** (`['215','143']`) y **−** (vacío) | CORPUS |
| Serie de obligaciones | máximo **143** ⇒ la siguiente sería la **144** | ídem | CORPUS |
| Serie de ruido | máximo ETIQUETADO **#58**, 44 lecturas, huecos `25–28` y `31` ⇒ **esta pasada es `#59`** | ídem, anclado en la etiqueta (obligación 143) | CORPUS |
| Campo de flota `travel` en `rotation.json` | **23** ⇒ **35 ids POR DEBAJO** del máximo local | `rotation.json`, LEÍDO, **nunca usado como fuente** | ARTEFACTO |
| Línea de prepend de los dos `trending.md` | **17** y **16** | `pasada119_medida_local.py` | CORPUS |

---

## Las cotas de esta pasada

🔴 **La 118 cerró 6-ACIERTO-0-REFUTADA y su propio marcador lo llamó «el peor número con el que puede
abrirse un marcador de esta KB», porque cuatro de las seis cotas se sellaron por debajo de lo que la
pasada podía medir. Esta pasada sella en contra de esa tendencia: tres de las seis cotas de abajo
(`P1`, `P2`, `P5`) predicen el resultado que me resulta INCÓMODO, y `P2` predice contra la propia
tesis que esta KB viene repitiendo.** Si salen 6 de 6 otra vez, la lección será la misma y hay que
escribirla igual.

### `119-P1` — nominación 1: los 17 adaptadores de `otaip` que existen y NO están probados, UNO A UNO

**Sello en DOS ETAPAS, y la segunda etapa es un commit propio:** la nominación manda *«séllese la
lista de los 10 cubiertos ANTES de abrir los tests, tomándola del scorecard»*. Esa lista **no puede
estar en este sobre** porque leerla exige el clon de un repositorio de terceros, y este sobre se
cierra antes de la primera lectura de red. ⇒ **se extraerá de `PRODUCTION_DOD_SCORECARD.md` y se
escribirá en `compose/pasada119_diez_sellados.json`, COMMITEADO EN SU PROPIO COMMIT, antes de abrir
un solo fichero de test.** El orden queda auditable en `git log`, no en mi palabra.

- **`119-P1` (cota principal):** de los **17** adaptadores que existen y que el scorecard NO nombra
  entre sus 10, **≥ 12 no tendrán NI UN test que los nombre**. ⇒ **REFUTADA si 12 o más de los 17
  sí tienen test propio.**
- **`119-P1a`:** de los **10** que el scorecard nombra, **≥ 8** aparecerán nombrados en los ensayos
  del camino del dinero. ⇒ **REFUTADA por debajo de 8.**
- **`119-P1b` (la incómoda):** la partición no será limpia: **existirá ≥ 1 adaptador que el scorecard
  NO nombra y que SÍ tiene test** — es decir, *«17 sin probar»* es una cifra de scorecard, no del
  árbol. ⇒ **REFUTADA si la partición es perfecta (los 10 con test, los 17 sin ninguno).**
- **NO PUNTUABLE declarado:** si `git clone --depth 1` de `TelivityAI/otaip` falla en este entorno (la
  118 lo logró; no se hereda como garantía), `119-P1` entero **no puntúa** y se dice por qué. **No se
  sustituye por la API ni por el README: medir el árbol exige el árbol.**

### `119-P2` — nominación 3: re-sondeo del censo de ausencias, y la mitad nueva (el HERMANO)

- **`119-P2` (cota principal, y predice CONTRA el optimismo de esta KB):** de los **56** slugs que la
  117 dejó sin concesión, **≤ 3 tendrán concesión legible hoy**. La 118 celebró `yealexchen/flyai`
  como prueba de que *«una ausencia de concesión es un ESTADO, no una propiedad»*; esta cota dice que
  el estado **casi nunca cambia** y que el caso de `flyai` fue un hermano, no una conversión.
  ⇒ **REFUTADA a partir de 4.**
- **`119-P2a` (la mitad nueva):** **≥ 1** de los 56 tendrá un **repositorio HERMANO bajo OTRO dueño**
  —mismo nombre de repo, dueño distinto— **que SÍ concede**. ⇒ **REFUTADA en 0.**
  **Operador declarado:** `search/repositories` con `<nombre-del-repo> in:name`, el nombre tomado del
  slug del censo, y **la concesión del hermano se LEE del fichero, nunca del campo `license`** (la
  118 documentó falla de ese campo en dirección RESTRICTIVA, `118-D4`, y la 89 en dirección
  PERMISIVA). **Control obligatorio antes de usar el recuento:** el propio slug del censo aparece en
  su propia búsqueda por nombre (positivo) y un nombre inventado no devuelve nada (negativo).
- **Declarado:** el censo tiene **61 de 65 sin ningún fichero en 62 rutas**. Si esta pasada vuelve a
  sondear 62 rutas × 56 slugs serán **3472 peticiones** y no caben. ⇒ **se sondea un juego REDUCIDO y
  SELLADO aquí de rutas por slug: `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `package.json`,
  `pyproject.toml` × ramas `main` y `master` = 10 por slug = 560.** 🔴 **Un negativo en 10 rutas NO
  es un negativo en 62: toda ausencia de esta pasada se publica como «ausente en 10 rutas», nunca
  como «sin concesión», y ése es exactamente el error que `118-D1`, `117-D1` y la nominación 4
  vienen señalando.**

### `119-P3` — nominación 4: la lista de familias, ABIERTA POR DISEÑO

`119-M2` ya midió que la lista cerrada falla en los dos cuerpos que la rompieron. Lo que se sella es
sobre cuerpos **NUEVOS**:

- **`119-P3`:** entre todos los cuerpos de concesión que esta pasada lea (los de `119-P2`, los de
  `119-P5` y los de las consultas obligadas), **≥ 1 será una concesión REAL que la lista cerrada de
  16 familias no sabrá nombrar** — tercera pasada seguida (`117-D4`, `118-D4`). ⇒ **REFUTADA si la
  lista nombra todas.**
- **`119-P3a`:** el lector nuevo devolverá **`FAMILIA DESCONOCIDA` + los primeros 200 B** y nunca
  `None`, de modo que *«no resuelve»* deje de parecerse a *«no concede»*; **se exige que el cambio sea
  verificable: el mismo cuerpo que antes daba `None` dará etiqueta + bytes.** **Control: el cuerpo
  VACÍO (0 B) debe seguir siendo distinguible de `FAMILIA DESCONOCIDA`** — si un fichero de 0 B y una
  licencia a medida caen en la misma clase, el lector nuevo repite el defecto que viene a arreglar.

### `119-P4` — nominación 5: la descubribilidad, segunda mitad

- **`119-P4`:** **NO existe** ningún repositorio abierto que mida **RESPUESTAS DE ASISTENTE o
  REFERRALS** de un hotel/OTA (en vez de adherencia a una lista de entidades `schema.org`).
  ⇒ **ACIERTO en 0; REFUTADA con 1 solo repositorio que lo haga y conceda licencia legible.**
  **Si acierta, el hueco ES el entregable y se escribe así, no como «tendencia».**

### `119-P5` — nominación 6: el estrato `wallet`, OCTAVA pasada nominado, PRIMERA medido

`Patrón 192` dice que las agujas que son **nombre de OBJETO** del vertical recuperan por encima del
50 % y las **palabras genéricas** recuperan cero. `wallet` es palabra genérica y dio **0 de 17**.

- **`119-P5`:** con **tokens de OBJETO** en vez de la palabra genérica —sellados aquí:
  `openid4vp`, `mdoc`, `mdl`, `sd-jwt`, `eudi`, `pid issuer`, `iso 18013-5`— `search/repositories`
  recuperará **≥ 10 de los 20** miembros del estrato. ⇒ **REFUTADA por debajo de 10.**
  **Esto es `Patrón 192` puesto a prueba fuera de la muestra que lo produjo**, y por eso la cota se
  sella en el 50 % que el patrón predice y no en un número cómodo.
- **`119-P5a`:** **≥ 1** de los 20 no será recuperable por **ningún** token de objeto ⇒ el estrato
  tiene un residuo que la API no ve. ⇒ **REFUTADA si los 20 se recuperan.**

### `119-P6` — nominación 2: `ASM` como partida de COMPRA, no de código

`Patrón 213` (118) estableció que el hueco de `ASM` es de **acceso a la norma**, no de programación.

- **`119-P6`:** **no existe publicación abierta y autoritativa** (IATA, un Estado o una aerolínea) del
  subconjunto `ASM` de SSIM que permita escribir `asm.hcl` sin comprar el manual.
  ⇒ **REFUTADA con una sola publicación oficial del formato de mensaje.**
- **`119-P6a`:** el precio de lista del manual SSIM de IATA será **localizable** y **≥ USD 500**.
  ⇒ **REFUTADA si no se localiza precio, o si es menor.** 🔴 **Si no se localiza, se publica como
  «no localizado», no como «caro»: el adjetivo sin cifra es justo lo que esta cota existe para
  impedir.**

---

## Lo que esta pasada declara y NO promete

- **Nominación 2 de la 117 (canal `package.json` sobre los 1979 slugs, agrupado por lenguaje):
  NO se intentará.** Tercera pasada declarándolo. **Sigue viva y sigue siendo grande.**
- **Nominación 7 (ceguera de la API sobre los 236 de `99-M3`): VIGESIMOCUARTA pasada sin medir.**
  Declarado, no prometido.
- 🔴 **`*.europa.eu` (decimosexta pasada), `camara.leg.br`, `senado.leg.br` y `www.phocuswright.com`:
  mientras sigan bloqueados, «no hay regulación hallada» en EMEA y LATAM significa «no la he podido
  leer».** Se re-comprobará **una vez** y se publicará el código HTTP, no una impresión.
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA SÉPTIMA pasada sin concesión.**
  Decenas de miles de filas bajo ninguna concesión. **Bloqueo nombrado, decisión del dueño.**
- **`curl -sI` es 403 en este entorno (17.ª pasada consecutiva):** se usa
  `curl -s -o /dev/null -w '%{http_code}'`. **La obligación del prompt de verificar toda URL se
  cumple con ese operador, y se dice que el operador es otro.**

## Las ocho consultas obligadas

Se correrán las cuatro globales y las cuatro regionales del prompt, con el **año calculado**
(`date +%Y` = **2026**), nunca escrito a mano. 🔴 **`Patrón 214` (118) ya midió qué son: la consulta
regional mide COBERTURA DE PRENSA, no producción de software, y dieciocho pasadas leyeron sus ceros
como una propiedad de las regiones.** ⇒ **un cero regional se publicará como «cero resultados de
prensa para esta consulta», con la consulta literal al lado, y jamás como «la región no produce».**
