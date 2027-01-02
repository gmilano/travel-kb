---
industry: travel
region: Global
updated: 2027-01-02
---

# 🧭 ÍNDICE — CAPACIDAD → `fichero:línea`

> **Creado en la pasada 195** porque `194-P1` lo demostró necesario: **10 de 20 hallazgos candidatos
> de la 194 ya estaban en la KB**, y los tres re-descubrimientos más caros (117, 55 y 20 pasadas)
> **no los habría encontrado un `grep` por el nombre del hallazgo, porque ese nombre no se conoce de
> antemano.** `C1` se encontró buscando *«CLAUSULA»* — el nombre que usa el CÓDIGO, no el que usa quien
> pregunta. **Este índice traduce de lo segundo a lo primero.**
>
> 🔴 **Antes de nominar una capacidad o de escribir un hallazgo, se consulta este fichero**
> (`Patrón 508`, `193-D3`). Una capacidad que ya está **se cita con `fichero:línea`; no se re-construye.**
>
> **Cómo se construyó, y por qué se puede re-construir:** `compose/code/p195-indice/construye195.py`
> **enumera los 883 instrumentos `.py`/`.sh` del árbol** y, por cada capacidad, emite la
> implementación **más antigua** (canónica) y la **más reciente**. No parte de ninguna lista de
> hallazgos. **Toda ruta y toda línea emitidas se comprueban al construir** (`184-D1`): el constructor
> aborta si una no existe.
>
> ⚠️ **Límite declarado:** la columna *«se busca como»* **la escribió una persona**, no el árbol. Es la
> superficie de consulta del índice y es su punto débil: mide lo bien que están elegidas esas palabras.
>
> **Consulta:** `bash compose/code/p195-indice/recupera195.sh`, o a mano sobre
> `compose/code/p195-indice/indice195.json` y `entidades195.tsv`.

## Por qué hay DOS mitades, que es el hallazgo de `195-P1`

🔑 **Los 10 candidatos de la 194 NO son una población, son dos:**

| Clase | Cuántos de los 10 | Dónde vive | Clave de índice |
|---|---|---|---|
| **CAPACIDAD** (una operación implementada en código) | **4** (`C1`, `C2`, `C7`, `C12`) | `compose/**/*.py`, `*.sh` | la operación |
| **ENTIDAD** (un hecho sobre un repo, una norma o una cifra) | **6** (`C3`, `C6`, `C8`, `C9`, `C10`, `C11`) | los 8 ficheros de contenido | el nombre propio |

**Un índice de instrumentos no puede recuperar un hecho sobre Canadá, y un índice de entidades no
puede recuperar un clasificador.** Por eso este fichero tiene las dos mitades y no una.

## Mitad 1 — CAPACIDADES (instrumentos)


### clasificador de licencia

| Capacidad | Se busca como | Canónica (más antigua) | Más reciente | Ficheros que la tocan |
|---|---|---|---|---|
| **clasificar por CLAUSULA (concesion sin linea de titulo)** | clasificar por el cuerpo y no por el titulo; licencia sin cabecera; MIT sin titulo | `compose/lector_concesion_v7.py:68` | `compose/code/p194-grep/grep194.sh:18` | 46 |
| **clasificar por CABECERA / linea de titulo** | leer la familia de la primera linea; titulo de la licencia | `compose/lector_concesion_v2.py:13` | `compose/code/p194-cuerpo/denominador194.py:4` | 227 |
| **resolver PUNTERO (el fichero remite a otro)** | el LICENSE apunta a otro fichero; licencia por referencia | `compose/lector_concesion_v3.py:75` | `compose/code/p194-cuerpo/clausula194.py:43` | 99 |
| **detectar NEGACION / anti-concesion (propietario)** | proprietary; todos los derechos reservados; no concede | `compose/lector_concesion_mod.py:47` | `compose/code/p193-concesion/aplica193b.py:16` | 115 |
| **separar AUSENCIA de NO-CONCESION (SIN DATO)** | una ausencia no es un valor; no hay fichero de licencia; UNKNOWN | `compose/pass46_icvp_dual_model_router.py:18` | `compose/code/p193-concesion/aplica193b.py:35` | 24 |
| **barrido de GRAFIAS del fichero de concesion** | LICENSE LICENCE COPYING minuscula; cuantos nombres de fichero probar | `compose/lector_concesion_v2.py:15` | `compose/code/p194-archivados/marca194c.py:11` | 123 |
| **clasificar por MANIFIESTO (pyproject/Cargo)** | licencia declarada en el manifiesto del paquete | `compose/pasada57_tres_locus_licencia.py:16` | `compose/code/p191-concesion/otrocanal191.py:14` | 53 |
| **PERTENENCIA al corpus (que NO es una concesion)** | fichero de parametros de plantilla; NOTICE; 404 guardado como licencia | `compose/pasada87_serie_ruido.py:30` | `compose/code/p194-alias/prosa194_union32.py:3` | 43 |

### canal de red

| Capacidad | Se busca como | Canónica (más antigua) | Más reciente | Ficheros que la tocan |
|---|---|---|---|---|
| **existencia de un repositorio ajeno** | saber si un repo existe; comprobar un slug; HEAD de un repositorio | `compose/lector_concesion_v2.py:131` | `compose/code/p192-archivados/barre192.sh:8` | 107 |
| **codigo HTTP de una URL cruda** | comprobar si una URL da 404; verificar un enlace; curl -sI NO sirve | `compose/lector_concesion_mod.py:61` | `compose/code/p193-concesion/grafias193.sh:9` | 155 |
| **estrellas / pushed_at / archived / licencia del API** | cuantas estrellas tiene; cuando fue el ultimo push; esta archivado | `compose/pasada77_licencia_por_bytes.py:8` | `compose/code/p194-archivados/barre194.sh:20` | 162 |
| **descargar el CUERPO de un fichero de concesion** | bajar el LICENSE; leer el fichero de licencia de verdad | `compose/lector_concesion_mod.py:60` | `compose/code/p193-concesion/grafias193.sh:12` | 180 |

