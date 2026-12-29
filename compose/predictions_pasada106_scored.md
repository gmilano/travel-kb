# Marcador — pasada 106 (`travel`)

Se puntúa **contra el sobre `compose/predictions_pasada106.md`, sellado y empujado al remoto (`b8837d5`) antes
de la primera consulta, API, `ls-remote` y byte de `raw`.** Nada se re-sella aquí: lo que no se selló se declara
como MEDIDA (`106-M2`, `106-M3`) y no se cobra.

## Marcador

| id | bar sellado | medido | veredicto |
|---|---|---|---|
| **`106-P1a`** | ≥ 25 slugs con etiqueta CC | **77** | ⚠️ **VACÍA — declarada vacía EN EL SOBRE, antes de medir.** No se cobra |
| **`106-P1b`** 🥇 | **≥ 0,33** cambian de familia | **0,0299** (2 de 67) | 🔴 **REFUTADA por un orden de magnitud** |
| **`106-P1c`** | ≥ 1 fila CC resulta NO COMERCIAL | **7 leídas NC, 0 NUEVAS** | ⚠️ **ACIERTO LITERAL Y VACÍO** (ver abajo) |
| **`106-P1d`** | ≥ 1 sin concesión legible | **10** | ✅ ACIERTO |
| **`106-P2a`** | **≥ 34** de 86 por corte de owner | **34** | ✅ **ACIERTO EXACTO, no regalado** |
| **`106-P2b`** 🥇 | owner tira menos real que el piso | 34 vs **41** | ⚠️ **ACIERTO CIRCULAR** (ver abajo) |
| **`106-P3a`** | no nulo y clase **DECENAS (10–99)** | **106** | 🔴 **REFUTADA por el lado ALTO** |
| **`106-P3b`** | ≤ 16 FP sobre `C_86` | **39** | 🔴 **REFUTADA — y lo refutado es el CANAL** |
| **`106-P4a`** | 4 consultas regionales → **0** repos | **0** | ✅ ACIERTO |
| **`106-P4b`** | globales → ≥ 1 repo nuevo con licencia leída | **5** (6 con la rechazada) | ✅ ACIERTO |
| **`106-P4c`** | ≥ 1 región da prensa y **ningún** repo | **las 4** | ✅ ACIERTO |

**Recuento: 6 ACIERTO · 3 REFUTADAS · 1 VACÍA declarada · 1 ACIERTO literal y vacío.**
🔑 **Y 6-de-11 NO es un buen resultado aquí, porque dos de los seis no miden nada: `106-P1c` acertó sin
descubrir y `106-P2b` acertó contra un juez circular. El valor de esta pasada está ENTERO en las tres
refutaciones y en los dos defectos que las produjeron.**

## Lo que cada rojo enseñó

- **`106-P1b`** — **la nominación que tres pasadas rankearon 🥇🥇🥇 mide 2 de 67.** El instrumento imprimió
  **0,3433 → ACIERTO** y la cifra era de un instrumento roto: **`106-D5`** (orden de los *replaces*) la bajó a
  **0,1343**, y **`106-D6`** (abrir las 17 filas) a **0,0299**. **De las 17 filas que acusé, 14 ya eran
  CORRECTAS y más precisas que mi lector.** 🔑 **El corpus estaba mejor de lo que la nominación suponía y el
  instrumento peor de lo que yo supuse.**
- **`106-P3a`** — **refutada por el lado alto, y la interpretación que le até era falsa.** Sellé que *«≥ 100
  significa que no es un filtro sino un pase libre»*; **106 sobre 670 es el 15,8 %, que no es un pase libre.**
  **Sellar una CLASE con borde superior 99 contra un denominador de 670 fue un error de calibración mío.** El
  veredicto se respeta tal como se selló; **la lectura se retira.** ⇒ nominación 5 de la 107.
- **`106-P3b`** — **tres de las cuatro agujas que construyeron la clase negativa son vocabulario literal de la
  capa que se estaba probando.** Sobre la única limpia: **1 de 22, y 0 de 22 quitando los reales — por debajo
  del bar.** ⇒ **obligación 132** y `Patrón 157`.

## Los dos aciertos que no valen, dichos en vez de cobrados

- **`106-P1c` — ACIERTO LITERAL Y VACÍO.** Sellé *«≥ 1 fila publicada con familia CC resulta NO COMERCIAL»*.
  **Siete filas leyeron NC** ⇒ el falsador no se cumplió. **Pero las siete YA estaban publicadas como NC por la
  KB** (`WorldHealthOrganization/smart-icvp`, `bsilva0x87/x-plane-12`, `gadec-uk/departures-board`,
  `szilrdmate/voyagio`, `tbsalling/aismessages`, `not-a-bank/open-banking-tracker-data`, y
  `apljacob/travel-agent`, que fue el hallazgo de la 105). **Descubrimientos nuevos: CERO.**
  🔴 **Es `104-D5` otra vez —un bar que la realidad cumple sola— y esta vez lo sellé yo, en el mismo sobre cuyo
  párrafo de apertura declaraba que el bar regalado era la deuda de tres pasadas.** **Cuarta pasada consecutiva.**
