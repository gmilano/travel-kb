## 2026-12-30 — pasada 129: 🥇🥇🥇 **El repositorio que esta KB recomendaba como base y declaraba «sin concesión localizable» concedía por REUSE — datos CC0 y código AGPL — y el campo `license` de la API devuelve `null` justo ahí**

> **Serie de ruido #69.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros era **#68** ⇒ se publica
> `max(23, 68) + 1 = #69`. **El campo va 45 ids POR DEBAJO del máximo real**, decimoquinta pasada
> consecutiva en que leerlo solo habría re-emitido ids ya usados.
> Barridos de esta pasada: **15 grafías × `main`** sobre `transitous` (154 ramas en `ls-remote`) ·
> **81 cuerpos cacheados** re-medidos por huella con y sin salto final · **109 filas de tabla**
> censadas sobre 21 slugs · **12 candidatos nuevos** a 15 grafías · **5 dominios** probados para el
> primario del `2026/1744`. **Marcador: 3 ACIERTO / 3 REFUTADA**, y es el mejor de las últimas
> pasadas precisamente por eso.

**`129-P3`, ACIERTO por la causa nombrada.** El sobre predijo *«aparece una concesión bajo una ruta
de estilo REUSE (`LICENSES/`, `REUSE.toml`, `.reuse/dep5`), que NO es ninguna de las 6 grafías de la
128»*. Medido: **`REUSE.toml` (807 B), `LICENSES/CC0-1.0.txt` (7.048 B) y
`LICENSES/AGPL-3.0-only.txt` (34.020 B), los tres HTTP 200**; `.reuse/dep5` 404 y las 11 grafías
clásicas 404. **Los datos (`feeds/**.json`) son CC0-1.0; el código es AGPL** (cabecera SPDX de
`src/fetch.py`). ⇒ `Patrón 252`, `Receta P129-1`.

🔑 **Y la lección se aplicó en la misma hora, no se dejó nominada:** el barrido de candidatos nuevos
de esta pasada (`129-P5`) ya incluye `REUSE.toml` y `LICENSES/*` entre sus 15 grafías.

**`129-P1`, REFUTADA — y la refutación salió de arreglar MI PROPIO instrumento.** El bar pedía
**≤ 8 contradicciones Y ≥ 2 en un mismo slug**. La **v1** del clasificador dijo **4 contradicciones
en 3 slugs** y el bar quedaba cumplido. **La v2 dice 1.** Tres de las cuatro eran artefactos míos:

| Fila | v1 decía | Qué era en realidad |
|---|---|---|
| `repos/trending.md:1500` | `ddoeppner/awesome-one-record` afirma **MIT** y no CC0 | 🔴 **La fila es de `unseen1980/awesome-travel`.** El slug sólo aparecía en la PROSA de la última celda (*«mismo caso que…»*) ⇒ `129-D2` |
| `verticals/solutions.md:5585` | `transitous-licenses` dice *«sin fichero»* | 🔴 **La fila cubre DOS slugs** y el *«sin fichero»* era del OTRO (`transitous`) ⇒ `129-D2b` |
| `repos/foundations.md:7718` | `mak4lab` afirma **CC-BY** y no CC0 | 🔴 **Es una TABLA DE AUDITORÍA**: esa columna es *«celda ANTERIOR»* y la siguiente ya dice CC0. **Citar el valor viejo es su función** ⇒ `129-D3` |

**La única contradicción real, y sí hay que corregirla:** `intel/market.md`, bajo una cabecera que
dice literalmente **«concesión leída del fichero»**, publica
*«**CC-BY (Creative Commons), 7.048 B**, `sha12 a2010f343487`»* para `mak4lab/aphis-pet-travel-data`
— **y esos 7.048 B con esa huella SON el CC0 canónico.** La celda cita los bytes correctos y les
pone la familia equivocada. **Corregida en esta pasada, en su sitio, con la convención de tachado.**

**`129-P4`, REFUTADA, y por el mismo defecto de unidad.** El bar pedía **≥ 3 cuerpos con un
`owner/repo` ajeno**. Primera medida: **9**. Al mirar **qué clase de fichero** era cada uno:
**6 son `README.md` y 2 son `NOTICE`** —donde nombrar otro proyecto es legítimo— y **de los 59
FICHEROS DE CONCESIÓN cacheados, exactamente 1 nombra un repositorio ajeno: `legalize-dev/legalize-eu`,
que la 128 ya declaró.** **Resultado: 0 casos nuevos.** 🔑 **La concesión desplazada es un singleton,
no una clase, y la nominación 2 estaba sobredimensionada.** ⇒ `Patrón 253`.

**`129-P6`, REFUTADA, y con los cinco códigos en la mano.** Predije que un boletín nacional serviría
el `Reglamento (UE) 2026/1744`. **Los cinco dominios probados devuelven `403 connect_rejected` en el
proxy de agente** (`lexparency.org`, `boe.es`, `eur-lex.europa.eu`, `op.europa.eu`,
`legislation.gov.uk`) y `WebFetch` devuelve `ENOTFOUND`. 🔑 **Lo que corrige 35 pasadas de esta KB:
`legislation.gov.uk` y `lexparency.org` NO SON DOMINIOS DE LA UE y también están rechazados. El
bloqueo es la lista de permitidos de ESTA SESIÓN, y no tiene nada que ver con la UE.**

**Agentes nuevos, leyendo el fichero (`129-P5`, ACIERTO con bar generoso: pedía 3, dieron 9):**
🥇 **`agoda-com/api-agent` (MIT, 1.079 B, 304★)** — una OTA real publicando su forma de exponer API a
un agente · **`alibaba-flyai/flyai-skill` (MIT, 1.322★)**, que **no** es `yealexchen/flyai` ·
**`JourniOne-ai/JourniOne-Planning-Skills` (MIT, 1.218★)** · **`Danceiny/gotry` (MIT, 281★,
empujado 2026-12-29)** · `zero-to-mastery/travel-guide` (MIT, 120★) ·
`Fieldy76/Agentic-Travel-Planner` (MIT, 11★, 7 meses parado).
🔴 **Tres NO se escriben:** **`MikkoParkkola/trvl` es `PolyForm Noncommercial 1.0.0`** —prohíbe el
uso comercial, y tanto la API (`NOASSERTION`) como el lector de esta KB (`familia: None`) lo archivan
igual que un fichero ausente—; **`michaelpersonal/trip-optimizer`** da 404 en 15 grafías con el repo
vivo; y **Huly (`hcengineering/platform`) es EPL-2.0, no Apache-2.0** como dice el roundup.
