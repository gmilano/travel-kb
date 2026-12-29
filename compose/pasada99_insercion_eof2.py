#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apendices 2 -- pasada 99 (travel): `compose/patterns.md` e `intel/trends.md`.
🔴 `compose/patterns.md` usa SECUENCIA GLOBAL de patrones (no por pasada): la
   130 fue la ultima de la 98 ⇒ esta pasada abre en 131. MEDIDO, no supuesto.
🔴 `intel/trends.md` numera secciones `## NNN.` en secuencia global: la 738 fue
   la ultima ⇒ 739. MEDIDO.
"""
import re, sys
sys.path.insert(0, "compose")
from pasada99_insercion_eof import apendar

def comprueba_secuencia():
    p = open("compose/patterns.md", encoding="utf-8").read()
    ns = [int(m.group(1)) for m in re.finditer(r'^## Patrón (\d+)', p, re.M)]
    t = open("intel/trends.md", encoding="utf-8").read()
    ss = [int(m.group(1)) for m in re.finditer(r'^## (\d+)\.', t, re.M)]
    print(f"  patterns.md: ultimo Patrón = {max(ns)} ⇒ esta pasada abre en {max(ns)+1}")
    print(f"  trends.md:   ultima sección = {max(ss)} ⇒ esta pasada abre en {max(ss)+1}")
    return max(ns) + 1, max(ss) + 1

PAT = """
## Patrón 131 — **«Una huella se calcula sobre los bytes TAL COMO SE SIRVEN»**: cómo se re-comprueba una afirmación de integridad sin fabricar el fallo que se busca

**Problema que resuelve.** `98-D7` publicó que una huella sha256 de esta KB no reproducía, y la 99 midió que
**sí reproduce**: la diferencia era que el re-chequeo hacía `rstrip()` del contenido antes de hashear, y el
fichero termina en **dos saltos de línea**. 🔑 **El hash existe precisamente para no tener que confiar en
ninguna interpretación del contenido; normalizar antes de hashear destruye la única propiedad por la que se
publica.** Y el daño no fue un número mal: fue **una acusación publicada contra un dato correcto**.

**Receta, con los ficheros exactos.**

```
1. DESCARGA CRUDA, A FICHERO, EN BINARIO
   curl -s -o f.bin -w '%{http_code}' https://raw.githubusercontent.com/{slug}/{rama}/{ruta}
   🔴 `curl -sI` es 403 en este entorno (21 pasadas). Y NUNCA `r.stdout` de texto:
      el modo texto convierte saltos y te cambia el tamaño sin avisar.
2. MIDE SOBRE LOS BYTES, SIN TOCARLOS
   b = open('f.bin','rb').read()      # NO .strip(), NO .decode(), NO splitlines
   len(b), hashlib.sha256(b).hexdigest()[:12]
3. COMPARA LAS DOS MITADES: tamaño Y hash. Si una cuadra y la otra no, el defecto
   es del INSTRUMENTO, no del fichero -- un cambio real mueve las dos.
4. SI NO CUADRA, ENUMERA LAS TRANSFORMACIONES CANDIDATAS Y PRUÉBALAS:
   rstrip() · CRLF->LF · quitar BOM · quitar el último byte
   🔑 `rstrip()` dio 1.871 B / `d4a5559ce0ab`, byte-exacto a lo que la 98 publicó:
      eso IDENTIFICA el mecanismo en vez de dejarlo en «no se puede decidir».
5. PUBLICA RUTA Y RAMA junto a la huella (obligación 117) o no es re-comprobable.
```

**Qué NO hacer.** No cerrar el dilema en *{cambió el fichero}* vs *{estaba mal la medida vieja}*: la 98 lo
planteó así y la respuesta era **una tercera opción, que estaba mal la medida NUEVA.** 🔴 **Cuando dos ramas
agotan un dilema, sospechar de la rama que no se escribió: el instrumento que pregunta.**

## Patrón 132 — **«La columna de licencia es prosa, no un campo»**: cómo se cuenta lo que una tabla declara sin inventar el denominador

