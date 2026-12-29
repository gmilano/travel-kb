# Sobre de predicciones — pasada 114 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`, ANTES
del primer `git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.**

🔴 **UNA RUPTURA CON LAS PASADAS 93–113, DECLARADA AQUÍ EN VEZ DE QUE LA DESCUBRA EL MARCADOR:** en esta
pasada **el `add_repo(access:push)` se ejecutó ANTES de este sello**, no después. Los sobres de la 93 a la
113 declaraban «sellado antes del `add_repo`» y lo cumplían. Esta pasada **no** lo cumple y no se escribe
lo contrario. **Lo que sí se mantiene: el `add_repo` no lee ni un byte de dominio** — adjunta el
repositorio al alcance de la sesión y acuña credencial de empuje; **no es sonda.** Cero búsquedas, cero
`search/repositories`, cero `ls-remote`, cero `raw` antes de esta línea. Se hereda literal la precisión de
la 93–113 sobre el clon: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él no se
conocen ni las convenciones ni el fichero donde se escribe el sello.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `sed -n`, `grep`, `wc`) el
marcador de la 113 con sus once nominaciones, el sobre de la 113, `compose/pasada113_ruido_resultado.json`,
`compose/pasada113_insercion_market_eof.json`, las cabeceras y colas de los ocho ficheros de contenido, la
serie de patrones (`grep '^## Patrón'`), el puntero regional (`grep -nE '^### (North America|EMEA|APAC|LATAM)'`)
y las claves de nivel superior de los cuatro crudos de agujas (110, 111, 112, 113). Se corrieron **dos**
recuentos propios con `python3 -I`: `compose/pasada114_medida_local.py` (denominadores de corpus + serie de
ruido) y un conteo de filas `GPL-*` en los ocho ficheros. **Leer un artefacto no es ejecutar una sonda.**
No se ejecutó ningún instrumento heredado. **Cero red y cero sondas de dominio antes de este sello.**

---

## 🥇🥇🥇 LA OBLIGACIÓN QUE ESTA PASADA ESTRENA, Y QUE YA SE COBRÓ UN DEFECTO ANTES DE CERRAR EL SOBRE

⇒ **OBLIGACIÓN 141, estrenada aquí (nominación 6 de la 113, y `113-D1`): COINCIDIR NO VALIDA. Toda
comprobación que se apoye en que dos lecturas, dos implementaciones o dos canales dan el mismo resultado
debe aseverar además sobre los RECUENTOS INTERMEDIOS de cada una — el cardinal del conjunto leído y la
procedencia de sus elementos — y esas aserciones se IMPRIMEN. Un acuerdo en el resultado final con
desacuerdo en el cardinal de entrada es un acuerdo CASUAL y se declara así.**

Razón, y es un defecto medido y no una intuición: `113-D1` corrió la mitad barata de la obligación 140
sobre **un scrape recursivo de 140 cadenas** (claves y prosa de un JSON incluidas) en vez de los **120
términos sellados**, y dio **los mismos 4 choques** que la versión correcta. **El acuerdo fue casualidad:
los cardinales de entrada eran 140 y 120 y nadie los miró.** La 140 exige que el operador PUEDA fallar;
la 141 exige que, cuando dos operadores coinciden, se vea SOBRE QUÉ coincidieron.

### 🔴 LA 141 YA SE COBRÓ UN DEFECTO EN ESTE MISMO SOBRE: `114-D1`

`compose/pasada114_medida_local.py` calcula la serie de ruido. Su primer operador buscaba el lema con
`[Ss]erie de ruido[^0-9#]{0,30}#?(\d+)` — **treinta caracteres cualesquiera entre el lema y el número, es
decir PALABRAS** — y devolvió **238**, proponiendo publicar **#239**.

🔑 **Lo que capturaba de más es, literalmente, el aviso de que no se capture:** `intel/trends.md:20026`
dice *«`94-D3` 🔧 **el máximo de la serie de ruido salió `#238` y es de una numeración ABANDONADA**
(pasada 77)»*. **Mi operador resucitó la numeración que `94-D3` declaró muerta, leyendo la frase que la
declara muerta.** También capturaba `«Serie de ruido`, línea viva **#10»` — el número de la línea, no el de
la serie.

- Operador LAXO: **102 lecturas, máximo 238** ⇒ habría publicado **#239**, saltando **185 ids**.
- Operador ESTRICTO (sólo marcado entre el lema y el `#`, nunca letras): **88 lecturas, máximo 53** ⇒
  publica **#54**, que es lo correcto.
- **Desacuerdo de cardinal: 14 lecturas.**
- 🔑 **Lo atrapó una ASERCIÓN sobre el valor esperado (`assert serie == 54`), no una revisión a ojo.** Sin
  la aserción, `#239` se publica y parece un dato.

⇒ se propondrá como `Patrón 189`. **Y el corolario operativo, que es el que vale: una KB que documenta sus
numeraciones abandonadas EN PROSA se las re-inyecta a sí misma en cuanto un operador lee prosa.**

---

## Denominadores conocidos AL SELLAR (obligación 133), todos a RE-DERIVAR (obligación 116)

| Denominador | Valor al sellar | Fuente (artefacto o corpus, leído) | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros de contenido | **1910** (la 113 selló 1885 ⇒ **+25**) | `pasada114_medida_local.py`, regex `github\.com/<owner>/<repo>` | CORPUS |
| Filas de tabla que citan un slug | **4027** (la 113 selló 3999 ⇒ **+28**) | ídem | CORPUS |
| Slugs publicados como `GPL-*` (ni `AGPL`, ni `LGPL`) | **104** | conteo propio `python3 -I` sobre los 8 ficheros | CORPUS |
| Agujas sondeadas por la 110 / 111 / 112 / 113 | **3 / 14 / 11 / 12 = 40** | los cuatro `*_crudo.json` y `*_ruido_resultado.json` | ARTEFACTO |
| Agujas pasadas que SUPERARON el 50 % de precisión | **3 de 11** (112) y **2 de 12** (113) ⇒ **5 de 23 = 21,7 %** | marcadores 112 y 113, `113-D2` | ARTEFACTO |
| **TASA BASE de «una aguja capta»** | **21,7 %** ⇒ la clase mayoritaria es **«NO capta»** | derivado de la fila anterior | ARTEFACTO |
| Recall de aguja desnuda sobre miembros ya publicados | **0 de 25 (0,0 %)** en 4 agujas | marcador 113, `Patrón 185` | ARTEFACTO |
| Repositorios con concesión leída por la 113 | **44**, de los cuales **22** no conceden nada | marcador 113 | ARTEFACTO |
| Disyunciones de licencia halladas por la 113 | **0 de 44** (la 112 halló 1 de 40) | marcador 113 | ARTEFACTO |
| Denominadores de corpus con origen INEQUÍVOCO | **300 de 373 (80,4 %)** | `compose/patterns.md` (cola), `113-P5a` | ARTEFACTO |
| Serie de ruido de la 113 | **53** (y máximo LOCAL leído HOY, operador ESTRICTO = **53**) ⇒ **la 114 publica #54** | `pasada113_ruido_resultado.json` + `114-D1` | ARTEFACTO |
| Último `## Patrón N` publicado | **188** (173 cabeceras numeradas) ⇒ la 114 abre en **189** | `grep '^## Patrón' compose/patterns.md` | CORPUS |
| Puntero regional de las 5 fronteras | **562 · 4361 · 9077 · 13297 · 17959** — **verificado exacto al leer** | `pasada113_insercion_market_eof.json: puntero_114` | **CORPUS, CADUCABLE** |

Reglas de sellado vigentes: **(53, reconfirmada 79–113) SE SELLAN FORMAS, NO CIFRAS**; **(133)** cota como
**FRACCIÓN** si el denominador se conoce al sellar, **clase de DOS LADOS** si no — **y la regla y la cota
deben ser COMPATIBLES (`113-D2`)**. **(114)** prohibido predecir sondas heredadas: se EJECUTAN.
**(`3049-R8`)** séllense predicciones PARTIBLES. **(`retail` `65-R8`)** un falsador debe ser la NEGACIÓN
LÓGICA de su predicción. **(110)** toda comparación de filtros exige las DOS direcciones. **(82)** lo que no
se alcanza no existe o es privado, y se dice. **(124)** el id de ruido sale del ARTEFACTO anterior y del
máximo local **MEDIDO ANTES DE ESCRIBIR** (`112-D6`), nunca del campo de `rotation.json` (**`travel: 23`,
TREINTA ids por debajo de 53**). **(116)** el denominador se RE-DERIVA, con su FILTRO y no con su NOMBRE.
**(132/134/135)** clase negativa independiente, DIFÍCIL y con etiquetas ajenas. **(136)** toda cota con su
TASA BASE. **(137)** y con la de LA OTRA DIRECCIÓN, denominador ≥ 10. **(138)** y la validación en una clase
que NO sea la de afinado. **(139)** y con el MARGEN declarado; margen ≤ 0 ⇒ NO PUNTUABLE. **(140)** y con un
CONTROL NEGATIVO DEL OPERADOR ejecutado antes de leer el dato. **(141, NUEVA)** y con los RECUENTOS
INTERMEDIOS aseverados e impresos cuando la comprobación se apoye en una coincidencia.
🔴 **(`108-D2`)** los instrumentos de pasadas anteriores son artefactos SELLADOS: se leen, no se reescriben
ni un byte.

---

## `114-P1` — `total_count` COMO PREDICTOR, FUERA DE MUESTRA (nominación 1, 🥇🥇🥇)

La 113 ajustó **en muestra** el umbral `total_count ≤ 100` (11 de 12) y **no lo cobró**, precisamente
porque la 109 publicó `FN 0,0000` en muestra y la 110 midió **`0,8125` fuera**. Esta pasada lo mide sobre
**diez agujas de artefacto NUNCA SONDEADAS**, **30 fichas cada una = 300 fichas**.

**Las diez agujas, selladas aquí con su `largo` A PRIORI** (el `largo` se conoce sin red; el `total_count`
y la precisión de dominio NO):

| Aguja | Qué es | `largo` | ¿`largo ≥ 5` predice que capta? |
|---|---|---|---|
| `ONE Record` | norma de datos de carga aérea de IATA | 10 | **SÍ** |
| `DATEX` | DATEX II del CEN, datos de tráfico vial | 5 | **SÍ** |
| `IFOPT` | Identification of Fixed Objects in Public Transport | 5 | **SÍ** |
| `HAFAS` | motor de horarios de HaCon (el backend de media Europa) | 5 | **SÍ** |
| `ATPCO` | Airline Tariff Publishing Company (el publicador de tarifas) | 5 | **SÍ** |
| `AIDX` | Aviation Information Data Exchange (XML de vuelo aeroportuario) | 4 | no |
| `TOMP` | Transport Operator / MaaS Provider API | 4 | no |
| `HTNG` | Hospitality Technology Next Generation | 4 | no |
| `MDS` | Mobility Data Specification (micromovilidad) | 3 | no |
| `VDV` | interfaces VDV-451/452 del transporte alemán | 3 | no |

🔴 **La disjunción con las 40 agujas ya sondeadas (110+111+112+113) se comprueba EN CÓDIGO y se imprime el
cardinal de la intersección ANTES de medir** (obligación 138 + mitad barata de la 140). **`VDV` no es
`VDS`** — la 113 sondeó `VDS` (Visible Digital Seal de la OACI); `VDV` es el consorcio alemán. Si la
comprobación hallara cualquier solape, esa aguja sale del denominador **antes** de medir.

**`114-P1a` — exactitud del clasificador.** *Cota: `total_count ≤ 100` clasifica correctamente **≥ 8 de
las 10** agujas (es decir, predice «capta» ⇔ la precisión de dominio supera 0,50 sobre 30 fichas).*
**TASA BASE (136): 21,7 %** de agujas captan ⇒ esperadas **2,2 de 10**.
🔴 **TASA BASE DE LA OTRA DIRECCIÓN (137), y es la que mata la cota: la CLASE MAYORITARIA («ninguna
capta») acierta por construcción `10 − (las que capten)`, esperado 7,8 de 10, denominador 23 ≥ 10.**
**MARGEN (139) de `114-P1a` sobre la clase mayoritaria: +0,2 aciertos ⇒ PRÁCTICAMENTE CERO ⇒ `114-P1a` se
declara NO PUNTUABLE POR SÍ SOLA.** Se ejecuta y se publica como medida; **no se cobra.**
**FALSADOR: ≤ 7 de 10.**

**`114-P1c` — LA COTA HONESTA, y la única que esta pasada cobra de `114-P1`.** *Cota: sobre esas mismas
10 agujas, `total_count ≤ 100` acierta **ESTRICTAMENTE MÁS** que la clase mayoritaria «ninguna capta»,
medidas las dos sobre el MISMO conjunto.*
**TASA BASE: la clase mayoritaria, medida sobre las mismas 10.** **MARGEN: ≥ +1 acierto.** ✅ **PUNTUABLE.**
**FALSADOR (negación lógica): la clase mayoritaria acierta igual o más que `total_count ≤ 100`.**
🔑 **Ésta es la pregunta que la nominación 1 quería hacer y que `114-P1a` no hacía: un umbral que no bate a
«di siempre que no» no es un predictor, por mucho 11 de 12 en muestra que tenga.**

**`114-P1b` — contra el criterio rival ya medido.** *Cota: `total_count ≤ 100` acierta **estrictamente
más** que `largo ≥ 5` sobre las mismas 10.*
**TASA BASE: en la 113 el `largo` GANÓ (6 de 8 contra 2 de 8)** — el confundido declarado resultó ser el
mecanismo. **MARGEN: ≥ +1 acierto sobre un rival que va ganando 1-0.** ✅ **PUNTUABLE.**
**FALSADOR: `largo ≥ 5` acierta igual o más.**

**`114-P1d` — qué trae en filas.** *Clase de DOS LADOS (133): la sonda aporta **≥ 8 filas NUEVAS**
publicables con la concesión **LEÍDA DEL FICHERO**, slugs que no están hoy entre los **1910** del corpus.*
**TASA BASE: la 113 publicó 44 filas con 12 agujas; la 112, 26 con 3.** **FALSADOR: ≤ 7 filas nuevas.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `114-P1` (obligación 140), ejecutado e impreso ANTES de leer nada

El operador es *«clasificar una aguja como captadora si `total_count ≤ 100`, y contar aciertos contra la
precisión de dominio sobre 30 fichas»*. Se le pasan, **antes** de descargar las 300 fichas nuevas, **las
fichas YA ETIQUETADAS de la 113** (`pasada113_agujas12_crudo.json`, etiquetas que **no escribió** este
instrumento — obligación 135):
- **CONTROL NEGATIVO (el operador DEBE poder devolver el valor que falsa):** debe exhibirse **al menos una
  aguja de la 113 que el umbral clasifique MAL**. Si el umbral acertara 12 de 12 sobre su propia muestra de
  ajuste, el operador no puede errar y `114-P1a/b/c` se declaran **NO MEDIBLES**.
- **CONTROL POSITIVO (`89-D2` de `retail`):** el umbral debe reproducir el **11 de 12 en muestra** que la
  113 midió. Si no lo reproduce, el operador no es el de la 113 y la comparación fuera de muestra no
  significa nada.
- 🔴 **OBLIGACIÓN 141 aplicada:** se imprimen los **recuentos intermedios** por aguja — `total_count`,
  positivos de dominio sobre 30, veredicto de cada uno de los **tres** clasificadores — y **no sólo los tres
  totales.** Si dos clasificadores empatan en el total, se imprime **en qué agujas discrepan**.

---

## `114-P2` — EL RECALL DE TODA AGUJA PASADA CONTRA EL CORPUS (nominación 2, 🥇🥇🥇). CERO RED

`Patrón 185`: la 113 midió 4 agujas y halló que su propia aguja desnuda devolvía **0 de 25** miembros que
esta KB **ya publica**. 🔑 **Si la cifra agregada se parece a ese 0 de 25, entonces cada conclusión de
«saturación» de esta KB mide la RECUPERACIÓN del canal y no la existencia del estrato.**

**`114-P2a`** *Clase de DOS LADOS (133: el denominador —miembros del corpus atribuibles al estrato de cada
aguja— no se conoce al sellar): agregando las **14** agujas de la 111 y las **11** de la 112 sobre los
crudos YA GUARDADOS, el recall de miembros del corpus es **≤ 20 %**.*
**TASA BASE: 0 de 25 (0,0 %) sobre las 4 agujas de la 113.** **FALSADOR: recall > 20 %.**

**`114-P2b` — dónde SÍ funciona el canal, que es lo accionable.** *Clase de DOS LADOS: **al menos una** de
las 25 agujas tiene recall **> 50 %**.* **FALSADOR: ninguna pasa del 50 %.**
🔑 **Las dos mitades se puntúan por separado (`3049-R8`): un recall agregado bajo CON una aguja que
funciona es un resultado distinto de un recall bajo uniforme, y sólo el segundo condena el canal.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `114-P2` (obligación 140)

El operador es *«¿está el slug X entre las fichas que devolvió la aguja Y?»*. **CONTROL NEGATIVO:** un slug
**fabricado** que no existe en ningún crudo **DEBE** devolver 0 en las 25 agujas. **CONTROL POSITIVO:** un
slug que esta KB publicó **citando explícitamente la aguja por la que entró** (la 112 dejó
`li0ard/vds` entrando por `emrtd`) **DEBE** devolver ≥ 1 en esa aguja. **Si el positivo no fira, el
operador no sabe leer los crudos y el 0 agregado sería un 0 del LECTOR, no del canal** — que es exactamente
la confusión que `113-D5` dejó abierta.
- 🔴 **OBLIGACIÓN 141:** se imprime, por aguja, el **cardinal de fichas del crudo** y el **cardinal de
  miembros del corpus atribuidos al estrato**. Un recall de 0 con denominador 0 **no es un recall**.

---

## `114-P3` — RE-BARRER LA CONCESIÓN CON LA LISTA AMPLIADA (nominación 4). `Patrón 187`

`113-D3`: `COPYING.LESSER` estaba fuera del barrido de 22 nombres y esta KB publicó **`GPL-3.0` donde la
concesión es `LGPL-3.0`** (`marcplouhinec/opentravelmate`). **La dirección del error es RESTRICTIVA: la
corrección LIBERA.** El corpus publica hoy **104 slugs** como `GPL-*` (ni `AGPL`, ni `LGPL`).

**`114-P3a`** *Cota como FRACCIÓN (133, denominador conocido): sobre una muestra de **≥ 30 de los 104**
slugs `GPL-*`, barriendo `COPYING.LESSER`, `COPYING.LIB`, `LICENSE.LESSER`, `LICENSE.LGPL` y `COPYING.LGPL`
además de los 22 nombres, **≥ 10 %** resultan ser en realidad `LGPL-*`.*
**TASA BASE: 1 de 1 hallada por la 113 al tropezarse con ella** — una tasa base de muestra 1, que **no es
una tasa base**; por eso la cota se sella sobre el 10 % y no sobre «al menos 1».
**TASA BASE DE LA OTRA DIRECCIÓN (137): de los 44 repositorios que la 113 leyó entera, 43 NO escondían una
segunda familia** (97,7 %), denominador 44 ≥ 10. ✅ **MARGEN: +10 puntos sobre una base indistinguible de
cero.** ✅ **PUNTUABLE.** **FALSADOR: < 10 % de la muestra.**

**`114-P3b` — la dirección, que es lo que tiene efecto legal.** *Cota: **todas** las correcciones halladas
van en la dirección que LIBERA (de más restrictivo a menos), ninguna al revés.*
**FALSADOR (negación lógica): al menos una corrección RESTRINGE** — un slug publicado como `GPL-*` que
resulte ser aún más cerrado. 🔴 **Esta mitad es la que importa para un encargo y se sella aunque su tasa
base sea 2 de 2 (`113-D3`, `113-D4`): una refutación aquí cambia la lectura de `Patrón 186`.**

### 🔴 CONTROL NEGATIVO DEL OPERADOR de `114-P3` (obligación 140)

El operador es *«barrer 27 nombres y resolver la familia»*. **CONTROL NEGATIVO:** un slug cuyo único
fichero de concesión sea `LICENSE` con texto MIT **DEBE** devolver **una sola familia, `MIT`** — si
devolviera `LGPL` para él, el barrido estaría fabricando hallazgos. **CONTROL POSITIVO:**
`marcplouhinec/opentravelmate`, la corrección ya conocida, **DEBE** devolver **`COPYING` (GPL) y
`COPYING.LESSER` (LGPL), dos ficheros con HTTP 200.**
- 🔴 **OBLIGACIÓN 141:** cuando el fichero y el campo `license` de la API coincidan, se imprime **sobre qué
  coinciden** — nombre del fichero leído, bytes y familia resuelta — porque `113-D4` mostró que la API
  puede acertar por una razón distinta de la del lector.

---

## `114-P4` — EL CANAL OBLIGADO (las ocho búsquedas). DECLARADO NO PUNTUABLE (139)

**`114-P4a`** *Las cuatro búsquedas REGIONALES no aportan ningún repositorio nuevo verificado.*
**TASA BASE: saturación regional en todas las pasadas recientes de `travel` y 7 consecutivas de `retail`.**
⇒ **margen 0** ⇒ **NO PUNTUABLE.** Se ejecuta y se publica. **Sólo una refutación sería noticia.**

**`114-P4b`** *Las cuatro búsquedas GLOBALES aportan al menos un dato de mercado nuevo y citable.*
**TASA BASE: todas las pasadas recientes.** ⇒ **margen 0** ⇒ **NO PUNTUABLE.**

🔴 **El puntero regional NO se sella como predicción** (lección de `112-M1`): se publica **por
construcción** — marcador de una línea → append → medir sobre el fichero releído → sustituir sin cambiar el
recuento → volver a medir, y el instrumento **aborta** si los dos números no coinciden. **La racha honesta
de desfase cero es 13, no 14, y sólo llegará a 14 cuando este instrumento la imprima.**

---

## `114-P5` — RE-DERIVAR LOS DENOMINADORES DE LAS NOMINACIONES CONTRA SUS HERMANAS (nominación 6). CERO RED

`Patrón 184`: la nominación 3 de la 112 cayó porque **otro hallazgo de la misma pasada** le cambió el
denominador, y nadie lo comprobó hasta la siguiente.

**`114-P5a`** *Clase de DOS LADOS: entre las nominaciones que esta pasada escriba para la **115**, **al
menos una** tiene su denominador alterado por otro hallazgo de ESTA MISMA pasada, y se declara en el acto.*
**TASA BASE: 1 de 11 nominaciones de la 112 (9,1 %).** **FALSADOR: ninguna lo tiene** — lo cual es
información, no vacío, y se escribirá como tal.
🔑 **Comprobación mecánica y barata; su valor no es el número sino que se haga ANTES de publicar la lista y
no una pasada después.**

---

## Lo que esta pasada NO promete

- **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA SEGUNDA pasada sin concesión.** Decenas de
  miles de filas publicadas bajo ninguna. **Bloqueo nombrado, decisión del dueño. No se promete arreglarlo.**
- **`*.europa.eu` (undécima pasada), `camara.leg.br`, `senado.leg.br` y `www.phocuswright.com`** —fuente de
  cinco de las diez cifras de adopción de `intel/market.md`—: si siguen inalcanzables se **declara**
  (obligación 82) y no se omite.
- **La nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`): **decimoséptima pasada sin
  medir.** Declarado, no prometido.
- **La nominación 3 de la 113** (la ruta del token VECINO convertida en receta): **no entra en este sobre.**
  Declarado, no prometido.
- **La nominación 5 de la 113** (resolución de título sobre las ~1910 filas del corpus): **no entra en este
  sobre como predicción.** El resolutor de título SÍ se corrige dentro de `114-P3`, pero **el re-barrido
  completo del corpus no se promete.**
