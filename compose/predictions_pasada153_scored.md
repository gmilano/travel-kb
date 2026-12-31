# Marcador — pasada 153 (`travel`) — 2026-12-31

**El sobre `compose/predictions_pasada153.md` se commiteó en `1d3bd29`, ANTES de la primera búsqueda y
de la primera sonda de red.** `git diff 1d3bd29 -- compose/predictions_pasada153.md` = **vacío**,
verificado antes y después del commit de contenido (`53301f1`). **El sobre no se anotó.**

## Marcador: 3 ACIERTO — 3 REFUTADA

🔑 **Y por una vez el número dice la verdad sobre el pase: las tres refutaciones valen más que los tres
aciertos, y las tres caen sobre nominaciones que la 152 marcó 🥇🥇🥇.**

| Cota | Veredicto | Medido |
|---|---|---|
| `153-P1` | 🔴 **REFUTADA** | **1 de 150** sirve sólo en `license.txt` — **y ya estaba en `agents/top.md:8108`**. Casos **nuevos: 0** |
| `153-P2` | 🔴 **REFUTADA** | (a) **10 de 147 (6,8 %)** con rama ∉ {main, master} ✅ · (b) cuerpos sólo en la rama por defecto: **0** ❌ |
| `153-P3` | 🔴 **REFUTADA** | (a) `422` transitorio **0 de 3** ✅ · (b) **`majidkabir/Carbonara` clasificado muerto Y ESTÁ VIVO** ❌ |
| `153-P4` | ✅ **ACIERTO** (cero red) | OTP `LGPL-2.1` → **`LGPL-3.0-or-later`**; **4 de 274** cuerpos cambian, **los 4 correcciones**, **0 regresiones** |
| `153-P5` | ✅ **ACIERTO** (dos mitades) | (a) 4 regionales → **0 slugs** (16ª vez) · (b) geografía → **9 candidatos**, **4 publicados**, **5 rechazados con motivo** |
| `153-P6` | ✅ **ACIERTO** (control) | Positivo `odoo/odoo`: `LICENSE`@`20.0` **200**, **LGPL por bytes** · Negativo: **404 en 17 grafías y `NO_INDEXADO` tras 3 lecturas** |

### `153-P1` — el acierto que era un recuerdo

El barrido encontró **exactamente 1** cuerpo de 150 servido sólo en `license.txt`:
`bgyuds72/haji-umroh`, **MIT**, **1.114 B**, las 15 grafías de `Patrón 343` en 404. El bar literal
—*«¿aparece algún cuerpo…? ACIERTO si ≥ 1»*— se cumple. **Pero el sobre decía también «la cota pide un
caso NUEVO», y `grep` sobre mis propios ficheros lo encuentra publicado en `agents/top.md:8108` con los
mismos 1.114 B y la misma lectura.** ⇒ **0 nuevos ⇒ REFUTADA.**

🔑 **Es `152-P5` en disfraz nuevo, y lo atrapó UNA sola cosa: buscar el hallazgo en la propia KB ANTES
de puntuarlo.** Lo que faltaba no era la grafía: era **editar el bloque de código de `Patrón 343`**.
**109 menciones de `license.txt` en los `.md` de este repositorio** —incluida `agents/top.md:1105`, que
*dicta la regla palabra por palabra*— **y el bloque seguía listando 15.** ⇒ `Patrón 358`, **arreglado**.

### `153-P3` — la mitad (b) que yo mismo sellé contra mí, y que disparó

La mitad (a) se cumplió: **147 de 150 indexados en la PRIMERA lectura, 3 en `422`, y 0 de esos 3
resolvieron en la segunda o la tercera.** **La tasa de `422` transitorio de esta corrida es CERO** —
que **refuta la premisa de la nominación 3 de la 152**: releer tres veces no es el arreglo.

La mitad (b) exigía verificar a mano ≥ 1 miembro de cada clase. **`majidkabir/Carbonara`, clasificado
`NO_INDEXADO`, está VIVO**: `raw …/main/README.md` da **200** y su primera línea es **`# Sootcase`**,
con *«Formerly Carbonara (renamed October 2026)»*; `LICENSE` **byte-idéntico** al de `Sootcase`
(sha256 `ffcca38841adb694`, 4.563 B).

🔑 **Sin la mitad (b) esta pasada habría publicado «147 de 150 indexados, 0 transitorios, clasificación
limpia» — y una de las tres muertes es falsa.** `Patrón 353` de la 152 se aplicó a sí mismo y funcionó.
**Y el subproducto cierra `152-G3`:** el README **sí** arbitra donde el HTML de github.com da 403 por
proxy ⇒ `Patrón 356`.

### `153-P4` — el único acierto de fondo, y el único de red cero

Las dos mitades del arreglo (cortar la ventana en la frontera de la 2ª concesión; elegir la versión por
**proximidad** y no por un orden de lista) dan **`LGPL-3.0-or-later`** para OTP con **0 regresiones**.
**Y el mismo arreglo destapó una trampa más grande que la cota:** un detector de `-or-later` sobre el
**fichero entero** diría que sí en **54 de 56** cuerpos GPL; v4.1 dice que sí en **4**. **50 falsos
(92,6 %)**, todos textos **verbatim** cuyo apéndice *«How to Apply These Terms»* lleva la frase **como
plantilla**. ⇒ `Patrón 355`.

## Cinco defectos, y tres los imprimió un control antes de puntuar nada