**Problema.** La nominación 1 de la 98 pedía *«cuántas familias publicadas quedan sin resolver, bar: 0»*. La
medida dio **525 celdas sin resolver**, y el bar era inalcanzable **no por el lector, sino porque «familia
publicada» nunca se definió.** 🔑 **Es el hallazgo de `retail` `89` en otra industria: un residuo que no se
puede clasificar suele ser un problema de PERTENENCIA, no de clasificación.**

**Receta.**

```
1. CANDIDATOS POR POSICIÓN, NUNCA POR FORMA          (98-D6, 99-D1)
   celda de una columna cuya CABECERA dice licencia, EN UNA TABLA DE VERDAD:
   exige FILA SEPARADORA debajo de la cabecera -- sin eso detectas cabeceras en
   filas de datos y la columna sale desplazada (`0`, `Sí`, `license_spdx_id`).
2. QUITA EL METADATO DE LECTURA, QUE NO ES PARTE DEL IDENTIFICADOR
   `MIT, 1.089 B sha256 1c9416eae30e` -> `MIT`      (99-D3)
   `Apache-2.0 canónica` -> `Apache-2.0`
3. PARTE EL RESIDUO POR DUEÑO, y que cada parte diga de quién es el defecto:
   AUSENCIA no leída        -> del LECTOR      (arréglalo: es barato)
   FAMILIA DESNUDA          -> de la PUBLICACIÓN (NO lo arregles: ver abajo)
   prosa / cifras / slugs   -> del EXTRACTOR   (acótalo)
4. NO PONGAS UN BAR DE CONCENTRACIÓN SOBRE UN RESIDUO CON CLASE RESIDUAL.
```

🔴 **Y la parte que cuesta: `Apache` a secas NO SE RESUELVE.** GPL-2.0 y GPL-3.0 son incompatibles y
`-only`/`-or-later` cambia quién relicencia. **Márcalo `INFRAESPECIFICADA:` y devuélvele el defecto a quien
publicó la fila.** Un lector que adivina la versión convierte una pregunta abierta en un dato falso.

## Patrón 133 — **«El operador también tiene idioma»**: cómo se añade vocabulario en castellano sin convertir la prosa en expresiones

**Problema.** La deuda de idioma de esta flota se venía midiendo en las FAMILIAS (`PROPIETARIO`,
`TODOS LOS DERECHOS RESERVADOS`). Esta pasada la encuentra **en el OPERADOR**: `MIT o Apache-2.0` —10 celdas—
es una **disyunción** (el licenciatario elige ⇒ **amplía** lo utilizable) y el parser, que sólo partía por
`OR|AND|WITH`, la leía `DESCONOCIDO`. 🔴 **El sentido del error es el caro: una opción permisiva, invisible.**

**Receta, y la trampa que trae.**

```
1. TRADUCE EL OPERADOR AL TOKEN SPDX, no reimplementes el parser:
   r'\\s+(?:o|ó)\\s+' -> ' OR '      r'\\s+y\\s+' -> ' AND '
2. 🔴 GUARDA OBLIGATORIA, o fabricas ruido (99-D4):
   `y`/`o` son las conjunciones MÁS COMUNES del castellano. Sin guarda:
     'AUSENTE y sin concesión en README'      -> CONJUNCIÓN   (es prosa)
     '«Apache-2.0» CON §§6, 8 y 9 ALTERADOS'  -> parte UNA LISTA DE NÚMEROS
   ⇒ acepta el operador SÓLO si TODOS los operandos resuelven a una clase de
     licencia. Si uno es prosa, la celda es prosa.
3. PLIEGA LOS ACENTOS, NO LOS BORRES (99-D2):
   re.sub(r'[^a-z0-9]+','',s) convierte 'concesión' en 'concesin' y
   'canónica' en 'cannica' -> DOS formas normales para LA MISMA PALABRA.
   unicodedata.normalize('NFKD', s) y quita las combinantes.
   🔴 En un corpus con deuda declarada en castellano y portugués, este bug sesga
      TODA medición de idioma hacia `DESCONOCIDO`, y el sesgo PARECE un 404.
4. DECLARA LO QUE LA GUARDA CUESTA: 'LGPL-3.0 o Comercial de pago' es una
   licencia DUAL real y la guarda la rechaza. 4 celdas de coste, 13 recuperadas.
```

