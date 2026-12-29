# Marcador — pasada 107 (`travel`)

Se puntúa **contra el sobre `compose/predictions_pasada107.md`, sellado y empujado al remoto (`0b01557`) antes
de la primera consulta, API, `ls-remote` y byte de `raw`.** Nada se re-sella aquí: lo que no se selló se declara
como MEDIDA (`107-M1`…`107-M5`) y no se cobra.

## Marcador

| id | bar sellado | medido | veredicto |
|---|---|---|---|
| **`107-P1a`** 🥇 | **≥ 0,30** de las 670 (≥ 201) | **0,4851** (325) | ✅ **ACIERTO, y no regalado** (la capa sola da 0,1582) |
| **`107-P1b`** | ≤ 0,1875 de FP sobre `N_107` | **0,0000** (0 de 60) | ⚠️ **ACIERTO VACÍO — ver abajo** |
| **`107-P1c`** | GATE obligación 132, en código | **cero tokens compartidos** | ✅ GATE PASA |
| **`107-P2a`** | — (MEDIDA, no se cobra) | **649 celdas** | ⚪ no se cobra |
| **`107-P2b`** 🥇 | tasa dura en **[0,01 , 0,20]** | **0,0000** (0 de 649) | 🔴 **REFUTADA por el lado BAJO — y el falsador no podía disparar** |
| **`107-P3a`** | ≥ 0,50 de 14 (≥ 7) | **0,2143** (3) | 🔴 **REFUTADA** |
| **`107-P3b`** | **[0,07 , 0,50]** (1 a 7) | **0,7857** (11) | 🔴 **REFUTADA por el lado ALTO** |
| **`107-P4a`** | **[0,006 , 0,05]** de 824 (5 a 41) | **0** de 824 | 🔴 **REFUTADA por el lado BAJO — la premisa era falsa** |
| **`107-P5a`** | 4 consultas regionales → **0** repos | **0** | ✅ ACIERTO (8.ª consecutiva) |
| **`107-P5b`** | ≥ 2 nuevos, de dominio, licencia del FICHERO | **0** | 🔴 **REFUTADA** |
| **`107-P5c`** | ≥ 1 región da prensa y ningún repo | **las 4** | ⚠️ **VACÍA — declarada vacía EN EL SOBRE.** No se cobra |

**Recuento: 2 ACIERTO · 4 REFUTADAS · 1 ACIERTO vacío · 1 GATE · 1 MEDIDA · 1 VACÍA declarada.**

🔑 **Y 2-de-6 es, para esta KB, un BUEN resultado — mejor que el 6-de-11 de la 106.** Las cuatro refutaciones
son informativas y **tres de ellas cierran su nominación con un número**: la guardia de bytes mide cero y se
explica por qué; el lector multi-fichero descubre que la forma real del doble reparto es **un solo fichero**; y
la nominación 4 **resulta falsa en su premisa**. 🔴 **El único acierto sin contenido es `107-P1b`, y es mío.**

## El acierto que no vale, dicho en vez de cobrado

**`107-P1b` — ACIERTO VACÍO, y estrena la obligación 134.** Sellé *«FP del compuesto sobre `N_107` ≤ 0,1875»* y
medí **0 de 60**. **El gate de la obligación 132 pasó limpio**: las dos agujas que construyen `N_107`
(`Business Source License`, `Elastic License 2.0`) comparten **cero** tokens con `VOCAB_PLANO`, verificado en
código. **La clase negativa ES independiente del instrumento.**
🔴 **Y aun así no mide nada: es TRIVIALMENTE SEPARABLE.** Una clase construida con agujas de *familia de
licencia* devuelve repositorios que **no contienen ni una palabra del vertical** —*fraud OS*, *endpoint
detection*, *MES de manufactura*—, de modo que el clasificador por capa **no dispara porque no hay nada sobre lo
que disparar.** 🔑 **La 106 descubrió que una clase negativa debe ser INDEPENDIENTE; la 107 descubre que además
debe ser DIFÍCIL, y que la obligación 132 por sí sola no lo garantiza.** ⇒ **obligación 134** y nominación 2
de la 108: la clase negativa que sirve son **las fichas de marketing** (32 de 34 auditadas por la 106), que
**sí** llevan vocabulario de viaje y **no** son artefactos.

