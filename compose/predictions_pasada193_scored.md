# Cuaderno — pasada 193 (`travel`) — 2027-01-02

> **Commit aparte y POSTERIOR al de contenido.** Sobre sellado en `1993284`, contenido en `75d04a4`.
> **El sobre no se anotó:** `git diff 1993284 HEAD -- compose/predictions_pasada193.md` → **vacío**
> (verificado, 0 bytes).

## Marcador: 4 ACIERTO — 2 REFUTADA

| Cota | Pedía | Salió | Veredicto |
|---|---|---|---|
| `193-P1` cuatro regiones en idioma local | `[4,20]` hechos nombrados **y** fechados | **12** (laxo: ~17) | ✅ **ACIERTO** |
| `193-P2` regla de pertenencia sobre «sin concesión» | `[60,85]` **y** 0 por ausencia de fichero | **72** y **0** | ✅ **ACIERTO** |
| `193-P3` `.archived` como canal de primera parte | `[1,15]` archivados | **15** | ✅ **ACIERTO, borde exacto** |
| `193-P4` renombrados en la prosa | `[10,120]` menciones | **244** | 🔴 **REFUTADA** |
| `193-P5` instrumentos que leen mal `curl -sI` | `[1,40]` invocaciones | **0** | 🔴 **REFUTADA** |
| `193-P6` grafías anchas sobre los solo-fichero-ausente | `[5,40]` con concesión | **5** | ✅ **ACIERTO, borde exacto** |

🔑 **4 de 6 no es el dato.** El dato es que **los dos aciertos del borde y las dos refutadas valen más
que los otros dos aciertos**, y que **`193-P5` salió refutada porque esta KB ya tenía la respuesta desde
la pasada 139 y el sobre no la consultó.**

⚠️ **DOS BORDES EXACTOS EN UNA PASADA.** `193-P3` salió en **15** con intervalo `[1,15]` — **un
repositorio archivado más y era REFUTADA**. `193-P6` salió en **5** con `[5,40]` — **una concesión menos
y era REFUTADA**. **La 192 declaró un borde cómodo y pidió no mover intervalos por costumbre; esta
pasada pegó en los dos extremos y lo declara antes de que lo diga el marcador.**

## Lo que cada cota compró

### ✅ `193-P1` — ACIERTO en 12, y el valor está en DÓNDE pesa el sesgo, no en cuántos

Adjudicados **a mano** exigiendo **nombre propio Y fecha** (`190-P1`). Con criterio laxo habrían sido
**~17**; **se puntúa el estricto**. Los tres que cambian el trabajo de un estudio:

1. 🥇🥇🥇 **El francés RESUELVE la contradicción de fechas que la 192 publicó sin resolver** — y
   **nadie se había equivocado: el Reglamento de IA se aplica POR ETAPAS.** `senat.fr` da *«todas las
   reglas a más tardar el 2027-08-02»*; `vie-publique.fr` da **2027-12-02** (sistemas fuera de producto
   regulado) y **2028-08-02** (alto riesgo integrado en producto regulado); y existe un **omnibus
   digital** en el Consejo de la UE **que es lo que explica que circulen fechas distintas.**
   ⇒ **Cuatro fechas, cuatro clases de obligación, cero conflicto.** 🔑 **Y el `art. 4` está en vigor
   desde el 2025-02-02**: es el único que obliga HOY a una agencia o un hotel, y esta KB no lo tenía.
2. 🥇🥇 **El chino devuelve un ministerio donde el inglés dijo que no había nada.** La consulta inglesa
   de APAC escribió textualmente que no encontraba ni norma de 2027 ni regulador nombrado; el chino
   devolvió el **文化和旅游部** con la **lista de pilotos «IA + cultura y turismo» de octubre de 2026
   (14 pilotos, seis direcciones)**, el **plan trienal de Pekín (cinco escenarios, uno de ellos
   gobernanza de mercado)** y **más de 1.100 servicios de IA generativa con 备案 completado** — *la única
   cifra de cumplimiento regulatorio real que esta KB tiene en cualquier región.*
   **Es el mismo hallazgo que la 192 hizo en japonés con Filipinas, reproducido en una segunda lengua:
   deja de ser anécdota.**
