
## Pasada 151 (2026-12-31) — patrones y recetas

> **Ruido #91.** `Patrón` es secuencia **GLOBAL** (máximo local medido antes de escribir: **339**);
> `Receta P151-{n}` es **por pasada**.

## Patrón 340 — El PAPEL de una celda es propiedad de su TABLA, no de su FILA

**Problema.** Una KB que publica sus propios errores escribe tres cosas en tablas idénticas:
**datos** (*«este repo es MIT»*), **correcciones** (*«decía MIT, es Apache»*) y **auditorías**
(*«este slug tiene registradas MIT y Apache en estas dos celdas»*). Un censo que lee filas las suma
las tres y declara contradicciones que no existen.

**Por qué un clasificador por fila no puede arreglarlo.** Medido esta pasada: pasar de un
clasificador **por fila** a uno **por tabla** mueve el recuento de **24 a 16** sobre la misma
población (commit `be088bb`). Los 8 que caen son filas de tablas cuya cabecera es
`| slug | celda A | celda B | lo que de verdad pasa |` o `| slug | familias en celda |`.
**Mirada sola, una fila de ésas es indistinguible de un dato: no hay nada en ella que la delate.**
Lo único que la delata es **la cabecera**, y la fila no la contiene.

**Receta.** Al recorrer el fichero, detectar el separador `|---|`, tomar la línea anterior como
**cabecera**, clasificar **la tabla**, y hacer que cada fila **herede** el papel:

```python
if re.match(r"^\|[\s:|-]+\|\s*$", line):      # separador => prev era la CABECERA
    papel_tabla = "AUDITORIA" if CAB_AUDIT.search(prev) else "DATO"
if not line.startswith("|") and line.strip():  # fuera de tabla => se reinicia
    papel_tabla = "DATO"
```

**Dónde se aplica en esta KB.** `compose/code/p151-ambito/censo151b.py`. Reparto medido en
`be088bb` sobre 2.122 filas con slug y celda de familia: **DATO 1.718 · CORRECCIÓN 215 ·
AUDITORÍA 107 · ACUSACIÓN 81 · ÁMBITO 1**. 🔑 **El 19 % de las celdas de licencia de esta KB no
son afirmaciones de licencia, y hasta esta pasada el censo las contaba como si lo fueran.**

🔴 **Vale para las doce industrias**: cualquier KB de la flota que publique auditorías de sus
propias celdas tiene este sesgo, y el sesgo **infla** su recuento de contradicciones.

## Patrón 341 — Dos celdas pueden tener razón las dos si el repositorio RELICENCIÓ entre las dos lecturas

**Problema.** `Kamra-PMS/kamra-pms` tiene registradas `AGPL-3.0` y `Apache-2.0`. El censo lo marca
como contradicción. Pero `verticals/solutions.md` de esta misma KB dice que **cambió de licencia en
48 horas** en noviembre de 2026.

🔑 **Entonces las dos celdas pueden ser correctas, cada una en su fecha, y el censo no tiene forma
de saberlo porque LA CELDA NO LLEVA FECHA DE LECTURA.** Un censo sin eje temporal **no puede
distinguir «me equivoqué» de «cambió»** — y son la respuesta opuesta: la primera pide corregir la
celda, la segunda pide **conservar las dos y fechar las dos**.

**Receta.** Toda celda de licencia lleva **la fecha en que se leyó el fichero**. Cuando dos celdas
del mismo slug discrepan:

1. si **comparten fecha** ⇒ es una contradicción: hay que leer los bytes y corregir una.
2. si **difieren en fecha** ⇒ es candidata a **relicenciamiento**: se conservan las dos, se fecha
   cada una, y la propuesta usa **la más reciente** diciendo cuál es.

**Coste.** Cero. Es una convención de escritura, no código. 🔴 **Pero es retroactivamente
imposible**: las celdas ya escritas sin fecha no se pueden clasificar sin releer los bytes, y por
eso esto se adopta **ahora** y no cuando haga falta.

## Patrón 342 — Una consulta que pide «players» devuelve EMPRESAS, y las empresas no tienen repositorio

**Problema.** Las cuatro consultas regionales obligadas de esta KB son
`AI {industria} {región} {año} adoption regulation players`. Siete pasadas midieron **cero
repositorios nuevos** con ellas y lo llamaron **saturación del canal regional**.

