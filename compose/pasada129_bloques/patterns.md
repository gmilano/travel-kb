
## Pasada 129 (2026-12-30) — cuatro patrones, y tres salen de defectos de mi propio instrumental

`Patrón` es secuencia **GLOBAL** en esta KB: la 128 cerró en **251**, ésta abre en **252**.

### `Patrón 252` — REUSE es un CANAL DE DECLARACIÓN, y la ausencia de `LICENSE` no es ausencia de concesión

**Medido (`129-P3`):** `public-transport/transitous` da **404 en las 11 grafías clásicas** y
**200 en `REUSE.toml`, `LICENSES/CC0-1.0.txt` y `LICENSES/AGPL-3.0-only.txt`**. La concesión no es
una, son **dos, y están partidas POR RUTA**: `feeds/**.json` → CC0-1.0, código → AGPL-3.0.

🔴 **Y el campo `license` de la API devuelve `null` exactamente aquí.** No se equivoca de licencia:
**no ve el canal.** Es el caso más limpio medido por esta flota de por qué ese campo no es
instrumento.

**Canales de declaración que esta flota lleva encontrados, por orden de aparición:**
1. fichero de concesión en la raíz · 2. **insignia del README** (`retail`) · 3. **prosa del README**
(`128-D4`) · 4. campo `license` de la API · 5. 🥇 **manifiesto REUSE + `LICENSES/` + cabecera SPDX
en cada fuente** (ésta). **Un barrido que sólo mira el canal 1 confunde los otros cuatro con el
silencio.**

### `Patrón 253` — un discriminante de concesión aplicado a un README cuenta 8 donde hay 0

**Medido (`129-P4`):** el discriminante *«¿el fichero nombra un `owner/repo` distinto del propio?»*
(`Receta P128-1` paso 3) sobre los 81 cuerpos cacheados devuelve **9 positivos**. Filtrando **por
clase de fichero**: **6 son `README.md`, 2 son `NOTICE`** y **1 es un fichero de concesión**
—`legalize-dev/legalize-eu`, ya declarado—. **De 59 ficheros de concesión, 0 casos nuevos.**

🔑 **Un README nombra otros repositorios porque para eso sirve; un `NOTICE` los nombra porque la
atribución de terceros es su función.** El discriminante sólo significa algo **sobre un fichero que
pretende conceder**. ⇒ **La clase del fichero es parte del discriminante, no un detalle del
barrido.** 🔴 **Cuarta pasada seguida de la misma ley (`Patrón 244`): la unidad decide el número.**

### `Patrón 254` — una columna se resuelve por su CABECERA, nunca por la forma de su contenido

**Medido (`129-P1`):** la v1 del clasificador tomaba *«la primera celda con un token de licencia»*
como celda de licencia. En una **tabla de auditoría** —`repo | celda ANTERIOR | concesión LEÍDA |
fichero`— la primera es el **valor viejo, citado a propósito**, y v1 lo leyó como la afirmación
viva. **Resultado: 4 contradicciones donde hay 1.**

**Regla operativa:** subir hasta la fila separadora (`|---|`), leer la **cabecera**, elegir la
columna cuyo encabezado nombre *licencia/concesión* **y NO** *anterior/registrada/previa*.
🔑 **Familia directa de `retail/89-D7`** (detectar una columna de slugs por su forma admitió una
columna de rutas). **Dos industrias, el mismo error, dos años de distancia.**

### `Patrón 255` — el salto de línea final es una UNIDAD DE MEDIDA, y hay que declararla

