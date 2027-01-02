# Cuaderno de puntuación — pasada 190 (`travel`) — 2027-01-02

> Sobre sellado en **`c5f4589`**, antes de la primera `WebSearch`. **No anotado**: verificado con
> `git diff c5f4589 -- compose/predictions_pasada190.md` = **vacío (0 líneas)**.
> Contenido en **`4692379`**. Este cuaderno va en **su propio commit**, después de la medición.

## Resultado: **3 ACIERTO / 2 REFUTADA / 1 NO MEDIBLE**

| Cota | Veredicto | Cifra |
|---|---|---|
| `190-P1` — la cosecha se contradice a sí misma | 🔴 **REFUTADA (por arriba)** | **42 defectos reales de 64**, pedía `[6,34]`. **7 en dirección permisiva** |
| `190-P2` — prueba de nombre sobre 186/187/188 | ⬜ **NO MEDIBLE** (cláusula del propio sobre) | `candidatos_B186.txt` **no existe**; ninguna pasada guarda su lista NETA |
| `190-P3` — `COPYING*` de primer nivel | ✅ **ACIERTO** | **5 de 255**, pedía `[1,12]`. 🔴 **Y sólo 1 de los 5 pertenecía a la población** |
| `190-P4` — canal mandado global como umbral | ✅ **ACIERTO** | **0 nuevos de 27**, pedía ≤ 1. **36.ª saturación** |
| `190-P5` — la derivada del canal B | 🔴 **REFUTADA** | **71,7 %** (66 de 92), pedía ≤ 54,4 %. **+17,3 puntos** |
| `190-P6` — canal regional | ✅ **ACIERTO** | **0 slugs de `github.com`** en las 4. **36.ª saturación** |

🔑 **3 de 6, y las dos refutaciones y la no medible valen más que los tres aciertos:**
- `190-P1` **refutada por arriba dicta la acción**, porque el sobre había escrito de antemano qué
  significa pasarse: *«≥ 35 ⇒ la cosecha por fila es un instrumento inservible y hay que reemplazarlo,
  no parchearlo»*. **42 es un mandato, no una decepción.**
- `190-P5` **refutada destruye la lectura de cuatro pasadas**: el «rendimiento del canal B» no medía el
  pozo, medía la distancia de la consulta al censo (`Patrón 486`).
- `190-P2` **no medible cazó una nominación cuya premisa era falsa**, y lo hizo con dos números.
- 🔴 **Y el único acierto con titular, `190-P3`, es el caso más instructivo de la pasada: la cota se
  cumplió sobre una población mal construida** (`Patrón 490`).

⚠️ **El tercer borde consecutivo se ROMPE.** La 189 avisó: *«los intervalos se están poniendo donde ya
se conoce la respuesta»* y mandó moverlos. Esta pasada los movió y **ninguna cota cayó en un extremo
exacto**: `190-P1` salió en **42** contra un techo de 34 (fuera), `190-P3` en **5** dentro de `[1,12]`
(ni 1 ni 12). **La corrección funcionó: 187-P6, 188-P1 y 189-P1 cayeron en su extremo exacto; ninguna
de la 190 lo hizo.**

## Lo que se midió en cada una

### `190-P1` — REFUTADA por arriba, y el número es la orden
`cosecha190.py` sobre los 8 ficheros de contenido: **4.279 filas con slug + familia, 1.580 slugs
distintos, 283 filas (6,6 %) nombrando más de una familia, 64 slugs con familia CONTRADICTORIA.**
Los **64 adjudicados a mano** (`182-D2`, `veredicto190.tsv`):

| Clase | Slugs | ¿Defecto? |
|---|---:|---|
| CO-OCURRENCIA (la familia minoritaria es de otro repo de la fila) | 11 | 🔴 sí |
| CORRECCIÓN RELEÍDA (la fila registra que una celda estaba MAL) | 30 | 🔴 sí |
| MENCIÓN DE COMPATIBILIDAD | 1 | 🔴 sí |
| VERSIÓN DE LA MISMA FAMILIA | 6 | no |
| DUAL / COMPUESTA / POR DIRECTORIO / OBRA INCORPORADA / CAMBIO TEMPORAL | 16 | no |