**La medición.** Esta pasada se extrajeron sus nombres propios y se resolvieron uno a uno con
`gh api search/repositories`: **Mindtrip, Spotnana, Nevio, RouteStack.ai, TripGenie, IDeaS G3,
Despegar, Decolar, Civitatis**. Devuelven **clones, scrapers de 2018 y pruebas técnicas de
candidatos a un puesto de trabajo**. 🔑 **Los nueve son productos COMERCIALES CERRADOS: no tienen
repositorio que encontrar.**

**La lectura.** La consulta **global** pregunta por **proyectos** (`open source`, `github`, `MIT`).
La **regional** pregunta por `adoption regulation players`, y en travel un *player* es una
compañía. **No es un canal agotado: es una pregunta distinta, respondida correctamente.**

**Receta.** Separar las dos preguntas en vez de puntuar su mezcla:

- para **inteligencia de mercado por región** ⇒ dejar la consulta tal cual; funciona (ver
  `intel/market.md` de esta pasada: cuatro regiones con cifras y tres huecos declarados).
- para **repositorios por región** ⇒ hace falta otra consulta, que nombre **proyecto** y
  **geografía**, no *players*: `open source {industria} {país} github license`.

🔴 **Es un arreglo de PROMPT, no de código**, y por eso lleva nueve pasadas sin hacerse.
**Confundir «el canal está agotado» con «la pregunta era otra» cuesta cuatro consultas por pasada.**

## Patrón 343 — La ausencia de una concesión se mide en 15 grafías, no en 5 — y `License` en caja de título es una de ellas

**Problema.** `Heinkhantphyoe/Trip-Genie` da `MIT` en el campo `license` de la API de GitHub y
**404 en las 6 grafías habituales** (`LICENSE`, `LICENSE.md`, `LICENSE.txt` × 2 ramas). Con el
criterio de 5 grafías de la pasada 150 se habría publicado como **ausencia medida**.

**La medición.** Ampliando a **15 grafías × 2 ramas**: **`main/License`** y **`master/License`**,
*inicial en mayúscula*, 1.073 B, *«Permission is hereby granted, free of charge»*. **2 aciertos de
30 sondas, y los 2 en la grafía número 6.**

**La grafía que faltaba, para que no vuelva a faltar:**

```
LICENSE  LICENSE.md  LICENSE.txt  LICENCE  LICENCE.md  COPYING  COPYING.txt
License  License.md  license  license.md  LICENSE-MIT  MIT-LICENSE  Licence  NOTICE
```

**El control que lo valida.** No basta con que aparezca una concesión nueva: hace falta que **una
ausencia conocida siga siendo ausencia**. La ausencia que la pasada 150 publicó de
`dingtom336-gif/flyai-plan-japan-travel` se re-sondeó a las 30 y **se sostiene: 30 de 30 dan 404**.
🔑 **El mismo instrumento, ampliado, rescata una concesión real y deja intacta una ausencia real.
Eso es lo que distingue ampliar un barrido de aflojar un criterio.**

🔴 **Y la simetría con `retail`:** su pasada 89 midió que el campo `license` de la API se equivoca
**en dirección permisiva**. Aquí la API **acertó** y falló **la sonda**. **Los dos modos de fallo
existen. La autoridad no es ninguno de los dos canales: es el fichero leído en bytes.**

## Receta P151-1 — Leer una concesión que se declara ABREVIADA, y con ÁMBITO

**Para qué.** Catalogar la licencia de un repositorio cuando el fichero (a) usa la **abreviatura**
(`AGPL v3`) y nunca el nombre completo, o (b) **concede dos o tres veces** con ámbitos distintos.

**Piezas, todas en `compose/code/p151-ambito/`:**

| Pieza | Qué hace |
|---|---|
| `lector_v4_151.py` → `fam_of_v4(path)` | **Una** familia: localiza la **frase que concede** por **offset más bajo** y, si la frase no trae familia pegada, la resuelve en la **ventana de ±300 caracteres**. |
| `lector_v4_151.py` → `familias_v4(path)` | **Lista** `[(familia, ámbito)]`: agrupa el fichero en **bloques** y busca familia **y** ámbito dentro de cada bloque. |
| `regresion151.py` | Compara una versión del lector contra las anteriores slug a slug. 🔴 **Ver `151-D1`: esta pieza tuvo un fallo de caída entre ramas y hay que correrla CONTRA EL `diff` DIRECTO, no sola.** |

