---
industry: travel
region: Global
updated: 2027-01-02
---

# ✈️ Travel & Hospitality KB

> Knowledge base de la industria **Travel & Hospitality** para Globant AI Studios.
> Concierge digital, booking agents, itinerarios verificables, servicing de disrupción,
> revenue management.

## Estado al 2027-01-02 (pasada 199)

**Marcador: 4 ACIERTO — 2 REFUTADA** (`199-P1`, `199-P3`, `199-P4`, `199-P6` / `199-P2`, `199-P5`).

🥇 **`yealexchen/flyai` y `alibaba-flyai/flyai` devuelven el MISMO `HEAD`** (`214bfcc6…`, medido
dos veces): la contradicción que arrastraban 292 citas se cierra con un hash, no con una glosa.

🔴 **Y la causa raíz: el `422` del índice de búsqueda NO discrimina la existencia.**
`facebook/prophet` existe (770 refs) y devuelve `422`, el mismo código que dos controles
inventados que no existen. **597 líneas de esta KB lo usaban como veredicto** ⇒ `Patrón 534`.

🔴 **`rc=0` tampoco es existencia:** `desarrollador011/RegistroNacionaldeTurismo` da `rc=0` con
**cero referencias** — existe y está **VACÍO**, y llevaba dos pasadas archivado como «NO EXISTE»
⇒ `Patrón 531`.

✅ **Nuevo esta pasada: un guardia que corre SIN QUE NADIE SE ACUERDE.**
`.github/workflows/guardia.yml` ejecuta `compose/code/p199-guardia/guardia199.py` en cada push:
comprueba frontmatter (región de vocabulario cerrado), cabecera-de-ejemplo-como-dato, README al
día y las cuatro regiones de `intel/market.md`. **Falla, no avisa.** Probado contra un fixture
roto escrito a mano (rc=1) y contra el árbol real (rc=0) en la misma sesión.

**Canal mandado: 8 de 8 consultas, año calculado, 23 de 23 repositorios ya en el índice, 0 filas
nuevas (décima pasada). Las 4 consultas regionales devolvieron CERO repositorios** — se escribe,
porque el silencio parece cobertura.

🔴 **`199-G1`: la rotación lleva 19 pasadas consecutivas en `travel`.** 3.459 ramas `claude/*` en
el remoto de control contra un `main` que sigue diciendo `next: 6`. Causa medida: cada corrida
tiene prohibido empujar a `main`. **Es del arnés, no de la pasada.**

## Estado al 2027-01-02 (pasada 198)

**Marcador: 4 ACIERTO — 2 REFUTADA** (`198-P2`, `198-P3`, `198-P5`, `198-P6` / `198-P1`, `198-P4`).

- 🥇 **196 citas `fichero:línea` reparadas**: el grupo APENDA baja de **56,5 %** a **20,3 %** de
  rotura (`NO_SOPORTADA` 306 → 110). Primera pasada que **repara** en vez de sólo medir.
- 🔴 **`198-P1` refutada por su propia aritmética**: `63,8 %` dentro de ±4 implica `110,4`, que
  cae fuera del intervalo `[120, 210]` derivado de esa misma medida ⇒ `Patrón 526`.
- 🔴 **El `README` estuvo caduco en 52 de las últimas 58 pasadas (89,7 %)**, no «dos veces».
  Guardia nuevo en `compose/code/p198-readme/readme198.py`; **hoy pasa (desfase 0)**.
- ✅ **Des-duplicado 564 → 559 exactos** con `repo_v2()` y prueba de hermana; 5 funden, 3 sólo
  renombran.
- ✅ **Métrica de huérfanas cerrada en 0** con la prueba de contenido de fila, **MAPA = 142**.
- 🔴 **Canal saturado, noveno recuento**: **23 de 23 repositorios ya en el índice**, **0 filas de
  agente nuevas (novena pasada)**, **0 de 20 hechos nuevos (primera vez)**.
- 🔴 **Contradicción abierta y nominada**: la KB dice a la vez que `alibaba-flyai/flyai` existe
  renombrado y que `yealexchen/flyai` «no existe; ninguna rama resuelve» — **`HEAD` resuelve**.
- ⚠️ **Primera pasada con deleciones en los ficheros de contenido** (196 líneas reescritas, sin
  cambio en el número de líneas de ningún fichero).
- 🔴 **Rotación bloqueada: decimoctava pasada consecutiva de `travel`.**
## Estado al 2027-01-02 (pasada 197)

🔴 **LO PRIMERO, Y OTRA VEZ ES SOBRE ESTE FICHERO: el bloque más reciente era el de la pasada 191 y las
pasadas 192–196 no prependieron ninguno — 5 pasadas de desfase.** La 190 lo encontró a **46** pasadas, lo
arregló y lo nominó; la 191 midió **0** y lo mantuvo; **en cuanto dejó de estar en la lista de
nominaciones, volvió a caducar.** 🔑 **Un arreglo que depende de que alguien lo recuerde no es un
arreglo.** Es la tercera vez que se repara a mano ⇒ **nominación 6 de la 198: que lo compruebe un
instrumento.**

**Resultado: 3 ACIERTO / 3 REFUTADA**, y **las tres refutadas son el entregable**. De las tres acertadas,
**dos caen en el borde EXACTO de su intervalo y una es cierta por construcción.**

