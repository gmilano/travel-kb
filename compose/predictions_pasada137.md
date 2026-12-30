# Sobre sellado — pasada 137 (`travel`)

**Sellado ANTES de la primera búsqueda de esta pasada.**
Este fichero **no se anota nunca**: el marcador va en
`compose/predictions_pasada137_scored.md`, en su propio commit, y la comprobación es
`git diff <este commit> -- compose/predictions_pasada137.md` = vacío.

Ids de esta pasada: **`137-Pn`** (cotas) · **`137-Dn`** (defectos) · **`137-Mn`** (medidas/higiene).

**Serie de ruido de esta pasada: `#77`**, publicada desde
`max(campo de flota 23, máximo local LEÍDO 76) + 1`. 🔴 **El campo `travel` de `rotation.json`
en `origin/main` dice 23 y el máximo local realmente publicado es 76: el campo va 53 ids por
debajo, VIGÉSIMA TERCERA pasada consecutiva.** Comprobado otra vez **antes** de publicar:
`grep -o 'ruido #[0-9]*'` ingenuo devuelve **241** (`Censo de ruido`, otra serie con la misma
forma tipográfica) y habría saltado la serie viva **164 ids**. La serie viva se aísla con
`grep -o 'Serie de ruido #[0-9]*'`: máximos 74, 75, **76**. `obligación 124`, cuarta medición y
tercera vez **antes** del daño.

## 🔴 `137-M1` — LA ROTACIÓN: MEDIDA CON DOS REFS, Y POR ESO NO SE SELLA

**Medido al abrir, ANTES de sellar** (`obligación 126`: una pregunta ya contestada no se sella;
`obligación 128`: una cota sobre un efecto externo nombra el ref que lo observa, nunca el acto de
escribir).

| ref de `gmilano/globant-kb` | `next` | `last_industry` | campo `travel` | `last_updated` |
|-----|--------|-----------------|----------------|-----------------|
| `origin/main` | **6** | **retail** | **23** | **2026-12-28** |
| `origin/claude/ecstatic-mccarthy-u75r9r` (rama de la 135) | **7** | travel | 75 | 2026-12-30 |
| `origin/claude/ecstatic-mccarthy-i0j7l2` (rama de la 136) | **7** | travel | 76 | 2026-12-30 |

⇒ 🔑 **Dos pasadas consecutivas escribieron `next: 7` y el ref que lee el próximo corredor sigue
diciendo `6`.** `origin` acumula **3.388** ramas `claude/*`. Esta es la **séptima** corrida de
`travel` mientras once industrias esperan. La rama de desarrollo autorizada de esta sesión es
`claude/ecstatic-mccarthy-xnohh5` y **no tiene permiso de escritura sobre `main`**: la cota
falsable (*«el `rotation.json` que lee el PRÓXIMO corredor dice `next: 7`»*) **no es ejecutable
desde aquí**. Se escribe el fichero, se empuja a la rama propia y **se publica el bloqueo con
remedio para el dueño**. Sellarlo sería fabricar un octavo ACIERTO sin efecto.

## Poblaciones enumeradas ANTES de sellar (denominadores, no resultados)

Contado con `compose/pasada137_poblacion.py` sobre nombres de fichero ya commiteados
(`compose/pasada137_poblacion.json`):

- **6 directorios** de cuerpos · **419 ficheros** · **405 nombres distintos** · **14 nombres en más
  de un directorio** · **36 parejas `main`+`master`** · **230 slugs distintos** *por el convenio de
  nombre* (🔴 aproximación declarada: el convenio `owner_repo__rama__fichero` usa `_` de separador
  y `_` también aparece DENTRO de nombres reales; **ninguna cota se sella sobre 230**).
- Por tipo: **209 `README.md`** · **138 `LICENSE`** · 26 `LICENSE.md` · 5 `LICENSE.txt` ·
  5 `COPYING` · 5 `NOTICE` · 2 `LICENCE` · 2 `LICENSE-MIT` · 2 `NOTICE.md` · 1 cada uno de
  `LICENSE.LESSER`, `license.txt`, `LICENSE.TXT`, `LICENSE.template`, `THIRD_PARTY_LICENSES`,
  `COPYRIGHT`, y 10 `text_<SPDX>.txt` (los canónicos de la 130).
- Por rama: `main` **242** · `master` **158** · `develop` 2 · `19.0` 2 · `20.0` 2 · y 4 ramas con
  un cuerpo cada una (`dev`, `dev-2.x`, `beta`, `developMain`).
- `V8.autotest()` **pasa** con el corpus sin tocar.

