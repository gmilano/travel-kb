
## Patrón 256 — Las dos mitades de un mismo clasificador pueden discrepar en sensibilidad a mayúsculas, y el síntoma es indistinguible de la ausencia

**Medido:** `lector_concesion_v4.py` resuelve la familia con `re.search(pat, cab, re.I)` y el verbo
con `re.search(p, txt, re.M)` — **sin `re.I`**. Sobre los 24 textos canónicos de SPDX, **3 de las 4
familias que «no conceden» se recuperan añadiendo esa única bandera**: `EPL-2.0`, `BUSL-1.1`,
`Elastic-2.0`. **El discriminante de las dos últimas es la `y` minúscula de «you»**
(*«The Licensor hereby grants **y**ou…»* frente al patrón `Licensor (hereby )?grants You`).

**Por qué importa fuera de este repositorio:** el resultado de un clasificador de concesión se
publica como *«no concede»*, y **«no concede» y «no hay fichero» se archivan en la misma celda**. Un
fallo de caja en media docena de caracteres se presenta, aguas abajo, **como si el repositorio no
tuviera licencia**.

**Qué hacer en un engagement:** auditar **cada rama de condición del clasificador por separado** y
comprobar que **todas usan las mismas banderas de normalización**. No es una revisión de patrones:
es una revisión de `flags`. **Un `grep -n 're\.\(I\|IGNORECASE\)' lector.py` que devuelva unas líneas
sí y otras no es ya el hallazgo.**

## Patrón 257 — El texto canónico de una licencia puede NO contener el nombre de su propia licencia

**Medido:** `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense` **no contienen su propio nombre** en el texto
canónico de `spdx/license-list-data` (`grep -ci` = 0 en los tres). El canónico de BSD-3 empieza por
*«Copyright (c) \<year\> \<owner\>»* y sigue por *«Redistribution and use…»*; **la cadena
«BSD 3-Clause» no aparece nunca.** El de `Unlicense` empieza por *«This is free and unencumbered
software released into the public domain»* y **nunca dice «The Unlicense»**.

🔑 **Consecuencia:** un clasificador que resuelva la familia por el TÍTULO devuelve `None` sobre los
tres **aunque los tres contengan un verbo de otorgamiento perfectamente reconocible**. Y `familia:
None` se archiva, en esta KB y en cualquier inventario parecido, como *«sin concesión localizable»*.

**El arreglo no es otro patrón de título: es resolver la familia POR EL VERBO cuando el título
falta.** *«Redistribution and use in source and binary forms… are permitted»* identifica BSD sin
ambigüedad; *«free and unencumbered software released into the public domain»* identifica el
Unlicense. **Son los MISMOS patrones que el clasificador ya tiene en su tabla de verbos: lo único que
falta es usarlos también como evidencia de familia.**

## Patrón 258 — Una lista fija de nombres de fichero no es una enumeración de un directorio

**Medido, y contra mí mismo:** el barrido de `130-P2` probó **4 rutas** bajo `LICENSES/`
(`MIT.txt`, `Apache-2.0.txt`, `CC0-1.0.txt`, `AGPL-3.0-only.txt`) y encontró 4 en `transitous`. **El
clon `--depth 1` del mismo repositorio enseñó que hay 11**, incluido un **`CC-BY-NC-ND-4.0.txt`** que
ninguna lista razonable habría incluido **y que cambia lo que un estudio puede hacer con el clon**.

**La raíz técnica:** `raw.githubusercontent.com` **sirve ficheros y no lista directorios**, y la API
de árboles de GitHub está fuera de alcance en este entorno (**HTTP 403: *«sessions are bound to their
configured repositories»***). **Cuando hay que CONTAR el contenido de un directorio, la única vía
honesta es clonar.**

**Y la regla de lectura que se deriva:** un barrido por lista puede sostener **«existe al menos
esto»** y **nunca** «no hay más que esto». Si el enunciado del hallazgo es un recuento del
directorio, **el instrumento tiene que ser un `ls`, no un `for ruta in RUTAS`.**

## Patrón 259 — La frontera comercial puede vivir FUERA de la concesión, y entonces ningún instrumento de licencia la ve

