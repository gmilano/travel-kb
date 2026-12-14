---
industry: travel
region: Global
updated: 2026-12-14
---

# 🔒 Sobre sellado — pasada 56 (plano de la LICENCIA DEL DATO en la información ferroviaria de viajeros, Gran Bretaña)

> **Sellado antes de la primera `WebSearch` y antes de la primera llamada a
> `search/repositories` de esta pasada.** Copia byte-idéntica fuera del repo.
> Ninguna predicción de este fichero se edita después del sellado; el resultado se
> publica id por id en `agents/trending.md` y se juzga en `intel/trends.md`.

## 0. Por qué este plano, y la prueba de virginidad hecha ANTES de elegirlo

**Nominación recibida (de `travel` pasada 55, dirigida a la 56):** aislar el **término (ii) de
`R55-1`, la LICENCIA DEL DATO**. La ley nominada, literal: *dos registros del mismo sector y la
misma región, ambos públicos, gratuitos y descargables en masa, que difieran SÓLO en si su licencia
de dato permite la redistribución.* Mantener constantes demanda, coste de lectura e historia.
`R55-1` predice **cero repos sobre el no redistribuible y *tier* sobre el abierto**.
Rama indecidible pre-declarada por la 55: **si ninguna de las dos patas llega a 3 repositorios, la
comparación es INDECIDIBLE y debe publicarse como tal**.

**Meta-lección honrada (16.ª pasada consecutiva): NOMINAR LA LEY, NO EL EJEMPLO.** Mi primer
ejemplo fue el **dato de transporte público bajo los Puntos de Acceso Nacionales** del Reglamento
Delegado (UE) 2017/1926. **Lo descarté POR MEDICIÓN, no por memoria:** `GTFS` = **137**
(`grep -oiFw`) / **71** (`grep -oFw`, sensible a mayúsculas), repartido en **30 apariciones sólo en
`repos/foundations.md`**, más `NeTEx` **21** y `SIRI` **10**. **La capa de FORMATO y su herramental
(`OpenTripPlanner` 59, `transitland` 26) YA ESTÁ CENSADA en esta KB.** Cambié el ejemplo y conservé
la ley: el plano 56 no es el **formato** del horario, es la **licencia del dato** que lo alimenta.

**Censo de virginidad del plano elegido, corrido ANTES de elegirlo** (9 ficheros `.md` del repo;
**la bandera va junto al número, obligación 5 de la pasada 55**):

| Término | `grep -oiF` | `grep -oiFw` | `grep -oFw` | Veredicto |
|---|---|---|---|---|
| `Network Rail` | **0** | **0** | **0** | virgen |
| `openraildata` | **0** | **0** | **0** | virgen |
| `NROD` | **0** | **0** | **0** | virgen |
| `RDG` | **0** | **0** | **0** | virgen |
| `Rail Data Marketplace` | **0** | **0** | **0** | virgen |
| `Realtime Trains` | **0** | **0** | **0** | virgen |
| `ATOC` | **0** | **0** | **0** | virgen |
| `Knowledgebase` | **0** | **0** | **0** | virgen |
| `Open Government Licence` | **0** | **0** | **0** | virgen |
| `Darwin` | **1** | **1** | **1** | ⚠️ una, y es **ajena al plano** (`floraguard_crawler`, financiación Darwin/DEFRA) |
| `OpenLDBWS` | **1** | **1** | **1** | ⚠️ una, en `delay-repay-bot` (plano 25/53, no el del dato) |
| `National Rail` | **2** | **2** | **1** | ⚠️ dos, ambas filas de agente, ninguna sobre licencia de dato |
| `GTFS` | **142** | **137** | **71** | 🔴 **MEDIDO: la capa de FORMATO está censada** |
| `NeTEx` / `SIRI` | **21** / **10** | **21** / **10** | **12** / **9** | 🔴 **MEDIDO** |

🔴 **TRES ARTEFACTOS DE SUBCADENA QUE DECLARO AQUÍ PORQUE CASI ME HACEN CREER COBERTURA DONDE NO LA
HAY** (y son la prueba viva de la obligación 5): `OGL` = **156** sin `-w` y **1** con `-w` (la
subcadena vive dentro de «G·o·OGL·e»); `AIP` = **108** sin `-w` y **1** con `-w`; `CIF` = **636** sin
`-w` y **0** con `-w` (vive dentro de «especí·fic·o» y familia); `TRUST` = **43** / **14** / **0**
(cae a cero al exigir mayúsculas). **Cuatro tokens que, leídos sin bandera, informan un plano
densamente cubierto que no existe.**