### lector de tabla

| Capacidad | Se busca como | Canónica (más antigua) | Más reciente | Ficheros que la tocan |
|---|---|---|---|---|
| **leer FILAS de tabla Markdown de la KB** | contar filas de catalogo; recorrer las tablas de agents/top.md | `compose/denominadores.py:63` | `compose/code/p194-archivados/marca194c.py:43` | 155 |
| **contar MENCIONES en prosa (con frontera derecha)** | cuantas veces se cita un slug; menciones de un repo en el texto | `compose/pasada101_dos_dominios.py:82` | `compose/code/p194-archivados/marca194c.py:42` | 27 |
| **recuperar el SLUG de una fila o de un nombre de cuerpo** | sacar owner/repo de un nombre de fichero; des-duplicar cuerpos | `compose/denominadores.py:46` | `compose/code/p194-grep/grep194.sh:25` | 19 |
| **detectar MARCAS de estado en una fila (archivado/dormido)** | ya esta marcado como archivado; buscar la marca en la fila | `compose/denominadores.py:40` | `compose/code/p194-archivados/marca194c.py:5` | 35 |
| **serie de ruido: maximo local por ETIQUETA** | que id de ruido toca; maximo local publicado | `compose/denominadores.py:72` | `compose/code/p175-ocupacion/ocupacion_v3.sh:3` | 102 |

## Mitad 2 — ENTIDADES (contenido)

Construida por `compose/code/p195-indice/entidades195.py` enumerando los **8 ficheros de contenido**.
**5.000 entradas**, tres clases, en `compose/code/p195-indice/entidades195.tsv`
(`clase · entidad · apariciones · primer_locus · último_locus`):

| Clase | Entradas | Qué indexa | Clave |
|---|---|---|---|
| **SLUG** | **4.256** | `owner/repo` citado en cualquier tabla o prosa | el slug, en minúsculas |
| **CIFRA** | **712** | toda cifra en negrita con unidad (`%`, `M USD`, `M$`, `M€`…) | el texto de la cifra |
| **NORMA** | **32** | normas y jurisdicciones (`Reglamento (UE) 2024/1689`, `AI Act`, `AIDA`, `ETIAS`, `EES`, `ODbL`, `LGPD`, `GDPR`…) | el nombre de la norma |

🔴 **Y el límite medido de esta mitad, que es asimétrico:** `SLUG` y `NORMA` tienen **clave canónica**
(el nombre propio) y se consultan en exacto. **`CIFRA` NO la tiene:** su clave es el texto del valor,
mientras que **el SUJETO de la cifra vive en otra celda de la misma fila**. `C10` se indexa como
`5 % del pib regional para 2030` **y también** como `5 % para 2030`, y **sólo la primera** contiene la
palabra *PIB* que usaría quien busca. ⇒ **Una cifra se recupera por subcadena o no se recupera.**
⚠️ **Por eso `recupera195.sh` consulta entidades por SUBCADENA y nunca por igualdad** (`195-D3`).

## Cómo se comportó el índice contra los 10 candidatos de la 194 (`195-P1`)

**10 de 10 recuperados.** Salida íntegra en `compose/code/p195-indice/recupera195.txt`.

| # | Candidato | Mitad | Entrada del índice | Locus devuelto |
|---|---|---|---|---|
| `C1` | clasificar por el cuerpo, no por el título | CAPACIDAD | clasificar por `CLAUSULA` | `compose/lector_concesion_v7.py:68` |
| `C2` | `curl -sI` da `200` sobre un 404 | CAPACIDAD | código HTTP de una URL cruda | `compose/lector_concesion_mod.py:61` |
| `C3` | `wcampbell0x2a/asterix-rs` es MIT sin título | ENTIDAD · SLUG | 15 apariciones | `agents/top.md:13280` |
| `C6` | `Quittio/quittio` sin clasificar | ENTIDAD · SLUG | 18 apariciones | `agents/top.md:837` |
| `C7` | `git ls-remote` como canal de existencia | CAPACIDAD | existencia de un repositorio ajeno | `compose/lector_concesion_v2.py:131` |
| `C8` | `apache/ofbiz` no es renombre sino escisión | ENTIDAD · SLUG | 166 apariciones | `agents/top.md:10119` |
| `C9` | Canadá sin estatuto federal; AIDA murió | ENTIDAD · NORMA | 7 apariciones | `agents/trending.md:1085` |
| `C10` | ONU Turismo: 5 % del PIB regional para 2030 | ENTIDAD · CIFRA | 1 aparición | `intel/trends.md:36997` |
| `C11` | fechas escalonadas del Reglamento 2024/1689 | ENTIDAD · NORMA | 11 apariciones | `intel/market.md:4907` |
| `C12` | un detector de marcas estrecho infracuenta | CAPACIDAD | detectar MARCAS de estado en una fila | `compose/denominadores.py:40` |

🔴 **Y lo que hay que leer con el 10 de 10 al lado:** la **primera** versión de `recupera195.sh`
devolvió **8 de 10**, y **los dos fallos eran del consultor, no del índice** (`195-D3`): igualdad
exacta en entidades y primer-match-gana en capacidades. **Con 8 la cota también salía ACIERTO**, así
que **el marcador no habría delatado el defecto**: lo delató auditar los dos extremos antes de leer el
veredicto (`184-D3`).