## Lo que cada rojo enseñó

- **`107-P2b`** — **refutada por el lado bajo, y lo refutado es MI PRUEBA, no el corpus.** `107-M2` midió la
  huella empírica: **las familias distan kilobytes** (Apache 11.357 · CC-BY 18.657 · AGPL 34.523 · GPL-3.0
  35.149) **y dentro de una familia el tamaño varía ±2 B** por el salto de línea final. **Una igualdad exacta
  entre familias es estructuralmente casi imposible: la cota se cumplía o se refutaba sin medir nada.**
  Familia de `89-P1` de `retail`. ⇒ `Patrón 161`. 🔴 **Y de regalo, un dato que la KB llevaba mal: la huella
  `GPL-3.0 = 32.607 B` que sellé sale de UN fichero y las 103 celdas del propio corpus dan moda 35.149 B
  (2.542 B de discrepancia).** Las otras cuatro huellas selladas sí coinciden.
- **`107-P3a` / `107-P3b`** — **las dos mitades refutadas, y juntas describen la forma real.** Sólo **3 de 14**
  tienen dos ficheros alcanzables; **11 de 14 reparten DENTRO de un solo fichero**: `swlines/CIFReader`
  (`LICENCE` 32.607 B, *«all files with exception of those listed below»*), `0lucamarangon-qhse/green-claims-it`
  (2.082 B, en italiano), `ApertureLabsLtd/RFIDler` (`COPYING` 776 B = tabla de ruteo), `legalize-dev/legalize-eu`
  (768 B, reparto en tres). 🔑 **Sellé «dos ficheros» porque la nominación lo decía, y la nominación describía
  mal el fenómeno que ella misma había encontrado.**
- **`107-P4a`** — **refutada por el lado bajo porque la premisa de la nominación 4 era falsa.** Las 21 filas que
  el léxico clínico propone están **las 21** en secciones cuyo título declara el plano de viaje (traslado del
  paciente vivo, viajero fallecido, turismo médico electivo, certificado de vacunación, garantía de pago,
  tripulación). 🔑 **La 106 leyó las FILAS sin leer lo que las CONTIENE** — `106-D6` un nivel más arriba.
  **La KB había hecho bien el trabajo que la pasada siguiente le reprochó no haber hecho.**
- **`107-P5b`** — **refutada en 0 con el bar subido a propósito**, y el cero es el hallazgo: **los cinco
  candidatos de la prensa global ya estaban publicados aquí.** **Primera pasada en que el canal GLOBAL también
  satura.** 🔴 **Y no es agotamiento del dominio: las agujas devolvieron 34 repositorios nuevos el mismo día.**

## Mis defectos de esta pasada — siete, los siete míos

- **`107-D6`** 🥇🔴 — **EL PEOR, porque es un ARREGLO que salió peor que el defecto.** El re-lector escrito para
  corregir `107-D5` **quitó la comprobación de `%{http_code}` que el lector original SÍ tenía** y **leyó
  «404: Not Found» —14 bytes— como si fuera un fichero de concesión**, declarando «sin familia» a dos repos que
  la tienen. Familia de `106-D1` y de `89-D8` de `retail`. 🔑 **Un arreglo es código nuevo y necesita los
  controles del viejo, no menos.**
- **`107-D5`** 🥇 — **el lector de familia, derrotado TRES veces por textos que nombran otra familia**, y las
  tres veces **el campo `license` de la API acertó**: MPL-2.0→`GPL-3.0`, GPL-2.0→`GPL-3.0`, y **GPL-3.0→
  `AGPL-3.0` porque el §13 de la GPL-3.0 se titula «Use with the GNU Affero GPL»**. 🔴 **`Patrón 153` ya decía
  «resolver por ORDEN y comprobar por TAMAÑO»: lo leí antes de construir el lector y no lo apliqué.**
- **`107-D2`** 🥇 — **la guardia de bytes leía `34 523 B` como `523 B`**: este corpus escribe los millares con
  **ESPACIO** y mi regex sólo aceptaba `[.,]`. **66 veces menos y en la dirección que ACUSA: 88 celdas correctas
  marcadas.** Familia de `106-D6` y `89-D4`. **Cazado en la primera ejecución por leer las acusadas.**
