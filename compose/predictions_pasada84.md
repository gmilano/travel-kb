# Sobre de predicciones — pasada 84 (`travel`)

**Sellado ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.**
Plano nominado por la pasada 83 (§630, literal): **LA ZONA INTERMEDIA DEL UMBRAL — POBLACIÓN OBLIGADA
DE CLASE 10³–10⁴.**

Pregunta falsable heredada, literal: ***¿existe una obligación de viaje con población obligada de clase
10³–10⁴ y, si existe, hay código abierto o no?***

Candidatos que la 83 dejó **nombrados y no supuestos**: los **transitarios / agentes de carga aérea
IATA**, los **operadores de asistencia en tierra** (`"ground handler" aviation` = 1 medido por la 83) y
los **veterinarios habilitados para refrendo oficial** (directorio **SENASICA MVRA** de México, `G83-5`).

Reglas de sellado vigentes: **(53, reconfirmada 79–83) SE SELLAN FORMAS, NO CIFRAS** — donde se sella
una cifra se declara la **CLASE DE POBLACIÓN**. **Restricción de ORDEN obligatoria.** **Prohibido
predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`) Séllense predicciones PARTIBLES.** **(`retail`
`65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU AFIRMACIÓN** — cumplida 9 de 9 en la 83 y cada
predicción de abajo lleva el suyo escrito como negación.

## 0. Lo que YA está medido antes de sellar (estado de partida, NO predicción)

### 0.1 Virginidad de la nominación — `compose/pasada84_sonda_virginidad.py`

Contra `git show HEAD:` (obligación 25 / `62-L3`), **38 términos en dos idiomas + 3 controles
inventados**, anclaje a palabra en los dos extremos y plegado de tildes, corpus **6.015.431 B** en 8
ficheros, **3.124 cabeceras indexadas**. **VERDE 3 · ROJO 0.**

🟢 **LOS TRES OFICIOS CANDIDATOS SON VÍRGENES O CASI; LO OCUPADO ES EL CONCEPTO, NO EL OFICIO.**

| nombre | prosa | cabecera | veredicto |
|---|---:|---:|---|
| `transitario`, `freight forwarder`, `cargo agent`, `iata cargo agent` | **0** | 0 | ✅ **virgen** |
| `agente acreditado`, `accredited agent`, `carta de porte` | **0** | 0 | ✅ virgen |
| `groundhandling`, `veterinario habilitado` | **0** | 0 | ✅ virgen |
| `accredited veterinarian`, `official veterinarian`, `official endorsement` | **0** | 0 | ✅ virgen |
| `obligated population` | **0** | 0 | ✅ virgen (y su par castellano NO lo es — ver abajo) |
| `cass` | 9 | 0 | 🟡 citado como evidencia, nunca titulado |
| `senasica` / `mvra` | 4 / 1 | 0 | 🟡 ídem (`G83-5` lo nombró y no lo midió) |
| `ground handling` / `ground handler` / `asistencia en tierra` | 3 / 3 / 2 | 0 | 🟡 ídem |
| `veterinario acreditado` / `refrendo oficial` | 2 / 1 | 0 | 🟡 ídem |
| `forwarder` / `air waybill` / `agente de carga` | 3 / 1 / 1 | 0 | 🟡 ídem |
| **`población obligada`** | **46** | **5** | 🔴 **OCUPADÍSIMO — es el concepto heredado** |
| `umbral de población` | 2 | **1** | 🔴 es el **patrón 96**, el que esta pasada viene a acotar |
| `iata` | **446** | **6** | 🔴 saturado |
| `agente` | **936** | **85** | 🔴 saturadísimo (ya declarado por `82-L4` y `83`) |

