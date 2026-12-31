
## Pasada 146 (2026-12-31) — Las celdas que esta KB marcaba como «no leídas» no escondían ni un dato equivocado: **17 de 17 insignias acertaron** y las otras 9 no declaraban nada

> **Censo de ruido #86.** Publicado desde la **continuidad con la 145 (`#85`)**, no desde el máximo del
> fichero. 🔴 **`#86` está libre BAJO ETIQUETA DE RUIDO pero NO como token: aparece en 8 sitios de esta KB
> como `issue #86` de `gmrtd`.** Un `grep '#86'` a secas no distingue una serie de ruido de un issue
> ajeno — `obligación 124` otra vez, la misma trampa que hizo leer `#245` como cabeza.

`146-P2` mandó leer en bytes los **26 slugs distintos** (32 celdas) de la clase `SIN MEDIR` que la 145
dejó enumerada con fichero y línea. **Los 26 existen.** 20 entregan fichero de concesión; de los 6
restantes, **4 declaran licencia en otro canal** y sólo **2 no declaran nada en ningún sitio**.

🔑 **El hallazgo no es el que la cota buscaba.** El bar pedía **≥1 CONTRADICCIÓN** entre la insignia y
los bytes. **Contradicciones: `0`.** De las 26, 17 celdas declaraban familia y **las 17 coinciden con el
cuerpo leído**; las otras 9 **no declaraban familia ninguna**. ⇒ **`SIN MEDIR` no era una clase de dato
equivocado: era una clase de dato AUSENTE**, y cinco pasadas de sospecha sobre las insignias no
encontraron aquí ni un error. `146-P2` sale **REFUTADA** por su propia mitad de contradicción.

### Los 11 agentes y servidores MCP de la clase, con la rama resuelta antes del barrido

| Repo | Rama por defecto | Ruta leída | Licencia (BYTES) | Bytes | Lectura |
|---|---|---|---|---|---|
| [`stayingapi/airbnb-api`](https://github.com/stayingapi/airbnb-api) | `main` | `LICENSE` | ✅ **MIT** | 1.067 | Insignia confirmada |
| [`caiyunapp/mcp-caiyun-weather`](https://github.com/caiyunapp/mcp-caiyun-weather) | `main` | `LICENSE` | ✅ **MIT** | 1.099 | Insignia confirmada |
| [`ano-kuhanathan/eurostat-mcp`](https://github.com/ano-kuhanathan/eurostat-mcp) | `main` | `LICENSE` | ✅ **MIT** | 1.056 | Insignia confirmada |
| [`cyanheads/eurostat-mcp-server`](https://github.com/cyanheads/eurostat-mcp-server) | `main` | `LICENSE` | ✅ **Apache-2.0** | 11.317 | Insignia confirmada |
| [`cyanheads/oecd-mcp-server`](https://github.com/cyanheads/oecd-mcp-server) | `main` | `LICENSE` | ✅ **Apache-2.0** | 11.317 | Mismo cuerpo que el anterior |
| [`cyanheads/imf-mcp-server`](https://github.com/cyanheads/imf-mcp-server) | `main` | `LICENSE` | ✅ **Apache-2.0** | 11.317 | Mismo cuerpo que los dos anteriores |
| [`Aryan-Jhaveri/mcp-statcan`](https://github.com/Aryan-Jhaveri/mcp-statcan) | `main` | `LICENSE` | ✅ **MIT** | 1.070 | Insignia confirmada |
| [`markchweya/sdmx-data-mcp`](https://github.com/markchweya/sdmx-data-mcp) | `main` | `LICENSE` | ✅ **Apache-2.0** | 880 | **880 B para Apache-2.0**: es el *boilerplate* corto, no el texto completo de 11.3 KB |
| [`gmb-eudi/go-eudi-rpcert`](https://github.com/gmb-eudi/go-eudi-rpcert) | 🔴 **`develop`** | `LICENSE` | ✅ **MIT** | 1.083 | **No vive en `main`**: un barrido sobre `main` lo habría dado por ausente |
| [`hove-io/navitia`](https://github.com/hove-io/navitia) | 🔴 **`dev`** | **`COPYING`** | ✅ **AGPL-3.0** | 34.520 | **Rama `dev` y grafía `COPYING`**: dos desvíos a la vez |
| [`melodyne/laf-server`](https://github.com/melodyne/laf-server) | `master` | — | 🔴 **NADA en 20 grafías NI en README** | — | **El único agente de la clase que no declara en ningún canal** |

🔑 **Tres de los `cyanheads/*` sirven el MISMO cuerpo de 11.317 B.** Es el texto Apache-2.0 verbatim: no
es un triple conteo, es el mismo autor publicando tres servidores con la misma concesión — la distinción
que `retail 89-D4` compró cara (*«el cuerpo más duplicado es el GPL-3.0 verbatim de 45 repositorios
distintos: 45 concesiones reales, no una contada 45 veces»*).

### `Receta P146-1` ya pagó: 4 de 26 ramas por defecto NO son `main` ni `master`

**`trunk`** (`apache/ofbiz`) · **`2.2`** (`krayin/laravel-crm`) · **`develop`** (`openscope/openscope`,
`gmb-eudi/go-eudi-rpcert`) · **`dev`** (`hove-io/navitia`, `darkrei08/cron-alloggiati-web`). **Seis
repositorios con cuatro ramas distintas de la adivinada.** La nominación 6 de la 145 costaba **una
llamada por repo** y convirtió seis ceros ambiguos en seis lecturas. ⇒ **se aplica a toda sonda de la
flota, no sólo a `travel`.**
