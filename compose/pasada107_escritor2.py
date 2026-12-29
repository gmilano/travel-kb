#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escritor 2 de la pasada 107: `intel/trends.md` (secciones numeradas 762-766 + nominaciones)
y `compose/patterns.md` (Patrones 159-162). APPEND a EOF, que es la convencion medida de travel."""
import io, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def ap(f, b):
    t = io.open(f, encoding="utf-8").read()
    if not t.endswith("\n"): t += "\n"
    io.open(f, "w", encoding="utf-8").write(t + b)
    print(f"  APPEND {f} (+{b.count(chr(10))} lineas)")

ap("intel/trends.md", """
## 762. 🥇🥇🥇 **Las ocho consultas obligadas dieron CERO repositorios nuevos y una aguja rotada dio OCHO el mismo día: el canal está agotado, el dominio no** — 2026-12-29, pasada 107

**`107-P5a` ACERTÓ (0 repos de las cuatro consultas regionales, OCTAVA pasada consecutiva) y `107-P5b` se
REFUTÓ midiendo 0** contra un bar de `≥ 2` que esta pasada subió a propósito desde el `≥ 1` que la 105 y la 106
ya habían cumplido. **Los cinco candidatos que devolvió la prensa global estaban ya publicados en esta KB.**

Y en la misma ejecución, a minutos de distancia, **las agujas de la serie de ruido devolvieron 36 repositorios
de dominio, 34 de ellos nuevos**: `TransXChange` (**28 resultados, 8 de dominio, 0 en la KB**) e `IATA NDC`
(**32 resultados, 28 de dominio, 2 en la KB**).

🔑 **La lección, y es de método, no de inventario: «la consulta obligada no devuelve nada» y «no queda nada que
encontrar» son afirmaciones distintas, y esta KB llevaba ocho pasadas en condiciones de confundirlas.** El
canal de agujas —que nació como control de higiene de la serie de ruido— **es ahora el canal de inventario
productivo de esta KB**, y la asimetría es de 34 a 0.
📌 **Y lo más incómodo: `IATA NDC` describe un plano que esta KB DOCUMENTA DESDE LA PASADA 50. Un plano
documentado no es un plano inventariado.**

## 763. 🥇🥇 **Tres veces el campo `license` de la API acertó y mi lector propio falló — y la causa es una sola** — 2026-12-29, pasada 107

Esta KB trata el campo `license` de `search/repositories` como **aserción de tercero**, y tiene razón en
principio: `retail` midió que se equivoca en dirección permisiva en 2 de 11 filas. **Esta pasada mide el caso
contrario y hay que publicarlo con la misma tinta** (`107-D5`):

| Repo | Mi lector v1 | La verdad (versión atada) | Causa |
|---|---|---|---|
| `bustimes/bustimes.org` | `GPL-3.0` | **MPL-2.0** | la MPL-2.0 **nombra** la GNU GPL en licencias secundarias |
| `open-ndc/ndc-validator` | `GPL-3.0` | **GPL-2.0** | el patrón **no comprobaba la versión** |
| `itsleeds/UK2GTFS` | `AGPL-3.0` | **GPL-3.0** | **el §13 de la GPL-3.0 se titula «Use with the GNU Affero GPL»** |

🔑 **Una sola causa: un texto de licencia que NOMBRA a otra familia derrota a un lector que resuelve por nombre
sin atar la versión.** 🔴 **Y `Patrón 153` de esta misma KB ya decía «resolver por ORDEN y comprobar por
TAMAÑO». Estaba escrito, lo leí antes de construir el lector, y no lo apliqué.** El tamaño habría cazado las
tres. ⇒ `Patrón 160`.

## 764. 🥇🥇 **La nominación 🥇🥇 de la guardia de bytes midió CERO, y el falsador que le sellé NO PODÍA DISPARAR** — 2026-12-29, pasada 107

`107-P2b` selló la tasa de contradicción bytes↔familia **en `[0,01 , 0,20]` con falsador de dos lados**, sobre
**649 celdas** que llevan a la vez un recuento de bytes y una familia **en la misma celda** (`107-P2a`).
**Contradicciones DURAS —los bytes son la huella EXACTA de otra familia—: 0 de 649. REFUTADA por el lado bajo.**