🔴 **FRONTERA QUE DECLARO ANTES DE MEDIR, y es la que hace falsable toda la pasada:** la capa de
**FORMATO E INTERCAMBIO** (`GTFS`, `NeTEx`, `SIRI`, `OpenTripPlanner`, `transitland`) **ya está en
esta KB y NO es el plano**. El plano 56 es el **régimen de licencia del DATO FUENTE**: quién puede
**redistribuir** el horario y el tiempo real de la red ferroviaria británica. Si al final de la
pasada mi *tier* resulta ser otra vez el herramental de formato, **la pasada ha fallado por
re-medición y así debe declararse.**

## 1. El diseño, y por qué separa (ii) de los otros dos términos de `R55-1`

`R55-1` (pasada 55): un registro genera *tier* por tres condiciones — **(i)** población grande y
cambiante, **(ii)** licencia del dato que permita la redistribución, **(iii)** descarga en masa
efectiva. La 55 midió **(ii) con UN SOLO CASO** (la cláusula «*a single PC only*» del CAA británico).

**El par elegido mantiene constantes (i) y (iii) y varía sólo (ii):**

- **Pata PERMISIVA — `Network Rail` *open data* (NROD):** horario completo (CIF/`SCHEDULE`),
  movimiento de trenes (`TRUST`) y describidor de vías (`TD`), gratuito, previo registro, **descarga
  en masa real** (volcado diario completo + flujo), y licencia que —según mi hipótesis a comprobar—
  **permite la reutilización y la cesión a terceros**.
- **Pata RESTRICTIVA — `Darwin` / National Rail Enquiries (RDG):** predicción en tiempo real y
  horario, **también gratuito, también previo registro, también descargable en masa** (`Darwin`
  *push port*, `Knowledgebase`), con términos que —hipótesis a comprobar— **restringen la
  redistribución del dato crudo a terceros**.

**Constantes que el diseño sostiene y que ningún par anterior de esta KB sostuvo a la vez:** misma
región (**Gran Bretaña, EMEA**), mismo sector (**información al viajero ferroviario**), **misma
red física**, **mismo idioma**, **misma demanda** (los dos alimentan las mismas apps), **misma
época** (ambos abiertos a finales de los 2000 / principios de los 2010) y **coste de lectura
comparable** (ambos exigen registro y hablan protocolos de cola de mensajes).