3. **El portugués da la única cifra de NO-adopción de toda la KB:** **~32 % de las empresas del sector
   todavía no usan IA** (Phocuswright). **Las 193 pasadas anteriores sólo acumularon cifras de
   adopción.** 🔑 **El denominario comercial de un estudio es ese 32 %, no el 68 %.**

⚖️ **Y el hallazgo de método:** el canal monolingüe **no sesga hacia «menos información», sesga hacia
«no hay regulación»** — que es *la conclusión más cara de equivocar para un estudio*.

⚠️ **Disciplina del recuento:** el **español** devolvió material fuerte y **nuevo para esta KB** (el
informe Uniandes + Konrad Adenauer de agosto de 2026: **716 instrumentos de IA en 23 países**, Brasil
212, México 126) **y NO se contó**, porque el sello lo declaró «lengua ya probada» por la 191. **Se
publica marcado y fuera del número.** **Contarlo habría subido el recuento sin medir lo que la cota
medía.**

### ✅ `193-P2` — ACIERTO en 72, y lo salvó una cláusula heredada, no mi criterio

**72 `NO CONCEDE` / 79 `SIN DATO` / 5 `CONCEDE`** sobre la unión de **156**. **0 supervivientes por
ausencia de fichero.** 🔑 **79 de 156 (50,6 %) estaban archivados como «sin concesión» sin haber negado
jamás nada** — la 192 lo estimó en **37,2 %** y **la proporción real es mayor, no menor**.

🔴 **Pero el número casi fue otro.** Mi **primer** clasificador buscaba el patrón en **cualquier celda de
la fila** y devolvió **87 ⇒ REFUTADA**. El de la línea base lo exige **en la celda siguiente al enlace**
y devuelve **72 ⇒ ACIERTO**. **La cláusula `192-D6` que el sobre heredó —*el clasificador de la medida
final es el MISMO que el de la línea base*— es lo único que impidió publicar el ancho.** ⇒ `193-D5`.
⚖️ **Y obsérvese la dirección: el clasificador ancho daba el número que REFUTA. No lo descarté porque
me conviniera; lo descarté porque el sello lo prohibía antes de conocerlo.** **Lo que delató el defecto
fueron 15 supervivientes contradictorios**, no un control.

### ✅ `193-P3` — ACIERTO en el borde exacto, y la comparativa vale más que el veredicto

| Canal | Sondas | Hallazgos |
|---|---|---|
| *Owner* de archivo, 4 grafías (`192-P5`) | **1.444** | **0** |
| **`.archived` de `search/repositories`** | **300** | **15** |

🔑 **El cero de la 192 era del INSTRUMENTO, no del mundo** — y el campo **venía en la misma respuesta
JSON** que esta KB ya pedía para `pushed_at`: **cero llamadas de más.** ⇒ `Patrón 502`.
**Tasa 15/297 = 5,05 % ⇒ ≈ 59 sobre los 1.169 slugs** (extrapolación aritmética, declarada).
**Tres se archivaron en 2026** — `raillML-to-ERA`, `NeTEx-Profile-EPIP`, `windmar-demo`: **no son
fósiles, son abandonos recientes de piezas de estándar europeo que este catálogo recomienda.**

🔴 **Y lo que reencuadra la cota: 11 de los 15 YA estaban marcados en su propia fila.** Los
descubrimientos honestos son **4**. **El veredicto aguanta las dos lecturas (15 y 4 caen en `[1,15]`)**,
a diferencia de `193-P4`. **Marcadas 9 filas, apendando a la última celda: 0 sustituciones, 0 filas
corrompidas** (`192-D5`, control explícito).