🔑 **La clase mayor (30) es la más incómoda: son filas donde esta KB estaba trabajando BIEN**, dejando
constancia de una corrección (*«⛔ ~~CC-BY~~ → CC0-1.0»*, *«✅ LGPL-3.0 — celda corregida»*). **Un
cosechador por fila lee el valor tachado igual que el bueno** ⇒ `Patrón 189` reencontrado desde el otro
lado. **7 de los 42 van en dirección PERMISIVA**, con `hcengineering/platform` (`Apache-2.0` cosechado,
`EPL-2.0` real) y `zeropass/dmrtd` (`MIT` cosechado, **sin fichero de licencia**) como peores casos.

### `190-P2` — NO MEDIBLE, y la cláusula que lo declaró estaba en el sobre
El sobre obligaba: *«antes de puntuar hay que comprobar que `candidatos_B*.txt` significa lo mismo en
las tres pasadas; si no, la cota se declara NO MEDIBLE y se dice por qué»*. Comprobado:

| Pasada | Lista de candidatos | Lista NETA de «nuevos reales» | Publicado en la tabla |
|---|---|---|---:|
| 186 | 🔴 **NO EXISTE** | `nuevos186.json` ⇒ **10** | **9** |
| 187 | `candidatos_B187.txt` ⇒ 41 | `nuevos_B187.txt` ⇒ **29** | **25** |
| 188 | `candidatos_B188.txt` ⇒ 44 | `censo_B188.tsv` `NUEVO` ⇒ **33** | **29** |

🔴 **Dos premisas de la nominación son falsas.** (a) *«Cero red: los TSV de las tres pasadas están en
`compose/code/`»* — **para la 186 no hay lista de candidatos en ningún fichero.** (b) Las listas que sí
existen son el **BRUTO** (fuera de censo), **no** el neto: difieren del número publicado en **1, 4 y 4**.
**Re-puntuar exige mapear bruto→neto y ese mapeo no está guardado en ninguna pasada.**
**Medición sustitutiva, hecha igualmente y contra el censo del ÁRBOL ANTERIOR** (`Patrón 474`:
censo @`ec79e5f^` = **2.415** slugs, @`137f0da^` = **2.426**, hoy **2.455** — monotónico, control
`185-D2` sostenido): la prueba de nombre dispara en **11 de 29 (37,9 %)** del bruto de la 187 y **4 de
33 (12,1 %)** del de la 188. 🔑 **Pero leídos uno a uno, la mayoría de los disparos de la 187 son
nombres GENÉRICOS** — `awesome-transit` (×4), `hotel-management-system` (×3), `trip-planner` — **donde
compartir nombre no es evidencia de *fork* de nadie.** Los distintivos (`passy`, `dmrtd`, `travel-mcp`,
`TREK`, `otaip`) son minoría. ⇒ **La prueba necesita puerta de distintividad; 102 de 2.338 nombres del
censo (4,4 %) los lleva más de un owner.**

### `190-P3` — ACIERTO, y el acierto es la trampa
**5 de 255** bajo `COPYING*` × 3 ramas (4 grafías × 3 = 12 sondas por slug, **3.060 sondas**), con
**control positivo `airsim/stdair`** (sirve `COPYING`, LGPL-2.1) **y negativo en la misma corrida**
(`189-D1`). Dentro de `[1,12]` ⇒ **ACIERTO**.
🔴 **Auditada la población como manda `184-D3`, sólo 1 de los 5 pertenecía a ella:**
`mgoberfield/GIFTs` (publicado *«sin concesión»* en 1 fila **y `GPL-3.0` en 33 celdas** — la KB se
contradecía, y `COPYING` lo resuelve). Los otros cuatro — `valhalla/valhalla` (MIT en 26 celdas),
`Dolibarr/dolibarr` (GPL-3.0 en 4), `digital-druid/hoteldruid` (AGPL-3.0 en 9) y `wiedehopf/readsb`
(cuya celda **ya decía «remite a `COPYING`»**) — **nunca estuvieron publicados como carentes de
concesión.** Entraron porque la población se construyó con **todo slug de cualquier fila cuyo TEXTO
contuviera «NINGUNA»**, y esas filas nombran varios repositorios.
⇒ **`Patrón 490`: una cota no valida su población.** Es `89-P1` de `retail` otra vez.
🔑 **Y el sobre es cómplice: la población de 255 la declaró el propio sobre como medida.** **Medir una
población no es validarla.**