🔑 **La lección de tipo, que esta KB lleva cinco pasadas pagando: estrechar crea el falso negativo simétrico.
No se resuelve eligiendo bando — se resuelve MIDIENDO las dos direcciones y publicando el coste.**
"""

TREND = """
## 739. 🥇🥇🥇 **La primera huella que esta KB dio por rota REPRODUCE: el defecto estaba en el re-chequeo, y el mecanismo es `rstrip()` de dos saltos de línea** — 2026-12-29, pasada 99

**Nominación 2 de la 98, que era la del canal más productivo —verificar lo que ya se tiene— y que esta vez
retira una afirmación publicada en vez de añadir una.**

De las **26** afirmaciones de huella auditadas en los 8 ficheros (**19** por enlace `github.com/…` + **7** por
slug en prosa con backticks), **reproducen las 26 = 100,0 %**, comparando **bytes Y los 12 primeros hex**.
`n_min` sellado antes de tocar la red: **18**. ⇒ **`99-P1a` ACIERTO**, pero léase la nota al pie.

🔴 **Y el caso que motivaba la nominación se INVIERTE.** `98-D7` decía que `agents/top.md:1944-1945` publicaba
los dos ficheros de `riege` como *1.873 B / `a217930c3503`* y que «medido hoy» daban *1.871 B /
`d4a5559ce0ab`*, declarando que no podía decidir **si el fichero cambió o si la medida anterior estaba mal**.

| hipótesis | bytes | sha256-12 | ¿coincide con lo que la 98 midió? |
|---|---|---|---|
| el fichero tal como se sirve hoy | **1.873** | **`a217930c3503`** | — **es lo que la fila YA publicaba** |
| `CRLF → LF` | 1.873 | `a217930c3503` | no (el fichero no tiene ni un `\\r`) |
| sin el último byte | 1.872 | `def04ce7b6d0` | no |
| **`rstrip()` del contenido** | **1.871** | **`d4a5559ce0ab`** | 🔑 **SÍ, al byte y al hash** |

🔑 **El fichero termina en `…S IN THE SOFTWARE.\\n\\n` y el re-chequeo de la 98 recortó los blancos finales antes
de hashear.** El fichero **nunca cambió**, la huella publicada **era y es correcta**, y **la medida que falló
fue la que denunciaba el fallo**. 🔴 **La 98 agotó el dilema en dos ramas —cambió el fichero / estaba mal la
medida vieja— y la respuesta era una TERCERA que ninguna nombraba: estaba mal la medida NUEVA.** ⇒
`Patrón 131`, y la regla: **una huella se calcula sobre los bytes TAL COMO SE SIRVEN.**

📌 **Nota al pie honesta, aprendida de `retail` `89-P1`:** `99-P1a` se cumplió a **144 % del bar** (26 contra
18) y **por eso mismo midió poco**: un corpus dominado por textos canónicos (GPL-3.0 35.148 B, Apache-2.0
11.357 B, MIT ~1,07 KB) iba a reproducir casi entero. **Lo que produjo valor no fue el acierto: fue abrir el
único caso del que ya se sospechaba.**

## 740. 🥇🥇 **El bar de 0 de la nominación 1 era inalcanzable, y no por el lector: «familia publicada» nunca se definió** — 2026-12-29, pasada 99

Censo por **POSICIÓN DECLARATIVA** (cabecera de columna + fila separadora; **nunca por forma**, `98-D6`):
**620 tablas**, **3.579 celdas**, **509 valores distintos**.

| clase | valores | celdas | de quién es el defecto |
|---|---|---|---|
| identificador que el lector resuelve | 84 | **2.454** | — |
| **declaración de AUSENCIA en castellano** | 46 | **505** | 🔴 **del LECTOR** — arreglado |
| **familia DESNUDA sin versión** | 11 | **95** | 🔴 **de la PUBLICACIÓN** — NO se arregla |
| prosa, cifras, slugs, celdas que no declaran | 368 | **525** | del EXTRACTOR — acotado |

**Sembrado el lector desde lo que las propias tablas publican** (`Patrón 130`):

| | antes (lector 98) | después (lector 99) |
|---|---|---|
| `DESCONOCIDO` | **1.106 celdas** | **525** (**−52,5 %**) |
| legible (resuelto + ausencia) | 2.473 = **69,1 %** | 2.959 = **82,7 %** |

