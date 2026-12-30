# Sobre de predicciones — pasada 121 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a `search/repositories`,
ANTES del primer `git ls-remote` sobre un repositorio de TERCEROS y ANTES del primer byte de
`raw.githubusercontent.com`.**

🔴 **ORDEN REAL DE ESTA PASADA, DECLARADO:** `git clone` del propio `gmilano/travel-kb` **primero**,
sin `add_repo` previo y **sin esperar credencial** — el clon de lectura salió solo. **El orden difiere
del de la 120**, que acuñó la credencial en la misma vuelta; se dice en vez de copiar la frase
heredada, y **el `add_repo(access:push)` de esta pasada queda declarado como pendiente para el
momento del empuje, no para el del sello.** Ni el clon lee un byte de dominio de terceros.
**Cero búsquedas, cero `search/repositories`, cero `ls-remote` de terceros, cero `raw` antes de esta
línea.**

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR:** se **LEYERON** (`cat`, `head`, `tail`, `awk`, `grep -n`,
`find`, `wc`, `git log`) el marcador y el sobre de la 120, las cabeceras y colas de los ocho ficheros
de contenido, las **nominaciones para la 121** al final de `intel/trends.md`, el `rotation.json` de la
flota, y la FORMA y el CONTENIDO de los artefactos `pasada117_p1_resultado.json`,
`pasada119_resondeo.json`, `pasada120_alias.json` y del módulo `lector_concesion_mod.py`. Se escribió
y se corrió **un** instrumento propio con `python3 -I`: `compose/pasada121_medida_local.py`
(**108-D2**: instrumento PROPIO; el de la 120 se leyó, no se ejecutó). Se verificó además la
**capacidad del entorno** contra un único repositorio ya citado por esta KB (`TelivityAI/otaip`).
🔴 **Esa verificación de capacidad SÍ tocó red** (`search/repositories`, `raw`, `ls-remote`,
`gh api repos/`) y por eso **no se declara «cero red absoluta»**: se declara **cero red SOBRE LOS
OBJETIVOS DE LAS COTAS**. Ninguna de las seis cotas de abajo mide nada de `otaip`.
**Leer un artefacto no es ejecutar una sonda; probar el entorno contra un repositorio que no es
objetivo tampoco lo es, pero se nombra.**

🟢 **LA 121 COMPARTE FECHA CON LA 120: las dos son `2026-12-30`.** Se dice porque es la situación que
el sobre de la 119 denunció (*«quien lea estos ficheros por fecha leerá tres pasadas como una»*) y
esta vez **vuelve a pasar**: la 120 cerró hoy y la 121 abre hoy. **Quien lea por fecha leerá dos
pasadas como una; la unidad que discrimina es `pasada NN`, no la fecha.** El año se calcula
(`date +%Y` = **2026**), nunca se escribe a mano.

---

## 🥇 LO QUE YA ESTÁ MEDIDO AL SELLAR, Y POR ESO NO SE SELLA COMO COTA

Cuatro cosas se midieron aquí, sin red sobre los objetivos, y **ninguna se convierte en predicción**:
una cota sobre un número que ya está en mi pantalla no es una cota (regla de la 118, cuarta pasada).

> **`121-M1` — PUNTERO REGIONAL: DESFASE CERO, RACHA HONESTA 21.**
> La 120 publicó `562 · 4572 · 9539 · 13989 · 18917` y `git show HEAD:intel/market.md` devuelve
> **exactamente** `562 · 4572 · 9539 · 13989 · 18917`. **Y el control de `116-D9` se reproduce por
> octava vez: la subcadena `### EMEA` da 24 y la cabecera anclada a línea sigue siendo UNA.**

