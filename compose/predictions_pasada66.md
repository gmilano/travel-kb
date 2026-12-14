# Sobre sellado — pasada 66 (travel)

**Sellado:** 2026-12-14T14:52Z, **ANTES** de la primera llamada a `WebSearch` **y** antes de la primera a
`search/repositories`. Canales usados antes de sellar, declarados: `grep` local sobre la KB (virginidad de
tokens), `git ls-remote --symref` (existencia de 8 repositorios), `git clone --filter=blob:none --no-checkout`
+ `ls-tree` (identificación de corpus, **sin medir divergencia**), y `git cat-file blob | sha256sum` para los
cuatro ficheros de la obligación 4.

## Obligación 4 — bytes del plano NO escritos por mí, tomados ANTES de sellar

Repositorio `amadeus4dev/amadeus-open-api-specification`, `HEAD` = `d64e4c75f6f1a352824cddead504b3d582bc1b53`.

| Fichero | `sha256₂₄` del blob | Longitud |
| --- | --- | --- |
| `spec/json/AirlineCodeLookUp_v1_swagger_specification.json` | `fd600cdf1261c1acee0a422e` | 11.096 B |
| `spec/yaml/AirlineCodeLookUp_v1_swagger_specification.yaml` | `ed68bc6666b9c463d5189f09` | 8.201 B |
| `spec/json/FlightOffersSearch_v2_swagger_specification.json` | `14e05234d4aca5dfda59f95a` | 83.087 B |
| `spec/yaml/FlightOffersSearch_v2_swagger_specification.yaml` | `9e775e3ab590c11dd620fc20` | 61.721 B |

## Cómo resuelvo la tensión ⛔ / hueco (3) de la pasada 65, declarado antes de medir

La 65 dejó **la ley** (*un emisor, un valor normativo, dos serializaciones paralelas que él mismo mantiene;
¿dicen lo mismo?*) y además señaló un corpus que su propia lista ⛔ marca como medido. Resuelvo así, y se
juzgue: la entrada ⛔ prohíbe reabrir **la pregunta medida** —*el contenedor `swagger 2.0`/`openapi 3.x` y el
reparto artefacto × peldaño*—, no los ficheros; la pregunta de **CONTENIDO** es el hueco (3), declarado
abierto por la propia 65 y **nunca medido**. ⇒ **Primario: los 40 gemelos de Amadeus, por contenido.**
Y para honrar *cambiar el ejemplo*: **se buscará un SEGUNDO emisor con gemelos en plano virgen** (datos de
referencia aeroportuaria), ya sondeado en parte **con resultado negativo antes de sellar**:
🔴 `datasets/airport-codes` **no tiene gemelo JSON** (sólo `data/airport-codes.csv` + `datapackage.json` de
metadatos), `mwgg/Airports` sólo `airports.json`, `davidmegginson/ourairports-data` sólo CSV,
`ip2location/ip2location-iata-icao` un único CSV. **Pre-declaro la rama: si no aparece un segundo par, el
resultado se publica como n=1 emisor y se dice, sin inflarlo.**

## Auditoría de SIMETRÍA del criterio, ANTES de correrlo (obligación 1, nueva y central)

El comparador enfrenta dos clases, `JSON` y `YAML`. Enumero los modos **antes** de ejecutar:

| Modo | ¿Existe en JSON? | ¿Existe en YAML? | ¿Simétrico? |
| --- | --- | --- | --- |
| No parsea | sí | sí | ✅ |
| Clave presente aquí y ausente allá | sí | sí | ✅ (se cuentan **las dos direcciones** por separado) |
| Mismo camino, valor distinto | sí | sí | ✅ |
| Tipo distinto en el mismo camino | sí | sí | ✅ |
| Gemelo ausente | sí | sí | ✅ |
| Duplicado de clave silencioso | **sí** (JSON: último gana) | **sí** (PyYAML: último gana) | ⚠️ **igual pero invisible en ambos ⇒ se mide aparte contando claves crudas** |
| Orden de claves | sí | sí | ✅ **se normaliza y NO cuenta como divergencia (rama (e))** |

🔧 **Reparto de modos: 5 simétricos, 1 normalizado a cero, 1 invisible en ambas clases.** No hay modo que
sólo pueda fallar en una clase ⇒ el criterio pasa la auditoría de simetría. **Si al correrlo los fallos se
concentran > 90 % en una sola clase, se sospecha del instrumento ANTES que del dato** (lección de `C6`, §484).

## Normalización declarada por adelantado (obligaciones 7 y 8)

