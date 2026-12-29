# Marcador — pasada 118 (`travel`)

**6 ACIERTO · 0 REFUTADA · 1 NO PUNTUABLE (declarada así *en el propio sobre*)**

🔴 **Y un 6-a-0 es el peor número con el que puede abrirse un marcador de esta KB, así que se dice
primero: seis aciertos consecutivos significan que las cotas se sellaron por debajo de lo que la
pasada podía medir.** Las dos que más valieron (`118-P1`, `118-P2`) **acertaron y el hallazgo está en
otro sitio**: `118-P1` preguntó *«¿existen los 27 adaptadores?»* y lo interesante resultó ser que **el
propio repositorio publica otra cifra, 10, y también es cierta**; `118-P2` preguntó por **un** titular
y lo que quedó medido es que **ninguno de los ocho** tiene aviso que nombre a su dueño.
🔑 **Un marcador leído sólo por el recuento archivaría la 118 como la mejor pasada del año. Leído por
lo que midió, su lección es que cuatro de las seis cotas eran demasiado fáciles.**

---

## 🥇🥇🥇 Lo primero: la tesis central de esta KB ya no se sostiene como se venía escribiendo

Desde la pasada 1: *«el agente planifica; el humano todavía paga»*. La 117 encontró la capa de reserva
y liquidación. **Esta pasada la auditó y encontró, además, que un gran OTA publicó el enchufe del lado
del agente bajo MIT.**

