---
industry: travel
region: Global
updated: 2026-12-14
---

# 🔒 Sobre sellado — pasada 58

**Sellado el 2026-12-14T06:40Z, ANTES de la primera `WebSearch` y ANTES de la primera llamada a
`search/repositories`.** Copia fuera del repositorio, re-verificada byte-idéntica con `cmp`.
Se publica **el par de hashes** (blob íntegro / cuerpo sin salto final), obligación 5 de la pasada 57.

## 0. Qué se nomina y por qué este plano

La pasada 57 refutó `R56-2` y puso en su lugar `R57-1` —*el permiso del dato lo cita quien lo CONCEDE, no
quien lo USA; el código lo licencia quien ESCRIBE código, no quien republica un fichero*— **pero publicó
el confusor al lado: el PAPEL DEL ARTEFACTO co-varió con la pata del permiso.** La nominación pide la ley,
no el ejemplo: **un solo plano, un solo régimen de permiso, dos tipos de artefacto sobre la MISMA fuente.**

**Plano elegido: el CONTENIDO DE GUÍA DE VIAJE DE WIKIVOYAGE.** Razones, todas verificables:

1. **El permiso es UNO y es uniforme por construcción:** todo el texto de Wikivoyage es **CC BY-SA 3.0**,
   en todas las ediciones lingüísticas, sin excepción por país ni por artículo. No hay pata abierta y pata
   restrictiva: **hay un solo valor**, que es exactamente lo que `R57-1` necesita para aislarse.
2. **Es un permiso de COMPARTIR-IGUAL**, y la pasada 57 dejó escrito (§429) que compartir-igual **es
   justo la variante que decide si un derivado se puede entregar a un cliente**. El plano no es un
   ejercicio: es la pregunta de entrega.
3. **Los dos tipos de artefacto conviven de forma natural** sobre esta fuente: hay cultura de **espejo**
   (volcados, extractos, guías sin conexión) y cultura de **herramienta** (analizadores, extractores de
   listados, APIs).
4. **Virgen medido ANTES de sellar:** `wikivoyage` = **0**, `unesco` = **0**, `world heritage` = **0**,
   `geonames` = **0**, `wikidata` = **0** apariciones en 57 pasadas
   (`grep -rniI --include='*.md'` sobre el repo entero; bandera junto al número, obligación 8).
   Contraste del mismo censo: `ourairports` = 27, `openflights` = 13, `odbl` = 27, `osm` = 47
   (`-w`: 37) ⇒ **esos cuatro están medidos y quedan fuera.**

## 1. REGLA DE CLASIFICACIÓN — escrita ANTES de leer una sola licencia (rama (c) pre-declarada)

Se aplica **sólo** sobre `README`, descripción del repositorio y **árbol de ficheros**.
**Prohibido mirar el fichero de licencia, el badge o el manifiesto antes de haber escrito el tipo.**

- **Tipo M (espejo / publicación del dato).** El entregable principal **ES** el contenido de Wikivoyage o
  una re-serialización directa de él (volcado, extracto, ZIM, JSON/SQLite de artículos o de listados, un
  sitio que republica los artículos). **Prueba:** si se borra el contenido de Wikivoyage, **no queda nada
  de valor**.
- **Tipo H (herramienta / consumidor).** El entregable principal es **código** que descarga, analiza,
  transforma o consulta el contenido, y se distribuye **sin** el contenido. **Prueba:** si se borra el
  contenido, **el código sigue existiendo y corre contra una descarga nueva**.
- **Tipo X (ni uno ni otro).** Bots que **escriben** en Wikivoyage, colisiones de nombre, forks sin
  entregable, y cualquier cosa cuyo entregable no sea ni el contenido ni código que lo lea.
  **Se cuenta y se lista; no entra en la tabla 2×2.**
- **Desempate, también escrito por adelantado:** si un repositorio trae a la vez código y una copia
  empotrada del contenido, **manda aquello con lo que ABRE el `README`**; si el `README` calla, manda la
  **masa en bytes** (bytes de contenido frente a bytes de fuente). **Si el desempate se dispara, se
  publica que se disparó y en qué fila.**

## 2. Predicciones

Cada una lleva **mecanismo** (obligación 3, segunda confirmación consecutiva de que es lo único que caza
el modo de fallo caro) y **ninguna lleva magnitud sellada** (obligación 3, tercera confirmación).

- **`58-P1` — el corazón.** Con el permiso **constante**, el **tipo M citará el permiso del dato a una
  tasa materialmente mayor que el tipo H**. **Mecanismo, y es jurídico, no cultural:** compartir-igual
  **ata el deber al REDISTRIBUIDOR del contenido, no al lector**. Un espejo *es* una redistribución (y a
  menudo una obra derivada) ⇒ el texto de la licencia **forma parte del entregable**. Una herramienta
  **no es obra derivada del dato** ⇒ no hay deber, y donde no hay deber no hay mención.
  🔴 **Si los dos tipos citan igual con el permiso fijo, `R57-1` es FALSO** y vuelve a abrirse que el eje
  sea regional o cultural (variante de reserva, medida abajo en `58-P9`).
- **`58-P2` — la mitad recíproca.** El **tipo H declarará licencia de código a una tasa materialmente
  mayor que el tipo M**. **Mecanismo:** un espejo **casi no tiene código original que licenciar** —su
  valor es el contenido, que ya viene licenciado por otro—; una herramienta **es código y nada más**.
  Es `R57-2` llevado al caso de permiso constante.