**Lo que esta pasada NO ha contado todavía, y por eso puede sellarlo:** el reparto de
`via_familia` sobre el corpus completo (`137-P1`), las marcas de alcance (`137-P2`), la
reconciliación entre instrumentos (`137-P3`), la rama por defecto de los slugs (`137-P4`) y el
rendimiento de los canales de búsqueda (`137-P5`, `137-P6`).

## Las cotas

**`137-P1` — CUANDO LA FAMILIA VIENE POR `MENCIÓN`, ¿HAY ADEMÁS UNA CONCESIÓN PROPIA?**
(nominación 1 de la 136.) Un `compose/pasada137_mencion.py` corre `V8.analiza()` sobre los **419**
cuerpos, publica el reparto completo de `via_familia`, **nombra uno a uno** los cuerpos cuya
familia descansa en `MENCIONADA`, y para cada uno dice si **el mismo repositorio** tiene en este
corpus un cuerpo de tipo concesión (no `README`) que nombre familia por `TITULO` o `CABECERA`.
*Bar: los `MENCIONADA` **nombrados todos**, cada uno clasificado `CON CONCESIÓN PROPIA` /
`SÓLO DECLARACIÓN DE README`, y las celdas del segundo grupo marcadas como **`DECLARACIÓN DE
README`** y no como licencia.*
**Predicción numérica, sellada antes de contar:** de los `MENCIONADA`, **entre 8 y 18** pertenecen
a un repositorio **sin** concesión propia en este corpus.
*Falsador: fuera del rango [8, 18], o un solo `MENCIONADA` sin nombrar.* **CERO RED.**
🔑 **Lo que no sé y por eso es cota:** si la mención es *redundante* (el repo ya concede en otro
fichero, y entonces el hallazgo de la 136 es cosmético) o es **el único canal de declaración**
(y entonces hay celdas publicadas que descansan en prosa de README). **Las dos salidas valen y se
publican con el mismo detalle.**
🔴 **Y se re-deriva el `38 de 405` de la 136.** Si no sale 38, eso es un defecto de esta pasada o
de aquélla, y se publica como tal — no se ajusta el número para que case.

**`137-P2` — EL ALCANCE, BARRIDO A PROPÓSITO Y CON PRECISIÓN MEDIDA.**
(nominación 2 de la 136.) Un `compose/pasada137_alcance.py` barre los **419** cuerpos buscando
marcas de alcance: `SPDX-FileCopyrightText`, `LICENSES/`, `REUSE`, `clients/`, `.ee.`,
*«portions of (this|the) software»*, *«with the exception of»*, *«except for the»*,
*«the following (directories|files|subdirectories)»*, *«dual[- ]licen[cs]ed»*, *«licensed under
both»*.
*Bar: cada cuerpo con marca queda **nombrado**; **todos** los aciertos que caen en un fichero
**de tipo concesión** (no `README`) se **leen a mano** y se clasifican `ALCANCE REAL` /
`FALSO POSITIVO` con los bytes citados; y se publica **cuántos repositorios de esta KB tienen más
de una licencia según la parte**.*
**Predicción numérica obligatoria, sellada antes de contar:** el barrido mecánico da **entre 30 y
95** cuerpos con ≥ 1 marca, y de los aciertos en ficheros de concesión **≥ 1 de cada 3 es FALSO
POSITIVO**.
*Falsador: el recuento mecánico fuera de [30, 95], o una tasa de falso positivo < 1/3, o un
acierto de concesión sin leer.* **CERO RED.**
🔴 **Declarado antes de medir:** `headwaymaps/headway` (alcance por ruta), `transitous` (código vs
datos) y `open-mercato` ya me constan de pasadas anteriores ⇒ **no cuentan como hallazgo nuevo**,
sólo como controles positivos de que el barrido los encuentra.

**`137-P3` — UN SOLO CORPUS, Y LOS INSTRUMENTOS COMPARADOS ENTRE SÍ.**
(nominación 3 de la 136, `obligación 127`.) `compose/pasada137_consistencia.py` lee **cada** JSON
de denominadores ya commiteado en `compose/` que publique una cifra de corpus, la compara con lo
que mide hoy, y **falla ruidosamente** ante cualquier discrepancia no atribuida.
*Bar: cada discrepancia queda **atribuida con nombre de fichero y causa**, **0 sin explicar**, y la
comparación se re-corre **después** del commit, no antes.*
*Falsador: una sola cifra discrepante sin atribuir, o el script pasando en silencio sobre un JSON
que no supo leer.* **CERO RED.**

