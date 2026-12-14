---
industry: travel
region: Global
updated: 2026-12-14
---

# 🔮 Sobre sellado — pasada 71 (2026-12-14)

**Encargo heredado de la pasada 70 (§13, nominación):** *cuando un emisor publica el MISMO dato en dos
formatos de distinta EXPRESIVIDAD DE TIPOS, ¿cuál de los dos se convierte en el CONTRATO DE FACTO, y quién
paga la diferencia?* **La 70 nombró la LEY y dejó el ejemplo libre. Esta pasada cambia el ejemplo.**

## Plano elegido y por qué (virginidad medida, no recordada)

**Plano: la información meteorológica aeronáutica de aeródromo de la OMM/OACI.** Un solo emisor normativo
publica el MISMO dato —la observación o el pronóstico de un aeródromo— en **tres** formatos de expresividad
de tipos muy distinta:

| Formato | Qué es | Expresividad de tipos | Antigüedad relativa |
| --- | --- | --- | --- |
| **TAC** (METAR / SPECI / TAF) | una cadena codificada de una línea | **ninguna**: todo es texto posicional | el más antiguo |
| **BUFR** (FM-94) | binario dirigido por tablas de descriptores | **alta**: tipo, escala y unidad en tabla | intermedio |
| **IWXXM** | XML/GML con XSD | **alta**: tipo, unidad, `nilReason`, validable | el más nuevo, y el **exigido** por el Anexo 3 de OACI para el intercambio internacional |

**Virginidad medida sobre el corpus de 70 pasadas** (`grep -roF`, ficheros/apariciones):
`IWXXM` **0/0** · `BUFR` **0/0** · `WMO` **0/0** · `Annex 3` **0/0** · `avwx` **0/0** · `Aviation Weather`
**0/0** · `METAR` **1/1** (una fila de MCP de 7★ en `agents/top.md:5061`). 🔴 **Se descartó el primer ejemplo
—NeTEx/GTFS— POR MEDICIÓN y no por memoria: `netex` **18**, `GTFS` **137** y la pasada 56 ya declaró que
«la capa de FORMATO ya estaba censada». Se conserva la ley y se cambia el ejemplo, por 31.ª pasada.**

## DADOS — censo PRE-SELLO de la variable independiente (obligación 1), canal `git` exclusivamente

Medido **antes** de sellar, sin `WebSearch`, sin `search/code` y sin `search/repositories`, con
`git ls-remote --symref` y `git clone --filter=blob:none --no-checkout` + `git ls-tree`:

| Repositorio | Rama por defecto | Ficheros en árbol | rutas `metar|taf` | rutas `iwxxm` | rutas `bufr` |
| --- | --- | --- | --- | --- | --- |
| `wmo-im/iwxxm` | `master` | 384 | 16 | **95** | 5 |
| `wmo-im/BUFR4` | `master` | 623 | 0 | 0 | **577** |
| `avwx-rest/avwx-engine` | `main` | 174 | **21** | 0 | 0 |
| `mivek/python-metar-taf-parser` | `main` | 85 | **46** | 0 | 0 |
| `python-metar/python-metar` | `main` | 38 | **11** | 0 | 0 |
| `zealoushacker/aviation-weather-mcp` | `main` | 27 | 0 | 0 | 0 |
| `ecmwf/eccodes` | **`develop`** | (no clonado aún) | — | — | — |

**Controles negativos de existencia, muertos:** `wmo-im/iwxxm-inexistente-control`,
`noaa/metar-control-falso` (y `mivek/metar-taf-parser` resultó MUERTO, se corregirá por censo, no por nota).
**Hecho pre-sello que fija el diseño: los tres consumidores de TAC traen CERO rutas `iwxxm` y CERO `bufr`
⇒ la rama (a) de la nominación —consumidor que usa los dos formatos y no discrimina— no ha disparado todavía.**

🔴 **Confusión declarada ANTES de medir, por la rama (g) de la nominación: `wmo-im` es dueño de las tablas
BUFR Y de los esquemas IWXXM. El brazo BUFR-contra-IWXXM está CONFUNDIDO por dueño común de tooling ⇒ (H2) y
(H3) no se separan ahí. La comparación decisiva es TAC contra {BUFR, IWXXM}, y así se publicará.**

## Hipótesis selladas (sólo la hipótesis, nunca el dato)

