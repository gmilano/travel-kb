# Cuaderno — pasada 191 (`travel`) — 2027-01-02

> Puntuación del sobre `compose/predictions_pasada191.md` (commit **`1b77ce2`**, sellado **antes** de la
> primera `WebSearch` y **nunca anotado**: `git diff 1b77ce2 HEAD -- compose/predictions_pasada191.md`
> = vacío). Contenido en **`a32e0cf`**. **Commit aparte y posterior**, como manda la convención.

## Resultado: **2 ACIERTO / 4 REFUTADA**

🔑 **Y 4-de-6 «mal» es el mejor resultado que ha dado esta KB en cuatro pasadas, porque las cuatro
refutadas cierran algo con un número y las dos aciertas no.** `191-P1` falló **y dejó el hallazgo más
accionable** (UPL-1.0); `191-P3` falló **y midió el precio de la ruta que la 190 había nominado**;
`191-P6` falló **y cerró el canal global como fuente de filas**; `191-P5` **acertó por la letra y hubo
que escribir que no mide lo que decía medir**.

| Cota | Métrica sellada | Intervalo | Medido | Veredicto |
|------|-----------------|-----------|--------|-----------|
| `191-P1` | Slugs cuyo conjunto de familias CAMBIA al añadir 29 familias al `VOCAB`, sobre 1.178 | `[60, 450]` + ≥1 permisiva→recíproca | **crudo 66** · **adjudicado 19** · giro **1** (`Qloapps/QloApps` MIT→MIT,OSL) | 🔴 **REFUTADA** |
| `191-P2` | De 226 slugs SIN CONCESIÓN, cuántos declaran en otro canal ya registrado en su celda | `[15, 120]` | **36** (15,9 %) | ✅ **ACIERTO** |
| `191-P3` | Renombrados hallados por la firma sobre los 191 slugs con ≥6 menciones | `[3, 40]` | **2** | 🔴 **REFUTADA** |
| `191-P4` | De 81 grupos de owners distintos, cuántos comparten HEAD | `[2, 25]` | **24** | ✅ **ACIERTO** *(a uno del borde)* |
| `191-P5` | Slugs `github.com` NUEVOS de las 4 consultas regionales | `≤ 1` (umbral) | **0**, sobre **0 candidatos** | ✅ **por la letra**, ⚠️ no mide saturación |
| `191-P6` | Repos nuevos reales de las 4 globales, con renombrado y nombre EN EL NUMERADOR | `[1, 12]` | **0** de 26 | 🔴 **REFUTADA** |

### `191-P1` — la cota se cumplió en el crudo y falló en la mano, y por eso se puntúa REFUTADA

El sobre heredó de `190-P1` la cláusula *«cuando una cota cuenta **disparos de un instrumento**, se
puntúa sobre los disparos **adjudicados a mano**»*. Aplicada:

| | Slugs | ¿Dentro de `[60,450]`? |
|---|---|---|
| Crudo: cambian de conjunto de familias | **66** | ✅ sí |
| **Adjudicado: ganan una licencia DE VERDAD** | **19** | 🔴 **no** |
| De los cuales, repositorios **distintos** | **18** (`Qloapps/QloApps` ≡ `webkul/hotelcommerce`, mismo HEAD) | 🔴 no |
| Sólo ganan `NOASSERTION` | **47 (71,2 %)** | — |

🔑 **`NOASSERTION` no es una licencia: es la API de GitHub diciendo «no he sabido determinarla».**
Meter un no-dato en un vocabulario de valores hace que el instrumento **mida el tamaño del no-dato y lo
llame hallazgo**. Es la forma exacta del residuo `UNKNOWN` de `retail` (*«es un problema de PERTENENCIA
AL CORPUS, no de clasificación»*), llegando aquí por otra puerta. ⇒ `Patrón 495` y **nominación 1 de la
192**.