🔑 **Y la refutación no dice que el corpus esté limpio: dice que mi prueba no podía fallar ni acertar.**
`107-M2` midió por qué, con la huella empírica del propio corpus: **las familias distan KILOBYTES entre sí**
(Apache-2.0 11.357 · CC-BY-4.0 18.657 · AGPL-3.0 34.523 · GPL-3.0 35.149) **y dentro de una familia el tamaño
varía ±2 B por el salto de línea final** (CC0: 7.048 ×19 y 7.047 ×16; GPL-3.0: 35.149 ×38, 35.148 ×14,
35.147 ×8). **Una coincidencia EXACTA entre familias es estructuralmente casi imposible, y la igualdad exacta
ni siquiera identifica a la propia familia.** 🔴 **Es `89-P1` de `retail` otra vez: una cota que se cumple o se
refuta sin medir nada.** ⇒ `Patrón 161`.

🔴 **Y de paso, un dato que la KB llevaba mal:** la huella «canónica» de **GPL-3.0** que sellé —**32.607 B**—
sale de **UN SOLO fichero** que la 106 citó (`swlines/CIFReader`). **Las 103 celdas GPL-3.0 del propio corpus
tienen su moda en 35.149 B: 2.542 B de discrepancia.** Las otras cuatro huellas selladas SÍ coinciden con la
moda del corpus. **Una medición única generalizada a canónica.**

## 765. 🥇 **La premisa de la nominación 4 era falsa: `repos/foundations.md` SÍ distingue, y distingue por SECCIÓN** — 2026-12-29, pasada 107

La nominación 4 de la 106 afirmaba que el fichero *«mezcla dos verticales y no lo marca»*. `107-P4a` selló la
fracción de filas del plano clínico **en `[0,006 , 0,05]` de 824, con el lado bajo en 5 y no en 0** —
precisamente para que no bastara con reencontrar las cuatro filas `HL7/*` y `CMSgov/*` que la 106 ya nombró.

**Medido: el léxico clínico propone 21 filas. Las 21 viven en secciones cuyo TÍTULO declara por qué un repo
clínico está en una KB de viaje. Sin marcar: CERO. REFUTADA por el lado bajo.**

| Sección que las justifica | Filas |
|---|---|
| Substrato del plano del **traslado del paciente vivo** | 5 |
| Substrato del plano del **certificado internacional de vacunación** | 5 |
| Substrato del plano del **viajero fallecido** | 4 |
| Substrato del plano del **turismo médico electivo** | 4 |
| Substrato del plano de la **garantía de pago** | 2 |
| **Plano de la tripulación** | 1 |

🔑 **La 106 leyó las FILAS sin leer lo que las CONTIENE. Es `106-D6` un nivel más arriba: si una fila no es un
registro, una fila SIN SU SECCIÓN tampoco lo es.** 📌 **Y el corolario es favorable al corpus: la KB había hecho
bien un trabajo que la pasada siguiente le reprochó no haber hecho.**

## 766. 🔧 **Siete defectos, los siete míos, y uno es un ARREGLO que salió peor que el defecto** — y las nominaciones para la pasada 108 — 2026-12-29, pasada 107

- **`107-D2`** 🥇 — **la guardia de bytes leía `34 523 B` como `523 B`.** Este corpus escribe los millares con
  **ESPACIO** además de con punto, y mi regex sólo aceptaba `[.,]`. **66 veces menos, y el error en la dirección
  que ACUSA: 88 celdas CORRECTAS marcadas como contradicción.** Familia exacta de `106-D6` y de `89-D4` de
  `retail`: **el instrumento peor que el corpus.** Cazado en la primera ejecución, por leer las acusadas.
