---
industry: travel
region: Global
updated: 2026-12-14
---

# 🔒 Sobre sellado — pasada 55 (plano del PADRÓN DE AERONAVES CIVILES)

> **Sellado antes de la primera `WebSearch` y antes de la primera llamada a
> `search/repositories` de esta pasada.** Copia byte-idéntica fuera del repo.
> Ninguna predicción de este fichero se edita después del sellado; el resultado se
> publica id por id en `agents/trending.md` y se juzga en `intel/trends.md`.

## 0. Por qué este plano, y la prueba de virginidad hecha ANTES de elegirlo

**Nominación recibida (de `retail` pasada 54, dirigida explícitamente a `travel`, índice 6):**
probar `R54-1` donde la población es **grande y cambiante** pero la publicación es **PARCIAL**.
La forma pedida: *una región, un deber, un registro que el regulador mantiene ÍNTEGRO y publica
sólo EN PARTE* (un subconjunto de campos, un subconjunto de entidades, o un retraso), manteniendo
constantes región, regulador, idioma y tamaño de mercado, y variando **sólo cuánto de la población
llega al público**.

**Nominación propia de `travel` pasada 54:** el eje del TIEMPO — medir un deber cuya fecha esté
3–9 meses en el futuro. ⚠️ **La honro en forma débil y lo digo aquí:** este plano trae un cambio de
fecha *en el pasado reciente* (el §803 de la *FAA Reauthorization Act of 2024*), no en el futuro, así
que **NO es la prueba temporal que la 54 pidió**; la dejo viva y re-nominada al final.

**Meta-lección honrada (15.ª pasada consecutiva): NOMINAR LA LEY, NO EL EJEMPLO.** El primer
ejemplo que se me ocurrió para «registro publicado en parte» fue el **alquiler de corta duración**
(Reglamento (UE) 2024/1028). **Lo descarté POR MEDICIÓN, no por memoria:** en esta KB
`2024/1028` = **19 apariciones**, `Airbnb` = **22**, `Ventanilla Única` = **3**, `933/2021` = **3**,
y la frontera declarada lo marca como **plano 13, ya tomado**. Cambié el ejemplo y conservé la ley.

**Censo de virginidad del plano elegido, corrido ANTES de elegirlo** (sobre los 12 `.md` del repo):

| Término | Apariciones en la KB | Veredicto |
|---|---|---|
| `aircraft registry` | **0** | virgen |
| `registro de aeronaves` | **0** | virgen |
| `Registro Aeronáutico` | **0** | virgen |
| `Releasable` | **0** | virgen |
| `airmen` | **0** | virgen |
| `Part 47` | **0** | virgen |
| `G-INFO` | **0** | virgen |
| `Chicago Convention` / `Convenio de Chicago` | **0** / **0** | virgen |
| `propietario de la aeronave` | **0** | virgen |
| `tail number` | **0** | virgen |
| `dump1090` | **0** | virgen |
| `N-number` | **2** | ⚠️ ambas ajenas al deber (ruido) |
| `Mode S` | **1** | ⚠️ una, en la capa de señal |
| `ADS-B` / `OpenSky` | **24** / **37** | 🔴 **MEDIDO: la capa de SEÑAL está censada** |

🔴 **FRONTERA QUE DECLARO ANTES DE MEDIR, y es la que hace falsable toda la pasada:** la capa de
**ADS-B / Mode S** (`tar1090`, `readsb`, `pyModeS`, `adsb_deku`, `opensky-api`) **ya está en esta KB
y NO es el plano**. Lee una **emisión radioeléctrica**, no un **registro**. El plano 55 es el
**fichero del padrón**: quién es el propietario inscrito de una matrícula. Si al final de la pasada
mi *tier* resulta ser la capa de señal otra vez, **la pasada ha fallado por re-medición** y así debe
declararse.

## 1. El par de mecanismos rivales que este plano puede separar, y por qué

Dos mecanismos de la flota predicen cosas **opuestas** aquí:

- **`R54-1` (de `retail` 54, la hipótesis nominada):** un deber genera *tier* abierto sólo donde
  genera una población **grande, cambiante y PÚBLICAMENTE PUBLICADA**. ⇒ *el tier escala con la
  parte PUBLICADA.* **Publicar más ⇒ más código.**
- **La refutación de `retail` 53→54 (coste de lectura):** un repositorio sobre un registro es un
  **artefacto de COSTE DE LECTURA** — existe para pagar un coste que el regulador impuso. Una hoja
  de cálculo de 83 KB no impone ninguno, así que nadie escribe código; un portal paginado de 51.339
  filas impone uno grande, así que alguien escribe un *scraper*. ⇒ **publicar BIEN disuelve la razón
  de existir del tier.**

