
## Pasada 128 (2026-12-30) — la plataforma de datos abiertos que un pliego de movilidad necesita estaba marcada como inutilizable por el propio lector de esta KB

### 🥇🥇 Lo que cambia en un pliego, en una frase

Un estudio que leyera las tablas de esta KB a través de su lector de producción habría concluido que
**21 repositorios de datos abiertos de transporte y aviación no tienen concesión utilizable.**
Son **CC0-1.0**: la licencia **más permisiva que existe**, sin atribución, sin *copyleft*, sin
obligación alguna sobre la obra derivada. 🔑 **El error iba en la dirección cara: hacía descartar
exactamente el material que no impone ninguna condición.**

| Plataforma / base | Qué aporta a un pliego de viaje | Licencia (LEÍDA) |
|---|---|---|
| [`usdot-jpo-ode/wzdx`](https://github.com/usdot-jpo-ode/wzdx) + [`WSDOT/wzdx.models`](https://github.com/WSDOT/wzdx.models) | Especificación y modelos de **obra en calzada** (Work Zone Data Exchange) — afectación de ruta en NA | **CC0-1.0** (7.048 B) |
| [`vradarserver/standing-data`](https://github.com/vradarserver/standing-data) | **Aeronaves, aerolíneas, aeropuertos y rutas** — padrón de referencia para aviación | **CC0-1.0** (7.048 B) |
| [`public-transport/transitous`](https://github.com/public-transport/transitous) + [`Traewelling/transitous-licenses`](https://github.com/Traewelling/transitous-licenses) | **Agregación GTFS multi-país** y el inventario de licencias de cada *feed* | **CC0-1.0** en el de licencias; 🔴 **sin fichero localizable** en `transitous` |
| [`MobilityData/mobility-database-catalogs`](https://github.com/MobilityData/mobility-database-catalogs) | Catálogo canónico de *feeds* GTFS/GTFS-RT | **Apache-2.0** (11.357 B) |
| [`itsleeds/openraildata`](https://github.com/itsleeds/openraildata) | Datos de **ferrocarril británico** | **CC0-1.0** (7.048 B) |
| [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) | Requisitos de **viaje con animales** por país | **CC0-1.0** (7.048 B) |
| [`y8y-hq/llms-txt-for-hotels`](https://github.com/y8y-hq/llms-txt-for-hotels) | `llms.txt` para hotelería — **visibilidad del hotel independiente ante un agente** | **CC0-1.0** (aviso corto, 181 B) |

🔴 **`Traewelling/transitous-licenses` merece una lectura aparte: es un repositorio CC0 cuyo
CONTENIDO es el inventario de licencias de los *feeds* de terceros.** Su propia concesión es
permisiva; **las de los datos que cataloga, no necesariamente.** Es `Receta P127-1` en su forma más
limpia: **el inventario A y el inventario B son objetos distintos incluso cuando viven en el mismo
repositorio.**

### 🔴 Advertencia de composición para un pliego, nueva y concreta

**No se acepta una celda de licencia como concesión si el fichero que la respalda concede sobre
OTRO repositorio.** Caso medido: `legalize-dev/legalize-eu` publica
*«the software that generates and maintains this repository is open source under the MIT License:
github.com/legalize-dev/legalize-pipeline»*. 🔑 **El MIT es real y no cubre este repositorio.** Para
un pliego, la pregunta no es *«¿qué licencia nombra el fichero?»* sino **«¿sobre QUÉ OBRA la
nombra?»** — y esa pregunta no existía en ninguna receta de esta KB hasta esta pasada.
⇒ `Receta P128-1`.

### 🔧 Y la obligación de datos, que sigue sin estar donde se la busca

De las 8 plataformas de ruteo publicadas, **7 nombran de qué extracto de OpenStreetMap se alimentan
y sólo `valhalla/valhalla` nombra la ODbL que lo gobierna.** **La obligación no está ausente del
ecosistema: está ausente del repositorio que la hereda** — y un itinerario servido a un cliente
sigue siendo una *Produced Work* de la ODbL aunque ningún README lo diga. ⇒ `Receta P128-2`.

> **Serie de ruido #68** — ver `agents/trending.md`.