- **`107-D3`** 🥇 — **la CELDA tampoco es un registro.** El sobre ordenó *«SÓLO LA CELDA, NUNCA LA LÍNEA
  (`106-D6`)»* — y **la celda arrastra el mismo defecto**: nombra dos ficheros y dos familias
  (`LICENSE-MIT 1.061 B` + `LICENSE-APACHE 11.334 B`). **De las 61 celdas «implausibles», 9 son multi-fichero y
  21 DECLARAN la anomalía en su propio texto.** 🔑 **Mi regla sellada era insuficiente por la misma razón por la
  que lo era la anterior: la unidad que LIGA bytes y familia es el FICHERO.** ⇒ `Patrón 162`.
- **`107-D5`** 🥇 — el lector de familia, derrotado tres veces por textos que nombran otra familia. Ver **763**.
- **`107-D6`** 🥇🔴 — **EL PEOR, porque es un ARREGLO:** el re-lector escrito para corregir `107-D5` **quitó la
  comprobación de `%{http_code}` que el lector original SÍ tenía, y leyó «404: Not Found» —14 bytes— como un
  fichero de concesión**, declarando «sin familia reconocida» a dos repos que sí la tienen. **El v1 lo hacía
  bien y el v2 lo rompió.** Familia de `106-D1` (obligación que pasa vacuamente) y `89-D8` de `retail` (objeto
  de error contado como éxito). 🔑 **Un arreglo es código nuevo y necesita los controles del viejo, no menos.**
- **`107-D7`** 🥇 — **`N_107` es independiente del instrumento y aun así NO SIRVE como clase negativa.**
  `107-P1b` midió **0 falsos positivos de 60** y pasó el bar de `≤ 0,1875` **con holgura infinita**. El gate de
  la obligación 132 pasó limpio (las agujas de familia de licencia comparten **cero** tokens con el vocabulario
  de capa). 🔑 **Pero una clase negativa construida con agujas que no nombran NADA del vertical es TRIVIALMENTE
  SEPARABLE: el clasificador no dispara porque no hay nada sobre lo que disparar.** **La 106 descubrió que una
  clase negativa debe ser INDEPENDIENTE; la 107 descubre que además debe ser DIFÍCIL.** ⇒ **obligación 134.**
- **`107-D1`** 🔴 — **límite estructural de mi propio diseño sellado, dicho al sellar y confirmado al medir:**
  el canal «sección» es una propiedad **del CORPUS**, no del repositorio, así que **un candidato externo no
  tiene sección**. ⇒ **el filtro compuesto sirve como filtro de RETENCIÓN y NO como filtro de ADMISIÓN**, y
  sobre `N_107` sólo fue aplicable la mitad «capa». **La nominación 1 pedía un sustituto de `pertenece()`;
  esto sustituye la mitad que decide qué CONSERVAR, no la que decide qué ADMITIR.**
- **`107-D4`** — cosmético y se dice igual: el listado de «separación entre familias» de `107-M2` **ordena por
  NOMBRE y no por valor**, así que imprime distancias negativas. **Ninguna cifra publicada sale mal.** Familia
  de `106-D2`.

### ✅ Lo que esta pasada CERRÓ

- ✅ **Nominación 1 de la 106 (`pertenece()` ciego al ruido): CERRADA en su mitad de RETENCIÓN.**
  **`107-P1a` ACIERTO: el compuesto capa ∨ sección recupera 325 de 670 = 0,4851**, contra **106 de 670 =
  0,1582** de la capa sola — **triplica**. Desglose: **219 sólo por sección, 65 por ambas, 41 sólo por capa**;
  **54 de 100 secciones retienen**. 🔴 **Pero ver `107-D1`: la mitad de ADMISIÓN sigue abierta.**
  **Control positivo fuerte: el instrumento REPRODUCE exactamente el 106 de 670 que publicó la 106.**
- ✅ **Nominación 2 (guardia de bytes): CERRADA con artefacto y con un resultado NEGATIVO útil** —
  0 contradicciones duras de 649 celdas, y la huella empírica del corpus publicada (`107-M2`).
