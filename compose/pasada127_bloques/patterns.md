
---

## Pasada 127 (2026-12-30) — tres patrones y tres recetas; el primero sale de arreglar el arreglo de la pasada anterior

## Patrón 246 — «hereby» no es el verbo: una regla que repara una ceguera de TÍTULO puede instalar una ceguera de PALABRA

**Enunciado.** Cuando un clasificador falla por mirar el título o el tamaño (`Patrón 243`), la
reparación correcta es mirar el **verbo de otorgamiento**. Pero un verbo se implementa como una
lista de literales, y **una lista de literales es una lista de las familias que su autor tenía en
la cabeza.** La primera familia no anticipada se declara «sin concesión».

**Medido, pasada 127, sobre las 29 filas `CONCESION` de `pasada125_cardinalidad.tsv`:**

| | Barrido crudo | Tras leer las 4 |
|---|---|---|
| Filas que «dejan de conceder» | **4 de 29** | ✅ **3 de 29** |
| Falso positivo | — | `Qloapps/QloApps` **OSL-3.0 íntegra, 10.365 B** |

El patrón exigía `Licensor hereby grants You`. **La OSL-3.0 y la AFL-3.0 escriben
`Licensor grants You`.** *«Hereby»* es un intensificador forense, no parte del otorgamiento: la
MIT y la Apache lo usan, la OSL y la GPL no.

🔑 **Y la DIRECCIÓN del error es la contraria a la de la pasada anterior.** La 126 estuvo a una
minúscula de publicar `Apache-2.0` sobre un repositorio `LGPL-3.0` (**permisivo**). La 127 negó
una `OSL-3.0` real (**restrictivo**). **Dos pasadas, dos errores de signo opuesto, los dos
nacidos de arreglar el anterior, los dos con el instrumento corriendo sin un solo error.**

⇒ **Regla.** Una lista de verbos de otorgamiento **se valida contra una familia de CADA ESTILO
SINTÁCTICO antes de usarse**: permiso impersonal (MIT/ISC), concesión del licenciante
(OSL/AFL/CC/MPL), articulado numerado (GPL/AGPL/LGPL), dedicación (Unlicense). 🔴 **Y el control
negativo no basta: hay que correr un control POSITIVO POR ESTILO, porque un estilo ausente de la
lista falla exactamente igual que un fichero que no concede.**

## Patrón 247 — una nominación puede descansar sobre una propiedad que el instrumento de producción NO TIENE

**Enunciado.** Una nominación escrita al cierre de una pasada hereda el contexto de **el
instrumento que estaba abierto en ese momento**, que suele ser un control de usar y tirar. Al leerla
una pasada después, nada distingue *«el lector es sensible a caja»* de *«el script con el que
probé la hipótesis es sensible a caja»*. **Obedecer la orden sin verificar la premisa produce un
arreglo de algo que ya estaba bien, y un 0 que se publica como éxito.**

**Medido, pasada 127.** La nominación 2, puntuada **🥇🥇🥇**, ordenaba *«hacer `familia()`
insensible a caja y medir el daño que eso destapa»*.

| Prueba | Resultado |
|---|---|
| `familia(t)` vs `familia(t.lower())` vs `familia(t.upper())`, 9 cuerpos reales | **0 de 9 cambian** |
| `por_titulo` de `lector_concesion_v2.py` usa `re.I` | **sí**, desde la pasada 122 |
| `por_cuerpo` de `lector_concesion_v2.py` usa `re.I` | **sí** |
| Dónde vivía de verdad la caja | **`compose/pasada126_caja.sh`**, que compara con `case` de bash |

**Y el barrido que la premisa sí justificaba, con su propio defecto dentro:** *«¿cuántos
instrumentos comparan familias con un matcher SENSIBLE a caja?»* dio **13**… y **leerlos dio 3**.

| Clase | N | Qué era |
|---|---|---|
| **comparación real** | **3** | `pasada95_lector_concesion.py:80` (`re.search` sin `re.I`) · `pasada122_denominador.py:28` (`in` sobre un `set` literal) · `pasada126_cuerpos.sh:19` (`case` de bash) |
| fixtura | 3 | `pasada112/113_concesiones.py` (`FIX = [...]`), `pasada96_comparador.py` (`assert`) — el literal es la ENTRADA del test |
| **prosa** | **7** | el literal va dentro del bloque markdown que el script ESCRIBE (`pasada97/98_insercion_regional.py`, `pasada104/116_insercion_trending.py`, `pasada102_escritor_celdas.py`, `pasada107_escritor2.py`, `pasada111_insercion_eof.py`) |