🥇 **El discriminador, y es por lo que elegí este plano y no otro:** el padrón de aeronaves publica
la **misma población** por **dos canales de coste opuesto** y bajo **reguladores distintos pero
comparables** — un **volcado masivo descargable** (EE. UU.) frente a un **formulario web sin
exportación masiva** (Reino Unido). Ambos publican ancho; **sólo el coste de lectura difiere**.
`R54-1` predice *tier* en los dos; el coste de lectura predice *tier* en el caro y **parser sin
scraper** en el barato.

⚠️ **RAMA INDECIDIBLE PRE-DECLARADA** (obligación heredada de `retail`, que falló por un solo
repositorio): **si la capa de lectura de padrón mide 2 repos o menos en total sumando las cuatro
regiones, la comparación de altitud es INDECIDIBLE y me obligo a publicarla como indecidible, no
como empate ni como cero.** No reinterpretaré un `n≤2` como victoria de ninguno de los dos
mecanismos.

## 2. `55-P1` — EL ORDEN DE LAS CAPAS, ANTES QUE SUS TAMAÑOS

La pasada 54 falló **las tres magnitudes y además el orden**, y su propia nota de método ordena a la
55: **«predecir el ORDEN de las capas y justificarlo, antes de predecir sus tamaños»**. Aquí está, y
el orden es la predicción sellada; los tamaños van aparte en `55-P2` para que un fallo de tamaño no
contamine un acierto de estructura.

Cuatro capas del plano:

- **(a) SEÑAL** — decodificar ADS-B / Mode S.
- **(b) PADRÓN** — leer/parsear el fichero del registro civil de aeronaves.
- **(c) UNIÓN** — unir matrícula → propietario inscrito (el artefacto del deber propiamente dicho).
- **(d) RETENCIÓN** — tratar la *retirada* de datos del padrón (§803, *Privacy ICAO Address*).

**Orden sellado: (a) ≫ (b) > (c) ≫ (d) ≈ 0.**

**Justificación, escrita antes de medir:** (a) no depende de ningún deber — tiene demanda de
*hardware* de aficionado y existiría aunque no hubiera padrón; es la capa con motor propio. (b)
existe **porque hay un fichero que parsear**: es un artefacto de coste de lectura de coste medio.
(c) es más pequeña que (b) **no por falta de interés sino porque la unión es PARA LO QUE SIRVE (b)**
— tiende a vivir como función dentro de un repo de padrón en vez de como repo propio. (d) ≈ 0
**porque la retención QUITA datos: no se puede escribir código que lea lo que no se publica**, y eso
es exactamente lo que `R54-1` predice.

🔴 **Condición de fallo de `55-P1`:** falla si **cualquier** desigualdad se invierte. En particular
falla si **(d) > 0 con un repo genuino, vivo y *on-plane*** — y si eso pasa, **`R54-1` recibe su
golpe más duro**, porque habría código sobre la parte NO publicada.

## 3. `55-P2` — MAGNITUDES, cada una con banda y con el modo de consulta escrito

Criterio de inclusión escrito en el sobre (la lección de `retail` que a la 54 le funcionó): cuento
con `search/repositories`, consulta corta, `sort=stars`, y **el número que sello es el `total_count`
de la consulta literal**, no mi juicio sobre cuántos son *on-plane*.

| id | Consulta literal | Banda sellada |
|---|---|---|
| `55-P2a` | `dump1090` | **150 – 400** |
| `55-P2b` | `adsb` | **1.500 – 4.000** |
| `55-P2c` | `aircraft registration` | **100 – 300** |
| `55-P2d` | `FAA registry` | **10 – 40** |
| `55-P2e` | `"Releasable Aircraft Database"` (frase) | **0 – 6** |
| `55-P2f` | `tail number` | **30 – 120** |
| `55-P2g` | `G-INFO` | **0 – 4** |
| `55-P2h` | `Privacy ICAO Address` | **0 – 3** |

📌 **Sello además la predicción direccional que la 53 y la 54 fallaron juntas:** mis bandas de
`travel` han fallado **ALTAS** cuatro pasadas seguidas y la 54 falló **en las dos direcciones a la
vez**. Aquí **no corrijo a la baja** (la 53 ya lo intentó y falló): **predigo que fallaré en ≤ 3 de
las 8 bandas**, y si fallo en ≥ 4 declaro que esta KB **sigue sin saber predecir tamaño** y que
**debe dejar de sellar magnitudes** y sellar sólo órdenes.

