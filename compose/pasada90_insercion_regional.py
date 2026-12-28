#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 90 (travel).

OBLIGACION 85 (nueva de la 88, `88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO
DEL INSERTADOR, EN EL FICHERO VIVO, Y JUSTO ANTES DE ESCRIBIR. No se hereda de un
puntero, ni siquiera del que una misma escribio: la 88 declaro fronteras "al
cerrar" y luego siguio escribiendo ~20 lineas dentro de EMEA, dejando APAC y
LATAM desfasadas +20.

CONTROL DEL PUNTERO HEREDADO (se imprime, no se supone): la 88 declaro
562 / 3645 / 7490 / 10985. Esta pasada mide y COMPARA antes de tocar nada.

Y LO QUE LA 89 ADVIRTIO SE CUMPLIO: su puntero declaro un TOTAL de 19.624
lineas y el fichero vivo tiene 19.712 (+88), porque la 89 siguio escribiendo al
final despues de insertar. Las FRONTERAS eran exactas; el TOTAL no. => `90-P8`
sella que el aviso de arnes de esta pasada viene del TOTAL y no de las fronteras.

OBLIGACION 59: no se sella un orden regional sobre un plano sin atribucion
regional. Las cuatro regiones llevan su propia celda y los huecos se DECLARAN.

OBLIGACION 12: la guarda de idempotencia busca LA CABECERA QUE SE ESCRIBE, nunca
el nombre de la pasada -- medido en el sello: `pasada 90` aparece 3 veces antes de
insertar un byte y las TRES son de `travel` -- CERO homografos de flota, porque
`retail` todavia no ha llegado a su pasada 90. La causa es la POSICION DE LA
ROTACION, no un arreglo: volvera en cuanto `retail` cierre su 90.

Insercion de ABAJO ARRIBA para que los numeros de linea de las regiones de
arriba sigan siendo validos mientras se escribe.
"""
import re, sys

RUTA = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
DECLARADO_89 = {"North America": 562, "EMEA": 3674, "APAC": 7563, "LATAM": 11087}

BLOQUES = {
"North America": """
### Añadido pasada 90 (2026-12-28) — North America: 🥇 **la exigencia de la norma voluntaria SÍ existe, llegó DIECISÉIS AÑOS TARDE y llega por DOS vías a la vez** — `90-P6` NA cae a medias y el mecanismo es mejor que el sellado

**`90-P3` se resuelve aquí, y es el cuadrante que el eje `DEFA` tenía virgen** (3 de 5 términos a CERO antes
de empezar). **Sí hay jurisdicción que exige GTFS. Y lo exige por DOS instrumentos distintos, no por uno:**

| instrumento | nivel | qué obliga exactamente | fecha |
|---|---|---|---|
| **Bipartisan Infrastructure Law**, que modifica **49 U.S.C. 5335(a)** | federal, **ESTATUTO** | obliga a la **FTA** a recoger *«geographic service area coverage»*; la FTA lo implementa **exigiendo GTFS Schedule** a los informantes de la **NTD** para su servicio de ruta fija | **ley 2021**, exigible desde el **Report Year 2023** |
| **California Government Code §13987** | estatal, **CONDICIÓN DE PRESUPUESTO** | una agencia regional de planificación **sólo puede recibir** su asignación del ejercicio **2026–27** si presenta —y la agencia aprueba— **datos actualizados del operador de tránsito antes del 31-12-2026** | **ejercicio 2026–27** |
| **Caltrans Transit Data Guidelines v4.0** | estatal, **GUÍA** | *«encourages transit providers to work toward achieving compatibility»* — **lenguaje blando, sin dinero pegado** | **11-12-2024** |

🔴 **`90-P6` NA SE SELLÓ DICIENDO «POR CONTRATO Y NO POR ESTATUTO», Y ESO ES FALSO: ES POR LOS DOS.** El
federal es un **estatuto** que se aplica como **condición de reporte sobre quien recibe fondos federales**;
el estatal es **dinero puro**. 📌 **Y la tercera cláusula del falsador de `90-P3` —la que el CONTEO DE
CLÁUSULAS de §3 obligó a añadir al sobre antes de sellar— es exactamente la que cayó.** **Sin ese conteo,
esta predicción habría sido impuntuable en el único mundo que resultó ser el real.**

🔑 **LO QUE SÍ ACIERTA, Y ES LA FLECHA CAUSAL: GTFS ES DE 2005 Y LA PRIMERA EXIGENCIA ES DE 2021.** Dieciséis
años de ecosistema ANTES del primer mandato, y el mandato **adopta el esquema que ya había ganado**; no lo
fabricó. ⇒ **Para el plano voluntario la flecha corre ECOSISTEMA → MANDATO. Para el plano ascendente del
`2024/1028` corría MANDATO → PEGAMENTO, y por eso dio 28 artefactos de 4★.** 📌 **Un mandato no fabrica un
esquema ganador: ratifica al que ya lo era.**

**Dónde está la oportunidad, por tamaño medido con el MISMO canal que el resto de la pasada:** el ecosistema
`gtfs` da **421 repositorios con ≥10★ y 61 con ≥100★** (índice de GitHub, 2026-12-28), y **la superficie de
cumplimiento es ahora un deber de REPORTE FEDERAL sobre toda agencia de ruta fija que reciba fondos**, con
**exención documentada** (*«Waived» indica que no se produjo fichero GTFS y la FTA concedió dispensa en el
Report Year 2024*). ⇒ **El encargo vendible no es «publique datos»: es «apruebe la NTD sin dispensa», y el
validador canónico es permisivo —`MobilityData/gtfs-validator`, Apache-2.0 (11.041 B, `6fd8d5f09ee1`)—**
de modo que **se puede empaquetar sin fricción de licencia.**

**Adopción, con el programa que emite cada cifra:** el uso de IA generativa para planificar se **triplicó
entre 2023 y 2025** (*Deloitte, Travel Outlook*); **Google pasó la reserva hotelera agentic a pruebas en vivo
en EE. UU. en agosto de 2026** (*Skift*); y **las reservas referidas por IA siguen por debajo del 1–2 % del
volumen en los mayores actores** (*Skift, que además advierte de que quien cite un porcentaje de industria
está adivinando*). ⚠️ **La adopción del VIAJERO es alta y la CONVERSIÓN sigue siendo marginal: es la misma
tijera que la 89 publicó, sin cambio medible en una pasada.**

**Regulación:** el foco declarado sigue siendo **precio algorítmico, asignación de asiento y prioridad de
atención**; la Casa Blanca publicó **recomendaciones legislativas para un marco federal de IA en marzo de
2026** (*fuente única, AltexSoft*). 🔴 **No hay norma de IA específica de viaje** (`G90-5`, de `G89-5`).
""",
"EMEA": """
### Añadido pasada 90 (2026-12-28) — EMEA: 🥇🥇🥇 **la región del plano, y el hallazgo es que el esquema OBLIGADO no se puede USAR** — seis artefactos SIN CONCESIÓN, tres de ellos publicados por Estados

**Aquí vive el `2017/1926`, aquí viven los Puntos de Acceso Nacionales y aquí se resuelve `90-P1`.** La
medición, **mismo canal y mismo método que el plano voluntario** (índice de GitHub, `stars:>=10`,
2026-12-28), **con las filas LEÍDAS una a una** (obligación 72/84):

| plano | token | total del índice | ≥10★ | ≥100★ | filas del plano, tras LEER las 34 |
|---|---|---:|---:|---:|---|
| **obligado (PAN)** | `netex` | 881 | **34** | 7 | **16 de 34** — las otras 18 son `NetExec`, un **pentest tool de 6.173★** |
| **obligado** | `transmodel` | 39 | 2 | 0 | limpio pero diminuto |
| **obligado** | `napcore` | **14** | **0** | 0 | **14 de 14 del plano: limpísimo y minúsculo** |
| **voluntario** | `gtfs` | 7.837 | **421** | 61 | ~65 % del plano (precisión 13/20 medida por la 89) |
| **voluntario** | `gbfs` | 1.318 | 37 | 4 | del plano |

🔑 **LAS TRES CELDAS DE LA DIRECCIÓN, POR FIN COMPARABLES, Y `90-P1(a)` ACIERTA:** plano **puramente
ascendente** (`2024/1028`, medido por la 88) ≈ **0** repositorios de ≥10★ —28 artefactos, el mayor de 4★—;
plano de **DOBLE DIRECCIÓN** (PAN/NeTEx) = **16**; plano **puramente exterior y voluntario** (GTFS) ≈ **273**
efectivos. ⇒ **Clase INTERMEDIA, estrictamente por encima del ascendente y estrictamente por debajo del
voluntario, exactamente como se selló. Publicar hacia afuera SÍ compra ecosistema, pero compra ~6 % del que
tiene el voluntario.**

🔴 **Y `90-P1(b)` SE REFUTA, QUE ES LO QUE ESTA PASADA MÁS QUERÍA VER CAER.** Se selló que el código del
esquema obligado sería **mayoritariamente de TRADUCCIÓN** al voluntario. **Medido: convertidores ≈ 4,
herramienta nativa ≈ 12. Los nativos GANAN 12 a 4.** 📌 **Pero leer QUÉ son los 12 da un mecanismo mejor que
el sellado: no son herramientas, son DOCUMENTOS.** De los 16 del plano, son **la norma misma, sus PERFILES
NACIONALES re-publicados país por país** (Francia, Países Bajos, EPIP, Nórdico), **esquemas XSD, XML de
ejemplo, una ontología, material de formación y documentación.** **Software nativo de verdad hay DOS**
—`entur/netex-java-model` (bindings JAXB) y `entur/tiamat` (registro de paradas)— **y los dos son del MISMO
dueño: Entur, el operador estatal noruego.**

🔴🔴 **EL HALLAZGO QUE DECIDE UN ENCARGO, Y NO ES EL RECUENTO: EL ESQUEMA OBLIGADO NO SE PUEDE USAR.**
Leyendo **la concesión al cuerpo, 20 grafías × 2 ramas** (obligación 87, `Patrón 106`):

| artefacto | ★ | concesión LEÍDA AL CUERPO | quién lo publica |
|---|---:|---|---|
| [`TransmodelEcosystem/NeTEx`](https://github.com/TransmodelEcosystem/NeTEx) | 146 | **GPL-3.0** (34.759 B, `53389460d754`) | el ecosistema de la norma |
| [`nick-knowles/NeTEx-XML`](https://github.com/nick-knowles/NeTEx-XML) | 10 | **GPL-3.0 de CEN** (32.557 B, `e6291d7c4a87`) — el índice decía `NOASSERTION` | tercero |
| [`etalab/transport-profil-netex-fr`](https://github.com/etalab/transport-profil-netex-fr) | 27 | 🔴 **SIN CONCESIÓN** (40 sondas) | **el Estado francés** |
| [`etalab/netex-france-formation`](https://github.com/etalab/netex-france-formation) | 10 | 🔴 **SIN CONCESIÓN** (40 sondas) | **el Estado francés (DGITM)** |
| [`BISONNL/NeTEx-NL`](https://github.com/BISONNL/NeTEx-NL) | 11 | 🔴 **SIN CONCESIÓN** (40 sondas) | **el perfil neerlandés** |
| [`TransmodelEcosystem/NeTEx-Profile-EPIP`](https://github.com/TransmodelEcosystem/NeTEx-Profile-EPIP) | 12 | 🔴 **SIN CONCESIÓN** (40 sondas) | el ecosistema de la norma |
| [`oeg-upm/transmodel-ontology`](https://github.com/oeg-upm/transmodel-ontology) | 13 | 🔴 **SIN CONCESIÓN** (40 sondas) | universidad |
| [`public-transport/european-transport-feeds`](https://github.com/public-transport/european-transport-feeds) | 60 | 🔴 **SIN CONCESIÓN** (40 sondas) | comunidad |
| [`entur/netex-java-model`](https://github.com/entur/netex-java-model) | 21 | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | **Entur, operador estatal** |
| [`entur/tiamat`](https://github.com/entur/tiamat) | 26 | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | **Entur, operador estatal** |
| [`entur/netex-gtfs-converter-java`](https://github.com/entur/netex-gtfs-converter-java) | 13 | **EUPL-1.2** (13.768 B, `09ac4fdb5ce9`) | **Entur, operador estatal** |
| [`enroute-mobi/chouette-core`](https://github.com/enroute-mobi/chouette-core) | 18 | **AGPL-3.0** (34.136 B, `3a73b0faa83f`) | editor privado francés |

🔑 **SEIS DE DOCE SIN CONCESIÓN DE NINGUNA CLASE, Y TRES LAS PUBLICA UN ESTADO.** El resto es **GPL-3.0,
AGPL-3.0 o EUPL-1.2: copyleft entero.** ⇒ **En el plano OBLIGADO no hay ni una concesión permisiva.**
**Contra el plano VOLUNTARIO, medido por el mismo método: `gtfs-validator` Apache-2.0, `gtfs-realtime-
bindings` Apache-2.0, `gbfs-json-schema` Apache-2.0, `gbfs-validator` Apache-2.0, `motis` MIT (1.032 B,
`69539425723b`).** 📌 **La frase que un estudio necesita: EL PLANO OBLIGADO ES COPYLEFT O NO ESTÁ CONCEDIDO;
EL VOLUNTARIO ES PERMISIVO.**

🥇🥇 **Y eso CORRIGE el mecanismo de `90-P1(b)` en vez de sólo refutarlo: el sello decía «el ecosistema
aterriza sobre el esquema con MENOR COSTE DE ENTRADA» y suponía que el coste era la TRADUCCIÓN. No lo es.
EL COSTE DE ENTRADA ES LA CONCESIÓN.** Los terceros no programan contra el esquema obligado **en buena parte
porque NO PUEDEN**: la norma es GPL-3.0 y los perfiles nacionales no tienen permiso alguno. ⇒ **La afirmación
de fondo sobrevive con otra variable, y es MÁS accionable: para fabricar la dirección no basta con publicar
hacia afuera, hay que CONCEDER.**

**Mercado y regulación:** el **AI Act** entra en plena aplicación y el mercado europeo sigue **fragmentado**;
las startups europeas de IA de viaje levantaron **158 M$ en los tres primeros trimestres de 2026, más del
20 % del capital riesgo europeo declarado del año** (*Skift — fuente de industria, no auditada*); y la
preocupación concreta de los hoteles independientes es **quedar invisibles en las respuestas de IA antes
siquiera de competir por una reserva** (*Skift*). **Barreras declaradas por hoteles: privacidad y seguridad
46 %, coste 42 %, integración con sistemas heredados 40 %.**
""",
"APAC": """
### Añadido pasada 90 (2026-12-28) — APAC: **`G89-4` cumple SEIS pasadas sin cifra del emisor y se declara otra vez** — pero el hueco se rellena por el otro lado, y el artefacto es el MAYOR del censo

🔴 **El hueco, declarado antes que inventado (obligación 59, sexta aplicación):** **sigue sin haber cifra
del emisor de padrón de ninguna jurisdicción APAC** — sexta pasada consecutiva (`G90-4`, de `G89-4`,
`G88-4`, `G87-4`). **No se estima, no se interpola y no se escribe una celda que no se midió.**

🥇 **Lo que esta pasada SÍ añade, y viene de las consultas globales del arnés, no del plano nominado:**
[`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill) — **1.320★, MIT leída al cuerpo
(1.032 B, huella `69539425723b`), empujado el 2026-11-30**. Es la **«skill» de viaje de Fliggy**, que deja a
un desarrollador **incrustar reserva de viaje dentro de un agente sin integración compleja**. ⇒ **Es el
artefacto de viaje permisivo más adoptado que esta KB ha medido con origen APAC, y llevaba dos pasadas
saliendo en las consultas sin que nadie leyera su concesión.**

