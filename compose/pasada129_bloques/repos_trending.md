## 2026-12-30 — pasada 129: 🥇🥇🥇 **`7.047` y `7.048` eran el mismo cuerpo CC0 y el discriminante es un byte: el salto de línea final. La cifra canónica es 7.048 y lo confirma SPDX**

> **Serie de ruido #69** (publicación canónica en `agents/trending.md`).
> Barridos de esta pasada: **81 cuerpos cacheados** re-medidos con y sin salto final ·
> **15 grafías × `main`** sobre `public-transport/transitous` · **59 ficheros de concesión**
> filtrados por clase para el discriminante de concesión desplazada · **12 candidatos** nuevos.
> **Cero red en `129-P1`, `129-P2` y `129-P4`.**

**`129-P2`, ACIERTO en las dos mitades y en la dirección nombrada.** `128-D6` dejó escrito que esta
KB publica **`7.047 B` (19 veces)** y **`7.048 B` (38 veces)** para el mismo texto, sin resolver cuál
era la convención. Resuelto, sin red:

| Medida | Bytes | `sha12` | Aparece en las celdas de esta KB |
|---|---|---|---|
| Cuerpo **CON** salto de línea final | **7.048** | `a2010f343487` | 38 veces |
| Cuerpo **SIN** salto de línea final | **7.047** | `6d489af62926` | 19 veces |

**Los 16 cuerpos canónicos del caché reproducen LAS DOS huellas**, cada uno, según se les añada o
se les quite el último byte. **Y uno de los 16 es `spdx/license-list-data → text/CC0-1.0.txt`**: la
publicación canónica mide **7.048 B**. 🔑 **Luego `7.048` es la cifra y `7.047` mide un cuerpo
recortado.** ⇒ `Patrón 255`.

✅ **Confirmación cruzada que no se buscaba:** el `LICENSES/CC0-1.0.txt` que `129-P3` encontró en
`public-transport/transitous` mide **7.048 B** y su huella es **`a2010f343487`**. **Dos cotas
independientes, una sin red y otra con ella, aterrizan en el mismo byte.**

**Repos de plataforma verificados esta pasada, con la licencia leída del fichero:**

| Repo | Licencia (leída por bytes) | ★ | `pushed_at` | Qué es, y qué NO |
|---|---|---|---|---|
| [`public-transport/transitous`](https://github.com/public-transport/transitous) | **CC0-1.0** (datos) **+ AGPL-3.0** (código), vía `REUSE.toml` · `LICENSES/CC0-1.0.txt` **7.048 B / `a2010f343487`** | **794** | **2026-12-30** | Agregación GTFS multi-país. 🔴 **La API devuelve `license: null` para este repo** — el síntoma exacto de REUSE |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) | **EPL-2.0** — `LICENSE` **14.197 B**, `sha12 8c349f80764d` | **28.413** | 2026-11-09 | Suite de gestión. 🔴 **El roundup dice «Apache License 2.0» y el fichero dice Eclipse Public License v2.0.** Aquí **la API acertó y la prosa falló** |
| [`krayin/laravel-crm`](https://github.com/krayin/laravel-crm) | **MIT** — `LICENSE` **1.078 B**, `sha12 a76aa4a4405c` | **24.465** | 2026-12-28 | CRM Laravel. La opción permisiva del segmento |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** — `trunk/LICENSE` **11.906 B** | 1.194 | 2026-12-26 | ERP de la ASF. 🔴 **`apache/ofbiz` (805★) lleva sin empujar desde `2020-04-27`: el nombre corto es el repositorio muerto** |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | 🔴 **`PolyForm Noncommercial License 1.0.0`** — `LICENSE` **4.623 B** | 107 | **2026-12-30** | **No es open source.** Se publica como fila **negativa**: es el repo de viaje más vivo de la tabla y **no se puede usar en un engagement** |

🔴 **Y el defecto del lector que esta pasada deja medido y SIN arreglar:**
`lector_concesion_v4.py` declara **NO CONCEDE** sobre el **EPL-2.0 canónico** de Huly, un texto cuya
sección **`2. GRANT OF RIGHTS`** dice *«each Contributor hereby grants Recipient a non-exclusive,
worldwide, royalty-free … license»*. **Es `128-P1b` otra vez, en otra familia:** la 128 añadió el
verbo del CC0 y dio el lector por arreglado; **el agujero sigue abierto para EPL-2.0** (`129-D6`).