**Medido (`129-P2`), cero red:** los 16 cuerpos CC0 canónicos del caché reproducen **las dos**
huellas que esta KB publica — `a2010f343487`/**7.048 B** con salto final, `6d489af62926`/**7.047 B**
sin él. **Canónico según `spdx/license-list-data`: 7.048 B.**

🔑 **Una celda que dice `7.047 B` no se equivoca de licencia: se equivoca de unidad.** Y como las
dos cifras conviven en la misma KB, **la huella sin la convención no identifica nada.**
**Regla: publíquese el tamaño del BLOB (con salto), y dígase cuál de las dos se midió.**

### 🧪 Receta P129-1 — tomar un padrón de transporte abierto SIN heredar copyleft de red

**Problema:** `transitous` es la mejor agregación GTFS multi-país de EMEA y esta KB la recomendaba
con la licencia en blanco. Leída, **el repositorio tiene dos licencias y la frontera es una RUTA**.

**Montaje:**
1. **Léase `REUSE.toml` ANTES que nada.** Declara `path = "feeds/**.json"` →
   `SPDX-License-Identifier = "CC0-1.0"`. **Ese es el padrón, y CC0 permite tomarlo entero, sin
   atribución y sin condición.**
2. **No se enlaza el código.** Las cabeceras de `src/*.py` dicen `AGPL-3.0-or-later`. **Si el
   servicio entregado enlaza ese código, hay que publicar el fuente modificado.** Consúmase el
   **dato**, y el *routing* póngase con **`valhalla` (MIT)** o **`graphhopper` (Apache-2.0)**, ya
   verificados por esta KB.
3. **La licencia de cada *feed* NO es la del repositorio.** Para eso está
   **`Traewelling/transitous-licenses` (CC0-1.0, 7.048 B, leído)**: es el inventario *feed → licencia*
   ya hecho. **Inventario B de `Receta P128-2`, resuelto sin trabajo propio.**
4. **En el pliego, tres filas y no una:** `código del agente` · `datos del padrón (CC0)` ·
   `cada feed (su propia licencia)`. 🔴 **Y el aviso de empaquetado: `LICENSES/` dice
   `AGPL-3.0-only` y las cabeceras dicen `-or-later`. No es el mismo identificador.**

🔑 **La pregunta que esta receta añade: no *«¿qué licencia tiene el repo?»* sino *«¿qué RUTA del repo
estoy tomando?»*.** Un repositorio REUSE no tiene *una* licencia.

### 🧪 Receta P129-2 — auditar una plataforma antes de escribirla en una propuesta, en cuatro lecturas

**Problema medido esta pasada:** de 12 candidatos, **tres** llegaban con la familia equivocada desde
la fuente secundaria. Huly como *«Apache 2.0»* cuando es **EPL-2.0**; `trvl` como *«agente capaz»*
cuando es **PolyForm Noncommercial**; `apache/ofbiz` como *«el ERP de la ASF»* cuando lleva
**seis años y medio sin empujar**.

**Las cuatro lecturas, en orden y sin saltarse ninguna:**
1. **`git ls-remote --heads`** → existe y qué ramas tiene. 🔴 **Si pide credenciales, es que NO
   EXISTE** (`128-D5`); no es un 403 ni un problema de permisos.
2. **15 grafías sobre `raw`, incluyendo `REUSE.toml` y `LICENSES/*`** (`Patrón 252`). **Un 404 en
   `LICENSE` no cierra la pregunta.**
3. **Léase el VERBO, no el título** (`lector_concesion_v4.py`). 🔴 **Y sabiendo que falla en
   EPL-2.0** (`129-D6`): un `CONCEDE: false` sobre una familia nombrada es **candidato a agujero del
   lector**, no a repositorio sin licencia.
4. **`pushed_at` de `search/repositories`** → ¿está vivo? **`apache/ofbiz`: `2020-04-27`.**

**Y una comprobación que esta pasada añade al final:** *¿la licencia leída PERMITE lo que el
engagement va a hacer?* **PolyForm Noncommercial pasa las cuatro lecturas y suspende ésta.**
🔑 **`NOASSERTION` de la API y `familia: None` del lector son la MISMA celda para «no es una licencia
estándar» y para «no hay fichero» — y son respuestas opuestas para un estudio.**

### 🧪 Receta P129-3 — qué pedirle a cada región en un pliego de viaje, con lo medido hoy

**Problema:** la obligación regulatoria de viaje ya no es una sola y **vence en fechas distintas por
región** (`Receta P128-3` lo ordenó por vencimiento). Esta pasada añade **la capa de mercado**.

| Región | Lo que el cliente ya tiene | Lo que hay que construir | Palanca medida |
|---|---|---|---|
| **North America** | Adopción de consumidor alta y **desconfianza alta** | **Trazabilidad de la recomendación**: por qué se propuso ESTO | **55 % recibió al menos una mala recomendación de IA** (Greetwell, 1.000 viajeros) |
| **EMEA** | Normativa como variable de diseño, no como trámite | **Visibilidad del hotel independiente** ante un agente | `y8y-hq/llms-txt-for-hotels` (**CC0-1.0**, 181 B, leído) + padrón CC0 de `transitous` |
| **APAC** | **Empresa ya convencida** (79 % usa IA, 97 % planea) | **Etiquetado del artefacto** (China/Corea/India) e integración con *legacy* | `alibaba-flyai/flyai-skill` (**MIT**, 1.322★) como referencia de *skill* de reserva |
| **LATAM** | **Familiaridad con IA la más alta del mundo** (89 %) y **reserva por IA < 1-2 %** | **El tramo de pago y confianza**, no el de inspiración | Asistente de **PROMPERÚ en `peru.travel`**: un Estado ya puso el agente en producción |

🔑 **El error que esta tabla evita: tratar la adopción como una sola cifra.** **En LATAM lo que falta
no es familiaridad —es la más alta medida— sino el cierre de la compra. En North America sobra
adopción y falta confianza. Son entregables DISTINTOS y la cifra agregada los esconde.**