- **`153-D1`** 🔑 **Mi propia `153-P1` cumplió su bar con un caso que la KB ya tenía publicado.**
  Nada en la corrida lo señalaba: el barrido no sabe qué hay en `agents/top.md`. **Lo atrapó
  `grep -rn` sobre mis propios ficheros, ejecutado ANTES de escribir el veredicto.** **Un hallazgo no
  verificado contra el propio catálogo es un recuerdo, no una medición.**
- **`153-D2`** 🔴 **Mi barrido de 17 grafías publicó 22 ausencias y al menos 1 es FALSA.**
  `Project-OSRM/osrm-backend` sirve **`LICENSE.TXT`** (**extensión en MAYÚSCULA**), 1.297 B,
  **BSD-2-Clause en los bytes**. **Sólo se miró porque el campo `license` de la API —el canal que esta
  KB desconfía por oficio— decía que había licencia en 4 de las 22.** ⇒ `Patrón 357`.
- **`153-D3`** 🔑 **`cd X && nohup ./s.sh > log 2>&1 &` pone en segundo plano la LISTA `&&` ENTERA**,
  así que el `cd` ocurrió en una subshell y el `tail log` siguiente se ejecutó en **otro directorio**:
  *«cannot open barrido153.log»*. **Un barrido que SÍ estaba corriendo se leyó como un barrido que
  nunca arrancó**, y la reacción natural —relanzarlo— habría duplicado 2.550 peticiones.
- **`153-D4`** **Un `grep -i` para contar menciones de `license.txt` excluyó TODAS las líneas**, porque
  con `-i` el patrón de exclusión `LICENSE\.txt` tapa también la forma en minúscula. **Primer conteo:
  `0`** — que se habría publicado como *«esta KB nunca registró el caso»*, **exactamente lo contrario
  de la verdad (109)**. **El valor halagador otra vez, y otra vez por una opción de `grep`.**
- **`153-D5`** 🔴 **El campo `license` de la API acertó donde los bytes fallaron.** `retail` 89 midió su
  fallo **permisivo**, la 152 el **restrictivo**, y la 153 mide el caso que **invierte la moraleja**.
  🔑 **«La autoridad son los bytes» es cierto y es insuficiente: los bytes sólo mandan cuando se han
  ENCONTRADO, y el canal que dice si se encontraron es el otro.** ⇒ `Receta P153-1`.

## Huecos abiertos

- **`153-G1`** **`OpenCPN/OpenCPN` y `nvaccess/nvda`: 27 grafías, ninguna en 200**, y la API dice
  `GPL-2.0` y `NOASSERTION`. **Vivos, con licencia, y sin poder leerla.** No se tapa.
- **`153-G2`** La muestra aleatoria **no contenía `pydevcasts/travelai`**, el slug que esta KB sabe
  muerto. **Es honradez de la aleatoriedad, no cobertura:** `152-D7` se evitó (25 iniciales distintas,
  no un tramo) **al precio de no poder confirmar el caso conocido.** Las dos cosas no se tienen a la vez
  con n=150 sobre 1.084.
- **`153-G3`** **v4.1 sólo corre en `153-P4`.** `lector_v3_150.py`, `censo151.py`, `censo152.py` y
  `fechas152.py` **siguen con la ventana vieja** y con el `-or-later` sin acotar.
- **`144-G1`**, décima pasada: la región vive en el **frontmatter** y no en la **fila**. Cambio de
  esquema del compilador.

## Límites de fuente, re-medidos

- **FUNCIONA:** `gh api search/repositories` (da `stargazers_count`, `pushed_at`, `license.spdx_id` y
  `default_branch`), `raw.githubusercontent.com` **incluido `README.md` como árbitro de existencia
  (nuevo, `Patrón 356`)**, `WebSearch` (las 8 obligadas + 4 de geografía).
- **NO FUNCIONA:** `gh api repos/{slug}` → **403**; `https://github.com/{slug}` por HTML → **403**.
- **`curl -sI` no está roto** (`Patrón 305`), pero se usa `-o /dev/null -w '%{http_code}'`.
- **El JSON de error `422` sale por STDOUT** (`152-D3`): se valida por **FORMA DE SLUG**, nunca con
  `[ -n "$api" ]`. **Aplicado desde la primera línea del instrumento esta vez.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** antes de poder publicar. **Presupuestar el
  paso: sigue haciendo falta.**

## Fichas de esta pasada

- **Sondas de red:** ~**1.980** (150 slugs × 1–17 grafías con corte en el primer 200) + **450** de API
  (150 × hasta 3 lecturas) + ~**60** (9 candidatos) + ~**40** (árbitro README y grafías 18–27).
- **CERO red:** `153-P4` entero, sobre **274** cuerpos ya en disco.
- **Patrones nuevos:** **354–359** (6). **Recetas:** `P153-1..3`. **Defectos:** 5. **Huecos:** 3 nuevos.
- **Filas nuevas publicadas: 4**, de **9** candidatos; **5 rechazos declarados con su motivo**.
- **Celdas corregidas EN SU LÍNEA: 2** (`repos/foundations.md:654` y `:689`) **+ el bloque de código de
  `Patrón 343`**, enmendado de 15 a 18 grafías.
- **Ruido `#93`** presente en los **8** entregables; **+704 líneas y 2 deletions**, y **las 2 deletions
  son exactamente las 2 celdas corregidas** (`git diff --numstat`).