🔑 **El 14,1 % de las celdas de licencia de esta KB eran declaraciones de AUSENCIA archivadas junto a «no lo
leí».** Para un estudio **«no hay permiso» y «no lo comprobé» son respuestas OPUESTAS**: una cierra, la otra es
una tarea. `NINGUNA` sola son **111 celdas** y el lector sabía `proprietary` pero no la palabra más frecuente
de sus propias tablas. 🔴 **`99-P2` REFUTADA (bar 0, residuo 525)** — y la refutación es el hallazgo: ⇒
`Patrón 132`.

🔴 **Y lo que se deja sin resolver A PROPÓSITO:** `Apache` (44 celdas), `GPL` (16), `EUPL` (14), `AGPL` (5),
`MPL` (4), `BSD` (4). **GPL-2.0 y GPL-3.0 son incompatibles y `-only`/`-or-later` cambia quién relicencia:
el lector tiene RAZÓN al negarse y el defecto es de la fila.** Se marcan `INFRAESPECIFICADA:`.

### 🔑 La deuda de idioma no estaba sólo en la familia: estaba en el OPERADOR

`MIT o Apache-2.0` (**10 celdas**) es una **disyunción** —el licenciatario elige, luego **amplía** lo
utilizable— y el parser de la 98, que sólo partía por `OR|AND|WITH`, la leía `DESCONOCIDO`. 🔴 **El sentido del
error es el caro: una opción permisiva, invisible.** Recuperadas **13 celdas**; la guarda cuesta **4**
declaradas. ⇒ `Patrón 133`.

## 741. 🔧 **Siete defectos, seis míos y el más caro HEREDADO — y la API resulta CIEGA, no mentirosa** — y las nominaciones para la pasada 100 — 2026-12-29, pasada 99

### Marcador del sobre `compose/predictions_pasada99.md` — **2 ACIERTOS · 6 REFUTADAS · 1 IMPUNTUABLE**

| predicción | veredicto | medido |
|---|---|---|
| **`99-P1a`** ≥18 de 26 huellas reproducen | ✅ **ACIERTO** (a 144 % del bar) | **26 de 26 = 100,0 %** |
| **`99-P1b`** ≥1 fallo fuera del par `riege` | 🔴 **REFUTADA** | **0 fallos en total** |
| **`99-P1c`** las de sin-ruta reproducen MENOS | ⬜ **IMPUNTUABLE** *(condición declarada en el sobre)* | 17/17 y 9/9 = **100 % las dos** |
| **`99-P2`** brecha de `Patrón 130` = 0 | 🔴 **REFUTADA** | **525 celdas / 368 valores** |
| **`99-P3`** ≥8 repos con ≥2 manifiestos | 🔴 **REFUTADA** | **3 de 105** |
| **`99-P3b`** ≥1 con licencias que discrepan | 🔴 **REFUTADA** | **0** — sólo uno declara en cada par |
| **`99-P4a`** 0 repos nuevos por las 4 regionales | ✅ **ACIERTO** | **0** (decimosexta consecutiva) |
| **`99-P4b`** 0 repos nuevos por las 4 globales | 🔴 **REFUTADA** | **1**: `unseen1980/awesome-travel` |
| **`99-P5`** ≥1 discrepancia API ≠ bytes | 🔴 **REFUTADA** | **0 discrepa · 16 coincide · 7 no afirma** |

🔑 **2 de 8 no es un mal resultado aquí y conviene decir por qué: las seis refutaciones corrigen el relato, y
dos de ellas corrigen algo que esta KB tenía ESCRITO** — que la API se equivoca, y que había una huella rota.
📌 **La impuntuable se declaró impuntuable ANTES de medir, con su condición exacta, y se cumplió tal cual.**

### 🥇 `99-P5`: **la API de GitHub no se EQUIVOCA sobre este estrato — se CALLA**

| estado | n |
|---|---|
| **COINCIDE** (afirma y acierta) | **16** |
| **NO AFIRMA** (`NOASSERTION` 4 · sin item 2 · error 1) | **7** |
| **DISCREPA** | 🔴 **0** |