**Medido:** `letsfg/LetsFG` (**2.357★**) sirve un `LICENSE` de **2.173 B** cuyas primeras 21 líneas
son la **MIT literal** y cuyos últimos **1.095 B** son un `COMMERCIAL USE ADDENDUM` que pide **el 1 %
del valor de cada reserva (mínimo 1 USD, vía Stripe Connect)** a quien integre la funcionalidad de
reserva en un producto para terceros. **El apéndice se declara «optional» y dice «we ask»; la MIT de
arriba condiciona SÓLO el aviso de copyright.**

| Instrumento | Veredicto | Qué se pierde |
|---|---|---|
| Campo `license` de la API | **`NOASSERTION`** | La MIT **íntegra** que sí está |
| Clasificador por familia + verbo | **`MIT` · `CONCEDE: true`** | **El 1 % de la reserva** |
| Lectura del fichero entero | MIT **+ 1.095 B que no son licencia** | — |

🔑 **Y el matiz que evita el error contrario: ninguno de los dos instrumentos está roto.** Como está
escrito, **el apéndice no es una restricción de licencia** — por eso ningún instrumento de licencia
puede verlo. **El fallo no es del clasificador: es de la suposición de que la frontera comercial de
un repositorio se expresa SIEMPRE en su licencia.**

**Tercera forma de este movimiento que esta familia de KBs documenta:** alcance recortado dentro del
título (`MIT License (code only)`, `retail`), módulos de pago junto a un core permisivo
(`open-mercato`, `travel`), y ahora **prosa comercial no vinculante dentro del fichero de licencia**.

## Patrón 260 — Un recuento heredado sin su unidad declarada no se puede ni confirmar ni refutar

**Medido:** la nominación 3 de la pasada 129 afirmaba *«**19 celdas** miden el cuerpo recortado»*.
Contado esta pasada sobre los ocho ficheros de contenido: **45 ocurrencias** de la cadena `7.047` y
**20 celdas de tabla**. **El 19 no corresponde a ninguna de las dos unidades** — y el sobre de esta
pasada predijo *«19 son ocurrencias»*, **que también es falso**.

🔑 **Una cifra sin unidad no es un dato: es un recuerdo.** Heredarla cuesta una cota, porque el bar
que se sella sobre ella no puede acertar ni fallar de forma informativa.

**Regla operativa, barata:** toda cifra que una pasada deje en una nominación se escribe con **la
unidad y el instrumento** al lado (*«20 celdas de tabla, contadas con `X.py` sobre los 8 ficheros»*),
o **se vuelve a contar antes de sellar nada sobre ella**. **El coste de recontar aquí fueron 12
líneas de Python; el coste de no hacerlo habría sido una cota entera.**

### 🧪 Receta P130-1 — Auditar el clasificador de licencias de un engagement en una tarde

**Problema:** un estudio hereda (o escribe) un inventario de licencias y lo publica como si fuera una
medición. **Esta pasada midió que el 29,2 % de las familias se leen mal, y que las causas son dos y
no se solapan.**

| Paso | Qué se hace | Instrumento de esta KB | Qué sale |
|---|---|---|---|
| 1 | Traer **los textos canónicos**, no copias del corpus | `pasada130_verbo.py` → `spdx/license-list-data/text/<ID>.txt` | 24 ficheros, **24 de 24 servidos** |
| 2 | Contar **las familias del clasificador** antes de nada | `pasada130_censo_familias.py` | 24 familias, **13 verbos**: el déficit es aritmético |
| 3 | Correr **el eje del VERBO** sin tocar el clasificador | `concede()` sobre los 24 | **4 fallan**: EPL-2.0, ODbL, BUSL, Elastic |
| 4 | Correr **el eje del NOMBRE**, que es independiente | `familia()` sobre los 24 | **3 fallan**: BSD-2, BSD-3, Unlicense |
| 5 | **Cruzar los dos ejes** | intersección de 3 y 4 | **VACÍA** ⇒ son dos arreglos, no uno |
| 6 | Probar la hipótesis barata **antes** de reescribir patrones | `pasada130_caja.py`: mismo listado **+ `re.I`** | **3 de 4 recuperadas con una bandera** |
| 7 | Leer **entero** el fichero de los que sí conceden | `curl` + lectura humana | **El `COMMERCIAL USE ADDENDUM` de LetsFG** |

🔴 **El paso 7 no es automatizable y es el que encontró el 1 %.** Los pasos 1-6 dicen *si el fichero
otorga*; **ninguno dice qué más hay en el fichero.**
🔑 **Y el paso 5 es el que cambia el plan de trabajo: sin cruzar los ejes se arregla uno, se declara
cerrado el problema y se deja fuera a la mitad de las familias afectadas — que es exactamente lo que
llevaban cinco pasadas haciendo.**

