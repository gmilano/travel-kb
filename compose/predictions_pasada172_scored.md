# Marcador — pasada 172 (`travel`) — 2027-01-01

Commit propio, posterior al de contenido. El sobre `compose/predictions_pasada172.md` **no fue
anotado** (verificado: `git diff f6f99ca HEAD -- compose/predictions_pasada172.md` = **vacío**).

## Resultado: **5 ACIERTO — 1 REFUTADA**

| Id | Predicción | Cota sellada | Medido | Veredicto |
|---|---|---|---|---|
| `172-P1` | Lo publicado es más ancho que lo declarado | ≥ 3 filas más anchas | **5 repos, 8 celdas** | ✅ **ACIERTO** |
| `172-P2` | Arreglar las celdas, no escribir otra nota | las 3 celdas marcadas **en la celda**, verificado por `grep` | **3 de 3, y 10 en total** | ✅ **ACIERTO** |
| `172-P3` | Suelo relativo `min(400, 0,15·len)` | precisión ≥ 80 % sobre **≥ 3** disparos **y** ningún disparo de documento más corto que su ventana | **2 disparos** (precisión 2/2) | ❌ **REFUTADA** |
| `172-P4` | Consulta por país en EMEA y LATAM | ≥ 3 países EMEA **y** ≥ 2 LATAM con instrumento nombrado y fechado | **EMEA 3/5 · LATAM 4/4** | ✅ **ACIERTO** |
| `172-P5` | Clasificar las causas del `422` | ≥ 2 causas distintas con ≥ 2 repos cada una | **2 causas: 5 traslados + 2 ausencias** | ✅ **ACIERTO** |
| `172-P6` | El canal global sigue saturado | ≥ 90 % de candidatos ya en el censo | **21/22 = 95,5 %** | ✅ **ACIERTO** |

🔑 **5 de 6 NO es el número que importa, y esta vez se puede decir con precisión por qué: la única
refutada es la que cambia una decisión.** `172-P3` mató una nominación de prioridad 🥇 **antes de que
nadie la implementara**, y lo hizo demostrando que su razonamiento estaba invertido. Los cinco
aciertos confirman cosas; la refutada **retira una instrucción equivocada del futuro de esta KB**.

⚠️ **Y tres de los cinco aciertos pasaron cerca del error opuesto:** `172-P6` se leyó primero como
REFUTADA (72,7 %), `172-P5` dependía de un canal que la 171 no usó teniéndolo documentado, y el
barrido de `172-P1` estuvo a una columna de contar 77 errores como ausencias.

## Condiciones de `172-P3`, verificadas antes de leer el veredicto