- ✅ **Nominación 3 (lector multi-fichero): CERRADA, y con las dos mitades REFUTADAS.** **`107-P3a` 3 de 14
  (0,2143)** tienen ambos ficheros alcanzables, contra un bar de ≥ 7. **`107-P3b` 11 de 14 (0,7857)** declaran
  la segunda concesión en **UN SOLO fichero**, contra un bar de 1 a 7: **refutada por el lado ALTO.**
  🔑 **La forma real del doble reparto en este corpus no son dos ficheros: es UN fichero que reparte por
  dentro** — `swlines/CIFReader` (`LICENCE` 32.607 B, «all files with exception of those listed below»),
  `0lucamarangon-qhse/green-claims-it` (2.082 B, en italiano, MIT para `scripts/` y CC BY 4.0 el resto),
  `ApertureLabsLtd/RFIDler` (`COPYING` 776 B = tabla de ruteo a 3 licencias), `legalize-dev/legalize-eu`
  (768 B, reparto en tres). **Los 3 que sí tienen dos ficheros usan `LICENSE-DATA` o `NOTICE`**, y uno de ellos
  es la corrección de ODbL de esta pasada.
- ✅ **Nominación 4: CERRADA refutando su premisa.** Ver **765**.
- ✅ **El puntero regional: desfase 0 en las cinco fronteras, OCTAVA pasada consecutiva.** Verificado además
  contra el fichero pre-inserción recuperado de `git`. No se re-nomina.

### 🥇 NOMINACIONES PARA LA PASADA 108

1. 🥇🥇🥇 **LA MITAD QUE FALTA: UN FILTRO DE ADMISIÓN, QUE ES LO QUE `pertenece()` HACE MAL Y LO QUE `107-D1`
   DEJÓ SIN SUSTITUIR.** El compuesto de esta pasada **sólo retiene**. *Pregunta falsable: sobre los 34
   repositorios NUEVOS que las agujas trajeron esta pasada —con veredicto humano ya escrito fila a fila— ¿qué
   tasa de acierto y de falso negativo tiene `pertenece()`, y la tiene mejor un filtro de CAPA aplicado a la
   descripción?* 🔑 **La clase de prueba ya existe, es de esta pasada, y `bustimes/bustimes.org` (149★,
   rechazado) es su primer falso negativo conocido.** **Cero red.**
2. 🥇🥇🥇 **UNA CLASE NEGATIVA DIFÍCIL, QUE ES LA OBLIGACIÓN 134 RECIÉN ESTRENADA.** `N_107` fue independiente
   y trivial (0 de 60). *Pregunta: construir la clase negativa con repositorios que SÍ contienen vocabulario de
   viaje pero NO son artefactos de viaje —las fichas de marketing que la 106 auditó (32 de 34) son el núcleo— y
   medir el falso positivo del compuesto sobre ella.* 🔴 **Independiente Y difícil, y las dos condiciones se
   verifican en código antes de sellar.** **Cero red.**
3. 🥇🥇 **BARRER LAS NORMAS DE TRANSPORTE QUE QUEDAN, PORQUE LAS DOS DE ESTA PASADA DIERON 34 DE 36.**
   Sin sondear todavía: **`ATOC CIF`**, **`SIRI`** (nombrada en el léxico de capa y nunca usada como aguja),
   **`TransModel`**, **`DATEX II`**, **`IATA ONE Order`**, **`EDIFACT PNR`**. *Pregunta: ¿cuántos repositorios
   de dominio y cuántos nuevos devuelve cada una?* 📌 **La aguja es el canal productivo; úsese como tal.**
4. 🥇🥇 **RE-LEER LA COLUMNA DE LICENCIA DE DATOS CON EL LECTOR v3, PORQUE LA PRIMERA QUE ABRÍ ESTABA MAL.**
   `RHerAle/SkiNav` publicaba CC-BY-SA-4.0 donde hay **ODbL**. *Pregunta: de las filas que publican una licencia
   de DATOS distinta de la de código, ¿cuántas la tienen en un fichero alcanzable, y cuántas coinciden al
   leerlo?* 🔴 **Sólo 3 de 14 tienen segundo fichero, así que el denominador es pequeño y el barrido es barato.**