Comparación sobre **ÁRBOL**, nunca sobre texto. Normalización: parseo a estructura Python, claves ordenadas
recursivamente, y el hash de árbol se publica como `sha256₁₂` de `json.dumps(sort_keys=True, separators=(',',':'),
ensure_ascii=False)`. **Todo hash de este sobre y de la pasada va con su normalización.** Para licencias, el
par (longitud, hash) se publica **crudo, normalizado a LF y normalizado sin espacios en final de línea**.

⚠️ **Rama (b) PRE-DECLARADA Y YA DISPARADA ANTES DE SELLAR:** no hay lector de YAML en la biblioteca estándar.
**Dependencia declarada: PyYAML 6.0.3 sobre CPython 3.13.18**, `yaml.safe_load`. Un desacuerdo entre
parseadores no es un desacuerdo entre ficheros, y por eso el recuento de divergencia se publicará **separando
«difiere el árbol» de «no parsea»**.

## Predicciones

| id | Predicción | Rama indecidible pre-declarada |
| --- | --- | --- |
| `66-P1` | **El emparejamiento por nombre da 40/40**, y en particular **`HotelBooking_v2_Swagger_specification` SÍ tiene gemelo YAML** ⇒ la celda (d) de la 65 (*«artefacto con gemelo ausente»*) queda **VACÍA** y su afirmación *«sin gemelo YAML»* queda **REFUTADA**. Conté 40 y 40 en el árbol antes de sellar, pero **no he comprobado el emparejamiento nombre a nombre** | Si el emparejamiento falla por **mayúscula/minúscula** y no por ausencia, se dice que el fallo es **del nombre, no del catálogo** |
| `66-P2` | **La rama (a) SE DISPARA:** ≥ 90 % de los commits que tocan un `.json` tocan su `.yaml` **en el mismo commit** ⇒ el diseño mide **la HERRAMIENTA**, no al emisor, y así se publica | Si el co-commit < 90 %, el mantenimiento paralelo es real y la divergencia es atribuible **al emisor** |
| `66-P3` | **H1 es FALSA** (divergencia NO nula) y el patrón es **H3 ERRÁTICO**: entre **1 y 10 de 40** pares divergen en árbol, **sin** firma común. Umbrales fijados ya: 0 ⇒ H1; ≥ 20/40 con firma idéntica ⇒ H2; 1–19 sin firma ⇒ H3 | Si divergen los 40 por una causa única de serializador (p. ej. todo número a cadena), **eso es H2 y se concede** |
| `66-P4` | **Ningún formato es uniformemente más completo**: no habrá dirección sistemática (ni «JSON siempre mayor» ni «YAML siempre mayor») en el conteo de claves de árbol | Si un formato gana en 40/40, se concede dirección y se nombra |
| `66-P5` | **El texto difiere en 40/40 y el árbol NO** ⇒ la rama (e) se dispara y se dice explícitamente que *diferencia de formato ≠ divergencia* | — |
| `66-P6` | **El token del plano NO es homógrafo**, rompiendo la racha de 5: `airport codes` / `iata icao` darán **≥ 7 de 10 filas de cabeza genuinamente de viaje** | Si el token resulta homógrafo, **la regla de la KB gana por sexta vez** y se concede |
| `66-P7` | **El plano de DATOS se licencia por dedicación al dominio público** (Unlicense / CC0 / ODbL / PDDL) **más que por MIT**, al revés que los planos de código de esta KB. Y: **ninguna longitud se promueve a constante** | Si sólo se lee un fichero de licencia por bytes, **no se adjudica** la parte de longitudes |
| `66-P8` | **EMEA conserva al emisor** (Amadeus) también en el eje de contenido; **LATAM = 0 emisores** con control intra-región **nuevo** (no `despegar`, saturado); **APAC: lector sí, emisor no** | Si aparece un emisor LATAM de gemelos, `R65-5` queda refutada y se dice |
| `66-P9` | **0 placeholders reales**; ancla exacta `^## Opportunities by region$` **exactamente 1 vez**; subcadena laxa **> 36** (la 65 midió 35, hoy ya mide 36) | — |
| `66-P10` | **Mi defecto de sonda estará en la NORMALIZACIÓN de la comparación** (obligación 8), no en la red ni en el emparejamiento | Si no aparece defecto, **se declara que no apareció** y no se inventa uno |

## Dos denominadores, comprometidos por adelantado (obligación 3)

Se publicarán **`pares clasificados`** y **`pares NO CLASIFICABLES`** por separado, y dentro de los no
clasificables se distinguirá **«no parsea JSON»**, **«no parsea YAML»** y **«gemelo ausente»**, con su
**listado crudo y los primeros bytes de al menos una muestra** (obligación 2).
