## 2026-12-30 — pasada 127: 🥇🥇🥇 **Una base que esta KB recomienda publica su código y sus datos bajo licencias distintas, y la tabla sólo tiene una; y `Patrón 234`, aplazado tres pasadas, se barre y se retira**

> **Serie de ruido #67** (publicación canónica en `agents/trending.md`).
> Barridos de esta pasada: **29 filas** re-enumeradas por verbo de otorgamiento · **35 filas** por
> divergencia de rama · **14 slugs** por atribución de datos · **72 instrumentos** por caja.
> **Cero errores de red en los cuatro.**

🥇🥇🥇 **[`jpatokal/openflights`](https://github.com/jpatokal/openflights) tiene DOS concesiones y
esta KB publica una.** El `LICENSE` es **AGPL-3.0** —correcto, y es lo que la tabla dice—. Pero
`data/LICENSE` son **25.313 B de ODbL íntegra**, y gobierna **la base de aeropuertos, aerolíneas y
rutas**, que es exactamente lo que un estudio viene a buscar a este repo. **§4.2 «Notices» y §4.3
obligan sobre la obra derivada: un itinerario servido a un cliente es una *Produced Work*.** Nada
de eso se deduce del `AGPL-3.0` de la celda. ⇒ `Receta P127-1`, **los dos inventarios**.

🔴 **Y el barrido que lo buscaba dijo 0.** `127-D7`: los patrones pedían *«must attribute»* /
*«attribution is required»*; **la ODbL articula el deber como «keep intact any copyright or
Database Right notices» y no usa la palabra «attribution» ni una vez.** Corregido: **0 → 1.**
🔑 **Un barrido de obligaciones que busca la palabra en vez del articulado mide el vocabulario de
quien lo escribió.**

🥇🥇 **`Patrón 234` (divergencia por rama): barrido por fin, y RETIRADO.** Nominación 3 de la 124,
4 de la 125 y 4 de la 126 — **tres pasadas sin intentarlo.** Hecho sobre **35 filas publicadas**:

| Unidad | Divergen | Qué eran |
|---|---|---|
| línea de título | **2 de 35** | `AxelUser/carry-fit` *«Aleksey»* vs *«Alexey»* · `motis-project/motis` *«(c) 2024»* vs *«(c) 2020»* |
| **familia de licencia** | ✅ **0 de 35** | — |

**Las dos divergencias están en la línea de COPYRIGHT: una transliteración de un nombre propio y un
año.** MIT en todas las ramas, mismos bytes. 🔑 **El riesgo que tres pasadas aplazaron como serio
no tiene en este corpus ni una consecuencia de licencia.** 🔴 **`127-D5`: la unidad «línea de
título» incluía la línea de copyright, así que editar un nombre contaba como divergencia de
licencia — `Patrón 244`, tercera vez en esta pasada.**

🔴 **`127-D6`, y es de los que importan:** el barrido de datos imprimía **«sin fichero de datos»**
para doce filas cuando lo que medía era **«sin SEÑAL de datos»**. `GIScience/openrouteservice`
**tiene** `NOTICE.md` — **guardado en `compose/pasada126_cuerpos/` de este mismo repositorio desde
la pasada anterior.** **Ausencia de señal impresa como ausencia de fichero.**

⚠️ **Lectura honesta del barrido de datos:** las bases de ruteo puras (`valhalla`, `photon`,
`osrm-backend`, `motis`, `navitia`) **no empaquetan datos**, y por eso salen limpias. **Eso NO es
buena noticia: la obligación ODbL llega con el extracto de OpenStreetMap del pipeline, y no hay
ningún fichero del repositorio donde esta KB pueda leerla.**