5. 🔴 **EL LOCUS 7 — EL MAPA QUE APUNTA FUERA DEL REPOSITORIO — AHORA TIENE DOS CASOS CON NOMBRE Y sha.**
   `HL7/davinci-pas` y `HL7/fhir-ips` comparten un fichero de **167 B, sha `4bbeba0e466d`**, que **nombra la
   licencia en prosa y remite a `hl7.org/fhir/license.html`**. **Duodécima pasada sin instrumento, pero por
   primera vez con dos sujetos idénticos y un sha para anclar la prueba.** *Pregunta mínima: ¿cuántas filas del
   corpus tienen un fichero de concesión de < 500 B que contiene una URL?* **Cero red.**
6. 🔴 **RE-CALIBRAR LA HUELLA DE `GPL-3.0` EN TODO EL CORPUS**: la KB arrastra **32.607 B** de una medición
   única y su propio corpus dice **35.149 B** en 103 celdas. *Pregunta: ¿cuántas filas citan 32.607 B como
   huella de GPL-3.0 y cuántas de ellas son en realidad otra cosa?* **Cero red.**
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **décima pasada sin medir.**
   Declarado, no prometido.
8. 🔴 **`camara.leg.br` Y `senado.leg.br`: bloqueo de entorno, no de código.** **Decisión del dueño; no se
   vuelve a gastar esfuerzo hasta que se permita el canal.**
9. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — TRIGÉSIMA QUINTA pasada.** Decenas de miles de filas bajo
   **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
10. ✅ **CERRADO, NO RE-NOMINAR:** el puntero regional (**desfase 0, OCHO pasadas**) · las nominaciones 1
    (mitad de retención), 2, 3 y 4 de la 106, las cuatro con artefacto y número.
    **No re-nominar sin un fichero y un número de línea.**
""")

ap("compose/patterns.md", """
## Patrón 159 — La licencia de los DATOS no se infiere del ORIGEN de los datos

**Caso medido (pasada 107):** `RHerAle/SkiNav` se publicaba aquí como *«AGPL-3.0 + datos CC-BY-SA-4.0»*. El
repositorio **tiene** un `main/LICENSE-DATA` de **25.278 B**, sha `607680718977`, y es la **ODC Open Database
License (ODbL)**: **0 menciones de Creative Commons, 8 de ODbL**. La KB sabía —lo cita en
`repos/trending.md:4741`— que los datos topológicos derivan de OpenStreetMap, y **escribió la licencia que
suele acompañar a ese origen en lugar de abrir el fichero que el repositorio publica**.

🔴 **Por qué importa y no es un detalle de etiqueta:** la **ODbL impone *share-alike* sobre la BASE DE DATOS
derivada**; **CC-BY-SA no es equivalente** y un entregable que mezcle ese dato con el del cliente hereda
obligaciones distintas según cuál de las dos sea.

**Receta:**
1. Si una fila declara **dos** licencias (código y datos), **cada una necesita su propio fichero y su propio
   sha**. Una de las dos sin fichero es una **inferencia**, no un dato.
2. Barrer **`LICENSE-DATA`, `DATA_LICENSE`, `data/LICENSE`, `LICENSES/*`** además de las grafías de código.
3. **El origen del dato (OSM, GTFS público, portal oficial) sugiere la licencia; no la acredita.**
4. Si no hay segundo fichero, publicar *«segunda concesión declarada SÓLO EN PROSA»* — que es lo que ocurre en
   **11 de 14** filas de este corpus (`107-P3b`).

## Patrón 160 — Resolver la familia de licencia por NOMBRE sin atar la VERSIÓN falla contra los textos que citan a otras familias

**Tres casos medidos en una sola pasada (107), todos en la misma dirección, y las tres veces el campo
`license` de la API acertó donde falló el lector propio:**

| Texto real | Lector por nombre dice | Por qué |
|---|---|---|
| **MPL-2.0** | `GPL-3.0` | la MPL-2.0 nombra la GNU GPL en su cláusula de **licencias secundarias** |
| **GPL-2.0** | `GPL-3.0` | el patrón no exigía `Version 2` |
| **GPL-3.0** | `AGPL-3.0` | **el §13 de la GPL-3.0 se titula «Use with the GNU Affero General Public License»** |

