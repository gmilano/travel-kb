#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion en los DOS `trending.md` (APPEND-ONLY, PREPEND de seccion fechada).
Convencion MEDIDA: la seccion nueva va justo ANTES del primer `## 20NN-NN-NN` existente.
🔴 `112-D6`: la serie de ruido se midio ANTES de escribir nada (pasada114_ruido_resultado).
🔴 `111-D6a`/`112-D7`: el id va en NEGRITA una sola vez, en `agents/trending.md`."""
import json, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUIDO = json.load(open("compose/pasada114_ruido_resultado.json", encoding="utf-8"))["id_publicado"]
assert RUIDO == 54, f"ABORTA: serie {RUIDO}, se esperaba 54"

AGENTS = """## 2026-12-29 — pasada 114: 🥇🥇🥇 **el umbral `total_count ≤ 100` que la 113 ajustó con un 11 de 12 PIERDE contra «di siempre que no» por 3 de 10 en cuanto sale de su muestra — y un `total_count` bajo nunca dijo «esto es de viaje», dijo «este token es raro»**

**Serie de ruido #@RUIDO@**. Diez artefactos y programas del vertical **nunca sondeados**, con la
intersección contra las 40 agujas anteriores **comprobada en código e impresa antes de descargar
nada** (cardinal 0): `ONE Record` `DATEX` `IFOPT` `HAFAS` `ATPCO` `AIDX` `TOMP` `HTNG` `MDS` `VDV`
(**295 fichas etiquetadas a mano**, 75 positivos de dominio, 25,4 %).

🔑 **EL RESULTADO, Y LAS TRES COTAS CAYERON.** La 113 dejó nominado el umbral `total_count ≤ 100`
tras ajustarlo **en muestra** (11 de 12) y **no cobrarlo**. Medido fuera de muestra:

| Clasificador | En muestra (12 agujas de la 113) | **Fuera de muestra (10 de la 114)** |
|---|---|---|
| `total_count ≤ 100` | **11 de 12** | **5 de 10** |
| `largo ≥ 5` (`Patrón 177`) | 9 de 12 | **5 de 10** |
| **«ninguna capta» (clase mayoritaria)** | **10 de 12** | **8 de 10** |
| **Margen del umbral sobre la mayoritaria** | **+1** | **−3** |

🔴 **El 11 de 12 nunca valió 11: valía +1 sobre «di siempre que no», y eso la 113 no lo midió.**
Fuera de muestra el umbral **pierde por 3** y **empata con el criterio del largo que debía batir**.
⇒ `Patrón 190` y `Patrón 191`.

🥇🥇🥇 **Y EL MECANISMO, QUE ES LO QUE SE LLEVA AL SIGUIENTE ENCARGO.** Las **dos** agujas que
captan de verdad tienen el `total_count` **muy por encima** del umbral, y las **tres** que el umbral
eligió son homonimia pura:

| Aguja | `total_count` | Precisión de dominio | Qué devuelve de verdad |
|---|---|---|---|
| **`HAFAS`** | 232 | **30 de 30 = 100,0 %** | el ecosistema del motor de horarios de HaCon |
| **`VDV`** | 1012 | **18 de 30 = 60,0 %** | la familia de interfaces VDV 301/431/451/453/454/462 |
| `IFOPT` | **25** | 2 de 25 = 8,0 % | solvers de programación no lineal (`ethz-adrl/ifopt`, 872★) |
| `ATPCO` | **30** | 3 de 30 = 10,0 % | ATP Cookie, ATP Comic, ATPConstructions |
| `HTNG` | **64** | 4 de 30 = 13,3 % | apellidos vietnamitas (`htnguyen…`, `htnghia…`) |

🔑 **Un `total_count` bajo dice que el TOKEN ES RARO, no que pertenezca al vertical.** Rareza y
propiedad del dominio son variables independientes, y el umbral confundía la una con la otra.
📌 **`HAFAS` con 30 de 30 es la aguja más limpia que esta KB ha medido** — por encima de
`TransXChange` (28 de 28 sobre 28 devueltas) y de `OpenTravel` (23 de 30) — **y su `total_count` es
el doble del umbral que la habría descartado.**

**Lo que SÍ trajo la sonda: 62 slugs nuevos, 37 con la concesión LEÍDA DEL FICHERO** (27 nombres ×
2 ramas por repositorio, sin parar en el primer acierto) y **25 que no conceden nada en 54 rutas.**