- **`107-D3`** 🥇 — **la CELDA tampoco es un registro.** El sobre ordenó *«sólo la celda, nunca la línea»* como
  corrección de `106-D6`, y la celda arrastra el mismo defecto: **9 de las 61 marcadas nombran más de un
  fichero y 21 declaran la anomalía en su propio texto.** ⇒ `Patrón 162`.
- **`107-D7`** 🥇 — **`N_107` independiente y trivial.** Ver arriba. ⇒ **obligación 134**.
- **`107-D8`** 🔴 — **casi destruyo un artefacto de la pasada anterior.** La puerta de esta pasada se derivó con
  `sed` de `pasada106_puerta.py` y **siguió escribiendo en `compose/pasada106_puerta.json`**, sobrescribiendo el
  registro de la 106. **Lo cazó leer las DELECIONES de `git status` antes de commitear, no la puerta.**
  🔑 **Un instrumento derivado de otro hereda sus RUTAS DE SALIDA, y una ruta de salida heredada es una
  sobrescritura silenciosa.** Restaurado con `git checkout --` y re-apuntado antes del commit.
- **`107-D1`** 🔴 — **límite estructural de mi propio diseño, declarado AL SELLAR y confirmado al medir:** el
  canal «sección» es propiedad **del CORPUS**, así que un candidato externo no tiene sección ⇒ **el compuesto es
  filtro de RETENCIÓN y no de ADMISIÓN**, y sobre `N_107` sólo fue aplicable la mitad «capa».
- **`107-D4`** — cosmético, se dice igual: el listado de «separación entre familias» ordena por NOMBRE y no por
  valor, e imprime distancias negativas. **Ninguna cifra publicada sale mal.** Familia de `106-D2`.

## Lo que esta pasada CERRÓ

- ✅ **Nominación 1 de la 106: CERRADA en su mitad de RETENCIÓN, con artefacto** (`pasada107_retencion.json`).
  **325 de 670 = 0,4851**, contra 0,1582 de la capa sola. **Control positivo fuerte: el instrumento REPRODUCE
  exactamente el 106 de 670 que publicó la 106**, así que su veredicto es legible. 🔴 **La mitad de ADMISIÓN
  queda abierta por `107-D1` y es la nominación 1 de la 108.**
- ✅ **Nominación 2: CERRADA con resultado NEGATIVO útil y con la huella empírica publicada**
  (`pasada107_bytes_celda.json`, `pasada107_huella_empirica.json`).
- ✅ **Nominación 3: CERRADA con las dos mitades refutadas y la forma real descrita**
  (`pasada107_dos_ficheros.json`). **Y produjo la única corrección real de la pasada: `RHerAle/SkiNav` publica
  ODbL donde la KB decía CC-BY-SA-4.0** — tachada en su fila, no borrada. ⇒ `Patrón 159`.
- ✅ **Nominación 4: CERRADA refutando su premisa** (`pasada107_clinico.json`, `107-M3`).
- ✅ **Nominación 5 de la 106 (calibración): APLICADA, no sólo declarada.** **Obligación 133 estrenada y usada
  en las nueve mitades**: toda cota con denominador conocido al sellar se expresó como FRACCIÓN con su
  equivalente en unidades al lado. 🔑 **Y funcionó: las tres refutaciones de dos lados (`P2b`, `P3b`, `P4a`)
  dicen POR QUÉ LADO fallaron, que es exactamente lo que `106-P3a` no pudo decir.**
- ✅ **El puntero regional: desfase 0 en las cinco fronteras, OCTAVA pasada consecutiva**, y esta vez
  **verificado por segunda vía** (`git show HEAD:intel/market.md` re-medido fuera del insertador).
- ⬜ **El locus 7: NO cerrado, pero por primera vez con dos sujetos y un sha** — `HL7/davinci-pas` y
  `HL7/fhir-ips` comparten un fichero de **167 B, `4bbeba0e466d`**, que remite a `hl7.org/fhir/license.html`.
