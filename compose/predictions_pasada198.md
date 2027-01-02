# Sobre sellado — pasada 198 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> HEAD -- compose/predictions_pasada198.md` = vacío.
> **Serie de ruido #511.**

Regla de sellado heredada (acumulada hasta la 197): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **auditar todo extremo antes del titular** (`184-D3`),
**comprobar con `ls` toda ruta declarada** (`184-D1`), **leer toda cifra de control corriendo el
instrumento viejo** (`185-D2`), **re-correr todo instrumento que cite `fichero:línea`** (`186-D3`),
**una cota nombra UN SOLO número medible que puede salir del lado malo** (`187-D7`, `192-D3`), **toda
sonda de red que alimente un recuento se REPITE** (`187-D3`), **la PRIMERA PIERNA es el DENOMINADOR**
(`Patrón 482`), **todo control negativo va con un POSITIVO en la MISMA corrida** (`189-D1`), **se puntúa
sobre disparos ADJUDICADOS A MANO** (`190-P1`), **todo patrón lleva frontera derecha** (`190-D1`),
**`pgrep -f` antes de cada barrido** (`191-D3`), **`</dev/null` en todo comando de red dentro de un
bucle** (`191-D4`), **`cd "$(git rev-parse --show-toplevel)"` en todo instrumento** (`191-D5`), **un
no-dato NO entra en un vocabulario de valores** (`191-P1`, `192-D2`), **el clasificador de la medida
final es el MISMO que el de la línea base, comparado LÍNEA A LÍNEA** (`192-D6`, `193-D5`), **el
intervalo no se mueve por costumbre** (`192-P1`), **`grep` la KB antes de escribir un defecto o un
hallazgo** (`193-D3`, `Patrón 508`), **toda cota de recuento declara la distribución por miembro**
(`193-D6`), **jamás re-correr un instrumento heredado sobre el `OUT` de su dueño** (`193-D7`), **no
consumir una salida sin `FIN` en su log** (`193-D8`), **un contador nuevo se compara con el de la línea
base en sus CUATRO ejes** (`Patrón 509`), **todo des-duplicador lleva control positivo Y negativo
escritos a mano** (`194-D1`, `194-D4`), **auditar los dos extremos y todo `SIN ENTRADA`/`0`/`ninguno`
ANTES de leer el veredicto, también —sobre todo— cuando el veredicto sale A FAVOR** (`Patrón 516`),
**todo filtro anti-ruido se ancla por los DOS lados (`^…$`)** (`Patrón 517`), **una regla de pertenencia
sellada se prueba contra un POSITIVO antes de aplicarla al corpus** (`195-D1`), **toda cita
`fichero:línea` se verifica por CONTENIDO y, si el fichero PREPENDE, se ancla por TEXTO** (`Patrón 518`),
**un control positivo se ESCRIBE A MANO y jamás se toma del dato** (`196-D1`), **una sonda de presencia
se redacta con las palabras DEL FICHERO en ≥ 3 redacciones** (`Patrón 520`), **y las tres cláusulas que
compró la 197:**
- **`Patrón 522`:** 🔴 **antes de usar una cifra heredada como línea base, comprobar qué fracción de su
  POBLACIÓN representa.** Una métrica al 100 % está **saturada** y no puede empeorar, así que una cota
  que la use **sólo puede medir reparación**. **Declarado abajo para `198-P1` y `198-P3`.**
- **`Patrón 523`:** 🔴 **un detector que busca una PALABRA no mide un USO.** Todo detector sintáctico de
  esta pasada **declara su precisión adjudicando a mano una muestra ANTES de publicar su número.**
- **`197-D1`:** 🔴 **un control de monotonía sólo vale a DENOMINADOR FIJO.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

Commit medido: **`efd2a71`** (`git ls-remote origin refs/heads/main` == HEAD local, verificado antes de
escribir esta línea).

- **Convenciones de `travel`, medidas en código y no heredadas de `retail`:** idioma **español**; unidad
  **`pasada NN`** (197 cerrada y puntuada); **los dos `trending.md` PREPENDEN** (ancla: `agents/trending.md`
  línea **17**, `repos/trending.md` línea **16**) y el `README.md` prepende en la **13**; **los otros seis
  APENDAN al EOF**; `compose/patterns.md` numera **`## Patrón NNN` en secuencia GLOBAL** (última: **525**);
  ids **`198-Pn` / `198-Dn` / `198-Gn`** (**no hay `-Fn` ni `-Rn` en `travel`**); `intel/market.md` lleva
  **cuatro `###` de región y NINGÚN `### Global`**.