| Repo | Concesión LEÍDA | Stars | Qué es |
|------|-----------------|-------|--------|
| [public-transport/hafas-client](https://github.com/public-transport/hafas-client) | **ISC** (727 B) | 374 | El cliente JavaScript de las APIs HAFAS. **La pieza central del estrato**: `db-hafas`, `vbb-hafas`, `oebb-hafas`, `nahsh-hafas` y `cached-hafas-client` cuelgan de él, **las seis ISC**. |
| [vas3k/home-assistant-berlin-transport](https://github.com/vas3k/home-assistant-berlin-transport) | **MIT** | 167 | Widget de transporte de Berlín (BVG/VBB) para Home Assistant. |
| [FahrplanDatenGarten/pyhafas](https://github.com/FahrplanDatenGarten/pyhafas) | **MIT** | 62 | Cliente **Python** de HAFAS — la contraparte del de JavaScript. |
| [matsim-org/pt2matsim](https://github.com/matsim-org/pt2matsim) | **GPL-2.0** | 63 | Convierte horarios de transporte público a red multimodal MATSim. |
| [OneBusAway/onebusaway-vdv-modules](https://github.com/OneBusAway/onebusaway-vdv-modules) | **Apache-2.0** | 15 | Librerías para datos de transporte conformes a VDV, del proyecto OneBusAway. |
| [OpenDataVBB/vdv-453-client](https://github.com/OpenDataVBB/vdv-453-client) | **ISC** | 8 | Suscripción a datos de transporte en tiempo real de una API **VDV 453/454**. |
| [OpenDataVBB/gtfs-rt-feed](https://github.com/OpenDataVBB/gtfs-rt-feed) | **ISC** | 6 | Casa VDV-454 en tiempo real contra GTFS Schedule y **emite GTFS-RT**. El puente entre la norma alemana y la norma global. |
| [geops/vdv2pg](https://github.com/geops/vdv2pg) | **MIT** | 5 | Vuelca datos **VDV 451** a PostgreSQL. |
| [OPENER-next/osm2vdv462](https://github.com/OPENER-next/osm2vdv462) | **MIT** | 5 | Pipeline de exportación **OSM → VDV 462**. |
| [user4223/ticket-decoder](https://github.com/user4223/ticket-decoder) | **GPL-3.0** | 34 | Decodifica el **código de barras del billete** a JSON (OpenCV + Aztec). Cierra por el lado alemán lo que `Patrón 178` abrió con el `.pkpass`. |
| [TOMP-WG/TOMP-API](https://github.com/TOMP-WG/TOMP-API) | **Apache-2.0** | 113 | La API **Transport Operator ↔ MaaS Provider**. Único positivo de su aguja en 30 fichas, y vale él solo. |
| [Zubia12/aidx-xml-to-json-converter](https://github.com/Zubia12/aidx-xml-to-json-converter) | **MIT** | 1 | Convierte **IATA AIDX** XML (vuelo aeroportuario) a JSON. Único positivo de su aguja. |
| [daedrics/atpco-api-sdk](https://github.com/daedrics/atpco-api-sdk) | **Apache-2.0** | 0 | Spring Boot starter para la **API de ATPCO**, el publicador de tarifas aéreas. |
| [justingarrick/htng-property-2009b-guestselfservice](https://github.com/justingarrick/htng-property-2009b-guestselfservice) | **Apache-2.0** | 5 | Implementación JAX-WS del paquete **Guest Self Service** de HTNG. La única fila con concesión de toda la aguja `HTNG`. |

🔴 **LA FILA MÁS CARA DE LA PASADA, Y VA EN LA DIRECCIÓN QUE ARRUINA UN ENCARGO:**
[`derhuerst/hafas-gtfs-rt-feed`](https://github.com/derhuerst/hafas-gtfs-rt-feed) (21★) publica
**`LICENSE-APACHE` (10 777 B, Apache-2.0)** — y su `LICENSE` de 385 B dice literalmente *«This
software is licensed under **License Zero Prosperity 3.0.0** and contributions are licensed under
Apache 2.0»*. **El núcleo es NO COMERCIAL** (*«use and share this software for noncommercial
purposes for free and to try this software for commercial purposes for thirty days»*,
`LICENSE-PROSPERITY.md`, 3056 B, HTTP 200). 🔑 **El fichero con el nombre permisivo es el
SECUNDARIO, y el restrictivo se llama `LICENSE-PROSPERITY.md`, que NO estaba en mis 27 nombres.**
La API dice `NOASSERTION`. ⇒ `Patrón 194`. **Lo salvó la detección de disyunción, no la lista.**

🔧 **Y dos formas de declaración que esta KB no tenía registradas, las dos halladas leyendo:**
- [`Artens/datex2xml`](https://github.com/Artens/datex2xml): su `LICENSE` de 2096 B **no es una
  licencia, es un paquete de metadatos Adobe XMP** (`<x:xmpmeta>`, `xapRights:Marked=True`). **Un
  fichero llamado `LICENSE` puede ser metadato de máquina.**
- [`derf/Travel-Status-DE-HAFAS`](https://github.com/derf/Travel-Status-DE-HAFAS): su `COPYING` de
  155 B es una **referencia a OTRO proyecto** — *«licensed under the same terms as Perl itself»*
  (es decir Artistic-1.0 **o** GPL-1.0-or-later). **La concesión no está en el repositorio: está en
  Perl.** ⇒ `Patrón 195`.

🔴 **`Patrón 173`, SEXTA pasada, y con DOS organismos de norma nuevos:** no conceden nada en 54
rutas **`HTNG/htng-express`, `HTNG/Lightweight-Messaging` y `HTNG/OpenAPI`** (los tres de la cuenta
oficial de **Hospitality Technology Next Generation**) ni **`VDVde/VDV301`, `VDVde/VDV463` y
`VDVde/VDV-435-IoM`** (los tres de la cuenta oficial del **VDV** alemán). 📌 **Y el contraste que
importa: la UIC SÍ concedió (OSDM, Apache-2.0, pasada 113) y `IATA-Cargo/ONE-Record` es MIT. El
vertical se divide en organismos que conceden y organismos que no, y ya hay dos de cada.**

"""

REPOS = """## 2026-12-29 — pasada 114: **el estrato HAFAS/VDV — el motor de horarios que mueve media Europa y la familia de interfaces del transporte alemán: 62 repositorios nuevos, 37 con la concesión leída, y el cliente central es ISC**

🥇🥇 **La 113 inventarió la NORMA DE DISTRIBUCIÓN. Esta pasada inventaría el MOTOR y la INTERFAZ:
quién sirve de verdad el horario que un planificador consulta.** Y lo hizo tropezando: la aguja
`HAFAS` entró en la sonda como control del umbral `total_count` —con 232 era de las que el umbral
descartaba— y devolvió **30 de 30 fichas de dominio, el 100,0 %**, la precisión más alta que esta
KB ha medido en 25 agujas sondeadas.

**La capa del horario europeo tiene un cliente de referencia y es ISC**, la licencia más permisiva
del segmento (BSD de dos cláusulas en la práctica):
[`public-transport/hafas-client`](https://github.com/public-transport/hafas-client) (374★, `license.md`
727 B leído) y **cinco clientes de operador colgando de él, los cinco ISC** —
[`db-hafas`](https://github.com/public-transport/db-hafas) (Deutsche Bahn, 81★),
[`vbb-hafas`](https://github.com/public-transport/vbb-hafas) (Berlín-Brandeburgo),
[`oebb-hafas`](https://github.com/derhuerst/oebb-hafas) (Austria),
[`nahsh-hafas`](https://github.com/public-transport/nahsh-hafas) (Schleswig-Holstein) y
[`cached-hafas-client`](https://github.com/public-transport/cached-hafas-client)— más
[`hafas-rest-api`](https://github.com/public-transport/hafas-rest-api) y
[`db-hafas-stations`](https://github.com/derhuerst/db-hafas-stations). 🔑 **Es el primer estrato de
esta KB donde el ecosistema entero comparte una licencia permisiva y un solo mantenedor de hecho.**
📌 **Consecuencia operativa inmediata: para un encargo de transporte público europeo no se parte de
cero ni de un GDS — se parte de `hafas-client` y se escribe el servidor MCP encima.**

**Y la contraparte Python existe y también es permisiva:**
[`FahrplanDatenGarten/pyhafas`](https://github.com/FahrplanDatenGarten/pyhafas) (MIT, 62★), con
[`FahrplanDatenGarten`](https://github.com/FahrplanDatenGarten/FahrplanDatenGarten) (MIT) al lado.

🥇 **El estrato `VDV` es el hallazgo estructural: la norma alemana del transporte tiene la pila
completa en abierto**, y ninguna de sus piezas estaba en esta KB.

| Interfaz | Qué especifica | Implementación leída |
|---|---|---|
| **VDV 301** (IBIS-IP) | el bus de datos **a bordo** del vehículo | [`iUltimateLP/ArduinoIBIS`](https://github.com/iUltimateLP/ArduinoIBIS) **MIT** · [`CatoLynx/pyIBISv2`](https://github.com/CatoLynx/pyIBISv2) *(sin concesión)* |
| **VDV 451/452** | el intercambio de **horario planificado** | [`geops/vdv2pg`](https://github.com/geops/vdv2pg) **MIT** · [`derhuerst/vdv-451-reader`](https://github.com/derhuerst/vdv-451-reader) **ISC** |
| **VDV 453/454** | el **tiempo real** (suscripción) | [`OpenDataVBB/vdv-453-client`](https://github.com/OpenDataVBB/vdv-453-client) **ISC** · [`OpenDataVBB/gtfs-rt-feed`](https://github.com/OpenDataVBB/gtfs-rt-feed) **ISC** |
| **VDV 462** | el **padrón de paradas** | [`OPENER-next/osm2vdv462`](https://github.com/OPENER-next/osm2vdv462) **MIT** |
| **VDV 736** | el **aviso al pasajero** (SIRI-SX) | [`sebastianknopf/vdv736gtfsrt`](https://github.com/sebastianknopf/vdv736gtfsrt) **Apache-2.0** |
| **VDV KA** | el **billete electrónico** | [`RWTH-i5-IDSG/ticketserver`](https://github.com/RWTH-i5-IDSG/ticketserver) *(Apache-2.0 según la API, **sin fichero de concesión en 54 rutas**)* |

🔑 **Dos de esas seis filas emiten GTFS-RT o leen GTFS: la norma nacional existe y el ecosistema la
trata como formato de ENTRADA, exactamente la forma que la 113 midió en `TransXChange`.**
⇒ confirma `Patrón 185` por su lado útil: **el estrato nacional es real, está en abierto, y su
salida canónica es la norma global.**

🔴 **LO QUE ESTE ESTRATO NO CONCEDE: 25 de los 62 repositorios nuevos no publican concesión en 54
rutas (2 ramas × 27 nombres, `COPYING.LESSER` incluido).** Entre ellos, **los tres repositorios de
la cuenta oficial del VDV** (`VDV301`, `VDV463`, `VDV-435-IoM`), **los tres de la cuenta oficial de
HTNG** (`htng-express`, `Lightweight-Messaging`, `OpenAPI`),
[`laidig/vdv-453-doc`](https://github.com/laidig/vdv-453-doc),
[`UlmApi/freeVDV421`](https://github.com/UlmApi/freeVDV421) y
[`prazska-integrovana-doprava/VDV301CZ`](https://github.com/prazska-integrovana-doprava/VDV301CZ).
📌 **`Patrón 173` llega a su SEXTA pasada con dos emisores más, y el patrón ya tiene su excepción
medida: UIC (Apache-2.0) e IATA-Cargo (MIT) sí conceden.**

🔧 **Y una refutación propia que conviene leer antes de repetir el ejercicio:** la nominación 4 de
la 113 —re-barrer todo el corpus con `COPYING.LESSER`, *«la corrección con efecto legal más directo
de esta KB»*— se ejecutó sobre **85 de los 104 slugs que este corpus publica como `GPL-*`** y halló
**CERO**. `marcplouhinec/opentravelmate` era un **caso único, no una clase**. ⇒ `Patrón 196`.

*(La serie de ruido de esta pasada es la `#@RUIDO@`, publicada en `agents/trending.md`.)*

"""

for ruta, bloque in (("agents/trending.md", AGENTS.replace("@RUIDO@", str(RUIDO))),
                     ("repos/trending.md", REPOS.replace("@RUIDO@", str(RUIDO)))):
    txt = open(ruta, encoding="utf-8").read()
    lineas = txt.splitlines(keepends=True)
    idx = next((i for i, l in enumerate(lineas) if re.match(r'^## 20\d\d-\d\d-\d\d', l)), None)
    assert idx is not None, f"ABORTA: no hay seccion fechada previa en {ruta}"
    cabeceras_antes = re.findall(r'^## 20\d\d-\d\d-\d\d[^\n]*$', txt, re.M)
    lineas.insert(idx, bloque)
    open(ruta, "w", encoding="utf-8").write("".join(lineas))
    nuevo = open(ruta, encoding="utf-8").read()
    faltan = [c for c in cabeceras_antes if c not in nuevo]
    assert not faltan, f"ABORTA: {ruta} perdio {len(faltan)} cabeceras fechadas"
    print(f"  {ruta}: PREPEND en la linea {idx+1}; {len(cabeceras_antes)} cabeceras previas "
          f"conservadas, ahora {len(re.findall(r'^## 20..-..-..', nuevo, re.M))}")
print(f"=== serie de ruido #{RUIDO} publicada en NEGRITA solo en agents/trending.md")