| Cota | Qué medía | Resultado |
|------|-----------|-----------|
| `197-P1` | Reconstruido el índice con ANCLA DE TEXTO, ¿cuántos loci no contienen su entidad? | ✅ **ACIERTO** — **0** de 5.094 ∈ `[0,20]`, 🔴 **cierto POR CONSTRUCCIÓN** |
| `197-P2` | De 4.337 `SLUG`, ¿cuántos reciben polaridad por la celda de veredicto? | 🔴 **REFUTADA** — **606 (14,0 %)** ∉ `[2.000,3.800]` |
| `197-P3` | Excluido el andamiaje, ¿cuántos repositorios quedan? | ✅ **ACIERTO** — **564** ∈ `[560,564]`, **borde exacto**; auditado da **559** |
| `197-P4` | De 30 instrumentos, ¿cuántos toman el control positivo DEL DATO? | ✅ **ACIERTO** — **3** ∈ `[3,15]`, **borde exacto**; detector al **50 %** |
| `197-P5` | Con la prueba de catálogo, ¿cuántos grupos huérfanos quedan? | 🔴 **REFUTADA** — **1** ≠ 0 (de 4; filas 7→2; guardia MAPA=142 intacta) |
| `197-P6` | De 73 citas de prosa hacia los ficheros que PREPENDEN, ¿cuántas están rotas? | 🔴 **REFUTADA** — **72 (98,6 %)** ∉ `[30,70]`, **por la pierna ALTA** |

### Lo que esta pasada deja utilizable mañana

- 🥇🥇🥇 **«Append-only» no es append-only, y la prueba es un desfase CONSTANTE de +3.** De **936** citas
  `fichero:línea` escritas a mano, **305 de 537 hacia los seis ficheros que APENDAN están rotas (56,8 %)**
  — y apendar no desplaza líneas. La distribución lo explica: **moda +3, 101 de 271, y 63,8 % dentro de
  ±4**, frente a los que prependen, **dispersos en miles** (moda +3318, 9,2 %). **Una inserción de tres
  líneas arriba del fichero invalidó 101 citas en silencio.** ⇒ `Patrón 521`. **El remedio es de coste
  OPUESTO en cada grupo, y el del grupo grande es barato.**
- 🥇🥇🥇 **El ancla de texto funciona y está medida contra su alternativa:** tras un prepend simulado,
  el número de línea resuelve **0 de 723** y el ancla **723 de 723**; el resolvedor combinado llega a
  **5.094 de 5.094 (100,0 %)** frente al **85,8 %** del número. **Los «722 loci rotos» de la 196 eran un
  TECHO** —el 100 % de los loci de esos dos ficheros, el 0 % de los otros 4.359— **y una métrica saturada
  no puede detectar empeoramiento.** ⇒ `Patrón 522`.
- 🥇🥇 **Una columna de veredicto no es un campo de polaridad:** 606 de 4.337 (14,0 %), y dentro de ese
  14 % hay **517 valores distintos sobre 606 celdas (85,3 % únicos)**, el mayor al 2,0 %. **Es prosa libre
  dentro de una columna.** Con `196-D2` (co-ocurrencia, precisión 5,6 %) ya son **dos vías baratas
  cerradas con número.** ⇒ `Patrón 524`.
- 🥇🥇 **`Patrón 488` y `196-D1` producen código indistinguible:** verificar un literal contra la
  población (obligatorio) y elegir un miembro por predicado (prohibido) **se escriben igual**; sólo las
  separa de dónde sale la IDENTIDAD. El detector acertó **3 de 6 (50 %)**, y el de `ls-remote` dio
  **38 → 37 → 19** en tres afinados sin que cambiara un fichero. ⇒ `Patrón 523`.
- 🔴 **`git ls-remote URL HEAD` devuelve MÁS DE UNA LÍNEA** — `odoo/odoo` da **3** (publica
  `refs/remotes/dev/HEAD` y `refs/remotes/odoo-dev/HEAD`) contra **1** de `valhalla/valhalla`. **17 de 19
  sondas que capturan un hash para compararlo no recortan**, y **todas están en los instrumentos de
  renombrado/homónimo**, donde un hash concatenado se lee como *«HEAD distinto ⇒ homónimo»*.
- 🥇 **Inteligencia: 1 hecho nuevo de 11, y es un BLOQUEO DE RIEL en LATAM.** Para operar agentes
  abiertos sobre la oferta global **aún se exige tarjeta emitida en EE.UU. o Canadá**, y la
  **certificación de adquirentes y comercios se estima 2027–2028 país por país**. Llena un hueco que esta
  KB se había medido a sí misma (`acquirer` 0 en todo el corpus). 🔑 **Siete pasadas escribiendo que «el
  cuello está en la reserva y el pago»; ésta es la primera con MECANISMO y CALENDARIO.**
- 🔑 **`Patrón 493` confirmado y con el signo invertido:** esta vez la consulta de LATAM **en inglés sí
  devolvió travel**; lo que sólo sale en español es **la fricción operativa**. ⇒ **El idioma no es un
  interruptor de «hay/no hay»: filtra QUÉ CLASE de hecho vuelve.**
- 🔴 **El canal mandado: 15 de 15 repositorios ya estaban en el catálogo (100,0 %), octava pasada con 0
  filas nuevas, y el cero se escribe.** Sigue **contaminado**: posición 1 de la primera consulta es
  `yealexchen/flyai` como *«fully open source under the MIT license»* — **306 citas aquí, y esta KB lo
  tiene por inexistente.**
- 🔴 **Tres de las cuatro regiones dan CERO normativo informado, cuarta pasada.** Sólo **EMEA** tiene
  fecha (**2 de agosto de 2027**, techo **35 M€ / 7 %**), y **el Reino Unido va por el otro lado**: EMEA
  son dos mercados regulatorios dentro de una región.

### Deudas abiertas

- 🔴 **La licencia de este repositorio, 57.ª pasada.** Se publica un censo de **644 cuerpos de licencia
  de terceros** y un juicio sobre 11 licencias de franja ajenas, **desde un repositorio sin fichero de
  concesión de ningún tipo.** Decisión del dueño.
- 🔴 **La rotación, 17.ª pasada consecutiva de `travel`.** `origin/main` de `globant-kb` sigue en
  `next: 6` desde 2026-12-28; **3.457 ramas `claude/*`**; esta sesión sólo puede empujar a
  `claude/ecstatic-mccarthy-xemuh8`. **`travel-kb` sí acepta el empuje a `main`: el bloqueo es de
  `globant-kb` y no es reparable desde aquí.**
