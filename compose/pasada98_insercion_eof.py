#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion al FINAL DE FICHERO -- pasada 98 (travel).

🔴 SEIS ficheros de esta KB APPEND AN AL EOF (los dos `trending.md` PREPENDEN y
   van en `pasada98_insercion_trending.py`).
Obligacion 113: guarda de idempotencia anclada a CABECERA PROPIA + conteo.
🔴 Las secuencias GLOBALES se continuan, no se reinician: `Patron 129/130` y
   `## 736/737/738` en `intel/trends.md` (la puerta de la 96 lo comprueba).
"""
import re, sys

B = {}

B["agents/top.md"] = ("## Pasada 98 (2026-12-29) — ", """## Pasada 98 (2026-12-29) — 🥇🥇🥇 **ocho de cada trece «licencias múltiples» eran UNA licencia escrita dos veces, y seis familias que esta misma tabla publica no las sabía leer su propio lector**

> **Estrato COMPLETO `98-M2` = 105 repositorios** (los citados por ≥5 de los 8 ficheros de contenido, **sin
> tope**, desempate sellado `s.lower()` == `sort -f`). **3.594 sondas.** Denominadores sellados antes de medir:
> `98-M1` 1.710 · `98-M2` 105 · `98-M3` 105 existen · `98-M4` **92** resolvieron · `98-M5` 13 · `98-M6` **5**.

### 🥇 Las filas que esta pasada CORRIGE en esta misma tabla

