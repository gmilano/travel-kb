#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion en los DOS `trending.md` (APPEND-ONLY, PREPEND de seccion fechada).
Convencion MEDIDA: la seccion nueva va justo ANTES del primer `## 20NN-NN-NN` existente.
🔴 `112-D6`: la serie de ruido se midio ANTES de escribir nada (artefacto 113_ruido_resultado).
🔴 `111-D6a`/`112-D7`: el id va en NEGRITA una sola vez, en `agents/trending.md`."""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUIDO = json.load(open("compose/pasada113_ruido_resultado.json", encoding="utf-8"))["id_publicado"]
assert RUIDO == 53, f"ABORTA: serie {RUIDO}, se esperaba 53"

AGENTS = """## 2026-12-29 — pasada 113: 🥇🥇🥇 **para un token corto y homónimo `search/repositories` no es un canal de descubrimiento: el estrato existe, esta KB ya lo publica, y NINGUNA de las cuatro configuraciones de consulta lo recupera**

**Serie de ruido #@RUIDO@**. Doce artefactos y programas con nombre propio del vertical, sondeados como
aguja desnuda: `NeTEx` `TransXChange` `EDIFACT` `GBFS` `OSDM` `SSIM` `VDS` `SSM` `NDC` `PADIS`
`OpenTravel` `CIN` (**358 fichas etiquetadas a mano**, 88 positivos de dominio, 24,6 %).
**4 de las 12 quedaron FUERA del denominador antes de medir** porque sus nombres están en el
vocabulario de admisión (`GBFS`, `NDC`, `NeTEx`, `TransXChange`): la mitad barata de la obligación
140 las cazó en su primera corrida, y se publican como **sombra**, sin puntuar.

🔑 **EL HALLAZGO, Y NO ES EL QUE SE SELLÓ.** El sobre preguntaba *cuántas agujas captan* y
predijo que captarían las que son un FORMATO DE FICHERO. **Las dos mitades cayeron en direcciones
opuestas:** de las 5 agujas-FORMATO limpias, **0 superan el 50 %**; la única que lo supera es
`OpenTravel`, **que se selló como PROGRAMA**. Y el confundido que el propio sobre declaró —el LARGO
del token, `Patrón 177`— **resulta ser el mecanismo**: clasifica **6 de 8** contra **2 de 8** del
criterio sellado, que queda **por debajo del azar**.

🥇🥇🥇 **Pero lo caro está en el RECALL, que la sonda no mide por construcción.** Esta KB **ya
publica 25 repositorios** cuyo nombre lleva el token de cuatro de estas agujas —`NDC` (11 slugs,
entre ellos `airtechzone/ndc-xml-172` y `damadov/iata-ndc-java-api`), `VDS` (4, entre ellos
`tsenger/vdstools` y `australian-passport-office/vds-nc-reader-library-android`), `SSIM` (7, entre
ellos `skhrvg/iata-ssim`) y `SSM` (3)— y **la aguja desnuda devuelve 0 de los 25.**
**Se probaron las cuatro configuraciones y fallan las cuatro:**

| Configuración | Recall sobre los 25 miembros que la KB ya publica |
|---|---|
| `q=<token>&sort=stars` (la desnuda) | **0 de 25** |
| `q=<token> in:name&sort=stars` | **0 de 25** |
| `q=<token>` sin `sort` (relevancia) | **1 de 15** medidos (`galuszkak/ndc-clearance`) |
| `q=<token> in:name` sin `sort` | **0 de 15** medidos |

🔑 **`in:name` no cambió NADA** (`total_count` sólo cayó un 3 % en `NDC`: 3998 → 3878). **El
mecanismo no es el alcance del match: es que los repositorios de dominio de este vertical tienen
0–5 estrellas y cualquier homónimo con 20 basta para sepultarlos en 30 fichas.** ⇒ `Patrón 185`.
📌 **Consecuencia operativa: los 25 se hallaron por OTRA ruta —un token VECINO del mismo estrato,
como `li0ard/vds` que entró por `emrtd` en la 112— y esa ruta es la que vale, no ésta.**

**Lo que SÍ trajo la sonda: 44 slugs nuevos con la concesión LEÍDA DEL FICHERO** (44 rutas por
repo, sin parar en el primer acierto), de los cuales **22 no conceden nada en 44 rutas**.

