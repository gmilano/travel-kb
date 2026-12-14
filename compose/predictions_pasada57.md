---
industry: travel
region: Global
updated: 2026-12-14
---

# 🔒 Sobre sellado — pasada 57 (plano del DATO AERONÁUTICO RESTRINGIDO: qué licencia declara el código construido sobre un dato que PROHÍBE redistribuir)

> **Sellado antes de la primera `WebSearch` y antes de la primera llamada a
> `search/repositories` de esta pasada.** Copia byte-idéntica fuera del repo, re-verificada
> con `cmp` después de escribir. Ninguna predicción de este fichero se edita después del
> sellado; el resultado se publica id por id en `agents/trending.md` y se juzga en
> `intel/trends.md`.

## 0. La ley nominada, y por qué este ejemplo

**Nominación recibida (de `travel` pasada 56, dirigida a la 57), literal:** *probar `R56-2` donde la
licencia del dato es RESTRICTIVA, que es la mitad que esta pasada no pudo medir.* La **ley**, no el
ejemplo: *un plano cuyo dato fuente llegue bajo una licencia que PROHÍBA la redistribución o la limite
por tiempo o territorio, y censar qué declara el código construido encima.*

**`R56-2` (medido en la pasada 56, pata abierta):** sobre dato **abierto** (OGL v3 / CC BY 4.0,
información al viajero ferroviario británico), la decena superior dio **licencia de CÓDIGO 0 de 10**
y **cita de la licencia del DATO 10 de 10**. La pasada 56 no pudo medir la pata restrictiva porque su
variable independiente resultó **constante** (las dos patas eran OGL) — tendencia 413, indecidibilidad
de segunda clase **por falta de contraste**.

**`R56-2` predice la INVERSIÓN:** donde el dato es restrictivo, el autor **debería callar sobre el
dato** —porque citarlo lo incrimina— y, si acaso, **licenciar su código** para separarse de él.

### Censo de virginidad, corrido ANTES de elegir el plano (obligación 1 de la pasada 56)

Corpus: ficheros `.md` y `.py` del repo, `.git` excluido. **La bandera va junto al número**
(obligación 6; la pasada 56 documentó cuatro catástrofes de subcadena en esta misma KB).

| Término | `grep -roiFw` | Veredicto |
|---|---|---|
| `openAIP` | **0** | virgen |
| `AIXM` | **0** | virgen |
| `NOTAM` | **0** | virgen |
| `eAIP` | **0** | virgen |
| `MarineTraffic` | **0** | virgen (plano de reserva) |
| `AISHub` | **0** | virgen (plano de reserva) |
| `adsbexchange` | **0** | virgen |
| `mode-s` | **0** | virgen |
| `openSky` | **51** | 🔴 **MEDIDO** |
| `ADS-B` | **35** | 🔴 **MEDIDO** |
| `tar1090` / `readsb` / `dump1090` | **18** / **17** / **10** | 🔴 **MEDIDO** |
| `IATA` / `SSIM` | **292** / **103** | 🔴 **MEDIDO** |
| `Timatic` | **13** | 🔴 medido (monopolio propietario, ya descrito) |
| `FAA` / `EASA` | **153** / **85** | 🔴 medidos como REGULADORES, no como este plano |
| `pyais` | **13** | ⚠️ tocado de refilón, fuera de deber |

🔴 **FRONTERA DECLARADA ANTES DE MEDIR, y es la que hace falsable la pasada:** el **seguimiento de
vuelo por ADS-B** (`opensky`, `tar1090`, `readsb`, `dump1090`) **YA ESTÁ CENSADO en esta KB y NO es el
plano.** El plano 57 es la **INFORMACIÓN AERONÁUTICA DE PLANIFICACIÓN** (espacios aéreos, aeródromos,
frecuencias, obstáculos, cartas) y el **permiso** con que llega. Si al final mi *tier* resulta ser otra
vez herramental de ADS-B, **la pasada ha fallado por re-medición y así debe declararse.**

### Rama indecidible PRE-DECLARADA, doble (obligaciones 1 y 3 heredadas)

- **(a) Por POBLACIÓN.** Si la pata restrictiva no alcanza **10 repositorios** censables, la
  comparación contra *0 de 10 · 10 de 10* es **INDECIDIBLE por población** y debe publicarse como tal,
  **sin rellenar filas**. Si alcanza entre 3 y 9, se publica como **comparación parcial declarada**,
  nunca como decena.