- **Serie de ruido:** el campo `travel` de `rotation.json` dice **23**; el **máximo local POR ETIQUETA**
  (`grep -rhoE 'Serie de ruido #[0-9]+'`) es **#510**. **El recuento por token desnudo da #1904 y está
  CONTAMINADO** (`#526 (1/10)` en `agents/trending.md:10127` es una fecha del BSI, no un id). Se publica
  **#511–#518**. **Decimotercera pasada que la trampa se evita por no leer el campo a secas** (`144-D6`);
  la regla literal de `retail` daría **#516** e importaría el contador de `retail`, que
  `noise_series_semantics` **prohíbe**.
- **Líneas base heredadas, con su POBLACIÓN declarada** (`Patrón 522`):
  - `197-P6`: **`NO_SOPORTADA` = 305 de 537 evaluables** en el grupo **APENDA** (56,8 %) y **72 de 73**
    (98,6 %) en el grupo **PREPENDE**. 🔴 **El grupo PREPENDE está SATURADO al 98,6 % y queda FUERA de
    toda cota de esta pasada**; `198-P1` se juega **sólo** sobre APENDA, que está al 56,8 % y **puede
    moverse en los dos sentidos.**
  - `197-P3`: **564 repositorios** tras excluir andamiaje, con **5 hermanas de rama no-default + 2 claves
    en minúscula** nombradas en la nominación 3.
  - `197-P5`: **4 grupos huérfanos → 1**, con **MAPA = 142** como guardia sellada.
  - `197-D4`: **19 sondas `ls-remote` que capturan un hash, 17 sin `| head -1`**; **23 pares de
    renombrado** ya publicados.
  - `197-G2`: desfase del `README` **46 (pasada 190) · 0 (191) · 5 (197)**.
  - **Canal mandado:** filas de agente nuevas **0 en ocho pasadas**; repositorios devueltos ya en el
    índice **15 de 15 (100 %)**; hechos nuevos **1 de 11**.

## Las seis cotas

### `198-P1` — 🥇🥇🥇 Reparar las citas de desfase constante (nominación 1)

`Patrón 521` midió **moda +3** y **63,8 % dentro de ±4** en el grupo APENDA. **Comprobado antes de
sellar con `ls`:** `compose/code/p197-citas/desfase197.py` **mide** y **no reescribe**; no existe en el
árbol ningún instrumento que corrija una cita.

**Cota: ACIERTO si, reescribiendo cada cita rota del grupo APENDA al número donde está su token dentro
de una ventana de ±5 líneas, las `NO_SOPORTADA` de ese grupo caen de 305 a un valor en `[120, 210]`.**

🔴 **Perdible por abajo:** `< 120` ⇒ la ventana de ±5 arregla más de lo que el desfase explica y algo
casa por azar; hay que estrechar el token. **Perdible por arriba:** `> 210` ⇒ la moda +3 no representa
al grupo y la reparación local no sirve. **Medida con `soporte197.py` COPIADO LITERAL** (`192-D6`),
`diff` publicado. **Cero red.**

### `198-P2` — 🥇🥇🥇 La prueba de huérfana es sobre el CONTENIDO de la fila (nominación 2)

`verifica197.py` **sólo** mira la cabecera; el grupo que sobrevive (`yealexchen/flyai`) es el correcto
de descartar porque **sus dos filas declaran que el slug no existe**.

**Cota: ACIERTO si, añadiendo la prueba «la propia fila declara que el slug no existe / está retirado»,
los grupos huérfanos caen a `= 0` Y las filas de MAPA siguen siendo exactamente `142`.**

🔴 **Perdible:** cualquier valor `> 0` de grupos, **o** `MAPA ≠ 142` ⇒ se estaría moviendo la portería.
**Cero red.**

### `198-P3` — 🥇🥇 Colapsar las 5 claves de rama no-default y poner `re.I` a `repo()` (nominación 3)

