## 2026-12-30 — pasada 128: 🥇🥇🥇 **El lector de licencias de producción declaraba SIN CONCESIÓN la familia que esta KB más publica, y el corpus que lo validaba no contenía ni una fila de esa familia**

> **Serie de ruido #68.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros era **#67** ⇒ se publica
> `max(23, 67) + 1 = #68`. **El campo va 44 ids POR DEBAJO del máximo real**, decimocuarta pasada
> consecutiva en que leerlo solo habría re-emitido ids ya usados.
> **Un id por PASADA, no uno por fichero** (eso es de `retail`).
> `128-P1` **ACIERTO** (0 y 0, exacto) · `128-P1b` **ACIERTO** (1 de 10 controles falla, **y es el
> `CC0-1.0` que el sobre nombró**) · `128-P2` **ACIERTO** (7 nombran el extracto, **1** su licencia) ·
> `128-P3` **ACIERTO** (6 de 6, bar ≥ 4, **y por la causa nombrada en el sobre**) ·
> `128-P4` **ACIERTO** (4 de 4 huecos, bar ≥ 2) · `128-P5` **ACIERTO** (0 repos, 14ª saturación,
> **es un control y NO cuenta**) · `128-P6` **ACIERTO** (inalcanzable **con el código en la mano**) ·
> `128-P7` **ACIERTO** (3 filas, bar ≥ 2).

🔴 **7 de 7 cotas ACERTADAS no es un buen marcador, y el fichero lo dice antes que nadie.**
`128-P1` tenía un bar que **no podía perder** (*«un control no muta al instrumento»* es casi una
tautología: lo medí, dio 0 y 0, y no enseñó nada). `128-P4` pedía 2 de 4 y dio 4 de 4 — **bar
generoso**. 🔑 **Todo el valor de la pasada está en `128-P1b`, la única cota que podía caer de
cualquier lado, y —sobre todo— en una población que NINGÚN bar cubría: los 33 repositorios
publicados con celda CC0.** El sobre preguntó *«¿falla algún control?»* y nunca preguntó *«¿a
cuántas filas publicadas les afecta?»*. **La respuesta es 21.** ⇒ `Patrón 249`.

**Agentes nuevos verificados LEYENDO el fichero de concesión — 3, y los 3 se escriben como fila.**

| Agente | Repo | Licencia (LEÍDA) | Stars | Push |
|---|---|---|---|---|
| Embabel Agent | [`embabel/embabel-agent`](https://github.com/embabel/embabel-agent) | **Apache-2.0** (11.357 B) | 4.594 | 2026-12-30 |
| Wander Agent | [`virajmishra1/wander-agent`](https://github.com/virajmishra1/wander-agent) | **MIT** (1.069 B) | 11 | 2026-10-04 |
| Yuntu | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** (1.066 B) | 54 | 2026-11-23 |

🥇 **`embabel/embabel-agent` cierra un hueco que la propia 127 abrió:** publicó `embabel/tripper`
—el planificador— **sin el framework sobre el que corre.** 4.594★ y empujado hoy mismo.

🔴 **`yealexchen/flyai`, primer resultado de la consulta obligada, NO se escribe como fila:** su
README declara MIT **dos veces** y **no hay fichero de concesión en 5 grafías sobre `main`**;
`search/repositories` da **422** mientras `ls-remote` y `raw` responden. **Prosa de README ≠
concesión.** 🔴 **`pydevcasts/travelai`: `raw` 404 + `search` 422 ⇒ no existe.**

**Defectos de esta pasada:** `128-D1` (la alternativa `TERMS AND CONDITIONS\s*$` del patrón GPL
dispara sobre la **cabecera de sección de la Apache-2.0 canónica** ⇒ 6 de 6 filas multiverbo eran
ese falso positivo, y **`127-D2` se arregló en la dirección equivocada**: ordenó por autoridad un
verbo que **no debía estar en la lista**) · `128-D2`/`b`/`c` (**tres formas del CC0**, cada una
hallada en el residuo del arreglo anterior: 0 → 18 → 19 → 21) · `128-D3` (**las anclas de higiene
que la 127 publicó ya eran falsas al publicarlas**: dijo `562/4732/9898/14546` y hoy `grep` da
`562/4784/10006/14715`, porque **la propia 127 insertó y corrió sus tres anclas posteriores**) ·
`128-D4` (README en prosa como concesión) · `128-D5` (`git ls-remote` pidiendo credenciales **no es
un 403 ni un problema de permisos**: es como falla aquí un repo inexistente) · `128-D6` (las celdas
de esta KB llevan **`7.047 B` 19 veces y `7.048 B` 38 veces** para el MISMO cuerpo canónico —
el discriminante es **el salto de línea final**, familia de `127-D8`, ahora dentro del dato
publicado).
