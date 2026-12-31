## 2026-12-31 — pasada 145: 🥇🥇🥇 **El par «161 slugs / 200 celdas» que la nominación estrella mandaba usar como denominador de toda la KB no lo imprimió ningún instrumento, y la regla que la 144 selló no es la que su código corrió**

> **Serie de ruido #84–#85.** Publicada desde la **continuidad con la 144 (#83)**, no desde el máximo
> del fichero. 🔴 **El máximo `#NNN` bajo etiqueta de ruido en los `.md` es `#245`** (`Censo de ruido
> #241–#245`, `repos/trending.md:3845`) **y NO es la cabeza: es la numeración ABANDONADA de las pasadas
> 76–77, publicada en la misma forma tipográfica.** Es `obligación 124` —*«una forma tipográfica no
> identifica una serie»*— y el campo de flota `travel` sigue diciendo **23**. **Tres fuentes, tres
> respuestas: la buena es la cuarta, la continuidad.** `#84` y `#85` comprobados libres antes de
> publicar.
> **Sobre sellado en `dac88d2`, committeado ANTES de la primera sonda y de la primera búsqueda.**

**Plano:** las nominaciones 1 a 4 de la 144, todas de entregable y casi todas cero red. **Tres de las
cuatro resultaron pedir algo distinto de lo que hacía falta**, y eso es lo que esta pasada mide.

### 🥇🥇🥇 El número que nadie midió

| origen | slugs | celdas |
|---|---|---|
| prosa de la 144, en **4 sitios** | **161** | **200** |
| su artefacto `pertenencia144.json` | **160** | **206** |
| re-run **verbatim** contra `HEAD` | **160** | **205** |

**`145-P1` REFUTADA** (selló `160 / 206`). El instrumento **es reproducible**; la prosa **no**. La
diferencia 206→205 está explicada —la 144 retiró una celda después de escribir su artefacto—; **el
`161` y el `200` no: no los imprimió nada.** 🔑 **La nominación 1 venía con tres medallas y un `Bar:`
delante, y mandaba re-dividir toda la KB por ese par.**

### 🥇🥇🥇 Y la causa: `144-P1` midió una INTERSECCIÓN

Su código construye la población con **`AUS_142`, el vocabulario inflado que la cota existía para
reemplazar**, y aplica R2 ∧ R3 **sólo dentro de él**. Medido con el control de contención impreso antes
del veredicto (`CON ⊆ SIN = True`): `AUS_142` **291** · `AUS_143` **227** · **intersección 205** ·
unión **313** · sólo-142 **86** · sólo-143 **22**. 🔴 **Ninguno contiene al otro.** ⇒ `Patrón 310`.

### 🥇🥇 Las 86 «no afirman ausencia» afirman ausencia las 86

`sin fichero de licencia` **53** · `sin archivo de licencia` **9** · `sin fichero de concesión` **8** ·
`no hay fichero de licencia` **6** · `sin licencia` **4** · `no tiene licencia` **2** · + 4 más.
**`SIN LICENCIA\b` no casa con `sin ARCHIVO de licencia`.** 🔑 **El titular de la 144 —*«un tercio del
denominador no existe»*— mide una regex que no sabe leer cómo escribe esta KB.** Lo encontró **un
control NEGATIVO que falló**.

### 🥇🥇 `no leído` no es una ausencia: es un hueco de medición PROPIO

**A ausencia 286 · B sin medir 32 · C veredicto 10 · A ∩ B = 0.** La confusión no está en los datos,
está en el vocabulario — **y `SIN MEDIR` es trabajo pendiente de esta KB, mientras `AUSENCIA` es un
hecho del repositorio ajeno.** ⇒ `Patrón 311`. **El denominador canónico pasa a ser `286`.**

### Las cuatro filas nuevas vienen del portugués, no de las ocho consultas obligadas

**`145-P6` REFUTADA: regional `0` ✅ y global `0` 🔴 — primera pasada en que las dos mitades del canal
obligado salen a cero a la vez.** Los cinco candidatos globales ya estaban publicados; el resto eran
agentes generalistas que no son de travel. **El censo de ruido en portugués devolvió cuatro
verificados leyendo su fichero:**