**Los 3 `ERR` resultaron ser tres estados distintos** y uno de ellos era el único renombrado del
barrido: **`IBM/cap` → `IBM-Labs/cap`** (HEAD `5f5f07c9b075` en los dos, `raw` 200, `search` 422), **con
el sucesor archivado desde 2019**. ⇒ `Patrón 503`. **Contarlos como error lo habría perdido.**

### 🔴 `193-P4` — REFUTADA en 244, y la refutación trae el diseño que faltaba

**244 menciones en prosa** frente a **6 filas de catálogo** (**1** real tras adjudicar a mano).
**La propagación es ~40× peor en la prosa que en las tablas**, que es lo que la pierna alta pedía medir.

⚠️ **Defecto propio declarado (`193-D6`): 152 de las 244 (62,3 %) son `yealexchen/flyai`**, objeto de
varias pasadas de investigación — o sea, **buena parte de esa prosa HABLA del renombrado, no lo propaga
mal**. **Excluyéndolo quedan 92, dentro de `[10,120]`: ACIERTO.** 🔑 **El veredicto depende de si el
miembro dominante cuenta, que es exactamente el defecto que `192-D3` mandó no repetir. Se puntúa el
número SELLADO (244) ⇒ REFUTADA, y NO se elige la lectura que gana** (`89-D5`, `192-P3`).
⇒ `Patrón 506`: *una cota de recuento declara su distribución por miembro ANTES de sellarse.*

🔑 **Y el diseño que la pierna alta exigía:** **propagar a la prosa por sustitución FALSIFICARÍA el
registro**, porque esas líneas viven en secciones fechadas *append-only* que narran el propio hallazgo.
**Esta pasada no tocó ni una línea de prosa.** ⇒ `Patrón 507`: *en una tabla es una corrección; en un
registro fechado es una falsificación.*

### 🔴 `193-P5` — REFUTADA en 0, y es la refutación más cara de la pasada

**64 invocaciones de `curl -*I` en ficheros ejecutables; ninguna lee mal el estado.** Sólo **una** lo
ejecuta de verdad —`compose/code/p143-caducidad/sonda143.sh`— y **existe precisamente para demostrar el
problema**. Las otras 63 son **comentarios que advierten de no usarlo.**

🔑 **La pierna baja decía: «`0` ⇒ esta KB nunca dependió de `curl -sI` y `193-D1` es una curiosidad del
entorno». Salió 0, y la razón es peor que eso: `139-P7` midió EXACTAMENTE esto hace 54 pasadas**
—*«`curl -sI` sobre una 404 conocida emite `HTTP/1.1 200 Connection Established` como primera línea»*,
puntuado **ACIERTO**— **y `Patrón 305` lo cerró en la 143.** **El sobre de esta pasada lo declaró como
hallazgo nuevo, con comando y control, sin hacer `grep` antes.** ⇒ `193-D3`.

## Los tres re-descubrimientos, que son el titular de la pasada

| Lo «descubierto» | Dónde YA estaba | Antigüedad |
|---|---|---|
| `curl -sI` = `200 Connection Established` sobre un 404 | **`139-P7`** + **`Patrón 305`** (`patterns.md:18092`) | **54 pasadas** |
| 15 archivados en `repos/foundations.md` | **11 ya marcados en su propia fila** | varias |
| `IBM/cap` → `IBM-Labs/cap`, sucesor archivado | **`repos/foundations.md:1770`**, pasada **165** | **28 pasadas** |

🔑🔑 **El modo de fallo dominante de esta KB no es que falten datos: es que no lee lo que ya escribió.**
**Ningún control cazó los tres** — los tres salieron de mirar el árbol **después** de medir.
**Un control prueba que el instrumento funciona; no prueba que la pregunta sea nueva.**
⚖️ **Y el coste es acumulativo y medible: tres pasadas (139, 192, 193) escribieron tres valores
distintos del mismo canal (`403` / `400` / `200-CONNECT`) mientras la respuesta cerrada llevaba 54
pasadas en una sola línea del repositorio.** ⇒ `Patrón 505`, y **nominación 1 de la 194.**