🔴 **`127-D3`: citar el nombre de una familia no es compararse con ella, y mi detector contó las
dos cosas igual.** **10 de 13 descartados.** 🔑 **Y el filo de los 3 reales: `pasada126_cuerpos.sh`
lleva parcheadas a mano las variantes de caja de `GNU Affero`, `Lesser General`, `GNU General` y
`MIT licence` — y NO la de Apache, que es justo la que la pasada 126 encontró en minúscula.**

⇒ **Regla.** Antes de obedecer una nominación, **reprodúzcase su premisa contra el instrumento de
producción**, con una prueba de comportamiento y no con una lectura del código. **Si la premisa no
se reproduce, eso ES el hallazgo**, y vale más que el arreglo que pedía.

## Patrón 248 — un canal saturado está saturado para una FORMA DE PREGUNTA, no para el mundo

**Enunciado.** Cuando una consulta repetida devuelve cero varias pasadas seguidas, la conclusión
disponible es *«este canal está agotado»*. **Es demasiado fuerte.** Lo medido es que **esa forma de
consulta** está agotada. Un canal se declara agotado **sólo tras cambiarle la forma a la pregunta**.

**Medido, pasada 127**, contra la pasada 126, que midió **0 repos nuevos por los dos canales** y
**cuatro huecos regulatorios regionales declarados tres pasadas seguidas**:

| Pregunta | Forma de la 126 | Forma de la 127 | Resultado |
|---|---|---|---|
| repos nuevos | consulta genérica de industria | **nombre de framework** + `gh api search/repositories` con calificador `repo:` | **0 → 4 verificados leyendo el fichero** |
| hueco regulatorio regional | `AI {industria} {región} {año} adoption regulation players` | **país por país, con el nombre de la norma** | **0 → 3 de 4 huecos cerrados** |

🔑 **`Fieldy76/Agentic-Travel-Planner` NO aparece en una búsqueda por palabras clave y SÍ aparece
con `repo:owner/name`.** El canal lo tenía; la forma de la pregunta no lo alcanzaba.
🔴 **Las consultas regionales GENÉRICAS siguen en 0 por decimotercera vez** — eso no cambia, y por
eso dejó de medir hace once pasadas.

⇒ **Regla.** «Saturado» se escribe siempre con la forma de la pregunta al lado. **Y una saturación
de 12 pasadas es una orden de CAMBIAR LA PREGUNTA, no una licencia para repetirla una
decimotercera vez.**

### 🧪 Receta P127-1 — los DOS inventarios de compliance: licencia del CÓDIGO y atribución de los DATOS

**Problema.** Un estudio entrega un inventario de licencias y el cliente cree que con eso cumple.
En travel es falso: **el plano terrestre trae obligaciones sobre DATOS que ninguna celda de
licencia de código recoge.** Medido: `liketrek/TREK` es **AGPL-3.0 y además** debe atribuir
**geoBoundaries**; `jpatokal/openflights` es **AGPL-3.0 el código y ODbL los datos** (25.313 B en
`data/LICENSE`).

**Cómo se arma.**

1. **Inventario A — código.** `compose/lector_concesion_v3.py` sobre cada slug: familia por
   título/cuerpo y **CONCEDE por verbo**. Controles dentro del instrumento (MIT íntegro concede ·
   `NOTICE` de Apache no concede). **Un `NOTICE`, un `COPYRIGHT` o un `THIRD_PARTY_LICENSES`
   NO entran en el inventario A.**
2. **Inventario B — datos.** `compose/pasada127_atribucion_datos.py` sobre
   `NOTICE*`, `ATTRIBUTION*`, `CREDITS*`, `DATA_LICENSE*`, `data/LICENSE`,
   `THIRD_PARTY_LICENSES`, `COPYRIGHT`. 🔴 **Búsquese el ARTICULADO, no la palabra**: la ODbL dice
   *«Keep intact any copyright or Database Right notices»*, **nunca «attribution»** (`127-D7`).
