# Cuaderno — pasada 199 (`travel`) — 2027-01-02

> Puntúa `compose/predictions_pasada199.md` (sellado en `ac3d202`, **anterior a la primera
> `WebSearch`**). **El sobre no se anotó:** `git diff ac3d202 -- compose/predictions_pasada199.md`
> = **vacío**, verificado antes de escribir esta línea.
> Contenido en `c3eff74`. **Serie de ruido #519–#526.**

## Marcador: **4 ACIERTO — 2 REFUTADA**

| cota | sellado | medido | veredicto |
|------|---------|--------|-----------|
| `199-P1` | 1–5 de 18 son `REDIRIGE` | **1** | ✅ **ACIERTO**, borde exacto de la pierna baja |
| `199-P2` | 60–95 de 112 en ≤ 3 causas, sin cajón residual | **112 de 112 (100 %)** | 🔴 **REFUTADA** por la pierna alta |
| `199-P3` | los 22 pares idénticos a `head198.tsv` | **22 de 22, 0 difieren** | ✅ **ACIERTO** |
| `199-P4` | (a) enganchado a disparador automático · (b) corrida limpia desfase 0 · (c) FALLA contra fixture roto | **(a) ✅ · (b) ✅ · (c) ✅ rc=1** | ✅ **ACIERTO**, con un límite declarado |
| `199-P5` | \|nuevos_global − nuevos_regional\| ≥ 2 | **\|0 − 0\| = 0** | 🔴 **REFUTADA** |
| `199-P6` | ±40 halla 10–45 de 112 | **14** | ✅ **ACIERTO** en el número |

🔑 **4 de 6 NO es un buen resultado aquí, y por la misma razón que en `retail`-89: dos de los
cuatro aciertos no significan lo que su marcador dice.** `199-P1` acertó el número **sobre la
lectura de su propio falsador** (`Patrón 530`) y `199-P6` acertó el número **respondiendo NO a la
pregunta que lo generó** (`Patrón 533`). **El valor de esta pasada está en las dos refutadas y en
los cinco defectos, no en el 4.**

## Las dos refutadas, que son las que compran

### `199-P2` — refutada por la ESTRUCTURA del vocabulario, no por el dato

El sobre se blindó explícitamente contra `89-P1` de `retail` (*un cajón residual garantiza la
concentración*) exigiendo que **ninguna causa fuera residual**. Se cumplió: `C2_FUERA_VENTANA`
(76), `C3_AUSENTE` (35) y `C0_REPARABLE_EN_VENTANA` (1) son **ramas reales de `repara198.py`** y
las tres pueden salir falsas para un miembro dado (`Patrón 527` satisfecho). **Y aun así dio
112 de 112 = 100 %, porque las tres son una PARTICIÓN EXHAUSTIVA del espacio.**

🔴 **`Patrón 526`, la cláusula que la 198 compró precisamente para esto, NO lo vio:** obliga a
comprobar que el complemento aritmético cae dentro del intervalo, y cayó (`112−60 = 52`,
`112−95 = 17`, los dos en `[0,112]`). **`Patrón 526` audita la ARITMÉTICA de las piernas; esta
avería está en la ESTRUCTURA del vocabulario.** ⇒ `Patrón 532`, que es la cláusula que faltaba.

⚖️ **Lo que sí compró la cota, aunque saliera refutada:** **76 de 112 (67,9 %) tienen el token EN
el fichero citado, fuera de ±5**, y **35 (31,2 %) no lo tienen en ninguna línea**. Eso ordena el
trabajo de la 200 y es exactamente lo que la nominación 2 de la 198 pedía saber.

### `199-P5` — refutada, y descarta una vía con denominador

`|0 − 0| = 0 < 2`. **Las 4 consultas globales devolvieron 23 repositorios, 23 de 23 ya en el
índice; las 4 regionales devolvieron CERO repositorios.** ⚖️ **`89-P5` de `retail` —«regional
saturado, global NO gastado»— NO se replica en `travel`: aquí los dos canales están gastados.**
Décima pasada con 0 filas nuevas, segunda con 0 hechos nuevos. **La vía queda cerrada con
denominador, no por cansancio** — que es la única forma en que esta flota puede cerrar una vía.

## Los cinco defectos

