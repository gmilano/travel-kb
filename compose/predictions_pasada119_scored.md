# Marcador — pasada 119 (`travel`)

**Cotas principales: 4 ACIERTO · 2 REFUTADA. Con subcotas: 10 ACIERTO · 2 REFUTADA.**

🔴 **Y lo primero es lo mismo que la 118 tuvo que escribir, agravado: las dos REFUTADAS son las dos
que enseñaron algo, y TRES de los cuatro aciertos son huecos por dentro.** `119-P2a` acertó con un
operador que, leído fila a fila, **no encuentra hermanos sino homónimos**; `119-P5` acertó al 60 % y
**10 de sus 12 recuperados son casamiento de nombre, no recuperación semántica**; `119-P3` acertó por
una razón **más grande que su enunciado**. 🔑 **Un marcador leído por el recuento archivaría la 119
como 4-2. Leído por lo que midió, su lección es que una cota que se cumple no obliga a mirar, y una
que se rompe sí.**

---

## 🥇🥇🥇 Lo primero: esta KB le mandaba decir a un cliente algo FALSO sobre un repositorio ajeno

`Receta P118-2` ordena escribir en una propuesta *«entregamos los **17 adaptadores que existen pero
no están probados**»*. **Se abrieron los 228 ficheros de test del clon `1be0d6f` de
`TelivityAI/otaip` y la frase no se sostiene.**

| Operador | Resultado |
|---|---|
| Adaptadores con fichero de test propio | **27 de 27** |
| De los 17 «no probados», sin test propio | **0** |
| De los 17, que invocan `runAdapterTck` / `runLodgingAdapterTck` | **17 de 17** |
| Con ensayo `money-path` **propio** | **7** |
| Unión «`money-path` propio **o** TCK» | **27 de 27** |
| Con sólo un test genérico | **0** |

🔑 **La 118 obtuvo su 17 RESTANDO dos cifras que el repositorio publica (27 − 10) sin preguntar qué
predicado medía cada una.** `27` cuenta **directorios que existen**; `10` cuenta **superficies
cubiertas por el camino del dinero**. **La resta es aritméticamente correcta y semánticamente falsa.**
📌 **Ningún control que esta KB ejecuta —licencia leída, existencia por `ls-remote`, URL verificada,
estrellas, `pushed_at`— habría detectado este error. Sólo abrir los ficheros.** ⇒ `Patrón 216`,
y `Receta P119-1` reemplaza la cifra: **«20 adaptadores sin ensayo de camino del dinero propio»**.

🥇 **Y la frase que de verdad acota un encargo no estaba en ninguna cota: la lleva publicada el propio
repositorio en el cuarto canal**, `docs/architecture/ADAPTER_STATUS.md`:
***«Maturity: library / sandbox-tested with mocks — not supplier-certified in CI»***, con **12 celdas
`TCK verified`** y **2 `Pending`**. **Ninguno de los 27 está certificado contra el proveedor real.**
🔑 **Cuatro pasadas discutieron recuentos de adaptadores mientras el alcance del trabajo estaba
escrito, en inglés, en un fichero que nadie había abierto.**

---

## Las cotas, una por una

### `119-P1` — ⇒ ❌ **REFUTADA en 0 de 17** (cota `≥ 12 de 17 sin NI UN test`)

Ver arriba. **La refutación ES el hallazgo de la pasada.** Los seis controles del operador pasaron en
los dos sentidos antes de leer un dato (`sabre` en una cadena, `Travelport+` con el sufijo,
`expedia-rapid` con guion bajo; y los negativos: un nombre inventado, `beds24` dentro de `cloudbeds`,
`mews` dentro de otra palabra).

### `119-P1a` — ⇒ ✅ **ACIERTO, 10 de 10** (cota `≥ 8`) — **pero el primer intento dio 7 y era MÍO**

🔴 **`119-D1`:** la v1 del instrumento buscó el kit de conformidad **por el NOMBRE DEL FICHERO**
(`money-path|tck`) y devolvió **7 de 10**, dejando fuera a `accelya`, `travelport` y `verteil`
—justo los tres que el scorecard SÍ cuenta—. **El TCK no se invoca desde un fichero central:
`runAdapterTck` se LLAMA DESDE EL TEST PROPIO de cada adaptador.** Con el canal correcto (**la
llamada**, no el nombre) son **10 de 10**. 🔑 **Familia exacta de `89-D5`: un instrumento más estrecho
que su cota devuelve un REFUTADO que no es del mundo sino del operador. Se publica la v1 y la v2.**