- **(H1)** gana el formato **más barato de arrancar** ⇒ TAC arrasa y la expresividad pierde siempre.
- **(H2)** gana el formato con **generador de bindings / tooling oficial** ⇒ IWXXM o BUFR deberían ganar.
- **(H3)** gana el **primero publicado**, por inercia pura ⇒ TAC primero y, entre los tipados, **BUFR > IWXXM**.
- **(H6)**, añadida y sellada aquí: gana el formato **EXIGIDO por la norma** ⇒ IWXXM ≥ TAC.

**Tabla de decisión pre-declarada (se publica el veredicto que salga, sin reinterpretar):**

| Orden medido de consumidores públicos | Veredicto que me obligo a publicar |
| --- | --- |
| TAC ≫ IWXXM > BUFR | **(H1) gana; (H2) REFUTADA** —IWXXM tiene bindings oficiales y pierde—; (H3) sólo explica TAC |
| TAC ≫ BUFR > IWXXM | **(H3) gana**: la inercia ordena los tres |
| IWXXM ≥ TAC | **(H6) gana**: el mandato vence al coste de arranque |
| cualquiera con ≤2 consumidores en un brazo | **INCONTESTABLE por población** (rama (f)): se publica el censo crudo |

## Predicciones falsables

| # | Predicción |
| --- | --- |
| `71-P1` | Los consumidores públicos de **TAC** superan a los de **IWXXM** en **al menos 10×** por recuento de repositorios |
| `71-P2` | **Ningún** consumidor orientado a VIAJE (app de pasajero, agente, MCP) lee IWXXM; lo que toque IWXXM será infraestructura meteorológica |
| `71-P3` | Existe **al menos un** repositorio público que traduce el formato tipado **HACIA ABAJO** (IWXXM→TAC/JSON) ⇒ la diferencia la paga una **capa de adaptación**, no una migración |
| `71-P4` | **0 de N** consumidores de TAC validan contra esquema alguno: parten la cadena con regex o con corte posicional |
| `71-P5` | En la API del emisor operativo (`aviationweather.gov`) el formato **por defecto** del endpoint no es IWXXM |
| `71-P6` | El repositorio de esquemas del propio emisor (`wmo-im/iwxxm`, **16 rutas `metar|taf` medidas antes de sellar**) contiene cadenas **TAC** dentro de sus propios ejemplos ⇒ control INTRA-FUENTE: el emisor del formato tipado documenta con el formato sin tipos (obligación 9) |
| `71-P7` | **≥1** de la cabeza del token `metar` **no trae fichero de licencia en absoluto** |
| `71-P8` | El token `metar` está contaminado: **≥2** de los 12 primeros **no son** meteorología aeronáutica |
| `71-P9` | Los tres analizadores de TAC **discrepan en al menos un detalle semántico** del mismo campo (valor ausente, `CAVOK`, visibilidad vertical o `////`), leído por bytes |
| `71-P10` | El emisor publica tooling oficial para IWXXM (esquemas y/o validador) **y aun así pierde** ⇒ el brazo (H2) queda medido, no supuesto |

## Ramas INDECIDIBLES pre-declaradas (heredadas de la nominación + propias)

- **(a)** consumidor que use los DOS formatos → **se excluye** y se dice cuántos se excluyeron.
- **(b)** formato sin consumidores públicos → **no hay comparación**: censo crudo.
- **(c)** el reparto se lee del **código del consumidor**, nunca del README del emisor.
- **(d)** celda nombrada por adelantado que puede quedar vacía: **«nadie consume el formato tipado»**.
- **(e)** obligación 1 cumplida arriba: censo por canal `git` antes de sellar.
- **(f)** ≤2 consumidores por formato ⇒ comparación **INCONTESTABLE** y se declara.
- **(g)** dueño común de tooling ⇒ **ya disparada** para BUFR↔IWXXM (`wmo-im`), declarada arriba.
- **(h)** propia: si `aviationweather.gov` no resuelve (noveno fallo consecutivo de host primario en esta
  flota), `71-P5` se contesta **por código de consumidor o no se contesta**, y se dice cuál de las dos.

## Lo que esta pasada NO va a predecir, por obligación heredada

🔧 **Obligación 6 de la pasada 70: no se predice sobre LONGITUDES de licencia en ninguna dirección** —ni que
se repita, ni que no se repita—. **Se publicará el par (longitud, hash) como INSTANCIA.** La pasada 70 fue
refutada exactamente ahí y la obligación nace de ese fallo.
