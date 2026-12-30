# Marcador — pasada 137 (`travel`)

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada137.md`) no se anotó:
`git diff 742864d -- compose/predictions_pasada137.md` = **vacío** (comprobado).

## Las cinco cotas

| cota | bar sellada | medido | veredicto |
|------|-------------|--------|-----------|
| `137-P1` | **≥ 12 y ≤ 30** de 38 con concesión propia · los 38 en **UNA** clase nombrada · **0** sin clasificar · celdas publicadas que descansan sólo en mención, **nombradas una a una** | **27** de 38 · los 38 clasificados · **0** sin clasificar · **11 celdas nombradas**, con `komoot/photon` (fila FUNDACIONAL) a la cabeza | **ACIERTO** |
| `137-P2` | predicción **14**; ACIERTO si el medido cae en **[8, 25]** | **100** | 🔴 **REFUTADA** |
| `137-P3` | **≥ 4** JSON commiteados cruzados · falla ruidosamente ante discrepancia no atribuida · `137-M1` atribuido · recuento **después** del commit | **6 JSON, 16 claves, 0 discrepancias sin atribuir** · `137-M1` atribuido a **un solo repo** · re-contado tras `21e5e75` | **ACIERTO** |
| `137-P4` | predicción **30** cuerpos mal archivados, ACIERTO en **[15, 60]** · repos nombrados uno a uno · **≥ 180 de 221** resueltos | **65** · nombrados uno a uno · **216 de 221** resueltos, 0 sin resolver de los 216 | 🔴 **REFUTADA por 5** |
| `137-P5` | **≥ 5** normas citables NUEVAS por el canal de dominio oficial | **7** | **ACIERTO** |

**3 ACIERTO — 2 REFUTADA.**

## 🔑 Y por primera vez en cinco pasadas, lo que más vale SÍ estaba en el recorrido de una cota

Las cuatro pasadas anteriores cerraron con *«lo que vale no estaba sellado»*. Esta no: **el hallazgo
principal salió de preguntar POR QUÉ cayó `137-P2`.** No de su veredicto —un `100` no enseña nada—
sino de leer **qué cadena** disparaba. ⇒ `obligación 146`: **ante una refutación numérica, imprime la
cadena literal que más veces disparó antes de aceptar el número.** Aquí cabía en una línea y
explicaba el 86 % del resultado.

## 🔴 La decisión más delicada de esta pasada: `137-P2` se queda REFUTADA

Descontado el articulado, el instrumento limpio devuelve **exactamente 14** — **el número sellado**.
La tentación era escribir *«la predicción era buena, el instrumento estaba sucio, cuenta como
ACIERTO»*. **Se rechaza:** el instrumento limpio se construyó **después de leer el 100**, así que la
medición ya no es independiente de la predicción. Puntuarla sería `89-D5` de `retail` (un veredicto
emitido por un instrumento que no es el de la cota).

⇒ **`obligación 145`: cuando un arreglo del instrumento mueve el resultado hacia la predicción, el
número nuevo se publica SIN puntuar y la cota conserva su veredicto original.** ⇒ `Patrón 280`.

🔑 **Lo sólido que queda:** la hipótesis *«el alcance partido es una minoría de dos dígitos bajos»*
sigue en pie **con 11 repositorios nombrados y su evidencia literal**. Cayó el instrumento, no la
idea — y decirlo así evita que la 138 vuelva a barrer 405 cuerpos.

## Los cinco defectos, y tres los imprimió un control antes de tocar un dato

| id | qué | cómo se cazó |
|----|-----|--------------|
| **`137-D1`** | la cadena de prioridad dejó `TERCEROS` en **0** y escondió **4 licencias que son de otro** (`THIRD_PARTY_LICENSES` de `haip` ×2; `NOTICE.md` de `TREK` ×2, con **`ODbL`, que es la licencia de los DATOS de OSM**). **`89-D1` de `retail` por tercera vez en la flota** | preguntar por qué una clase contaba cero + **control de ALCANZABILIDAD** |
| **`137-D2`** | el barrido contaba **articulado**: **48 de 49** `portions` son el aviso de permiso de la MIT; **47 de 52** `excluding` son prosa de LGPL/OSL/Apache | leer **qué cadena** disparaba, no cuántas |
| **`137-D3`** | `[^.\n]{0,60}` **no cruza el punto del propio nombre de fichero** ⇒ `.ee.ts` partía el patrón. Familia de `89-D6` de `retail` | **control POSITIVO de `ruta`**, datos sin tocar |
| **`137-D4`** | `[\w-]+/[\w*./-]+` exigía un carácter **tras la barra** ⇒ `clients/`, **la forma exacta que la 136 halló en `headway`**, no casaba | **segundo control positivo** de `ruta` |
| **`137-D5`** | descontar sólo la cláusula NOTICE de Apache dejaba **52**: `excluding` es prosa de **tres familias más** | leer los cuerpos de `GIScience`, `QloApps`, `headway` |

🔑 **`137-D3` y `137-D4` los imprimió el MISMO control positivo, dos veces seguidas, y los dos eran
agujeros reales.** `89-D2` de `retail` enseñó que *una negación sola pasa sin leer fichero alguno*;
aquí **los controles positivos pagaron su coste solos**.

## Dos correcciones a lo publicado, con su medida

1. 🟢 **El límite de red de la UE era del CANAL, no del DOMINIO.** `intel/market.md` declara desde el
   2026-11-23 que `travel-europe.europa.eu` y `home-affairs.ec.europa.eu` **no son alcanzables**.
   **Lo son vía `WebSearch` con `allowed_domains`**; lo que no lo es es `WebFetch`/`curl`. ⇒
   `Patrón 268` por segunda vez. **EES, ETIAS y la `Carrier Interface` dejan de ser fuente
   secundaria.**
2. 🔴 **La 136 se contradecía A SÍ MISMA, y no era «mi censo contra ella»:** `pasada136_symref.json`
   publica **`de_par = 37`** y `pasada136_corpus.json` publica **`pares_main_master = 36`**, los dos
   commiteados en la **misma** pasada. Son **dos definiciones** (por REPO y por (repo, FICHERO)) y
   las separa **un solo repositorio**, `headwaymaps/headway`, que tiene `__main__LICENSE` y
   `__master__README.md` y **ningún fichero en común**. Las dos cifras son correctas.

## Lo que esta pasada decidió NO sellar, y se cumplió

- **La saturación regional** (`Patrón 276`): las 8 consultas mandadas se corrieron y dieron **0
  repositorios nuevos con concesión leída** — **octava** seguida. Publicada como `137-M2`, **no**
  como cota. **Sellarla habría sido un acierto sin información.**
- **La rotación** (`obligación 128`): **tercera medición del bloqueo**, y **no se selló**. Ver abajo.

## 🔴 La rotación: medida por tercera vez, y sigue sin poder cerrarse desde aquí

| ref | `next` | `last_industry` | campo `travel` |
|-----|--------|-----------------|----------------|
| `origin/main` de `globant-kb` | **6** | **retail** | **23** |
| rama de la 135 (`...u75r9r`) | 7 | travel | 75 |
| rama de la 136 (`...i0j7l2`) | 7 | travel | 76 |
| rama de ESTA sesión (`claude/ecstatic-mccarthy-e2fkk7`) | **7** | travel | **77** |

**`travel` se ha corrido SIETE veces** (131–137) mientras **once industrias esperan**. La causa está
medida y es estructural: **el próximo corredor lee `origin/main`; cada corredor escribe en su propia
rama de sesión; ninguna sesión tiene permiso sobre `main`.** No es falsable desde aquí ⇒ **no se
sella** (`obligación 128`). **Es una decisión del dueño y el remedio está escrito en
`intel/trends.md`, nominación 5.**

## Serie de ruido

Publicada **#77**, desde `max(campo 23, máximo local LEÍDO 76) + 1`. El campo iba **53 ids por
debajo** — **vigésima tercera** pasada consecutiva. Comprobado **antes** de publicar (`obligación
124`, cuarta medición, tercera vez antes del daño): el `grep -o 'ruido #[0-9]*'` ingenuo devuelve
**241** (`Censo de ruido`, otra serie con la misma forma tipográfica) y habría saltado la serie viva
**165 ids**. `denominadores.py` re-contado tras el commit imprime **serie viva 77 · censo 241**,
las dos por separado.

## Límites de fuente, re-medidos

- `curl -sI` → **403** (**decimonovena** pasada). Se mide con `curl -s -o /dev/null -w '%{http_code}'`.
- `gh api repos/{slug}` → **403** · `curl https://github.com/{slug}` → **403**.
- **Funcionan**: `WebSearch` (8 mandadas + 4 de dominio oficial), `gh api search/repositories`,
  `raw.githubusercontent.com`, y **`git ls-remote --symref`, que resolvió 216 de 216 sin un fallo**.
- 🔴 **`www.planalto.gov.br` sigue sin resolver** (confirmado en la 136).
- **`gmilano/travel-kb` necesitó `add_repo(access: push)`** antes del push, **otra vez**.
  Presupuestar ese paso: es la tercera pasada consecutiva.