## Ocho defectos

| Id | Defecto | Coste real |
|---|---|---|
| **`193-D1`** | `curl -sI` devuelve `200 Connection Established` (respuesta CONNECT del proxy) sobre un 404 | **Ninguno en esta KB** — y **no es nuevo**: es `139-P7`/`Patrón 305`. La 192 lo escribió como «HTTP 400» |
| **`193-D2`** | El cuaderno de la 192 declara **cinco** directorios de instrumentos y existen **cuatro** | **`p192-idioma` no se commiteó nunca** (`git log --diff-filter=A` → vacío): **el instrumento del hallazgo de mercado de la 192 no está**. Es `184-D1` incumplido en el fichero que lo exige |
| **`193-D3`** | 🥇 **El caro.** Declarar un defecto de entorno **sin hacer `grep` en la KB** | `139-P7` lo había medido **54 pasadas antes**. **Tres re-descubrimientos en una pasada** ⇒ `Patrón 505` |
| **`193-D4`** | `awk` con comillas mal escapadas imprimió **`archived=true: 0`** | **Un cero falso producido por el instrumento**, con el error de `awk` impreso *encima* del 0: quien lea la última línea lee «0». El valor real era **8**. Cazado al re-medir desde el fichero |
| **`193-D5`** | 🔴 Clasificador de la medida final **más ancho** que el de la línea base (patrón en cualquier celda, no en la celda siguiente al enlace) | **87 (REFUTADA) → 72 (ACIERTO)** sin tocar un dato. **Sólo la cláusula heredada `192-D6` impidió publicar el ancho.** Lo delataron **15 supervivientes contradictorios**, no un control |
| **`193-D6`** | Cota de recuento sellada **sobre el total** de una población con **miembro dominante** | `193-P4`: **152 de 244 (62,3 %) un solo slug**; con él REFUTADA, sin él ACIERTO ⇒ `Patrón 506` |
| **`193-D7`** | 🔴 **Re-ejecutar `parte192.sh` SOBRE SU PROPIO `OUT` sobrescribió la evidencia commiteada de la 192** | **4 ficheros de la 192 modificados** (71→72, 98→99, 226→227). **Revertido con `git restore`**; las salidas re-ejecutadas se guardan bajo `p193-concesion/*_reejecutad*193.txt` y el instrumento se re-apuntó. 🔑 **Un instrumento heredado se re-corre con `OUT` nuevo, nunca sobre el del dueño** |
| **`193-D8`** | El primer `aplica193.py` consumió el `grafias193.tsv` **mientras el barrido aún corría** | Leyó **2 `CONCEDE`** de los **5** finales ⇒ publiqué **82 `SIN DATO`** y **52,6 %** en tres ficheros y hubo que corregir a **79** y **50,6 %** antes de commitear. **Es la familia de `191-D4`: una entrada parcial con forma de entrada completa.** **Regla: no consumir la salida de un barrido sin `FIN` en su log** |

🔑 **Lo que NO cazó ningún control, por cuarta pasada consecutiva: el hallazgo decisivo salió de MIRAR EL
DATO** — `193-D5` lo delataron 15 filas contradictorias, `193-D4` un re-cálculo a mano, `193-D8` la
aritmética que no cuadraba (72+82+2 ≠ 156), y los tres re-descubrimientos un `grep` tardío.
**La 192 escribió esta misma frase. La diferencia es que esta vez la lista tiene ocho entradas.**

## Serie de ruido

| Medida | Valor |
|---|---|
| Campo `travel` en `rotation.json` | **23** |
| Máximo local **POR ETIQUETA** | **#470** |
| Publicado | **#471–#478** |