| Pieza | Repositorio | Concesión leída | ★ | Qué cierra |
|---|---|---|---|---|
| Camino del dinero completo | [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | Apache-2.0 · `LICENSE` 11 357 B · con patente | 50 | **27 adaptadores existen, 10 probados**; 77/77 agentes con contrato |
| Distribución del lado del agente | [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | **MIT** · `main/LICENSE` 1070 B | **1322** | búsqueda y reserva sobre **Fliggy** como *skill* |

🔑 **La formulación correcta a partir de la 118 es otra: el agente puede planificar y puede reservar;
lo que no hay es un DESPLIEGUE con credenciales vivas — y eso es exactamente lo que `otaip` declara
`deployer-owned` y lo que un estudio vende.**

---

## Las cotas, una por una

### `118-P1` — auditar `TelivityAI/otaip` contra su autodeclaración ⇒ ✅ **ACIERTO, 27 de 27** (cota `≥ 20 de 27`)

- ✅ **Canal 1 del sello bastó:** `git clone --depth 1` de un repositorio de terceros **funciona** en
  este entorno; no hizo falta el canal 2 (`gh api repos/.../git/trees`, que se esperaba 403) ni el 3.
  **1294 ficheros, HEAD `1be0d6f` del 2026-12-28.** **La cláusula de NO PUNTUABLE no se activó.**
- ✅ **`118-P1a` ACIERTO, 83,1 %** (cota `≥ 50 %`): **64 de 77** agentes con test que los nombra; **13
  sin**. ✅ **Los cuatro controles del operador pasaron en los dos sentidos** antes de leer el dato.
- 🥇 **EL HALLAZGO NO ESTABA EN LA COTA, y es una tercera cifra: su propio
  `PRODUCTION_DOD_SCORECARD.md` dice «10 distribution adapters (8 Connect + 2 standalone)».**
  **Ninguna miente.** El README cuenta **directorios que existen**; el scorecard, **adaptadores
  cubiertos por los ensayos del camino del dinero**. 🔑 **La cifra que una propuesta debe citar es la
  DIFERENCIA — 17 — y ninguna de las dos fuentes la publica.** ⇒ `Receta P118-2`.
- 🔴 **Corrección a la 117, leyendo el fichero que la 117 citó sin abrir:** no *«admite no estar apto»*
  — dice **`Score: 8 / 8 PASS`** y **«Platform ready for builders»**, con 0 criterios FAIL/PARTIAL.
  **Lo que reserva es que la app de producto, las credenciales de proveedor/PSP y la infraestructura
  viva son `deployer-owned`.** 📌 **Eso no es una reserva: es un alcance de encargo.**
- 🔴 **Lo NO verificado, declarado:** *«3643 passing»* está **contado estáticamente** (3722 llamadas
  `it`/`test`, 269 ficheros) **y no reproducido: es código descargado, se lee y no se ejecuta.** Y la
  cifra que discrepa vive **fuera** del artefacto: el artículo del propio autor en `dev.to` titula
  **«70 ai agents…»**. 🔑 **Inversión exacta de `117-D6`: dentro del repositorio las cifras concuerdan;
  la que falla es la de marketing.**

### `118-P2` — ¿quién concede? ⇒ ✅ **ACIERTO, el titular es BCIT y no el dueño**

- ✅ **Control del operador en los dos sentidos antes del dato:** positivo
  (`felixsastre/typeb-reader` ⇒ *«2026 Felix Sastre»*), negativo (slug inventado ⇒ **404**).
- **Medido, con la cadena delante:** `main/license.txt` **1114 B** ⇒ *«Copyright (c) **2014 - 2017,
  British Columbia Institute of Technology**»* — **la licencia de CodeIgniter, siete años anterior al
  repositorio.**
- 🥇 **Lo que vale más que la cota:** de los **8** que `117-P1` recuperó por familia, **NINGUNO** tiene
  aviso que nombre a su dueño. **5 sin aviso alguno** (4 de ellos recuperados de un **manifiesto**,
  que declara familia y **jamás** titular), **1 de otra organización**, **2 nombres de persona que
  este canal no puede ligar a un identificador de GitHub.** ⇒ `Patrón 215`.
- 🔴 **Y la consecuencia es una corrección, no un matiz: la fila que la pasada 39 escribió
  —*«Badge MIT falso: la licencia es la de CodeIgniter/BCIT»*— TENÍA RAZÓN y la «corrección» de la 117
  era el error.** **Se ANOTÓ, no se reescribió.** 🔑 **Es la segunda vez en dos pasadas que un
  «arreglo» resulta ser el defecto; la primera fue `117-D1`.**

### `118-P2a` — la higiene, declarada NO puntuable y medida igual

**24 coincidencias → 9 reescritas.** Clases: **(a) obsoleta 9** · **(b) correcta 4** · **(c) la ausencia
es de otra celda u otro repositorio 1** · **(d) es la tabla de correcciones de la 117, y decirlo es su
función 10**. 🔴 **Precisión de mi propio operador: 37,5 %.** **Las 16 ediciones se verificaron
releyendo el fichero: 16 aplicadas, 0 fallidas, y `git` confirma 10 líneas modificadas y ninguna
borrada fuera de ellas.**

### `118-P3` — el canal obligado, DECIMOCTAVA pasada ⇒ ⬜ **NO PUNTUABLE (declarado en el sobre)**

- **Las 4 consultas regionales devolvieron 0 repositorios nuevos verificados.** **Tasa base 17 de 17 ⇒
  margen cero ⇒ no se cobra, tal como se selló** (obligación 139/142). **Se midió y se escribió igual,
  región por región, porque un hueco declarado es información.**
- ✅ **`118-P3a` ACIERTO: las GLOBALES devolvieron 4 repositorios nuevos verificados del vertical**,
  con la concesión leída del fichero: `alibaba-flyai/flyai-skill` (MIT, 1070 B, **1322 ★**),
  `Trunks820/Yuntu` (MIT, 1066 B, 54 ★), `AdamBenDev/hospitality-geo-standard` (MIT, 1090 B) y
  `ckd6020-eng/directhost-finder` (MIT, 1076 B). **Tercera pasada consecutiva con la mitad regional
  agotada y la global viva.**
- 🥇🥇 **LA LECTURA NUEVA, Y CORRIGE DIECISIETE PASADAS: los dos repositorios de ORIGEN APAC llegaron
  por consultas GLOBALES, no por la de APAC.** 🔑 **«La consulta regional no devuelve repositorios» no
  es «la región no publica repositorios»: la consulta pregunta por `adoption regulation players` y
  devuelve prensa, que es lo que pide.** ⇒ **`Patrón 214`.**
- 📌 **Y la regla de `retail` 89-P5 aplicada por tercera vez, no citada:** `zero-to-mastery/travel-guide`
  (MIT, 120 ★) es un proyecto de bootcamp de 2019 y **no se escribió como agente**; `Ktemiaa/ktemia-docs`
  es documentación. **Se publican con su motivo para que no vuelvan a buscarse.**

### `118-P4` — la descubribilidad, convertida en medida ⇒ ✅ **ACIERTO, 3 del vertical** (cota `≥ 1`)

- **Los genéricos se excluyeron ANTES de buscar** y la cota siguió siendo alcanzable:
  `AdamBenDev/hospitality-geo-standard` (**MIT**, especificación + **validador CLI sin dependencias**
  de `/llms.txt` y `Schema.org Hotel @graph`), `ckd6020-eng/directhost-finder` y
  `evelan-de/sanity-plugin-schema-markup` (con `LodgingBusiness`).
- 🥇 **El hallazgo que no estaba en la cota: la tendencia llega con MÉTODO.** 44 webs de hotel
  italianas de 4★ y 5★, media **43/100**, **0 %** por encima de 70, **77 %** sin entidad
  `Hotel`/`LodgingBusiness`, **82 %** sin `/llms.txt` de hotel, **27 %** denegando alguna sonda de
  rastreador. **Primera cifra de descubribilidad de esta KB con muestra, destino y validador abierto.**
- 🔴 **Y las dos reservas, ninguna añadida por mí: la tomó un PROVEEDOR del ramo, y el propio
  repositorio declara que mide adherencia a su lista técnica, no respuestas de asistente ni reservas.**
- 🔴 **La cifra que decide una inversión y que no está en ningún titular: los cuatro repositorios de la
  capa suman 0 ★.** 🔑 **Sustrato real, adopción ninguna. Es un hueco temprano, no una comunidad.**

### `118-P5` — el puntero regional y la higiene ⇒ ✅ **ACIERTO, desfase `[0,0,0,0,0]`**

Verificado contra **`git show HEAD:intel/market.md`** (`115-D7`): **562 · 4482 · 9336 · 13692 ·
18517**, exactamente lo que la 117 publicó. ⇒ **racha honesta de desfase cero: 18.** **Medido dos
veces: al sellar y en el instrumento.**

- ✅ **`118-P5a` ACIERTO:** tras el append, **una** `## Opportunities by region`, **cuatro** `###`,
  **cero** `### Global`, **cuatro** `#### Añadido pasada 118`, **cada uno bajo su región** (comprobado
  recorriendo el fichero releído y asignando cada bloque a la última cabecera anclada).
- 🔴 **Control de `116-D9` reproducido, y aparece una TERCERA lectura del mismo recuento:** la
  subcadena `### EMEA` da **21 ocurrencias**, **20 líneas** y **1 cabecera anclada**. 🔑 **Tres números
  para «cuántas veces aparece», y los tres se pueden escribir en una frase sin mentir. La obligación
  143 no era sobre marcas tipográficas: es sobre esto.**
- **Puntero publicado para la 119: `562 · 4515 · 9412 · 13806 · 18666`.**

### `118-P6` — `ASM`, acotado a un repositorio ⇒ ✅ **ACIERTO, no está**

- `grammars/` contiene **exactamente** `ssm.hcl` (36 líneas) y `mvt.hcl` (60). **Cero `ASM` en los 24
  ficheros del árbol.** ✅ **`118-P6a` cumplido, y mejor por el autor que por mí:** su README enumera
  `EQT, CON, ADM, FLT, REV, SKD`, `ASM` y `AVS` como no soportados.
- 🥇🥇 **EL HALLAZGO QUE VALE LA PASADA, y es un error de SEIS pasadas de esta KB:** la gramática es
  **declarativa en HCL**, así que `ASM` es **un fichero de ~40 líneas**. **El código nunca fue el
  bloqueo.** Lo dice el autor: *«los mensajes están **inventados**… no se han contrastado con los
  **manuales de IATA, que son de pago**, así que esto **no es una implementación compatible** y no debe
  usarse con tráfico real»*. ⇒ **`Patrón 213`.**
- 📌 **Y deja trazada una frontera que ninguna de las 117 pasadas anteriores había trazado:** SSIM,
  SSM/ASM, AIDX y ATPCO son **de pago**; GTFS, GBFS, NeTEx, TOMP y `schema.org` son **públicos**. **Los
  huecos del primer grupo son partidas de COMPRA y CERTIFICACIÓN; los del segundo se cierran
  programando.**

---

## Siete defectos, los siete míos, seis impresos por un control antes de publicar nada

| id | Qué | Por qué importa |
|---|---|---|
| **`118-D1`** | el auditor buscaba el id del agente **en el nombre del fichero** y devolvió **«0 de 77 existen»** | 🔴 **Habría sido la acusación más fuerte de esta KB contra un repositorio, y era mía.** Los ids son `0.1`, `0.2`… y **cada entrada del manifiesto trae su `source_path`**. **El control positivo salió `False` y el número no se publicó.** 🔑 **Cuando el artefacto declara dónde vive, se lee ese campo; adivinar la ruta por el nombre es inventarse un canal al lado del que te están dando** |
| **`118-D2`** | el extractor de titular casaba *copyright* **dentro de la prosa legal** | En `MobilityData/gbfs` (19 467 B de código legal CC) devolvió *«AND/OR OTHER APPLICABLE LAW…»* como si fuera un aviso. **Un aviso lleva AÑO y está ARRIBA.** Arreglado exigiendo las dos cosas |
| **`118-D3`** | 🔴 **`MIT` es subcadena de `transmit`, `limited` y `permitted`** | Archivó **CC-BY-3.0 como MIT**, **en dirección PERMISIVA**. Familia exacta de `117-D1`. **Y su hermano en el resumen:** *«el titular no nombra al dueño»* **no es** *«el titular es un tercero»* — un identificador de GitHub no es un nombre legal — así que se publican **tres clases y no un binario** |
| **`118-D4`** | mi lista de 16 familias **no conocía `CC0`** | 181 B que dicen *«y8y has waived all copyright»* devolvieron `None`. **Y `search/repositories` archiva esa renuncia de dominio público como `NOASSERTION`: PRIMERA falla documentada del campo `license` en dirección RESTRICTIVA en esta KB.** 🔑 **Descartar material usable también cuesta.** Segunda pasada seguida en que una lista cerrada no sabe nombrar una concesión real (`117-D4`) |
| **`118-D5`** | 🔴 **los criterios de MI PROPIA PUERTA suspendieron contenido correcto** | *«Cero borrados»* es regla de fichero **append-only** y esta pasada **reescribe 9 filas a propósito**; el delimitador del frontmatter está en la **línea 5**; y **132 cabeceras de tabla legítimas** se declararon defecto porque **casan el patrón de «fila de plantilla»** — lo que hace dato a una cabecera es **la ausencia de la fila separadora**. 🔑 **Una puerta cuyos criterios codifican el flujo de la pasada anterior suspende a la siguiente por hacer un trabajo distinto** |
| **`118-D6`** | `your-?\w*` marcó **`yourlabpt/pwa_gorjetas`**, un dueño REAL | **Cuarto de la misma familia en una sola pasada.** El segmento de dueño se ancla entero |
| **`118-D7`** | y el séptimo **invierte** el error: marcaba `github.com/OWNER/REPO` **en bloques de código** y *«slugs `github.com/owner/repo` distintos»* **en prosa** | **El compilador lee FILAS DE TABLA**: un comando de ejemplo y la descripción de un formato **no son datos**. **12 coincidencias de esa clase, 0 defectos reales** |

🔑 **CINCO de los siete (`D1`, `D2`, `D3`, `D6`, `D7`) son LA MISMA FAMILIA: una cadena que parece
otra.** `0.1` que parece un nombre de fichero; *copyright* de prosa que parece un aviso; `transmit`
que parece `MIT`; `yourlabpt` que parece `your-org`; `OWNER/REPO` de un ejemplo que parece un slug.
📌 **La 117 ya dejó escrita la regla —*«antes de creer una coincidencia, pregúntate qué OTRA cosa casa
ese mismo patrón»*— y esta pasada la incumplió cinco veces. La diferencia es que seis de las siete
las imprimió un control antes de que nada se publicara, y eso es lo único que separa una KB con
defectos de una KB con datos falsos.**

### `118-M1` y `118-M2` — dos medidas que NO se sellaron como cotas, y se dice por qué

- **`118-M1` (medido al sellar):** el operador de ausencia de la 117 contaba **una sola grafía**; la
  deuda de `trip-optimizer` eran **8 filas, no 4**. **No se convirtió en cota porque el número ya
  estaba en mi pantalla, y una cota sobre un número medido no es una cota.**
- **`118-M2` (medido a raíz de `118-D7`):** el denominador de esta KB **sí** está contaminado por
  placeholders (`owner/repo`, `OWNER/REPO` entran en el recuento) y la contaminación es de **2 ids
  sobre 1979 = 0,10 %**. 📌 **Se publica con su tamaño para que nadie lo convierta en hallazgo ni lo
  deje sin medir. Un número pequeño y medido vale más que un adjetivo.**

---

## Lo que esta pasada deja medido para la siguiente

- ✅ **`otaip` auditado: 27 de 27 adaptadores y 77 de 77 agentes existen; 10 están probados; 13 agentes
  sin test.** **La nominación 1 de la 117 se CIERRA, y nace su hija: los 17, uno a uno.**
- ✅ **`Patrón 213`: el hueco de `ASM` es de ACCESO A LA NORMA. La frontera de pago del vertical queda
  trazada.** **La nominación 6 de la 117 se CIERRA.**
- ✅ **`Patrón 214`: la consulta regional mide cobertura de prensa.** **Dieciocho ceros reinterpretados
  sin volver a medirlos.**
- ✅ **`Patrón 215`: la familia la dice el fichero; el titular, sólo un aviso — y un manifiesto no puede
  decirlo nunca.** **Ocho filas re-leídas, una corrección de la 117 revertida.**
- ✅ **La descubribilidad tiene censo, validador MIT y 0 ★.** **La nominación 4 de la 117 se CIERRA.**
- 🔴 **La nominación 2 de la 117 (canal `package.json` sobre los 1977 slugs) NO se intentó y se declaró
  en el sello: sigue viva y sigue siendo grande.**
- 🔴 **`yealexchen/flyai` pasó de «sin concesión en 52 rutas» a tener un hermano MIT con 1322 ★: una
  ausencia de concesión es un ESTADO, no una propiedad.**
- ✅ **Racha honesta de desfase cero del puntero: 18.**
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA SEXTA pasada sin concesión.**
- 🔴 **`*.europa.eu` (decimoquinta), `camara.leg.br` y `senado.leg.br` (tercera): mientras sigan, «no
  hay regulación hallada» en EMEA y LATAM significa «no la he podido leer», y confundir las dos cosas
  es el error que `Patrón 214` acaba de nombrar para los repositorios.**

**El sello de esta pasada NO fue anotado:** `git diff` sobre `compose/predictions_pasada118.md` entre
su commit (`0233fdb`) y el árbol sale **vacío**, verificado por `pasada118_puerta.py` antes de este
marcador, junto con **cero borrados fuera de las 10 líneas que `118-P2a` reescribió a propósito** y
**cero filas de plantilla o de ejemplo publicadas como dato**.