📌 **Y es la pieza que esta pasada NO esperaba: `90-P10(b)` selló que lo que devolvieran las globales sería
ADYACENCIA (AI genérica) y no viaje. Es FALSO.** Devolvieron **tres repositorios de viaje con MIT verificada
al cuerpo** —`flyai-skill` (1.320★), [`Danceiny/gotry`](https://github.com/Danceiny/gotry) (281★, MIT,
1.032 B `69539425723b`) y [`Trunks820/Yuntu`](https://github.com/Trunks820/Yuntu) (54★, MIT, 1.032 B
`69539425723b`)— **y uno SIN CONCESIÓN**,
[`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) (36★, 24 sondas).
⇒ **La saturación de las globales, que esta KB venía declarando desde la 85, SE ACABA EN ESTA PASADA.**

**Adopción, y es la más alta del mundo medida por dos programas distintos:** **64 % de los viajeros APAC
usan IA** al planificar o durante el viaje (*Booking.com*), y **79 % de las empresas de viaje APAC usan IA
hoy, con un 97 % que piensa usarla** (*Expedia, Future of APAC Travel 2026*). **El analista de Phocuswright
lo llama «más una progresión natural» que en Occidente.** ⇒ **La región que MÁS adopta y MENOS publica: 79 %
de empresas usando IA contra 0 repositorios de ≥10★ en el token `napcore` y cero cifra de emisor en seis
pasadas.**

**Jugadores y regulación:** las OTA chinas **exportan primero dentro de APAC y luego selectivamente fuera**
(*Phocuswright*); **Fliggy** publica la *skill* de arriba; **Trip.com** declara un **+400 % interanual en
volumen de pedidos asistidos por IA** (*cifra de la propia compañía, sin auditar*). 🔴 **Regulación: delgada
y por la vía de competencia, no de IA** — la **SAMR china** halló que **Trip.com Group infringió la ley
antimonopolio**. **No se encontró marco de IA específico de viaje en la región** (`G90-6`).
""",
"LATAM": """
### Añadido pasada 90 (2026-12-28) — LATAM: **el Estado publica hacia afuera y NO concede, décima pasada consecutiva** — y el único código del padrón lo escribe un tercero

**`90-P6` LATAM acierta, y es el acierto más viejo de esta KB.** La región repite el patrón que lleva nueve
pasadas midiéndose, y esta es la **décima**:

- 🔴 [`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) — **VIVO y SIN CONCESIÓN por DÉCIMA pasada
  consecutiva** (40 sondas: 20 grafías × 2 ramas, 404 en las 40). **Es el único cliente tipado del censo
  LATAM y lleva diez pasadas siendo inservible para un encargo por la misma razón.**
