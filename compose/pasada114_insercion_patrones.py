#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND al EOF de `compose/patterns.md`. La serie de `## Patron N` es GLOBAL en travel:
la 113 cerro en 188, asi que la 114 abre en 189. Se comprueba contra el fichero, no de memoria."""
import os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUTA = "compose/patterns.md"
previo = open(RUTA, encoding="utf-8").read()
nums = sorted(int(x) for x in re.findall(r'^## Patr[oó]n (\d+)', previo, re.M))
assert nums[-1] == 188, f"ABORTA: el ultimo Patron publicado es {nums[-1]}, se esperaba 188"
print(f"=== ultimo Patron en el fichero: {nums[-1]} ({len(nums)} cabeceras) => la 114 abre en 189")

BLOQUE = """
## Patrón 189 — Una KB que documenta sus numeraciones abandonadas EN PROSA se las re-inyecta en cuanto un operador lee prosa

**Medido en `114-D1`, y el caso es literal.** El operador que calcula la serie de ruido buscaba el
lema con `[Ss]erie de ruido[^0-9#]{0,30}#?(\\d+)` — **treinta caracteres cualesquiera entre el lema y
el número, es decir PALABRAS** — y devolvió **238**, proponiendo publicar `#239`.

🔑 **Lo que capturaba de más es el aviso de que no se capture.** `intel/trends.md:20026` dice
*«`94-D3` 🔧 el máximo de la serie de ruido salió `#238` y es de una numeración ABANDONADA (pasada
77)»*. **El operador resucitó la numeración leyendo la frase que la declara muerta.**

```python
# MAL: admite palabras entre el lema y el numero
RE = re.compile(r'[Ss]erie de ruido[^0-9#]{0,30}#?(\\d+)')   # -> 102 lecturas, max 238

# BIEN: solo MARCADO entre el lema y el '#', nunca letras
RE = re.compile(r'[Ss]erie de ruido[\\s`*:,\\u2014-]{0,4}#(\\d+)')  # -> 88 lecturas, max 53
ABANDONADAS = {238}          # 94-D3, pasada 77
assert not (set(leidos) & ABANDONADAS)
assert serie == 54           # <- esto fue lo que lo atrapo
```

**La receta.** (1) Un operador que lee un corpus de prosa **tiene que distinguir la CITA del DATO**,
y la frontera barata es *prohibir letras entre el lema y el valor*. (2) Las numeraciones retiradas
se mantienen en una **lista en código**, no sólo en una nota en prosa. (3) 🔑 **Lo que lo cazó fue
una aserción sobre el valor esperado, no una revisión a ojo**: sin `assert serie == 54`, el `#239`
se publica y parece un dato.

---

## Patrón 190 — Un `total_count` bajo dice que el TOKEN ES RARO, no que pertenezca al vertical

**Medido fuera de muestra en `114-P1`, 10 agujas, 295 fichas.** Las **dos** agujas con precisión de
dominio > 50 % tienen `total_count` **muy por encima** del umbral; las **tres** que el umbral eligió
son homonimia pura.

| Aguja | `total_count` | Precisión | Qué devuelve de verdad |
|---|---|---|---|
| `HAFAS` | **232** | **100,0 %** | el ecosistema del motor de horarios de HaCon |
| `VDV` | **1012** | **60,0 %** | las interfaces VDV 301/451/453/454/462/736 |
| `IFOPT` | 25 | 8,0 % | solvers de programación no lineal (`ethz-adrl/ifopt`, 872★) |
| `ATPCO` | 30 | 10,0 % | ATP Cookie · ATP Comic · ATPConstructions |
| `HTNG` | 64 | 13,3 % | apellidos vietnamitas (`htnguyen…`, `htnghia…`) |

🔑 **Rareza y propiedad del dominio son variables independientes.** 📌 **Y el caso que lo prueba por
la punta cara: `HTNG` es una sigla AUTÉNTICA del vertical hotelero —Hospitality Technology Next
Generation— y devuelve 4 positivos en 30. Ser del dominio no basta; hay que ser MAYORITARIO en el
índice.** ⇒ la variable que predice no es la rareza ni el largo: es si **el vertical ha ganado el
token**, y eso no se lee de un contador.

---

## Patrón 191 — Antes de acreditar un clasificador, mídase la CLASE MAYORITARIA sobre el mismo conjunto

**El patrón más barato de esta pasada y el que más habría ahorrado.** La 113 publicó
`total_count ≤ 100` con **11 de 12** y lo dejó nominado como predictor. Nadie midió qué saca
*«di siempre que NO capta»* sobre esas mismas 12.

| Clasificador | En muestra (12) | Fuera de muestra (10) |
|---|---|---|
| `total_count ≤ 100` | 11 | **5** |
| `largo ≥ 5` | 9 | **5** |
| **clase mayoritaria** | **10** | **8** |
| **margen del umbral** | **+1** | **−3** |

