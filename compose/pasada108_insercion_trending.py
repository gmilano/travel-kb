#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPEND fechado en los dos `trending.md` -- pasada 108. APPEND-ONLY: la historia queda debajo.
🔴 Obligacion 113: anclaje con CONTEO de coincidencias, aborta si no es 1.
"""
import io, sys, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def prepend(f, ancla, bloque):
    t = io.open(f, encoding="utf-8").read()
    n = t.count(ancla)
    print(f"  {f}: ancla -> {n} coincidencia(s) (se espera 1)")
    if n != 1: sys.exit(f"🔴 ABORTA obligacion 113: {n} coincidencias en {f}")
    io.open(f, "w", encoding="utf-8").write(t.replace(ancla, ancla + bloque, 1))
    print(f"  ✅ PREPEND {f} (+{bloque.count(chr(10))} lineas)")

A_AG = "> (hasta hoy los dos archivos eran copias idénticas; desde este ciclo son distintos).\n\n\n"
prepend("agents/trending.md", A_AG, """
## 2026-12-29 — pasada 108: 🥇🥇🥇 **el filtro de dominio de esta KB RECHAZA 20 de 55 artefactos de viaje reales, y los 20 son el MISMO estrato**

> **Serie de ruido #48** (`compose/pasada108_serie_ruido.py`), **obligación 124**:
> `compose/pasada107_ruido_resultado.json` campo `serie` = **47** ⇒ **#48**. **No del campo `travel: 23`**
> (**25 ids por debajo**; octava pasada consecutiva en que la regla de flota leída literal daría mal aquí).
> **Aciertos crudos de colisión: 0.** Slugs ya en la KB: **1.806**.

### 🥇🥇🥇 `pertenece()` tiene un 36,4 % de falso negativo, y no es ruido: es un AGUJERO CON FORMA

`108-P1b` midió el filtro de admisión de esta KB contra un **oro etiquetado A CIEGAS** (procedimiento sellado:
extraer `(slug, desc, estrellas)` **descartando en código** el campo `motivo` y la pertenencia a `si`/`no`,
etiquetar a mano, y **sólo entonces** unir con el veredicto). **Resultado: 20 falsos negativos de 55 positivos
de oro = 0,3636**, contra un bar sellado de ≥ 0,25. ✅

🔑 **Y lo que importa no es la tasa, es que los 20 son el MISMO estrato: autobús y horario británico.**
`DOMINIO` contiene `rail`, `ferry`, `transit`, `gtfs`, `ndc` — **y no contiene `bus`, `timetable`, `transport`,
`tube`, `coach`, `stop` ni `route`.** Por eso cae `bustimes/bustimes.org` (**149★, el repositorio con más
estrellas del lote**), y con él `bristolbusbot`, `london-tube`, `bussin`, `pytxc`, `transidate`, `txc-suite` y
trece más.

| Filtro | Falso negativo sobre los 55 | Falso positivo sobre los negativos |
|---|---|---|
| **`pertenece()`** (el que admite hoy) | **20 / 55 = 0,3636** | 0 / 3 |
| **filtro de CAPA sobre la descripción** | **9 / 55 = 0,1636** | 0 / 3 |

**`108-P1c` ACIERTO: la capa MÁS QUE MITAD el falso negativo sin pagar un solo falso positivo** (obligación 110,
las dos direcciones medidas y publicadas). ⇒ `Patrón 163`.

### 🔴 El oro NO TIENE CLASE NEGATIVA, y eso contesta la nominación 2 desmontándola

`108-P1a` selló que los positivos de oro caerían en **[0,30 , 0,80] de 58** y midió **55 de 58 = 0,9483**:
🔴 **REFUTADA por el lado alto.** **Los únicos 3 negativos son fichas de perfil de API auto-generadas
(`api-evangelist/{virgin-atlantic,jetblue,breeze-airways}`), y con 3 miembros el gate de la obligación 134 es
IMPUNTUABLE.**

🔑 **La razón es estructural y vale como respuesta a la nominación 2 de la 107: una aguja que es el NOMBRE
PRECISO DE UNA NORMA (`TransXChange`, `IATA NDC`) devuelve casi sólo artefactos de dominio. El canal de agujas
NO PUEDE producir una clase negativa difícil, porque su precisión es justo lo que la hace productiva.**
**La clase negativa difícil hay que construirla en otro canal — y la 107 ya nombró cuál: las fichas de
marketing que la 106 auditó.**