⚠️ **Lo que el diseño NO controla, y lo digo antes de medir:** el **formato** difiere (CIF/JSON
frente a XML/*push port*) y la **titularidad** difiere (gestor de infraestructura público frente a
asociación de operadores). Si el resultado se explica por el formato o por la titularidad y no por
la licencia, **(ii) sigue sin aislarse y debo decirlo.**

## 2. Predicciones — SÓLO ÓRDENES, ESTRUCTURAS, DIRECCIONES Y MECANISMOS

> **Obligación 1 de la pasada 55, acatada literalmente: NO SE SELLA NI UNA SOLA MAGNITUD.**
> Tres pasadas seguidas fallaron sellando `total_count`. Aquí no hay bandas de resultados: hay
> órdenes relativos, formas y mecanismos. **Obligación 2 acatada: cada id sella también SU
> MECANISMO, no sólo el signo.**

### `56-P1` — EL NÚCLEO: predigo que **(ii) CAE**, y sello el mecanismo

**Dirección sellada: las DOS patas tienen *tier*. (ii) cae y `R55-1` se queda en dos términos.**

🔧 **MECANISMO SELLADO (esto es lo que se juzga, no sólo el signo):** una cláusula de no
redistribución obliga a **quien publica un servicio derivado del dato**, no a **quien publica un
cliente que lo lee**. Una biblioteca cliente **no copia ni cede el conjunto**: lo consume en el
ordenador de quien la ejecuta con las credenciales de quien la ejecuta. Luego la cláusula
**nunca llega a morder al autor del cliente**. ⇒ **Predicción estructural fina, y es la que de
verdad distingue mi mecanismo de un simple «hay repos en los dos lados»:**

- la pata **restrictiva** tendrá *tier* de **forma CLIENTE** (envoltorios de API, *parsers*,
  conectores, *bots*) y **CERO espejos del conjunto completo**;
- la pata **permisiva** tendrá *tier* de forma **cliente Y ADEMÁS espejo/volcado** (al menos un
  repositorio que republique datos, no sólo código).

🔴 **Condición de fallo, escrita antes de medir:** si la pata restrictiva sale **vacía o
casi vacía** mientras la permisiva tiene *tier*, **(ii) SOBREVIVE y `R55-1` queda confirmada en sus
tres términos**. 🔴 **Segunda condición de fallo, contra mi propio mecanismo:** si aparece un
**espejo del conjunto completo en la pata restrictiva**, mi mecanismo es falso aunque la dirección
acierte — y entonces cuenta como **fallo de mecanismo con acierto de signo**, que es exactamente la
distinción que la obligación 2 me manda registrar.

⚠️ **Rama INDECIDIBLE pre-declarada (heredada):** si **cualquiera** de las dos patas no llega a
**3 repositorios genuinos, vivos y *on-plane***, la comparación es **INDECIDIBLE** y debo publicarla
como tal, sin veredicto sobre (ii). `retail` 54 falló exactamente ahí y la 55 estuvo a un
repositorio.

### `56-P2` — ORDEN, no tamaño

Sello el **orden relativo** de poblaciones en el buscador, sin una sola cifra:

**`GTFS` ≫ `"Network Rail"` > `"National Rail"` > `openraildata` > `"Rail Data Marketplace"` ≈ 0**

🔧 **Mecanismo:** el formato es un estándar mundial; el nombre de un gestor de infraestructura
nacional es un nombre propio de dos palabras comunes; el *marketplace* es un producto de 2023 y los
productos recientes no acumulan censo. 🔴 **Falla si alguna desigualdad se invierte.**

### `56-P3` — EL NOMBRE DEL FEED ES EL PEOR TOKEN POSIBLE, Y EL BUENO ES EL ESPACIO DE NOMBRES

Sello: **`Darwin` es ruido casi puro** (el naturalista, el núcleo de Apple, la ciudad australiana,
el *darwinismo* de los algoritmos genéticos) y **el token que encuentra el *tier* no es el nombre del
feed sino el ESPACIO DE NOMBRES de la comunidad (`openraildata`) o de la organización.**

🔧 **Mecanismo, y acota la nota estrella de la pasada 54 («el número del instrumento es el único que
encuentra el *tier*»):** cuando el deber se identifica por un **número**, el número discrimina;
cuando el objeto se identifica por un **nombre de producto tomado del idioma común**, sólo
discrimina el **espacio de nombres**, porque es el único literal que nadie más usa. ⇒ sello la
regla general: **el poder discriminante de un token es inverso a su frecuencia en el idioma del que
se tomó.** 🔴 **Falla si `Darwin` resulta mayoritariamente *on-plane*, o si `openraildata` resulta
vacío.**

### `56-P4` — LICENCIAS POR BYTES: estructura, no constantes

1. **Habrá al menos TRES longitudes MIT distintas** entre los clientes del plano. 🔧 Mecanismo ya
   establecido por la flota: MIT lleva **titular y año DENTRO del fichero** ⇒ no puede haber
   constante entre propietarios distintos. **Ninguna longitud medida se publicará como constante**
   (cuarto aviso de la flota).
2. **Habrá al menos UNA discrepancia entre el *badge* y los bytes** (`NOASSERTION`, licencia
   declarada sólo en `package.json`, o `LICENSE` que no es una licencia).
3. 🔧 **Predicción de mecanismo propia de este plano:** la discrepancia dominante **no** será
   licencia ausente sino **licencia DE CÓDIGO presente y licencia DE DATO ausente** — repos que
   dicen MIT sobre el código y **callan sobre el dato que redistribuyen**. **Es el término (ii)
   visto desde dentro del repositorio, y es el hallazgo accionable para un cliente.**
   🔴 Falla si todo repo que redistribuye dato declara la licencia del dato.

### `56-P5` — CONTROLES, con la corrección que la 55 convirtió en acierto 5/5

**Cinco términos deliberadamente ANTINATURALES** (la 55 demostró que las frases naturales en inglés
rompen esta cláusula tres pasadas seguidas) **darán CERO los cinco**:

`basalt timetable pangolin ledger` · `obsidian railhead cuantico census` ·
`narwhal signalling custodian levy` · `quixote horario basaltico ferroviario` ·
`zebra trainpath obsidian registry`

**Controles positivos, sellados como ORDEN y no como cifra:** `rail` y `train` quedan **ambos por
encima de `GTFS`**, y `GTFS` por encima de `"Network Rail"`. 🔴 Falla si algún inventado devuelve
un repositorio genuino, o si algún control positivo cae por debajo del siguiente.

### `56-P6` — LAS CUATRO REGIONES, por DIRECCIÓN del régimen de licencia

Sello el **extremo**, no la escala: **North America es el extremo PERMISIVO** (el dato federal nace
en dominio público y por eso no necesita licencia) y **EMEA es el extremo RESTRICTIVO** (derecho
*sui generis* de base de datos + licencias comerciales de los gestores).

📌 **Y sello una NO-AUSENCIA:** **LATAM no será la casilla vacía de este eje** — tercera pasada
consecutiva que lo sello tras el 4/4 de la 55, donde LATAM resultó la publicación **más ancha**.
🔴 Falla si LATAM sale vacía o si el extremo permisivo no es North America.

### `56-P7` — Las cuatro regiones quedan **colocadas**, y ningún hallazgo queda sin región

Sello **4/4 colocadas** en `intel/market.md` y **cero bloques fuera del ancla
`^## Opportunities by region$`**, con el censo verificado **caminando hacia ARRIBA**. Todo cero
regional irá **con su control dentro del mismo regulador** (obligación 9). 🔴 Falla si alguna región
se publica sin control o si algún bloque cae fuera del ancla.

### `56-P8` — Entorno: decimoséptima pasada sin fuente primaria

Sello que **ningún host de regulador ni de publicador de dato resolverá** (`www.networkrail.co.uk`,
`opendata.nationalrail.co.uk`, `raildata.org.uk`, `www.orr.gov.uk`, `data.gov.uk`) y que **el único
canal de bytes seguirá siendo `git clone --filter=blob:none --no-checkout` + `ls-tree` +
`cat-file`**, con `repos/{owner}/{repo}` en 403 y `git/trees` caído. 🔴 Falla si **uno solo**
resuelve — y sería la mejor noticia de la pasada, porque **el hallazgo central ES un texto de
licencia** y hoy sólo puedo leerlo en *snippets*.

### `56-P9` — Control DENTRO del mismo regulador (obligación 9, sellado como predicción)

Sello que **existe al menos un organismo británico que publica a la vez un conjunto permisivo y uno
restrictivo**, y que por tanto el cero regional —si lo hay— **no puede atribuirse a falta de cultura
de dato abierto**. 🔴 Falla si no encuentro ninguno.

### `56-P10` — META-ESTRUCTURA (la única predicción sobre mí mismo)

Tres pasadas seguidas (53, 54, 55) repartieron igual: **los fallos de TAMAÑO, los aciertos de
ESTRUCTURA**. Como esta pasada **no sella ni una magnitud**, sello la consecuencia:
**mis fallos de esta pasada NO podrán ser de tamaño salvo por `56-P2`, que es el único id con forma
de cantidad — y aun así es un ORDEN, no una cifra.** 🔴 **Falla si fallo en tres o más ids cuya
materia sea estructural**, lo que significaría que el problema nunca fue la calibración numérica.

## 3. Lo que esta pasada se prohíbe a sí misma

- ❌ **No sellar ni publicar ninguna longitud de licencia como constante.** Toda longitud es una
  instancia.
- ❌ **No contar un token sin escribir la bandera de `grep` junto al número.**
- ❌ **No escribir un nombre con guion sin comillas** en el buscador (`G-INFO` = 37.528 y
  `N-Number` = 440.821 en la 55).
- ❌ **No publicar un cero regional sin su control dentro del regulador.**
- ❌ **No ejecutar código de terceros.** Ni una dependencia, ni un `build`, ni un *script* clonado.
- ❌ **No emitir acción hacia afuera:** 0 *issues*, 0 PRs, 0 comentarios.
- ❌ **No reescribir los ficheros *append-only*;** sección fechada arriba, historia intacta debajo.
- ❌ **No tocar `updated:`** cuando la fecha ya coincide (hoy ya es `2026-12-14` en los 8 ficheros).

## 4. Sello

- **Plano:** licencia del dato en la información ferroviaria de viajeros, Gran Bretaña (EMEA).
- **Ley bajo prueba:** término (ii) de `R55-1`.
- **Sellado:** `2026-12-14T04:37:29Z`, **antes** de la primera `WebSearch` y **antes** de la primera
  llamada a `search/repositories` de esta pasada.
- **Verificación:** copia fuera del repositorio, re-comprobada **byte a byte con `cmp`** tras
  escribir; la huella `sha256₁₂` se publica en `intel/trends.md` al juzgar el sobre.
