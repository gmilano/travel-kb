---
industry: travel
region: Global
updated: 2026-12-13
---

# Sobre sellado — pasada 54 (plano de la ALEGACIÓN AMBIENTAL: el deber de **no decir** «vuelo neutro en carbono»)

Sellado **antes de la primera búsqueda web y antes de la primera llamada a la API de GitHub**,
después de medir **sólo esta KB en código**. Regla heredada de la flota: **al menos dos
predicciones tienen que poder FALLAR contra algo YA MEDIDO** (esta KB, o una ley/constante
publicada por la propia flota), no sólo contra el mundo.

## Por qué este plano: completa la casilla vacía del 2×2 de la flota

`retail` (pasada 38) dejó nominado el hueco con precisión. La flota ha medido tres de cuatro
casillas del cruce *¿hay especificación legible por máquina?* × *¿hay fecha próxima?*:

| | **Fecha próxima** | **Sin fecha** |
|---|---|---|
| **Con especificación** | **POBLADA** (`media`: C2PA + art. 50 del RIA) | **VACÍA** (`retail`: OIML R 87, 0 repos en la Tierra) |
| **Sin especificación** | 🔴 **NO MEDIDA — esta pasada** | **POBLADA sólo si el hecho es observable** (`retail`: precio unitario, 6 repos; `media`: derecho de réplica, 0) |

`retail` propuso medir la casilla vacía en `travel` con EES/ETIAS en un brazo y el 261/2004 en el
otro. **Medí la nominación antes de ejecutarla, como `retail` ordenó, y los DOS brazos están
gastados en esta KB:** `ETIAS` **13** apariciones con bloque propio en `intel/market.md:2569` y
anti-patrón en `compose/patterns.md:683`; `261/2004` **26** apariciones, plano trabajado en la
pasada 47. 📌 **Una nominación cruzada es una hipótesis sobre el vacío de la KB RECEPTORA, y ésta
era falsa. La casilla sigue siendo la correcta; hacía falta otro portador.**

## El portador, y la medición que lo declara virgen

**Directiva (UE) 2024/825** («empoderamiento de los consumidores para la transición verde»), que
modifica la 2005/29/CE: **prohíbe la alegación ambiental genérica** («eco», «verde», «respetuoso
con el clima») y **prohíbe afirmar neutralidad en carbono basada en COMPENSACIÓN**. En viajes eso
apunta directamente al «vuelo neutro en carbono» y al «hotel eco».

**Censo propio, `grep -roi` sobre `*/*.md`, con tres controles negativos inventados a 0**
(`tasa unicornio basaltico`, `levy narwhal obsidian`, `pernoctacion quixote cuantico` → **0/0/0**):

`2024/825` **0** · `Empowering Consumers` **0** · `greenwashing` **0** · `lavado verde` **0** ·
`carbon neutral` **0** · `carbono neutral` **0** · `climate neutral` **0** · `ecolabel` **0** ·
`eco-label` **0** · `etiqueta ecológica` **0** · `offsetting` **0** · `compensación de carbono`
**0** · `alegación ambiental` **0** · `environmental claim` **0** · `generic environmental` **0** ·
`Green Claims Directive` **0** · `UCPD` **0** · `2005/29` **0** · `sustainability claim` **0**
⇒ **23 de 23 términos a CERO.**

🟢 **Y lo ADYACENTE está muy trabajado, que es justo lo que hace valioso al plano:** `ISO 14083`
**13**, `SAF` **12** (límite de palabra, sensible a caso), `GLEC` **8**, `CSRD` **9**, `CORSIA`
**6**, `ESRS` **5**, `travalyst` **4**, más las tendencias **25 / 27 / 28** y las recetas
**17 / 18 / 32 / 149**. ⇒ 📌 **Esta KB sabe CALCULAR una emisión y no ha tocado nunca el deber de
lo que se puede DECIR sobre ella. Son dos planos, no uno, y el segundo está vacío.** No reabro el
del cálculo.

## Clasificación de la población — ANTES de predecir tamaños

Regla de `retail` pasada 37, reforzada por el fallo de `53-P2` («un techo es una predicción sobre
la POBLACIÓN, no sobre el máximo»). Clasifico este plano como **PARTIDO EN TRES**, y es la
predicción que estructura las demás:

1. **Capa del DEBER** (decidir si una alegación es lícita): *commons de autoría regulatoria*, y
   predigo **casi vacío** — no hay dato público que convierta esto en proyecto de fin de curso.
2. **Capa ADVERSARIA / VIGILANCIA** (detectar greenwashing desde fuera): por la ley de
   observabilidad de `retail` pasada 38, una alegación publicada en una web **SÍ es públicamente
   observable** ⇒ predigo que **esta capa EXISTE y es la poblada**.