La 98 escribió *«el campo `license` de la API: 5 de 5 MAL»* y `retail` `89` *«equivocado en la dirección
permisiva»*. 🔑 **Sobre 23 repositorios con huella re-comprobada el modo de fallo es OTRO, y la distinción
importa: CEGUERA no es ERROR.** Tres de los siete silencios —`slasert/DarkPatternGuard`,
`muneeb-io/skycargo-oss`, `rok/ssim`— **llevan en sus bytes un título MIT o GPL perfectamente canónico.**
⚠️ **Alcance declarado: 23 repositorios de los que esta KB ya tenía huella, no el corpus entero.**

### 🔧 Los siete defectos

- **`99-D1`** ⬜ **El extractor de rutas devolvió `license-files`** —un campo de `pyproject.toml`— **como ruta de
  fichero**, porque `LICEN[CS]E[\\w.-]*` admite todo lo que empieza por «licens». **Es `98-D6` reproducido por
  mí una pasada después, y lo cazó la AUDITORÍA MANUAL, no el código.**
- **`99-D2`** 🥇🔴 **EL MÁS CARO, Y ES HEREDADO.** El `_forma()` de la 98 hace `re.sub(r'[^a-z0-9]+','',s)`, que
  **BORRA los acentos en vez de PLEGARLOS**: `concesión`→`concesin`, `canónica`→`cannica`. **Dos formas
  normales distintas para la MISMA PALABRA**, que es literalmente `98-D2` —*«una forma normal sólo sirve si la
  MISMA función normaliza las dos partes»*— **una pasada después y en la misma función que lo arregló.**
  🔴 **En un corpus cuya deuda declarada es el castellano y el portugués, esto sesga TODA medición de idioma
  hacia `DESCONOCIDO`, y el sesgo PARECE un fallo de descarga.** Plegado con NFKD **sin tocar el fichero de la
  98**, que es el control.
- **`99-D3`** ⬜ `canonizar` aplicado a un valor ya marcado producía **`DESCONOCIDO:DESCONOCIDO:x`**. Un
  marcador no se marca dos veces.
- **`99-D4`** 🔴 **MI PROPIA CONTRAMEDIDA TRAJO SU FALSO POSITIVO.** Partir por `y`/`o` —las conjunciones más
  comunes del castellano— convirtió **PROSA** en expresiones: *«AUSENTE y sin concesión en README»*,
  *«sin licencia y sin manifiesto»*, y **partió una LISTA DE NÚMEROS**: *«§§6, 8 y 9 ALTERADOS»*. **Es `96-D5`:
  la prosa se trata por PALABRA, el identificador por SUBCADENA.** Guarda + **5 fixturas negativas**.
- **`99-D5`** 🔴 **REFINA UNA REGLA DE FLOTA MEDIDA SEIS VECES.** «Publicar desde el máximo LEÍDO EN LOS
  FICHEROS» aplicada literal leyó **#238** y habría saltado la serie de #39 a **#239** — y no por la numeración
  abandonada de la 77, sino porque **leyó una FRASE QUE ADVIERTE sobre ella como si fuera el dato contra el que
  advierte.** 🔑 **`96-D10`/`95-D8`: un chequeo de vocabulario no distingue cometer un error de denunciarlo.**
  Anclado en la FORMA DE PUBLICACIÓN del rótulo vivo y acotado por *una por pasada*.
- **`99-D6`** 🥇🔴 **EL MÁS PELIGROSO, Y APUNTABA HACIA DONDE ESTA KB YA CREE.** Un bucle muerto hacía
  `api.pop(slug)` sobre el diccionario de respuestas **y lo vaciaba**; el instrumento imprimió **«DISCREPAN 23
  de 23»**. **Dramático, verosímil y completamente falso.** 🔑 **Un fallo cuya salida CONFIRMA el prejuicio es
  el que menos preguntas recibe**; éste sólo cayó porque 23 de 23 es demasiado redondo.
- **`99-D7`** 🔴 **`Patrón 130` POR TERCERA PASADA, cometido por mí.** Detecté la familia **barriendo el cuerpo
  entero a primera coincidencia**, y **los textos de licencia CITAN otras licencias**: el apéndice de
  compatibilidad de la EUPL-1.2 lista GPL/AGPL/LGPL/MPL/EPL, así que `eurocontrol/pybada` salía **GPL**.
  **Esta KB YA TIENE un lector por TÍTULO (`pasada78_licencia_por_titulo.py`) y escribí uno peor teniéndolo.**

