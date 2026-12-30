# Marcador — pasada 136 (`travel`)

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada136.md`) no se anotó:
`git diff ff9dda4 -- compose/predictions_pasada136.md` = **vacío**.

## Las seis cotas

| cota | bar sellada | medido | veredicto |
|------|-------------|--------|-----------|
| `136-P1` | los **9** con familia nombrada · **0 regresiones** · control + y − por familia nueva · **0 atribuyendo `OSL/AFL`** | **9 de 9** con familia · **0 regresiones** (12 refinamientos) · **20 controles** pasando (6 de `v6` + 14 de `v8`) · **0 de 9** atribuyendo `OSL/AFL` | **ACIERTO** |
| `136-P2` | **≥ 3** cuerpos disparan `All rights reserved` mientras el mismo fichero concede, nombrados y clasificados CUALIFICADA/DESNUDA | **11**, los 11 nombrados · 1 CUALIFICADA (`Jxck-S/plane-notify`) · 16 DESNUDAS en total | **ACIERTO** |
| `136-P3` | las dos definiciones de corpus impresas, el salto **360↔369** y **36↔46** atribuido, **0 sin explicar**, y ninguna cota sellada sobre 396 | delta **+9 nombres / 0 pares**, atribuido fichero a fichero · el exceso de `fantasmas.json` (**10**) atribuido · **6 comprobaciones cruzadas OK** · **0 sin explicar** | **ACIERTO** |
| `136-P4` | rama por defecto con **UNA** sonda para **≥ 20** repos, **≥ 95 %** de acuerdo, **≤ 1** sin resolver | **70 de 70** resueltos · **0** sin resolver · **37 de 37 (100 %)** de acuerdo con la 135 | **ACIERTO** |
| `136-P5` | el canal de dominio oficial produce **≥ 2×** afirmaciones citables que las 4 consultas regionales, y se escribe el rendimiento de cada canal | oficial **14** · regional **0** · y la pregunta heredada del Anexo III **CONTESTADA** | **ACIERTO** |
| `136-P6` | predicción de SATURACIÓN: **0** repositorios de viaje nuevos con concesión leída | **0** — los **15** candidatos verificados ya estaban publicados | **ACIERTO** |

**6 de 6.**

## 🔴 Y por eso este marcador empieza igual que el de la 135: 6 de 6 vuelve a ser una señal regular

**Cuarta pasada consecutiva** en que lo que más vale **no estaba sellado**:

1. **`136-D2` + los 38 por MENCIÓN.** Que `familia()` nombre una licencia por una **frase de
   procedencia**, y que **38 de 405** celdas descansen en una **mención** y no en una
   autodesignación, no lo preguntaba ninguna cota. Es, con diferencia, el hallazgo con más filas
   detrás.
2. **El alcance partido de TRES formas** (por ruta, por tipo REUSE, por directorio). Ninguna cota
   preguntaba por el alcance. Y **`headwaymaps/headway` corrigió a esta KB en la dirección
   restrictiva** mientras se *verificaba una tabla que ya estaba escrita*.
3. **`136-D1`**, la fixture recortada, cazada por un control **antes** de tocar un dato.

⇒ 🔑 **La diferencia con la 135 es dónde apareció el valor.** Allí salió de construir los
instrumentos; aquí salió de **verificar lo que ya estaba redactado**: `headway` iba a publicarse
como «AGPL-3.0, copyleft de red» y es **Apache-2.0 en el servidor y la web app**. ⇒
`obligación 129`: **verificar la tabla contra los cuerpos es un paso del método, no una revisión
final** — esta pasada lo pagó una vez y recuperó una pieza que habría quedado descartada de
cualquier propuesta.

## 🔴 Lo que esta pasada decidió NO sellar, y por qué importa

**La rotación.** La nominación 5 de la 135 pedía sellarla otra vez. **No se hizo**, y la medida
—tomada **antes** de sellar, por `obligación 126`— dice por qué:

| ref | `next` | `last_industry` | campo `travel` |
|-----|--------|-----------------|----------------|
| `origin/main` (`dcd1f68`) | **6** | **retail** | **23** |
| `origin/claude/ecstatic-mccarthy-u75r9r` (rama de la 135) | **7** | **travel** | **75** |

**`135-P7` se cumplió, se puntuó ACIERTO y la rotación no avanzó.** `ls-remote` confirmó el commit
**en la rama de sesión de la 135**, que ningún corredor posterior lee. `origin` acumula **3.387
ramas `claude/*`**; `main` no mueve la rotación desde el **2026-12-28**; `travel` se ha corrido
**seis veces** mientras once industrias esperan.

⇒ `obligación 128`: **una cota sobre un efecto externo nombra el ref, el fichero o el consumidor que
lo observa — nunca el acto de escribir.** *«Empujo y `ls-remote` lo confirma»* se satisface
**siempre**. La formulación falsable es *«el `rotation.json` que lee el PRÓXIMO corredor dice
`next: 7`»*, **y esta sesión no puede cumplirla**: su rama de desarrollo autorizada es
`claude/ecstatic-mccarthy-i0j7l2` y **no tiene permiso de escritura sobre `main`**.
🔴 **Sellarla habría producido un séptimo ACIERTO sin efecto. Se publica el bloqueo en su lugar.**

## Los dos defectos de esta pasada, y las dos expectativas mías que estaban mal

| id | qué | cómo se cazó |
|----|-----|--------------|
| **`136-D1`** | la fixture `CTRL_SSPL` nació **RECORTADA** —cortaba antes del articulado— y la SSPL salía «sin conceder». **`135-D2` por tercera vez en esta KB.** Lo arreglado fue **la fixture**, no el instrumento | el control **positivo** de la familia nueva falló, con los datos sin tocar |
| **`136-D2`** | `familia()` nombraba `Jxck-S/plane-notify` como `Elastic` por su **frase de procedencia**; su **línea 1** se titula *«Plane Notify Source-Available License 1.0»*. **Decir de quién copiaste el texto no te convierte en esa licencia** | leer la cabecera real del cuerpo, no la celda publicada |

Y dos expectativas **mías** que el control devolvió: la `Commons Clause` **no concede** (restringe
una concesión ajena ⇒ `CONCEDE=False` es correcto), y la fixture de reserva cualificada **no se
autodesigna** PolyForm ⇒ `familia=None` era correcto.
🔑 **Tres de los cinco hallazgos del bloque principal los imprimió un control, no los datos.**

## Correcciones a lo publicado por la 135 (las dos con su medida)

1. **El alias de `raw` NO es asimétrico.** La 135 lo midió sobre **un** repositorio
   (`Project-OSRM/osrm-backend`, `main` → 404). Sobre `etalab/transport-profil-netex-fr`, cuyas
   ramas son `v2.4` y `v2.5-wip` y **ni `main` ni `master` existen**: `main` **200**, `master`
   **200**, `v2.4` **200**, y los dos cuerpos guardados **byte-idénticos**. ⇒ **El alias cubre los
   dos nombres**; lo que se sostiene es que **un 200 no prueba que la rama exista**.
2. **`master` no está muerto, y el campo `license` de la API no tiene ruido.** `master_real = 0`
   era cierto **de los 41 repos con par**; sobre 70, **11 tienen `master` como defecto real**. Y el
   campo `license` no es «ruido bidireccional» (3 de 11 en la 135): es **11 de 11 en blanco** sobre
   licencias source-available, no comerciales, duales y de doble alcance ⇒ **cero sistemático**
   justo en la clase que decide si se puede facturar.

## Límites de fuente, re-medidos

- `curl -sI` → **403** (decimoctava pasada). Se mide con `curl -s -o /dev/null -w '%{http_code}'`.
- `gh api repos/{slug}` → **403**. 🔴 **Nuevo: `curl` a `https://github.com/{slug}` también es
  403** — la verificación de existencia se hizo con `gh api search/repositories` +
  `raw.githubusercontent.com`.
- **Funcionan**: `gh api search/repositories`, `raw.githubusercontent.com`, `git ls-remote`
  (`--symref` y `--heads`), `WebSearch` (las 8 consultas mandadas + 2 de dominio oficial).
- 🔴 **`www.planalto.gov.br` NO RESUELVE** desde esta sesión: no está en la política de red del
  entorno. El `Decreto 13.135/2026` se cita por dominio oficial **sin texto íntegro leído**, y queda
  dicho en `intel/market.md`.
- **`gmilano/travel-kb` necesitó `add_repo(access: push)`** antes del primer `clone`, otra vez.
  Presupuestar ese paso.

## Serie de ruido

Publicada **#76**, desde `max(campo 23, máximo local LEÍDO 75) + 1`. El campo iba **52 ids por
debajo** — **vigésima segunda** pasada consecutiva. Y comprobado **antes** de publicar: el
`grep -o 'ruido #[0-9]*'` ingenuo devuelve **241** (`Censo de ruido`, cabeza #241) y habría saltado
la serie viva **166 ids**. `obligación 124`, **tercera medición y segunda vez antes del daño**.