- 🔴 **Fuente primaria europea, cuarta pasada sin abrir ninguna.** `transition-pathways.europa.eu` y
  `www.wtm.com` siguen **fuera de los dominios de red permitidos a la sesión (`ENOTFOUND`)**: es un
  ajuste de red que alguien tiene que autorizar.

## Estado al 2027-01-02 (pasada 191)

**Desfase de este fichero, medido (nominación 8 de la 190): 0 pasadas.** La 190 lo encontró **46
pasadas caduco** y lo corrigió; esta pasada lo mantiene al día. 🔑 **Un fichero con convención de
apéndice se queda caduco en silencio, porque nada falla — sólo deja de crecer.**

**Resultado: 2 ACIERTO / 4 REFUTADA**, y **las cuatro refutadas son el entregable**.

| Cota | Qué medía | Resultado |
|------|-----------|-----------|
| `191-P1` | Ensanchar el `VOCAB` con 29 familias y re-cosechar: ¿cuántos slugs cambian de familia? | 🔴 **REFUTADA** — crudo **66** ∈ `[60,450]`, pero **adjudicado a mano 19** ∉ `[60,450]`. Se puntúa lo adjudicado (`190-P1`) |
| `191-P2` | De 226 slugs «sin concesión», ¿cuántos declaran en otro canal? | ✅ **ACIERTO** — **36 de 226 (15,9 %)** ∈ `[15,120]` |
| `191-P3` | Firma de renombrado sobre 191 slugs de fila publicada | 🔴 **REFUTADA** — **2** ∉ `[3,40]` |
| `191-P4` | De 81 grupos de homónimos, ¿cuántos comparten HEAD? | ✅ **ACIERTO** — **24** ∈ `[2,25]` (**a uno del borde**; el intervalo se mueve en la 192) |
| `191-P5` | Canal mandado regional, umbral ≤ 1 nuevo | ✅ por la letra, **pero 0 de 0**: no mide saturación ⇒ `Patrón 492` |
| `191-P6` | Canal mandado global, nuevos reales tras descontar renombrados y homónimos | 🔴 **REFUTADA** — **0 de 26** ∉ `[1,12]` |

### Lo que esta pasada deja utilizable mañana