| Repo | Concesión LEÍDA | Stars | Último push | Qué es |
|------|-----------------|-------|-------------|--------|
| [AmadeusITGroup/Edison](https://github.com/AmadeusITGroup/Edison) | **MIT** | 32 | 2026-12-16 | Parser EDIFACT en Python con árbol sintáctico real, **publicado por un GDS** (Amadeus). La única fila de la aguja `EDIFACT` que es de viaje además de los ejemplos PNRGOV. |
| [mtransitapps/mtransit-for-android](https://github.com/mtransitapps/mtransit-for-android) | **Apache-2.0** | 45 | 2026-12-29 | App de transporte público multi-agencia (GTFS + GBFS) en producción en Canadá. |
| [UnionInternationalCheminsdeFer/OSDM-testing](https://github.com/UnionInternationalCheminsdeFer/OSDM-testing) | **Apache-2.0** | 4 | 2026-05-19 | Escenarios de prueba del equipo OSDM de la UIC. |
| [UnionInternationalCheminsdeFer/OSDM-Converter](https://github.com/UnionInternationalCheminsdeFer/OSDM-Converter) | **Apache-2.0** | 1 | 2026-12-15 | Convierte el formato tarifario antiguo al OSDM Offline. |
| [Price-Win/pricewin-skills-hub](https://github.com/Price-Win/pricewin-skills-hub) | **MIT-0** (🔴 corregida, ver abajo) | 2 | 2026-08-09 | Agent skills para búsqueda de hotel y comparación de precio de OTA (Agoda · Booking · Google Hotels). |
| [IamWarlock/opentravel-crm](https://github.com/IamWarlock/opentravel-crm) | **MIT** | 1 | 2026-12-08 | CRM y gestión para agencias de viaje y tour operadores. |
| [RhinogStudio/txc-suite](https://github.com/RhinogStudio/txc-suite) | **MIT** | 0 | 2026-12-22 | Herramientas de navegador para ver, validar y actualizar horarios TransXChange. |
| [bustimes/transxchange-parser](https://github.com/bustimes/transxchange-parser) | **MIT** | 5 | 2026-12-21 | Parser TransXChange del proyecto `bustimes.org`. |
| [mihira/opentravel-xml-api](https://github.com/mihira/opentravel-xml-api) | **MIT** | 5 | 2014-01-20 | API Python para generar mensajes OpenTravel XML. **Sin push desde 2014.** |
| [davispeixoto/PHP-OTA](https://github.com/davispeixoto/PHP-OTA) | **MIT** | 4 | 2015-05-22 | Implementación PHP de la especificación OTA. **Sin push desde 2015.** |

🔴 **Y DOS CORRECCIONES DE MI PROPIO LECTOR, LAS DOS EN DIRECCIÓN RESTRICTIVA** —el inverso exacto
de `Patrón 182`, que la 112 midió en dirección permisiva:
- **`marcplouhinec/opentravelmate` NO es GPL-3.0, es LGPL-3.0.** Publica `COPYING` (texto GPL) **y
  `COPYING.LESSER`** (LGPL-3.0, 7651 B, HTTP 200). 🔑 **`COPYING.LESSER` no estaba en mi barrido de
  22 nombres: el barrido completo es NECESARIO y NO SUFICIENTE —el límite real es la LISTA.**
  ⇒ `Patrón 187`.
- **`Price-Win/pricewin-skills-hub` NO es MIT, es MIT-0.** Su título dice literalmente *MIT No
  Attribution*. 🥇 **La API acertó y mi lector de fichero falló: PRIMER caso en esta KB en que el
  campo `license` gana al fichero.** ⇒ `Patrón 186`, y la lectura correcta de `Patrón 166` no es
  *«la API miente»* sino que **los dos canales fallan en sitios distintos**.

""".replace("@RUIDO@", str(RUIDO))

REPOS = """## 2026-12-29 — pasada 113: **el estrato de las NORMAS DE DISTRIBUCIÓN con nombre propio (`OSDM` de la UIC, `OpenTravel`/OTA, `TransXChange`, `EDIFACT`): 44 repositorios nuevos con la concesión leída, y 22 de ellos no conceden nada**

🥇🥇 **La 112 inventarió el CONTENEDOR del documento de viaje. Esta pasada inventaría la NORMA DE
DISTRIBUCIÓN: cómo se publica un horario, una tarifa y una disponibilidad.** Doce agujas de
artefacto, 358 fichas, 88 positivos de dominio y **44 filas nuevas con la concesión LEÍDA DEL
FICHERO** (44 rutas por repositorio, sin parar en el primer acierto).

**La capa ferroviaria europea tiene dueño, y es permisiva:** la **UIC** publica el modelo abierto
de venta y distribución **bajo Apache-2.0** —
[`UnionInternationalCheminsdeFer/OSDM`](https://github.com/UnionInternationalCheminsdeFer/OSDM)
(96★) más `OSDM-demo-app`, `OSDM-testing` y `OSDM-Converter`, **las cuatro Apache-2.0 leídas del
fichero**— y hay implementación de tercero:
[`mainmatter/reStations`](https://github.com/mainmatter/reStations) (Apache-2.0) sirve la API de
Places del OSDM sobre el padrón de estaciones de Trainline EU, y
[`MENTZSchweiz/ojp-osdm-calculator`](https://github.com/MENTZSchweiz/ojp-osdm-calculator) **une
OSDM con el OJP que la 110 inventarió** — 🔴 **y no concede nada en 44 rutas.**
🔑 **Es la primera vez que esta KB halla un organismo de norma del vertical que SÍ concede**, tras
`Patrón 173` (el emisor de la norma sin concesión) y los dos repos de la OACI de la 111 y 112.

**El estrato `TransXChange` es el más limpio que esta KB ha medido: 28 de 28 fichas son de
dominio (100,0 %)** — y es también el token más largo de las doce (12 caracteres). Aporta 15 filas
nuevas, entre ellas [`RhinogStudio/txc-suite`](https://github.com/RhinogStudio/txc-suite) (MIT),
[`HTenkanen/transx2gtfs`](https://github.com/HTenkanen/transx2gtfs) y
[`aclong/transx_to_linebyline`](https://github.com/aclong/transx_to_linebyline) (MIT).
📌 **Casi todo el estrato convierte TransXChange → GTFS: la norma nacional existe y el ecosistema
la trata como formato de entrada, no de trabajo.**

🔴 **LO QUE ESTE ESTRATO NO CONCEDE: 22 de los 44 repositorios nuevos no publican concesión en 44
rutas (2 ramas × 22 nombres).** Entre ellos **el sitio de publicación del propio OpenTravel**
([`OpenTravel/OTA-Publication-Site`](https://github.com/OpenTravel/OTA-Publication-Site)),
[`api-evangelist/opentravel-alliance`](https://github.com/api-evangelist/opentravel-alliance),
[`ciaranmccormick/transidate`](https://github.com/ciaranmccormick/transidate) (el único validador
que cubre **TransXChange y NeTEx a la vez**) y
[`EdiFabric/edifabric-examples-edifact`](https://github.com/EdiFabric/edifabric-examples-edifact),
que es el único sitio donde esta pasada vio **ejemplos de IATA PNRGOV**.
📌 **`Patrón 173`, quinta pasada: el emisor de la norma publica el esquema y no la licencia.**

**Y las dos aplicaciones terminadas del estrato vuelven a ser copyleft:**
[`bustimes/bustimes.org`](https://github.com/bustimes/bustimes.org) es **MPL-2.0** (149★) y
[`enroute-mobi/chouette-core`](https://github.com/enroute-mobi/chouette-core) es **AGPL-3.0**,
frente a los parsers y conversores, permisivos casi sin excepción. 🔑 **Cuarta capa consecutiva con
la misma forma** —tras los libros contables (pasada 15), los lectores de MRZ (111) y el contenedor
del pase (112)—: **el estudio compra la LIBRERÍA y construye el PRODUCTO.**

*(La serie de ruido de esta pasada es la `#@RUIDO@`, publicada en `agents/trending.md`.)*

""".replace("@RUIDO@", str(RUIDO))

for ruta, bloque in (("agents/trending.md", AGENTS), ("repos/trending.md", REPOS)):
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