### ⛔ MEDIDO Y NO VIRGEN — NO REABRIR

Lo heredado de la 74–98, **y nuevo de la 99:** las **26 de 26** huellas y el mecanismo `rstrip()` · el
**1.871 B / `d4a5559ce0ab`** como artefacto del re-chequeo · los cuatro denominadores `99-M1`–`99-M4`
(**1.712 · 105 · 236 · 26**) · el reparto **84 / 46 / 11 / 368** de la columna de licencia · **1.106 → 525** ·
**3 de 105** con ≥2 manifiestos y **0** discrepancias · **16 / 7 / 0** de la API · `unseen1980/awesome-travel`
**MIT en `master/LICENCE`, 1.077 B, `7eabcc6d4b52`**.

### 🥇 NOMINACIONES PARA LA PASADA 100

1. 🥇🥇🥇 **RE-COMPROBAR LAS HUELLAS DE LA 98 CON EL MISMO MÉTODO QUE LA 98.** Esta pasada identificó que
   `rstrip()` explica `98-D7` **sobre un fichero**. *Pregunta falsable: ¿cuántas de las 26 huellas dan un valor
   distinto al publicado si se hashea con `rstrip()`, y cuántas de ésas tienen blancos finales?* **Declárese
   `n_min`.** 🔑 **Si son muchas, la 98 tuvo suerte de denunciar sólo una; si son pocas, el `riege` tenía algo
   particular.** **Cero red: los bytes ya están descargados.**
2. 🥇🥇 **SEMBRAR EL LECTOR CON LAS 46 AUSENCIAS Y VOLVER A CENSAR, PERO SOBRE LOS OTROS SIETE FICHEROS.** El
   censo de esta pasada mide la columna de licencia; **las declaraciones de ausencia también viven en prosa**.
   *Pregunta: fuera de las tablas, ¿cuántas veces se declara ausencia y con qué vocabulario?* 🔴 **Con
   extractor por POSICIÓN o por PALABRA, nunca por forma, y con la lista auditada.**
3. 🔴 **DEVOLVER A LAS FILAS SU VERSIÓN: las 95 celdas `INFRAESPECIFICADA`.** `Apache` a secas son **44
   celdas**. *Pregunta: de los repositorios citados en esas filas, ¿a cuántos se les puede leer la versión en
   los bytes y cuántas filas se pueden corregir nombrándolas?* 🔑 **Es editar filas NOMBRADAS, que es lo que
   `retail` `89-P6` demostró que vale más que la narrativa.**
4. 🔴 **EL LOCUS 7 —EL MAPA QUE APUNTA FUERA DEL REPOSITORIO— SIGUE SIN INSTRUMENTO, TERCERA PASADA.**
   `gtfs-zone` declara que `data/` *«keeps each source catalog's license»*. 🔑 **Para un vertical hecho de
   espejos ésta es la pregunta de licencia que más engagements toca, y van tres pasadas nombrándola.**
   🔴 **Declarada otra vez en vez de prometida: si la 100 no la instrumenta, que diga por qué.**
5. ⬜ **`99-P5` CON DENOMINADOR MAYOR Y FUERA DEL ESTRATO DE HUELLAS.** 23 repositorios ya conocidos no son el
   corpus. *Pregunta: sobre los 236 de `99-M3`, ¿cuántos `NOASSERTION` de la API tienen un título canónico en
   sus bytes?* **La ceguera de la API es medible y aún no está medida en grande.**
6. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — vigesimoséptima pasada.** El repositorio publica decenas de
   miles de filas bajo **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
7. ✅ **CERRADO, NO RE-NOMINAR:** la nominación 2 de la 98 (**huellas re-comprobadas: 26 de 26, §739**) · la 3
   (**manifiestos: 3 de 105, 0 conflictos, medido**) · la 5 (**el escalón de 4 ficheros: +131, reproduce**).
"""

if __name__ == "__main__":
    comprueba_secuencia()
    ok = True
    ok &= apendar("compose/patterns.md", "## Patrón 131 —", PAT)
    ok &= apendar("intel/trends.md", "## 739.", TREND)
    sys.exit(0 if ok else 1)
