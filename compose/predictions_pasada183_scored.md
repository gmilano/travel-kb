# Puntuación — pasada 183 (`travel`) — 2027-01-01

Sobre sellado en **`5646f3b`**, **commit propio anterior al de contenido y anterior a la primera
`WebSearch`**. **El sobre no se anotó** (verificable con
`git diff 5646f3b -- compose/predictions_pasada183.md` = vacío).

**Marcador: 3 ACIERTO / 2 REFUTADA.** **Las dos refutadas son `P1` y `P3`, y `P3` es la comparativa.**

| Id | Veredicto | Medida |
|---|---|---|
| **`183-P1`** | 🔴 **REFUTADA** | **1 de 8.** La cota pedía **≥ 2** re-descubrimientos entre los 8 items marcados con 🔴 de los sobres 178–182. Desglose: **5 REPETICIÓN AUTODECLARADA** (la rotación, que se anuncia como *«23.ª/25.ª/26.ª/27.ª/28.ª pasada»* y además *«no se puntúa»*), **1 CITA EXPLÍCITA** (181 § 5 nombra `Patrón 436` por su número), **1 PARCIAL** (181 § 4 contra `Patrón 319`: la regla estaba, el mecanismo no) y **1 RE-DESCUBRIMIENTO real** (182 § 4 ⇢ `Patrón 441`, confesado por `182-D1`). 🔑 **`182-D1` estaba más cerca del caso aislado que del «orden de trabajo equivocado»: la nominación 1 apuntó el instrumento a la población equivocada.** **Hallazgo NO sellado que salió buscando ahí:** `Patrón 443` (pasada 181) **re-publica la regla de `Patrón 436`** (pasada 180) con la cláusula *«no es ciega: es inválida»* casi literal y **sin citarlo** ⇒ `Patrón 450`. **No cuenta para la cota: `443` es un patrón, no uno de los 8 items** |
| **`183-P2`** | ✅ **ACIERTO** | **88 de 88 descargados a `200`** (la cota pedía ≥ 80) **y VERSIONADOS** en `compose/code/p183-oro/cuerpos/` (908 KB), con **cero deriva de bytes** contra `descarga182.log` ⇒ reconstrucción fiel. **Las 42 que faltaban, adjudicadas a mano leyendo los cuerpos.** Exactitud sobre las **88 completas**, con **la misma métrica que la 182** (reproduce 26,1 / 32,6 / 50,0 / 13,0 al decimal): **A 47/88 = 53,4 % · B 50/88 = 56,8 % · C 58/88 = 65,9 %** ⇒ **las tres SUBEN** respecto de su cifra sobre las 46 en disputa, como predijo el sobre |
| **`183-P3`** | 🔴 **REFUTADA** — y era **la comparativa** | **35 de 42 (83,3 %)** contra una cota de **≥ 38 (90,5 %)** ⇒ **gana H-MODO-COMÚN**: el acuerdo de los tres brazos **no es evidencia de acierto**. **Cláusula dura cumplida: el mecanismo compartido está NOMBRADO y contado** — **6 de los 7 fallos son de COMPOSICIÓN** (los tres casan un token de familia y no leen elementos ni versión: **3× elemento `SA` soltado**, **2× la cadena canónica ausente** → `UNKNOWN`, **1× versión tomada del nombre de familia**, MPL-1.1 leída como 2.0) y **1 de 7 es cardinalidad**, ya cubierta por `Patrón 449` ⇒ `Patrón 452` + `Patrón 453` |
| **`183-P4`** | ✅ **ACIERTO** | **Las 4 regresiones nombradas en `182-D3`/`182-D4`, resueltas** (`openmrs/openmrs-core` y `tsegers/opendeco`, SPDX pisando cabecera; `kish210/airload` y `meleknurb/agentic-trip-planner`, EULA perdido) **y 2 más de la cláusula de orden BSD/W3C/GNU** (`w3c/baggage`, `wiedehopf/readsb`). **Prueba de regresión sobre las 46: 10 MEJORA, 0 REGRESIÓN, 0 NEUTRO**; el brazo C pasa de **23/46 a 32/46** (la cota exigía no bajar de 23) y de **58/88 a 67/88** |
| **`183-P5`** | ✅ **ACIERTO**, y era **la menos perdible**, dicho en el sobre | Las **8 filas `MULTI`** admiten `{familia, ámbito}` en los tres ficheros. **Cláusula dura cumplida, y la respuesta CONTRADICE lo que la nominación suponía:** el ámbito de `OpenTripPlanner` **no es «módulo A vs módulo B»** sino **«obra propia vs obra INCORPORADA»** — la concesión propia es **LGPL sobre el programa entero** y el **Apache-2.0 cubre obra de terceros nombrada una a una** (OneBusAway/Brian Ferris, Google, Codemass, Laurent Grégoire, JH Labs) ⇒ **no se puede tomar «el trozo Apache»**. **Y el duplicado por caja, resuelto:** `ls-remote` a los dos da **el mismo HEAD `62e7d1f9…` en la misma rama `0.10.x`** ⇒ **son un repositorio, y el corpus de 88 tiene 87 distintos** |

