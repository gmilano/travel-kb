
## Patrón 277 — El boilerplate de una licencia estándar no es una señal, y un barrido escrito contra la prosa cuenta el articulado

**Qué pasó.** `137-P2` barrió 405 cuerpos buscando marcas de **alcance partido** y devolvió **100
repositorios de 221**. De esas coincidencias, **86 eran el articulado de licencias estándar**:

- **49** disparos de `portions of (this|the) software` ⇒ **48 son la misma cadena**, el aviso de
  permiso de la **MIT**: *«in all copies or substantial **portions of the Software**»*.
- **52** disparos de `excluding` ⇒ prosa jurídica ordinaria: **LGPL** *«construed as excluding or
  limiting any implied license»*, **OSL-3.0** *«excluding its conflict-of-law provisions»*,
  **Apache-2.0** *«excluding those notices that do not pertain»*.

**La receta.**

1. **Antes de barrer, mete el articulado íntegro de MIT, Apache-2.0, LGPL y OSL-3.0 como
   CONTROLES NEGATIVOS.** Si una marca dispara sobre un texto que concede sin partir nada, la marca
   mide articulado. Un control que sólo usa frases inventadas **no toca el boilerplate**, y el
   boilerplate es el 86 % del ruido.
2. **Una conjunción no evidencia nada.** `excluding`, `except`, `not licensed` son conectores: viven
   en cualquier texto legal. **Exige ADYACENCIA A UNA RUTA** (`[\w-]+/[\w*./-]*` o `\.[a-z]{2,4}`)
   antes de contar un disparo como alcance.
3. **Y descuenta también el ENLACE MARKDOWN**: `](https://github.com/owner/repo/blob/...)` contiene
   barras y hace pasar por «ruta» un `CODE_OF_CONDUCT`. 3 de los 14 finales eran eso.

**Cómo se cablea** (lo que quedó en `compose/pasada137_alcance2.py`):

```python
MIT_AVISO = re.compile(r'copies\s+or\s+substantial\s+portions\s+of\s+the\s+software', re.I)
for m in re.finditer(r'portions? of (this|the|its) (software|work|text|code)', txt, re.I):
    if MIT_AVISO.search(txt[max(0, m.start()-40):m.end()]):
        continue          # es el aviso de permiso de la MIT, no alcance
```

🔑 **Familia:** `Patrón 271` (una tabla de verbos escrita contra el texto íntegro no ve las formas
cortas) y `89-D3` de `retail` (el *«All rights reserved»* del BSD leído como propietario). **Las
tres son el mismo error: confundir el texto ESTÁNDAR de una licencia con una declaración sobre ese
repositorio en particular.**

## Patrón 278 — Dos hechos ortogonales en una cadena de prioridad: la clase que no puede disparar esconde justo lo que existía para nombrar

**Qué pasó.** Los 38 cuerpos con familia por mención se clasificaron en una cadena
`CONCESION_PROPIA → TERCEROS → DECLARACION_DE_README`. **`TERCEROS` salió 0.** No porque no
hubiera: porque **`CONCESION_PROPIA` iba primero** y todo cuerpo de terceros pertenece a un repo
que además tiene un `LICENSE`. **Al cruzar en dos columnas aparecieron 4**, entre ellos
`liketrek/TREK`, cuyo `NOTICE.md` declara **ODbL — que es la licencia de los DATOS de OSM, no del
código**.

**La receta.** Cuando dos preguntas son de SUJETOS DISTINTOS, no las resuelvas en una cadena:

| pregunta | sujeto | respuesta |
|----------|--------|-----------|
| ¿qué **es** este fichero? | **el cuerpo** | `README` · `NOTICE` · `THIRD_PARTY` · `CONCESION` |
| ¿tiene concesión propia? | **el repositorio** | sí / no |

La celda publicable sale del **cruce** (2×4), no de la prioridad. Y añade siempre un **control de
ALCANZABILIDAD**: *si una clase cuenta 0 sobre el corpus entero, o no existe o está tapada.*
En este corpus las cinco son alcanzables (`CONCESION` 178, `README` 202, `NOTICE` 10,
`TERCEROS` 2, `OTRO` 13), así que un 0 en la clasificación **era** un tapón.

🔑 **Familia:** `89-D1` de `retail` (la primera rama del orden de prioridad no dispara nunca) y
`89-P1` (una taxonomía con clase residual garantiza concentración, y el falsador no llega a
dispararse). **Tercera vez en la flota.**

## Patrón 279 — Un README que nombra una licencia es una DECLARACIÓN SOBRE una concesión, no una concesión

**La distinción, en una línea:** el `LICENSE` **concede**; el `README` **cuenta** que alguien
concedió. **Casi siempre coinciden** — y por eso el error es barato de cometer y caro de auditar.

**Qué hacer con cada caso** (medido sobre los 38 de `travel`):