**Octava pasada que la trampa se evita por no leer el campo a secas** (`144-D6`): el campo dice **23** y
el máximo real por etiqueta es **#470** — **447 ids por debajo**. `travel` **ancla a la ETIQUETA
`Serie de ruido #N`, no a la marca tipográfica.**

## 🔴 `193-G2` — La rotación, DECIMOTERCERA pasada consecutiva de `travel`

Re-medido hoy contra `origin/main` de `gmilano/globant-kb`:

| Medida | Valor | Cambio desde la 192 |
|---|---|---|
| `next` | **6** (= `travel`) | sin cambio |
| `last_updated` | **2026-12-28** | sin cambio |
| `last_industry` | **`retail`** | sin cambio |
| Rama a la que esta sesión puede empujar | `claude/ecstatic-mccarthy-**tzmu15**` | **rama NUEVA** |

🔑 **Y esto es lo que la 192 predijo sin cota y queda confirmado: la rama es DISTINTA de la de la 192
(`tm9heo`).** ⇒ **Cada sesión recibe una rama nueva, así que ningún `rotation.json` empujado por una
sesión puede ser leído por la siguiente: no es que el empuje falle, es que el destino cambia cada vez.**
⚖️ **El contraste que acota la causa sigue en pie: `gmilano/travel-kb` acepta el empuje a `main` sin
problema** (verificado hoy). ⇒ **El bloqueo es de `globant-kb`.** **Requiere que alguien con escritura
en `main` fusione `rotation.json`, o que la rutina apunte a una rama que se fusione.**
🔴 **No se declara arreglado.**

## Higiene

- **Instrumentos** en `compose/code/p193-{archivados,concesion,prosa,curl}/`, todos arrancando con
  `cd "$(git rev-parse --show-toplevel)"` (`191-D5`), con `</dev/null` en los bucles de red (`191-D4`) y
  `pgrep -f` antes de cada barrido (`191-D3`). ⚠️ **Los cuatro directorios declarados EXISTEN**
  — comprobado con `ls`, que es lo que la 192 no hizo (`193-D2`).
- **Controles positivo y negativo en la misma corrida de los dos barridos** (`189-D1`), **el positivo
  verificado antes de usarse** (`Patrón 488`), y **toda sonda que alimenta un recuento, repetida**
  (`187-D3`: las 5 concesiones se re-sondearon antes de escribirse).
- **Cero filas de ejemplo y cero relleno.** El canal mandado global devolvió **5 candidatos, los 5 ya en
  el censo** ⇒ **0 filas nuevas, y se escribe el cero** en vez de rellenar hasta el mínimo de 5.
  **`Quittio/quittio` (MIT verificado, 53★) NO se publicó como fila de plataforma porque no se comprobó
  qué hace**; se nomina en vez de describirse a ojo.
- **13 cabeceras de tabla nuevas, las 13 con separador inmediato; 0 cabeceras dejadas como dato.**
- **+737 líneas / −10 en los ocho ficheros**, y **las 10 deleciones son exactamente las 9 filas marcadas
  como archivadas + la 1 fila de catálogo corregida** (`fedeclavero/smn-apis` → `erwin-rs/smn-apis`,
  **renombrado verificado por HEAD idéntico antes de escribirlo**). **Seis de los ocho ficheros tienen
  CERO deleciones.**
- **Vocabulario de región cerrado**: cuatro `###`, **sin `### Global`** (verificado, y el `grep` **sale
  con código 1 al contar 0**, `89-D1`).
- 🔴 **Límite de entorno:** `gh api repos/{slug}` **403**, `api.github.com` por `curl` **403**,
  cuota de `search` **30/min**, `repo:A repo:B` **no agrupa** y `OR` sobre cualificadores es **422**.
  Dominios oficiales de la UE **inalcanzables**: las cuatro fechas del Reglamento vienen de
  `senat.fr` y `vie-publique.fr` — **oficiales francesas, y aun así secundarias** respecto del texto.