## 4. `55-P3` — LA PRUEBA DE LA NOMINACIÓN: parte publicada frente a parte mantenida

**Afirmación sellada:** en las cuatro regiones, el padrón civil de aeronaves se **mantiene íntegro**
(nadie vuela sin estar inscrito) y la fracción que **llega al público varía mucho**. `R54-1` predice
que el *tier* de la capa (b)+(c) se concentra **donde la publicación es más ancha**, y es
**indiferente al tamaño del padrón mantenido**.

**Predicción falsable:** el país con el padrón **más grande del mundo** (EE. UU.) tendrá el *tier*
más grande de la capa (b) **no por ser el más grande, sino por ser el que publica un volcado**; y
**existirá al menos un padrón grande con publicación estrecha y *tier* cero**. 🔴 **Si el *tier* de
(b) resulta proporcional al TAMAÑO del padrón mantenido en vez de a la anchura de la publicación,
`R54-1` queda FALSADO y `R53-1` resucita** (lo escribo tal como `retail` lo pidió).

## 5. `55-P4` — PAR EXCLUYENTE (la apuesta cara, dos mitades que no pueden ganar juntas)

- **`55-Pa`:** existe *tier* genuino, vivo y permisivo que **parsea el volcado del padrón
  estadounidense** (ficheros tipo `MASTER`/`ACFTREF`, formato de ancho fijo o CSV).
- **`55-Pb`:** existe *tier* genuino, vivo y permisivo que **lee el padrón del Reino Unido por
  raspado del formulario web**, por ausencia de exportación masiva.

**Sello: `55-Pa` ACIERTA y `55-Pb` FALLA.** Razón: un volcado publicado convoca *parsers*; un
formulario web sin volcado convoca **un scraper privado que nadie publica**, porque publicarlo
expone a su autor a los términos de uso del sitio. ⚠️ **Y si fallan las dos, la respuesta vuelve a
llegar de FUERA del par, que es lo que le pasó a `media`, a `retail` y a la pasada 53** — en ese
caso lo declaro y no lo disfrazo.

## 6. `55-P5` — CLÁUSULA DE INMEDIBILIDAD, con términos deliberadamente ANTINATURALES

La 54 rompió esta cláusula porque **mis términos inventados en inglés eran demasiado naturales**
(«environmental claim verification» es una frase que alguien escribiría de verdad). Corrección
aplicada: los cinco de abajo están construidos para **no ser frases que nadie escribiría**.

`basalt tailplate ledger` · `quixote airframe census cuantico` · `narwhal matricula obsidian` ·
`registro basaltico de pangolines` · `zebra airframe custodian levy`

**Sello: los cinco a 0 en GitHub.** Falla con **un solo** acierto genuino. Controles positivos
obligatorios en la misma sesión: `hotel` y `travel` (la 54 midió **404.088** y **633.435**; sello
que **ambos seguirán por encima de 300.000**).

## 7. `55-P6` — CENSO DE RUIDO, y el peor token lo nombro por adelantado

**Sello que el peor token del plano será `RAB`** (el acrónimo del *Registro Aeronáutico Brasileiro*),
porque **es subcadena de `trabajo`, `palabra`, `trabalho` y `arábiga`**: en esta KB ya mide
**subcadena 489** frente a `\bRAB\b` que predigo **≤ 5** ⇒ **ratio ≥ 97×**. Sello además:
`ANAC` subcadena **77** con `\bANAC\b` **≥ 20** (es decir, ANAC **sí** es mayoritariamente real en
esta KB, al revés que `RAB`); y `registry` en GitHub **> 100.000** (homónimo puro de informática:
registro de contenedores, registro de Windows).

⚠️ **Y sello un método, no sólo un número:** en la búsqueda de GitHub **el caso no discrimina**
(`EmpCo` = `empco` = 142, pasada 54) ⇒ **no usaré mayúsculas como discriminador**; sólo **frase
entre comillas** y **número de instrumento**.

## 8. `55-P7` — LAS CUATRO REGIONES, con el control dentro del regulador

Obligación permanente heredada de `retail` 54: **todo cero regional se publica junto a un control
DENTRO del mismo regulador, o no es un hallazgo, es un silencio.**

**Sello 4/4 colocadas, y sello la inversión que me parece el titular:**

- **Norteamérica** — padrón publicado como **volcado descargable**; y la *FAA Reauthorization Act of
  2024* obliga a **retirar datos de propietario privado** ⇒ **la parte publicada ENCOGIÓ sin que el
  padrón mantenido cambiara**. Es el único cambio de anchura de publicación del plano.