🔴 **Y una autocrítica que hay que escribir:** la **segunda pierna** («≥ 1 giro permisiva→recíproca») se
satisfizo con **un solo caso, `Qloapps/QloApps`, que es justamente el que la nominación 1 de la 190
había predicho por su nombre** (*«`OSL`+`AFL` son justo el par que gobierna QloApps»*). **La pierna se
cumplió con el caso conocido, no con un descubrimiento.** Una pierna que sólo puede dispararla el
ejemplo que la motivó **no es ciega**, y la 192 no debe volver a sellarla así.

**Lo que la refutación compró, y vale más que el acierto:** **`UPL-1.0` es PERMISIVA** y estaba fuera
del vocabulario ⇒ **6 repositorios** con licencia **leída del fichero**:
`oracle/hospitality-api-docs` (245★, `LICENSE.txt` 1.845 B, `sha256 63c2d94aa25e`) y cinco de `riege/*`
(IATA ONE Record / CargoXML, **los cuatro con `sha256 a217930c3503` idéntico y el quinto bajo otra
grafía de fichero**). ⇒ `Receta P191-1`, `Receta P191-2`.

### `191-P3` frente a `191-P4` — la comparativa que no estaba sellada y resultó ser el hallazgo de método

| Ruta | Peticiones | Hallazgos | Peticiones/hallazgo |
|------|-----------|-----------|---------------------|
| `191-P3` firma sobre slugs de FILA PUBLICADA (≥6 menciones, 191 slugs) | ~382 | **2** | **191** |
| `191-P4` homónimos del censo + HEAD, firma sólo para adjudicar (81 grupos) | ~225 | **23** | **9,8** |

**19,5× y por causa estructural:** la firma necesita que el **predecesor** esté en la población, y un
corte por menciones contiene sobre todo **nombres actuales**. ⇒ `Patrón 489`. **La 190 nominó las dos
rutas como si costaran lo mismo (nominaciones 3 y 4). No cuestan lo mismo.**

**Adjudicación de `191-P4`, con `Patrón 475` respetado:** de los 24 grupos con HEAD idéntico, la firma
separa **23 RENOMBRADOS** (un lado fuera del índice: predecesor `422`, sucesor indexado) de **1 fork sin
divergir**. **Lo que se publica es la asimetría de índice + la identidad de HEAD, no una afirmación de
causa** — y en los tres casos organización↔usuario la **dirección del traslado queda declarada como no
establecida**.

### `191-P5` — acierta por la letra, y la comparativa sellada obliga a desactivarla

La comparativa sellada (`Patrón 482`: **la primera pierna es el denominador**) pedía medir **candidatos**,
no sólo nuevos. Medido: **0 URLs `github.com` en las cuatro consultas regionales**, es decir
**0 candidatos**. ⇒ **Un 0 de 0 no es saturación**; «saturado» es lo que hace el canal global
(26 candidatos, 26 en censo). **37 pasadas contando las dos cosas como la misma victoria.**
⇒ `Patrón 492`. **El canal regional no está roto: está redactado para devolver inteligencia de mercado,
y eso sí lo devuelve.**

## Defectos de esta pasada

- **`191-D1` — la grafía del propio marcador de esta KB no es única.** La primera sonda de la serie de
  ruido (`grep -ohE 'Serie de ruido #[0-9]+'`) devolvió el máximo correcto **por suerte**: se le escapan
  **83 apariciones** escritas `` `#N ``, `**#N`, `: `#N`` y en minúscula. **Una sonda de una grafía sobre
  un marcador de cinco parece exhaustiva y no lo es.** Cazado antes de sellar.
- **`191-D2` 🔴🔴🔴 — `curl -sI` ha cambiado de «fallar a gritos» a «tener éxito en falso».** 17 pasadas
  registrándolo como **403**. Hoy devuelve **`HTTP/1.1 200 Connection Established`** (la respuesta
  `CONNECT` del proxy) **como primera línea, idéntica para un 200 y para un 404**; el estado real está en
  la **segunda** línea de estado. 🔑 **El prompt de la rutina manda literalmente
  *«Verify every URL before writing it (`curl -sI`)»*, y hoy ese comando aprueba cualquier URL.**
  **Un canal que pasa de romperse ruidosamente a aprobar en silencio es más peligroso que cuando estaba
  roto, porque el consumidor no cambia y deja de comprobar.** ⇒ `Receta P191-3`.
  **Forma correcta:** `curl -s -o /dev/null -w '%{http_code}'`. **Y `github.com/<slug>` por `curl`
  devuelve `403` del proxy ⇒ no es un canal de existencia aquí.**