3. **El hueco que el barrido no ve, y que hay que declarar al cliente.** `valhalla`, `photon`,
   `osrm-backend`, `motis`, `navitia` **no empaquetan datos**: la obligación ODbL llega con **el
   extracto de OpenStreetMap que descargue el proyecto**, no con el repo. ⇒ **el inventario B se
   arma sobre los DATASETS del pipeline, no sólo sobre los repos.**
4. **Entregable.** Dos tablas separadas. **Mezclarlas vuelve a producir una celda única**, que es
   el estado del que esta receta sale.

**Piezas, con licencia leída:** `liketrek/TREK` (AGPL-3.0 + ODbL/CC) · `jpatokal/openflights`
(AGPL-3.0 + ODbL) · `komoot/photon` · `valhalla/valhalla` · `Project-OSRM/osrm-backend` ·
`motis-project/motis`.

### 🧪 Receta P127-2 — montar booking agéntico contra el calendario regulatorio REAL de 2026-2028

**Problema.** Las recetas de agente de esta KB citaban *«el AI Act entra en plena aplicación»* como
si fuera una fecha. **No lo es: el Digital Omnibus la partió en tres.** Y un agente de viaje
atraviesa **cuatro regímenes con calendarios distintos**.

**El calendario, con la fecha que obliga HOY en cada plano** (ver `intel/market.md` por región):

| Régimen | Qué obliga | Desde |
|---|---|---|
| **UE — Art. 50 transparencia** | **decir que es una IA** al viajero | **2 ago 2026 — YA APLICA** |
| UE — Anexo III alto riesgo | expediente, supervisión humana | **2 dic 2027** (aplazado) |
| UE — Anexo I productos | — | 2 ago 2028 |
| **China — etiquetado CAC** | **etiqueta visible + metadatos** (proveedor, id de contenido) en todo contenido generado | **1 sep 2025 — YA APLICA** |
| **Colorado (SB 26-189)** | régimen ADMT, responsabilidad por rol | **1 ene 2027** |

**Cómo se monta.**

1. **Capa de agente:** `embabel/tripper` (**Apache-2.0**, leída, 11.357 B) si el stack es JVM;
   `Fieldy76/Agentic-Travel-Planner` (**MIT**, leída) si es Python.
2. **Capa de declaración (UE Art. 50):** la divulgación **no es un disclaimer en el pie**: va en
   el primer turno del agente y en cada canal asíncrono. **Es la única obligación de esta tabla
   que ya venció.**
3. **Capa de etiquetado (China):** si se sirve a usuarios en China, **etiqueta visible + metadatos
   embebidos**, no sólo un aviso. Afecta a itinerarios y descripciones generadas.
4. **Capa de ruteo e inventario:** `valhalla` / `photon` / `motis` (ver `Receta P127-1` para el
   inventario B de datos).
5. **Lo que NO hay que hacer:** tratar el agente como alto riesgo del Anexo III «por si acaso».
   **Un planificador de viaje no está en el Anexo III**, y el aplazamiento a dic 2027 no le aplica
   porque la obligación nunca le aplicó. **Lo que le aplica es Art. 50, y aplica desde agosto.**

### 🧪 Receta P127-3 — verificar un repositorio cuando `github.com` devuelve 403

**Problema.** En este entorno `curl` contra `github.com` es **403 en HEAD y en GET** — decimoséptima
pasada que se mide. Un 403 **no es un 404** y publicar «repo muerto» por un 403 es un dato falso.

**Los tres canales que sí funcionan, y qué contesta cada uno:**

| Pregunta | Canal | Nota |
|---|---|---|
| ¿Existe y vive? | `git ls-remote --heads https://github.com/{slug}.git` | **también enumera las ramas**, que es lo que necesita `Patrón 234` |
| Estrellas, `pushed_at`, licencia declarada | `gh api -X GET search/repositories -f q='repo:{slug}'` | 🔴 **el calificador `repo:` encuentra lo que las palabras clave no rankean** (`Patrón 248`) |
| El cuerpo del fichero | `raw.githubusercontent.com/{slug}/{rama}/{ruta}` | el **único** canal que permite LEER la concesión |

🔴 **El campo `license` de la API es una afirmación de un tercero.** Esta pasada coincidió en 4 de
4 sobre los candidatos nuevos — **y las pasadas 125 y 126 midieron `NOASSERTION` sobre una LGPL y
`GPL-3.0` donde se concedía `LGPL-3.0`.** **Coincidir no lo convierte en instrumento: se lee el
fichero.**