| Repo | ★ | decía | **dice** | causa, leída en los bytes |
|------|---|-------|----------|---------------------------|
| [riege/cargoxml-jaxb](https://github.com/riege/cargoxml-jaxb) | 2 | el lector de mapa devolvía `ILEGIBLE` | 🥇 **`UPL-1.0`** | **la familia `UPL-1.0` no estaba en el lector** — y esta tabla ya la publicaba (`98-D5`) |
| [riege/one-record-converter](https://github.com/riege/one-record-converter) | 13 | ídem | 🥇 **`UPL-1.0`** | ídem. **Mismos bytes que el anterior** (1.871 B, `d4a5559ce0ab`) |
| [tomtom-international/openlr](https://github.com/tomtom-international/openlr) | — | «dos licencias» | **UNA: `Apache-2.0`** | `Apache v2.0` ≡ `Apache-2.0` tras normalizar |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | — | «dos licencias» | **UNA: `Apache-2.0`** | `Apache License, Version 2.0` ≡ `Apache-2.0` |
| [junzis/pyModeS](https://github.com/junzis/pyModeS) | — | «dos licencias» | **UNA: `GPL-3.0-only`** | `GNU GPL v3` ≡ `GPL-3.0` |
| [yenbuilds/flightfabric-desktop](https://github.com/yenbuilds/flightfabric-desktop) | — | «dos licencias» | **UNA: `AGPL-3.0-only`** | `AGPL-3.0` + `AGPL-3.0-only` es el MISMO alcance escrito dos veces |
| [sebastienrousseau/camt053](https://github.com/sebastienrousseau/camt053) | — | «dos licencias» | **UNA EXPRESIÓN: `Apache-2.0 OR MIT`** ⇒ efectiva **`MIT`** | disyunción: **el licenciatario elige**, así que AMPLÍA |
| [jmrplens/phonometry](https://github.com/jmrplens/phonometry) | 148 | «dos licencias» | **`MIT` + una referencia que hay que LEER** | `MIT AND LicenseRef-EASA-ANP`: conjunción, y `LicenseRef-` **no es un identificador SPDX** |
| 🔴 [lyestarzalt/x-dispatch](https://github.com/lyestarzalt/x-dispatch) | — | «dos licencias» | 🔴 **CERO licencias** | `LICENSE` = **PROPIETARIA** y `package.json` = **UNLICENSED**: **dos declaraciones de AUSENCIA**, no dos permisos |

🔑 **La fila que más enseña es la última.** `UNLICENSED` es el marcador de **npm para ausencia de concesión** y
`len(set(...))` lo cuenta como «una licencia más». **Para un estudio, «propietaria» y «sin licencia» no son dos
permisos: son dos maneras de decir que no hay permiso**, y una es «pide autorización» mientras la otra es «no
hay a quién pedírsela». 🔴 **Archivarlas junto a `MIT` es un error de TIPO, y ningún recuento lo arregla.**

### 🔴 `98-D5` — las seis familias que esta tabla publica y su propio lector no resolvía

| familia | dónde la publica esta KB | ¿la leía el lector? |
|---|---|---|
| **`UPL-1.0`** | `agents/top.md` y `repos/foundations.md`, **con tamaño y huella**, en 6 repos de `riege` | 🔴 **NO** |
| **`MIT-0`** (*MIT No Attribution*) | `tsegers/opendeco`, 939 B, huella `744958847158` | 🔴 **NO** |
| **`Etalab-2.0`** | `backmarket-oss/dac7` (esquemas y ejemplos) | 🔴 **NO** |
| **`CC-BY-3.0-IGO`** | `WorldHealthOrganization/smart-ips-pilgrimage` | 🔴 **NO** |
| **`EUPL-1.1`** | `thomsonreuters/eessi-as4.net`, 13.386 B, huella `70b1a5257aad` | 🔴 **NO** |
| **`OLFL-1.3`** | declarada en Packagist, *licencia propia de la fundación* | 🔴 **NO** |

**Las seis están ahora en `FAMILIAS_DE_TABLA`, con fixtura propia y colocadas LAS ÚLTIMAS de la cadena, para no
cambiar ni un veredicto heredado.** Tras el arreglo, `98-M4` sube de **90 a 92 de `98-M2` = 105 (87,6 %)**.

🔑 **Es `96-D4` por tercera pasada consecutiva, y en su forma más pura: no era una receta escrita sin
implementar — era un DATO YA PUBLICADO, con huella sha256, que el instrumento no consultaba.**

### ⚠️ `yealexchen/flyai`, decimonovena medición — y ahora con los dos estados a la vez

La consulta global devolvió otra vez que `flyai` *«lists the license as MIT»*. **Medido hoy: está en `98-M3`
(existe, `ls-remote` resuelve) y FUERA de `98-M4` (no resolvió concesión en 34 rutas).** 🔴 **Quinto locus,
quinta pasada, misma respuesta.** El README no es vinculante y el agregador no lo comprueba.
""")

B["repos/foundations.md"] = ("## Pasada 98 (2026-12-29) — ", """## Pasada 98 (2026-12-29) — el sustrato que esta KB más cita, barrido ENTERO por primera vez: 105 de 105 existen y 92 conceden

> Nominación 2 de la 97, honrada: **el escalón se barre COMPLETO, sin el tope de 60 que causó `97-D3`.** El
> sesgo no se corrigió eligiendo mejor el desempate sino **quitando el corte que lo hacía morder**: un
> desempate sólo sesga si hay una frontera que cae dentro de un escalón.

| denominador | valor | qué cuenta |
|---|---|---|
| **`98-M1`** | **1.710** | slugs `github.com/owner/repo` distintos en los 8 ficheros |
| **`98-M2`** | **105** | el estrato: citados por **≥5 de los 8 ficheros**, sin tope |
| **`98-M3`** | **105** | 🥇 **existen: 105 de 105 = 100,00 %** (`git ls-remote --symref` resuelve) |
| **`98-M4`** | **92** | resolvieron ≥1 licencia: **92 de `98-M3` = 105, el 87,6 %** |
| **`98-M5`** | **13** | más de un valor de licencia **en crudo** |
| **`98-M6`** | **5** | más de una licencia **tras normalizar**: **5 de `98-M4` = 92, el 5,4 %** |

🥇 **`98-M3` = 105 de 105 es el resultado más limpio del barrido y conviene decir por qué importa: el sustrato
que esta KB más cita NO tiene repositorios muertos.** Las quince pasadas de auditoría de enlaces rindieron: en
el escalón de ≥5 ficheros no queda un solo 404. **Lo que falla no es la existencia, es la CONCESIÓN.**

### 🔴 Los 13 de `98-M2` que existen y no conceden — y la única clase que se pudo explicar

De los **13** que están en `98-M3` y no en `98-M4` (**13 de 105**):

| clase | n | slugs |
|---|---|---|
| **no respondió ningún fichero en 34 rutas** | 11 | `datasets/airport-codes` · `DATEX-II-EU/Extensions` · `Jxck-S/FAA-LADD-Archive` · `LAX0509/prospeccion-datos-abiertos` · `martincito306/rnt-turismo-bi` · `ministryofjustice/Tipstaff` · `openraildata/network-rail-gis` · `opentraveldata/opentraveldata` · `shoon94parkk-del/mileway-award-monitor` · `WorldHealthOrganization/WHO-ITB` · `yealexchen/flyai` |
| 🔴 **declara AUSENCIA explícitamente** | 2 | `lyestarzalt/x-dispatch` (PROPIETARIA + UNLICENSED) · [prhost/fnrh-sdk](https://github.com/prhost/fnrh-sdk) (`proprietary` en `composer.json`) |

📌 **`opentraveldata/opentraveldata` y `datasets/airport-codes` siguen sin conceder nada**, y son dos de las
fuentes de datos de aeropuertos más citadas del vertical. **Es la misma forma que esta KB registra desde la
pasada 7 sobre OpenTravel: el vocabulario de la industria existe y no tiene licencia.**
🔴 **Y los dos de la segunda fila importan más de lo que su número sugiere: `UNKNOWN` y `PROPIETARIA` son
respuestas OPUESTAS para un estudio y hasta esta pasada caían en el mismo cajón.**

### 🥇 La corrección que un engagement puede usar hoy

**El plano de CARGA AÉREA de esta KB está bajo `UPL-1.0`** —[riege/one-record-converter](https://github.com/riege/one-record-converter)
(13★), [riege/cargoxml-jaxb](https://github.com/riege/cargoxml-jaxb) (2★) y los demás de la familia—, y hasta
esta pasada el lector de mapa los devolvía como `ILEGIBLE`. **`UPL-1.0` es de las licencias más permisivas que
existen: más que MIT en materia de patentes.** 🔴 **Un equipo que hubiera filtrado por la salida del lector
habría descartado la implementación de referencia de IATA ONE Record por "sin licencia legible".**

### LÍMITES DE FUENTE MEDIDOS EN ESTA PASADA

✅ **FUNCIONA:** `raw.githubusercontent.com` (200, **3.594 sondas**) · `git ls-remote --symref` —**resolvió la
rama en 105 de 105**— · `gh api search/repositories` (devuelve `pushed_at`, `stargazers_count`,
`license.spdx_id`) · `WebSearch` (las 8 consultas obligadas).
🔴 **NO FUNCIONA:** `curl -sI` (**403, vigésima pasada**) · `gh api repos/{slug}` y `.../contents/...` (**403**
para repositorios ajenos ⇒ **`LICENSES/` NO SE PUEDE LISTAR**; lo obtenido del locus 5 es un **SUELO**, jamás un
inventario).
🔴 **El campo `license` de la API sobre `98-M6`: 5 de 5 MAL — 2 CIEGOS y 3 INCOMPLETOS**, y **las tres
incompletitudes esconden la licencia MÁS PERMISIVA del repositorio**.
🥇 **Y la inversión que hay que declarar: sobre los dos `riege`, la API acertó (`UPL-1.0`) y el lector de esta
KB estuvo CIEGO.** Primer caso en 22 pasadas en que, de los dos canales, el mejor es la API.
📌 **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`: presupuéstese, tercera pasada.**
""")

B["verticals/solutions.md"] = ("## Pasada 98 (2026-12-29) — ", """## Pasada 98 (2026-12-29) — la consulta de plataformas devuelve el mismo inventario por TERCERA vez, y esta pasada puede decir qué licencia tiene cada pieza sin volver a preguntar

La consulta obligada `open source platform travel ERP CRM MIT Apache` devolvió, un ciclo más, **cero plataformas
nuevas de GitHub**. Lo que trajo:

| lo devuelto | dónde vive | licencia | ¿utilizable por un estudio? |
|---|---|---|---|
| **ICARO** — gestión para agencias y turoperadores | SourceForge, **no GitHub** | **GPLv2** | copyleft fuerte; no entra en el criterio MIT/Apache/BSD |
| **travelcrm** — CRM Pyramid para empresas de viaje | PyPI | **no declarada en la fuente** | ⚠️ **no se afirma nada sin leer el cuerpo** |
| **Travilo** — reservas, ticketing, finanzas, B2B, visados | SourceForge | **no declarada en la fuente** | ⚠️ ídem |
| **PHPTravels** «open source» | web de proveedor | *«MIT, GPL, Apache-2.0 y similares»* | 🔴 **página de marketing con edición Pro de pago: la licencia depende de la EDICIÓN, y la fuente no la distingue** |
| **ERPNext** | GitHub | **GPL-3.0** | copyleft; el ERP genérico, no de viaje |

🔑 **Tres pasadas preguntando lo mismo devuelven el mismo cuadro, y el valor ya no está en volver a preguntar.**
La plataforma más estrellada del vertical sigue siendo **QloApps (14.725★, OSL-3.0** con su cláusula de
despliegue externo**)**, y la que un estudio puede cerrar sigue siendo **Apache OFBiz (Apache-2.0, 805★)**, que
no es de viaje. **Nada de eso se ha movido.**

### 🔴 Lo que esta pasada SÍ añade a la elección de plataforma, y es nuevo

**Antes de descartar una plataforma por su licencia, compruébese que el lector sabe leerla.** Medido esta
pasada: **6 familias que las tablas de esta KB publican —`UPL-1.0`, `MIT-0`, `Etalab-2.0`, `CC-BY-3.0-IGO`,
`EUPL-1.1` y `OLFL-1.3`— no las resolvía su propio lector** (`98-D5`), y **dos repositorios del plano de carga
aérea estaban publicados como «ilegible» siendo `UPL-1.0`**, que es **más permisiva que MIT**.

🔑 **La consecuencia para una elección de plataforma es directa y va en la dirección cara:** un filtro
automático que descarte lo que su lector no resuelve **descarta lo permisivo junto con lo desconocido**, y
«no se encontró» no se parece a un error. 🔴 **Regla operativa: `ILEGIBLE` y `SIN CONCESIÓN` son estados
distintos y el segundo nunca se deriva del primero.**

📌 **Y la regla de la 97 sigue vigente y esta pasada la confirma sobre más repositorios:** cuando una plataforma
trae **datos, catálogos o padrones** en el mismo árbol que el código, **hay que mirar si tienen fichero propio
antes de suponer que heredan la licencia del repositorio.** Medido sobre `98-M2` = 105: **sólo
[jpatokal/openflights](https://github.com/jpatokal/openflights) separa datos y código por fichero en la
dirección que AMPLÍA lo utilizable** (datos `ODbL-1.0` bajo código `AGPL-3.0-only`). **Suponer herencia cuesta
un dataset de 1.693★ que sí se puede usar.**
""")

B["compose/patterns.md"] = ("## Patrón 129 — ", """## Patrón 129 — **«La sonda de ruido mide el filtro cuando el plano es transversal»**: el límite tácito de la obligación 114

**Problema.** La obligación 114 manda que la aguja de la sonda de ruido salga **del plano de la pasada**. La
pasada 98 obedeció —agujas `spdx-tools` y `spdx`, que es su plano— y midió **0 FUERTE y 0 DÉBIL en las dos**,
sobre `total_count` 129 y 1.817. **El cero no dice nada del canal de búsqueda.**

**Causa.** El clasificador de pertenencia filtra por **dominio de industria** (`gtfs`, `hotel`, `flight`,
`airline`…). Cuando el plano de la pasada es **transversal** —licencias, tipos, instrumentos, procedencia— las
consultas no devuelven repositorios de la industria **por construcción**, y la sonda acaba midiendo su propio
filtro. **Cualquier aguja habría dado cero.**

**Receta.**

```
Antes de sellar la aguja, clasifíquese el PLANO de la pasada:
  plano de INDUSTRIA  (agentes de viaje, feeds, PMS, GDS...)
      -> la obligacion 114 aplica tal cual: la aguja sale del plano
         y el cero, si sale, ES un dato sobre el canal.
  plano TRANSVERSAL   (licencias, tipos, instrumentos, procedencia)
      -> la aguja NO puede salir del plano: mediria el filtro.
         Sáquese del plano de INDUSTRIA mas reciente y DECLARESE
         que la aguja no es la del plano, con su motivo.
Y en los dos casos: dígase cuál de las dos ramas se tomó ANTES de ver
el resultado, porque despues es indistinguible de una excusa.
```

🔑 **La obligación 114 asume tácitamente que toda pasada tiene plano de industria, y eso dejó de ser cierto en
cuanto esta KB empezó a trabajar sobre sus propios instrumentos.** La pasada 98 cumplió la letra y perdió la
medida: **una obligación que se puede cumplir produciendo un cero vacío necesita su rama declarada, no su
derogación.**

## Patrón 130 — **«Siémbrese el lector desde las tablas»**: cómo se impide que un instrumento sepa menos que el corpus que lee

**Problema.** El lector de concesión de las pasadas 96–98 devolvía `ILEGIBLE` sobre
`riege/cargoxml-jaxb` y `riege/one-record-converter`. **`agents/top.md` publica los dos como `UPL-1.0` desde
pasadas anteriores, con tamaño en bytes y huella sha256.** Medida sistemática: **6 familias publicadas en las
tablas que el lector no resolvía** (`UPL-1.0`, `MIT-0`, `Etalab-2.0`, `CC-BY-3.0-IGO`, `EUPL-1.1`, `OLFL-1.3`),
contra **33 que sí**.

**Causa.** La tabla de familias del lector se construyó **desde lo que cada pasada iba encontrando en los
cuerpos**, nunca **desde lo que la KB ya tenía escrito**. Son dos fuentes distintas y nadie las cruzó. 🔴 **El
resultado es un instrumento que sabe MENOS que el documento que produce.**

**Receta.**

```
1. EXTRAIGASE de los ficheros de contenido el conjunto de identificadores
   de licencia que las tablas PUBLICAN.
2. PASESE cada uno por el normalizador.
3. Lo que el normalizador NO resuelva es la BRECHA, y es un defecto del
   instrumento, no del corpus.
4. SIEMBRESE la tabla de familias con esa brecha, LA ULTIMA en la cadena
   de resolucion, para no cambiar ningun veredicto heredado.
5. Y que la PUERTA lo compruebe en cada pasada, porque la brecha se
   reabre sola cada vez que se publica una familia nueva.
```

🔴 **Y la contramedida trae su propio riesgo, medido en esta misma pasada (`98-D6`):** el paso 1 se implementó
detectando identificadores **por su FORMA** (`XXX-N.N`) y devolvió **24 candidatos, de los que 18 no eran
licencias**: `NOM-012-TUR-2016` (norma turística mexicana), `NR-28` (norma laboral brasileña),
`CVE-2025-52940` (una vulnerabilidad), `DS-3053` y `W-2` (formularios). 🔑 **Es `89-D7` de `retail` y `97-D2`
otra vez: detectar algo por su forma admite todo lo que tiene esa forma.** **La lista se auditó a mano antes de
publicarse y el número que vale —6— es el que sobrevivió a la auditoría, no el que devolvió la sonda.**
""")

B["intel/trends.md"] = ("## 736. ", """## 736. 🥇🥇🥇 **Ocho de cada trece «licencias múltiples» eran UNA licencia escrita dos veces, y el instrumento que lo midió no sabía leer seis familias que estas tablas publican** — 2026-12-29, pasada 98

La nominación 1 de la 97 pedía **normalizar antes de comparar y volver a contar**. Implementada sobre el estrato
**COMPLETO** (`98-M2` = 105 repositorios, **3.594 sondas**):

| | valor |
|---|---|
| `98-M5` — más de un valor de licencia **en crudo** | **13** |
| `98-M6` — más de una licencia **tras normalizar** | **5** |
| **disueltos** | **8 de `98-M5` = 13, el 61,5 %** |

⇒ **`98-P1(a)` ACIERTO.** Y los 8 se disuelven por **cuatro mecanismos distintos**, de los que **sólo dos son
ruido tipográfico**: 3 por grafía, 2 por sufijo de alcance redundante, **2 porque eran una EXPRESIÓN** (`A OR B`
es una elección del licenciatario, `A AND B` son dos obligaciones) y **1 porque eran DOS DECLARACIONES DE
AUSENCIA** (`PROPIETARIA` + `UNLICENSED`) que un `len(set(...))` cuenta como dos licencias.

🔑 **El hallazgo de tipo, y es el que vale: `UNLICENSED` no es `Unlicense`.** Uno es el marcador de npm para
**ausencia de concesión** y el otro es una **dedicación al dominio público**. Difieren en una letra y son
**opuestos**. **Para un estudio, "propietaria" y "sin licencia" tampoco son dos permisos: son dos maneras de
decir que no hay permiso, y una tiene a quién pedírselo.**

## 737. Marcador del sobre `compose/predictions_pasada98.md` — **3 ACIERTOS · 5 REFUTADAS**, y las dos refutaciones que enseñan más que los aciertos — 2026-12-29, pasada 98

| id | afirmación sellada | veredicto | medido |
|---|---|---|---|
| **`98-P1(a)`** | normalizar REDUCE estrictamente el recuento, sobre `98-M4` ≥ 60 | ✅ **ACIERTO** | `98-M4` = 92; **13 → 5** |
| **`98-P1(b)`** | ≥ 1/3 de los miembros NUEVOS de `98-M5` se disuelven | 🔴 **REFUTADA** | **0 de 1** |
| **`98-P1(c)`** | ≥1 superviviente con dirección distinta de `IGUAL`/`SIN-RUTA`, sin usar `openflights` ni `transitous` | 🔴 **REFUTADA** | los otros 3 son **los tres `SIN-RUTA-DE-DATOS`** |
| **`98-P2`** | la pertenencia del estrato NO es estable: diferencia simétrica ≥ 10 | 🔴 **REFUTADA** | **0** |
| **`98-P3(a)`** | las 4 consultas regionales devuelven 0 repositorios | ✅ **ACIERTO** | 0, **decimoquinta pasada** |
| **`98-P3(b)`** | las 4 globales devuelven ≥1 repositorio NUEVO | 🔴 **REFUTADA** | **0, segunda vez consecutiva** |
| **`98-P4`** | la sonda de ruido `#38` devuelve ≥1 FUERTE no-falso | 🔴 **REFUTADA** | **0 FUERTE en las dos agujas** |
| **`98-P6`** | la API reporta mal > 50 % de `98-M6` (si `98-M6` ≥ 4) | ✅ **ACIERTO** | **5 de 5 = 100 %**: 2 ciegos, 3 incompletos |

🔑 **3 de 8 no es un buen marcador y las dos refutaciones que importan son sobre MIS PROPIAS COTAS, no sobre el
mundo:**

1. 🥇 **`98-P1(b)` SE REFUTA SOBRE UN DENOMINADOR DE UNO.** De los 13 de `98-M5`, **12 eran exactamente las 12
   entradas que la 97 ya había leído y publicado**, y el sello me prohibía (con razón) predecir sobre ellas. El
   único miembro nuevo era **`mgoberfield/GIFTs`**, que **sobrevive**. 🔴 **Una cota cuyo denominador lo decide
   la lista de publicaciones de la pasada anterior no es una cota.** Es **`89-P1` de `retail` con el signo
   cambiado**: allí la cota se cumplió al doble y no explicó nada; aquí se refuta sobre `n = 1` y tampoco
   explica nada. **Se puntúa REFUTADA porque el falsador disparó; lo que no se hace es presentar el 0 de 1 como
   un resultado sobre las licencias.**
2. 🥇 **`98-P2` SE REFUTA A CERO Y LA REFUTACIÓN ES LA BUENA NOTICIA.** Predije que el estrato no sería estable
   porque *la KB se cita a sí misma*. **Diferencia simétrica entre el estrato de antes de la 97 y el de hoy:
   0 — los mismos 105 slugs, sin una entrada ni una salida.** Y la causa es la definición: **contar FICHEROS
   DISTINTOS (tope 8) en vez de OCURRENCIAS hace la métrica insensible a que una pasada repita un slug.**
   🔴 **Comprobado contra la otra definición: por ocurrencias el estrato sí se movió (178 → 179).** ⇒ **La
   definición que reproduce la cifra heredada es ADEMÁS la estable, y eso no se sabía al sellar.**

## 738. 🔧 **Siete defectos, SEIS de mis propios instrumentos y CUATRO cazados por fixtura o auditoría antes de publicar** — y las nominaciones para la pasada 99 — 2026-12-29, pasada 98

- **`98-D1`** ⬜ **UNA FIXTURA MÍA ESTABA MAL Y EL CÓDIGO TENÍA RAZÓN.** Escribí
  `pertenece("public-transport/transitous") == "DEBIL"` esperando que `transit` entrase por la mitad `owner`;
  devolvió **`FUERTE`**, porque **`transitous` contiene `transit` en la mitad `repo`**, que es justo donde
  `Patrón 126` manda usar subcadena. 🔑 **Se conservó como caso de PRECEDENCIA entre las dos mitades.** Y una
  segunda fixtura mía también fallaba por la razón equivocada: usé `bus` dentro de `githubusercontent`, que es
  el ejemplo famoso de `96-D5`, **sin notar que `bus` nunca estuvo en la lista de agujas de dominio**. **Habría
  sido un VERDE QUE NO MIDE NADA: pasa por una razón que no es la suya.**
- **`98-D2`** 🔴 **EL NORMALIZADOR COMETIÓ EL ERROR QUE EXISTE PARA ARREGLAR.** Mi primera `_forma()` colapsaba
  los separadores a un espacio, así que `Apache v2.0` daba `apache v2 0` mientras la tabla decía `apache v20`:
  **dos "formas normales" que no coincidían.** 🔑 **Una forma normal sólo sirve si la MISMA función normaliza
  LAS DOS PARTES de la comparación** — por eso la tabla de sinónimos pasa ahora sus propias claves por `_forma`
  en vez de escribirlas normalizadas a mano, **y una colisión entre dos canónicos distintos ABORTA la carga.**
- **`98-D3`** 🔴 **EL `break` QUE LA 97 QUITÓ DEL LOCUS 1 SEGUÍA EN EL LOCUS 2, EN SU PROPIO FICHERO.** `97-D6`
  es literalmente *«el instrumento escrito para demostrar 'no pares en la primera ruta' paraba en la primera
  ruta»*, y el arreglo tocó el locus 1 **dejando el `break` idéntico un locus más abajo** (manifiestos). Un
  repositorio con `package.json` **y** `pyproject.toml` que declarasen cosas distintas devolvía **sólo el
  primero de la lista**. 🔑 **Arreglar un defecto en la instancia donde se encontró no lo arregla en la clase, y
  la clase estaba en el mismo fichero, 40 líneas más abajo.**
- **`98-D4`** ⬜ **UN `with` EN PROSA NO ES EL OPERADOR `WITH` DE SPDX.** `entur/netex-gtfs-converter-java`
  declara `EUPL-1.2 with modifications` en su `pom.xml`; mi parser lo trató como una **excepción SPDX** y
  devolvió `EUPL-1.2` + `DESCONOCIDO:modifications`. **El valor efectivo acertó y el motivo era falso.** 🔑 Se
  deja declarado y NO se arregla estrechando el reconocedor: `95-D1` → `96-D7` → `97-D6` → **cuatro pasadas
  seguidas** mostrando que estrechar crea el falso negativo simétrico. **El `DESCONOCIDO:` ya lo imprime, que es
  la conducta correcta.**
- **`98-D5`** 🥇🔴 **EL DEFECTO MÁS CARO: EL INSTRUMENTO NO SABÍA LO QUE SUS PROPIAS TABLAS SABEN.** Los dos
  únicos cuerpos `ILEGIBLE` del estrato (`riege/cargoxml-jaxb`, `riege/one-record-converter`) son **`UPL-1.0`**,
  y **`agents/top.md` los publica así desde pasadas anteriores, con bytes y huella**. Barrida la brecha con el
  normalizador como juez: **6 familias publicadas que el lector no resolvía** contra 33 que sí. 🔑 **Es `96-D4`
  por TERCERA pasada consecutiva y en su forma más pura: no era una receta escrita sin implementar, era un DATO
  YA PUBLICADO que el instrumento no consultaba.** ⇒ `Patrón 130`. Arreglado: `98-M4` **90 → 92**.
- **`98-D6`** 🔴 **Y LA CONTRAMEDIDA DE `98-D5` TRAJO SU PROPIO FALSO POSITIVO, CAZADO ANTES DE PUBLICAR.**
  Detecté los identificadores de licencia de las tablas **por su FORMA** (`XXX-N.N`) y la sonda devolvió **24
  candidatos, de los que 18 NO eran licencias**: `NOM-012-TUR-2016` (norma turística mexicana del DOF),
  `NR-28` (norma laboral brasileña), `CVE-2025-52940` (una vulnerabilidad de TETRA), `DS-3053`, `W-2`.
  🔑 **`89-D7` de `retail` y `97-D2` otra vez: detectar algo por su FORMA admite todo lo que tiene esa forma**, y
  esta KB habla de normas y de CVEs en los mismos ficheros en que habla de licencias. **El número publicado (6)
  es el que sobrevivió a una auditoría manual, no el que devolvió la sonda**, y los cinco falsos están ahora
  como fixtura NEGATIVA en el normalizador.
- **`98-D7`** 🔴 **UNA HUELLA PUBLICADA QUE NO REPRODUCE — Y ES LA PRIMERA VEZ QUE SE RE-COMPRUEBA UNA.**
  `agents/top.md:1944-1945` publica los dos ficheros de `riege` como **1.873 B / sha256 `a217930c3503`**,
  diciendo expresamente *«los mismos bytes»*. **Medido hoy: 1.871 B / `d4a5559ce0ab`.** Siguen siendo idénticos
  **entre sí** y **no a lo publicado**. 🔑 **No se puede decidir desde aquí si el fichero cambió o si la medida
  anterior estaba mal, y se declara así en vez de elegir la explicación cómoda.** 🔴 **Lo accionable es otro: una
  huella existe para volver a comprobarse y ésta es la primera vez que esta KB lo hace.**

### LÍMITES DE FUENTE MEDIDOS EN ESTA PASADA

✅ **FUNCIONA:** `raw.githubusercontent.com` · `git ls-remote --symref` (**105 de 105**) ·
`gh api search/repositories` · `WebSearch` (las 8 consultas).
🔴 **NO FUNCIONA:** `curl -sI` (**403, vigésima pasada**) · `gh api repos/{slug}` y `.../contents/` (**403**
para repos ajenos ⇒ `LICENSES/` **no se puede listar**; el locus 5 da un **SUELO**).
🥇 **Y la inversión a declarar: sobre los dos `riege` la API acertó y el lector propio estuvo CIEGO.**

### ⛔ MEDIDO Y NO VIRGEN — NO REABRIR

Lo heredado de la 74–97, **y nuevo de la 98:** los seis denominadores `98-M1`–`98-M6` y sus cifras · **el
reparto 13 → 5 y sus cuatro mecanismos** · **`98-M3` = 105 de 105** · **las 6 familias de `98-D5`** · **`UPL-1.0`
en los dos `riege`** · **la huella `d4a5559ce0ab` de 1.871 B** · **los 18 falsos positivos de forma de `98-D6`** ·
**la diferencia simétrica 0 del estrato**.

### SATURADO / PRODUCE

- 🔴 **SATURADAS LAS OCHO, SEGUNDA PASADA CONSECUTIVA.** Las 4 regionales (decimoquinta) y las 4 globales
  (segunda). Los dos candidatos que parecían nuevos —`TelivityAI/otaip` y `Trunks820/Yuntu`— **ya estaban
  publicados aquí (39 y 32 coincidencias)**, comprobado con `grep` **antes** de escribir una fila.
- 🔴 **LA SONDA DE RUIDO TAMBIÉN: 0 en las dos agujas** — y el cero mide el FILTRO, no el canal, porque el plano
  de esta pasada es transversal (⇒ `Patrón 129`).
- 🥇 **PRODUCE MÁS QUE NINGUNA, CUARTA PASADA SEGUIDA: LEER EL ARTEFACTO QUE YA SE TIENE.** Las tres cosas que
  esta pasada publica —el recuento 13→5, las 6 familias de `98-D5` y la huella de `98-D7`— **salieron de
  repositorios que YA estaban en estas tablas**. **Cero descubrimiento, todo relectura.** 🔑 **Y esta vez el
  artefacto releído no fue un repositorio ajeno: fue ESTA KB.**

### 🥇 NOMINACIONES PARA LA PASADA 99

1. 🥇🥇🥇 **QUE LA PUERTA COMPRUEBE `Patrón 130` EN CADA PASADA.** La brecha de `98-D5` **se reabre sola** cada
   vez que una pasada publica una familia nueva sin enseñársela al lector. *Pregunta falsable: tras sembrar las
   6, ¿cuántas familias publicadas quedan sin resolver, y aparece alguna nueva en lo que publique la 99?*
   **Bar: 0.** 🔴 **Y hágase con un extractor que NO detecte por forma** (`98-D6`): la lista de candidatos se
   audita o no se publica. **Cero red.**
2. 🥇🥇 **RE-COMPROBAR LAS HUELLAS PUBLICADAS.** `98-D7` es la primera re-comprobación de una huella en esta KB
   y **falló**. *Pregunta: de las huellas sha256 publicadas en `agents/top.md` y `repos/foundations.md`,
   ¿cuántas reproducen hoy?* **Declárese `n_min` antes.** 🔑 **Es cero descubrimiento y toda verificación, que es
   el canal que esta KB lleva cuatro pasadas midiendo como el más productivo.**
3. 🔴 **QUITAR EL `break` DEL LOCUS 2 FUE UN ARREGLO; FALTA LA MEDIDA.** `98-D3` se corrigió pero
   **ningún repositorio del estrato resultó tener dos manifiestos en conflicto**, así que el arreglo está **sin
   un solo caso que lo ejercite**. *Pregunta: sobre `98-M1` = 1.710, ¿cuántos repos tienen ≥2 manifiestos, y en
   cuántos discrepan?* 🔴 **Un arreglo sin caso que lo pruebe es una hipótesis.**
4. 🔴 **EL LOCUS 7 —EL MAPA QUE APUNTA FUERA DEL REPOSITORIO— SIGUE SIN INSTRUMENTO, SEGUNDA PASADA.**
   `gtfs-zone` declara que `data/` *«keeps each source catalog's license»* y esta pasada lo volvió a clasificar
   como `SIN-RUTA-DE-DATOS`, que **no es lo mismo que "no hay mapa"**. 🔑 **Para un vertical hecho de espejos,
   ésta es la pregunta de licencia que más engagements va a tocar, y van dos pasadas nombrándola.**
5. ⬜ **`98-P6` CON DENOMINADOR MAYOR.** 5 de 5 es 100 % sobre cinco. *Pregunta: sobre ≥ 10 repositorios con
   mapa real tras normalizar, ¿cuántos reporta la API completos?* **Depende de ensanchar el estrato por debajo
   de ≥5 ficheros, que ya es aritmética: el escalón de 4 ficheros añade 131.**
6. ✅ **CERRADO Y NO RE-NOMINAR:** la nominación 1 de la 97 (**normalizar y recontar: implementada y medida,
   §736**) · la 2 (**estrato completo sin tope: barrido entero, `98-M2` = 105**) · **la 6-bis** (el chequeo 14
   de la 96 **SE CORRIÓ** esta pasada, ver abajo). 🔴 **`97-D4` queda cerrado; `97-D3` queda cerrado quitando el
   tope, no eligiendo desempate.**
7. 🔴 **LA DEUDA DE `retail`, UNDÉCIMA PASADA DE FLOTA:** `families_in()` no lee `PROPIETARIO` ni `TODOS LOS
   DERECHOS RESERVADOS`. **`travel` las tiene en su lector y esta pasada las verifica POR FIXTURA** — y pagó:
   `prhost/fnrh-sdk` y `lyestarzalt/x-dispatch` habrían caído en «desconocido». **Sigue siendo SÓLO el de
   `travel`.**
8. ⚠️ **DEUDA DE IDIOMA, UNDÉCIMA PASADA DE FLOTA** (`ja`/`hi`/`th`/`vi`/`ko`/`id`): el censo tiene **1.539
   feeds japoneses** y esta KB no ha medido una sola vez en japonés. 🔴 **Y la nominación 7 de la 96 (un
   artefacto CON atribución regional para LATAM) sigue abierta, TERCERA pasada: las licencias no tienen país y
   el sobre lo declaró antes de medir.**
""")

B["intel/market.md"] = ("## Pasada 98 (2026-12-29) — lectura cruzada", """## Huecos declarados de la pasada 98

🔴 **EL PLANO PRINCIPAL DE ESTA PASADA NO TIENE ATRIBUCIÓN REGIONAL, Y SE SELLÓ ASÍ ANTES DE MEDIR**
(obligación 59). Un identificador SPDX **no trae código de país**, igual que un `REUSE.toml` no lo traía en la
97. **De los 92 slugs de `98-M4` ninguno se puede asignar a una región por su licencia.** Las cuatro secciones
regionales de arriba se escriben, por tanto, **con lo que devolvieron las consultas regionales**, y el hueco se
declara región por región **en vez de repartirse a ojo**. **Segunda pasada consecutiva cerrando así.**

🔴 **LAS 4 CONSULTAS REGIONALES DEVOLVIERON CERO REPOSITORIOS, DECIMOQUINTA PASADA CONSECUTIVA.** Lo que hay por
esa vía es **prensa de conferencia y encuesta de proveedor**. Se declara, no se rellena.

⚠️ **CIFRAS DE TERCEROS:** las de Booking.com y Marriott Bonvoy son **estudios patrocinados por un actor del
mercado**; las de MarketsandMarkets son **previsión de proveedor** y van marcadas **[sin verificar]**. La multa
de **763 M USD a Trip.com Group** aparece hoy **sólo en titular** en las fuentes alcanzables: **sigue pendiente
de la resolución original**.

## Pasada 98 (2026-12-29) — lectura cruzada de regiones

| región | lo que esta pasada añade |
|---|---|
| North America | 🆕 **el regulador nombra el OBJETO: precio, asiento y cola de atención** — tres decisiones que un agente automatiza primero ⇒ la pregunta de arquitectura es la **trazabilidad de la DECISIÓN** |
| EMEA | 🥇 **la serie por fin tiene dos puntos: ~50 % hoy desde 26 % hace dos años** (misma fuente, mismo panel) · 🆕 Finnair (Native Order sobre Nevio) y Accor+IDeaS · 🔴 **las 4 familias europeas que el lector no leía son de aquí** |
| APAC | 🥇 **la empresa (79 %) sigue por delante del viajero (64 %), al revés que en el resto del mundo** · 🆕 **dirección del canal chino: exportar a APAC PRIMERO** ⇒ banco de pruebas de la reserva agentic |
| LATAM | 🥇 **primer actor PRIVADO regional nombrado: Rappi** (fidelización + pagos + viaje) · ✅ Chile queda con fecha (sept. 2026) · 🔴 **y los dos repos con raíz LATAM del estrato declaran AUSENCIA, no licencia** |

🔑 **La lectura cruzada de esta pasada: las cuatro regiones comparten el mismo cuello de botella y NINGUNA lo
tiene en la capa de modelo.** North America lo pone en la trazabilidad de la decisión, EMEA en la integración
con sistemas heredados (**40 %** de los hoteleros, Marriott Bonvoy), APAC en la ejecución sobre un comprador que
ya compró, y LATAM en la distancia entre **familiaridad declarada (89 %)** y compra. 🔴 **Las cuatro son trabajo
de integración, que es exactamente donde vive un estudio — y ninguna se resuelve eligiendo mejor modelo.**

### 🔧 Higiene de esta pasada

📌 **Fronteras del bloque `## Opportunities by region`, MEDIDAS EN EL FICHERO VIVO justo antes de escribir**
(obligación 85, **no estimadas desde el puntero**, `92-D5`): `### North America` **562** · `### EMEA` **3922** ·
`### APAC` **8093** · `### LATAM` **11842** · `## Posicionamiento Globant` **15900**. **El total se declara
aparte y NO se hereda.**
📌 **Insertadas 28 · 34 · 30 · 40 líneas** (NA · EMEA · APAC · LATAM), **de abajo hacia arriba** para que los
índices de las de arriba no se muevan, y **con guarda de idempotencia anclada a cabecera propia**, no a la
cadena suelta `pasada 98` (`93-D7`), que se declaró en **1** aparición antes de escribir un byte.
🔴 **`### Global` NO existe en este bloque y la puerta lo comprueba: no es un cajón de sastre.**

## Regional-insert pointer — pasada 99

🔴 **ESTE PUNTERO NO SE USA PARA ESTIMAR: se usa para COMPROBAR EL DESFASE y poder declararlo** (`92-D5`). La
99 debe **volver a medir las cinco fronteras en el fichero vivo** dentro de su propio insertador, igual que
hizo ésta. Valores **tras** la inserción de la 98, declarados MEDIDOS: **562 · 3922 · 8093 · 11842 · 15900**.
📌 **Medido esta pasada: declaradas DESPUÉS de la propia inserción, el desfase contra lo que la 97 dejó escrito
es 0 en las cinco.** La 97 ya lo había encontrado y esta pasada lo confirma por segunda vez.
""")


def append(path, cabecera, bloque):
    src = open(path, encoding="utf-8").read()
    n = src.count(cabecera)
    if n:
        print(f"  ABORTA {path}: la cabecera propia `{cabecera[:28]}...` ya existe x{n}")
        return False
    sueltas = src.count("pasada 98")
    print(f"  {path}: `pasada 98` suelta x{sueltas} ANTES de escribir "
          f"(guarda anclada a CABECERA, no a ella)")
    nuevo = src.rstrip("\n") + "\n\n" + bloque.rstrip("\n") + "\n"
    open(path, "w", encoding="utf-8").write(nuevo)
    print(f"    +{len(bloque.rstrip(chr(10)).split(chr(10))) + 1} lineas; "
          f"{len(nuevo.split(chr(10)))} lineas (antes {len(src.split(chr(10)))})")
    return True


if __name__ == "__main__":
    ok = all(append(p, c, t) for p, (c, t) in B.items())
    sys.exit(0 if ok else 1)