### `190-P4` — ACIERTO con 0, y los 27 auditados fila a fila
**0 nuevos de 27**, censo de **2.455** slugs, pertenencia por **dos** canales con `-i`. **36.ª
saturación.** Abiertos los 5 candidatos menos obvios (`189-D3`), los 5 están en **fila publicada o en
6 menciones**: `Trunks820/Yuntu`, `alibaba-flyai/flyai-skill`, `zero-to-mastery/travel-guide`,
`RajveerSingh-24/ai_travel_agent`, `imcody/ASP.NET-MVC-Customer-Billing-Management`. **La saturación no
es ruido de `grep`.**

### `190-P5` — REFUTADA, y la refutación reescribe cuatro pasadas
**71,7 % (66 nuevos reales de 92)** contra el ≤ 54,4 % sellado ⇒ **+17,3 puntos**. Descuentos:
**92 − 15 (censo) − 8 (inexistentes con LAS DOS condiciones) − 1 (HEAD idéntico entre sí) − 1 (HEAD
idéntico a un miembro del censo) − 1 (*fork* confirmado por metadato) = 66.**
🔑 **El número subió sin que el pozo cambiara: las 16 consultas apuntaron a verticales que el censo no
cubre.** **92 candidatos (máximo de la serie) y 13 filas publicadas (menos que la 188 con 44).**
⇒ **`Patrón 486`: el rendimiento mide novedad de la consulta, no salud del canal.**
⚖️ **Comparativa sellada: 71,7 % contra el 0,0 % de `190-P4`, el mismo día y el mismo censo.**
🔴 **Se dice sin adornos: la cota salió del lado malo y el confundido es el método, no la cifra.**

### `190-P6` — ACIERTO, 36.ª saturación regional
**0 slugs de `github.com` en las 4 regionales.** Devolvieron prensa sectorial (Skift, TravelPulse,
Deloitte, eMarketer), material de la Comisión Europea, informes de Expedia/Dentsu y Travel2Latam.
**Los cuatro ceros escritos, región a región.**

## Seis defectos, y cinco los delató un control o una cifra que no variaba

**`190-D1`** 🔑 **EL PEOR, Y ES NUEVO: `grep -rilI -- "$s" --include=*.md .` hace que `--include` sea un
FICHERO, no una opción.** `--` termina el análisis de opciones, así que `grep` buscó en **todo el árbol
sin filtro** y **casó su PROPIO fichero de entrada** (`candidatos_B190.txt`) y el TSV que estaba
escribiendo. **Los 92 candidatos devolvieron «≥ 1 fichero», es decir: todos habrían salido descontados
como «ya en el censo», y el canal B habría publicado 0 de 92 con toda naturalidad.** 🔴 **No lo delató
un error — `grep` escribió su queja en `stderr` y el bucle la descartó — lo delató que LA COLUMNA NO
VARIABA NUNCA.** Arreglado poniendo `--include` **antes** y usando `-e` para el patrón, **con control
positivo (`odoo/odoo` ⇒ 8 ficheros) y negativo (`zzzz-nobody/zzzz-nothing` ⇒ 0) en la misma corrida**.
Familia `189-D1`, con una vuelta de tuerca: **el instrumento leyó su propia entrada como corpus.**

**`190-D2`** 🔴 **Una sonda `curl -s` sin comprobar el estado cuenta el CUERPO DEL 404 como contenido.**
`igor-baiborodine/campsite-booking` apareció con un **«README de 14 B»** — y los 14 bytes eran
literalmente `404: Not Found`. **Un README de 14 bytes es perfectamente verosímil.** Sólo lo delató
imprimir el tamaño al lado. Arreglado con `-o fichero -w '%{http_code}'` y comprobación `= 200` sobre
**12 combinaciones ruta × rama**: el repositorio **no tiene README en ninguna**. Familia `188-D4`.