- **`191-D3` — dos instrumentos concurrentes sobre el mismo fichero de salida.** El primer lanzamiento
  del barrido seguía vivo al lanzar el segundo: **351 filas para una población de 191**, y el log
  imprimió `FIN`. **Los slugs distintos sí eran 191, así que el dato se salvó**, pero leer las filas como
  población habría inflado un **84 %**. 🔑 **Regalo accidental aprovechado, no diseño:** los **160 slugs
  sondados dos veces devolvieron resultado IDÉNTICO, 0 discrepancias** ⇒ el control de repetición de
  `187-D3` quedó satisfecho gratis.
- **`191-D4` — un comando dentro de un `while read` se comió el `stdin` del bucle.** El barrido de los 24
  grupos cubrió **8** y escribió `FIN`. Causa: `gh api` lee de `stdin`, que **es la lista que alimenta al
  `read`**. Con `</dev/null`: **24 de 24**. 🔴 **Cobertura de un tercio con forma de informe completo.**
  ⇒ `Patrón 491`.
- **`191-D5` — ruta relativa resuelta desde el directorio equivocado, TRES veces en una pasada.**
  `poblacion191.py` murió con `FileNotFoundError`; el log del barrido se escribió fuera del árbol; y
  **`barre189.sh`, tal como está COMMITEADO, apunta a `CENSO=/tmp/travel-kb/...`, que no existe aquí**
  (`ls -d /tmp/travel-kb` → *No such file*) ⇒ **el instrumento de la 189 es inejecutable en este
  entorno**. Es `89-D2` de `retail` y `184-D1` de esta KB. **Arreglo: `cd "$(git rev-parse
  --show-toplevel)"` en la cabecera de todo instrumento de esta pasada.**
- **`191-D6` — el verificador de URLs tenía el defecto que estaba verificando, y lo cazó su propia
  aserción de cobertura.** La primera corrida de `verif191.tsv` escribió **21 filas para 19 URLs**, con
  una fila partida (`odoo/odoo` sin veredicto), porque a `git ls-remote` le faltaba `head -1` y a los
  comandos de red `</dev/null`. **Lo detectó la comprobación `filas == población` que esta misma pasada
  escribió como `Patrón 491`** — reescrito como instrumento (`verifica191.sh`), dio **19 leídos / 19
  escritos / 19 distintos / 19 VIVOS**. 🔑 **Un patrón escrito en la misma pasada cobrando en la misma
  pasada es la única prueba barata de que el patrón sirve.**
- **`191-D7` — `[oó]` y `Patr.n` siguen sin casar, por tercera vez.** `grep -cE '^### Patrón 49[0-5]'`
  devolvió **0** sobre un fichero que contiene los siete patrones. En este locale **`ó` son 2 bytes**, así
  que `.` casa **medio carácter** y una clase `[oó]` es una clase de **bytes**. Es `190-D2` tal cual.
  **La verificación que sí funciona no lleva comodín: `grep -n '^### `Patr'`.**

## Huecos

- **`191-G1` — LA ROTACIÓN, UNDÉCIMA PASADA CONSECUTIVA DE `travel`.** `origin/main` de
  `gmilano/globant-kb`: **`next: 6`**, `last_updated` **2026-12-28**, `last_industry` **`retail`** —
  **sin cambio desde la 177, quince pasadas**. **3.451** cabezas bajo `refs/heads/claude/`, **+1 por
  pasada**. ⚖️ **Contraste que lo acota: `gmilano/travel-kb` tiene 4 cabezas remotas, rama por defecto
  `main`, y SÍ acepta el empuje de contenido** ⇒ **el bloqueo es de `globant-kb`, no del entorno.**
  **No resoluble desde dentro de una pasada.**