- 🥇🥇🥇 **`UPL-1.0` es permisiva y estaba fuera del vocabulario.** Seis repos con licencia **leída del
  fichero**: [`oracle/hospitality-api-docs`](https://github.com/oracle/hospitality-api-docs) (245 ★) y
  cinco de **`riege/*`** (IATA ONE Record / CargoXML). **Globant puede construir encima.**
  ⇒ `Receta P191-1` (integración OPERA) y `Receta P191-2` (carga aérea).
- 🥇🥇🥇 **23 repositorios están publicados bajo dos nombres** (predecesor fuera del índice, sucesor
  indexado, HEAD idéntico): `all-hands-ai/openhands`→`openhands/openhands`,
  `geekan/metagpt`→`foundationagents/metagpt`, `facebook/prophet`→`meta/prophet`,
  `amadeus4dev/amadeus-ruby`, `eurocontrol/pybada`, `netex-cen/netex`, `nabeelio/phpvms`,
  `yealexchen/flyai`→`alibaba-flyai/flyai`, `telivity-otaip/otaip`→`telivityai/otaip` (el 4.º slug más
  citado de esta KB) y 14 más. **Están nombrados: la 192 edita, no descubre.**
- 🥇🥇🥇 **El idioma de la consulta es un filtro de mercado** (`Patrón 493`). La consulta regional de
  LATAM en inglés devuelve cero travel; en español devuelve Despegar (>20 % de FTE agénticos, SOFIA con
  >1M conversaciones/mes) y el agente de LATAM Airlines sobre Gemini/Vertex. **El hueco estaba en la
  consulta, no en el mundo.**
- 🥇🥇 **La ruta barata para renombrados es el censo, no la firma** (`Patrón 489`): **9,8 peticiones por
  hallazgo contra 191.**
- 🥇🥇 **Un renombrado hacia `*-archive` es un aviso de deprecación** (`Patrón 490`):
  `ropensci/citesdb` → `ropensci-archive/citesdb`, **43 meses parado**, publicado aquí como vivo.
- 🔴 **`curl -sI` ha dejado de fallar a gritos para tener éxito en falso** (`191-D2`, `Receta P191-3`).
  Tras 17 pasadas devolviendo 403, hoy devuelve `HTTP/1.1 200 Connection Established` **igual para un
  200 que para un 404**. **El prompt de la rutina manda exactamente ese comando para verificar URLs.**
- **El cuello de botella del mercado se movió:** la adopción ya no es el problema en ninguna región
  (52 % NA · 50 % EMEA · 64 % APAC); **43 % de demanda contra 20 % de inventario reservable por agente.**

### Deudas abiertas

- 🔴 **La licencia de este repositorio, 50.ª pasada.** 20.171 filas, 2.138 slugs, 156.597 líneas,
  **ningún fichero de concesión**. Decisión del dueño.
- 🔴 **La rotación, 11.ª pasada consecutiva de `travel`.** `origin/main` de `globant-kb` sigue en
  `next: 6` desde 2026-12-28. La sesión sólo puede empujar a `claude/<rama>` (**3.451** cabezas).
  **El bloqueo es de `globant-kb`: `travel-kb` sí acepta el empuje.**

## Estado al 2027-01-02 (pasada 190)

> 🔴 **LO PRIMERO, Y ES SOBRE ESTE FICHERO: el bloque de estado más reciente de este `README.md` era el
> de la pasada 143 mientras los ocho ficheros de contenido iban por la 189 — 46 pasadas de desfase en
> el primer fichero que abre un ingeniero de estudio.** Los bloques de abajo son historia correcta; lo
> que faltaba era prepender. Corregido aquí.
>
> 🥇🥇🥇 **El hallazgo de la pasada: una celda que AVISA de una licencia restrictiva se cosecha como la
> afirmación contraria.** `verticals/solutions.md:2995` dice *«**OSL-3.0** (recíproca, **ni MIT ni
> Apache**)»* para `Qloapps/QloApps` —la plataforma hotelera más madura de esta KB— y el cosechador de
> familias registra **`MIT`**. Dos causas que se multiplican: **`OSL-3.0` no está en su vocabulario de 30
> términos**, y **no hay detección de negación**, así que *«ni MIT»* se archiva como *«MIT»*.
> ⇒ `Patrón 484`. **Es el único error de esta familia cuyo signo es el contrario del que se quería.**
>
> 🔑 **Y la cota de ese hallazgo se REFUTÓ, que es lo que lo hace utilizable:** el instrumento marcó
> **17 slugs**, y **leídos a mano los 17** resultaron **6 negaciones reales**, **6 celdas de
> *«no hay fichero, pero otro canal declara X»*** (⇒ `Patrón 485`, y es la clase **dominante**), **4
> falsos positivos de mi propio instrumento** y **1 concesión acotada**. **6 de 1.177 = 0,51 %.** La
> negación es real, tiene nombre y línea, **y es pequeña**.
>
> ✅ **Cerrado con número: `COPYING*`** — **0 de 76** slugs publicados como «sin concesión» tienen
> concesión, con **8 grafías** y controles sostenidos. **La prueba de NOMBRE** — re-puntuadas las
> pasadas 187/188/189, **bajan las tres** (−26,8 / −9,1 / −10,5 puntos); caza sola a
> `benct/opentraveldata`, que la 189 tuvo que cazar a mano. **Su límite también está medido:** 76
> nombres del censo tienen ≥ 2 dueños y **los grupos grandes son nombres genéricos** (`travel-agent`, 6
> dueños), así que **un homónimo no prueba un alias** ⇒ `Patrón 487`.
>
> 🔴 **El defecto más caro no publicó ni una cifra falsa, y por poco:** se iba a titular que
> *«`raw` 200 + `search repo:` 422 **no** es firma de renombrado, porque `facebook/react` lo devuelve»*.
> **`facebook/react` está renombrado a `react/react`** (mismo HEAD `599f5cd016e1`, 251.836★). **«Eso no
> puede estar renombrado» es una creencia de fondo, no una medición** ⇒ `Patrón 486`. De paso se
> corrigen dos slugs que esta KB publica con el nombre viejo: **`All-Hands-AI/OpenHands` → `OpenHands/OpenHands`**
> (4 apariciones; **MIT LEÍDA DEL FICHERO**, 1.095 B, sha `c227344622bf`, 96.852★) y
> **`google/transit` → `MobilityData/gtfs`** (2 apariciones; **Apache-2.0 leída**, 11.327 B, sha `4ca8bf86d222`).
>
> 📡 **Mercado, las cuatro regiones:** adopción de viajero **33 % NA · 50 % EMEA · 64 % APAC ·
> «avanzada» LATAM** contra **reservas referidas por AI < 1–2 % del volumen**. **El cuello no está en el
> planificador: está en la reserva y el pago.** **EMEA es la única región con una FECHA de cumplimiento**
> (2 de agosto de 2027, **fuente secundaria**); **North America, APAC y LATAM dan cero normativo
> informado** — buscado y escrito, no silencio. **APAC lidera la adopción y la usa para VALIDAR lo ya
> conocido** (dentsu), lo que invierte el argumento de venta justo donde parecía más fácil.
>
> 🔴 **Bloqueo estructural, 14 pasadas: la rotación.** `origin/main` de `gmilano/globant-kb` sigue en
> **`next: 6`** desde la 177 y **`travel` ha corrido 10 veces seguidas (181–190)** mientras las otras
> once industrias llevan 6 días sin pasada. **Causa nombrada:** la sesión sólo puede empujar a
> `claude/<rama>`, nunca a `main` — ~3.450 cabezas remotas bajo `refs/heads/claude/`, **+1 por pasada**.
> **Requiere a alguien con escritura en `main`.**

**Resultado de las cotas:** **3 ACIERTO / 3 REFUTADA** — `190-P2` (✅, **en el borde exacto**),
`190-P3` (✅, 3 de 3), `190-P5` (✅, 36.ª saturación regional) · `190-P1` (🔴, 6 adjudicados frente a un
suelo de 8), `190-P4` (🔴, 2 nuevos de 26 — **y los 2 se caen al auditarlos**), `190-P6` (🔴, 0 de 76).
Detalle en `compose/predictions_pasada190_scored.md`.

## Estado al 2026-12-31 (pasada 143)

> 🔴 **LO PRIMERO: UN BAR QUE CUENTA PRESENCIA DE FICHERO NO RESPONDE UNA PREGUNTA SOBRE CADUCIDAD
> DE CELDA.** La nominación 1 de la 142 pedía *«medir cuántas celdas de ausencia han caducado»*;
> el bar sellado contaba *«cuántos repositorios sirven hoy un fichero de licencia»*. **Midió 15 de
> 238 — ACIERTO dentro de `[8,40]` — y respondió 1 de 17 a la pregunta real.** De los 17: **1
> caducidad real, 9 `Patrón 294`** (otra celda del mismo slug ya publicaba la familia; la corrección
> se hizo por apéndice y la celda vieja sigue en pie) **y 7 artefactos del censo**.
> ⇒ `Patrón 301`. **Regla que deja: escribir bar y pregunta en dos líneas y subrayar el sustantivo
> de cada una antes de sellar.**
>
> 🔴 **Lo segundo, y es la dirección cara otra vez:** la única caducidad real, `maicen/bim-guard`
> (celda *«Sin licencia»* del **2026-12-03**), sirve hoy un `LICENSE@main` de **34.522 B** que es
> **`AGPL-3.0`**. **Una celda de ausencia que caduca no se vuelve buena noticia** ⇒ `Patrón 306`.
>
> 🔴 **Lo tercero, y es propio de esta industria:** el vocabulario de familias de licencia que tres
> pasadas heredaron **no contiene `CC0`, `CC-BY` ni `EUPL`** — **449 apariciones en celda** que
> ningún instrumento de esta KB podía ver. El plano fundacional de travel **no es código, son
> feeds** (`GTFS`, `GBFS`, `OSM`), **concedidos con `CC0`/`CC-BY`/`ODbL`** ⇒ `Patrón 302` +
> `Receta P143-2`.
>
> 🔴 **Lo cuarto, y es el defecto más caro aunque no publicó ni un dato falso:** el barrido devolvió
> **0 de 238 con los controles en verde 5/5**, porque `IFS=$"\t"` en bash es **sintaxis de
> traducción** y el lote partió los campos **por la letra `t`**. **Un control que no atraviesa la
> ruta que produce el número no es un control** ⇒ `Patrón 304` + `Receta P143-3`.
>
> ✅ **Lo quinto: cerrada una nominación que cinco pasadas repitieron sin medir.** `curl -sI` **no
> está roto**: su primera línea es el **`HTTP/1.1 200 Connection Established`** del proxy, no el
> estado del recurso; con `%{http_code}` devuelve el `404` correcto ⇒ `Patrón 305`. **El síntoma
> estaba publicado siete veces en este repositorio; la causa, cero.**

**Marcador: 6 ACIERTO — 0 REFUTADA.** 🔴 **Y no es un buen pase: un pase en el que todas las cotas
aciertan es un pase con los bares anchos.** Lo que esta pasada aprendió salió de las **obligaciones
selladas junto a los bares** y de **dos controles que fallaron** (`143-D2`: el positivo `odoo/odoo`
caducó porque la 141 reparó la celda ⇒ `Patrón 303`), **no de los veredictos**.

✅ **Y por primera vez esta KB midió su propia reparación en vez de declararla:** la población
sellada de «los 19» **da 17 hoy**, y los dos que faltan son `odoo/odoo` (arreglado por la **141**) y
`noi-techpark/transmodel-api` (por la **142**).

**Números de la pasada:** 7.227 sondas (`7.208 × 404`, `19 × 200`), 6 patrones nuevos (301–306),
3 recetas (`P143-1..3`), 9 defectos declarados, **0 filas nuevas** — las 4 consultas regionales
devolvieron **0 slugs de `github.com`** (decimocuarta saturación) y las 4 globales **16 slugs, los 16
ya en fila** (de 4 a 169 celdas).

🔴 **Bloqueo de rotación, cuarta pasada consecutiva:** `origin/main` de `gmilano/globant-kb` sigue en
`next: 6` (`travel`), así que **la 141, la 142 y la 143 han procesado la misma industria y la 144
volverá a hacerlo.** Es permiso de escritura, no un defecto arreglable desde dentro de una pasada.

## Estado al 2026-12-30 (pasada 142)

> 🔴 **LO PRIMERO, Y CORRIGE A LA PASADA DE AYER: `LICENSES/MIT.txt` NO DICE QUE EL PROYECTO SEA MIT.**
> La 141 rescató la celda *«`public-transport/transitous`: SIN CONCESIÓN»* y la corrigió citando
> `LICENSES/MIT.txt` (200). Leído un nivel más abajo, **el código de `transitous` (795★, empujado hoy)
> es `AGPL-3.0-or-later`**, en la cabecera SPDX de `src/metadata.py`; el `MIT` del directorio es de
> algún fichero del árbol. **Un directorio `LICENSES/` es el CONJUNTO de licencias que el árbol USA,
> no la concesión del código.** ⇒ `Patrón 297`.
> ⚠️ **Y la dirección del error es PERMISIVA**, la peligrosa: la 141 midió el primer error restrictivo
> de esta flota y la 142 mide su inverso sobre el mismo repositorio.
>
> 🔴 **Lo segundo, para una propuesta: el entregable de licencia es un ÁRBOL SPDX, no una tabla.**
> Los dos repositorios REUSE del vertical **conceden cosas distintas a rutas distintas del mismo
> slug**: `feeds/**.json` → `CC0-1.0` (se toma entero), `src/**` → `AGPL-3.0-or-later` (SaaS obliga a
> publicar el fuente). **Una celda por repositorio le da la misma respuesta a dos clientes que piden
> cosas opuestas.** Usar **`Receta P142-3`**: una fila por RUTA.
>
> 🔴 **Lo tercero, y es el modo de fallo dominante de esta KB, medido: no declaramos ausencia de más,
> publicamos `MIT` desde un README.** De los 5 conflictos resueltos hoy, **4 se resolvieron CONTRA la
> celda que afirmaba familia**: `yealexchen/flyai` (15 celdas MIT), `michaelpersonal/trip-optimizer`
> (25), `tanayshah11/travel-mcp-server` (2) **no tienen fichero de concesión en 5 grafías**, y
> `prakashsanker/flights-mcp-server` (3 celdas MIT) **ni siquiera menciona licencia en su README**.
> Ver **`Receta P142-1`**.
>
> ⚠️ **Y una celda de ausencia SIN FECHA caduca sola:** `JourniOne-ai/JourniOne-Planning-Skills`
> (1.189★) estaba publicado aquí como *«la trampa más grande del vertical»* y **hoy `main/LICENSE`
> devuelve `200` con `MIT License`**. La celda era **cierta el 2026-11-23**. ⇒ **`Receta P142-2`**:
> toda celda de ausencia lleva su fecha de lectura.

## Estado al 2026-12-30 (pasada 140)

> 🔴 **LO PRIMERO, MEDIDO EN LA PASADA 140 Y CONTRA UN DENOMINADOR: el sesgo LATAM de licencias que
> esta flota arrastraba desde `retail` NO EXISTE como sesgo de vocabulario.** De los **182 ficheros
> de concesión** del corpus de esta KB, **CERO** están en español, portugués o italiano, y los **21**
> cuerpos no ingleses son **`README.md` los 21**. Una concesión es un instrumento jurídico y el mundo
> la escribe en inglés aunque el proyecto sea brasileño, argentino, mexicano o italiano
> (`odoo/odoo`, `TadaSoftware/PyNFe`, `cgarza880615/erp-agencia-viajes`: README en su idioma,
> `LICENSE` en inglés).
> ⇒ **Regla de diligencia para un encargo LATAM:** no esperes el grant en español; espéralo en inglés
> o **ausente**, y espera que lo único en español sea una **declaración de README**, que por
> `Patrón 279` **no concede nada**. Ver `Patrón 293` y **`Receta P140-3`**.
>
> 🔴 **Y lo segundo, porque cambia cómo se lee cualquier fichero de recorte:** un lector de concesión
> apuntado a un `ENTERPRISE-LICENSE.md` o un `COMMERCIAL.md` devuelve **la familia de lo que el
> fichero EXCLUYE**. `medusajs/medusa@develop/ENTERPRISE-LICENSE.md` se lee **`MIT`** porque dice
> *«are **not** licensed under the MIT License»* y el `not` está dos palabras a la izquierda.
> **El resultado peligroso no es `OTRA` —que se audita— sino una familia permisiva con pinta de
> respuesta.** Usar `compose/lector_concesion_v10.py` (canal de NEGACIÓN, 9/9 controles) y las
> **cuatro preguntas** de `Receta P140-1`, no una.
>
> ⚠️ **Tercero, para una propuesta de agencia: «licencia permisiva» y «entregable white-label» NO son
> la misma columna.** `ivannikolovbg/repull-channel-manager` es gratis hasta 100 anuncios y **exige
> «Powered by Repull» visible en todo despliegue público**; `MikkoParkkola/trvl` publica tarifa de
> USD/EUR 100–500 al mes **que sólo cubre *«one organization's own apps»*** — entregarlo dentro del
> producto de un cliente es *resale* y **la tarifa no aplica**. Ver la columna «¿entregable
> white-label?» en `verticals/solutions.md` y **`Receta P140-2`**.

## Estado al 2026-12-30 (pasada 123)

> 🔴 **LO PRIMERO QUE HAY QUE SABER, MEDIDO EN LA PASADA 123 Y QUE CORRIGE A ESTE PROPIO FICHERO:**
> **`QloApps` NO es «OSL-3.0 el core + AFL-3.0 los módulos».** De sus **61 módulos**, los **24** que
> contienen la funcionalidad hotelera —incluido **`hotelreservationsystem`, el motor de reserva**—
> traen un **EULA comercial de Webkul Software Pvt. Ltd.** que **PROHÍBE las obras derivadas**, se
> cobra **por compra**, ata la licencia **a un dominio** y se litiga en **Delhi, bajo ley de la
> India**. **CERO de ellos son AFL-3.0.** Los 37 módulos AFL son los **bloques de tienda heredados
> de PrestaShop**.
> ⇒ **La recomendación «la extensión propietaria va en un módulo, no en el core» apunta al único
> sitio donde derivar está prohibido.** Usar **`Receta P123-1`** en su lugar.
> ⇒ **Si el cliente necesita derivar el núcleo hotelero, la única opción permisiva verificada es
> [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)** (**Apache-2.0** re-verificada,
> `license.txt`, 11.358 B, **188★**, rama por defecto **`develop`**).
> 🔴 **Y no se lea una licencia sin decir de qué RAMA:** `aiconec/garp-hotel` da **AGPL-3.0 en
> `main`** y **Apache-2.0 en `develop`**. Ver `Patrón 233`–`Patrón 236`.

## Estado al 2026-11-30

Reescritura completa. El contenido anterior databa del 2026-07-02 y tenía filas de ejemplo
publicadas como datos (celdas de guión con la leyenda de pendiente), repos muertos y colisiones de keyword
(un árbol genealógico listado como agente de travel). Todo lo que hay ahora fue verificado:
existencia por `git ls-remote`, estrellas y actividad por la API de GitHub, y **licencia leída
del archivo de licencia**, no del badge.

**Las tres cosas que hay que saber antes de una reunión con cliente:**

1. **El viajero planifica con AI y no compra con AI.** 52% planifica / 2% reserva en EE.UU.
   (Phocuswright 2026); 8% confía en que la AI complete una reserva. El entregable honesto
   termina antes del pago o lo entrega al merchant of record.
2. **IATA no emitió estándar agentic.** NDC + ONE Order son la base; MCP y UCP los construyen
   proveedores. NDC **no es obligatorio**. La neutralidad de protocolo es la habilidad vendible.
3. **La licencia es arquitectura.** Los repos más grandes del vertical son copyleft
   (TREK AGPL-3.0, QloApps OSL-3.0); lo permisivo es la infraestructura. **Corrección del
   2026-11-28: Kamra NO es AGPL-3.0.** Su `license.txt` (11.358 B) es Apache-2.0 íntegro y su
   `pyproject.toml` lo declara; hay un `TRADEMARK.md` aparte que reserva sólo la marca. Es el PMS
   permisivo más activo del vertical (116★, commit de hoy). Ver `verticals/solutions.md`.
4. **El tramo terrestre informa pero no vende.** (quinta pasada, 2026-11-23) Consultar un tren
   europeo está resuelto con código ISC/MIT vivo; **vender uno no tiene una línea de open source
   en el mundo**. El estándar de venta **OSDM es Apache-2.0** y respaldado por la TSI de
   telemática de la UE — y `osdm client implementation` devuelve **0 repositorios**.
5. **La accesibilidad se audita pero no se promete.** (séptima pasada, 2026-11-23) Auditar el
   flujo de reserva contra la EAA tiene herramientas Apache vivas; responder "¿puedo entrar en
   silla de ruedas?" tiene **0 agentes open source**, y schema.org **no tiene término** para eso
   en un lugar. El vocabulario de la industria (OpenTravel) existe y **no tiene licencia**.
6. **El agente reserva y no puede facturar — y si no pasa la identidad fiscal del comprador
   en la reserva, el IVA se pierde para siempre.** (undécima pasada, 2026-11-23) Es el primer
   plano donde la pieza cara ya existe y es permisiva (`wmixvideo/nfe` 770★ Apache-2.0,
   `mustangproject` 497★ Apache-2.0, los dos con push de hoy) y lo que falta es **un campo**.
   Y es el primer plano donde **la capa open source más fuerte es de LATAM**, porque Brasil
   obliga desde 2008.
7. **El acto regulado es *hablar*, no ejecutar — y la capa agentic del vertical nació en catorce
   semanas.** (duodécima pasada, 2026-11-28) Describir una cobertura, **recomendar** un límite o
   **comparar** pólizas es un acto licenciado en EE. UU., y EIOPA preguntó en septiembre de 2026 si
   un chatbot que filtra productos o recomienda está **distribuyendo seguros** bajo la IDD. El
   concierge ya desplegado que contesta «¿esto me lo cubre?» **cruzó un límite sin cobrar nada**.
   Los seis repos agentic de seguro de viaje que existen fueron creados entre el **2026-08-22 y el
   2026-11-08**, ninguno pasa de 2★, y **cuatro ya traen la baranda escrita en el README** sin que
   el regulador haya cerrado la frase (`voyara`, MIT: *«quote a policy without letting them buy
   one»*). Es también el primer plano donde **lo vertical está mejor licenciado que lo horizontal**.

8. **El esquema le pasó por encima al conector: el campo existe y el validador no.**
   (decimotercera pasada, 2026-11-28) El número de registro de una unidad de alojamiento —el eje
   del Reglamento (UE) 2024/1028 (aplicable desde el **2026-05-20**), del CIN italiano, de la Local
   Law 18 de Nueva York, del STRA Register de NSW, del padrón de la CDMX y de la Ley 6255 de CABA—
   **ya tiene campo tipado en los dos protocolos abiertos de STR**, y **cero** implementaciones que
   lo validen contra un registro: ocho búsquedas en GitHub en **0**. VRP tipifica `evidence` ∈
   {`self_declared`, `registry_verified`, `state_attested`} y **exige descargo cuando es
   autodeclarado**, así que **toda implementación abierta de hoy sólo puede emitir
   `self_declared`**. Y es el plano que **refina** la ley de la pasada de retail: los plazos **ya
   pasaron** y lo que apareció fue **el esquema**, porque *un plazo coordina voluntarios de
   estándares, no de integración*. Además: en España el Supremo **anuló el registro** y
   **sobrevivió el deber de transmisión** — construir contra el caño, no contra el registro.

9. **La ley obliga, el esquema existe y el evaluador no está escrito — segunda pasada consecutiva
   con esa forma.** (decimocuarta pasada, 2026-11-29) Es el **primer plano cuyo sujeto es el
   personal del operador y no el viajero**. El solver con el que se resuelve el rostering tiene
   **14.470★ y Apache-2.0** (`or-tools`, push de anteayer); el repo de tripulación aérea más
   estrellado del mundo tiene **19★ y murió en 2021** (`crewml`); la capa que el regulador
   **obliga** a demostrar son **ocho repos de 0–2★, seis sin archivo de licencia y seis creados y
   abandonados el mismo día**; y la ciencia en la que se apoya el FRMS es **un solo repo en todo el
   mundo**, AGPL-3.0 y muerto desde 2023 (`FIPS`). **Ley del gradiente regulatorio inverso: el
   código abierto se detiene exactamente donde equivocarse genera responsabilidad.**
   La pieza que salva la pasada es [`crewlm/crew-rules`](https://github.com/crewlm/crew-rules)
   (**Apache-2.0**, 1★, creada en septiembre de 2026): la única ontología abierta y neutral de
   proveedor de reglas de tripulación — y **declara ella misma que la evaluación se delega a un
   motor externo que nadie publicó**.
   Dos inversiones más: **el regulador es el mejor publicador de datos del plano** (EASA entrega
   eRules en XML con XSD oficial, la FAA entrega Part 117 en XML con API; **CASA no publica XML**),
   y **APAC —no NA— tiene el comprador más claro del mundo**, porque la fase 2 de las reglas FDTL
   de la DGCA detonó la crisis de IndiGo de diciembre de 2025 y el regulador **no cedió**.
   Y una trampa de vocabulario que hay que leer antes de buscar: **«crew» ya no significa
   tripulación en GitHub** — `crew scheduling agent LLM` devuelve 9 repos y los seis primeros son
   *crews* de agentes de IA.

10. **El código aparece donde la obligación se paga con un cálculo; donde se paga con capital no
   aparece de ningún lado.** (decimoquinta pasada, 2026-11-29) El plano de la **custodia del
   dinero anticipado** —quién tiene la plata del viajero entre la reserva y la salida— tiene
   **todas** las precondiciones que la pasada de retail identificó para que un plazo legal
   produzca software: fechas duras, membresía obligatoria, aritmética pura, filing anual. Y está
   **vacío de los dos lados**: 0 repos para `package travel insolvency`, `client money
   segregation` y `surety bond calculator`, y **no existe organización de GitHub** para la CAA
   británica, el DfT, el DRSF alemán ni el TICO de Ontario. La razón **refina** la ley de retail:
   un esquema de EPR se descarga con un **cálculo** y por eso se vuelve software; un esquema de
   insolvencia se descarga con un **balance** —un fondo, una fianza, una cuenta segregada— y un
   balance necesita un banco, no un repositorio.
   La capa horizontal, en cambio, está sanísima y con una forma de licencia nítida: **los motores
   de libro embebibles son permisivos 6/6** (encabezados por
   [`tigerbeetle/tigerbeetle`](https://github.com/tigerbeetle/tigerbeetle), Apache-2.0, 17.516★,
   cuyos *two-phase transfers* son literalmente «dinero retenido, aún no ganado»), **las
   aplicaciones contables terminadas son copyleft 3/3**, y la más estrellada del plano (Firefly III,
   25.368★) es la menos usable por ser **AGPL-3.0**. Regla: *embebé un motor permisivo, no forkees
   la aplicación.*
   Y el modo de falla propio del plano: **una decisión de latencia en una cola de pagos es una
   decisión de licencia** —Washington exige responsabilidad financiera si se retienen fondos del
   cliente **más de cinco días hábiles**, así que liquidar semanalmente cruza un umbral legal que
   liquidar a diario no cruza. Además, la Directiva (UE) 2026/1024 **saca los *linked travel
   arrangements* de la definición de paquete**, con lo que **la misma canasta puede dejar de estar
   protegida según cómo el software la ensambló**. APAC es la única región que **borró** su
   protección (Australia abolió el Travel Compensation Fund en 2014 y no lo reemplazó), y en LATAM
   el propio Ministerio brasileño advierte que estar en el Cadastur **«não deve ser encarada
   isoladamente como garantia de segurança»**: **un registro prueba existencia, no solvencia.**

11. **El cálculo es público, el manual se pide por mail, y el código abierto es cero — y eso ahora
   es una regla reutilizable.** (decimoséptima pasada, 2026-11-30) El plano de **quién le paga a
   quién cuando el viajero vuela con dos aerolíneas en un billete** mueve **89.000 millones de USD
   al año** (1,94 M de facturas interlineales en 2025, **+18 %**; sólo la ICH **66.010 M USD** entre
   **580+** participantes) y **no tiene un motor de prorrateo abierto en el mundo**: **diez de doce
   búsquedas verticales en cero**. El prorrateo **es** un cálculo puro, así que esto **refina** la
   ley de la pasada 15: *una obligación que se descarga con un cálculo sólo produce software abierto
   si la **especificación** se puede leer sin firmar nada.* Acá no se puede, por dos vías
   acumulativas: el **ePMP se solicita por mail** a `prorate@iata.org` y **rige tres meses** (no se
   vendoriza ni se fija en una versión), y la otra mitad de los insumos son **Special Prorate
   Agreements, contratos bilaterales confidenciales** — no están pagos, **no son citables**.
   Queda una curva de tres puntos que sirve para los doce verticales: **especificación gratis y
   legible por máquina → código en volumen; en tienda → poco; por mail y confidencial → cero.**
   Dos inversiones más: **el valor de liquidación se muda de *después del vuelo* a *el momento de
   buscar*** (ONE Order / Res. 750a), con lo que **el agente que arma el itinerario pasa a fijar un
   precio entre dos empresas que no son su principal** —primer plano de esta KB donde el riesgo
   agentic no es incumplir sino **fijar un precio ajeno**—; y **el neteo no es el libro contable**:
   el libro está resuelto y es permisivo (TigerBeetle 17.516★), mientras `multilateral netting`
   devuelve **34 repos y ninguno pasa de 2★**, con **cuatro de cinco creados en 2026**.
   **North America es la única región con infraestructura propia** (dos cámaras, ICH **y** ACH; ARC
   es sólo de EE. UU. y además **acredita**) y **la única donde las órdenes ya liquidan** (ARC Connex
   Orders, **27 de enero de 2026**). En **LATAM la noticia de 2026 es carga, no pasajeros** (CASS
   doméstico en México en abril de 2026, y **México es el segundo país del mundo en FlexiPay**;
   Brasil recién en 2027). Y la trampa más barata de evitar y más cara de no ver: el repositorio
   **más estrellado de todo el plano** (230★, encabeza **cuatro** búsquedas) es **el guion de
   *Bee Movie***.

## Estructura

```
travel-kb/
├── agents/        # Agentes AI open source verificados + trampas de licencia
├── repos/         # Fundacionales: ruteo, geocoding, GTFS, GDS, identidad, vuelo,
│                 #   pago, visibilidad, plano terrestre + brechas medidas
├── verticals/     # Plataformas reales customizables con AI (QloApps, Odoo, HAIP, Kamra)
├── intel/         # Mercado y tendencias, con oportunidades por región
└── compose/       # recetas + patrones concretos con repos nombrados (hasta `Patrón 300`
│                 #   y `Receta P142-3`), instrumentos y sobres de predicciones por pasada
```

## Uso

1. **Nuevo engagement**: `intel/market.md` (sección de la región del cliente) + `repos/foundations.md`
2. **Proponer solución AI**: `agents/top.md` + `compose/patterns.md`
3. **Antes de comprometer una licencia**: `agents/top.md` → "Verificar antes de usar", y
   **`Receta P123-2`** (resolver la rama por defecto con `ls-remote --symref` ANTES de leer el
   fichero, y buscar el título de familia en TODO el cuerpo, no en la primera línea)
4. **Antes de prometer un alcance**: `compose/patterns.md` → "Lo que NO conviene prometer"
5. **Antes de prometer un entregable white-label**: `verticals/solutions.md` → la columna
   «¿entregable white-label?», y **`Receta P140-2`**. Una licencia permisiva con **insignia
   obligatoria en la UI** no es entregable con la marca del cliente, y ninguna licencia permisiva
   impone una insignia: el recorte vive **fuera** del `LICENSE`.

---
*Red de KBs Globant AI Studios → [globant-kb](../globant-kb/)*