🔑 **El 11 de 12 nunca valió 11: valía +1.** Con una tasa base de 21,7 % de agujas que captan, la
clase mayoritaria acierta ~78 % **por construcción**, así que *cualquier* cota del tipo «≥ 8 de 10»
se cumple sin predecir nada. **Por eso `114-P1a` se selló explícitamente como NO PUNTUABLE y la cota
que se cobró fue `114-P1c`: batir a la mayoritaria sobre el mismo conjunto.**

```python
# la linea que convierte un numero impresionante en un numero medido
mayoritaria = sum(1 for a in agujas if not capta_real(a))   # "di siempre que no"
assert aciertos_umbral > mayoritaria, "el umbral no bate a di-siempre-que-no"
```

---

## Patrón 192 — `Patrón 185` no era propiedad del CANAL, era propiedad del TOKEN

**Refutación de la nominación 2 de la 113, en la dirección contraria a la sellada.** La 113 midió el
recall de **4** agujas contra el corpus, halló **0 de 25** y concluyó que *«para un token corto y
homónimo `search/repositories` no es un canal de descubrimiento»*. Medido sobre las **25** agujas de
las pasadas 111 y 112:

| | |
|---|---|
| Recall agregado | **42 de 91 = 46,2 %** |
| Agujas con recall > 50 % | **6**: `mrz` **13/13** · `pkpass` **2/2** · `pix` **1/1** · `emrtd` 5/6 · `visa` 7/9 · `bcbp` 8/11 |
| Agujas con recall 0 y estrato NO vacío | 7: `wallet` **0/17** (el peor) · `ota` 0/4 · `tile` 0/3 · `crs` 0/1 |

🔑 **El canal recupera casi la mitad.** Las cuatro agujas de la 113 eran **todas cortas y
homónimas**; las seis que recuperan por encima del 50 % son **todas nombres de OBJETO del vertical**
(`mrz`, `pkpass`, `emrtd`, `bcbp`) y las que recuperan cero son **palabras genéricas** (`wallet`,
`tile`, `refund`). 📌 **Es `Patrón 180` otra vez —el nombre del objeto capta, el de la función no—
y no un hecho nuevo sobre la API.** ⇒ **antes de generalizar de 4 casos a un canal, mídase sobre el
conjunto entero: aquí el salto de 4 a 25 cambió la conclusión de 0 % a 46,2 %.**

---

## Patrón 193 — Un recall de 0 sobre un estrato VACÍO no es un recall

**9 de las 25 agujas de `114-P2` tienen estrato vacío en el corpus** (`availability`, `bsp`, `dtc`,
`gds`, `h3`, `inventory distribution`, `pci`, `rms`, `sca`, `spatial`): esta KB **no publica ningún
slug** cuyo nombre lleve ese token, así que la pregunta *«¿recuperó la aguja los miembros que la KB
publica?»* **no tiene denominador**.

```python
"recall": round(len(rec)/len(est), 4) if est else None,
"medible": bool(est),     # <- la columna que impide contar 0/0 como 0
```

🔑 **Contarlas como ceros habría dado 42 de 91 → 42 de 91 con 9 ceros falsos pegados**, y es la
lectura más probable de por qué la 113 llegó a *0 de 25*. **Una fracción con denominador 0 se
publica como NO MEDIBLE, nunca como 0 %** — un hueco informado es información; un 0 % inventado
parece una medida.

---

## Patrón 194 — El fichero de licencia con el nombre PERMISIVO puede ser el secundario