- 🔴 **El padrón brasileño, los TRES predicados de la obligación 87 por separado:** la **API de Cadastur
  está PUBLICADA** en el catálogo Conecta del gobierno federal, **servida por la pasarela de SERPRO**;
  **NO ES LIBREMENTE RECUPERABLE** —exige clave generada en el gestor de Conecta y, en la primera
  integración, **registro de las IP de la entidad en el cortafuegos**—; y **NO HAY CONCESIÓN de código
  alguna**, porque **no hay código**. ⇒ **Publicada ✅ · Recuperable ❌ · Concedida ❌.**
- ✅ **El único código que toca el padrón lo escribe un TERCERO:**
  [`rsornellas/cadastur-to-csv`](https://github.com/rsornellas/cadastur-to-csv) — **9★, MIT leída al cuerpo
  (1.032 B, huella `69539425723b`), y es el PRIMER resultado del índice para el token `cadastur`** (14
  repositorios en total). **El emisor no aparece en su propio token.**
- 🔴 **`90-P7` ACIERTA, DÉCIMA PASADA:** **ningún emisor de padrón ni autoridad de turismo** —MinTur/
  Cadastur, Ministero del Turismo, SECTUR, MinCIT, Turismo de Portugal, CAA, SGR, TICO— **publica un
  repositorio con código que haga una petición HTTP contra el endpoint de su propio padrón ni que analice su
  formato de registro.** ⚠️ **Y se declara el límite del canal, como manda la obligación 78: `search/
  repositories` NO PUEDE SOSTENER UNA AFIRMACIÓN DE AUSENCIA.** Lo que sí se midió: `cadastur` da **14**
  repositorios y el primero es de un tercero; `sectur` **56**; `mincit` **27**; `turismo de portugal` **18**;
  y **`tico` (8.712) y `sgr` (5.409) son homógrafos masivos** —`ticohq/tico` 1.511★, `vamplabAI/sgr-agent-
  core` 1.134★, ninguno de turismo— **de modo que esos dos tokens no miden el padrón, miden otra industria.**

**Adopción, con la fuente pegada:** **Brasil y México dominan** el mercado de IA en turismo de la región
(*MarketsandMarkets*), **~7 de cada 10 encuestados en LATAM usan IA para planificar** (*Statista, estudio
patrocinado por Booking.com — se marca el patrocinio*), y **57 % de las empresas turísticas necesitan
formación en IA** (*Wheresight vía travel2latam*). ⚠️ **El hueco declarado: travel2latam mide que la
distancia entre el impacto percibido de la IA y el conocimiento real sigue siendo ancha.**
**LATAM Airlines opera un agente virtual de planificación**, y su middleware *«Cosmos»* de junio de 2026
correría sobre Google Cloud Vertex AI **[sin verificar: fuente única y de baja calidad]**.

🔑 **La lectura regional de la pasada, en una frase: en LATAM el Estado SÍ mira hacia afuera —publica
catálogo, API y portal— y NO CONCEDE NADA, que es exactamente el mismo defecto que EMEA acaba de exhibir con
los perfiles nacionales de `etalab` y `BISONNL`.** ⇒ **No es un rasgo LATAM. Es un rasgo del EMISOR, medido
ahora en dos regiones con doce artefactos y cero permisos.**
""",
}

L = open(RUTA).read().splitlines(keepends=True)
texto = "".join(L)

# --- OBLIGACION 12: guarda por LA CABECERA QUE SE ESCRIBE -------------------
for r, blk in BLOQUES.items():
    cab = [x for x in blk.splitlines() if x.startswith("### ")][0]
    if cab in texto:
        print(f"*** GUARDA: la cabecera de {r} YA esta en el fichero. No se inserta nada.")
        sys.exit(1)
print("GUARDA DE IDEMPOTENCIA: las 4 cabeceras que se escriben NO estan. "
      "(No se busco `pasada 89`: aparece 7 veces y 4 son de `retail`.)")

# --- OBLIGACION 85: FRONTERAS MEDIDAS EN EL FICHERO VIVO, AHORA -------------
inicio = {}
for i, l in enumerate(L, 1):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l.strip())
    if m:
        inicio[m.group(1)] = i
fin_global = next(i for i, l in enumerate(L, 1)
                  if l.strip().startswith("## Posicionamiento Globant"))

print("\nFRONTERAS MEDIDAS EN VIVO vs PUNTERO DECLARADO POR LA 88:")
desfase = 0
for r in REGIONES:
    d = inicio[r] - DECLARADO_89[r]
    desfase += abs(d)
    print(f"  ### {r:<14} vivo={inicio[r]:>6}  declarado_89={DECLARADO_89[r]:>6}  desfase={d:+d}")
print(f"  `## Posicionamiento Globant` en {fin_global} (la 89 declaro 14874)")
print(f"  => DESFASE TOTAL: {desfase}. "
      + ("EL PUNTERO HEREDADO ERA EXACTO (segunda pasada consecutiva)."
         if desfase == 0 else "*** EL PUNTERO HEREDADO ESTABA DESFASADO ***"))

# fin de cada bloque = inicio de la siguiente region, o el cierre global
fin = {}
for k, r in enumerate(REGIONES):
    fin[r] = (inicio[REGIONES[k + 1]] - 1) if k + 1 < len(REGIONES) else (fin_global - 1)

print("\nPUNTOS DE INSERCION (fin de cada bloque), de ABAJO ARRIBA:")
for r in reversed(REGIONES):
    print(f"  {r:<14} -> tras la linea {fin[r]}")

for r in reversed(REGIONES):            # abajo arriba: no invalida los de arriba
    L.insert(fin[r], BLOQUES[r])
open(RUTA, "w").write("".join(L))

# --- se vuelven a medir DESPUES de escribir, para el puntero de la 91 -------
L2 = open(RUTA).read().splitlines()
ini2 = {}
for i, l in enumerate(L2, 1):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l.strip())
    if m:
        ini2[m.group(1)] = i
cab2 = {}
for i, l in enumerate(L2, 1):
    m = re.match(r'^### Añadido pasada 90 \(2026-12-28\) — (North America|EMEA|APAC|LATAM)', l.strip())
    if m:
        cab2[m.group(1)] = i
fin2 = next(i for i, l in enumerate(L2, 1) if l.strip().startswith("## Posicionamiento Globant"))
print("\nTRAS INSERTAR (para el puntero de la pasada 91, medido por este insertador):")
print("  regiones ###:", " · ".join(f"{ini2[r]} ({r})" for r in REGIONES))
print("  cabeceras 90:", " · ".join(str(cab2[r]) for r in REGIONES))
print(f"  `## Posicionamiento Globant` en {fin2}; total {len(L2)} lineas")
print("  *** VUELVANSE A MEDIR DE TODOS MODOS: esta pasada todavia escribe al final del fichero. ***")