**Cómo se enchufa:**

```bash
# 1. CONTROLES primero, positivos y negativos en la misma corrida (150-D1, 89-D2 de retail)
#    y con un positivo por CADA VÍA del lector, no sólo por una.
python3 -I - <<'PY'
from lector_v4_151 import fam_of_v4
for n in ("pos_mit","pos_agpl_abrev","pos_gpl3_nombre_completo","neg_vacio","neg_reservados"):
    print(n, fam_of_v4("ctrl/"+n))
PY
# 2. la población, con la guarda de cuerpos abiertos gritando por stderr
python3 -I lector_v4_151.py cache.tsv uno cuerpos/ > v4.tsv
# 3. el diff DIRECTO contra la versión anterior -- no el comparador, el diff
join -t$'\t' -j1 <(cut -f1,5 v3.tsv|sort) <(cut -f1,5 v4.tsv|sort) | awk -F'\t' '$2!=$3'
```

**Las dos reglas que lo hacen funcionar, y las dos salieron de un cuerpo real:**

1. **La frase genérica de GNU.** `openimis/openimis-fe_js` escribe *«This program is free software:
   you can redistribute it and/or modify it under the terms of the GNU AGPL v3 License»* y
   **nunca** *«Affero General Public License»*. Un lector que sólo busca nombres completos devuelve
   `SIN_FAMILIA` sobre un AGPL-3.0 perfectamente declarado.
2. **La versión se resuelve TAMBIÉN por la vía de la ventana.** Ver `151-D3`: al principio no se
   hacía, y dos cuerpos (`hsdn/metar-taf`, `mgoberfield/GIFTs`) pasaron de `GPL-3.0` a `GPL` a
   secas. **Una familia sin versión es una celda a medias** (`150-D4`).

**Resultado medido** sobre los **249 cuerpos cacheados**, **cero red**: **0 regresiones**,
**2 recuperaciones** (`openimis/openimis-fe_js` → `AGPL-3.0`; `backmarket-oss/dac7` →
`Etalab-2.0`), **247 idénticas**, y el residuo `SIN_FAMILIA` pasa de **2 a 0**.

## Receta P151-2 — Adjudicar las contradicciones de licencia de una KB sin tocar la red

**Para qué.** Una KB con miles de celdas de licencia acumula contradicciones. El impulso es
re-descargar todo. **No hace falta: la mayoría se adjudica con lo que ya está en disco.**

**Los cuatro pasos, en este orden:**

1. **Clasificar el PAPEL por tabla** (`Patrón 340`) ⇒ en esta KB, de **35 a 16**. Lo que cae no
   eran contradicciones: eran las auditorías de la propia KB.
2. **Normalizar la caja del slug** (`151-D5`) ⇒ los slugs de GitHub no distinguen mayúsculas;
   sin `.lower()`, `OpenTripPlanner/OpenTripPlanner` y `opentripplanner/OpenTripPlanner` son **dos
   cajones** y **una** contradicción se parte en dos y se sub-cuenta.
3. **Pasar el lector de bytes sobre los cuerpos ya cacheados** ⇒ **6 de 16 adjudicados con cero
   red**. Tres resultan celdas **mal publicadas** y tres, la misma familia a dos precisiones.
4. **Separar lo que queda en dos montones**: *sin cuerpo cacheado* (⇒ una ronda de red, acotada y
   presupuestada: 10 repos) y *candidatas a relicenciamiento* (⇒ `Patrón 341`, se fechan, no se
   corrigen).

**La salida es una lista de celdas con `fichero:línea`, no un número.** Ejemplo real de esta
pasada, listo para editar:

| Celda | dice | **debe decir** | evidencia |
|---|---|---|---|
| `agents/top.md:8608` · `repos/foundations.md:742` · `verticals/solutions.md:257` | `LGPL-3.0` | **`GPL-3.0`** | `GIScience/openrouteservice`, 35.150 B, *«GNU GENERAL PUBLIC LICENSE Version 3»* @1 |
| `repos/foundations.md:9550` | `CC-BY-4.0` | **`CC-BY-3.0`** | `MobilityData/gbfs`, *«Creative Commons Legal Code / Attribution 3.0 Unported»* @0 |
| `repos/foundations.md:6373` | `CC0` | **`CC-BY`** | `mak4lab/aphis-pet-travel-data`, *«Creative Commons Legal Code»* @0. **`CC0` no obliga a atribuir y `CC-BY` sí: no son intercambiables.** |