### `119-P1b` — ⇒ ✅ **ACIERTO, 17 de 17** (cota `≥ 1`)

La cota incómoda —*«la partición no será limpia»*— acertó **al máximo posible**. 📌 **Sellada por
sospecha y confirmada en su extremo: no hay UN adaptador fuera de los 10 con test, los hay TODOS.**

### `119-P2` — ⇒ ✅ **ACIERTO, 0 de 56** (cota `≤ 3`) · **560 peticiones**

**Ni uno de los 56 slugs que la 117 dejó sin concesión concede hoy.** De los 56, **45 no devolvieron
ningún fichero** en las 10 rutas y **11 devolvieron un manifiesto sin campo `license`**.
🔴 **Y la frase que el propio sobre obligó a escribir, que es la única honesta:** esto es **«ausente en
10 rutas»**, NO «sin concesión» — la 117 sondeó 62. **Con `Patrón 219` encima, las 10 son 5 para un
repositorio *main-only*.** 🔑 **La tesis de la 118 —*«una ausencia de concesión es un ESTADO, no una
propiedad»*— queda matizada con número: el estado es PEGAJOSO, y el caso de `flyai` que la inspiró no
fue una conversión sino un hermano.**

### `119-P2a` — ⇒ ✅ **ACIERTO, 8 de 56** (cota `≥ 1`) — 🔴 **y el acierto REFUTA A SU PROPIO OPERADOR**

El operador sellado era `<nombre-del-repo> in:name`. Dio 8. **Leídos uno a uno, no son hermanos: son
HOMÓNIMOS.** El caso que lo dice todo: **`aisstream/example` → `golang/example`, 2987★.**

🔑 **El discriminador era gratis y estaba dentro de la propia medida: el NÚMERO DE HOMÓNIMOS.**
`example` tiene **27**, `gate-check` 15, `fds` 11, `travel-agent` 8 — nombres genéricos.
`transitous` tiene **1** y `ATIS_dataset` **3** — específicos, y son los dos únicos parentescos
plausibles. 🔴 **De haber publicado la cota sin leer las filas, esta KB habría escrito que el hermano
de un repositorio de datos AIS es `golang/example`.** **Es la familia de los cinco defectos de la 118:
una cadena que parece otra.** ⇒ nominación 3 para la 120: convertir el umbral en operador.

### `119-P3` — ⇒ ✅ **ACIERTO, 5 de 10** (cota `≥ 1`) — **y la razón es MÁS GRANDE que la cota**

La cota esperaba que la lista cerrada de 16 familias fallara en **alguna concesión real**, tercera
pasada seguida tras `117-D4` (licencia a medida) y `118-D4` (`CC0`). **Falló en 5 de los 10 cuerpos
comparados — y no en licencias exóticas, sino en LAS MÁS COMUNES DEL MUNDO.**

| Cuerpo leído | Lector ABIERTO | Lista CERRADA de 16 |
|---|---|---|
| `haxtheweb/open-apis` · `udondan/transitous` | **Apache-2.0** | **`None`** |
| `golang/example` | **BSD-3-Clause** | **`None`** |
| `phaticusthiccy/Open-APIs` · `rizxyu/Open-APIs` | **`GNU`** (campo `license` del manifiesto) | **`None`** |

🔑 **El mecanismo, y es el hallazgo: la lista cerrada busca el IDENTIFICADOR SPDX (`Apache-2.0`,
`BSD-3-Clause`) dentro del cuerpo, pero un fichero de licencia contiene el TEXTO de la licencia, no su
identificador.** El fichero Apache dice *«Apache License / Version 2.0, January 2004»* y **nunca** la
cadena `Apache-2.0`; el BSD dice *«Redistribution and use in source and binary forms…»* y **nunca**
`BSD-3-Clause`. 🔴 **Cualquier pasada de esta KB que haya usado la lista de identificadores sobre
CUERPOS habría archivado Apache-2.0 y BSD-3-Clause planos como desconocidos — y en dirección
RESTRICTIVA, que es la que hace descartar material usable.** 📌 **Explica además el sesgo hacia
`UNKNOWN` sin necesidad de culpar a la red.**
**Y el caso `GNU`:** dos manifiestos declaran `"license": "GNU"`, que **no es un identificador SPDX**;
la API lo archiva como `GPL-3.0`. **El lector abierto lo devuelve literal, que es lo correcto: es lo
que el proyecto dijo.**