| situación | n | celda publicable |
|-----------|---|------------------|
| README menciona familia **y el repo tiene `LICENSE` en el corpus** | 17 | la familia es buena, **pero cita el `LICENSE`, no el README** |
| README menciona familia **y NO hay `LICENSE` leído** | **11** | 🔴 **`DECLARACIÓN DE README`** — no es una licencia verificada |
| el cuerpo es `NOTICE` o `THIRD_PARTY` | 4 | 🔴 **licencia DE TERCEROS**: es de las dependencias |
| el `LICENSE` existe pero sólo MENCIONA la familia en su interior | 6 | concesión propia, familia por mención **dentro** de ella |

🔴 **El caso que lo hace accionable y no retórico:** `komoot/photon` lleva **18 menciones** en esta
KB y una **fila fundacional** como `Apache-2.0`, y **su único cuerpo guardado es el `README.md`**.
La fila probablemente es correcta. **La evidencia declarada no lo es**, y arreglarla son **11
peticiones** — una por cada celda de la tabla de arriba.

## Patrón 280 — Un bar refutado por un instrumento sucio no refuta la hipótesis, y arreglar el instrumento después no lo convierte en acierto

**El caso.** `137-P2` selló *«14 repositorios con alcance partido; ACIERTO si cae en [8, 25]»*.
Midió **100** ⇒ **REFUTADA**. Al descontar el boilerplate, el instrumento limpio devuelve
**exactamente 14**.

**La tentación, y por qué se rechaza:** escribir *«la predicción era correcta, el instrumento
estaba sucio, cuenta como ACIERTO»*. **No.** El instrumento limpio se construyó **después de leer
el 100**. Una medición que se afina hasta coincidir con la predicción **no es independiente de la
predicción**, y puntuarla sería `89-D5` de `retail` (un veredicto emitido por un instrumento que no
es el de la cota).

**La forma correcta de publicarlo, que es la que esta pasada usa:**

1. **El veredicto sellado se respeta: REFUTADA.**
2. **La coincidencia en 14 se publica como SUGERENTE**, nombrando que el instrumento limpio es
   posterior.
3. **Lo reutilizable es el DEFECTO** (`Patrón 277`), no el número.
4. ⇒ `obligación 145`: **cuando un arreglo del instrumento mueve el resultado hacia la predicción,
   el número nuevo se publica SIN puntuar y la cota conserva su veredicto original.**

🔑 **Y la lectura que sí es sólida:** la hipótesis *«el alcance partido es una minoría de dos
dígitos bajos en este corpus»* **sigue en pie y ahora tiene 11 repositorios nombrados con su
evidencia literal**. Lo que cayó fue el instrumento, no la idea — y decirlo así es lo que permite
que la próxima pasada no vuelva a barrer 405 cuerpos.

## Patrón 281 — La rama por defecto no es `main` ni `master` en 1 de cada 9 repositorios, y el alias de `raw` nunca lo dice

**Medido sobre los 216 slugs resueltos de `travel`:** `main` 133 · `master` 58 · **`develop` 11** ·
`19.0` 2 · `dev-2.x` 2 · `dev` 2 · `design-consid-multiversion` 2 · `python-port` 1 · `v2.4` 1 ·
`developMain` 1 · `next` 1 · `20.0` 1 · `beta` 1. ⇒ **25 de 216 (11,6 %) no son ninguno de los dos.**

**Por qué no se nota.** `raw.githubusercontent.com` sirve **200** para `main` y para `master`
aunque la rama **no exista** (medido en la 135, re-medido en la 136 sobre un repo cuyas ramas son
`v2.4` y `v2.5-wip`: los dos nombres dieron 200 y los cuerpos salieron **byte-idénticos**). ⇒ **un
200 no prueba que la rama exista**, y el canal de descarga **no puede** avisar del desfase.

**La receta.**

```bash
git ls-remote --symref https://github.com/OWNER/REPO HEAD   # funciona desde este entorno
# ref: refs/heads/develop	HEAD   <- ESTA es la rama por defecto
```

1. **Pregunta la rama ANTES de archivar el cuerpo**, y nómbrala en el nombre del fichero.
2. **Clasifica el desfase en dos clases, porque no tienen la misma consecuencia:**
   **duplicado fantasma** (existe el hermano bajo la rama real ⇒ **borrar**, 34 casos) y
   **única copia mal nombrada** (no existe ⇒ **renombrar**, 31 casos). **Ninguna de las dos pierde
   contenido**; confundirlas sí.
3. 🔴 **Y no partas `owner_repo` por el `_`:** ni el owner ni el repo tienen prohibido llevarlo
   (`Matdata-eu_slides-telematics-xsd-source-issues`). **Recupera el slug de las URL ya publicadas**
   y declara lo que no se recupere (5 de 221 aquí), en vez de inventarlo.
4. 🔴 **Y normaliza a minúsculas al deduplicar:** los owners de GitHub **no distinguen mayúsculas**,
   y `OpenTripPlanner/OpenTripPlanner` contra `opentripplanner/OpenTripPlanner` metía el mismo
   repositorio dos veces en el corpus.

**Lo que cuesta si no se hace:** la licencia de `medusajs/medusa`, de los tres `openimis`, de
`ushahidi/platform` y de `wiedehopf/readsb` **se leyó de una rama que no es la que el proyecto
declara** — y son piezas que esta KB propone para entregar.