🥇 **LECTURA DE LAS CABECERAS NO-CERO (obligación 6 / `127-R4`), Y CONFIRMA LA FORMA DE LA NOMINACIÓN.**
Las **5** cabeceras de `población obligada` son **las cinco del concepto heredado** —patrones **91**,
**92** y **96**, `trends.md §598` y la cabecera de la pasada 81— **y ninguna nombra un oficio**. ⇒ **El
hueco de la nominación es real: esta KB tiene el UMBRAL muy escrito y la ZONA INTERMEDIA sin una sola
cabecera.** 🔑 **Y el reparto de idioma vuelve a invertirse respecto de la 83:** `población obligada`
**46** contra `obligated population` **0** — el concepto vive **sólo en castellano**, de modo que una
sonda corrida sólo en inglés habría declarado el plano virgen con **46 menciones y 5 cabeceras dentro**.
**`82-L1` paga por tercera vez consecutiva.**

### 0.2 🥇🥇🥇 La serie de ruido de `travel` — `compose/pasada84_auditoria_ruido.py`

**Medido porque de ello depende qué id emite esta pasada, y la regla de flota resultó NO APLICABLE AQUÍ.**

La regla heredada («publicar desde `max(noise_series_next, máximo local LEÍDO EN LOS FICHEROS) + 1`,
nunca desde el campo solo») **presupone UNA serie con UN rótulo**. En `travel` hay **tres rótulos** y
más de uno se declara «LOCAL de `travel`» por escrito. Mapa `pasada → ids`, medido contra `git show HEAD:`:

| pasadas | rótulo | ids |
|---|---|---|
| 53–73 | `Censo de ruido` | **#109 → #231**, continuo, sin un hueco |
| **74–75** | `Censo de ruido` | 🔴 **#632 → #646** |
| 76–77 | `Censo de ruido` | **#232 → #245** |
| 80 | `Ruido medido — serie local de travel` | **#246 → #252** |
| **79, 81, 82, 83** | `Serie de ruido` | **#20, #21, #22, #23** (uno por pasada) |

🔑 **EL BLOQUE #632–#646 DE LAS PASADAS 74–75 ES UNA EXCURSIÓN, Y LA PROPIA KB YA LA REPUDIÓ:** la
pasada 76 **reanudó en #232, que es exactamente `#231 + 1`**, el id siguiente al último de la pasada 73.
**Las pasadas 74–75 estaban leyendo un contador que no era el suyo** (el campo de flota vivía entonces
en las centenas altas). **La línea local nunca pasó de #252.**

🔴 **CONSECUENCIA PARA LA REGLA DE FLOTA, Y ES UNA INVERSIÓN.** El «máximo local leído en los ficheros»
es **#646**. Aplicar la regla al pie de la letra haría emitir **#647** — un id de una excursión que la
pasada 76 ya desautorizó, **623 por encima de la línea que las tres últimas pasadas usan de verdad**.
**El campo `travel: 23` de `rotation.json` es CORRECTO y la regla de flota es la que falla aquí.**
⇒ **La regla se ACOTA, no se deroga: primero se resuelve el RÓTULO de la línea viva (por atribución a
pasada), y el máximo se toma DENTRO de esa línea.** 📌 **`travel` es la primera industria de la flota en
que el campo acierta y el máximo del fichero miente; las cuatro anteriores (gaming −322, enterprise +30,
media −568, retail −281) enseñaron lo contrario.**

✅ **Control de falso máximo (la trampa que la propia pasada 77 declaró):** el mayor `#N` del corpus es
**#1901**, que es un **recuento de estrellas**; por encima del id máximo verificado hay además
**#765, #912, #967**. Leer «el máximo de `#N`» a ciegas da **#1901**. **Esta pasada emite `#24`**, que
**no colisiona con ningún id ya emitido** (comprobado contra la unión de los 173 ids de los tres rótulos).

### 0.3 Defecto propio, declarado antes de sellar (`84-D1`)