### 🔴 Y las ocho consultas obligadas: cero nuevos por SEGUNDA pasada consecutiva

**`108-P5a` ACIERTO (novena consecutiva): las 4 consultas regionales devolvieron CERO repositorios.**
**`108-P5b` ACIERTO (segunda consecutiva): las 4 globales devolvieron CERO NUEVOS.** Los candidatos que la
prensa global nombra —`zero-to-mastery/travel-guide`, `carlyrichmond/context-engineering-ai-agent`,
`Trunks820/Yuntu`, `michaelpersonal/trip-optimizer`— **estaban YA los cuatro publicados aquí** (verificado por
`grep` en los ocho ficheros). 📌 **Ninguna fila de agente nueva esta pasada, y se dice en vez de rellenar.**
""")

A_RP = "> ciclo tienen contenido distinto.\n\n\n"
prepend("repos/trending.md", A_RP, """
## 2026-12-29 — pasada 108: **seis agujas de norma devuelven 7 repos donde dos devolvieron 36, y una de las seis es un HOMÓNIMO con 25.597 resultados**

### 🔴 Las tres mitades de `108-P2`, las tres REFUTADAS, y la refutación es el hallazgo

La nominación 3 de la 107 decía *«la aguja es el canal productivo; úsese como tal»* después de que
`TransXChange` e `IATA NDC` dieran **34 repos nuevos de 36 de dominio**. Esta pasada sondeó las **seis normas
que quedaban**:

| Aguja | `total_count` | Devueltos | De dominio | **Nuevos para la KB** |
|---|---|---|---|---|
| `ATOC CIF` | 4 | 4 | **3** | **1** |
| `SIRI` | **25.597** | 30 | **0** | **0** |
| `TransModel` | 40 | 30 | **0** | **0** |
| `DATEX II` | 54 | 30 | **2** | **1** |
| `IATA ONE Order` | 2 | 2 | **1** | 0 |
| `EDIFACT PNR` | 2 | 2 | **1** | 0 |
| **TOTAL** | — | **98** | **7** | **2** |

- **`108-P2a`** bar *clase DECENAS (10–99)* de dominio ⇒ **7** 🔴 **REFUTADA por el lado BAJO.**
- **`108-P2b`** bar *≥ 5 nuevos* ⇒ **2** 🔴 **REFUTADA.**
- **`108-P2c`** bar *entre 1 y 4 de las seis dan < 5 de dominio* ⇒ **6 de 6** 🔴 **REFUTADA por el lado ALTO.**

🔑 **Las tres juntas dicen una cosa: el canal de agujas NO es productivo — fueron productivas DOS AGUJAS.**
**La 107 generalizó de n = 2 y esta pasada lo midió a n = 8: 34 nuevos de dos agujas, 2 nuevos de las otras
seis.** ⇒ `Patrón 164`.

### 🥇🥇 `SIRI` — un modo NUEVO de aguja mal formada, y la abundancia es el síntoma

Esta KB tenía una sola regla para esto: **`total_count = 0` ⇒ aguja mal formada, no inventario ausente**
(obligación 82). **`SIRI` devolvió `total_count = 25.597` y CERO repositorios de dominio.** Los diez primeros
son `homebridge/homebridge` (25.595★), `NSRingo/iRingo`, `omlahore/RemoveMacAI`, `Yue-Yang/ChatGPT-Siri`…
**todos sobre el asistente de voz de Apple.** `TransModel` repite el mecanismo contra la metalurgia:
*«Austenite-ferrite TransModel 2.0 for predicting austenite-ferrite phase transformations in low-alloyed
steels»*.

🔑 **Una aguja puede estar mal formada por HOMONIMIA, y la homonimia NO SE PARECE AL CERO: se parece a la
ABUNDANCIA.** 🔴 **`SIRI` es, además, la norma que el propio léxico de capa de esta KB nombra — estaba en el
vocabulario y nunca se había usado como aguja. El vertical la conoce; el buscador no la puede ver.**
⇒ `Patrón 165`.

### ✅ Los repositorios NUEVOS, con la licencia LEÍDA DE LOS BYTES (no del badge)

