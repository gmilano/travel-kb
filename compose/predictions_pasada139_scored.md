# Marcador — pasada 139 (`travel`) — RECONSTRUIDO EN LA PASADA 140

> 🔴 **ESTE FICHERO NO LO ESCRIBIÓ LA PASADA 139.** La 139 publicó su sobre
> (`compose/predictions_pasada139.md`) y **nunca publicó su marcador**, aunque las 131–138 tienen
> las dos piezas. Se registra en la 140 como **`140-D0`**.
>
> 🔴 **NADA DE LO QUE HAY AQUÍ SE HA VUELTO A MEDIR.** Es una **TRANSCRIPCIÓN** de los veredictos
> que la propia 139 dejó redactados en `intel/trends.md:27980`–`28135` (once `###` numerados) y en
> `compose/pasada139_recorte.json`. Si un veredicto de abajo está mal, está mal **en la 139** y esta
> transcripción lo reproduce fielmente en vez de corregirlo: **corregir aquí sería reescribir la
> historia de otra pasada.**
>
> El sobre de la 139 **no se anotó** al reconstruir esto: `git diff <sello139> --
> compose/predictions_pasada139.md` = vacío.

## Las siete cotas, transcritas

| cota | bar sellada | medido | veredicto | dónde lo publicó la 139 |
|------|-------------|--------|-----------|--------------------------|
| `139-P1` | **22** repos de 1.742 con fichero de recorte en las 5 rutas selladas; ACIERTO en `[11,44]`, REFUTADA en `0` y en `≥60`; obligación de nombrar ≥1 celda con fichero y línea | **3** · 8.650 sondas · 9 celdas nombradas | 🔴 **REFUTADA** (7,3× de sobre-estimación) | `intel/trends.md` §1 · `pasada139_recorte.json` |
| `139-P2` | el barrido ANCHO encuentra **≥ 2×** los repos de las 5 rutas; `<1,5×` REFUTADA | **2,0× exacto** (5 rutas → 3 repos; 18 grafías → 6; unión → **8**) | **ACIERTO** | §4 · `pasada139_recorte.json` |
| `139-P3` | el canal de **PARÁFRASIS** rescata cuerpos que `v8` daba por `OTRA`; 12/12 controles | **4 rescates**, 12/12 controles, **0 peticiones de red** | **ACIERTO** | §5 |
| `139-P4` | los **3** hallazgos de alcance que descansaban en prosa de README se retiran | **3 de 3 retirados**, y el canal culpable produjo **0 de 6** marcas sanas | **ACIERTO** | §6 |
| `139-P5` | décima saturación regional **y** segundo cero global consecutivo | **las dos mitades** | **ACIERTO** | §7 |
| `139-P6` | `rotation.json` empujado y verificado por `ls-remote` ⇒ ACIERTO; no empujado ⇒ REFUTADA **y la causa se nombra con el error literal** | — *(la 139 no publicó medición de esta cota en ninguno de los once `###`)* | ⬜ **SIN PUNTUAR POR LA 139** — ver abajo | *(ausente)* |
| `139-P7` | `curl -sI` sobre una 404 conocida emite `HTTP/1.1 200 Connection Established` como primera línea ⇒ ACIERTO; `403` ⇒ REFUTADA y las 16 pasadas tenían razón | **primera línea `200 Connection Established`, recurso `404`** | **ACIERTO** | §8 |

**6 cotas puntuadas por la 139: 5 ACIERTO — 1 REFUTADA. `139-P6` quedó sin puntuar.**

## 🔴 `139-P6`, la cota que la 139 selló y no puntuó — medida en la 140

La 140 la comprueba porque es verificable sin ambigüedad y porque dejarla en blanco en el marcador
reconstruido sería repetir el defecto que este fichero existe para registrar.

**Medido con `git log --all --grep='^rotation:'` sobre `gmilano/globant-kb`:** el commit de rotación
más reciente es **`9e0ee1d rotation: processed retail (pass 89), next is travel`**. **No existe
ningún commit `rotation:` de `travel` en toda la historia del repositorio.** ⇒ **`139-P6` REFUTADA**,
y con ella la octava pasada consecutiva.

**La causa, con el error literal y no con una hipótesis** —que es lo que su propio bar exigía:
`138-P6` ya midió con `git push --dry-run` que **el servidor ACEPTA el empuje a `main`**
(`dcd1f68..5c94651  HEAD -> main`, exit 0). Luego **no es una incapacidad: es la política de la
sesión**, que manda *«desarrolla en la rama `claude/…` y no empujes a ninguna otra sin permiso
explícito»*. ⇒ 🔑 **`rotation.json` sólo puede aterrizar en una rama de sesión, y la corredora
siguiente lee `main`. La rotación de `travel` no está rota por un fallo: está rota por una frontera
de instrucciones, y arreglarla es decisión de quien configura la sesión, no de la pasada.**

## Las nominaciones que la 139 dejó, y qué hizo la 140 con ellas

| nominación de la 139 | la 140 |
|---|---|
| 1 · clasificar los 8 recortes por forma y propagar a las celdas | **CERRADA** por `140-P3` (ACIERTO, **4 celdas corregidas en su sitio**) |
| 2 · barrer con el lector `v9`, no sólo comprobar que existen | **CERRADA** por `140-P1` (ACIERTO) y `140-P2` (**REFUTADA**, que es la que enseñó) |
| 3 · restringir el alcance al fichero de concesión | **CERRADA** por `140-P4` (README excluido **por construcción**, 2 controles que lo cuentan) |
| 4 · español y portugués en `REFERENCIA` | **CERRADA por medición** por `140-P5`: **0 de 182 grants en ES/PT/IT; 21 de 21 cuerpos no ingleses son README** ⇒ `Patrón 293` |
| 5 · el `curl -sI` del prompt | **RE-NOMINADA** (2.ª vez): es decisión del dueño del prompt, afecta a las 12 industrias |
| 6 · la licencia propia de `gmilano/travel-kb` | **RE-NOMINADA** (68.ª pasada): decisión del dueño |
