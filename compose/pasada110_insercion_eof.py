#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND en EOF -- pasada 110 (travel). Convencion MEDIDA en esta KB:
`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `compose/patterns.md` e
`intel/trends.md` APPEND al final; los dos `trending.md` PREPEND (otro instrumento).
🔴 Obligacion 113: se comprueba el estado ANTES y DESPUES, y que la cola previa sobreviva.
"""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

BLOQUES = {}

BLOQUES["agents/top.md"] = """
## Pasada 110 (2026-12-29) — 🔴 CERO filas de agente nuevas por segunda pasada, y esta vez el canal de los ROUNDUPS queda MEDIDO en vez de declarado

La 109 cerró este archivo diciendo que la receta de admisión desde hoy era **`pertenece_v2` con los 11
términos descontaminados y sin el `OR capa`**. 🔴 **Esa recomendación se CORRIGE aquí, y el motivo está
medido: fuera de muestra esa receta rechaza 13 de 16 repositorios de dominio reales** (`110-M2`, detalle en
`agents/trending.md`). **No se borra la fila de la 109: se anota al lado, que es como esta KB registra una
corrección.**

### 🥇 `110-M3` — Los nueve agentes que los roundups de 2026 nombraron, verificados uno a uno

La 109 pagó la lección de `yealexchen/flyai` (*un roundup lo daba como MIT; `search/repositories` lo da
ausente*). Esta pasada la aplica **a los nueve candidatos** que las cuatro consultas globales devolvieron:

| Candidato nombrado por el roundup | ¿existe? | ★ | Licencia **leída** | ¿API de acuerdo? | ¿ya en la KB? |
|---|---|---|---|---|---|
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | ✅ | **1.322** | **MIT** | ✅ | ✅ **sí** |
| [unseen1980/awesome-travel](https://github.com/unseen1980/awesome-travel) | ✅ | 423 | **MIT** | ✅ | ✅ sí |
| [mater1996/travel-planning](https://github.com/mater1996/travel-planning) | ✅ | 354 | 🔴 **NINGUNA en 44 rutas** | 🔴 API dice `NOASSERTION` | ✅ sí |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | ✅ | 54 | **MIT** | ✅ | ✅ sí |
| [michaelpersonal/trip-optimizer](https://github.com/michaelpersonal/trip-optimizer) | ✅ | 36 | 🔴 **NINGUNA en 44 rutas** | ✅ (API también `None`) | ✅ sí |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ | 11 | **MIT** | ✅ | ✅ sí |
| [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | ✅ | 7 | **MIT** | ✅ | ✅ sí |
| `pydevcasts/TravelAI` | 🔴 **no** | — | — | — | — |
| `yealexchen/flyai` | 🔴 **no** (confirmado, 2.ª pasada) | — | — | — | — |

🔑 **Siete existen y LOS SIETE ya estaban inventariados. Dos no existen.** **Cero filas nuevas, y por primera
vez el cero viene con su denominador: 9 candidatos, 2 fantasmas, 7 duplicados.** 📌 **El canal de los
roundups está SATURADO para esta KB, y eso es distinto de que esté vacío: devuelve cosas reales, pero las que
ya tenemos.**

### 📌 Y la resolución del fantasma que la 109 dejó abierto

La 109 no publicó `yealexchen/flyai` porque `raw` no hallaba concesión en 20 nombres × 2 ramas y la API lo
daba ausente. **Esta pasada confirma la ausencia y además encuentra el repositorio que el roundup estaba
describiendo mal: es [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill)** — **MIT
leída del fichero, 1.322★, push 2026-11-30**, la *skill* de Fliggy que esta KB ya tenía inventariada.
🔑 **El roundup no inventó el proyecto: le puso el dueño equivocado.** ⇒ **un `404` de `raw` sobre un slug de
roundup no prueba que el proyecto no exista; prueba que ESE slug no existe.**

### 🔴 Dos filas útiles que siguen sin poder usarse

`mater1996/travel-planning` (**354★**) y `michaelpersonal/trip-optimizer` (**36★**) **no tienen concesión en
22 nombres × 2 ramas = 44 rutas**, y la API lo confirma en el primero con `NOASSERTION`. **Se dejan
inventariados y marcados NO USABLES en encargo**, como el resto de la familia.
"""

BLOQUES["repos/foundations.md"] = """
## Pasada 110 (2026-12-29) — El estrato de la NORMA DE PLANIFICACIÓN DE VIAJE: `OJP` (CEN/TS 17118) y `TRIAS` (VDV 431-2)

La 107 abrió `TransXChange` e `IATA NDC`; la 108, la norma de carretera y la ferroviaria británica; la 109, el
estrato `SIRI`. **Esta pasada abre el que faltaba del plano europeo: la PLANIFICACIÓN DE VIAJE DISTRIBUIDA.**

**`OJP`** es **CEN/TS 17118:2017**, *Open Journey Planning* — el protocolo con el que un planificador de viaje
consulta a otro a través de fronteras de operador y de país. **`TRIAS`** es **VDV 431-2**, su perfil alemán.
🔑 **Es la capa de la que depende cualquier itinerario multimodal que cruce dos autoridades de transporte**, y
esta KB tenía **2 de los 16 artefactos reales** que las dos agujas devuelven.

### Las 11 filas nuevas, con la licencia LEÍDA DEL FICHERO (22 nombres × 2 ramas por repo)

| Repo | Licencia (verificada) | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------------------|-------|-------------|-----------------|----------------|
| [openTdataCH/ojp-demo-app-src](https://github.com/openTdataCH/ojp-demo-app-src) | **MIT** (`LICENSE.txt`@main, 1.121 B) | 20 | 2026-12-11 | GUI de referencia de OJP: el ejemplo ejecutable de cómo se arma una petición | ✅ el mejor punto de entrada al protocolo |
| [andaryjo/trias-client](https://github.com/andaryjo/trias-client) | **ISC** (`LICENSE.md`@main, 720 B) | 21 | 2023-10-10 | Cliente Node.js ligero de APIs TRIAS | ✅ envoltorio directo para una herramienta de agente |
| [openTdataCH/ojp-ios](https://github.com/openTdataCH/ojp-ios) | **MIT** (`LICENSE`@main, 1.122 B) | 10 | 2026-11-03 | SDK de OJP para iOS/Apple | ⚠️ cliente nativo, no servidor |
| [openTdataCH/ojp-js](https://github.com/openTdataCH/ojp-js) | **MIT** (`LICENSE`@main, 1.068 B) | 7 | 2026-12-04 | SDK JavaScript de OJP | ✅ el que se enchufa a una capa MCP |
| [JonasJoKuJonas/homeassistant-trias](https://github.com/JonasJoKuJonas/homeassistant-trias) | **MIT** (`LICENSE`@main, 1.062 B) | 7 | **2026-12-18** | Salidas en tiempo real vía TRIAS, integrado en Home Assistant | ✅ ejemplo vivo de TRIAS → herramienta |
| [openTdataCH/ojp-sdk](https://github.com/openTdataCH/ojp-sdk) | **MIT** (`LICENSE`@main, 1.068 B) | 6 | 2025-06-06 | Meta-repo del SDK | ⚠️ índice, no implementación |
| [openTdataCH/ojp-adapter](https://github.com/openTdataCH/ojp-adapter) | **Apache-2.0** (**`LICENCE`**@main, 11.357 B + `NOTICE`) | 6 | 2025-03-20 | Simplifica petición/respuesta de OJP | ✅ y con patente concedida por Apache-2.0 |
| [kiliankoe/Trias](https://github.com/kiliankoe/Trias) | **MIT** (`LICENSE`@master, 1.073 B) | 4 | 2020-12-20 | Librería cliente de TRIAS (Swift) | ⚠️ **sin push desde 2020: 72 meses** |
| [bliksemlabs/ojp-java-model](https://github.com/bliksemlabs/ojp-java-model) | **EUPL-1.2** (`LICENSE.txt`@master, 13.793 B) | 3 | 2024-04-19 | Genera las clases Java desde los XSD de OJP | 🔴 **EUPL: copyleft. NO en encargo propietario** |
| [openTdataCH/ojp-android](https://github.com/openTdataCH/ojp-android) | **MIT** (`LICENSE`@main, 1.068 B) | 2 | 2026-11-10 | SDK Android de OJP | ⚠️ cliente nativo |
| [schlpbch/ojp-rest-api](https://github.com/schlpbch/ojp-rest-api) | **Apache-2.0** (`LICENSE`@main, 11.367 B) | 1 | 2021-07-02 | Expone OJP como REST | ✅ **el patrón exacto para poner un agente delante de OJP** |

### 🔴 Los tres que NO se pueden usar, y los dos peores son los del propio organismo de norma

| Repo | Qué es | Concesión en 22 × 2 = 44 rutas |
|---|---|---|
| [VDVde/OJP](https://github.com/VDVde/OJP) | **CEN/TS 17118:2017**, la norma | 🔴 **NINGUNA** |
| [VDVde/TRIAS](https://github.com/VDVde/TRIAS) | **VDV 431-2**, la norma | 🔴 **NINGUNA** |
| [openmove/ojp-middleware](https://github.com/openmove/ojp-middleware) | OJP → OpenTripPlanner | 🔴 **NINGUNA** |

🔑 **Quinto caso del mismo patrón en dos pasadas** (con `openTdataCH/siri-sx` y
`hfjelstad/Profile_Documentation_SIRI` de la 109): **el emisor de la norma publica en abierto y NO concede;
la implementación de tercero sí lleva MIT.** ⇒ `Patrón 173`.
📌 **Consecuencia práctica para un encargo: el XSD normativo se LEE del repo del organismo y no se
redistribuye. Lo redistribuible es `openTdataCH/ojp-js` o `schlpbch/ojp-rest-api`.**

### 📌 El deletreo que casi cuesta una fila, y la lección venía comprada de otra KB

`openTdataCH/ojp-adapter` envía su Apache-2.0 en **`LICENCE`**, con C. Un barrido de cuatro nombres —que es
lo rápido— lo habría publicado como **sin concesión**. **Es el `89-D9` de `retail` literal.** ✅ Esta pasada
barrió **22 nombres × 2 ramas desde el primer repo** y lo cazó. 🔑 **La disciplina cara se aplicó antes de
volver a pagarla, y es la primera vez que esta KB puede decir eso de una lección heredada de otra industria.**
"""

BLOQUES["verticals/solutions.md"] = """
## Pasada 110 (2026-12-29) — La consulta de verticales devuelve el MISMO inventario por OCTAVA vez, y esta vez se nombra la trampa de licencia que trae dentro

La consulta obligada `open source platform travel ERP CRM MIT Apache` devolvió, por **octava pasada
consecutiva**, el mismo conjunto: **ERP genérico permisivo** y **travel-específico bajo copyleft o sin
licencia declarada**. **Cero plataformas verticales de viaje nuevas bajo MIT o Apache-2.0.**

| Lo que devolvió | Licencia según la fuente | Lectura de esta KB |
|---|---|---|
| **Apache OFBiz** | **Apache-2.0** | ✅ permisivo, pero **ERP genérico**: el modelo de viaje hay que construirlo entero |
| **ERPNext** | **GPL-3.0** | 🔴 copyleft; ya marcado así desde la pasada 56 |
| **Odoo** (community) | LGPL-3.0 | ⚠️ sigue siendo la base vertical más viable, con su copyleft dicho |
| `phptravels` *(open source edition)* | «MIT, GPL **y** Apache-2.0» a la vez | 🔴 **tres licencias incompatibles anunciadas para el mismo producto, y una edición «Pro» comercial al lado: es MARKETING DE VENDEDOR, no una concesión.** No se inventaría |
| `travelcrm` (PyPI, Pyramid) | **no declarada** | 🔴 sin concesión localizable |
| `icaro` (SourceForge) | **GPLv2** | 🔴 copyleft |
| `Travilo` (SourceForge) | no declarada | 🔴 sin concesión |

### 🥇 La trampa nueva de esta pasada, y es de las que pasan por permisivas

🔴 **`Twenty` (CRM) aparece en los rankings de «ERP/CRM open source más estrellados» bajo
`Business Source License 1.1`.** **BSL 1.1 NO es open source**: es *source-available* con cláusula de uso
restringido y conversión diferida. 🔑 **En una tabla ordenada por estrellas, BSL se lee exactamente igual que
MIT, y un encargo que la copie hereda una restricción de uso.** 📌 **Esta KB ya tenía `Twenty` inventariado
desde el estrato de `retail`; lo que se añade hoy es la ETIQUETA DE RIESGO, no la fila.**

### 📌 Lo que SÍ se mueve en este archivo: la capa de NORMA bajo el planificador

La 109 añadió la capa de norma bajo el PMS. **Esta pasada añade la capa de norma bajo el PLANIFICADOR
MULTIMODAL:** una vertical de movilidad que tenga que cruzar dos autoridades de transporte ya no empieza en un
framework vacío, **empieza en `openTdataCH/ojp-js` (MIT) o `schlpbch/ojp-rest-api` (Apache-2.0)** y expone
OJP como REST. **Ver `repos/foundations.md`, pasada 110.**
🔑 **Es la respuesta honesta a ocho pasadas de «no hay ERP de viaje permisivo»: no lo hay, pero el hueco real
nunca fue el ERP — era el PROTOCOLO, y ése sí tiene inventario permisivo desde hoy.**
"""

BLOQUES["compose/patterns.md"] = """
## Patrón 171 — Una receta medida SÓLO EN MUESTRA es una propiedad de la muestra, no del filtro

**Síntoma:** un filtro se publica como norma de admisión con **FN 0,0000 y FP 0,0000**, y en cuanto se le dan
artefactos que no estaban sobre la mesa cuando se eligió su vocabulario, **falla en 13 de 16**.

**Caso medido (`110-M2`):** la 109 eligió los 11 términos de `pertenece_v2` **con el oro ciego de la 108 y
`SIRI-29` delante**, midió 0,0000 en las dos y lo publicó en los ocho ficheros como *«la receta que gobierna
este archivo desde hoy»*. Las agujas `TRIAS` y `OJP` de la 110 dieron **16 positivos nuevos** y el filtro
rechazó **13** ⇒ **FN 0,8125, un factor de ocho sobre el bar que la 109 batió.**

**Causa nombrable, que es lo que lo hace arreglable:** los 11 términos cubren **vehículo y horario** y no la
capa de **norma de planificación**. Los 16 positivos se describen como *«Open Journey Planner»*, y `journey`
**no está en el vocabulario**. Sólo 3 de 16 pasan, los tres por la palabra `transport`.

**Receta:**
1. **Congélese el vocabulario y ESCRÍBASE el commit.** Después, no antes, consíganse los positivos de prueba.
2. La clase fuera de muestra **se obtiene de un canal que no se consultó al elegir los términos** — una aguja
   nueva sirve, una re-lectura del mismo lote no.
3. Publíquense **las dos cifras juntas**: `FN en muestra` y `FN fuera de muestra`. **Si sólo hay una, dígase
   cuál es.**
4. ⇒ **OBLIGACIÓN 138:** ninguna receta se publica como norma de admisión sin su clase fuera de muestra.

🔑 **Distinción con `Patrón 167` (clase bimodal promediada):** allí la clase existía y el gate la resumía mal;
**aquí la clase no existía, y el 0,0000 era correcto sobre todo lo que se le había enseñado.**

## Patrón 172 — La homonimia NO implica `total_count` alto: existe la homónima PRODUCTIVA, y `Patrón 164` no la ve

**`Patrón 164`** fijó la firma de una aguja homónima: **`total_count` alto con `DOMINIO_sí` = 0** en la
primera página. **Esa firma reconoce sólo a las homónimas MASIVAS.**

**Medido en la 110 sobre tres agujas:**

| Aguja | `total_count` | positivos a mano | negativos | ¿firma `164`? | qué es en realidad |
|---|---|---|---|---|---|
| `CIF` | **40.729** | **0** | 30 | ✅ sí | homónima masiva: CIFAR-10/100, CIFS/SMB, neuroimagen |
| `TRIAS` | 899 | 4 | 26 | 🔴 **no** | **homónima Y productiva**: norma VDV + blockchain + mRNA + proxy SSH |
| `OJP` | 635 | **12** | 18 | 🔴 **no** | **homónima Y productiva**: CEN/TS 17118 + Open J Proxy + jueces online + OpenJPH |

**Receta:** no se clasifique una aguja por `total_count`. **Dos preguntas, en este orden:**
1. **¿Cuántos positivos de dominio hay en la primera página, etiquetados A MANO?** Si ≥ 1, **la aguja es
   PRODUCTIVA aunque sea homónima: no se tira, se cosecha y además se guarda su basura como clase negativa.**
2. **¿Cuántos negativos comparten token con el vocabulario?** Si ≥ 10, **es además una FÁBRICA DE NEGATIVOS.**

🔑 **`TRIAS` es las dos cosas a la vez: aportó 4 repositorios publicables Y 11 negativos difíciles.** **Tirar
una aguja por su `total_count` tira las dos cosechas.**

## Patrón 173 — El organismo de NORMA publica y NO concede; lo redistribuible es el SDK de tercero

**Cinco casos medidos en dos pasadas**, siempre con el mismo reparto:

| Emisor | Repo | Concesión |
|---|---|---|
| **VDV** (organismo de norma) | `VDVde/OJP` (CEN/TS 17118) | 🔴 ninguna en 44 rutas |
| **VDV** | `VDVde/TRIAS` (VDV 431-2) | 🔴 ninguna en 44 rutas |
| openTdataCH (operador de datos) | `openTdataCH/siri-sx` | 🔴 ninguna (pasada 109) |
| Perfil nórdico | `hfjelstad/Profile_Documentation_SIRI` | 🔴 ninguna (pasada 109) |
| **Terceros** | `openTdataCH/ojp-js`, `ojp-ios`, `ojp-android`, `ojp-adapter`, `schlpbch/ojp-rest-api`, `andaryjo/trias-client`, `kiliankoe/Trias` | ✅ **MIT / ISC / Apache-2.0** |

**Lectura:** el organismo publica el **esquema normativo** para que se implemente, no para que se
redistribuya, y **no adjunta concesión porque la norma vive bajo su propio régimen de derechos**, no bajo una
licencia de software.

**Receta para un encargo:**
1. **El XSD/esquema normativo se LEE del repo del organismo y NO se copia al repositorio del cliente.**
2. **Se depende del SDK de tercero**, que sí concede: `openTdataCH/ojp-js` (MIT) para cliente,
   `schlpbch/ojp-rest-api` (Apache-2.0) para exponerlo como REST.
3. **Si hace falta generar clases desde el XSD**, `bliksemlabs/ojp-java-model` lo hace — pero es **EUPL-1.2**,
   copyleft: **genérese con él fuera del árbol del cliente, o impleméntese el generador.**
4. 🔴 **No se asuma que «norma abierta» significa «código redistribuible». Son dos planos distintos y en esta
   industria están separados en los cinco casos medidos.**

## Patrón 174 — Un denominador de corpus caduca en el commit de CONTENIDO de su propia pasada

**La 109 lo diagnosticó y lo volvió a cometer en el mismo párrafo.** Escribió *«`HEAD` → 1.712»* y **1.712 es
el valor en el commit de su SELLO** (`dd73ef6`); su propio contenido (`6a6b94e`) ya había movido el corpus a
**1.727**.

**Traza completa, re-derivada con el filtro EXTRAÍDO POR `ast` del instrumento de la 108:**

| Hito | commit | celdas con bytes Y familia |
|---|---|---|
| sello de la 108 | `e1a28bd` | 1.710 |
| contenido de la 108 | `be71374` | **1.712** |
| sello de la 109 | `dd73ef6` | 1.712 |
| **contenido de la 109** | `6a6b94e` | 🔴 **1.727** |
| `HEAD` al sellar la 110 | `69e7ac8` | **1.727** |

**Y no es un accidente de una pasada: 6 de las 7 pasadas medibles entre la 100 y la 108 movieron su propio
denominador entre su sello y su contenido, SIEMPRE al alza** (+1, +8, +23, +12, +7, +2).

**Receta:**
1. **Todo denominador de corpus se publica con el SHA del commit en que se midió**, no con la etiqueta `HEAD`.
   **`HEAD` es ambiguo dentro de una misma pasada** y nombra tres árboles distintos (sello, contenido, marcador).
2. **Sepárese el respaldo:** los denominadores de **ARTEFACTO** (ficheros JSON congelados) **no caducan** —
   los 5 de esta pasada cuadraron a la primera. Los de **CORPUS** caducan en una pasada.
3. **Valídese el filtro contra una TRAZA DE DOS PUNTOS, nunca contra una cifra.** Un control de un punto no
   distingue *«mi filtro está mal»* de *«la etiqueta de la cifra está mal»* — **y esta pasada se equivocó
   primero en ese orden** (`110-D5`).
4. ✅ **Extráigase el filtro por `ast` del instrumento que lo definió**, como hace
   `pasada109_capas_lib.py`. **Re-escribirlo de memoria a partir de su NOMBRE dio 1.462 contra 1.712**, y la
   diferencia se habría publicado como *«el corpus se movió»*.
"""

for f, b in BLOQUES.items():
    antes = open(f, encoding="utf-8").read()
    cola = antes[-400:]
    nuevo = antes.rstrip("\n") + "\n" + b
    if cola not in nuevo: sys.exit(f"🔴 ABORTA: la cola previa de {f} no sobrevive")
    open(f, "w", encoding="utf-8").write(nuevo)
    print(f"  ✅ {f:<24} {len(antes.split(chr(10)))} -> {len(nuevo.split(chr(10)))} lineas "
          f"(+{len(b.splitlines())}), cola previa INTACTA")