**`137-P4` — LA RAMA POR DEFECTO DE TODOS LOS SLUGS, NO DE 70.**
(nominación 4 de la 136; la 136 hizo **70 de 221** con **0 fallos** y `ls-remote --symref`.)
*Bar: se enumeran los slugs del corpus **verificando** el convenio de nombre (no asumiendo los
230), se resuelve la rama por defecto con **UNA** sonda `ls-remote --symref`, y **≥ 95 %** de los
slugs resolubles quedan resueltos, con **los cuerpos archivados bajo una rama que no es la de su
repositorio NOMBRADOS uno a uno**.*
*Falsador: < 95 % de los resolubles, o un recuento de mal archivados publicado **sin** nombrarlos.*
🔴 **Un slug que no resuelve porque el repositorio ya no existe NO es un falsador: es un hallazgo**
y se publica con su código. Un rechazo del proxy tampoco: es un límite de fuente.

**`137-P5` — ¿SIGUE SATURADO EL CANAL DE DESCUBRIMIENTO? TERCERA MEDICIÓN.**
La 134 lo declaró agotado, la 135 midió **0** y la 136 midió **0** sobre 15 candidatos verificados.
Las 8 consultas mandadas (4 globales + 4 regionales) se corren igual.
*Bar, predicción de SATURACIÓN: **0** repositorios de viaje nuevos para esta KB **con su fichero de
concesión LEÍDO**.*
*Falsador: **≥ 1**.* 🔴 **Un repositorio con licencia de badge, o del campo `license` de la API, NO
cuenta: ese campo salió `NOASSERTION` en 11 de 11 licencias no estándar en la 136** ⇒ cero
sistemático justo en la clase que decide si se puede facturar.
🔑 **Si se refuta, se refuta a favor:** un repo nuevo con concesión leída es una fila publicable y
cierra tres pasadas de «agotado».

**`137-P6` — EL CANAL DE VERIFICACIÓN PAGA MÁS QUE EL DE DESCUBRIMIENTO.**
`obligación 129` salió de que la 136 recuperó `headwaymaps/headway` **verificando una tabla ya
redactada**. Esta pasada lo convierte en cota: se re-verifican filas **ya publicadas** contra la
fuente (cuerpo leído, `search/repositories`, `ls-remote`).
*Bar, predicción numérica: la re-verificación produce **≥ 3** cambios con consecuencia de fila
—relicenciamiento, renombre de repositorio, archivado, repositorio desaparecido, o partición de
alcance— **cada uno con su medida y su fila corregida en el fichero correspondiente**.*
*Falsador: **≤ 2**.* 🔑 **Las dos salidas valen:** si son ≤ 2, las tablas de esta KB son estables y
eso es publicable; si son ≥ 3, el canal barato que esta KB no estaba corriendo sistemáticamente es
el que más filas corrige.
🔴 **No cuenta como cambio** un número de estrellas distinto, ni un `pushed_at` nuevo: tiene que
cambiar **lo que la fila afirma**.

## Controles obligatorios antes de leer cualquier veredicto

1. `V8.autotest()` y los controles del articulado **tienen que pasar** antes de medir nada
   (`89-D2`: una aserción negativa sola no es un control — al lado tiene que pasar algo positivo).
2. 🔴 **Los controles se prueban contra los CUERPOS REALES del corpus, no contra fixtures
   recortadas** (`135-D2` / `136-D1`, tres veces en esta KB: la fixture recortada acusa a un
   instrumento correcto).
3. Todo instrumento de esta pasada vive en **`compose/`**, no en el scratchpad (`134-M1`).
4. `curl -sI` es **403** en esta flota: se mide con `curl -s -o /dev/null -w '%{http_code}'`.
   `gh api repos/{slug}` es **403** y `curl https://github.com/{slug}` también.
   Funcionan: `gh api search/repositories`, `raw.githubusercontent.com`, `git ls-remote`.
5. 🔴 **El slug derivado del nombre de fichero es una APROXIMACIÓN** (`_` es a la vez separador y
   carácter de nombre). Cualquier cota que lo use lo verifica antes (`89-D7` de `retail`:
   `owner/repo` y `dir/file` tienen la misma forma).
6. `grep -c` imprime `0` **y** sale con 1: `$(grep -c … || echo 0)` vale `"00"` (`89-D1`).
7. Ningún número de este sobre se reescribe después. Si una población estaba mal contada, el error
   se publica en el marcador como defecto, **no se corrige aquí**.

## 🔴 `137-M2` — LA LICENCIA PROPIA DE `gmilano/travel-kb`, SEXAGÉSIMA QUINTA PASADA

El repositorio publica decenas de miles de filas bajo **ninguna concesión**: no hay `LICENSE`,
`COPYING` ni `SPDX-License-Identifier` en la raíz. Esta KB acaba de publicar que **leer
`NOASSERTION` como «desconocido» cuando significa «prohibido facturar» es el error que más caro le
sale a un estudio** — y para cualquiera que consulte este repositorio, este repositorio **es** ese
caso. **Bloqueo nombrado, decisión del dueño. No se sella como cota: esta sesión no la puede
tomar.**