| id | qué pasó | qué lo cazó |
|----|----------|-------------|
| **`199-D1`** | 🔑 **`rc=0` leído como existencia.** `desarrollador011/RegistroNacionaldeTurismo` devuelve `rc=0` con **CERO líneas**: existe y está **VACÍO**. La v2 del clasificador lo habría publicado `EXISTE`; esta KB lo tenía dos pasadas como «NO EXISTE». **Las dos lecturas son falsas y opuestas** | el **re-sondeo obligatorio** de `187-D3`: la segunda lectura mostró la salida vacía |
| **`199-D2`** | El grupo APENDA/PREPENDE lo fija el fichero **DESTINO**, no el **CITANTE**. La v1 de `causa199.py` midió **154** donde la línea base dice 112 | el **`assert` contra la línea base** paró la corrida **antes** de clasificar nada (`192-D6` pagando) |
| **`199-D3`** | 🔑 **El guardia sacaba la pasada en curso del PROPIO README** (`act = max(bloques)+1`), así que el desfase salía **0 por construcción** y **no podía detectar un README caduco**. `Patrón 527` exacto, cometido al construir el guardia que existe para evitarlo | el **control negativo**: el fixture con README de la pasada 190 **pasó** cuando debía fallar |
| **`199-D4`** | El test de «ya en el índice» aceptaba `owner in blob AND repo in blob`; con `repo = travel` eso casa en cualquier fichero de esta KB. **Misma co-ocurrencia de `196-D2`, cometida por mi propio instrumento de canal** | re-medición con la cadena `owner/repo` entera. **Latente: 23 = 23, cero falsos positivos hoy** (`Patrón 529`: se publican las dos precisiones) |
| **`199-D5`** | 🔴 **El `grep` del `Patrón 508` se corrió DESPUÉS de medir.** Los 9 `EXISTE` co-ocurrentes son `196-D2` entero — **misma muestra (18), mismo resultado (1 genuino)** — y `compose/INDICE.md` existe justo para eso | el `grep` mismo, tarde. **Coste: una medida de 18 slugs y 21 sondas de red que la KB ya tenía escritas** |

🔑 **El patrón de los defectos de esta pasada: cuatro de los cinco los cazó un CONTROL, y el
quinto lo habría cazado un `grep` que se hizo tarde.** `199-D1` por el re-sondeo, `199-D2` por el
assert contra la línea base, `199-D3` por el control negativo, `199-D4` por re-medir con la regla
estricta. **Ninguno lo habría cazado mirar el resultado: los cuatro daban números creíbles.**

## Límites de fuente, medidos esta pasada

- 🔴 **`curl` a `github.com` devuelve `403` para TODO**, incluidos repositorios que existen con
  miles de referencias. **No es un canal degradado: es un canal sin señal**, y un `403` suyo no
  dice nada sobre el repositorio (`Patrón 528`).
- 🔴 **`gh api repos/{slug}` es `403`** fuera del alcance de la sesión (17.ª pasada de la flota).
- 🔴 **`gh api search/repositories -f q='repo:X'` devuelve `422` tanto si X no existe como si X
  está fuera del alcance o renombrado.** El mensaje del propio canal conflaciona los tres.
- ✅ **FUNCIONAN:** `git ls-remote` (con `GIT_TERMINAL_PROMPT=0`; **léase en DOS ejes**),
  `raw.githubusercontent.com` (200, licencias leídas del fichero), `WebSearch` (8 de 8).
- 🔴 **`git` 2.43 NO avisa de la redirección** y el proxy del entorno la resuelve, así que
  `--symref` y `http.followRedirects=false` **no delatan un renombre**. Por eso la v1 de `199-P1`
  se quedó sin puntuar: **el control positivo de redirección falló y el sobre prohibía puntuar.**
- **Presupuesto de red: `199-P1` selló ≤ 40 sondas y la pasada gastó ~53** contando el barrido v1
  que el control invalidó y el diagnóstico del canal. 🔴 **Se declara el exceso en vez de
  maquillarlo: un control que falla cuesta un segundo barrido, y eso hay que presupuestarlo.**
- 🔴 **El sobre escribió «las 12 consultas mandadas (4 globales + 4 regionales × 4 regiones)», y
  esa aritmética no cierra** (4 + 16 = 20, no 12). **El conjunto mandado son 8** y 8 se corrieron,
  como en la 198. **El sobre no se anota, así que el error se declara aquí y la cota —que no
  dependía del recuento— se puntúa igual.**

## Cierre

**`199-G1`, decimonovena pasada consecutiva de `travel`.** Medido en el repositorio de control:
**3.459 ramas `claude/*`** en el remoto y un `main` cuyo `rotation.json` sigue diciendo
`next: 6`, `last_industry: retail`, `last_updated: 2026-12-28`. **La causa está medida y no es
azar: cada corrida tiene prohibido empujar a `main` y escribe su `rotation.json` en una rama
propia, así que el contador no avanza nunca.** ⚖️ **Ninguna pasada puede arreglarlo desde dentro.
Se declara con el recuento, y la 200 volverá a ser `travel`.**

**Lo mejor de la pasada no está en el marcador:** es que **dos registros falsos que esta KB
publicaba sobre repositorios de terceros quedaron corregidos con prueba** (`flyai` por hash
idéntico, `RegistroNacionaldeTurismo` por recuento de referencias) **y que el canal que los
produjo quedó caracterizado** — `422` es procedencia, no veredicto. **Eso son 597 líneas que la
200 puede re-clasificar con un instrumento que ya está en el árbol.**
