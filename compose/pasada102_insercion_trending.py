#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion en los dos `trending.md` -- pasada 102 (travel). APPEND-ONLY POR ARRIBA.

La seccion nueva va DESPUES del frontmatter y del blockquote de cabecera, y ANTES de
la primera seccion fechada existente. La frontera se MIDE en el fichero vivo
(obligacion 85): se busca la primera linea que empieza por `## `.
🔴 obligacion 113: guarda de idempotencia anclada a CABECERA PROPIA.
🔴 Los dos ficheros tienen AMBITO DISTINTO desde la 101 y se respeta:
   `agents/trending.md` = agentes y skills · `repos/trending.md` = infraestructura.
"""
import re, sys

CAB = "## 2026-12-29 — pasada 102:"

BLOQUES = {
"agents/trending.md": """## 2026-12-29 — pasada 102: **el cero de LATAM se ROMPE con dos agentes atribuidos por su artefacto — y las 8 consultas obligadas devuelven CERO por segunda pasada en las dos mitades**

**Plano:** la nominación 2 de la 101 — *repetir el barrido de API en castellano y portugués*. **Se corrió, y
falsa el cero que 19 pasadas habían declarado como hueco.** Ver `intel/market.md` §LATAM para el desglose
regional completo y `repos/trending.md` §Pasada 102 para el plano de infraestructura.

### 🥇🥇🥇 Los dos agentes de LATAM que 19 pasadas no vieron

