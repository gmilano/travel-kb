
## Añadido 2026-12-31 (pasada 145) — el número que la nominación estrella mandaba dividir no lo imprimió ningún instrumento, y la regla que la 144 selló no es la que su código corrió

> **3 ACIERTO – 3 REFUTADA.** Y como en la 144, **el valor está en las refutaciones**: las tres
> confirmaciones eran trabajo de entregable con el resultado casi dado, y las tres refutaciones son las
> que cambian lo que esta KB puede afirmar.

### 1. 🥇🥇🥇 `145-P1` REFUTADA — tres números para una sola medición, y el publicado no es ninguno

| origen | slugs | celdas |
|---|---|---|
| prosa publicada por la 144, en 4 sitios | **161** | **200** |
| su artefacto committeado `pertenencia144.json` | **160** | **206** |
| re-run de `pertenencia144.py` **verbatim** contra `HEAD` | **160** | **205** |

El sobre predijo `(160, 206)` y midió `(160, 205)` ⇒ **REFUTADA**. La diferencia de una celda está
explicada (la 144 retiró una celda **después** de escribir su artefacto). **Lo que no tiene explicación
es el par publicado:** `161` y `200` no los imprimió nada. 🔑 **El instrumento es reproducible —160
slugs las dos veces—; la prosa no.** Y la nominación 1 de la 144, con tres medallas y un `Bar:`
delante, mandaba **re-dividir toda la KB por ese par**. ⇒ `Receta P145-3`.

### 2. 🥇🥇🥇 `145-D1` / `Patrón 310` — la población estaba filtrada por el vocabulario que venía a reemplazar

El sobre de la 144 selló R1 ∧ R2 ∧ R3 sobre *«las 3.134 filas entregables con slug»*. Su código corre
R2 ∧ R3 **sólo dentro de `AUS_142`**, el vocabulario inflado:

```python
f142      = [r for r in filas if AUS_142.search(r["linea"])]   # la PUERTA
for r, s in celdas142:                                          # R2 y R3, ya dentro
```

| conjunto | celdas |
|---|---|
| `AUS_142` ∧ R1 ∧ R2 | **291** |
| `AUS_143` ∧ R1 ∧ R2 — **la regla sellada** | **227** |
| **intersección — lo que corrió, publicado como «200»** | **205** |
| unión | **313** |
| sólo `AUS_142` | **86** |
| sólo `AUS_143` | **22** |

🔴 **Ninguno contiene al otro.** ⇒ **`Patrón 310`: nunca se filtre una re-enumeración con el
vocabulario que la re-enumeración existe para reemplazar. La puerta decide el resultado antes de que
la regla nueva opine.**

### 3. 🥇🥇 Las 86 «no afirman ausencia» afirman ausencia las 86, y lo dice su propia grafía

`sin fichero de licencia` **53** · `sin archivo de licencia` **9** · `sin fichero de concesión` **8** ·
`no hay fichero de licencia` **6** · `sin licencia` **4** · `no tiene licencia` **2** ·
`no hay archivo de licencia` **2** · `sin concesión` **1** · `no tiene fichero de licencia` **1**.

**`SIN LICENCIA\b` no casa con `sin ARCHIVO de licencia`.** 🔑 **El titular de la 144 —*«un tercio del
denominador no existe»*— no mide un denominador inflado: mide una regex que no sabe leer cómo escribe
esta KB.** Se encontró porque **un control NEGATIVO falló**: se esperaba que las dos regex vieran
`sin archivo de licencia`, y una no la veía. **El control que falla es más barato que el hallazgo que
no se busca.**

### 4. 🥇🥇 `145-D6` / `Patrón 311` — `no leído` no es una ausencia, es un hueco de medición PROPIO

| clase | qué afirma | celdas |
|---|---|---|
| **A — AUSENCIA** | el dueño no concedió nada | **286** |
| **B — SIN MEDIR** | **esta KB** no abrió el fichero | **32** |
| **C — VEREDICTO** | «no usar», causa fuera del token | **10** |
| **A ∩ B** | | **0** |