## Lo que el sobre se equivocó al creer, dicho aquí

1. 🔴 **`183-D6` — el § 1 declaró una convención «RE-MEDIDA EN CÓDIGO» que no medí con el comando que
   cité.** Escribió *«línea 15 en `agents/trending.md`, línea 14 en `repos/trending.md`»* **y añadió
   que las secciones de la 182 «movieron el punto de inserción»**. **Falso: son 17 y 16 — exactamente
   las que midió la 182.** Salió de ojear un `sed -n '12,18p'` en vez de correr el
   `grep -n '^## 20' | head -1` que el propio § nombraba. 🔑 **Es el peor sentido del error: inventé un
   CAMBIO, y «ha cambiado desde la última medición» es justo lo que hace creíble una medida falsa.**
   **Lo paró un `assert` en el script de inserción, no una relectura.**
2. 🔴 **`183-D1` — una de las tres correcciones que sellé NO LLEGABA A DISPARAR, y el marcador la dio
   por buena.** Sellé *«W3C y el aviso GNU antes que la frase de cuerpo de BSD»* y la implementé en la
   etapa de **cuerpo**; el fallo ocurre en la etapa de **cabecera**. El primer informe decía
   *«6 MEJORA, 0 REGRESIÓN»* — **impecable, y sin los dos repositorios que la corrección existía para
   arreglar.** ⇒ `Patrón 457`: **«cero regresiones» es compatible con «cero efecto».**
3. 🔴 **La cota `183-P2` eligió una métrica que castiga acertar mejor que el oro.** Elegí igualdad
   exacta **a propósito**, para que las cifras fueran comparables con las de la 182 — y lo son. Pero al
   brazo E le deja **4 «regresiones» que son REFINAMIENTOS** (`CC-BY` → `CC-BY-4.0`). **Hubo que
   publicar dos métricas.** ⇒ `Patrón 456`, y **nominación 4 de la 184**.

## Cumplimiento de la regla de sellado

- **Perdibles declaradas: 4 de 5** (`P1`, `P2`, `P3`, `P4`), y **se perdieron 2** ⇒ la declaración
  **era sincera**, no decorativa.
- **Comparativa: 1** (`183-P3`), **falsable en los dos sentidos** y **no satisfacible haciendo el
  encargo** — adjudicar las 42 era el trabajo de `P2`; *qué significa el acuerdo* no se responde
  adjudicando. **Se perdió, que es exactamente para lo que se sella una comparativa.** **Segunda pasada
  seguida en que la única (o la principal) refutada es la comparativa.**
- **Población medida antes de sellar para las cinco** (§ 5), y **cobró por cuarta pasada consecutiva**:
  el § 4 **le devolvió a `183-P2` el presupuesto de red que su propia nominación le negaba**
  (*«los 88 cuerpos ya están descargados»* era **falso**: no estaban versionados ⇒ `Patrón 454`), y el
  § 5 **metió el duplicado por caja de la nominación 6 dentro de `183-P5`** en vez de gastar una cota
  aparte en él.
- **Cláusula `182-D2` aplicada:** `P2`, `P3` y `P4` son cotas sobre un clasificador y **las tres se
  puntuaron contra el patrón de oro adjudicado a mano**, ninguna contra el estado publicado. 🔑 **Y la
  cláusula mostró su propio límite**: el oro **también tiene granularidad**, así que puntuar contra él
  premia *parecerse al oro*, no *acertar* ⇒ `Patrón 456`.
- **La menos perdible era `183-P5`** —dicho en el sobre, no a posteriori— **y acertó**. Por eso llevaba
  la cláusula *«por componente»*, que es **la que produjo el hallazgo**: la respuesta resultó ser que
  **no hay reparto por componente**.
- **El marcador NO es perfecto**, así que la cláusula de la 181 (*«si cierra perfecto, decir qué cota
  era menos perdible de lo que el sobre creía»*) **no aplica**.
- 🔑 **3–2 es mejor pasada que el 4–1 de la 182**, y conviene decir por qué: **las dos refutadas
  enseñaron más que los tres aciertos.** `P1` mostró que la nominación estrella de la 182 **medía la
  población equivocada**; `P3` mostró que **el acuerdo entre instrumentos emparentados no verifica
  nada**, y de ahí salió el eje de la composición, que es **el hallazgo de la pasada** y el que corrigió
  dos piezas fundacionales que estaban filadas como `UNKNOWN`.