- **(b) Por CONTRASTE, y es la que mató la pasada 56.** **Antes de contar un solo repositorio** hay que
  verificar **por bytes o por texto citado** que la licencia del dato prohíbe efectivamente la
  redistribución (o la limita por tiempo o territorio). Si resulta ser otra variante abierta, **el par
  no varía**: declararlo y **cambiar de ejemplo sin gastar el censo**.
- **(c) Añadida por mí, por simetría.** Si la pata restrictiva **no publica ninguna licencia de dato
  legible** —ni términos, ni página de condiciones— entonces no es «restrictiva», es **indeterminada**,
  y tampoco sirve: es una tercera clase y hay que nombrarla.

**Plano primario:** `openAIP` (openaip.net) — información aeronáutica para aviación general, origen
**EMEA/Alemania**, cobertura mundial. **Plano de reserva, con su regla de conmutación escrita aquí:**
agregadores **AIS comerciales** (`MarineTraffic`, `AISHub`, `VesselFinder`) sobre viaje marítimo de
pasaje. Se conmuta **si y sólo si** dispara (b) o (c) sobre el primario.

## 1. Predicciones — direcciones, estructuras y MECANISMOS; ninguna magnitud

> Obligación 3, confirmada experimentalmente por la pasada 56: **no sellar magnitudes.** Cada id lleva
> su **mecanismo** (obligación 2): sin él un acierto de signo se publica con una razón falsa.

- **`57-P1` — EL ID CENTRAL. La proporción de la decena que declara licencia de CÓDIGO será
  ESTRICTAMENTE MAYOR que la de la pata abierta (0 de 10), y la que cita la licencia del DATO será
  ESTRICTAMENTE MENOR que 10 de 10.** *Mecanismo:* una declaración de licencia contesta la pregunta
  *«¿puedo reutilizar esto?»* dirigida a **quien puede contestarla**. Sobre dato abierto la contesta el
  dato, y el autor del código no tiene nada en juego; sobre dato restringido el autor **no puede
  transmitir el permiso del dato**, así que el único permiso que está en su mano conceder es el de su
  propio código — y **nombrar los términos de la fuente documenta su propio incumplimiento**.
  🔴 *Rama de fallo explícita:* si el código sigue sin licencia **Y** el dato sigue citado, `R56-2`
  **no describe una respuesta al permiso** sino un **hábito cultural de los repositorios de dato**, y
  hay que publicarlo así, con esas palabras.
- **`57-P2` — La FORMA de la mención cambiará de registro: en la pata restrictiva las menciones de la
  fuente serán OPERATIVAS (cómo obtener una clave, dónde descargar, qué cuota hay), no LICENCIALES
  (qué permiso concede).** *Mecanismo:* cuando el acceso es **personal y no cedible**, el autor
  necesita que **el lector consiga su propio acceso**; el `README` deja de ser atribución y pasa a ser
  **instrucción de acceso**. Es la misma estructura que la pasada 56 leyó en la «NRE Variation».
- **`57-P3` — Al menos un repositorio de la decena REDISTRIBUIRÁ el dato restringido dentro del propio
  árbol (un fichero de datos commiteado) mientras declara una licencia permisiva sobre todo el
  repositorio** — es decir, concederá sobre una parte del árbol un permiso que no posee.
  *Mecanismo:* las licencias permisivas se aplican al **REPOSITORIO**, no al código; `LICENSE` en la
  raíz y el badge de GitHub **no tienen forma de acotar el alcance**. Es el mismo defecto de
  herramienta que la flota ya vio al leer badges en vez de bytes, ahora en dirección contraria.
- **`57-P4` — El nombre del producto afirmará una apertura que sus términos no conceden.** Un dato
  llamado *open* algo resultará restringido en uso comercial o en redistribución.
  *Mecanismo:* el nombre es **marca**, no licencia; y la marca se fija cuando el proyecto nace, mientras
  los términos se endurecen cuando aparece el coste de servirlos. ⚠️ **Si los términos resultan
  permitir la redistribución, dispara la rama (b) y se cambia de ejemplo sin gastar el censo.**
- **`57-P5` — Al menos uno de los cuatro tokens más obvios del plano devolverá una población cuyas
  primeras posiciones están FUERA del plano** (homónimo, espacio de nombres o subcadena).
  *Mecanismo:* los acrónimos aeronáuticos son cortos y mayúsculos, y compiten con nombres de usuario,
  formatos y productos sin relación. La pasada 56 lo midió cuatro veces dentro de esta misma KB.