🔑 **`A ∩ B = 0`: la confusión no está en los datos, está en el vocabulario.** Y es la más cara
posible: **`SIN MEDIR` es trabajo pendiente de esta KB; `AUSENCIA` es un hecho del repositorio ajeno.**
Contarlos juntos hace que el trabajo propio sin hacer parezca un defecto del mercado. **Las 32 están
citadas con fichero y línea** e incluyen `apache/ofbiz`, `krayin/laravel-crm`, `camunda/camunda`,
`OFA-Sys/Chinese-CLIP` y `cquest/aixmParser`.

**El denominador canónico que esta pasada deja: `286`.** Es el único de los siete valores que responde
a *«¿cuántas celdas dicen que el dueño no concedió nada?»*; los demás responden a *«¿qué casó mi
regex?»*.

### 5. `145-P2` ACIERTO en 0 — la nominación de tres medallas no tocaba ni una celda

Sellado `2`, ACIERTO `[0,5]`, **medido `0`**. Añadir `de patente` y `de marca` al lookahead de `AUS`
**no hace caer ninguna celda**, y la figura `sin licencia de patente|marca` aparece **0 veces en los
ocho ficheros**. 🔑 **Era el prerrequisito declarado de la nominación 1 —*«re-dividir con una regex
rota sólo mueve el error de sitio»*— y la regex no estaba rota por ahí: estaba rota por el otro lado,
por `sin ARCHIVO de licencia`, que la 144 no miró.** Un ACIERTO que confirma que el trabajo pedido era
innecesario **es un resultado útil y no es un buen resultado**: el bar se cumplió sin explicar nada,
exactamente como `89-P1` de `retail`.

### 6. `145-P3` REFUTADA en 26 — hay más cifras publicadas sobre el denominador inflado de las previstas

Sellado `9`, ACIERTO `[4,18]`, **medido `26`** líneas en **6 ficheros** que citan `238` o `300` como
denominador de ausencias. 🔴 **No se re-escriben**, por la lección estrella de la 144 (`144-P2`): de 19
celdas que la 143 mandó retirar, **18 eran el acta de una corrección ya hecha** y retirarlas habría
borrado la prueba. La lista está en `denominador145.json`.

### 7. `145-P4` ACIERTO en 4 de 5, y la quinta nunca fue un par

Sellado `5 de 5`, ACIERTO `[4,5]`, **medido `4`**. 🔴 **`agents/top.md:8090` no se partió**: su segundo
slug es una **referencia cruzada** (*«No confundir con `alibaba-flyai/flyai-skill`»*), no un componente.
**`Receta P144-1` prescribió partir cinco filas y una de las cinco no era un par** — `R2` la excluye por
el motivo correcto (es ambigua **para una máquina**) y la receta prescribió el arreglo equivocado.
⇒ `145-D7`, `Receta P145-2`.

**Y las dos cosas que la partición hizo visibles:** el `MIT (1.083 B)` que `verticals/solutions.md:3318`
publicaba para el par IWXXM+BUFR4 **es de `BUFR4`**, y la ausencia es de **`iwxxm`, que es el que la
norma OBLIGA a usar** (`144-D3` cerrado con los dos blobs y el byte-count coincidente); y el par de
`TaskarCenterAtUW` es **asimétrico**: backend MIT, **frontend 0 de 41 rutas**, es decir **la mitad que
ve el cliente no es redistribuible**.

### 8. `145-P5` ACIERTO en 103 de 103 — el único hueco de esta KB que es puro entregable

Las 103 filas que citan un repo con obligación de producto **ya dicen qué obliga a hacer**, con el deber
concreto por familia y sin cambiar el número de columnas de ninguna tabla.
🔴 **Y la corrección que hizo falta, `145-D4` / `Patrón 312`:** la lista `OBLIG` sellada por la 144 mete
**`OpenStreetMap` entre las familias de licencia**. **No lo es: es una fuente de datos.** Las filas que
casan sólo ese token llevan Apache-2.0, MIT, GPL-3.0 o EUPL-1.2 — **ninguna ODbL** — y una ni siquiera
es un repositorio. Re-escritas: **97 `⚖️ Obligación de producto` + 6 `⚖️ Obligación sobre el DATO (no
sobre esta licencia)`**. 🔑 **La obligación de OSM es real, pero recae sobre el DATO, no sobre el código
que lo lee — y ésa es justo la distinción que el entregable necesita.**