- Umbral **sellado antes de mirar**, en `compose/predictions_pasada172.md` § `172-P3`.
- Script **reutilizado sin tocar**: `md5(posicion172.sh) == md5(p170-sujeto/posicion170.sh) ==
  `83d2ec67dbbc8b9d26aade1658207fba`.
- Rebanada **disjunta de las dos anteriores**: `comm -12` contra las filas 1–200 (p170) = **0**, y
  contra `poblacion_201_400.txt` (p171) = **0**.
- Clase **ciega** para el instrumento: `entrada_pos.tsv` construido con `?` en la columna de clase
  (verificado: valores distintos de esa columna = `?`).
- **Contrafactual calculado sobre los mismos datos**, no sobre una corrida nueva.

| Umbral | Disparos | Aciertos | Precisión |
|---|---|---|---|
| `400 B` absoluto (170/171) | **3** | 3 | **100 %** |
| `min(400, 0,15·len)` (el sellado) | **2** | 2 | 100 % |

🔴 **El disparo eliminado, `USDA/RIDB`, era CORRECTO**: README de **196 B** cuyo contenido entero es
*«The Recreation Information Database (RIDB) GitHub repository has been archived»*; `archived=true`,
último push **2018-10-13**. ⇒ **Un documento corto no es un caso vacuo: es una lápida.**

## Defectos de esta pasada

| Id | Defecto | Consecuencia |
|---|---|---|
| `172-D1` | 🔴 **`EUPL-1.2` no estaba en el vocabulario del detector de familias** | Sus **10** repos —el stack de datos de transporte de la UE: Entur, Transmodel, DATEX II, NeTEx/SIRI, EUDI Wallet— salieron como `AGPL LGPL GPL CC EPL`, **porque el apéndice de la EUPL lista las licencias compatibles**. Una concesión copyleft europea clasificada por los nombres que cita |
| `172-D2` | 🔴🔴 **77 de 200 respuestas de `search/repositories` sin `.items`**, desde la consulta ~54 | Reintentadas a 25/min: **74 → `OK`**, 1 `NO_INDEX`, 2 `E422`. **Leerlas como ausencia habría retirado 74 repositorios VIVOS y publicado «el 37 % del corpus no existe»** — grande para parecer hallazgo, plausible para no revisarse. Familia de `171-D1` y `89-D8`, a escala de corpus |
| `172-D3` | 🔴 **`comm` sensible a mayúsculas sobre un censo 100 % en minúsculas** (`0` de `2.157` líneas con mayúscula) | **Invirtió el veredicto de `172-P6`: 72,7 % publicado donde el valor es 95,5 %.** La 170 ya había comprado la lección del barrido insensible a mayúsculas **para el fichero de al lado** |
| `172-D4` | 🥇 **Tres repos «descubiertos» ya estaban publicados** (`Azure-Samples/azure-ai-travel-agents`, `bytewiz3/TravelGPT`, `philipposk/Travel`) | Consecuencia de `172-D3`. Escribirlos habría sido **duplicar y rellenar**. La verificación no fue inútil —devolvió metadatos frescos, 487★ contra los 485 de la KB— pero **las filas no son nuevas y no se escribieron** |
| `172-D5` | **Mi propia comprobación de «filas de ejemplo» dio 9 falsos positivos** | Marcó como cabeceras huérfanas lo que son **tablas transpuestas** (`\| campo \| valor \|`, con `repo` como etiqueta de fila) y **líneas dentro de bloques de código**. Una comprobación de higiene que no mira el contexto **inventa defectos**, y un defecto inventado cuesta igual que uno omitido |
| `172-D6` | **Una de mis verificaciones `grep` usó una alternación rota** (`SÓLU\?O\?`) y devolvió `0` | Se leyó por un instante como «la celda de `fangmanle` no quedó marcada». **Lo estaba**: `grep -F` lo confirmó. **Tercera vez en esta pasada que un canal mal formado casi vota** — y la única razón de que no votara es que el contador de al lado no cuadraba |
| `172-D7` | **El recuento de citas a nombres muertos no declaraba su unidad** | `248` para `yealexchen/flyai` son **líneas**, no ocurrencias (**292**). Se declaró tras comprobarlo, porque `89-D4` de `retail` nació exactamente de publicar un recuento sin saber qué contaba |

## Huecos

- `172-G1` 🔴🔴🔴 **Rotación atascada, 17.ª pasada consecutiva de `travel`** — y esta vez la evidencia
  está medida con el canal correcto desde el principio:
  `git ls-remote origin refs/heads/main` ⇒ **`main` = `8f251eb`**, mientras
  `git rev-parse origin/main` en el clon de **esta** sesión devolvía **`3c12ca5`**.
  🔑 **El clon de sesión vuelve a nacer tres commits rancio: `171-D7` no fue un accidente de aquel
  clon, es una propiedad del entorno, y se reprodujo al primer intento.**
  `rotation.json` en `main`: `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}`;
  **3.428 cabezas `claude/ecstatic-mccarthy-*` de 3.430**; **11 industrias sin una sola
  actualización en ≥ 17 pasadas.** **Decisión del dueño: fusionar a `main` o dar permiso de empuje.**
- `172-G2` 🔴 **La licencia de `gmilano/travel-kb`, 30.ª pasada.** ~2.157 slugs, ~23.000 filas, sin
  concesión de ningún tipo. No resoluble desde aquí.
- `172-G3` **Las 315 líneas que citan un nombre muerto siguen sin reescribir.** Los siete destinos
  están resueltos y verificados vivos; se dejan nombrados para que la 173 los arregle **por lote**,
  en vez de hacer una edición masiva sin control al final de esta.
- `172-G4` **El detector de familias necesita resolver la TITULAR antes de contar.** Con 116 de 130
  «composiciones» siendo una licencia que cita a otras, el instrumento actual no sirve para medir
  composición: sirve para encontrar candidatos que hay que leer a mano.

## Límites de fuente, re-medidos

- `gh api search/repositories` **funciona** (`pushed_at`, `stargazers_count`, `license.spdx_id`,
  `archived`) — **devuelve `422` para repositorios que existen** (18.ª pasada) **y se degrada tras
  ~54 consultas consecutivas devolviendo algo que no es una negativa** (`172-D2`).
- `gh api search/commits -f q="hash:<HEAD>"` **es el canal de renombre** y resolvió **5 de 5**
  destinos. Establecido por la **pasada 164**; la 171 no lo usó y por eso abrió `171-G3` de más.
- `raw.githubusercontent.com` **200**, estable: **8.180 + 60 + 1.031 sondas con cero fallos de canal**.
- `git ls-remote` **funciona**, y **pide usuario** si el slug no existe ⇒ usar
  `GIT_TERMINAL_PROMPT=0` (`171-D6`).
- 🔴 **`git rev-parse origin/<rama>` NO consulta el remoto.** Para afirmar algo de una rama remota,
  **`git ls-remote`**. Reproducido hoy en una sesión nueva.
- `curl -sI` sigue dando **403** — **18.ª pasada** — usar `curl -s -o /dev/null -w '%{http_code}'`.
- `gmilano/travel-kb` necesitó **`add_repo(access:push)`** antes del clon y del empuje.
- `WebSearch`: **17 consultas** (4 globales + 4 regionales obligatorias + **9 nacionales**:
  Reino Unido, Alemania, Francia, España, Emiratos, Brasil, México, Chile, Colombia).
- 🔴 **El campo `license` de la API acertó `EUPL-1.2` en los 10 repos europeos y falló en las
  concesiones ACOTADAS** (`Apache-2.0` sobre un árbol con BUSL dentro; `NOASSERTION` sobre MIT
  limpios). **Acierta con el texto canónico intacto y falla justo cuando hace falta.**

## Tokens inutilizables que añade `travel` pasada 172

Un suelo relativo como arreglo de un umbral corto; `comm`/`join` sobre un censo sin normalizar el
caso; una respuesta de API sin `.items` como ausencia; un recuento de familias de licencia como
medida de composición; contar ficheros de licencia como medida de riesgo; un recuento de citas sin
declarar si cuenta líneas u ocurrencias; una comprobación de higiene que no mira el contexto de la
línea; **una coincidencia entre un resumen de buscador y un README como si fueran dos fuentes**; y
`git rev-parse origin/<rama>` como estado del remoto.
