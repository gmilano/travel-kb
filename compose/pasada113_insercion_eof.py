#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND al EOF de `agents/top.md`, `repos/foundations.md` y `verticals/solutions.md`.
Convencion MEDIDA en la 112: estos tres ficheros APPENDEAN AL FINAL, no prependean.
🔴 Ni una fila de cabecera ni de ejemplo como dato: toda fila lleva slug real, concesion LEIDA
   del fichero, estrellas y `pushed_at` de `search/repositories`."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TOP = """
## Normas de distribución con nombre propio — pasada 113 (2026-12-29)

> Estas filas salen de sondear **doce artefactos y programas con nombre propio del vertical** como
> aguja desnuda (358 fichas, 88 positivos de dominio). **Concesión LEÍDA DEL FICHERO** en 44 rutas
> por repositorio (2 ramas × 22 nombres), sin parar en el primer acierto. Estrellas y `pushed_at`
> de `search/repositories`. 🔴 **Dos de estas concesiones son CORRECCIONES de mi propio lector, las
> dos en dirección restrictiva** (ver `Patrón 186` y `Patrón 187`).

### Agentes y skills del plano de distribución

| Agente / skill | Repo | Concesión LEÍDA | Stars | Último push | Qué hace |
|---|---|---|---|---|---|
| **PriceWin Skills Hub** | [Price-Win/pricewin-skills-hub](https://github.com/Price-Win/pricewin-skills-hub) | **MIT-0** | 2 | 2026-08-09 | Agent skills para búsqueda de hotel y comparación de precio entre OTA (Agoda · Booking · Google Hotels). 🔴 **Su título dice `MIT No Attribution`: mi lector publicó `MIT` y la API acertó con `MIT-0`.** MIT-0 no exige atribución, así que es **más permisiva** que lo que yo informé. |
| **Edison (Amadeus)** | [AmadeusITGroup/Edison](https://github.com/AmadeusITGroup/Edison) | **MIT** | 32 | 2026-12-16 | Parser UN/EDIFACT en Python con árbol sintáctico real. 🔑 **Publicado por un GDS**: es la pieza que lee el canal histórico de la distribución aérea con una concesión que el estudio puede usar. |
| **OpenTravel XML API** | [mihira/opentravel-xml-api](https://github.com/mihira/opentravel-xml-api) | **MIT** | 5 | 2014-01-20 | Genera mensajes OpenTravel (OTA) XML desde Python. ⚠️ **Sin push desde enero de 2014**: sirve de referencia del formato, no como dependencia. |
| **PHP-OTA** | [davispeixoto/PHP-OTA](https://github.com/davispeixoto/PHP-OTA) | **MIT** | 4 | 2015-05-22 | Implementación PHP de la especificación OTA. ⚠️ **Sin push desde 2015**, misma reserva. |
| **OpenTravelQA** | [iZiTTMarvin/OpenTravelQA](https://github.com/iZiTTMarvin/OpenTravelQA) | 🔴 **SIN CONCESIÓN** en 44 rutas | 5 | 2025-12-01 | Sistema de preguntas y respuestas sobre puntos turísticos con tres métodos (reglas, clasificación de texto, LLM). **Interesante como diseño y NO USABLE sin concesión.** |

**Son 5 filas y las 5 son repositorios reales con la concesión leída hoy.** No se rellena hasta
cinco con lo que la sonda no trajo: de las doce agujas, **ocho no aportaron ni un agente**.

### 🔴 Las dos correcciones de mi propio lector de concesiones, y van en dirección RESTRICTIVA

| Repo | Mi lector publicó | La verdad, leída | El campo de la API | Dirección del error |
|---|---|---|---|---|
| [marcplouhinec/opentravelmate](https://github.com/marcplouhinec/opentravelmate) | `GPL-3.0` | **`LGPL-3.0`** — publica `COPYING` (texto GPL) **y `COPYING.LESSER`** (LGPL-3.0, 7651 B, HTTP 200) | `LGPL-3.0` ✅ | **RESTRICTIVA**: habría hecho rechazar una librería que SÍ se puede enlazar desde software propietario |
| [Price-Win/pricewin-skills-hub](https://github.com/Price-Win/pricewin-skills-hub) | `MIT` | **`MIT-0`** — el título del fichero dice *MIT No Attribution* | `MIT-0` ✅ | **RESTRICTIVA**: habría impuesto una obligación de atribuir que el autor no pide |

🔑 **Las dos van en la misma dirección y en las dos la API estaba MÁS CERCA que mi fichero.** La
112 midió el error OPUESTO (`Patrón 182`: el fichero más permisivo que la API). **Con las dos
medidas al lado, la lectura correcta de `Patrón 166` deja de ser «la API es aserción de tercero y
el fichero es la verdad» y pasa a ser: los dos canales fallan en sitios DISTINTOS** — el lector de
fichero falla en la **resolución de título** y en la **lista de nombres**; la API falla en los
repositorios sin match (`NOASSERTION` sobre una concesión real: 2 casos esta pasada).
⇒ `Patrón 186` y `Patrón 187`.
"""

FOUND = """
## Normas de distribución y horario — pasada 113 (2026-12-29)

> El estrato que falta bajo los agentes de itinerario: **cómo se publica un horario, una tarifa y
> una disponibilidad**. Filas verificadas el 2026-12-29; concesión **leída del fichero** en 44
> rutas por repositorio, estrellas y `pushed_at` de `search/repositories`.

### El modelo abierto de venta y distribución ferroviaria (OSDM, UIC) — y SÍ concede

| Repo | Concesión LEÍDA | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [UnionInternationalCheminsdeFer/OSDM](https://github.com/UnionInternationalCheminsdeFer/OSDM) | **Apache-2.0** | 96 | 2026-12-21 | API abierta de venta y distribución para transporte público, publicada por la **Unión Internacional de Ferrocarriles**. 🥇 **Primer organismo de norma del vertical que esta KB halla CONCEDIENDO**, tras cuatro pasadas de `Patrón 173`. | Sí — es el contrato tipado que un agente de reserva ferroviaria necesita |
| [UnionInternationalCheminsdeFer/OSDM-testing](https://github.com/UnionInternationalCheminsdeFer/OSDM-testing) | **Apache-2.0** | 4 | 2026-05-19 | Escenarios de prueba del equipo OSDM. **Son los casos contra los que validar una integración.** | Sí — fixtures de aceptación |
| [UnionInternationalCheminsdeFer/OSDM-Converter](https://github.com/UnionInternationalCheminsdeFer/OSDM-Converter) | **Apache-2.0** | 1 | 2026-12-15 | Convierte el formato tarifario antiguo al OSDM Offline. **Es el puente desde el dato heredado**, que es la barrera número uno declarada en EMEA (40 %). | Sí — migración de tarifas |
| [MENTZSchweiz/ojp-osdm-calculator](https://github.com/MENTZSchweiz/ojp-osdm-calculator) | 🔴 **SIN CONCESIÓN** en 44 rutas | 2 | 2023-09-27 | Une **OJP** (el estándar de planificación que la pasada 110 inventarió) con **OSDM**: planificar y vender en la misma cadena. **La pieza conceptualmente más interesante del estrato y la que no se puede usar.** | No, sin concesión |

### Conversión de normas nacionales de horario

| Repo | Concesión LEÍDA | Stars | Último push | Por qué importa | ¿Base para AI? |
|---|---|---|---|---|---|
| [bustimes/bustimes.org](https://github.com/bustimes/bustimes.org) | **MPL-2.0** | 149 | 2026-12-29 | Aplicación entera —cada parada, ruta y horario del Reino Unido— sobre (Geo)Django. **Aplicación terminada y copyleft débil: MPL obliga por FICHERO, no por obra derivada.** | Como referencia y como fuente de datos; empotrar el parser, no forkear la app |
| [bustimes/transxchange-parser](https://github.com/bustimes/transxchange-parser) | **MIT** | 5 | 2026-12-21 | El parser TransXChange extraído de la aplicación anterior. 🔑 **Misma casa, licencia MÁS permisiva en la librería que en la aplicación: la forma de este vertical, otra vez.** | Sí — es la pieza a empotrar |
| [RhinogStudio/txc-suite](https://github.com/RhinogStudio/txc-suite) | **MIT** | 0 | 2026-12-22 | Herramientas de navegador para ver, validar y actualizar horarios TransXChange. **Validación sin servidor.** | Sí — validador de salida de un agente que escribe horarios |
| [aclong/transx_to_linebyline](https://github.com/aclong/transx_to_linebyline) | **MIT** | 0 | 2021-04-28 | Convierte TransXChange a formato línea-por-línea para simular vehículos individuales. | Sí — generación de escenarios |
| [aclong/download-transxchange-data](https://github.com/aclong/download-transxchange-data) | **MIT** | 0 | 2020-06-02 | Descarga desde Traveline por FTP. ⚠️ Requiere cuenta de Traveline: **la norma es abierta y el acceso no.** | Como ingesta, con la reserva anotada |
| [smalltown2kt/dft_bods_timetablexml](https://github.com/smalltown2kt/dft_bods_timetablexml) | **BSD** (la API precisa `BSD-3-Clause`) | 0 | 2026-04-22 | Geoprocesa el TransXChange abierto del BODS del Department for Transport británico. | Sí — dato público ya georreferenciado |
| [ciaranmccormick/transidate](https://github.com/ciaranmccormick/transidate) | 🔴 **SIN CONCESIÓN** en 44 rutas | 2 | 2023-11-29 | **El único validador que cubre TransXChange y NeTEx a la vez.** Exactamente lo que haría falta y sin concesión. | No, sin concesión |
| [mtransitapps/mtransit-for-android](https://github.com/mtransitapps/mtransit-for-android) | **Apache-2.0** | 45 | 2026-12-29 | App multi-agencia de transporte público (GTFS + GBFS) en producción en Canadá. **Apache-2.0 en una aplicación terminada: la excepción de este estrato.** | Sí |

**Son 12 filas y las 12 son repositorios reales medidos hoy.** 🔴 **Y lo que esta sonda NO trajo,
dicho con número: de las 358 fichas, 22 de los 44 repositorios nuevos no publican concesión en 44
rutas (2 ramas × 22 nombres).** Entre ellos el **sitio de publicación del propio OpenTravel**, el
perfil público de su API y los ejemplos de **IATA PNRGOV**. **`Patrón 173`, quinta pasada
consecutiva: el emisor de la norma publica el esquema y no la licencia.**

### 🥇🥇🥇 Lo que esta pasada mide y vale más que las doce filas: la sonda NO ENCUENTRA lo que esta KB YA TIENE

Esta KB publica **25 repositorios** cuyo nombre contiene el token de cuatro de las doce agujas. **La
aguja desnuda devuelve 0 de los 25**, y se probaron cuatro configuraciones:

| Aguja | Miembros que esta KB ya publica | `sort=stars` | `in:name` | sin `sort` (relevancia) |
|---|---|---|---|---|
| `NDC` | **11** (`airtechzone/ndc-xml-172`, `damadov/iata-ndc-java-api`, `chrisstina/ndc-json2xml`, `freelane/ndc-17.2`…) | 0 | 0 | **1** (`galuszkak/ndc-clearance`) |
| `VDS` | **4** (`tsenger/vdstools`, `australian-passport-office/vds-nc-reader-library-android`, `kurzdigital/vds-jvm`, `li0ard/vds`) | 0 | 0 | 0 |
| `SSIM` | **7** (`skhrvg/iata-ssim`, `rok/ssim`, `ezzaze/ssim-parser`, `sthonnard/ssimparser`…) | 0 | no medido | no medido |
| `SSM` | **3** (`accessmap/accessmap` y dos más) | 0 | 0 | no medido |

🔑 **`in:name` no movió el recall y apenas movió el denominador** (`NDC`: 3998 → 3878, un 3 %).
**El mecanismo es el ORDEN POR ESTRELLAS:** los repositorios de dominio de este vertical tienen
**0–5 estrellas** y cualquier homónimo con 20 los sepulta en una ventana de 30 fichas.
⇒ `Patrón 185`. 📌 **Los 25 se hallaron por otra ruta —un token VECINO del mismo estrato, como
`li0ard/vds`, que entró por `emrtd` en la 112— y la conclusión operativa es que para un token
corto y homónimo `search/repositories` NO ES UN CANAL DE DESCUBRIMIENTO.**
"""

VERT = """
## Verticales del plano de distribución — pasada 113 (2026-12-29)

> Dos plataformas verticales nuevas y una advertencia de madurez. Concesión **leída del fichero**
> en 44 rutas; estrellas y `pushed_at` de `search/repositories` el 2026-12-29.

| Plataforma | Repo | Concesión (LEÍDA) | Stars | Stack | Caso de uso |
|---|---|---|---|---|---|
| **OpenTravel CRM** | [IamWarlock/opentravel-crm](https://github.com/IamWarlock/opentravel-crm) | **MIT** | 1 | web, open source | CRM y gestión de negocio para **agencias de viaje y tour operadores**. 🔑 **Es el hueco que esta KB lleva nombrando desde la pasada 1** —*«no existe un ERP/CRM de travel open source, se usa Odoo genérico más módulos»*— y aquí hay por fin uno **específico del vertical y MIT**. ⚠️ **1 estrella: es una semilla, no una plataforma probada.** Se publica con la reserva pegada, no como recomendación. |
| **Generic OTA Hotel API Service** | [andya901/generic-ota-hotel-api-service](https://github.com/andya901/generic-ota-hotel-api-service) | 🔴 **SIN CONCESIÓN** en 44 rutas | 3 | servicio de API de hotel | Servicio de API de hotel genérico sobre las especificaciones **OpenTravel 2003B-1.0**. Es la forma canónica del contrato hotelero del vertical. **Y no concede nada.** |
| **MonTransit** | [mtransitapps/mtransit-for-android](https://github.com/mtransitapps/mtransit-for-android) | **Apache-2.0** | 45 | Android, GTFS + GBFS | Aplicación multi-agencia de transporte público **en producción en Canadá**. **Apache-2.0 en una aplicación terminada es la excepción de este vertical**, donde las aplicaciones suelen ser copyleft. Base real para una capa agentic de movilidad urbana. |

🔴 **LA ADVERTENCIA DE MADUREZ, Y ES LA MÁS IMPORTANTE DE ESTA SECCIÓN.** De las tres filas, **dos
tienen 1 y 3 estrellas**. La pasada 112 ya dejó escrito que *«un pipeline que ordena por trending
sin piso de estrellas ni chequeo de dominio produce ruido con forma de datos»*, y la auditoría de
la pasada 111 halló **5 de 10 filas muertas** entre las de 0–3 estrellas. 📌 **`opentravel-crm` se
publica porque cierra un hueco nombrado y porque su concesión está leída, NO porque sea una
plataforma madura. En un encargo real se parte de QloApps u Odoo y se mira ésta como referencia de
modelo de datos.**

🔑 **Y la trampa de búsqueda de esta capa, por si se repite el ejercicio:** las cuatro plataformas
de arriba salieron de **dos** de las doce agujas (`OpenTravel` y `GBFS`). Las otras diez no trajeron
ni una plataforma: `SSIM` devuelve **métricas de calidad de imagen**, `VDS` devuelve **hosting
VPS/VDS**, `SSM` devuelve **Spring+SpringMVC+MyBatis** y `CIN` devuelve **cine y Cinnamon**.
⇒ `Patrón 185`, y confirma `Patrón 180` por la otra punta: **el nombre del objeto capta sólo
cuando el objeto no comparte nombre con otra industria.**
"""

for ruta, bloque in (("agents/top.md", TOP), ("repos/foundations.md", FOUND),
                     ("verticals/solutions.md", VERT)):
    antes = open(ruta, encoding="utf-8").read()
    with open(ruta, "a", encoding="utf-8") as fh:
        fh.write(bloque if antes.endswith("\n") else "\n" + bloque)
    despues = open(ruta, encoding="utf-8").read()
    assert despues.startswith(antes), f"ABORTA: {ruta} no es un APPEND puro"
    print(f"  {ruta}: +{len(bloque.splitlines())} lineas (append puro verificado por prefijo)")