### `119-P3a` — ⇒ ✅ **ACIERTO** · el lector ya **nunca** devuelve `None`

**Once controles, todos pasados antes de usarlo:** `VACÍO` (0 B y sólo-espacios) **distinguible** de
`FAMILIA DESCONOCIDA` —lo que la cota exigía explícitamente—, `UNLICENSED` ≠ `Unlicense` (`117-D1`),
`CC0` nombrado (**`118-D4` cerrado**), la licencia a medida de `117-D4` cae en `FAMILIA DESCONOCIDA`
**con sus primeros 200 B al lado**, `transmit`/`limited`/`permitted` **no** producen `MIT`
(`118-D3`), y **se añadieron ES y PT** (`PROPIETARIO`, `TODOS LOS DERECHOS RESERVADOS`,
`Licença Pública Geral`). ⇒ **la nominación 4 de la 118 se CIERRA.**

### `119-P4` — ⇒ ❌ **REFUTADA** (cota: `0` repositorios) — **y se lee con cuidado: la cota tenía dos mitades**

Existen, con la concesión **leída del fichero**: [`oneglanse/oneglanse`](https://github.com/oneglanse/oneglanse)
(MIT, **287★**), [`ansvisor/ansvisor`](https://github.com/ansvisor/ansvisor) (MIT, **288★**, empujado
**el mismo día de esta pasada a las 21:34 UTC**, titular **`Empler AI Inc.`**) y
[`nibzard/llm-answer-watcher`](https://github.com/nibzard/llm-answer-watcher) (MIT, 10★).

🔑 **La primera mitad cae; la segunda SOBREVIVE: los tres miden MENCIÓN y CITA, ninguno mide
REFERRALS.** Y **ninguno es de travel**. ⇒ **el entregable no es construir el medidor: es instanciarlo
para hotel/OTA y cruzar los dominios citados con el log de referrers** (`Receta P119-2`).
📌 **`Patrón 89-3` (firma de RENOMBRADO) se reproduce en `travel` por primera vez:** el buscador daba
`aryamantodkar/oneglanse` (**raw 200**, **búsqueda 422**) y el canónico es `oneglanse/oneglanse`.
**Copiar la URL del buscador habría publicado un dueño que ya no existe.**

### `119-P5` — ⇒ ✅ **ACIERTO, 12 de 20 = 60,0 %** (cota `≥ 10`) — 🔴 **y el acierto se cae al desglosarlo**

`Patrón 192` puesto a prueba **fuera de la muestra que lo produjo**, con los siete tokens de objeto
sellados de antemano. Los dos controles del canal pasaron (positivo 1, negativo 0).

🔴 **Pero 10 de los 12 recuperados llevan el token EN EL NOMBRE del repositorio.** `eudi` recuperó
**10** y los **10** se llaman `eudi-*`. **El recall sin casamiento de nombre es 2 de 20 = 10 %**
(`a-sit-plus/wallet-relying-party` y `procivis/one-core`). ⇒ `Patrón 217`: **antes de atribuirle a la
API recuperación semántica, réstale los aciertos en que el token es subcadena del nombre.**
🔑 **`Patrón 192` sobrevive con un enunciado más estrecho y más útil: lo que separa a una aguja buena
de una mala no es «ser nombre de objeto», es APARECER EN LOS NOMBRES — y eso se comprueba gratis
antes de gastar la consulta.**

### `119-P5a` — ⇒ ✅ **ACIERTO, 8** (cota `≥ 1`) — **y aquí está el hallazgo que cierra ocho pasadas**

Los **8** que ningún token de identidad recuperó son **todos del OTRO sentido de `wallet`**:
`passkit`, `php-pkpass`, `passlet`, `fosswallet`, `passes-android` — **contenedores de pases de
Apple/Google Wallet, no carteras de identidad digital.**

**Fuera del sello y declarado como tal** (no puntúa): **un solo token, `pkpass`, recupera 5 de los 8.**
**Recall combinado de los dos sentidos: 17 de 20 = 85 %**, frente al 60 % de un sentido y al 0 % de la
palabra genérica. **Siguen sin recuperar 3.** ⇒ `Patrón 218`: **antes de medir el recall de un
estrato, comprobar que el estrato es UNO.**

### `119-P6` — ⇒ ✅ **ACIERTO** · **`119-P6a` ⇒ ✅ ACIERTO con cifra**

**No existe publicación abierta y autoritativa del subconjunto `ASM`**, y los dos repositorios que lo
tocan **lo declaran ellos mismos**: `skhrvg/iata-ssim` (MIT, 3★) lo tiene como *«planned»*; `adamf/jetway`
(MIT, 21★ — **el mismo que auditó la 118**) dice que **las especificaciones son de pago y no se
compraron**. **Precio:** SSIM **36.ª edición** (vigente **1-mar-2026 → 28-feb-2027**), **USD 1.256,00**
impreso (`IATA9179-36`) y **USD 1.055,00** digital (`IATA6179-36`), esta última coincidente con el
IATA Store. ⚠️ **Procedencia declarada: el precio viene de RESULTADOS DE BÚSQUEDA que citan el
catálogo — `www.labeline.com` está BLOQUEADO en esta sesión y su página NO se leyó.**

🥇 **El hallazgo barato: tres fuentes públicas dan tres capítulos distintos para `ASM`** — IATA, cap. 4;
OAG, cap. 7; la documentación de los parsers, cap. 5. 🔑 **No se puede ni localizar la especificación
sin comprar el manual.** ⇒ la nominación 2 de la 118 se **CIERRA** con precio, edición y vigencia.

---

## Cinco defectos, los cinco míos, y cuatro los imprimió un control antes de publicar un número

| id | Qué | Por qué importa |
|---|---|---|
| **`119-D1`** | el operador de cobertura buscó el kit de conformidad **por el NOMBRE del fichero** y dio **7 de 10** | **`runAdapterTck` se llama desde el test PROPIO de cada adaptador.** Con el canal correcto, 10 de 10. **Familia de `89-D5`: un REFUTADO del operador, no del mundo** |
| **`119-D2`** | sondeé `main` **y** `master` como dos rutas independientes | 🔴 **`master` es ALIAS ASIMÉTRICO de `main`.** De 21 cuerpos, **11 eran ficheros distintos y 10 estaban contados dos veces.** Lo imprimió un `git ls-remote --heads` de control ⇒ `Patrón 219` |
| **`119-D3`** | la corrida completa de `119-P2a` **perdió su stdout** (fichero de 0 B) tras sondear los 56 | **El recuento sobrevivió porque el progreso iba a stderr.** Se re-sondearon **sólo los 8**. 🔑 **Un instrumento que sólo escribe al final puede perder una hora de red** |
| **`119-D4`** | mi comprobación de «cero borrados» era **O(n²)** | Sobre `intel/market.md` (**25.700 líneas**) tardó **más que todas las sondas de red juntas**. **El control era correcto y el coste, absurdo.** Rehecho con conjuntos |
| **`119-D5`** | 🔴 **mi propia PUERTA suspendió contenido legítimo, y las 4 marcas eran PREVIAS a esta pasada** | **`118-D5` reproducido sobre mi gate.** Tres «filas de plantilla» eran **filas-etiqueta de tablas TRANSPUESTAS** (`\| Licencia \| ninguna \| MIT \|`) y dos «slugs de ejemplo» eran **celdas de prosa que describen un operador** (`118-D7`). **Criterios corregidos —una cabecera sólo es dato si es la PRIMERA de su tabla; un slug sólo es dato si es DESTINO DE ENLACE— con control positivo y negativo. No se tocó una línea de contenido** |

🔑 **`D1` y `D5` son la misma lección en los dos sentidos: `D1` me hizo ACUSAR a un repositorio con un
operador estrecho; `D5` me hizo ACUSAR a mi propio contenido con un criterio estrecho. En ambos, el
instrumento estaba mal y el dato bien.**

### `119-M1`, `119-M2`, `119-M3` — las tres medidas que NO se sellaron como cotas, y se dice por qué

- **`119-M1`:** el estrato `wallet` **no es «0 de 17»: tiene 20 slugs en 57 filas.** **17 era el
  denominador de la 114 y nadie lo volvió a contar en ocho pasadas.** 🔑 **«Sin medir» no es «no
  medible»: esta mitad costaba una regex y cero red, y se declaró pendiente ocho veces.**
- **`119-M2`:** la lista cerrada falla en los dos cuerpos que ya la rompieron, **reproducido al sellar**.
- **`119-M3`:** **puntero regional con desfase CERO — racha honesta 19.** Publicado para la 120:
  **562 · 4544 · 9472 · 13892 · 18783**.
- 🔧 **Y una corrección menor de la 118, que conviene hacer porque la 118 la escribió como ley:** dijo
  que el falso positivo de la subcadena `### EMEA` *«crece DOS por pasada que escribe prosa, es
  medible y es monótono»*. **Esta pasada escribió prosa en las cuatro regiones y creció UNO (21 → 22).**
  📌 **Crece, pero no de dos en dos. Una tendencia de tres puntos no es una ley.**

---

## Lo que esta pasada deja medido para la siguiente

- ✅ **`Patrón 216`: «sin test» y «sin ensayo del camino del dinero» son predicados distintos; restar
  dos cifras sin nombrar su predicado produce un número con la forma correcta y el sentido falso.**
  **`Receta P119-1` corrige a `Receta P118-2`. La nominación 1 de la 118 se CIERRA.**
- ✅ **`Patrón 217` y `Patrón 218`: el estrato `wallet` eran DOS estratos, y el recall «semántico» de
  la API es casamiento de nombre.** **La nominación 6 de la 118 se CIERRA tras ocho pasadas.**
- ✅ **`Patrón 219`: `master` es alias asimétrico de `main`.** 🔴 **El denominador de rutas de esta KB
  lleva 119 pasadas inflado; el tamaño de la inflación NO se midió aquí y es la nominación 1 de la 120.**
- ✅ **`Receta P119-2`: la capa de visibilidad existe en MIT; lo que falta es el cruce con referrers.**
  **La nominación 5 de la 118 se CIERRA.**
- ✅ **El lector de concesiones ya no devuelve `None` nunca, y ES Y PT entran en la lista.**
  **La nominación 4 de la 118 se CIERRA.**
- ✅ **`ASM` tiene precio (USD 1.256 / 1.055), edición y vigencia. La nominación 2 de la 118 se CIERRA.**
- 🔴 **La nominación 2 de la 117 (canal `package.json` sobre los 1979 slugs) NO se intentó, CUARTA
  pasada, y se declaró en el sello. Sigue viva.** 📌 **Esta pasada le añade una tasa base que medir: 11
  de 56 manifiestos sin campo `license`.**
- 🔴 **Los dominios bloqueados ya no se publican como impresión: `curl` da `000` y el proxy imprime
  `connect_rejected, HTTP 403 — this session's network settings don't allow this host`** para
  `*.europa.eu` (**16.ª**), `camara.leg.br`, `senado.leg.br`, `www.phocuswright.com` (**9.ª**) y ahora
  `www.labeline.com`. 🔑 **«No responde» y «esta sesión lo tiene prohibido» se escribían igual en
  dieciocho pasadas y no son lo mismo.**
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA SÉPTIMA pasada sin concesión.**
- ⚠️ **La 119 comparte fecha con la 117 y la 118 (las tres `2026-12-29`) y el commit de cierre cayó ya
  en `2026-12-30` UTC. Los bloques conservan la fecha de la pasada; el discriminante fiable es el
  NÚMERO DE PASADA y el commit, nunca el `updated:` del frontmatter.**

**El sello de esta pasada NO fue anotado:** `git diff` sobre `compose/predictions_pasada119.md` entre
su commit (**`28737ea`**) y el árbol sale **vacío**, y lo mismo la **etapa 2**
(`compose/pasada119_diez_sellados.json`, commit **`a55566f`**, cerrado **antes** de abrir un solo
fichero de test). Ambas cosas las verificó `pasada119_puerta.py` antes de este marcador, junto con
**cero borrados en los ocho ficheros de contenido**, **cuatro bloques regionales**, **una sola
`## Opportunities by region`**, **cero `### Global`** y **cero filas de plantilla o de ejemplo
publicadas como dato**.