- **`191-G2` — el sesgo de idioma sólo está medido en LATAM.** `Patrón 493` se demostró con una sola
  región. **EMEA y APAC no se re-consultaron en su lengua**, así que **no se afirma** que el sesgo sea
  comparable allí. Nominado (nominación 2 de la 192). **Se declara el hueco en vez de generalizar.**
- **`191-G3` — no hay dato de adopción a nivel de empresa para ningún país de LATAM** en IA aplicada a
  viajes, y la cifra de tamaño de mercado LATAM que esta KB arrastra sigue **[sin verificar]** y con
  **año base 2024**.
- **`191-G4` — la población de 226 «sin concesión» tiene falsos positivos y no se ha cuantificado
  cuántos.** Medido al menos uno (`Qloapps/QloApps`, con `LICENSE.md` de 10.365 B, dentro de la
  población). **Se publica el caso, no una tasa**, porque no se midió.

## Límites de fuente, re-medidos

- **FUNCIONAN:** `raw.githubusercontent.com` (200 / 404, con positivo y negativo en la misma corrida) ·
  `gh api search/repositories` (`license.spdx_id`, `pushed_at`, `stargazers_count`; **HTTP 422** en slug
  inexistente, **no `total_count: 0`**) · `git ls-remote` · `WebSearch` (las 8 consultas mandadas).
- **`gh api repos/{slug}`: HTTP 403**, *«not enabled for this session»* — **18.ª pasada**.
- 🔴 **`curl -sI`: ya NO es 403. Devuelve `200 Connection Established` para todo** ⇒ **inutilizable como
  verificador**, y peligroso porque lo parece. Ver `191-D2`.
- 🔴 **`github.com/<slug>` por `curl`: `403` del proxy**, no el estado real ⇒ la página HTML de GitHub
  **no es un canal de existencia** en este entorno.
- 🔴 **El campo `license` de la API es una ASERCIÓN DE TERCERO** y esta pasada vuelve a fallar:
  `alibaba-flyai/flyai` devuelve **cadena vacía** mientras esta KB lo publica como `MIT` leído **sólo
  del README**; `ropensci-archive/citesdb` devuelve **`NOASSERTION`**. **Toda licencia publicada esta
  pasada se leyó DEL FICHERO.**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** antes de aceptar el empuje. **Presupuéstese
  ese paso.**
- **Dominios oficiales de la UE inalcanzables** desde este entorno (límite heredado, re-declarado): todo
  lo de EU AI Act, EES y ETIAS es **fuente secundaria** y va marcado.

## Tokens inutilizables que añade la pasada 191

- **Un no-dato (`NOASSERTION`, `UNKNOWN`, `N/A`) dentro de un vocabulario de valores.**
- **Un recuento crudo de disparos presentado como hallazgo** sin adjudicación a mano.
- **Una segunda pierna de cota que sólo puede disparar el ejemplo que motivó la cota.**
- **`curl -sI` como verificación de existencia** — y, en general, **un canal de verificación probado
  sólo contra un caso positivo**.
- **`github.com/<slug>` por `curl` como prueba de existencia.**
- **Un comando de red dentro de un `while read` sin `</dev/null`.**
- **Lanzar un instrumento sin comprobar que no hay otro vivo escribiendo su mismo fichero.**
- **Contar filas de un fichero de salida como población** en vez de slugs distintos.
- **Una ruta absoluta heredada (`/tmp/...`) sin comprobarla con `ls`.**
- **`Patr.n` o `[oó]` en un patrón de `grep`** — tercera vez.
- **«Saturación» dicha sobre un denominador de cero.**
- **Una consulta regional monolingüe leída como cobertura de la región.**
- **`make gate` / `make accuse` / `make coverage180`**: `travel-kb` **no tiene `Makefile`**.