- **`58-P3` — la fuga que puede romper la rama (b).** Predigo que la fuente es la misma para los dos
  tipos, **pero nombro por adelantado la contaminación más probable**: los repositorios que empotran
  **mapas o geometría** junto al texto arrastran **ODbL de OpenStreetMap**, que es **otro permiso**.
  **Mecanismo:** una guía sin conexión quiere mapa, y el mapa no es de Wikivoyage.
  🔧 **Toda fila cuya fuente mezcle ODbL se marca y se excluye del 2×2**, o la pareja no aísla nada.
- **`58-P4` — ruido del nombre, y predigo POCO.** `wikivoyage` es un nombre **acuñado**: no tiene prefijo
  de proveedor (`OpenAI`+P), ni subcadena del idioma (`CIF`, `OGL`), ni formato rival (`gtfs`).
  **Predicción fina:** la contaminación que aparezca será **intrafamiliar** (herramientas de `wiki*` /
  Wikimedia que rozan el plano), **no ajena**. **Mecanismo:** un nombre compuesto y acuñado no colisiona;
  sólo lo diluye su propia familia.
- **`58-P5` — entorno.** Decimonovena pasada consecutiva **sin fuente primaria**: predigo que los
  anfitriones del editor y de los volcados **no resuelven** desde este entorno. **Mecanismo:** lista de
  permitidos del proxy, invariante en 18 pasadas.
- **`58-P6` — longitudes.** Predigo **al menos una longitud MIT que no esté entre las ocho de la flota**,
  y que **el texto de CC BY-SA 3.0, si algún repo lo trae como fichero, NO será constante**.
  **Mecanismo (§426):** la hashabilidad es propiedad de **la plantilla MÁS sus campos rellenos**; además
  las licencias de contenido suelen enviarse **por referencia** (fichero corto) y no íntegras ⇒ **la
  bandera de <~900 B se disparará**.
- **`58-P7` — tres locus.** Predigo **al menos un repositorio donde badge, fichero y manifiesto
  discrepen**. **Mecanismo:** valores por defecto de `npm init` / `setup.py` que nadie edita.
- **`58-P8` — el tier mayor NO pertenece al deber.** Predigo que el repositorio más estrellado de la
  consulta **no es un artefacto de guía de viaje**, y **nombro el estatuto por adelantado**, que es la
  corrección que `retail` 54 impuso al ratio adversarial: será **distribución sin conexión** (familia
  lector/ZIM) o **infraestructura de Wikimedia**, es decir **otro deber**, no el de la guía.
- **`58-P9` — la variante de reserva, corrida EN LÍNEA.** Predigo que los propietarios de M y de H
  **no están segregados por región** ⇒ **la región no es el eje**. **Mecanismo:** una fuente global con
  un permiso único no tiene razón para agrupar por geografía. 🔧 **Se mide la región de CADA fila como
  covariable, en vez de mantenerla constante por supuesto**: si M y H salen de regiones distintas, el
  confusor regional sustituye al del papel y hay que decirlo.
- **`58-P10` — rama INDECIDIBLE pre-declarada (obligación de `retail` 54, que allí falló por UN
  repositorio).** Si **cualquiera de los dos tipos no llega a 5 repositorios** en este plano, la
  comparación se publica **INDECIDIBLE POR POBLACIÓN** y **no se cobra ningún cociente**. En ese caso
  **no cambio de plano**: añado un **control dentro de la misma familia de permiso** (otro corpus
  CC BY-SA de viaje) y lo digo.

## 3. Lo que NO se predice, y se dice para que no se cobre después

- **No se sella ninguna magnitud**: ni número de repositorios, ni estrellas, ni bytes, ni cuántos de cada
  tipo. Obligación 3.
- **No se predice el signo de `58-P3`**: es una **puerta**, no una hipótesis.
- **No se predice qué dice el mercado por región.** Las cuatro búsquedas regionales del encargo son
  **inventario**, no experimento, y se informan como tales —**incluidos los ceros**, que van con su
  control dentro del mismo país (obligación 9).

## 4. Autoverificación cruzada (obligación 1 de la pasada 58, aplicada a mí mismo)

He leído este sobre **contra** la entrada `P` más reciente y la nominación de la 57 **en las dos
direcciones**, que es la regla que cubría los defectos de las pasadas 53 y 54:

- La nominación pide **permiso constante** ⇒ `58-P1`/`58-P2` lo fijan en CC BY-SA 3.0 y `58-P3` **vigila
  la fuga**, que es la rama (b) que la nominación pre-declaró.
- La nominación pide **clasificar antes de leer la licencia** ⇒ §1, con el desempate escrito.
- La nominación pide **rama indecidible por población** ⇒ `58-P10`, con la respuesta ya decidida
  (control dentro de la familia, no cambio de plano).
- `retail` 54 perdió una rama **por un solo repositorio** ⇒ `58-P10` fija el umbral **antes** de contar.
- La 57 cazó su propio defecto **leyendo el árbol a mano** ⇒ todo recuento de ausencia de esta pasada
  se publica **con el listado crudo al lado** (obligación 1), y el lector de licencias se corre
  **insensible a mayúsculas** sobre el árbol completo, que es el defecto exacto de §430.