> **`121-M2` — 🥇🥇🥇 LA NOMINACIÓN 1 ESTÁ RESUELTA EN SU MITAD DECISIVA ANTES DE SONDEAR, Y LA
> RESPUESTA ES QUE *NO HABÍA CEGUERA*. CERO RED: SE LEE EL CÓDIGO, NO EL CORPUS.**
> La nominación 1 pregunta *«¿cuántos cuerpos de concesión aparecen que se archivaron como
> ausencia?»*. **Esa pregunta se contesta leyendo `lector_concesion_mod.py`, que es el módulo que la
> 117 importó.** Ahí está la rejilla: `NOMBRES` tiene **26** entradas, `MANIFIESTOS` **5**, `RAMAS`
> **`["main","master"]`**, y el bucle es `for rama in RAMAS: for n in NOMBRES`.
> ⇒ **62 = 2 × (26 + 5) = 2 × 31, y el producto cartesiano sondeó LAS DOS RAMAS PARA LOS 31
> NOMBRES.** 🔑 **Por tanto la inflación que `Patrón 219` denunció es REAL pero NO PRODUJO CEGUERA:
> la rama correcta de cada slug estaba dentro de las 62 rutas por construcción. «62 rutas» describe
> 31 sondas útiles, no 31 sondas perdidas.** 🔴 **Y eso invierte la premisa de la nominación 1, que
> esta KB escribió esperando que aparecieran cuerpos: no pueden aparecer por cambio de rama.**
> **Lo que esta medida NO decide es si aparecen por OTRA causa (error de transporte de la 117, o un
> nombre fuera de los 26): eso es `121-P1` y exige red.**

> **`121-M3` — EL CENSO DE AFIRMACIONES DE AUSENCIA CRECIÓ DE 17 A 20 EN UNA SOLA PASADA, Y LAS 20
> SIGUEN SIENDO PARES.** El mismo operador anclado a etiqueta (obligación 143) que la 120 corrió
> devolviendo **17** devuelve hoy **20**: `N ∈ {10 (×3), 12 (×3), 52 (×7), 54 (×1), 62 (×6)}`.
> **Las tres nuevas son `62` y las escribió la propia pasada 120 al publicar su hallazgo.**
> 🔑 **Una KB que denuncia una cifra inflada la sigue emitiendo mientras explica por qué está
> inflada: la 120 añadió tres afirmaciones de «62 rutas» en el acto de demostrar que 62 describe 31.**
> ⇒ `Patrón 224`. **Y el excedente de la marca tipográfica es 164** (`\b\d{1,3} rutas\b` da 184 donde
> la etiqueta da 20), con `52 rutas` ×44 y `44 rutas` ×41 que son filas de tabla e itinerarios.
> **Controles en los dos sentidos antes de usar el recuento (obligación 140):** *«61 de 65 sin ningún
> fichero en 62 rutas»* → **sí**; *«se publica como ausente en 10 rutas»* → **sí**; *«el planificador
> calcula 62 rutas multimodales»* → **NO**.

> **`121-M4` — EL CAMPO DE FLOTA SIGUE 37 IDS POR DEBAJO, SEXTA VEZ EN LA FLOTA.**
> `rotation.json` dice `travel: 23`; el máximo **ETIQUETADO** en los ficheros es **#60** (46 lecturas,
> huecos `25–28` y `31`). ⇒ **esta pasada es `#61`**; su operador de marca llega a **#1902**
> (contenido del vertical). **Control + (`#60`) y − (`#1758`, `#632`) verificados antes de usar el
> valor; `#61` aparece 0 veces en el corpus.**

---

## 🔴 DEFECTO PROPIO IMPRESO POR UN CONTROL ANTES DE PUBLICAR UN NÚMERO

> **`121-D1` — ESTUVE A UNA LÍNEA DE ACUSAR A LA 120 DE PUBLICAR UNA CIFRA QUE NO EXISTE, Y LA CIFRA
> ERA CORRECTA: MI INSTRUMENTO LEÍA OTRO ARTEFACTO.**
> `pasada121_medida_local.py` re-derivó la tasa base del canal de manifiesto del artefacto
> `pasada117_p1_resultado.json` y devolvió **0 de los 56 con manifiesto**, contra las *«11 de los 56
> tenían manifiesto SIN campo `license`»* que la nominación 5 publica en `intel/trends.md:25067`.
> **La discrepancia era mía:** la 117 sondeó **62 rutas** y archivó los manifiestos de los 56 vacíos;
> las 11 salen del **re-sondeo de 10 rutas de la 119** (`pasada119_resondeo.json`, `RUTAS =
> ["LICENSE","LICENSE.md","LICENSE.txt","package.json","pyproject.toml"]`), donde el reparto es
> **45 slugs con 0 ficheros, 1 con 1 y 10 con 2 ⇒ 11 slugs, 21 cuerpos, los 21 `FAMILIA
> DESCONOCIDA`**. 🔑 **Dos artefactos del mismo corpus contestan preguntas distintas y mi operador
> los trató como intercambiables. Nada lo habría detectado salvo ir a buscar DE DÓNDE sale la cifra
> antes de llamarla falsa.** **Se publica como defecto y no como hallazgo precisamente porque la
> acusación habría sido publicable, confiada y falsa.**

