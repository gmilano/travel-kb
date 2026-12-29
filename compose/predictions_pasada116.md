# Sobre de predicciones — pasada 116 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`,
ANTES del primer `git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO Y NO MAQUILLADO:** el `git clone` de `gmilano/travel-kb`
se ejecutó **primero** (sin él no se conocen las convenciones ni el fichero donde va este sello), y
el **`add_repo(access:push)` se ejecutó DESPUÉS DEL CLON Y ANTES DE ESTE SELLO**. Es la ruptura que
la 114 declaró y la 115 heredó; **se hereda y se declara igual, en vez de callarla**. Lo que se
mantiene: **ni el clon ni el `add_repo` leen un byte de dominio** — uno copia el repositorio de la
propia KB, el otro acuña credencial de empuje. **Ninguno es sonda.** Cero búsquedas, cero
`search/repositories`, cero `ls-remote`, cero `raw` antes de esta línea.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `sed -n`, `grep`,
`wc`) el marcador de la 115 con sus diez nominaciones, el sobre de la 115,
`pasada115_ruido_resultado.json`, los `*_ruido_resultado.json` de la 96 a la 115, las cabeceras y
colas de los ocho ficheros de contenido y el `rotation.json` de la flota. Se corrió **un** recuento
propio con `python3 -I`: `compose/pasada116_medida_local.py`. **Leer un artefacto no es ejecutar una
sonda.** No se ejecutó ningún instrumento heredado (`108-D2`). **Cero red antes de este sello.**

---

## 🥇🥇🥇 LA OBLIGACIÓN QUE ESTA PASADA ESTRENA, Y SALE DE UN DEFECTO DE ESTE MISMO SOBRE

⇒ **OBLIGACIÓN 143, estrenada aquí (de `116-D1`, cometido ANTES de cerrar el sobre): TODO OPERADOR
DE RECUENTO SE ANCLA EN LA ETIQUETA SEMÁNTICA DE LO QUE CUENTA, NO EN SU MARCA TIPOGRÁFICA, Y
DECLARA EL CARDINAL DE LO QUE LA MARCA ADMITE DE MÁS. Si el operador se ancla en la marca, el
sobre publica ese excedente con nombre y apellido o la medida no vale.**

Razón, y es un defecto medido en este sobre y no una intuición: mi operador de serie de ruido se
**etiquetó a sí mismo «ESTRICTO»** (`(?<![\w#])#(\d{1,4})(?![\w])`, comentado *«sólo marcado, nunca
letras»*) y devolvió **235 lecturas con máximo `#1901`**. El operador de la 115, con la misma
etiqueta, devolvió **91 lecturas con máximo `#54`**. **Mi «estricto» era más LAXO que el laxo de la
115 y aun así llevaba la etiqueta.** Si se hubiera aplicado la regla de flota tal cual
—`max(campo, máximo leído) + 1`— esta pasada habría publicado **`#1902`**, saltando **1846 ids**.

🔑 **Y el excedente no es ruido aleatorio: son CUATRO NUMERACIONES AJENAS, cada una con su dueño.**
Medido, con el contexto impreso al lado de cada acierto (obligación 141):

| Qué admitió la marca `#` de más | Ejemplos medidos | De quién es esa numeración |
|---|---|---|
| **Issues de GitHub** | `#1758`, `#896`, `#912` | del repositorio `spdx/license-list-XML`, citados por esta KB |
| **Series de ruido ABANDONADAS, citadas como advertencia** | `#238`, `#239`, `#242`, `#638` | de esta misma KB, **declaradas muertas en prosa** (`94-D3`) |
| **Falsos positivos por PREFIJO ya documentados** | `#443`, `#440` | de otra serie, ya atrapados por la 104 |
| 🔑 **CONTENIDO DEL VERTICAL, no contabilidad de la KB** | **`NAIC #632`** | **un número de ley modelo del regulador de seguros de EE.UU.** |

📌 **El cuarto es el que obliga a estrenar la obligación: `#632` no es un id mal leído, es un DATO
DEL DOMINIO que tiene exactamente la forma de un id.** Un operador anclado en la marca no puede
distinguirlos **porque la diferencia no está en la forma, está en la etiqueta**.

✅ **El operador correcto se ancla en la etiqueta y se verifica en los dos sentidos:**
`Serie de ruido #(\d+)` ⇒ **18 lecturas, máximo `#55`, cero falsos positivos**, y **`#56` NO APARECE
en ninguno de los ocho ficheros** (recuento `0`, verificado). Coincide con la serie monótona
`#38 → #55` de las pasadas 98–115, **una por pasada, sin hueco**.

⇒ **EL ID DE ESTA PASADA ES `#56`**, y se deriva de `max(campo_flota 23, máximo etiquetado 55) + 1`.
**El campo de flota miente por vigesimoctava pasada, y siempre POR DEBAJO (33 ids).**
⇒ se propondrá como `Patrón 203`.

---

## Denominadores conocidos AL SELLAR (obligación 133), todos RE-DERIVADOS aquí (obligación 116)

| Denominador | Valor al sellar | Fuente (artefacto o corpus, leído) | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros de contenido | **1954** (la 115 selló 1942 ⇒ **+12**) | `pasada116_medida_local.py`, regex `github\.com/<owner>/<repo>` | CORPUS |
| Los mismos en minúsculas | **1949** ⇒ **5 difieren sólo en la caja** (`114-D4`, reproducido exacto por tercera vez) | ídem | CORPUS |
| Filas de tabla que citan un slug | **4122** (la 115 selló 4082 ⇒ **+40**) | ídem | CORPUS |
| Serie de patrones | máximo **202**, **187 distintos** ⇒ el siguiente es **`Patrón 203`** | ídem, `Patr.{0,4}n\s+(\d+)` con control + y − | CORPUS |
| Serie de obligaciones | máximo **142** ⇒ la siguiente es la **143**, estrenada arriba | ídem | CORPUS |
| **TASA BASE de «una aguja capta»** | 🔴 **9 de 43 = 20,9 %** — la 115 selló 7 de 33 = 21,2 %; **sus propios 2 de 10 la movieron a la baja** | marcadores 112–115 | ARTEFACTO |
| **CLASE MAYORITARIA sobre 10 agujas nuevas** | **«ninguna capta» ⇒ 7,91 de 10** | derivado de la fila anterior | ARTEFACTO |
| Aciertos de `total_count ≤ 100` fuera de muestra | **5 de 10** (CERRADO, `Patrón 198`) | marcador 114 | ARTEFACTO |
| Aciertos de `largo ≥ 5` fuera de muestra | **5 de 10** (empate, CERRADO) | marcador 115 | ARTEFACTO |
| Aciertos de «organización con cuenta propia» | **8 de 10 = EMPATE con la mayoritaria** (CERRADO) | marcador 115 | ARTEFACTO |
| Sin concesión en 52 rutas, medido sobre 150 | **28,7 %** — y `115-D3`: **contar por RUTA infla 51×** | marcador 115 | ARTEFACTO |
| Discrepancias API/fichero de la 115 | **2 de 11, las dos RESTRICTIVAS** (`NOASSERTION` sobre MIT y Apache-2.0 enteros) | marcador 115 | ARTEFACTO |
| **Máximo volumen de filas ya medido** (denominador de la **obligación 142**) | **44** (pasada 113); 115 publicó **22** slugs nuevos | marcadores 112–115 | ARTEFACTO |
| Consultas regionales que devuelven repo nuevo verificado | **0**, **quince pasadas consecutivas** | `verticals/solutions.md`, cola | ARTEFACTO |
| Parsers MIT de SSIM ya identificados con concesión LEÍDA | **5** (`sthonnard`, `Avionworx`, `wcagreen`, `skhrvg`, `ezzaze`) | `repos/foundations.md`, cola | ARTEFACTO |

---

## LAS COTAS SELLADAS

### `116-P1` — nominación 1 de la 115: ¿el estrato que CABE ENTERO en una sonda predice pertenencia?

**Regla a probar:** *«la sonda devuelve el estrato ENTERO»* ⇒ `total_count ≤ per_page (30)`.
**Conjunto:** **10 agujas nuevas** del vertical, no sondeadas por las pasadas 111–115.

- **`116-P1a` (obligación 140 — CONTROL NEGATIVO DEL OPERADOR, se ejecuta ANTES de leer el dato):**
  existe y se construirá **un caso donde el operador DEBE devolver el valor que falsa la cota**: una
  aguja con `total_count > 30` que SÍ capta. Si el operador no puede devolver «la regla falla», la
  cota es **NO PUNTUABLE** y así se declarará.
- **`116-P1b` (obligaciones 136/139 — TASA BASE Y MARGEN):** la clase mayoritaria sobre el mismo
  conjunto es **«ninguna capta» = 7,91 de 10 ⇒ 8**. **Margen exigido ⇒ la cota se sella en `≥ 9 de
  10`.** Un **8 de 10 es EMPATE y se puntuará REFUTADA**, como se hizo con los tres predictores
  anteriores (`Patrón 198`).
- **`116-P1c` (`Patrón 193`, declarado por anticipado):** **se publicará el `total_count` de cada
  aguja junto a su veredicto.** Un estrato de 2 da una «precisión» que no es una precisión; si la
  regla acierta sólo sobre estratos de cardinal ≤ 3, **se declarará VACÍA aunque el número salga.**

### `116-P2` — nominación 4 de la 115: la fila que la API haría descartar

**Pregunta:** sobre slugs cuyo `license.spdx_id` es `NOASSERTION`, ¿qué fracción publica un fichero
de concesión que SÍ resuelve a una familia **permisiva** (MIT / Apache-2.0 / BSD / ISC)?

- **Cota sellada: `≥ 40 %`.** **Tasa base declarada: desconocida de frente, pero las 2 únicas
  discrepancias medidas (la 115) fueron las dos en dirección permisiva ⇒ 2 de 2 = 100 % sobre un
  denominador de 2.** 🔴 **Por obligación 142 se declara el margen: la cota `≥ 40 %` está POR DEBAJO
  de la única medida previa (100 % sobre n=2), así que NO se cobrará como acierto de volumen; se
  cobra como cota de FRACCIÓN sobre un denominador nuevo y ≥ 10.** Si el denominador puntuable queda
  **< 10**, la cota es **NO PUNTUABLE** y se dirá.
- **`116-P2a`:** la concesión se lee **del fichero**, nunca del badge ni del campo de la API
  (`Patrón 173` y toda la línea de esta KB). Se publicará **ruta y bytes** de cada fichero leído.

### `116-P3` — el canal obligado, decimosexta pasada

**Cota sellada: las 4 consultas REGIONALES devuelven `0` repositorios nuevos verificados**
(decimosexta consecutiva). **Tasa base: 15 de 15 ⇒ la cota NO tiene margen sobre la mayoritaria y
se declara, por obligación 139/142, NO PUNTUABLE COMO ACIERTO.** Se mide igual, porque **un hueco
declarado es información y el silencio se parece demasiado a la cobertura**; pero no se cobrará.

- **`116-P3a` — la mitad que SÍ es puntuable:** las consultas **GLOBALES** devuelven **≥ 1**
  repositorio nuevo verificado del vertical. En `retail` la mitad global **no** estaba agotada
  cuando la regional sí; **en `travel` esto no se ha medido por separado nunca.** Margen: la
  mayoritaria regional (0) **no** gobierna este conjunto. 🔴 **Un repo que llegue por una consulta
  de viaje pero NO sea de viaje NO cuenta y no se escribirá en las tablas: padding con concesión
  verificada sigue siendo padding** (lección de `retail` 89-P5, importada explícitamente).

### `116-P4` — nominación 2 de la 115: el hueco SSIM/EDIFACT → NDC, convertido en entregable

**Mitad sin red (los 5 repos ya están identificados con su concesión leída):** se publicará qué
cubre cada parser MIT de SSIM.

- **Cota sellada: de los 5 parsers, `≥ 3` declaran explícitamente el CAPÍTULO o los TIPOS DE
  REGISTRO de SSIM que leen** (capítulo 7, registros 1/2/3/4/5), **leído de su README o de su
  código, no inferido del nombre.**
- **`116-P4a`: CERO de los 5 emite NDC.** Tasa base: la 115 midió **0 conversores en 26
  candidatos**; **margen negativo ⇒ NO PUNTUABLE**, se declara y no se cobra. Se mide para dejarlo
  **con ruta y línea**, que es lo que convierte el hueco en propuesta.

### `116-P5` — el puntero regional y la higiene de `intel/market.md`

**Cota sellada: desfase CERO**, verificado **contra `git show HEAD:intel/market.md`** —el fichero
ANTES de tocarlo— y **no contra mi propio fichero a medio escribir** (`115-D7`, que habría acusado a
la 114 de un desfase que no cometió). **Racha honesta en juego: 15 ⇒ 16.**

- **`116-P5a` (de `115-D8`):** tras el append, `intel/market.md` tendrá **exactamente UNA** cabecera
  `## Opportunities by region` y **cuatro** `###` (North America, EMEA, APAC, LATAM), **sin
  `### Global`**. **Medido al sellar: 1 cabecera y 4 regiones, una cada una.** Se **re-contará con
  regex después de escribir**, no se afirmará de palabra.

---

## Lo que esta pasada NO promete (declarado, no prometido)

- **Nominación 6 de la 115 (estrato `wallet`, 0 de 17): TERCERA pasada sin medir.** Sigue siendo la
  mejor nominación sin tocar. **Declarada, no prometida.**
- **Nominación 7 (ceguera de la API sobre los 236 de `99-M3`): decimonovena pasada sin medir.**
- **Nominación 5 (petición de concesión por escrito a Theoremus): NO se ejecuta** — esta pasada no
  escribe a terceros. La mitad sin red (qué cubre EUPL-1.2 para un entregable propietario) **sí** se
  deja razonada.
- 🔴 **`*.europa.eu` (decimotercera pasada), `camara.leg.br`, `senado.leg.br` y
  `www.phocuswright.com`: bloqueo de ENTORNO, no de código. Decisión del dueño.**
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA CUARTA pasada sin concesión.**

**Este sello NO será anotado.** `git diff` sobre `compose/predictions_pasada116.md` entre su commit
y `HEAD` debe salir **vacío**.