**Receta (lector v3, el que pasa sus controles):**
1. **Resolver primero las familias con NOMBRE PROPIO** (MPL, EPL, EUPL, Apache) y sólo después las GNU.
2. **Atar la VERSIÓN en el patrón**: `GNU GENERAL PUBLIC LICENSE\\s*,?\\s*Version 3`, nunca el nombre suelto.
3. **Contrastar por TAMAÑO** contra la huella empírica del corpus (`Patrón 153`, y `107-M2` da la tabla):
   35.147 B cae en el cúmulo GPL-3.0 y **no** en el de AGPL-3.0 (34.523 B). **El tamaño habría cazado las tres.**
4. **Un control por familia, incluido el cuerpo de un `404`**, leído **antes** de cualquier veredicto.

## Patrón 161 — Una cota de igualdad EXACTA entre clases muy separadas no es un falsador: es un cero garantizado

**Caso medido (pasada 107):** `107-P2b` selló *«la tasa de celdas cuyo recuento de bytes coincide EXACTAMENTE
con la huella de OTRA familia cae en `[0,01 , 0,20]`»* y midió **0 de 649**.

**La prueba no podía disparar, y se sabe mirando la propia distribución (`107-M2`):**
- **entre familias la distancia es de KILOBYTES** — Apache-2.0 11.357 · CC-BY-4.0 18.657 · AGPL-3.0 34.523 ·
  GPL-3.0 35.149 — así que una colisión exacta es casi imposible;
- **dentro de una familia el tamaño varía ±2 B** por el salto de línea final (CC0 7.048 ×19 y 7.047 ×16;
  GPL-3.0 35.149 ×38, 35.148 ×14, 35.147 ×8), **así que la igualdad exacta ni siquiera identifica a la propia
  familia**.

**Receta:**
1. **Antes de sellar una cota, imprimir la DISTRIBUCIÓN del estadístico sobre el corpus.** Si las clases distan
   órdenes de magnitud, **la igualdad exacta es la prueba equivocada**; úsese **pertenencia a un cúmulo ±ε**.
2. **Una huella canónica se deriva de la MODA de muchas mediciones, no de una.** La huella `GPL-3.0 = 32.607 B`
   que esta KB arrastraba salía de **un solo fichero** y su propio corpus la contradice por **2.542 B**.
3. **Un falsador que no puede dispararse es `89-P1` de `retail` con otro disfraz: la cota se cumple o se refuta
   sin medir nada.**

## Patrón 162 — Ni la línea ni la CELDA ligan un valor a una entidad: la unidad que liga es el FICHERO

**La escalera completa, medida en tres pasadas de esta KB:**
- `Patrón 155` (pasada 105): **una fila de prosa no es un registro** — no ligar bytes y huella por posición.
- `106-D6` (pasada 106): **una etiqueta de licencia en la misma LÍNEA que un slug no está ligada a ese slug** —
  14 de 17 filas acusadas ya eran correctas.
- **`107-D3` (esta pasada): la CELDA tampoco liga.** El sobre de la 107 ordenó *«sólo la CELDA, nunca la
  línea»* como corrección de `106-D6`, **y la celda arrastra el mismo defecto**: una sola celda nombra
  `LICENSE-MIT 1.061 B` **y** `LICENSE-APACHE 11.334 B`. De las 61 celdas marcadas, **9 son multi-fichero** y
  **21 declaran la anomalía en su propio texto**.

🔑 **La regla general, y es la tercera vez que esta KB la aprende un nivel más abajo: el contenedor tipográfico
—fichero `.md`, línea, celda— NO es la unidad semántica. La unidad que liga un recuento de bytes, un sha y una
familia es EL FICHERO DE CONCESIÓN, identificado por su ruta.**

**Receta:**
1. Ligar siempre **(ruta de fichero) → (bytes, sha, familia)**, nunca **(celda) → (familia)**.
2. **Antes de acusar, contar cuántos ficheros nombra el contenedor.** Si nombra más de uno, **no hay acusación
   posible sin abrir los ficheros**.
3. **Y leer lo que CONTIENE a la fila:** `107-M3` midió que las 21 filas «clínicas» de `repos/foundations.md`
   están las 21 justificadas por el título de su sección. **Una fila sin su sección tampoco es un registro.**
""")