---

## Denominadores conocidos AL SELLAR (obligación 133), RE-DERIVADOS aquí (obligación 116)

| Denominador | Valor al sellar | Fuente | ¿respaldo? |
|---|---|---|---|
| Slugs distintos en los 8 ficheros | **1988** | `pasada121_medida_local.py` | sí, dedup por nombre (115-D3) |
| Filas de tabla que citan slug | **4236** | ídem | sí |
| Censo de ausencias de la 117 | **65**, de los cuales **56** sin recuperar | `pasada117_p1_resultado.json` | sí, artefacto |
| Reparto de rama de los 56 | **43 main-only · 12 master-only · 0 ambas · 1 ninguna** | `pasada120_alias.json` | sí, artefacto |
| Rejilla de la 117 | **62 = 2 ramas × (26 nombres + 5 manifiestos)** | `lector_concesion_mod.py` | sí, leída en código |
| Manifiestos hallados por la 119 en los 56 | **11 slugs, 21 cuerpos, 0 con familia** | `pasada119_resondeo.json` | sí, artefacto |
| Afirmaciones de ausencia publicadas | **20** (eran 17 en la 120) | operador de etiqueta, obligación 143 | sí, 3 controles |
| `Patrón` máximo | **223** ⇒ el siguiente es **224** | `Patr.{0,4}n\s+(\d+)` (116-D4) | sí, control ± |
| `Receta` máxima | **P120-2** ⇒ las de esta pasada son **P121-n** | `Receta\s+P(\d+)-(\d+)` | sí |
| Obligación máxima | **143** ⇒ la siguiente es **144** | ídem | sí |
| Serie de ruido | **#61** = max(23 del campo, **#60** leído) + 1 | obligación 143 | sí, control ± |

---

## LAS SEIS COTAS

### `121-P1` — ¿aparece ALGÚN cuerpo de concesión al re-sondear con la rama MEDIDA?

**Población:** los **55** slugs del censo que resuelven rama (`43 main-only + 12 master-only`).
**Sonda:** los **26** nombres de concesión de `NOMBRES`, **una sola rama por slug — la que
`pasada120_alias.json` midió** — es decir **1.430 peticiones** en vez de 2.860.

> **COTA: aparecen `0` cuerpos de concesión. Cero. Ni uno.**

**Razón sellada:** `121-M2`. La rejilla de la 117 ya contenía la rama correcta de cada slug.
🔴 **Esta cota se sella EN CONTRA de la premisa de la nominación 1 de esta propia KB**, que pide la
medida esperando que aparezcan cuerpos.
**Si aparece ≥ 1, la causa NO es la rama** y habrá que decir cuál es (transporte de la 117, o nombre
fuera de los 26): eso sería el hallazgo de la pasada, no un fallo de la corrección nominada.
**NO PUNTUABLE** si los errores de transporte superan el **5 %** de las 1.430 peticiones.

### `121-P1b` — el repositorio que ninguna sonda de rama alcanza

`etalab/transport-profil-netex-fr` tiene **12 cabezas y ni `main` ni `master`**; sus 62 rutas dieron
404 por razón ESTRUCTURAL y la 120 lo archivó como *«ausente en 62 rutas»* siendo en realidad **vacío**.

> **COTA: sondeando sus cabezas REALES aparece ≥ 1 cuerpo de concesión.**

**Es el único slug de los 56 donde la ausencia publicada no tiene ningún respaldo**, y es **el más
relevante para EMEA** del censo (perfil NeTEx nacional de un Estado).

### `121-P2` — el censo de DECLARACIÓN SIN CONCESIÓN, acotado a un estrato nombrado