### 9. `145-P6` REFUTADA — primera pasada en que las DOS mitades del canal obligado salen a cero

Sellado: regional `0` **y** global `≥ 1`. Medido: **regional `0` ✅ · global `0` 🔴**. Los cinco
candidatos que devolvieron las consultas globales —`Trunks820/Yuntu`, `Danceiny/gotry`,
`RajveerSingh-24/ai_travel_agent`, `pydevcasts/travelai`, `tourgeek/tourgeek`— **ya están publicados en
esta KB**, y el resto eran agentes generalistas (OpenClaw, Hermes, OpenHands, browser-use, LangChain,
CrewAI) que **no son de travel**.
🔑 **Lo que sí devolvió repositorios nuevos fue el censo de ruido en portugués: cuatro, verificados
leyendo su fichero.** ⇒ **el canal obligado no está midiendo el mercado; está midiendo el inglés**, que
es el hallazgo de la pasada 103 (268 repos en CJK frente a 0 de las ocho consultas) **repetido en otro
idioma y en otra región.** ⇒ `Receta P145-3`.

### 10. 🔴 `Censo de ruido #84–#85` — las dos agujas del castellano y el portugués fallan por motivos opuestos

| aguja | items | techo ★ top-30 | lectura |
|---|---|---|---|
| **`turismo`** | **17.379** | 512 | 🔴 **30 de 30 son Gran Turismo**, el videojuego. **Cero turismo.** Colisión de MARCA total |
| **`viagem`** | **9.347** | **26** | ~17 de 30 de dominio, **y el repo más estrellado del idioma tiene 26★**. Sin colisión de marca, **con techo** |
| `travel agent` (control) | 19.162 | — | la aguja en inglés, para comparar magnitud |

**Las dos colisiones sistemáticas del portugués, nombradas:** `viagem no tempo` (viaje en el tiempo —
colisión **SEMÁNTICA**, no de marca) y `A Viagem de Chihiro` (título portugués de *Spirited Away* —
colisión de **TÍTULO**). 🔑 **Y la consecuencia para la nominación 8, que lleva cuatro pasadas pedida:
la población de español/portugués NO se puede construir con una aguja de palabra clave** — una está
destruida por una marca y la otra tiene techo de 26★. **Hay que construirla por idioma del `owner` y de
la descripción sobre los repositorios que esta KB ya publica, que es cero red.** ⇒ `145-G1`.

### 11. Defectos de esta pasada, con lo que cada uno enseña

- **`145-D1`** la **puerta**: R2∧R3 aplicados dentro de `AUS_142`. ⇒ `Patrón 310`.
- **`145-D2`** los dos vocabularios **no se contienen**: 291 y 227, intersección 205, unión 313.
- **`145-D3`** las referencias `fichero:línea` de la 144 **quedaron corridas por las inserciones de esta
  misma pasada**; las filas se re-derivaron contra `HEAD`. **Una referencia por línea caduca con la
  primera inserción que la precede, y esta KB publica miles.**
- **`145-D4`** 🔑 **propio, y atrapado por leer la salida en vez del contador**: `OpenStreetMap` tratado
  como familia de licencia, escrito en 103 filas antes de mirar el resultado. ⇒ `Patrón 312`.
- **`145-D5`** 🔑 **el que más vale para la flota: re-correr un instrumento para verificar su artefacto
  SOBRESCRIBIÓ el artefacto.** La comprobación destruye la prueba contra la que se comprueba. Detectado
  con `git status`, restaurado con `git checkout --`. ⇒ `Patrón 313`.