**`190-D3`** **`[óo]` en una expresión de corchetes casa BYTES en UTF-8**, no caracteres: el máximo de
`Patrón` sale **481** cuando el real es **483**. 🔴 **Es `188-D1` re-pagado, y esta vez es MÁS
peligroso: sólo 2 por debajo del verdadero.** Un error de 2 no llama la atención de nadie, y habría
hecho que esta pasada numerase `Patrón 482` encima de uno existente. **El grupo `(ó|o)` es
obligatorio.**

**`190-D4`** **Un `awk` con un paréntesis de más imprimió su error en `stderr` y a continuación la línea
`(vacio = ningun par)`**, de modo que **un FALSO NEGATIVO se leyó como un resultado limpio**. El
descuento 3 (pares con HEAD idéntico) salió «ninguno» cuando el par
`danksky/carbon-analysis` ≡ `danksky/carbon-foot-prince` existía. 🔑 **Una línea de consuelo impresa
incondicionalmente convierte el fallo de un instrumento en una respuesta.** **Regla: el mensaje de
«vacío» debe imprimirlo el instrumento que contó, no el guion que lo llamó.**

**`190-D5`** **El propio control de higiene de cabeceras de esta pasada acusó a una cabecera legítima
por su FORMA** (`| Plataforma | Repo | Licencia (verificada) | …`), sin mirar si llevaba fila separadora
— que la lleva (`verticals/solutions.md:8232` cabecera, `:8233` separadora). 🔑 **El control diseñado
para cazar `Patrón 485` cometió `Patrón 485`: juzgó por proximidad de forma en vez de por papel
estructural.** Se conserva como control, **con el veredicto resuelto a mano**.

**`190-D6`** **La población de 255 «sin concesión» la declaró el SOBRE y está construida por
co-ocurrencia de fila** — ver `190-P3`. **Un defecto del sellado, no de la medición**, y por eso pasó:
el sobre verifica que la población esté MEDIDA, no que esté bien DEFINIDA.

**Control que SÍ sostuvo:** `grep -c` imprime `0` y sale con código **1** (`185-D4`/`189-D7`, que partió
la cadena de la 189 **en su primer comando**). Esta pasada **corrió cada medición de convención en su
propia línea y la cadena no se partió ni una vez.**

## Corrección a la pasada 189

🔴 **`airsim` tiene CINCO repositorios en el censo, no cuatro.** La 189 escribió *«los cuatro `airsim`»*
en tres sitios. `grep -i '^airsim/' censo190.txt` ⇒ **`airinv`, `airrac`, `airtsp`, `stdair`,
`tvlsim`**. **No cambia su conclusión** (el texto literal de LGPL-2.1 servido por varios repositorios
son varias concesiones reales, `89-D4`), **pero el recuento estaba mal y se corrige aquí.**

## Serie de ruido

**Cabeza viva antes: `#446`** (`grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md . | grep -oE '[0-9]+' | sort -n | tail -1`,
**493** apariciones). **Consumidos `#447`–`#454`**, uno por fichero **en el orden de fichero de la
rutina**, verificado con `git diff` fichero a fichero. **Cabeza viva ahora: `#454`**, **502**
apariciones (493 + 8 ficheros + 1 del sobre). ✅ **Los 8 en forma LITERAL.**
🔴 **El campo `travel` de `rotation.json` sigue leyendo `23`, ahora 431 ids por debajo** ⇒ leerlo solo
habría re-emitido 431 ids en uso. **`noise_series_next` (515, escrito por `retail`) NO entra en el
`max`** (`176-D2`). **15.ª industria-pasada que encuentra la trampa**, y la **10.ª consecutiva en que
el campo no se puede corregir en `main`.**

## Higiene

- **8 ficheros de contenido + 2 directorios de instrumentos, +871 líneas en los ocho y CERO
  supresiones** (`git diff --numstat`: 73/86/226/131/177/59/64/55).