**Estrato, declarado POR NOMBRE y no por cardinal (regla de la 119):** los **56** del censo de
ausencias de la 117. **Ninguno de los 56 tiene fichero de concesión hallado** (re-derivado del
artefacto: `de_los_56_con_ALGUN_fichero_hallado_en_117 = 0`). **Eso es lo que hace la pregunta
medible: sobre esta población, «declara» y «concede» no pueden confundirse.**
**Sonda:** `README.md` en la rama medida; se busca (a) una sección `## License` / `## Licence`, o
(b) un badge de licencia (`img.shields.io/...license...` o `badge/[Ll]icense`).

> **COTA: ≥ 8 de los 56 declaran licencia en README sin tener fichero de concesión.**

**Razón:** `flyai` lo hace y es el quinto canal; la 120 lo encontró de casualidad en UNA fila.
🔴 **La cota se sella alta a propósito: la 120 avisó de que `120-P4` acertó por haberse sellado
demasiado estrecha para poder fallar.**

### `121-P3` — `siteminder/Book` como PARTIDA, igual que `ASM`

`Patrón 213` convirtió el hueco de ASM en una cifra (**USD 1.256**). La única capacidad `Pending` de
los 27 adaptadores de `otaip` es `siteminder/Book`, y el repositorio dice por qué: *partner
tokenization*, WSDLs *partner-gated*.

> **COTA: NO existe precio público de acceso a SiteConnect / pmsXchange.** El portón es una
> **solicitud de socio con revisión**, no una compra con lista de precios.

**Refutada si aparece una cifra publicada.** 🔑 **Importa porque cambia cómo se presupuesta: una
cifra se pone en la propuesta; una solicitud de socio se pone en el cronograma.**

### `121-P4` — el probe de citación, que es lo único que faltaba del entregable

`Receta P120-1` dejó cableada la mitad MIT (cinco repositorios que miden referidos de asistente).
Falta medir **qué dominios cita** un asistente.

> **COTA: `0` repositorios abiertos cruzan los DOMINIOS CITADOS por un asistente con el log de
> referrers de un sitio sin API de proveedor.**

**Si la respuesta es 0, ése es el LÍMITE del entregable y se escribe con su causa**, que es lo que la
nominación 4 pide explícitamente.

### `121-P5` — la tasa base del canal de manifiesto, por fin medida en vez de declarada

**Quinta pasada que esta KB declara la nominación 2 de la 117 sin intentarla.** Se acota: **los 11
slugs de los 56 que tienen manifiesto** (`pasada119_resondeo.json`), **21 cuerpos**, los 21 archivados
`FAMILIA DESCONOCIDA`. **Familia desconocida ≠ campo ausente**, y esa diferencia nunca se midió.

> **COTA: ≤ 2 de los 11 tienen una clave `license` (o `[project].license`) en su manifiesto.**

**Si son ≥ 3, el canal de manifiesto tiene señal que esta KB descartó durante cinco pasadas.**

### `121-P6` — el canal obligado, medido en SUS DOS MITADES por separado (118-P3)

> **COTA (mitad regional): las 4 consultas regionales devuelven `0` repositorios de travel
> verificables que no estén ya en los 1988 del corpus.**
> **COTA (mitad global): las 4 consultas globales devuelven ≥ 1.**

**Las dos mitades se puntúan por separado porque la 118 midió que se comportan distinto, y seis
pasadas las degradaron juntas.**

---

## 🔴 LO QUE ESTA PASADA SE PROHÍBE

1. **Publicar «sin concesión» donde la medida dice «ausente en N rutas».** N se escribe con la N
   nueva (26 nombres × 1 rama = **26**, no 62).
2. **Rellenar tablas.** Si las búsquedas devuelven tres repositorios reales, se escriben tres filas
   y se dice que son tres. **Ninguna fila de cabecera ni de ejemplo como dato.**
3. **Heredar un denominador.** Todos los de arriba están re-derivados aquí (obligación 116).
4. **Tratar el campo `license` de la API como una licencia.** Es afirmación de tercero.
5. **Contar por la marca tipográfica.** Obligación 143, que ya se cobró un orden de magnitud dos
   pasadas seguidas y hoy se habría cobrado 164 falsos positivos.
6. **Decir «cero red» en falso.** Esta pasada tocó red para probar el entorno y lo declara arriba.

---

*Sello de la pasada 121. Serie de ruido **#61**. Cotas: 6 (una con dos mitades puntuadas aparte).
Se puntúa en `compose/predictions_pasada121_scored.md`, en commit SEPARADO y POSTERIOR.*