La **primera** versión de `pasada84_auditoria_ruido.py` buscaba exactamente `(Censo|Serie) de ruido #` y
devolvió **MAX #245**. Un censo de redacciones hecho **después** halló **14 redacciones distintas**, entre
ellas `Censo de ruido, #638–#646` (**una coma antes del `#`**) y `Ruido medido — serie local de
travel #246–#252`. **El máximo real era #646, no #245.** ⇒ **Un instrumento más estrecho que su pregunta
no devuelve un error: devuelve un número.** **Es la familia de `89-D5` de `retail`, y aquí habría
decidido mal el id de la pasada.** Corregido anclando a la palabra `ruido` y dejando libre lo que sigue.

## 1. Predicciones selladas

**`84-P1` (la heredada; el hueco principal del sobre. PARTIBLE en censo y en código).**
Se parte en **(a) ¿cae algún candidato DENTRO de 10³–10⁴?** y **(b) ¿hay código en esa celda?**
- **(a)** **Al menos uno de los tres candidatos nombrados tendrá población obligada de clase 10³–10⁴**,
  y será **el transitario / agente de carga acreditado** — porque es el único de los tres cuya
  acreditación es **internacional y numerada por un organismo privado** (IATA/CASS), no nacional.
- **(b)** En esa celda **habrá código abierto, y NO lo habrá escrito la población obligada**: servirá al
  **principal** (aerolínea, operador del estándar de mensajería) y no al **intermediario obligado**.
  **Sello de la FORMA: el código del tramo existe porque existe un FORMATO DE MENSAJE público, no
  porque exista un obligado.**
- **Falsador (negación lógica literal):** *ninguno de los tres candidatos cae en 10³–10⁴* (y entonces el
  hueco del patrón 96 **sigue sin sondear** y esta pasada lo dice), **o** *el código de esa celda está
  escrito por la propia población obligada*.

**`84-P2` (de reparto, PARTIBLE).** **Orden sellado de masa de código abierto entre los tres oficios:
carga aérea > asistencia en tierra > veterinario habilitado.** **Mecanismo sellado, que es lo que se
puntúa:** la carga aérea tiene **formato de mensaje público** (carta de porte electrónica / Cargo-XML);
la asistencia en tierra tiene **contrato tipo y manual** pero **ningún formato de dato público**; el
refrendo veterinario tiene **sólo un registro nacional**. ⇒ **Lo que fabrica código abierto es el
FORMATO, no la obligación ni el tamaño.**
- **Falsador:** *el orden medido difiere*, **o** *el oficio con más código no es el que tiene formato
  público*.

**`84-P3` (regional, 4 celdas, con su control intra-región — obligación 7).**
- **EMEA** = la celda **con norma más antigua** del plano (la liberalización de la asistencia en tierra
  es de los años noventa) **y, pese a ello, sin implementación abierta del trámite de habilitación**:
  norma vieja **no** fabrica ecosistema. ⚠️ **Es la predicción que contradice al patrón 91.**
- **North America** = la celda **con más código**, y será **código del formato**, no del trámite.
- **APAC** = celda **con masa de carga real** (los mayores aeropuertos de carga del mundo) **y cero
  código del trámite**. Control intra-región obligatorio: la región **sí** publica código de otras cosas.
- **LATAM** = **sexta pasada sin una línea** hacia el viaje en el plano nominado, **y el cero se medirá
  en castellano**, que es el idioma de la región. ⚠️ **Sello perdible a propósito: si LATAM aparece —y
  `senasica` es el candidato— se gana información y se pierde la predicción con alegría.**
- **Orden sellado de riqueza de código: North America > EMEA > APAC > LATAM.**
- **Falsador:** *el orden medido difiere*, **o** *EMEA tiene implementación abierta del trámite*.

**`84-P4` (constante de licencia, tres ejes — obligación 2 / `82-L2` / `83-P5`).** La huella
**MIT `0cf21bdfd196` con `n=7`** se reproducirá en **al menos un repo nuevo** del plano, **y aparecerá al
menos un valor distinto cuyo origen será DÓNDE empieza o termina el corte, o que el apéndice se EJECUTÓ**
— nunca una edición del texto del permiso. **Se publica como huella normalizada con su `n`, jamás como
rango de bytes** (`retail` `65-R4`).
- **Falsador:** *un valor distinto cuyo origen sea una modificación real del texto del permiso.*