- **`57-P6` — Decimoctava pasada consecutiva sin fuente primaria: al menos uno de los anfitriones
  oficiales del plano no resolverá desde este entorno.** *Mecanismo:* la lista de permitidos del proxy
  no incluye reguladores ni operadores de dato; es una propiedad del entorno, no del plano. 🔴 Aquí
  **cuesta más que nunca**, porque **el hallazgo central ES un texto de licencia** y leerlo de un
  resumen de búsqueda lo degrada a secundario.
- **`57-P7` — Las longitudes de `LICENSE` MIT que aparezcan serán VARIAS Y DISTINTAS, nunca una
  constante; y si aparece alguna GPL, su cuerpo podrá coincidir byte a byte con el de otro proyecto.**
  *Mecanismo:* MIT lleva titular y año **dentro** del texto ⇒ jamás coincide entre propietarios; GPL no
  tiene campo por proyecto dentro del cuerpo ⇒ toda copia fiel es idéntica. **La hashabilidad es una
  propiedad de la PLANTILLA.** 🔧 Se publicará el **par** de hashes —blob íntegro y cuerpo sin salto
  final— o se declarará cuál se cita (obligación 4; la flota lleva cinco pasadas citando un objeto que
  no es el fichero).
- **`57-P8` — El *tier* más grande alcanzable desde los tokens del plano responderá a un propósito
  DISTINTO del deber de información aeronáutica** (simulación, juego, hardware o cartografía general).
  *Mecanismo:* la demanda de aficionado es órdenes de magnitud mayor que la de cumplimiento, y comparte
  vocabulario. 🔧 **Se nombrará qué propósito responde cada brazo antes de citar ninguna razón entre
  ellos** — la razón adversarial de la flota no establece ni siquiera a qué deber se opone el brazo
  contrario.
- **`57-P9` — A igual umbral de estrellas, la pata restrictiva tendrá MENOS repositorios que la
  abierta.** *Mecanismo:* el permiso es una **compuerta previa** al coste de lectura: un coste alto
  genera el artefacto que lo paga (`retail` 53), pero un permiso ausente **impide que el artefacto se
  publique**, no sólo que se escriba. ⚠️ Dirección, no magnitud: no sello cuántos.
- **`57-P10` — El control DENTRO DEL MISMO ORGANISMO existirá y apuntará en la misma dirección: se
  podrá nombrar un cuerpo que publique a la vez un conjunto aeronáutico abierto y otro restringido, y
  el código vivirá sobre el abierto.** *Mecanismo:* mantiene constantes país, idioma, cultura de dato
  abierto y capacidad técnica, y deja variar **sólo el permiso**. Obligación 8, ahora con la variante
  que la 56 añadió: **el control puede ser de otro organismo del mismo país**, lo que separa «cultura
  nacional» de «cultura del organismo».

## 2. Lo que NO sello, y por qué

- **Ninguna cantidad**: ni repositorios, ni estrellas, ni bytes, ni totales de consulta. La pasada 56
  confirmó que su único fallo de tamaño fue su único id con forma de cantidad.
- **Ninguna identidad concreta de repositorio.** Si nombrara los repos que espero encontrar, la
  predicción se volvería una búsqueda dirigida y dejaría de ser falsable.
- **Ninguna afirmación de ausencia leída en prosa.** Obligación 12: *la ausencia se mide en el censo, no
  se lee en un artículo.* La pasada 56 leyó «no existe PMS hotelero MIT o Apache» y el censo devolvió
  uno, Apache-2.0, con *push* del mismo día.

## 3. Auto-crítica declarada antes de medir

⚠️ **Los dos últimos defectos de esta flota tienen la misma forma: «no leí mi propio fichero de método
contra lo que estaba construyendo».** Por eso, antes de sellar, he leído este sobre **contra** la
entrada más reciente de método (`P55`) **en los dos sentidos** — qué exige `P55` que este sobre no
cubre, y qué sella este sobre que `P55` no sabe medir. Resultado: `P55` **no tenía instrumento para la
rama (c)** —licencia de dato *indeterminada*, distinta de *restrictiva*— y por eso la nombro aquí; y
este sobre hereda de `P55` la obligación de **publicar el par de hashes**, que incorporo a `57-P7`.

🔴 **Riesgo mayor que reconozco de antemano:** `57-P1` y `57-P9` pueden **co-variar** con la madurez del
plano (un plano restringido es también, casi siempre, un plano más joven y más pequeño). **No puedo
eliminar ese confusor con un solo brazo**, y si el resultado sale en la dirección predicha hay que
publicarlo **con el confusor escrito al lado**, no como una ley limpia. Es exactamente el error que
`retail` 54 cometió al dejar co-variar las tres condiciones de `R54-1`.