- **`145-D6`** `no leído` dentro de un vocabulario de «ausencia»: **32 celdas** que declaran un hueco de
  medición propio contadas como hecho ajeno. ⇒ `Patrón 311`.
- **`145-D7`** `Receta P144-1` mandó partir una fila que **no era un par**.
- **`145-D8`** el barrido de 16 grafías × 2 ramas **no miró la rama por defecto real**:
  `workspaces-frontend` vive en `develop`. **Esta KB ya publicaba `navitia` con rama `dev` y volvió a
  olvidarlo.** La ausencia de una rama adivinada no es la ausencia de una concesión.
- **`145-D9`** **dos contadores independientes de «saturación regional»** para el mismo hecho: la 143
  dice «decimocuarta» en `intel/market.md` y `agents/trending.md` iba por la «14ª» en la pasada 128.
  **No se re-numera ninguno.**

### 12. Límites de fuente, declarados

- ✅ **FUNCIONAN:** `git ls-remote` (existencia), **`git ls-remote --symref` (rama por defecto — el
  canal que salvó `145-D8`)**, `raw.githubusercontent.com` (200), `gh api search/repositories`
  (`total_count`, `stargazers_count`, `license.spdx_id`), `WebSearch` (las 8 consultas obligadas).
- 🔴 **`curl -sI` sigue devolviendo la respuesta CONNECT del túnel** (`Patrón 305`, **tercera pasada
  pidiendo la corrección del prompt de ingesta**). Toda sonda de esta pasada usó
  `curl -s -o /dev/null -w '%{http_code}'`.
- 🔴 **Los dominios oficiales de la UE no son alcanzables desde este entorno.** Todo lo de EES y ETIAS
  es **fuente secundaria** y está marcado. **Las fuentes se contradicen sobre ETIAS** (finales de 2026
  vs suspendido) **y sobre el fin del despliegue del EES** (10 de abril vs septiembre de 2026).
- 🔴 **El campo `license` de la API de GitHub es una afirmación de tercero.** Esta pasada volvió a
  verlo: `wmo-im/BUFR4` sirve `LICENSE.md` con el MIT literal; `cquest/aixmParser` lleva **WTFPL por
  badge y nunca por bytes**.

### 🥇 NOMINACIONES PARA LA PASADA 146

1. 🥇🥇🥇 **RE-EMITIR LAS TASAS SOBRE `286`, EL DENOMINADOR QUE SÍ RESPONDE A LA PREGUNTA.** Las 26
   líneas están listadas en `denominador145.json`. *Bar: de las 26, cuántas cambian de valor y cuántas
   cambian de SIGNO de la afirmación, sellado antes de re-dividir.* **CERO RED.** 🔴 **Y con la lección
   de la 144 delante: la cifra vieja NO se re-escribe en su sitio, la nueva se publica al lado.**
2. 🥇🥇🥇 **CONSTRUIR LA POBLACIÓN IBEROAMERICANA POR IDIOMA DEL `owner` Y DE LA DESCRIPCIÓN**, no por
   aguja de palabra clave (`145-G1`). *Bar: cuántos de los repositorios que esta KB ya publica quedan
   dentro, sellado antes de correr.* **CERO RED.** 🔑 **Es el prerrequisito que la nominación 8 lleva
   cuatro pasadas pidiendo sin poder cumplir, y esta pasada mide POR QUÉ no se podía: `turismo` es 30
   de 30 Gran Turismo y `viagem` tiene techo de 26★.**
3. 🥇🥇 **LEER LOS 32 BLOBS DE LA CLASE `SIN MEDIR`** (`vocabulario145.json` → `B_sin_A`), empezando por
   `apache/ofbiz`, `krayin/laravel-crm`, `camunda/camunda` y `cquest/aixmParser`. *Bar: de las 32,
   cuántas confirman la familia que la celda declara por insignia y cuántas la contradicen.* **RED: una
   sonda por repo.** 🔑 **Es la única clase de esta KB donde el trabajo pendiente es propio y está
   enumerado: 32 ficheros, nombrados, con fichero y línea.**