**Seis filas nuevas verificadas, y las seis entran por agujas que `pertenece()` habría tirado.** Lector v4 con
`%{http_code}` obligatorio, **15 grafías × 2 ramas**, versión atada y contraste de huella:

| Repo | Licencia (leída del fichero) | Bytes · sha₁₂ | ★ | Último push | Qué es |
|---|---|---|---|---|---|
| [`hupe1980/datex2`](https://github.com/hupe1980/datex2) | **MIT OR Apache-2.0** (dual) | 1.069 B `4c4675e2e656` + 11.343 B `17639e28e922` | 0 | **2026-12-29** | DATEX II (norma europea de tráfico y viaje por carretera) como tipos Rust: leer, *stream* y escribir |
| [`Spillgebees/Transmodel`](https://github.com/Spillgebees/Transmodel) | **EUPL-1.2** | 13.792 B `57fb42fbcd0b` | 3 | 2026-12-03 | *Bindings* XML C# fuertemente tipados para **NeTEx y SIRI** |
| [`cdvcz/datex2`](https://github.com/cdvcz/datex2) | **BSD-3-Clause** | 1.514 B `5a0911deb394` | 11 | ⚠️ 2015-01-26 | DATEX II para Java. **~11,9 años sin push: substrato, no dependencia** |
| [`simonrankine/cifter`](https://github.com/simonrankine/cifter) | **Apache-2.0** | 11.357 B `c71d239df917` | 0 | ⚠️ 2020-09-17 | Parser de ficheros ATOC CIF en Python 3 |
| [`heuristic-pedals/atoc2gtfs`](https://github.com/heuristic-pedals/atoc2gtfs) | **MIT** | 1.073 B `e0d88d87bc0f` | 1 | ⚠️ 2024-03-03 | Conversor ATOC.CIF → GTFS en Rust |
| [`AlanMFortunaR/PNRGOVParser`](https://github.com/AlanMFortunaR/PNRGOVParser) | **Unlicense** | 1.211 B `6b0382b16279` | 0 | ⚠️ 2023-10-04 | Parser EDIFACT/PNRGOV → JSON |

🔴 **Y cuatro de dominio SIN NINGUNA CONCESIÓN, barridas a 15 grafías × 2 ramas y las 30 sondas en 404:**
[`oeg-upm/transmodel-ontology`](https://github.com/oeg-upm/transmodel-ontology) (**13★**, ontología Transmodel
que da soporte al modelo NeTEx, push 2021-02-17),
[`SaturnEclipseUK/DATEXIIToolkitJava`](https://github.com/SaturnEclipseUK/DATEXIIToolkitJava) (3★, consume
DATEX II del National Traffic Information Service del Reino Unido),
[`KoDesigns/open-apis`](https://github.com/KoDesigns/open-apis) (2★, catálogo DATEX II · YR · Ruter/Entur) y
[`DATEX-II-EU/DatexII`](https://github.com/DATEX-II-EU/DatexII) (3★, **el repositorio oficial de incidencias de
la propia norma**). 📌 **Son utilizables como referencia y NO como dependencia: sin concesión no hay permiso.**

### 🔴 DOS VECES LA API ACERTÓ DONDE FALLÓ MI LECTOR, Y UNA VEZ AL REVÉS

- 🔴 **`Spillgebees/Transmodel`: mi lector v4 devolvió `DESCONOCIDA` para 13.792 B de EUPL-1.2 limpia**, porque
  **no tiene rama EUPL**. La API dijo `EUPL-1.2` y tenía razón. 🔑 **Y el agravante: esta KB cita EUPL
  **261 veces** en sus ocho ficheros. No es un hueco de conocimiento, es un lector escrito sin consultar lo que
  la KB ya sabía — exactamente el reproche que la 107 se hizo con `Patrón 153`.** ⇒ `108-D4`.
- 🔴 **Y al revés, en la dirección CONTRARIA a la que `retail` midió:** `hupe1980/datex2` ships **`LICENSE-MIT`
  Y `LICENSE-APACHE`** (la convención dual de Rust) y **la API informa sólo `Apache-2.0`**. **El campo
  `license` es UN valor y no puede representar una concesión DOBLE**, así que elige una y calla la otra.
  🔑 **`retail` midió que la API yerra en dirección PERMISIVA; aquí yerra en dirección RESTRICTIVA — esconde la
  opción MIT, que es justo la que un estudio querría.** ⇒ `Patrón 166`.
""")