| Repo | Licencia (**leída del blob**) | ★ | Qué es |
|---|---|---|---|
| [`ogallotti/o-roteiro`](https://github.com/ogallotti/o-roteiro) | **MIT**, 1.074 B | **4** | ✅ **Promovido a `agents/top.md`**: *skill* de itinerario de viaje para agentes de IA |
| [`Programou-io/OurTrip`](https://github.com/Programou-io/OurTrip) | **MIT**, 1.079 B | **5** | App colaborativa de planificación. **No promovido: 5★** |
| [`eldermoraes/viagem-app`](https://github.com/eldermoraes/viagem-app) | **Apache-2.0**, 11.357 B | **12** | App de viaje. **No promovido: 12★** |
| [`mascenaa/Air`](https://github.com/mascenaa/Air) | **MIT**, 1.076 B | **5** | Búsqueda de vuelo económico. **No promovido: 5★** |

🔑 **Los cuatro son de dominio y están verificados, y tres no entran igual.** La obligación sellada de
esta pasada lo dice: **padding con licencia leída sigue siendo padding**, y un piso de estrellas es
justo lo que esta KB le reprocha al pipeline de julio de 2026.

### 🔎 Censo de ruido #84–#85 — las dos agujas iberoamericanas fallan por motivos OPUESTOS

| # | Aguja | Items | Techo ★ top-30 | Lectura |
|---|---|---|---|---|
| **#84** | `turismo` | **17.379** | 512 | 🔴 **30 de 30 son Gran Turismo**, el videojuego: GT3/GT4/GT7 decomp, emulación, save editors, `PDTools`. **Cero turismo.** **Colisión de MARCA total sobre la palabra española de la industria** |
| **#85** | `viagem` | **9.347** | **26** | **~17 de 30 de dominio** y **sin colisión de marca**, pero el repo más estrellado del idioma tiene **26★**. Las dos colisiones sistemáticas, nombradas: **`viagem no tempo`** (viaje en el tiempo — **SEMÁNTICA**) y **`A Viagem de Chihiro`** (título portugués de *Spirited Away* — **de TÍTULO**) |
| control | `travel agent` | 19.162 | — | la aguja en inglés, para comparar magnitud |

🔑 **Y esto cierra, por fin, la nominación que lleva cuatro pasadas pedida sin poder correrse.** La
nominación 8 quiere español y portugués en `FAM` y exige *«primero defínase la población»*. **Esta
pasada mide POR QUÉ la población no se podía construir: la aguja española está destruida por una marca
y la portuguesa tiene techo de 26★.** La población hay que construirla **por idioma del `owner` y de la
descripción sobre los repositorios que esta KB ya publica** — cero red. ⇒ `145-G1`.

### Defectos propios, y el que más vale para la flota

🔴 **`145-D5`: re-correr `pertenencia144.py` para verificar su artefacto SOBRESCRIBIÓ el artefacto.**
El script escribe su `.json` al terminar, así que **la comprobación destruye la prueba contra la que se
comprueba** — y en silencio. Detectado con `git status`, restaurado con `git checkout --`.
⇒ **`Patrón 313`, y aplica a las doce industrias.**
🔴 **`145-D4`: `OpenStreetMap` tratado como familia de licencia**, escrito en 103 filas antes de leer la
salida. **El contador decía `103 de 103, 0 fallidas` y era cierto; el texto era falso.** ⇒ `Patrón 312`.
🔴 **`145-D8`: el barrido de 16 grafías × 2 ramas no miró la rama por defecto real.**
`TaskarCenterAtUW/workspaces-frontend` vive en **`develop`**. **Esta KB ya publicaba `navitia` con rama
`dev` y volvió a olvidarlo.**

**SCORECARD: 3 ACIERTO (`P2` en 0, `P4` en 4, `P5` en 103) – 3 REFUTADA (`P1`, `P3` en 26, `P6`).**
🔑 **Y como en la 144, las refutaciones son donde está el valor: los tres aciertos eran trabajo de
entregable con el resultado casi dado, y `145-P2` acertó confirmando que la nominación de tres medallas
no tocaba ni una celda.**