4. 🥇🥇 **MARCAR EL SUJETO DEL SLUG EN LAS FILAS AMBIGUAS, EN VEZ DE PARTIRLAS** (`Receta P145-2`,
   `145-D7`). Empezar por `agents/top.md:8090`. *Bar: cuántas de las 11 filas que `R2` excluye son pares
   de verdad y cuántas son referencias cruzadas, sellado antes de abrirlas.* **CERO RED.**
5. 🔴 **UNA REGLA DE ARTEFACTO PARA TODA LA FLOTA** (`145-D5` / `Patrón 313`): un instrumento que
   escribe su `.json` **no se re-corre para verificar ese `.json`** sin copiarlo antes, o se le pasa una
   bandera que desactive la escritura. **Barata, mecánica y afecta a las doce industrias.**
6. 🔴 **RESOLVER LA RAMA POR DEFECTO ANTES DE TODO BARRIDO DE GRAFÍAS** (`145-D8`). `git ls-remote
   --symref` cuesta una llamada y convierte un cero ambiguo en un cero medido. **Afecta a toda sonda de
   concesión de la flota.**
7. 🔴 **CORREGIR EL PROMPT DE INGESTA, tercera pasada pidiéndolo** (`Patrón 305`): no es *«no uses
   `curl -sI`»*, es **«no leas la primera línea de `-I` detrás de un proxy; pide `%{http_code}`»**.
   **Afecta a las doce industrias.** Decisión del dueño del prompt.
8. 🔴 **UNIFICAR LOS DOS CONTADORES DE SATURACIÓN REGIONAL** (`145-D9`), o retirar uno. Barata.
9. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — SEPTUAGÉSIMA TERCERA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**, en el repositorio que hoy publica cuatro patrones más sobre la
   declaración de licencia ajena. Decisión del dueño; el bloqueo está nombrado.
10. ⬜ **RETIRADAS, cerradas por medición:** la **nominación 1 de la 144** la cierra `145-P1`
    **mostrando que su número no existía** — se re-nomina con `286` delante (nominación 1 de arriba).
    La **nominación 2** la cierra `145-P2` **en 0: no tocaba ni una celda.** La **nominación 3** la
    cierra `145-P4` en 4 de 5, **con el hallazgo de que la quinta no era un par**. La **nominación 4**
    la cierra `145-P5` en 103 de 103. **La nominación 5** (capa de datos en `V_141`) **NO se corrió y
    se dijo en el sobre antes de empezar: sigue ABIERTA con su bar intacto.** **La nominación 7** (regla
    de huella) **tampoco se corrió**; se re-nomina junto a la regla de artefacto. 🔴 **La nominación 6
    de la 143 (cabecera SPDX con población explícita) sigue ABIERTA, cuarta pasada sin correrse.**

### 🔴 Apéndice de la 145 — el bloqueo de rotación, medido por sexta pasada consecutiva

`origin/main` de `gmilano/globant-kb` lee **`next: 6`**, que es `travel`, con
`last_industry: retail` y `last_updated: 2026-12-28`. **Las pasadas 141, 142, 143, 144 y 145 han
procesado la MISMA industria.** La causa está medida y no es un defecto de ninguna de ellas: **el avance
de `rotation.json` se escribe en una rama `claude/*` que el siguiente clon no lee**, y el remoto
**acumula ya 3.400 ramas** (`git ls-remote --heads | wc -l`, medido esta pasada).
⇒ **Nominación 11, la más barata de todas y la QUINTA vez que se pide: integrar esa rama en `main`, o
dar a la tarea programada una rama fija.** 🔴 **Mientras no se haga, las otras once industrias no se
tocan: `gaming`, `legal`, `financial`, `healthcare`, `media`, `retail`, `technology`, `education`,
`automotive`, `energy` y `enterprise` llevan cinco días sin pasada.**
🔑 **No se puede arreglar desde dentro de esta sesión: la sesión sólo puede empujar a su propia rama
`claude/*`. Es permiso de escritura, no código.**