Nombradas: `OpenTripPlanner_OpenTripPlanner__dev-2.x`, `hcengineering_platform__develop`,
`itinero_GTFS__develop`, `odoo_odoo__20.0`, `wiedehopf_readsb__dev`, más
`rickstaa_awesome-adsb__license` y `stormdotcom_MarineTrack__license` en minúscula.

**Cota: ACIERTO si el des-duplicado cae de 564 a exactamente `559`.**

🔴 **Perdible por los dos lados:** `> 559` ⇒ alguna de las 5 no era hermana; `< 559` ⇒ el recorte nuevo
colapsa repositorios **DISTINTOS**, que es peor que el defecto. ⚠️ **El arreglo entra en UNA copia nueva
y versionada (`repo_v2`), NO sobrescribe las cuatro copias literales** (`192-D6`). **Cero red.**

### `198-P4` — 🥇🥇 `| head -1` a las 17 sondas de `ls-remote` que capturan un hash (nominación 4)

`197-D4`: `git ls-remote URL HEAD` casa **cualquier ref que TERMINE en HEAD**.

**Cota: ACIERTO si, al re-correr con `| head -1` el comparador de HEAD sobre los 23 pares de renombrado
ya publicados, entre `1` y `6` pares cambian de veredicto.**

🔴 **Perdible por abajo:** `0` ⇒ el defecto es **latente, no realizado** — resultado bueno y hay que
poder escribirlo. **Perdible por arriba:** `> 6` ⇒ una parte sustancial del mapa de renombres de esta KB
se decidió sobre hashes concatenados. **Red: ≤ 50 sondas, `</dev/null` en el bucle, `pgrep -f` antes,
cada cambio de veredicto re-sondado** (`191-D3`, `191-D4`, `187-D3`).

### `198-P5` — 🔴 Un instrumento que compruebe el `README.md` (nominación 6)

`197-G2`: la costumbre ya falló dos veces (46 pasadas de desfase en la 190, 0 en la 191, **5 otra vez en
la 197**). **Comprobado antes de sellar:** no hay instrumento en el árbol que compare el bloque más
reciente del `README` con `max(pasadas)`.

**Cota: ACIERTO si el instrumento, corrido sobre las pasadas 140–197, reproduce exactamente los tres
desfases ya publicados: `46` en la 190, `0` en la 191 y `5` en la 197.**

🔴 **Perdible:** cualquier discrepancia con esos tres valores ⇒ el instrumento mide otra cosa que la
costumbre. **Cero red.**

### `198-P6` — 🔴 ¿Cuánto del canal mandado es material que esta KB ya DESMINTIÓ?

**Comparativa, y es la única cota de esta pasada que toca el canal.** La 196 y la 197 registraron que la
posición 1 de la primera consulta mandada es `yealexchen/flyai` (**306 citas aquí, tenido por
inexistente**) y que la segunda devuelve `pydevcasts/travelai` (**135 citas, desmentido**). **Eso se
midió dos veces pero nunca se acotó.**

**Cota: ACIERTO si, sobre las 8 consultas mandadas de esta pasada, el número de slugs DISTINTOS
devueltos que esta KB ya registra como inexistentes o desmentidos cae en `[1, 4]`.**

🔴 **Perdible por abajo:** `0` ⇒ el canal **dejó de devolver** el material desmentido entre la 197 y la
198, que es una noticia buena y publicable. **Perdible por arriba:** `> 4` ⇒ la contaminación es
sustancialmente peor de lo que dos pasadas midieron a ojo. **Adjudicación A MANO de cada slug contra el
índice con `grep` (`Patrón 508`), y el detector declara su precisión antes de publicar el número
(`Patrón 523`).**

## Lo que esta pasada declara que NO va a medir

- **El grupo PREPENDE de `197-P6`** — **saturado al 98,6 %**, `Patrón 522`.
- **El ERP/CRM de viaje permisivo** — **octava pasada sin existir**; no se re-nomina (nominación 5 de la
  197), pero **se volverá a escribir el cero con denominador**.
- **La polaridad por celda de veredicto** — **cerrada en `197-P2`** (14,0 %, 517 valores distintos sobre
  606 celdas).
- **La licencia de `gmilano/travel-kb`** — **decisión del dueño, 58.ª pasada**; se registra, no se acota.