| repo | ★ | qué es | región, **por su artefacto** | concesión, **leída** |
|---|---|---|---|---|
| [`Sagitaurus3/JOYWASI-PER-TRAVEL`](https://github.com/Sagitaurus3/JOYWASI-PER-TRAVEL) | 1 | agencia de viajes con asesoría de destinos | **Perú** | ⛔ **SIN CONCESIÓN LEGIBLE EN 32 SONDAS** |
| [`danpiz/MilhasAlerta`](https://github.com/danpiz/MilhasAlerta) | 1 | monitor de pasajes aéreos y millas, alerta en Telegram | **Brasil** | ⛔ **SIN CONCESIÓN LEGIBLE EN 32 SONDAS** |

🔴 **No se escriben en `agents/top.md`, y la razón es la de siempre: 1★ no es una fila de tabla principal.** La
auditoría de la 101 midió que **8 de 10 filas «trending» históricas tenían 0–3★ y 5 de 10 estaban muertas**.
**Aquí se publican como lo que son: la prueba de que el canal alcanza la región, no como producto recomendable.**
🔑 **Y el sobre de esta pasada NO selló piso de estrellas: con un piso de 5★, `102-P1b` pasaría de ACIERTO a
REFUTADA. Se puntúa contra lo sellado y el piso se declara aparte.**

### 🆕 Serie de ruido `#42` — **octava medición de la ley del acrónimo, y la primera EN CASTELLANO**

**Serie de ruido `#42`** (rótulo `Serie de ruido`, línea viva **#10 … #41 (p101)**, uno por pasada). **El id se
deriva en código:** `rotation.json` dice `travel: 23`, el máximo **leído en los ficheros** es **#41**, se publica
desde **max(23, 41) + 1 = #42**. 🔴 **Decimocuarta pasada de flota en que el campo miente, y siempre POR DEBAJO.**

| aguja | forma | `total_count` | FUERTES | lectura |
|---|---|---|---|---|
| `valor_declarado` | nombre propio largo y compuesto | **17** | **0 de 17** | la ley se sostiene: el nombre compuesto no colisiona |
| `reservas` | palabra común corta, **castellana** | **37.184** | **26 de 30** | 🔴 **y las 26 son FALSOS POSITIVOS** |

🥇 **Las 26 «FUERTES» son reserva de AULAS, LABORATORIOS y SALAS DE REUNIÓN** (`ReservasAulas-v0…v4`,
`reservaEquipamentosLab`, `villalon/reservasalas`, un plugin de Moodle). 🔑 **En castellano `reserva` es la
palabra genérica de reservar CUALQUIER recurso; en inglés `booking` arrastra el sentido de viaje. La ley del
acrónimo no era del inglés: es de la palabra corta, y en castellano es PEOR.**
📌 **Por eso la sonda se corre ANTES de las ocho consultas** (obligación 114): **sin esta medición, los 26 del
barrido se habrían leído como inventario regional recién descubierto.**

### 🔴 Las ocho consultas obligadas: CERO en las dos mitades, segunda pasada consecutiva

| mitad | consultas | repos nuevos | racha |
|---|---|---|---|
| **REGIONAL** | 4 (North America · EMEA · APAC · LATAM) | **0** | **19.ª consecutiva** |
| **GLOBAL** | 4 (agentes · trending · plataformas · tendencias) | **0** | **2.ª consecutiva** |

**Los 8 candidatos que las consultas globales devolvieron** —`yealexchen/flyai`, `virajmishra1/wander-agent`,
`Trunks820/Yuntu`, `michaelpersonal/trip-optimizer`, `pydevcasts/travelai`,
`JourniOne-ai/JourniOne-Planning-Skills`, `mater1996/travel-planning`, `Danceiny/gotry`— **ya están los 8 en
este corpus**, comprobado con `grep -F` sobre los 8 ficheros **antes** de escribir una fila.
🔑 **El contraste es el hallazgo, y ya no admite la lectura cómoda:** las ocho consultas de lenguaje natural dan
**0** y un barrido de API de una línea da **56 de la industria**. **No es que no haya inventario: es que las
ocho consultas obligadas devuelven los mismos *roundups* cada pasada porque no tienen eje temporal.**

---
""",
"repos/trending.md": """## 2026-12-29 — pasada 102: **el arreglo que la nominación proponía NO era el arreglo, y la cifra de riesgo era 93 % una clase que no puede tener el defecto**

**Plano:** la nominación 1 de la 101 — *arreglar `valor_declarado()` y re-medir todo lo que depende de él*.
**Cero red, resuelta antes de sellar.** Ver `agents/trending.md` §Pasada 102 para el plano de agentes.

### 🥇🥇🥇 Tres lectores, 15 fixturas, y las dos propuestas heredadas fallan

| lector | arreglo | fixturas rojas (10 positivas + 5 negativas) | efecto |
|---|---|---|---|
| heredado (99) | — | **5 de 15** | el defecto |
| **variante A** | lookbehind `(?<![\\w.\\-])`, **el que la nominación pedía** | **2 de 15** | no salva `CC BY 4.0` ni `PolyForm Noncommercial 1.0.0` |
| **variante B** | separador `[,;]` obligatorio, **el otro que pedía** | **2 de 15** | 🔴 fragmenta **141** celdas; valores distintos **510 → 554** |
| **variante C** ✅ | **la COMA sale de la clase del número** | **0 de 15** | **0 celdas conservan métrica** |

🔑 **El mecanismo que ninguna de las dos propuestas veía:** en `CC BY 4.0` la versión va separada del nombre por
un **ESPACIO**, no por un guion, así que ningún lookbehind sobre `[\\w.\\-]` la protege. **Lo que la protege es
una propiedad del corpus: una cifra de bytes aquí usa `.` o espacio como separador de millares, NUNCA una coma.**
📌 **Las tres variantes quedan en `compose/pasada102_lector_arreglado.py` para que el descarte sea auditable.**

### 🥇🥇 Y el hallazgo que vale más que el arreglo: **obligación 122**

| magnitud | heredado | arreglado |
|---|---|---|
| celdas bajo columna de licencia (625 tablas) | **3.637** | — |
| valores declarados distintos | **510** | **504** (−6 se fusionan) |
| «familia desnuda», TODAS las familias | **1.348** | **1.264** |
| «familia desnuda», **sólo las 8 VERSIONABLES** | **93** | **10** → **5 tras escribir** |

🔴 **De las 1.264 restantes, 1.215 (96,1 %) son `MIT` — que no tiene versión que declarar.** Con `ISC`,
`Unlicense` y `WTFPL`, **1.252 de 1.264 (92,9 %) son familias que NO PUEDEN tener el defecto medido.**
⇒ **(obligación 122) UNA MÉTRICA DOMINADA POR UNA CLASE QUE NO PUEDE TOMAR EL VALOR MEDIDO NO MIDE NADA.**
🔑 **Es `retail` `89-P1` más afilado: allí una clase RESIDUAL absorbía la concentración; aquí la clase dominante
es DEFINICIONALMENTE incapaz de la propiedad, y por eso la cifra parece un hallazgo en vez de un cajón.**

### 🥇🥇🥇 La concesión partida en el TIEMPO deja de ser una frase y pasa a ser un TAG

| repo | tags | último **MIT** | primer **PolyForm** |
|---|---|---|---|
| [`sepehr071/snapptrip-mcp`](https://github.com/sepehr071/snapptrip-mcp) | 4 | **`v0.1.0`** | **`v0.1.1`** |
| [`sepehr071/iran-insurance-mcp`](https://github.com/sepehr071/iran-insurance-mcp) | 6 | **`v0.2.0`** | **`v0.2.1`** |

MIT **idéntico** en los dos: `1.071 B`, `beb1c534b373`. PolyForm en `HEAD`: `4.956 B`, `97432b428378`
— **reproduce exacto la huella de la 101** (obligación 117: ruta y rama publicadas).
🔴 **La frontera es DISTINTA en los dos repositorios del mismo autor y con una diferencia de CUATRO releases.**
⇒ **quien aplique `Patrón 140` fijando «la v0.1.1 de los dos» se lleva PolyForm Noncommercial creyéndolo MIT.**
**La frontera se BISECA POR REPOSITORIO.**

### 🆕 El QUINTO canal de declaración de este corpus: **el GEMSPEC**

[`nightingaleproject/ruby-ije`](https://github.com/nightingaleproject/ruby-ije) **no tiene fichero de licencia en
32 sondas** (16 grafías × 2 ramas) **y sí declara concesión**: `master/ije.gemspec` dice
`s.license = 'Apache 2.0'` — **cadena NO-SPDX** (SPDX sería `Apache-2.0`).
🔑 **Canales de declaración medidos ya por esta KB: fichero de licencia · `DESCRIPTION` de R · `pyproject` ·
badge de README · y ahora el GEMSPEC.** 🔴 **«Ausencia de fichero» nunca fue «ausencia de concesión», y esta es
la quinta vez que esta KB lo compra en una forma nueva.**

### 🔴 Y una que NO se puede escribir: `EUPL` desnuda EN LA FUENTE, y la publica Eurostat

[`eurostat/restatapi`](https://github.com/eurostat/restatapi) declara en `master/DESCRIPTION`
(`1.120 B`, `16bc1b8c0d02`) exactamente **`License: EUPL`**, sin versión. **La celda de esta KB era FIEL.**
🔑 **El que no declara versión es el upstream, y es el propio organismo europeo que publica la EUPL.**
⇒ **«desnuda» tiene dos causas opuestas —el lector o la fuente— y hasta hoy esta KB las tenía en el mismo
cajón.** Lo mismo con [`eblondel/rsdmx`](https://github.com/eblondel/rsdmx): declara **`GPL (>= 2)`**, un
**RANGO**, y el lector lo vaciaba porque `RE_PAREN` borra el paréntesis donde vive la versión.

---
"""
}

for fichero, bloque in BLOQUES.items():
    src = open(fichero, encoding="utf-8").read()
    lineas = src.split("\n")
    ya = [i+1 for i, l in enumerate(lineas) if l.strip().startswith(CAB)]
    if ya:
        print(f"  🔴 YA INSERTADO en {fichero} (lineas {ya}). No se escribe nada."); continue
    corte = next((i for i, l in enumerate(lineas) if l.startswith("## ")), None)
    assert corte is not None, f"no hay `## ` en {fichero}"
    print(f"  {fichero}: primera seccion fechada en linea {corte+1} "
          f"(`{lineas[corte][:60]}`) -- se antepone ANTES de ella")
    nuevas = bloque.rstrip("\n").split("\n") + [""]
    lineas[corte:corte] = nuevas
    open(fichero, "w", encoding="utf-8").write("\n".join(lineas))
    print(f"    antepuestas {len(nuevas)} lineas · fichero ahora {len(lineas)} lineas "
          f"(antes {len(src.split(chr(10)))})")
    # verificacion: la historia de abajo intacta
    post = open(fichero, encoding="utf-8").read()
    assert src.split("\n")[corte] in post, "🔴 la historia de abajo cambio"
    print(f"    ✅ la seccion que estaba arriba sigue presente: historia intacta")
