
## Pasada 129 (2026-12-30) — el repositorio que esta KB recomendaba «sin concesión localizable» SÍ concede, y lo hace POR RUTA

### 🥇🥇🥇 `public-transport/transitous` — la concesión estaba en REUSE, y es DOBLE

Dos pasadas declarando *«sin fichero localizable»*. **Barrido a 15 grafías sobre `main` (`129-P3`):
11 devuelven 404 y TRES devuelven 200**, y ninguna de las tres está entre las 6 que barrió la 128:

| Ruta | HTTP | Bytes | Qué declara |
|---|---|---|---|
| `REUSE.toml` | **200** | 807 | Manifiesto REUSE: `SPDX-PackageName = "Transitous"` + 5 bloques `[[annotations]]` **por RUTA** |
| `LICENSES/CC0-1.0.txt` | **200** | **7.048** | Texto íntegro CC0-1.0, `sha12 a2010f343487` — **byte-idéntico al canónico de SPDX** (`129-P2`) |
| `LICENSES/AGPL-3.0-only.txt` | **200** | 34.020 | Texto íntegro AGPL-3.0 |

**Lo que el manifiesto concede, literal:**

> `path = "feeds/**.json"` · `SPDX-License-Identifier = "CC0-1.0"`
> `path = "website/data/*.json"` · `SPDX-License-Identifier = "CC0-1.0"`

Y en el código, leído de la cabecera de `src/fetch.py` y `src/generate-motis-config.py`:

> `# SPDX-License-Identifier: AGPL-3.0-or-later`

🔑 **La concesión no faltaba: estaba partida por ruta.** Los **datos que esta KB consume** —el
catálogo de *feeds* GTFS— son **CC0-1.0**, es decir, se toman enteros y sin atribución. **El código
es AGPL**, copyleft de red. **Para un estudio es la distinción más accionable del vertical: el
padrón se puede tomar; enlazar el código obliga a publicar el fuente del servicio.**

🔴 **Y una discrepancia medida en el propio proyecto, que conviene saber antes de citarlo:** el
directorio publica **`AGPL-3.0-only.txt`** mientras las cabeceras de fuente dicen
**`AGPL-3.0-or-later`**. **No son el mismo identificador SPDX** — `-or-later` permite acogerse a una
AGPL futura y `-only` no. **Quien lea sólo `LICENSES/` se lleva la versión más restrictiva de las
dos.**

### 🥇🥇 El campo `license` de la API devuelve `null` EXACTAMENTE donde REUSE declara

`gh api search/repositories` sobre `public-transport/transitous` devuelve **`license: null`**
(medido esta pasada) **sobre un repositorio que concede CC0-1.0 y AGPL-3.0 en tres ficheros
servidos con HTTP 200.** 🔑 **Es el caso más limpio que esta flota ha medido de por qué el campo de
la API no es un instrumento: no se equivoca de licencia, es que NO VE el canal.**
⇒ `Patrón 252`.

### ⬜ `129-P5` — agentes nuevos: 7 filas verificadas LEYENDO el fichero

Bar sellado **≥ 3**; medido **9 de 12 candidatos conceden**. 🔴 **El bar volvió a ser generoso y se
dice aquí, no en una nota al pie: pedir 3 y obtener 9 no mide el ecosistema, mide el bar.**
Se escriben como fila las 7 de viaje; las dos genéricas van a `verticals/solutions.md`.
**Los dos controles del lector (`MIT` íntegro CONCEDE · `NOTICE` de Apache NO CONCEDE) pasaron antes
de leer un solo candidato.**

| Agente | Repo | Licencia (LEÍDA del fichero) | Stars | Último push | Qué es, y qué NO |
|---|---|---|---|---|---|
| **Agoda API Agent** | [`agoda-com/api-agent`](https://github.com/agoda-com/api-agent) | **MIT** · `LICENSE` **1.079 B** · `sha12 3ee8c9584a80` | **304** | 2026-10-23 | 🥇 **Lo abre una OTA de verdad, no un proyecto de fin de semana.** Agente que consume APIs propias. **El valor no es el código: es que una OTA del tamaño de Agoda publique su forma de exponer API a un agente** |
| **FlyAI Skill** | [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) | **MIT** · `LICENSE` **1.070 B** · `sha12 f55627ee87d8` | **1.322** | 2026-11-30 | *Skill* de reserva de viaje de **Alibaba/Fliggy**. 🔴 **No confundir con `yealexchen/flyai`**, que declara MIT en prosa y **no tiene fichero** (`128-D4`) |
| **JourniOne Planning Skills** | [`JourniOne-ai/JourniOne-Planning-Skills`](https://github.com/JourniOne-ai/JourniOne-Planning-Skills) | **MIT** · `LICENSE` **1.066 B** · `sha12 31c08dae7da2` | **1.218** | 2026-11-25 | Itinerario con mapas y diario compartible. Es un paquete de *skills*, **no un servicio** |
| **gotry** | [`Danceiny/gotry`](https://github.com/Danceiny/gotry) | **MIT** · `LICENSE` **1.073 B** · `sha12 36ea7e7b0e9a` | **281** | **2026-12-29** | Agente de viaje en TypeScript. **El más vivo de la tabla: empujado ayer** |
| **travel-guide** | [`zero-to-mastery/travel-guide`](https://github.com/zero-to-mastery/travel-guide) | **MIT** · `LICENSE` **1.072 B** · `sha12 4d655e6d2364` | 120 | 2026-12-24 | *Skill* de planificación: rutas, checklist de reservas, manual de viaje |
| **Yuntu** | [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) | **MIT** · `LICENSE` **1.066 B** · `sha12 5b169cf1d9d6` | 54 | 2026-11-23 | **Ya publicado por la 128**; se repite aquí sólo con su `sha12`, que la 128 no escribió |
| **Agentic Travel Planner** | [`Fieldy76/Agentic-Travel-Planner`](https://github.com/Fieldy76/Agentic-Travel-Planner) | **MIT** · `LICENSE` **1.056 B** · `sha12 06dcddbb6908` | 11 | 2026-05-17 | Flujo MCP sin framework. 🔴 **7 meses sin empujar: se cita como referencia de patrón, no como base** |

### 🔴 Los tres que NO se escriben como fila, y por qué cada uno

| Repo | Lo que dice la fuente secundaria | Lo que dice EL FICHERO | Consecuencia |
|---|---|---|---|
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | «agente capaz» (roundup) | **`PolyForm Noncommercial License 1.0.0`**, `LICENSE` **4.623 B** — *«Noncommercial Purposes»* | 🔴 **NO es open source: prohíbe el uso comercial.** La API dice `NOASSERTION` y **el lector de esta KB dice `familia: None`** ⇒ **una licencia *source-available* archivada como «desconocida» es indistinguible de un fichero que falta** |
| [`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) | «optimiza planes de viaje» | **404 en las 15 grafías**, `ls-remote` sirve el repo | **Sin concesión = todos los derechos reservados.** No se puede tocar |
| [`hcengineering/platform`](https://github.com/hcengineering/platform) (Huly) | *«fully open-source under the Apache License 2.0»* | **`Eclipse Public License - v 2.0`**, `LICENSE` **14.197 B**, `sha12 8c349f80764d` | 🔴 **El roundup se equivocó de familia.** EPL-2.0 es copyleft débil por fichero, **no** Apache. **Aquí el campo de la API acertó (`EPL-2.0`) y la prosa falló** |

> **Serie de ruido #69** — ver `agents/trending.md`, publicación canónica.
