
## Pasada 151 (2026-12-31) — **El lector v4 adjudica 6 contradicciones de esta KB sin tocar la red, y 3 de las 6 son celdas que hay que CORREGIR, no matizar**

> **Ruido #91.** Concesiones leídas en bytes (cuerpos cacheados en la 150), el 2026-12-31.

El censo con papel de celda (`151-P3`) dejó **16 slugs** con más de una familia registrada en
celdas de **DATO**. El lector **v4** (`151-P1`) tiene cuerpo cacheado para **6** de los 16 y los
resuelve **con cero red**. Tres de los seis **contradicen lo que esta KB publica hoy**:

| Repo | lo que dice esta KB | **lo que dicen los bytes (v4, 2026-12-31)** | celdas a corregir |
|---|---|---|---|
| [`GIScience/openrouteservice`](https://github.com/GIScience/openrouteservice) | `LGPL-3.0` en tres sitios, `GPL-3.0` en uno | **`GPL-3.0`** — el cuerpo (35.150 B) abre con *«GNU GENERAL PUBLIC LICENSE Version 3»*, offset 1 | 🔴 **`agents/top.md:8608`, `repos/foundations.md:742`, `verticals/solutions.md:257`** dicen `LGPL-3.0` y están **mal**. `repos/foundations.md:9466` ya dice `GPL-3.0`. |
| [`MobilityData/gbfs`](https://github.com/MobilityData/gbfs) | `CC-BY-3.0` en cinco sitios, `CC-BY-4.0` en uno | **`CC-BY-3.0`** — *«Creative Commons Legal Code / Attribution 3.0 Unported»*, offset 0 | 🔴 **`repos/foundations.md:9550`** dice `CC-BY-4.0` y está **mal**. Las otras cinco están bien. |
| [`mak4lab/aphis-pet-travel-data`](https://github.com/mak4lab/aphis-pet-travel-data) | `CC0` y `CC-BY` | **`CC-BY`** — *«Creative Commons Legal Code»*, offset 0 | 🔴 **`repos/foundations.md:6373`** dice `CC0` y está **mal**. `CC0` y `CC-BY` **no son equivalentes: `CC-BY` obliga a atribuir.** |

Y tres que **no son contradicciones sino la misma familia a dos precisiones** — la celda sin
versión es *«una celda a medias»* (`150-D4`), no un error:

| Repo | celdas | **v4 (bytes)** | qué pasa |
|---|---|---|---|
| [`hsdn/metar-taf`](https://github.com/hsdn/metar-taf) | `GPL` / `GPL-3.0` | **`GPL-3.0`** (frase en offset 119) | la celda `GPL` a secas se completa a `GPL-3.0` |
| [`mgoberfield/GIFTs`](https://github.com/mgoberfield/GIFTs) | `GPL` / `GPL-3.0` | **`GPL-3.0`** (frase en offset 101) | ídem |
| [`NOAA-EMC/NCEPLIBS-bufr`](https://github.com/NOAA-EMC/NCEPLIBS-bufr) | `LGPL` / `LGPL-3.0` | **`LGPL-3.0`** (frase en offset 480) | ídem |

🔑 **Las dos primeras las resuelve exactamente la regla que `151-P1` añadió**: su cuerpo nunca
escribe *«GNU General Public License»* al principio, escribe **la frase genérica de concesión**
(*«This program is free software: you can redistribute it and/or modify it under the terms of
the…»*) y **la familia aparece DESPUÉS, en la ventana**. El lector v3 no tenía esa frase y por eso
estos dos cuerpos dependían de un nombre completo que aparece tarde o no aparece.

### 🔴 Un repo fundacional que esta KB publica en 5 ficheros y que **ya no existe**

[`pydevcasts/travelai`](https://github.com/pydevcasts/travelai) aparece en `agents/top.md`,
`agents/trending.md`, `repos/foundations.md`, `repos/trending.md` e `intel/trends.md`. Hoy:

- `gh api search/repositories -f q=repo:pydevcasts/travelai` → **HTTP 422** (*«the resources do
  not exist or you do not have permission to view them»*).
- `raw.githubusercontent.com/pydevcasts/travelai/{main,master}/README.md` → **404 y 404**.

🔑 **422 + 404 NO es la firma de un RENOMBRADO.** `retail` midió en su pasada 89 que un renombrado
da **`raw` 200 + `search` 422**, porque `raw` sigue el renombrado y el índice de búsqueda no.
**Aquí `raw` también da 404: el repositorio está BORRADO o es PRIVADO, no movido.** ⇒ `151-G2`:
la firma de dos canales distingue *movido* de *desaparecido*, y esta KB tiene 1.012 slugs
fundacionales sin barrer con ella.