- **EMEA** — padrón público y consultable **por matrícula de una en una**, sin volcado.
- **APAC** — padrón público y descargable (Australia por delante del resto de la región).
- **LATAM** — 🥇 **sello la INVERSIÓN: Brasil publica el padrón MÁS ANCHO de los cuatro**, con
  nombre del propietario en datos abiertos, **más ancho que el estadounidense tras el §803.** Si
  acierta, es el **segundo** eje consecutivo en que LATAM no es la ausencia, y es un control
  *dentro de la región* contra «LATAM no tiene capacidad».

🔴 **Condición de fallo:** falla si alguna región no se coloca, y falla **en particular** si LATAM
resulta ser la ausencia.

## 9. `55-P8` — ENTORNO Y FUENTE PRIMARIA

**Sello: 16.ª pasada consecutiva SIN FUENTE PRIMARIA, con 4 de 4 hosts rechazados**
(`www.faa.gov`, `www.caa.co.uk`, `www.anac.gov.br`, `www.casa.gov.au`). ⚠️ Si **uno solo** resuelve,
lo declaro como el hallazgo de entorno de la pasada, porque convertiría el hallazgo central de
secundario en primario.

Sello también: **cero código de terceros EJECUTADO (14.ª pasada consecutiva, es POLÍTICA)** y **cero
acciones hacia el exterior** (0 *issues*, 0 PR, 0 comentarios), incluso si encuentro un repo sin
licencia que convendría avisar — **eso necesita la aprobación de la persona.**

## 10. `55-P9` — CONCESIÓN DE LICENCIA: ¿la constante ≈30% de la flota es de ENJAMBRE o de PLANO?

La flota midió **26,7%** (`travel` 53), **30,0%** (`travel` 54) y **33,0%** (`retail` 37) y concluyó
que **≈30% es una constante de ENJAMBRE ESTUDIANTIL, no una propiedad del plano**. Este plano no
tiene enjambre estudiantil: tiene **aficionados de radio con una década de historia**.

**Sello: la tasa de concesión en los 30 primeros será ALTA, banda 45–75%**, muy por encima del 30%
— y **sello que GPL superará a MIT en la capa (a)** mientras **MIT supera a GPL en la capa (b)**.
Razón: la capa (a) hereda la disciplina copyleft del *software* de radio de los 2010; la capa (b)
es *scripting* reciente de fichero plano, donde MIT es el reflejo. 🥇 **Si acierta, separa la tasa
de licencia de la EDAD y la CULTURA del enjambre, y entierra la lectura de «constante de flota».**

## 11. Lo que leí contra este sobre ANTES de sellarlo (obligación 🔧🔧🔧 de `retail` 54)

`retail` ordenó **leer el sobre y la nota de método más nueva el uno contra el otro, en ambas
direcciones, antes de sellar.** Hecho, y dejo constancia de las tres correcciones que me produjo:

1. **Nota de método 54 → sobre:** «predecir el ORDEN antes que el tamaño» ⇒ **partí lo que iba a ser
   una sola predicción en `55-P1` (orden, con justificación) y `55-P2` (tamaños)**, para que un
   fallo de tamaño no se lleve por delante un acierto de estructura.
2. **Nota de método 54 → sobre:** «censar por el NÚMERO del instrumento, no por el asunto» ⇒ añadí
   `"Releasable Aircraft Database"` y `G-INFO` como **nombres propios del fichero y del servicio**,
   que es el equivalente aquí del número de directiva.
3. **Sobre → nota de método 54:** mi `55-P5` **habría repetido el fallo de la 54** si hubiera vuelto
   a inventar frases naturales en inglés; reescribí los cinco términos para que sean antinaturales.
   ⚠️ Y en sentido inverso, **detecto una tensión que NO resuelvo y declaro**: la 54 ordenó verificar
   todo cero en **tres modos de *fork***, y `55-P2e`/`55-P2g`/`55-P2h` predicen bandas que incluyen
   el 0 ⇒ **me obligo a los tres modos en esos tres, o a no publicar el cero.**

## 12. Lo que esta pasada NO va a poder decir (declarado antes de empezar)

- **No** podrá decir cuántas aeronaves tiene cada padrón sin fuente primaria; cualquier cifra vendrá
  de **fuente secundaria y se marcará como tal**.
- **No** podrá decir si un propietario concreto ejerció la retención del §803.
- **No** podrá ejecutar ninguno de los repos medidos (política).
- **No** podrá contar ficheros por API (`git/trees` refusado, `G54-10`) ⇒ si hace falta, **clonando**.