🔑 **Cuatro pasadas de esta KB narraron «hay contradicciones». Ésta nombra las celdas. La
diferencia entre las dos cosas es `.lower()`, una cabecera y un lector que ya estaba escrito.**

## Receta P151-3 — Entrar en el canal municipal que el Mundial 2026 dejó montado

**La plaza, medida y no supuesta** (`151-P5`, 8 entidades nombradas antes de buscar): **4 de 4
ciudades** tienen canal de WhatsApp turístico oficial y **0 de 4 estados/provincias**.
**El comprador es el MUNICIPIO.**

| Ciudad | Qué tiene montado | Punto de entrada |
|---|---|---|
| **Ciudad de México** | **Xoli** en WhatsApp (55 6565 9395), 24 h, de la ADIP + Sectur + Cultura, **hecho para el Mundial 2026** | El torneo **ya pasó**. El canal sigue, con capacidad pagada y sin evento. **Reconversión a atención permanente.** |
| **CABA** | **Hub de Turismo** (+54 9 11 5026 1318) **y Boti** (11-5050-0147, GPT-4o desde 2024), que atiende turismo con la palabra *«Turismo»* | **Ya hay un agente LLM en producción**: el encargo no es construirlo, es **ampliar su dominio y trazar sus respuestas**. |
| **Bogotá** | **IDT**: WhatsApp 7:00–19:00 **+ Candelaria**, chatbot propio 24 h | 🔑 **Humano en horario de oficina y bot fuera de él: la frontera entre los dos es donde se pierde el caso.** El encargo es el **traspaso con traza**. |
| **Medellín** | **Asesor Virtual Medellín.Travel**, 24/7 web y WhatsApp | Ya desplegado por la Secretaría de Turismo. **Integración con oferta y reserva local.** |

**Y las 4 que NO lo tienen son el otro encargo, que es distinto y hay que no confundir:**

- **Quintana Roo** opera la **app Guest Assist** + *call center* de Sedetur. **No falta canal:
  falta que el canal esté donde el turista ya escribe.** Encargo: **puente app ⇄ WhatsApp**.
- **Pernambuco** (CAT en aeropuertos, TIP, Boa Viagem, Arsenal, Shopping Recife, y el itinerante
  **Pernambulando**) y **Bahía** (puestos **SAT**, teléfono +55 71 3116-4000) atienden
  **presencialmente**. 🔴 **No es un hueco de digitalización: es un canal humano con presupuesto y
  personal. Un agente ENTRA en él como apoyo al agente de mostrador — no lo sustituye, y una
  propuesta que proponga sustituirlo pierde.**
- **Oaxaca** es el único hueco limpio, y viene con su propio aviso: un estudio del propio estado
  advierte de **confusión sobre cuál es la cuenta oficial**. **Lo primero que hay que vender ahí no
  es un bot: es una cuenta oficial única y verificable.**

**Cómo se monta, con las piezas de esta KB:**

```
[WhatsApp Business API del municipio]   <- ya existe en CDMX, Bogotá, Medellín, CABA
          ↓
[Capa de traza: toda respuesta guarda pregunta, fuente y por qué ordenó así]
          ↑  es el MISMO artefacto que North America pide por antidiscriminación
             y EMEA por el AI Act  (ver intel/market.md de esta pasada)
          ↓
[Dominio turístico tipado]  valhalla (MIT) / photon  -> rutas e isócronas
                            alibaba-flyai/flyai-skill (MIT) -> reserva, donde aplique
          ↓
[Traspaso a humano]  Bogotá 7-19 h · Quintana Roo call center · PE/BA mostrador CAT/SAT
```

⚖️ **La licencia decide dónde se extiende, y por eso va aquí y no en una nota:** **Odoo** y
**QloApps** admiten **módulo** propietario (LGPL-3.0 y AFL-3.0 en módulos); **Huly** obliga a
**fichero nuevo** (EPL es copyleft por fichero); **TREK** (AGPL-3.0) **no va en ningún sitio si el
entregable es un SaaS a cliente**; y **`mazvv/travelcrm` es GPL-3.0**, así que sirve como **modelo
de dominio** y no como base de código. 🔴 **Y si se toca `backmarket-oss/dac7`, recuérdese que sus
esquemas son `Etalab-2.0` y no Apache: la obligación de atribución viaja con el ESQUEMA.**