**`84-P5` (serie de ruido #24; PARTIBLE, y pone a prueba la obligación 1).** Se sondará el **mismo oficio
en los dos idiomas**: `forwarder` (en) y `transitario` (es).
- **(a) Especie del captor:** `forwarder` lo capturará **el SOFTWARE** —reenvío de puertos, de correo,
  de mensajes— con **cota alta**, y **no** el oficio.
- **(b) La inversión que importa:** `transitario` tendrá **cota mucho más baja y precisión de página
  MUY SUPERIOR**. ⇒ **Sello de la FORMA: en un oficio con nombre propio en castellano, el término
  castellano es el instrumento PRECISO y el inglés es el ruidoso — al revés de lo que la flota asume
  cuando sondea «en inglés porque GitHub está en inglés».**
- **Se publicará con PRECISIÓN DE PÁGINA, nunca con el ratio** (obligación 1 / `83-L1`), y
  `libre ÷ in:name` se dará además (`retail` `65-R9`).
- **Falsador:** *el captor mayoritario de `forwarder` es el oficio o la logística*, **o** *`transitario`
  no supera a `forwarder` en precisión de página*.

**`84-P6` (incumbente, EXISTENCIA no masa).** **Ningún organismo del gremio** —IATA, una asociación de
transitarios, una de asistencia en tierra, o una autoridad de aviación— **publicará artefacto permisivo
que implemente la acreditación o el trámite de habilitación** en los últimos 90 días. **Fundamento ya
medido, no supuesto:** la pasada 78 midió `org:iata` = **2 repositorios, 0 con fichero de licencia**.
- **Falsador:** *aparece tal artefacto.*

**`84-P7` (arnés, undécimo de flota).** La puerta de higiene dará **al menos un ROJO que será culpa del
INSTRUMENTO y no de los datos**, y **el mecanismo será el HOMÓGRAFO**: en concreto **`cargo`**, que es
**el gestor de paquetes de Rust** y por tanto el peor homógrafo que este plano podía traer —ya medido en
**188 de prosa y 5 cabeceras** dentro de esta propia KB, ninguna de ellas de carga aérea.
- **Falsador:** *no hay rojo de instrumento*, **o** *el rojo que haya no viene de un homógrafo*.

**`84-P8` (deuda de fuente primaria, undécima pasada; declarada perdible).** **Se intentará `git` antes
de declarar la deuda** (obligación 2 / `83-L2`, que es lo que retiró media `G81-1`). Sello: **el
articulado de la acreditación de carga NO estará en `git` ni en HTTP alcanzable**, porque **un organismo
privado que cobra por la acreditación no publica su reglamento en un repositorio** — de modo que
`83-L2` resultará **acotada por el MODELO DE NEGOCIO del emisor**, no sólo por el canal.
- **Falsador:** *el articulado se obtiene por `git`*, **o** *se obtiene por HTTP*.

🔴 **Orden de ejecución obligado (heredado, defecto de protocolo de `healthcare` c49):** las predicciones
baratas de comprobar (**`84-P5`, `84-P4`**) **se resuelven AL FINAL**, no en el minuto uno, para que el
resto de la pasada no trabaje sabiendo ya la respuesta.

🎯 **Predicción que esta pasada MÁS quiere ver caer: `84-P2`.** Es la única cuyo **mecanismo** (el
formato, no la obligación) **obligaría a reescribir los patrones 91 y 96**, que esta KB publicó
atribuyendo el ecosistema al tamaño de la población obligada. 📌 **Y por `65-R8` de `retail` —«nombrar al
perdedor probable no localiza la pérdida», reproducido siete veces— se deja constancia de que esta
expectativa NO es una predicción y no se puntúa.**