- **Las 8 consultas mandadas corridas enteras** (4 globales + 4 regionales) **y escrito su resultado,
  los ceros incluidos.** **Más 16 consultas del canal B, todas nuevas** (16 verticales que las pasadas
  186–189 no tocaron). **Total 25.** **Año CALCULADO con `date -u +%Y` = 2027.**
- **Concesiones leídas del CUERPO: 9 grafías × 3 ramas = 27 sondas por slug**; los 6 que no dieron nada,
  **re-sondeados con 23 grafías × 4 ramas = 92 sondas**, incluyendo **el árbol `LICENSES/` y
  `.reuse/dep5`**. De 23 sondeados, **17 tienen fichero, 1 lo tiene sólo bajo `LICENSES/`
  (`KDE/kitinerary`, y es una PLANTILLA SIN RELLENAR), 1 sólo en `.reuse/dep5` (`pka/transitous`) y 4
  no tienen nada tras 92 sondas.**
- **Existencia de las URLs publicadas verificada con `git ls-remote`, 3 intentos** (`187-D3`):
  **16 de 16 resuelven.** 🔴 **Corregido tras publicar el cuaderno: la primera redaccion decia *«las 23
  URLs publicadas»*, y 23 era el tamano de la LISTA DE CANDIDATOS A PUBLICAR (`publicables190.txt`), no
  el de las URLs que acabaron en fila. Las distintas realmente publicadas, extraidas del diff
  `c5f4589..8970e32`, son 16.** 🔑 **Es exactamente el defecto que esta pasada mide — una cifra tomada
  de una columna que significa otra cosa (`185-D1`) — cometido en el propio cuaderno que lo denuncia, y
  cazado al verificar la afirmacion en vez de al escribirla.**
- **Control de cabeceras con un PARSER sobre el diff, no a ojo: 11 cabeceras nuevas, 11 con fila
  separadora inmediata, 0 filas huérfanas.** **Ninguna compilaría como dato.**
- **Vocabulario de región:** `grep -c '^### Global' intel/market.md` = **0**; cuatro `###` bajo un solo
  `## Oportunidades por región`; **ninguna sección LATAM-only**.
- **Padding rechazado por escrito, 5.ª pasada consecutiva:** **66 «nuevos reales» y 13 filas
  publicadas.** Fuera: 13 proyectos de aparcamiento, 8 de gestión de hostal de ejercicio, 5 de
  fidelización genérica, y los 4 sin concesión alguna.
- **Límites de fuente, re-medidos:** `gh api repos/{slug}` **HTTP 403** — **23.ª pasada**.
  **`curl -sI` inservible — 22.ª pasada** (devuelve el `200 Connection Established` del CONNECT).
  **FUNCIONAN:** `gh api search/repositories`, `raw.githubusercontent.com`, `git ls-remote`,
  `WebSearch` (las 25 consultas). **`gmilano/travel-kb` necesitó `add_repo(access:push)` antes del
  clone; presupuestar ese paso.**
- 🔴 **El campo `license` de la API volvió a no ser una licencia donde importa:** `NOASSERTION` en
  **`KDE/kitinerary`** (es LGPL-2.0-or-later), **`pretix/pretix`** (AGPL-3.0 + §7) y
  **`bparmentier/OpenBikeSharing`** (GPL-3.0-or-later); **campo vacío** en `justmarks/itinly` (declara
  MIT en su README); y **`SIN-ITEMS`** (`total_count: 0`, fuera del índice de búsqueda, con `raw` 200 y
  `ls-remote` resolviendo) en **5**: `MobilityData/gbfs-tools-and-resources`, `graphcon/multicycles`,
  `ellaisys/TastyIgniter`, `pka/transitous` y `simonbs/WoBike`. 🔑 **Que el FORK
  (`ellaisys/TastyIgniter`) esté fuera del índice y el canónico (`tastyigniter/TastyIgniter`) dentro con
  4.014★ es, por una vez, una señal útil del propio canal: la asimetría de índice apunta al upstream.**
- **Caja del censo, tercera confirmación sin buscarla** (`189-P3`): `nordicmuseum/Nordic-Museum-Audio-Guide`
  resuelve a **`NordicMuseum/…`**. **`OTRO-NOMBRE` sigue en 0: sólo otra caja.**