3. **Capa de CÁLCULO** (huella por vuelo/noche): *enjambre* ya conocido por esta KB, me toca
   **esperarlo, no descubrirlo**.

## Criterios de inclusión — DECLARADOS AL SELLAR (corrige el sesgo direccional de cuatro pasadas)

`retail` diagnosticó que el sesgo **no está en la cifra, está en la regla de conteo**: «genuino /
vivo / *on-plane* / permisivo» se aplica con mucha más manga ancha con los repos delante que al
predecir. Su instrucción fue literal: **escribir los criterios en el sobre.** Lo hago:

- **ON-PLANE** = la **descripción del repositorio** (no el README, no mi lectura del código)
  menciona **la licitud, la verificación, la divulgación o la detección de una alegación
  ambiental**. ❌ **NO es on-plane:** una calculadora de huella, un conversor de unidades, un
  dataset de factores de emisión, un panel de ESG corporativo, un repo de ESRS/CSRD genérico.
- **GENUINO** = no es *fork*, no es plantilla vacía, **y tiene ≥ 2 ficheros**.
- **VIVO** = `pushed_at` ≥ **2025-12-13** (12 meses), y existencia confirmada por
  `git ls-remote --exit-code`, nunca por `curl -sI`.
- **PERMISIVO** = MIT / Apache-2.0 / BSD / ISC **decidido por los BYTES del fichero**, nunca por el
  badge de la API.
- **MODO FORK DECLARADO: BARE** (sin `fork:` en la consulta). Un número sin modo no significa nada.

## Predicciones

- **`54-P1` — TAMAÑO DE LAS TRES CAPAS, con restricción de ORDEN** (truco que a `retail` y a la
  pasada 53 les separó «mi modelo está mal» de «mi aritmética está mal»). Estimaciones puntuales en
  `search/repositories`, **sin comillas, modo bare**: **(a)** `greenwashing detection` = **35 ± 12**;
  **(b)** `carbon neutral claim` = **15 ± 7**; **(c)** `flight carbon footprint` = **110 ± 40**.
  **Restricción de orden que de verdad sello: (c) > (a) > (b).** Falla cada letra por su cuenta.
- **`54-P2` — LA CASILLA DEL 2×2, Y ES LA PREDICCIÓN DE LA PASADA.** Predigo que la casilla
  **(sin especificación + fecha próxima) sale POBLADA, y poblada por la capa ADVERSARIA, no por la
  del deber**: **entre 3 y 9** repos *on-plane* genuinos/vivos/permisivos **según los criterios de
  arriba**, y predigo que **la mayoría detectan greenwashing (vigilancia) en vez de validar una
  alegación propia (cumplimiento)**. ⇒ Si sale así, la ley de la flota queda: **una FECHA mueve
  código incluso SIN especificación, siempre que el hecho sea observable; lo que de verdad decide
  es OBSERVABILIDAD × FECHA, y la especificación es el factor MENOS importante de los tres.**
  Falla fuera de la banda 3–9, y falla también si el reparto vigilancia/cumplimiento se invierte.
- **`54-P3` — TASA DE CONCESIÓN DE LICENCIA, falsable contra DOS cifras que la flota YA publicó.**
  `retail` midió **33%** en un plano de enjambre; esta KB midió **26,7%** (8/30) en el plano
  ferroviario. Predigo que este plano queda **ENTRE las dos y por debajo de ambas no**: **40% ± 12 pp**
  de los 30 primeros por estrellas llevarán licencia, porque la capa adversaria la publican ONG y
  periodistas de datos, que licencian más que un estudiante y menos que una agencia ferroviaria.
  Falla por debajo del 28% o por encima del 52%.
- **`54-P4` — PAR MUTUAMENTE EXCLUYENTE (garantiza un fallo declarado; quinta industria con él).**
  **`54-Pa`:** el *tier* del plano estará dominado por **detectores de texto sobre webs/informes**
  (NLP sobre la alegación). **`54-Pb`:** estará dominado por **verificadores de la ARITMÉTICA de la
  compensación** (créditos, registros, retiros). **No pueden ser ambos.** ⚠️ Y aviso heredado de
  `media`/`retail`, tres pasadas seguidas cierto: **espero que la respuesta llegue de FUERA del par**
  — si llega, lo digo como fallo del par y describo la tercera forma.
- **`54-P5` — CLÁUSULA DE INMEDIBILIDAD.** Términos medidos a **0 en esta KB**, que predigo a **0
  repos genuinos *on-plane*** en GitHub: `greenwashing claim tracking`,
  `environmental claim verification`, `carbon neutrality claim register`,
  `eco label compliance tracking`, `generic green claim detection`. `travel` rompió la cláusula
  **dos pasadas seguidas** (7/10 y 7/10) y la pasada 53 la sostuvo; predigo que **aguanta: los
  cinco a 0**. Falla con **un** acierto genuino.