🔴 **El hallazgo con más consecuencia económica de la pasada.**
[`derhuerst/hafas-gtfs-rt-feed`](https://github.com/derhuerst/hafas-gtfs-rt-feed) (21★) publica:

| Fichero | Bytes | HTTP | Qué concede |
|---|---|---|---|
| `LICENSE-APACHE` | 10 777 | 200 | Apache-2.0 — **sólo las CONTRIBUCIONES** |
| `LICENSE` | 385 | 200 | el aviso: *«licensed under License Zero Prosperity 3.0.0 and contributions are licensed under Apache 2.0»* |
| `LICENSE-PROSPERITY.md` | 3 056 | 200 | **el NÚCLEO: uso no comercial gratis, prueba comercial de 30 días** |

**El campo `license` de la API dice `NOASSERTION`.** Un barrido que pare en el primer acierto, o que
ordene los nombres por familiaridad, **devuelve `Apache-2.0` y un estudio construye un entregable de
cliente sobre una licencia no comercial.**

**La receta.** (1) **No parar en el primer fichero**, y agrupar por familia (ya era `Patrón 182`).
(2) 🔑 **Cuando el barrido devuelva DOS familias, la que manda es la que nombra el `LICENSE` sin
sufijo, no la más permisiva** — aquí `LICENSE` es el índice y `LICENSE-APACHE` el anexo. (3) Añadir
`LICENSE-PROSPERITY.md`, `LICENSE-NC*`, `LICENSE-COMMERCIAL*` a la lista de nombres.
📌 **Lo salvó la detección de disyunción, no la lista: `LICENSE-PROSPERITY.md` no estaba en mis 27
nombres y sigue sin estarlo en el barrido que corrió.**

---

## Patrón 195 — Un `LICENSE` puede ser metadato de máquina, y un `COPYING` puede apuntar a OTRO proyecto

Dos formas de declaración halladas **leyendo** en esta pasada, ninguna registrada antes en esta KB:

- [`Artens/datex2xml`](https://github.com/Artens/datex2xml) — `LICENSE`, 2096 B: **un paquete de
  metadatos Adobe XMP** (`<?xpacket begin=''?>`, `<x:xmpmeta>`, `xapRights:Marked=True`). **No hay
  prosa, no hay concesión, no hay nada que clasificar: es RDF.**
- [`derf/Travel-Status-DE-HAFAS`](https://github.com/derf/Travel-Status-DE-HAFAS) — `COPYING`,
  155 B: *«All files in this distribution are licensed under the same terms as **Perl itself**»*.
  Es decir **Artistic-1.0 OR GPL-1.0-or-later**, pero eso **no está en el repositorio**: está en
  Perl. La API dice `NOASSERTION`.

🔑 **Las dos devuelven `DESCONOCIDA` en el clasificador, y las dos son clases DISTINTAS de
desconocido:** la primera no concede nada, la segunda concede **por referencia a un tercero**.
📌 **Para un estudio son respuestas opuestas** —una es un bloqueo, la otra es un dual permisivo
perfectamente usable— **y acaban en el mismo cubo.** Es la lección de `retail` `89` («el residuo no
es un problema de clasificación, es un problema de MEMBRESÍA») aplicada al revés: **aquí hace falta
una clase `CONCESIÓN POR REFERENCIA`, y resolverla cuesta saber qué concede el proyecto citado.**

---

## Patrón 196 — `COPYING.LESSER` era un caso único, no una clase: 0 de 85

**Nominación 4 de la 113, ejecutada y refutada.** `113-D3` halló que
`marcplouhinec/opentravelmate` publica `COPYING` (GPL) **y** `COPYING.LESSER` (LGPL-3.0) y se
nominó re-barrer el corpus entero como *«la corrección con efecto legal más directo de esta KB»*.

| | |
|---|---|
| Slugs publicados como `GPL-*` (ni AGPL, ni LGPL) | **104** |
| Leídos (≥ 1 fichero HTTP 200, 2 ramas × 7 nombres) | **85** |
| **Que resultan ser `LGPL-*`** | **0** |
| Cota sellada | ≥ 10 % de la muestra |

🔑 **El control positivo reprodujo la disyunción conocida byte a byte ANTES de leer los 104**
(`COPYING` 35 147 B → GPL-3.0 **y** `COPYING.LESSER` 7651 B → LGPL-3.0), así que **el cero no es del
lector.** ⇒ **ampliar la lista de nombres fue correcto y no rentó: el defecto era real y su clase
tiene un solo miembro.** 📌 **Una corrección verdadera no implica una clase que corregir, y
nominarla como clase sin medir el denominador cuesta una pasada.**

---

## Receta P114-1 — Agente de itinerario de transporte público europeo, sin copyleft y sin GDS

**El caso:** un cliente europeo quiere un asistente que responda *«¿cómo llego de A a B ahora?»* con
horario real, tiempo real e incidencias. La receta por defecto de esta KB —*«se parte de QloApps u
Odoo»*— **no aplica**: aquí el operador no da una plataforma, da una API normalizada.

```
[Consulta de horario y viaje]
    public-transport/hafas-client            ISC    374*   <- el cliente, la pieza central
    public-transport/db-hafas                ISC     81*   <- Deutsche Bahn
    derhuerst/oebb-hafas                     ISC     25*   <- OBB (Austria)
          |
[Cache, para que el agente no pague cada consulta]
    public-transport/cached-hafas-client     ISC     10*
          |
[Capa HTTP tipada -> de aqui a un servidor MCP hay un paso]
    public-transport/hafas-rest-api          ISC     26*
          |
[Tiempo real e incidencias, por la norma nacional]
    OpenDataVBB/vdv-453-client               ISC      8*   <- suscripcion VDV 453/454
    sebastianknopf/vdv736gtfsrt              Apache-2.0 3*  <- VDV 736 (SIRI-SX) -> GTFS-RT
          |
[Normalizacion de salida a la norma GLOBAL]
    OpenDataVBB/gtfs-rt-feed                 ISC      6*
          |
[Resolucion de entidad: la parada, antes de cualquier consulta]
    derhuerst/db-hafas-stations              ISC     16*
    OPENER-next/osm2vdv462                   MIT      5*   <- padron VDV 462 desde OSM
```

**Dónde se enchufa cada pieza, concretamente.** `hafas-rest-api` envuelve a `hafas-client` y publica
`/journeys`, `/departures` y `/stops`; el servidor MCP del agente declara **tres tools** que son esas
tres rutas, y `cached-hafas-client` se interpone **entre** el cliente y la API del operador para que
dos preguntas del usuario sobre el mismo trayecto no sean dos llamadas al operador.
`gtfs-rt-feed` corre **aparte**, como proceso, y deja un feed GTFS-Realtime que el agente consulta
para incidencias **sin** hablar VDV.

🔑 **Las ocho piezas del núcleo son ISC o MIT: cero copyleft, cero cláusula de red, y el binario del
agente queda limpio.** 🔴 **Las dos que NO entran, y por qué:**
- [`schildbach/public-transport-enabler`](https://github.com/schildbach/public-transport-enabler)
  (458★) cubre más proveedores — **y es GPL-3.0: contamina el binario.** Se mira como referencia de
  cobertura, no se enlaza.
- [`derhuerst/hafas-gtfs-rt-feed`](https://github.com/derhuerst/hafas-gtfs-rt-feed) (21★) hace
  exactamente lo que la capa de normalización necesita — **y su núcleo es Prosperity 3.0.0, NO
  COMERCIAL** (`Patrón 194`). Para un entregable de cliente se usa `OpenDataVBB/gtfs-rt-feed` (ISC),
  que es la alternativa real y está en la receta.

---

## Receta P114-2 — Conectar un operador a un agregador MaaS: el contrato ya está escrito

**El caso:** el cliente es un operador de transporte (o un agregador) y quiere aparecer en —o
consumir— una app de movilidad como servicio: planificar, reservar, viajar, pagar y dar soporte.

```
[El CONTRATO, que no hay que disenar]
    TOMP-WG/TOMP-API                 Apache-2.0  113*  <- Transport Operator <-> MaaS Provider
          |
[Lo que el operador ya expone, por detras del contrato]
    public-transport/hafas-client    ISC   <- horario y viaje
    OpenDataVBB/vdv-453-client       ISC   <- tiempo real
    OneBusAway/onebusaway-vdv-modules Apache-2.0 <- lectura VDV, con despliegues reales
          |
[El billete, si el encargo llega hasta el torno]
    user4223/ticket-decoder          GPL-3.0  34*  <- codigo de barras del billete -> JSON
    RWTH-i5-IDSG/ticketserver        Apache-2.0 segun la API, 🔴 SIN fichero de concesion
```

**Cómo se enchufa.** `TOMP-API` es una especificación OpenAPI: se genera el servidor desde ella y
cada endpoint se resuelve contra la fuente que el operador ya tiene (`hafas-client` para
`/plannings`, `vdv-453-client` para el estado del viaje). **El agente del agregador habla TOMP y no
sabe que por debajo hay HAFAS ni VDV** — que es exactamente para lo que existe el contrato.

🔴 **Dos avisos de licencia que deciden la arquitectura:**
- `user4223/ticket-decoder` es **GPL-3.0**: va como **proceso aparte** detrás de una frontera de
  red (un servicio que recibe la imagen y devuelve JSON), **no enlazado** en el binario del agente.
  Es la misma forma que esta KB ya recomendó para el lector de MRZ en la 111.
- `RWTH-i5-IDSG/ticketserver` es la única implementación abierta de **VDV KA** (el billete
  electrónico alemán) que esta pasada halló, y **no publica fichero de concesión en 54 rutas**. La
  API dice Apache-2.0; `Patrón 166` dice que eso es aserción de tercero. 📌 **Antes de ponerla en una
  propuesta hay que pedir la concesión por escrito al autor.**
"""
open(RUTA, "a", encoding="utf-8").write(BLOQUE)
nuevo = open(RUTA, encoding="utf-8").read()
assert nuevo.startswith(previo), "ABORTA: patterns.md no conserva su texto previo byte a byte"
nums2 = sorted(int(x) for x in re.findall(r'^## Patr[oó]n (\d+)', nuevo, re.M))
nuevos = [n for n in nums2 if n > 188]
assert nuevos == list(range(189, 197)), f"ABORTA: patrones nuevos {nuevos}"
print(f"  {RUTA}: APPEND al EOF, {len(previo.splitlines())} -> {len(nuevo.splitlines())} lineas; "
      f"patrones nuevos {nuevos[0]}-{nuevos[-1]} ({len(nuevos)}), 0 borradas")