### 🧪 Receta P130-2 — Barrer el canal REUSE, y publicar el cero con su denominador

**Problema:** REUSE (`REUSE.toml`, `.reuse/dep5`, `LICENSES/`) es un canal de concesión real que los
barridos por grafías no miran — `129-P3` encontró así la licencia de una base **recomendada**. La
tentación es asumir que está lleno.

```
1. POBLACIÓN     pasada130_poblacion.py — filas de tabla cuya celda declara AUSENCIA
                 («sin fichero», familia: None, UNKNOWN, «404 en las N grafías»)
                 sujeto = PRIMER slug de la fila (129-D3), no un grep de subcadena
                 → 97 repositorios, contados ANTES de barrer
2. CANAL         raw.githubusercontent.com: REUSE.toml · .reuse/dep5 · LICENSES/*
                 en main y en master          → 1.158 peticiones
3. LECTURA       el manifiesto NO concede (familia: None, CONCEDE: false, y es CORRECTO):
                 conceden los ficheros de LICENSES/
4. RECUENTO      0 nuevos de 97 — transitous ya estaba declarado y NO cuenta
5. SI HAY QUE CONTAR EL DIRECTORIO: git clone --depth 1   (Patrón 258)
                 → LICENSES/ tiene 11 ficheros, no los 4 que la lista probó
```

**El resultado utilizable:** 🔑 **el barrido por defecto de un engagement de `travel` NO necesita el
canal REUSE** — es un singleton. **Esa frase sólo se puede escribir porque hay un denominador
detrás.** 🔴 **Sin él, «no encontramos más casos» y «no buscamos bien» son la misma oración.**

### 🧪 Receta P130-3 — Qué pedirle a cada región en un pliego de viaje, con lo medido hoy

**Problema:** la `Receta P129-3` ordenó las regiones por adopción y por obstáculo. Esta pasada añade
**la capa que decide el alcance legal del agente: contra qué norma se puede alinear un pliego HOY.**

| Región | Instrumento con el que alinearse | Qué obliga de verdad | Palanca técnica medida |
|---|---|---|---|
| **North America** | **Recomendaciones legislativas federales (marzo 2026)** — no es texto vigente | **Nada específico todavía**; el foco del regulador es **discriminación en precio, asiento y atención** | **Trazabilidad de la recomendación**; `letsfg/LetsFG` (MIT, 2.357★) es el único repo nuevo que **reserva** de verdad |
| **EMEA** | 🥇 **AI Act, en aplicación plena** + directrices de transparencia | **Es la única región con obligación dura**, y el primario **no es alcanzable desde este entorno** | **Visibilidad del independiente** ante un agente + **158 M USD** ya invertidos en el sector |
| **APAC** | 🥇 **`IMDA Model AI Governance Framework for Agentic AI`** (SG, **ene-2026, rev. may-2026**) · `AI Promotion Act` (JP, **jun-2025**) · `National AI Plan` (AU, **dic-2025**) | **Voluntario / sin sanciones** — pero **escrito, y sus 4 exigencias describen un agente de reserva** | **`TelivityAI/otaip`** (Apache-2.0, 70 agentes en 10 etapas) como armazón de operaciones |
| **LATAM** | 🔴 **NINGUNO en vigor** — Brasil `PL 2338/2023` pendiente en la Cámara, Chile en el Senado, México sin ley general | **Lo que obliga hoy es DATOS PERSONALES y CONSUMO, no IA** | **El tramo de PAGO y confianza**: 89 % de familiaridad frente a **< 1-2 % de reserva** |

🔑 **El error que esta tabla evita: llegar a APAC diciendo «aún no hay regulación» —hay un marco
escrito con el que alinearse, y eso es una ventaja competitiva en un pliego— y llegar a LATAM
buscando la ley de IA, que lleva cuatro pasadas sin existir mientras la obligación real vive en el
régimen de datos personales.**
🔴 **Todas las referencias regulatorias de esta tabla son de FUENTE SECUNDARIA.** Antes de
comprometerlas con un cliente hay que confirmarlas contra el organismo. **Se escriben con el grado de
fuente delante porque un límite declarado es información y el silencio parece cobertura.**