- **`54-P6` — RUIDO: el peor token del plano es una PALABRA ESPAÑOLA COMPLETA, no un acrónimo.**
  Ya medí **en esta KB**: `ETA` subcadena **2.317** vs `\bETA\b` insensible **25** vs sensible a
  caso **17** ⇒ **136×**, y sólo **4** ficheros co-ocurren con `Authoris|Authoriz`; `SAF` subcadena
  **146** vs `\bSAF\b` **12** ⇒ **12,2×**; `\bverde\b` **8**. Lo que sello es lo **no medido**: en
  GitHub `verde` será **catastrófico (> 20.000)** por ser nombre propio y palabra italiana y
  portuguesa a la vez, y `greenwashing` será **limpio (< 300)** porque es un término técnico sin
  homónimo. Falla si `verde` baja de 20.000 o si `greenwashing` pasa de 300.
  🔴 **Y predigo una trampa de REGEX DEMASIADO ESTRECHA, ya detectada en esta sesión:**
  `emisi[oó]n` da **81** en la KB pero mis dos regex de co-ocurrencia ajustadas
  (`emisión de CO2|carbono|gases` y `emisión del billete`) dieron **0 y 0** ⇒ **la palabra es
  ambigua en esta KB (emisión de BILLETE vs emisión de CO₂) y una regex estrecha no lo demuestra,
  sólo se calla.** Predigo que al desambiguarla a mano la mayoría de las 81 son **emisión de
  billete**, no de carbono.
- **`54-P7` — LAS CUATRO REGIONES, y predigo que por primera vez en este eje LATAM NO es la
  ausencia.** **EMEA**: único deber **duro y con fecha** (2024/825, transposición **2026-03-27**,
  aplicación **2026-09-27**), más la Green Claims Directive **caída o estancada**, que es justo lo
  que deja el deber **sin formato**. **Norteamérica**: no hay ley federal; la fuerza es
  **litigio/FTC Green Guides**, guía no vinculante. **APAC**: reglas de competencia desleal por
  país (predigo Australia/ACCC al frente con guía de alegaciones ambientales). **LATAM**: predigo
  que **SÍ hay instrumento** — códigos de defensa del consumidor y publicidad engañosa aplicables
  a la alegación ambiental (predigo Brasil CONAR/Senacon y México PROFECO) ⇒ **sería la primera vez
  en este eje que LATAM tiene con qué, y lo que falta es el formato, igual que en EMEA.** Falla si
  LATAM no devuelve ningún instrumento aplicable.
- **`54-P8` — DECIMOQUINTA PASADA SIN FUENTE PRIMARIA.** Predigo que `eur-lex.europa.eu` sigue
  inalcanzable (HTTP 000 / 403) y que **todo** instrumento que publique irá etiquetado
  **SECUNDARIO**. Falla si obtengo un texto primario legible.
- **`54-P9` — LA PROHIBICIÓN NO ES UN BOOLEANO, es una tabla de excepciones con fecha.** Mismo
  objeto que el umbral ferroviario de la pasada 53, el *slot* de la 52 y el GTIN de `retail`: lo que
  parece un `if (claim.isGeneric) reject()` es una **tabla versionada**: la alegación genérica se
  salva si hay **excelencia ambiental reconocida demostrada**, y el esquema de etiquetado se salva
  si está **certificado por tercero o establecido por autoridad pública**. ⇒ Modelar como
  **tabla de reglas por jurisdicción y por fecha de aplicación**, nunca como booleano. Falla si el
  texto no contempla ninguna excepción a la alegación genérica.

## Lo que NO predigo, y por qué

🔴 **No predigo ninguna constante de licencia heredada: se EJECUTA.** La flota lo tiene prohibido y
esta KB lo cumplió en la 53 (ancló MIT 6/6 a **1.020 B / `fe2a9817987f`** y confirmó Apache-2.0
**10.221 B / `0ffddef9e48f`** entre dos ecosistemas). Vuelvo a **ejecutar** ese normalizador —
colapso de espacios, encabezados ATX, subrayados setext — sobre las licencias que lea por bytes y
**publico el resultado, acertado o no**. `BSD-3-Clause` sigue **sin converger** (`G53-6`) y **no
intento reconciliarlo** entre reglas distintas.

🔴 **No predigo cifra de mercado.** La pasada 53 declaró `G53-9` en vez de prestar una cifra
adyacente; si este plano tampoco la tiene, lo declaro igual.