- **`106-P2b` — ACIERTO CIRCULAR.** El corte por owner tira **34** «reales» y el mejor piso de estrellas **41**,
  así que el falsador no se cumplió. **Pero el juez de «inventario real» es `pertenece()`, el mismo filtro que la
  nominación 2 existe para reemplazar.** Al leer los 34 (`106-M2`): **32 son fichas de marketing y 2 son
  artefactos reales** ⇒ **lo tirado de verdad son 2, no 34, y la precisión contra el filler es 0,9412.**
  🔑 **El acierto es correcto y su número es inútil; la medida que sirve no estaba sellada.**

## Mis defectos de esta pasada

- **`106-D1`** 🔴 — **la obligación 130 pasó VACUAMENTE en su primera ejecución**: leía el conjunto B de
  `pasada105_falso_negativo.json`, **que guarda cifras y no items**, así que `|B| = 0` y `DISJUNTOS: true` salió
  en **dos de las tres parejas**. **La obligación que existe para que un solapamiento no pase inadvertido pasó
  porque un lado estaba vacío.** Arreglado **antes de sellar**: B re-derivado del fichero vivo, **control
  positivo** en la propia obligación y campo `VEREDICTO_LEGIBLE`. ⇒ **obligación 131.**
  **Y al medirlo de verdad: `A_CC ∩ B_824 = 57`, NO disjuntos** — es decir, el diseño que el sello iba a usar
  era inválido y no se habría sabido.
- **`106-D5`** 🥇🔴 — **el bar se cumplió por el ORDEN de mis reemplazos.** `.replace("CC-BY-","CC-BY")` antes
  de `.replace("CCBY","CC-BY")` ⇒ `CC-BY-NC` → `CC-BYNC` en un lado y `CC-BY-NC` en el otro ⇒ **6 falsos
  positivos.** 🔑 **`105-P3a` (prefijo) y `105-D8` (palabras separadas) son este mismo animal y la 105 cerró LOS
  DOS. Lo volví a cometer una pasada después, sobre la misma familia de licencias.**
- **`106-D6`** 🥇🥇 — **ligué la etiqueta CC al slug por CO-OCURRENCIA EN LA LÍNEA, y eso no es una ligadura.**
  **14 de 17 filas acusadas ya eran correctas**: publican **código Y datos** en una línea
  (`benct/iata-utils` **MIT** + CSV vendorizado CC-BY-4.0; `open-meteo/open-meteo` **AGPL-3.0** + dato de origen
  CC BY; `swlines/CIFReader` doble **dentro de un solo fichero**).
  🔴 **La sentencia estaba escrita EN MAYÚSCULAS por la pasada anterior, en `compose/patterns.md`
  (`Patrón 155`): «UNA FILA DE ESTA KB NO ES UN REGISTRO». La leí antes de construir el instrumento.**
  Familia de `105-D3`, `104-D2` y `89-D7` de `retail`. ⇒ `Patrón 156`.
- **`106-D3`** 🔴 — **usé como clase NEGATIVA un conjunto construido con el vocabulario del instrumento**, por
  confiar en que «disjunta del oro» (obligación 130) implicaba independencia. **No la implica.** ⇒ obligación 132.
- **`106-D4`** — la *docstring* de `pasada106_serie_ruido.py` decía *«campo `serie` = 44 ⇒ ID = 45»* mientras el
  código derivaba **46** correctamente, y el `print` nombraba el fichero de la 105 mientras `json.dump` escribía
  el de la 106. **Ninguna cifra publicada salió mal**, pero **un auditor que leyera la docstring o la salida en
  vez del código habría leído una derivación que no ocurrió.** Familia de `89-D8`. **Se dice en vez de
  corregirlo en silencio.**
- **`106-D2`** — el ordenador de owners imprime los owners con **1** repo en el mismo listado que los de ≥ 2
  (`manojkumarpatnaik 1`, `swedbankab 1`, `rigelito 1`). **Sólo afecta a la PRESENTACIÓN del `most_common(8)`,
  no a ningún veredicto** —el conjunto `rep` se construye con `n >= 2`— y se dice en vez de callarlo.

## Lo que esta pasada CERRÓ

- ✅ **Nominación 1 de la 105: CERRADA con artefacto y con las 17 filas auditadas una a una**
  (`pasada106_cc.json`, `pasada106_cc_auditado.json`, `pasada106_cc_filas.json`). **2 de 67 = 0,0299.**
  **Dos errores reales corregidos en su propia fila, tachados y no borrados.**
- ✅ **Nominación 5 de la 105: CERRADA y con consecuencia** (`pasada106_owner_auditado.json`). **34 de 86**,
  **precisión 0,9412 contra el filler**, **detección de `pertenece()` 0 de 32.** **El corte por owner es el
  primer filtro del estrato de artefacto y cuesta cero.**
- ✅ **El puntero regional: desfase 0 en las cinco fronteras, SÉPTIMA pasada consecutiva.** No se re-nomina.
- ⬜ **Nominación 2 de la 105: NO cerrada, pero ya NO está sin medir.** `106-P3a` dejó el reparto por capa
  (**106 de 670**) y `106-P3b` dejó escrito **por qué su clase negativa no servía**. ⇒ se re-nomina 🥇🥇🥇 con
  la clase negativa **a construir**, no a elegir.
- ⬜ **Nominación 3 (canales legislativos brasileños): NO cerrada, y por canal.** Bloqueo de entorno declarado.
