#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inserta AL FINAL (EOF) en los seis ficheros que appendean en travel. CERO RED.
Convencion MEDIDA en esta KB: `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`,
`compose/patterns.md`, `intel/trends.md` e `intel/market.md` APPENDEAN AL FINAL.
Los dos `trending.md` PREPENDEN (ver `pasada111_insercion_trending.py`).
"""
import io, os, sys

BLOQUES = {}

# ========================= repos/foundations.md =========================================
BLOQUES["repos/foundations.md"] = r"""
## Plano de DOCUMENTO DE VIAJE — la zona de lectura mecánica (`MRZ`), pasada 111 (2026-12-29)

> 🥇🥇🥇 **El estrato más denso que esta KB ha encontrado en una sola aguja, y llevaba 110 pasadas sin
> inventariar.** La aguja `MRZ` (*Machine Readable Zone*, la zona de lectura mecánica del documento de viaje
> de la ICAO 9303) devolvió **30 fichas, de las cuales 27 son dominio de viaje y 22 eran NUEVAS para esta KB**.
> **Precisión del término `mrz` sobre las 420 fichas de las 14 agujas: 96,3 %** — el término más preciso de
> los 14 medidos (`pasada111_capa_termino.json`).
> **Toda fila de abajo:** existencia y estrellas por `gh api search/repositories`, y **licencia LEÍDA DEL
> FICHERO** con un barrido de **22 nombres × 2 ramas = 44 rutas por repo** (`110-D9`).
> 📌 **El campo `license` de la API coincidió con el fichero en las 32 filas en que la API daba un valor**
> — se dice igual que se dicen los desacuerdos (`Patrón 166`).

### Lectores y parsers de MRZ con concesión permisiva — base utilizable

| Repo | Licencia (LEÍDA) | Ruta de la concesión | Stars | Último push | Para qué sirve |
|---|---|---|---|---|---|
| [`Mattijah/QKMRZScanner`](https://github.com/Mattijah/QKMRZScanner) | MIT | `master/LICENSE` | 152 | 2026-10-14 | escáner de MRZ en iOS sobre cámara |
| [`Mattijah/QKMRZParser`](https://github.com/Mattijah/QKMRZParser) | MIT | `master/LICENSE` | 26 | 2023-10-07 | el parser que acompaña al escáner anterior |
| [`image-js/mrz-detection`](https://github.com/image-js/mrz-detection) | MIT | `master/LICENSE` | 82 | 2022-06-01 | **detecta** la MRZ en la imagen antes de leerla |
| [`life-in-the-air/MRZScanner`](https://github.com/life-in-the-air/MRZScanner) | MIT | `main/LICENSE` | 66 | 2022-10-19 | escaneo de documento vía MRZ |
| [`life-in-the-air/MRZParser`](https://github.com/life-in-the-air/MRZParser) | MIT | `master/LICENSE` | 44 | 2022-08-19 | parser de los tres formatos TD1 / TD2 / TD3 |
| [`olexale/flutter_mrz_scanner`](https://github.com/olexale/flutter_mrz_scanner) | MIT | `master/LICENSE` | 62 | 2026-10-10 | el camino Flutter, mantenido |
| [`yushulx/cmake-cpp-barcode-qrcode-mrz`](https://github.com/yushulx/cmake-cpp-barcode-qrcode-mrz) | MIT | `main/LICENSE` | 49 | 2026-12-01 | 1D/2D **y** MRZ en el mismo lector C++ |
| [`mat2718/vision-camera-mrz-scanner`](https://github.com/mat2718/vision-camera-mrz-scanner) | MIT | `main/LICENSE` | 26 | 2023-03-19 | React Native sobre MLKit |
| [`newtondev/mrz-parser`](https://github.com/newtondev/mrz-parser) | MIT | `master/LICENSE` | 44 | 2017-04-28 | ⚠️ **sin push desde 2017**: se publica con la fecha a la vista |
| [`rakibdevs/mrz-parser`](https://github.com/rakibdevs/mrz-parser) | MIT | `main/LICENSE.md` | 40 | 2026-07-06 | el camino PHP |
| [`foxanna/mrz_parser`](https://github.com/foxanna/mrz_parser) | MIT | `master/LICENSE` | 17 | 2026-02-16 | Dart puro, sin dependencia de cámara |
| [`snifter/MRZCode.NET`](https://github.com/snifter/MRZCode.NET) | MIT | `master/LICENSE` | 14 | 2026-05-28 | el camino .NET |
| [`4Lexsss/mrz-parser-js`](https://github.com/4Lexsss/mrz-parser-js) | MIT | `main/LICENSE` | 0 | 2026-12-22 | ⚠️ **0 estrellas y empujado este mes**: nuevo, no probado |
| [`aitooling9/mrz-ocr-cleanup-tool`](https://github.com/aitooling9/mrz-ocr-cleanup-tool) | MIT | `main/LICENSE` | 0 | 2026-12-22 | corrige el error de OCR **después** de leer (`O`↔`0`) |
| [`mercuriete/android-mrz-reader`](https://github.com/mercuriete/android-mrz-reader) | Apache-2.0 | `master/LICENSE` | 49 | 2026-12-28 | Android, **empujado ayer** |
| [`Shreeshrii/tessdata_ocrb`](https://github.com/Shreeshrii/tessdata_ocrb) | Apache-2.0 | `master/LICENSE` | 89 | 2026-11-14 | **los datos entrenados OCR-B de Tesseract específicos de MRZ** — la pieza que falta en casi toda receta |

### MRZ con concesión que NO es base para un estudio — se publican con el motivo

| Repo | Licencia (LEÍDA) | Stars | Por qué NO es base |
|---|---|---|---|
| [`alsenet-labs/mrz-scanner`](https://github.com/alsenet-labs/mrz-scanner) | **AGPL-3.0** | 121 | copyleft de red: contamina un SaaS entero |
| [`uwolfer/mrz-scanner`](https://github.com/uwolfer/mrz-scanner) | **GPL-3.0** | 45 | 🔴 mi primer lector la filó **AGPL-3.0**; la API decía GPL-3.0 y **la API tenía razón** ⇒ `111-D2` |
| [`DoubangoTelecom/ultimateMRZ-SDK`](https://github.com/DoubangoTelecom/ultimateMRZ-SDK) | **AVISO DE COPYRIGHT, no concede** | 205 | 177 bytes que sólo dicen *«Copyright (C) 2011-2019 Doubango Telecom»*: **un aviso de copyright no es una concesión** |

### MRZ sin concesión en 44 rutas — hueco declarado, no fila usable

`jllarraz/AndroidPassportReader` (136★) · `ZsBT/mrz-java` (73★) · `deft/mrz-parser` (25★, sin push desde 2013).
🔴 **Tres repositorios reales y de dominio que NO entran en ninguna tabla usable porque no conceden nada en
22 nombres × 2 ramas.** ⇒ misma regla que `Patrón 173`: **se publican como hueco, no como fila.**

## Plano de TRÁMITE DE VISADO — el agente que vigila una cita, pasada 111 (2026-12-29)

> La aguja `visa` es el caso que dos pasadas venían nombrando sin medir: **es documento de viaje Y red de
> pago Y lista de patrocinio laboral**. Medida: **21 fichas admitidas por el término, 12 positivos de viaje,
> precisión 57,1 %** — el segundo término más preciso de los 14. **Frontera declarada:** se cuenta como
> dominio el **trámite de viaje** (cita, requisito, monitorización); **no** se cuenta la lista de empresas
> que patrocinan visado laboral, que es búsqueda de empleo.

| Repo | Licencia (LEÍDA) | Stars | Último push | Qué hace |
|---|---|---|---|---|
| [`byigitt/visa-checker`](https://github.com/byigitt/visa-checker) | MIT | 408 | 2026-06-06 | vigila citas Schengen y avisa por Telegram |
| [`bilaltosungit/schengen-visa-appointment-bot`](https://github.com/bilaltosungit/schengen-visa-appointment-bot) | MIT | 218 | 2026-03-13 | bot de cita Schengen |
| [`theoomoregbee/US-visa-appointment-notifier`](https://github.com/theoomoregbee/US-visa-appointment-notifier) | MIT | 119 | 2024-01-12 | notifica hueco de cita de EE.UU. |
| [`fxlrnrpt/uk-global-talent-visa-guide`](https://github.com/fxlrnrpt/uk-global-talent-visa-guide) | MIT | 150 | 2025-04-27 | guía del visado Global Talent del Reino Unido |
| [`daydos/us-visa-appointment`](https://github.com/daydos/us-visa-appointment) | **GPL-2.0** | 87 | 2024-01-04 | 🔴 mi primer lector la filó **LGPL** porque el apéndice de la GPL-2.0 *menciona* la LGPL; la API decía GPL-2.0 y **tenía razón** ⇒ `111-D2` |
| [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | 🔴 **PolyForm Noncommercial 1.0.0** | 295 | 2026-12-29 | **NO COMERCIAL**: inservible como base de un encargo de cliente. La API decía `NOASSERTION` |

🔴 **Sin concesión en 44 rutas, declarados y fuera de tabla usable:** `AwesomeVisa/awesome-immigration`
(1.508★, el más estrellado de la aguja), `Trinkle23897/tuixue.online-visa` (954★),
`uxDaniel/visa_rescheduler` (309★), `vxwong/spain-visa-monitor` (140★).
🔑 **El repositorio con más estrellas del estrato de visado no concede nada**, y eso es exactamente lo que
un estudio necesita saber antes de abrir el editor.
"""

# ========================= agents/top.md =================================================
BLOQUES["agents/top.md"] = r"""
## Pasada 111 (2026-12-29) — una CORRECCIÓN de fila y el agente de trámite

### 🔴 Corrección de una fila publicada: `AutoGPT` NO es MIT a secas

La fila de `Significant-Gravitas/AutoGPT` de esta KB decía **«MIT (insignia)»** — honesta en declarar que la
licencia venía de la insignia y no del fichero. **Leída la concesión** (`master/LICENSE`, 8.542 bytes), el
fichero dice literalmente:

> *«All portions of this repository are under one of two licenses. Everything inside the `autogpt_platform`
> folder is under the **Polyform Shield License**. Everything outside the `autogpt_platform` folder is under
> the MIT License.»*

| Repo | Licencia publicada antes | Licencia LEÍDA DEL FICHERO | Consecuencia |
|---|---|---|---|
| [`Significant-Gravitas/AutoGPT`](https://github.com/Significant-Gravitas/AutoGPT) | `MIT (insignia)` | **DOBLE, por DIRECTORIO: MIT fuera de `autogpt_platform`, Polyform Shield dentro** | la plataforma —lo que un estudio querría reutilizar— **no es MIT** |

🔑 **La frontera de la licencia vive DENTRO del repositorio, en una ruta.** El campo `license` de la API dice
`NOASSERTION` y **acertó**; la insignia decía MIT y **mintió por omisión**; y mi propio lector por cuerpo
devolvió `MIT` a secas, que es **el peor de los tres** porque llega con aspecto de medida. ⇒ `Patrón 175`.
📌 Es la familia del `open-mercato` de `retail` (núcleo MIT + cuatro paquetes `Enterprise Module License`) y
del `MIT License (code only)` de `nexscope-ai`. **Tercera industria en que aparece; primera vez que esta KB
lo corrige sobre una fila ya publicada.**

### Agentes de trámite de visado — la capa agentic del documento

> Estos sí son **agentes** y no librerías: sondean un calendario oficial en bucle y **actúan** (reservan,
> avisan). Es el patrón más cercano a un agente autónomo de viaje con consecuencia real que esta KB ha
> inventariado, y la frontera de lo admisible la pone **la licencia**, no la capacidad.

| Agente | Repo | Licencia (LEÍDA) | Stars | Patrón agentic |
|---|---|---|---|---|
| visa-checker | [`byigitt/visa-checker`](https://github.com/byigitt/visa-checker) | MIT | 408 | *poll → filtra → notifica* sobre calendario Schengen |
| schengen-appointment-bot | [`bilaltosungit/schengen-visa-appointment-bot`](https://github.com/bilaltosungit/schengen-visa-appointment-bot) | MIT | 218 | *poll → reserva* (actúa, no sólo avisa) |
| US-visa-appointment-notifier | [`theoomoregbee/US-visa-appointment-notifier`](https://github.com/theoomoregbee/US-visa-appointment-notifier) | MIT | 119 | *poll → notifica* |
| us-visa-bot | [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | 🔴 **PolyForm Noncommercial** | 295 | *poll → reserva*, **y NO se puede usar en un encargo de pago** |

🔴 **El más capaz de los cuatro es el único NO COMERCIAL.** Se publica la fila entera con el motivo, porque
descubrirlo en la semana 3 de un encargo cuesta mucho más que leerlo aquí.

### Lo que NO se publica como fila, y por qué

De las **420 fichas** de las 14 agujas de esta pasada, **40 son dominio de viaje y 32 eran nuevas**. Las otras
**380 no entran en ninguna tabla**, aunque `capa_de()` admitiera 243 de ellas. **Rellenar `agents/top.md` con
`erlang/otp`, `uber/h3` o `MiniMax-AI/MiniMax-H3` porque el filtro de esta KB los admite sería padding con un
filtro roto por aval.** ⇒ `Patrón 176`.
"""

# ========================= verticals/solutions.md ========================================
BLOQUES["verticals/solutions.md"] = r"""
## Pasada 111 (2026-12-29) — las cinco siglas del vertical, sondeadas y con CERO plataforma nueva

> Esta sección existe para registrar un **hueco informado**, que es información; el silencio habría parecido
> cobertura.

Las cinco siglas que nombran exactamente esta capa — **`PMS`** (Property Management System), **`OTA`** (Online
Travel Agency), **`GDS`** (Global Distribution System), **`CRS`** (Central Reservation System) y **`RMS`**
(Revenue Management System) — se sondearon desnudas, 30 fichas cada una, **150 fichas en total**.

| Sigla | Lo que significa en viaje | Fichas | Plataformas de viaje halladas | Lo que la sigla devuelve EN REALIDAD |
|---|---|---|---|---|
| `pms` | Property Management System | 30 | **2, y las dos YA estaban en esta tabla** ([`OCA/pms`](https://github.com/OCA/pms), [`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms)) | **Plex Media Server** y sensores de partículas PMS5003 |
| `ota` | Online Travel Agency | 30 | **0** | **Over-The-Air**: actualización de firmware de Android y ESP8266 |
| `gds` | Global Distribution System | 30 | **0** | **GDSII** (trazado de chips) y **GDScript** (Godot) |
| `crs` | Central Reservation System | 30 | **0** | **OWASP Core Rule Set** y protocolo de radiocontrol CRSF |
| `rms` | Revenue Management System | 30 | **0** | **Root Mean Square** y cartas de apoyo a Richard M. Stallman |

🔑 **Cero plataformas verticales nuevas en 150 fichas, y el motivo no es que no existan: es que sus siglas
pertenecen a otra industria en GitHub.** Un estudio que busque un PMS libre por la sigla encontrará un
servidor de vídeo. **Las dos plataformas reales de esta capa se encontraron por NOMBRE (`Odoo`, `Kamra`), no
por sigla**, y eso es una instrucción de búsqueda, no una anécdota.

🔴 **Y la consecuencia sobre el filtro de esta KB, medida:** las cinco siglas **son términos del vocabulario
de `capa_de()`** (capa `pms_ota_gds`). Entre las cinco admiten **78 fichas de las 150 y sólo 2 son de viaje**
— **precisión conjunta 2,6 %**. ⇒ se proponen para poda en `compose/patterns.md` (`Patrón 177`).
"""
# ========================================================================================
ok = True
for ruta, bloque in BLOQUES.items():
    antes = open(ruta, encoding="utf-8").read()
    if not antes.endswith("\n"):
        antes += "\n"
    nuevo = antes + bloque.lstrip("\n")
    open(ruta, "w", encoding="utf-8").write(nuevo)
    print(f"  append EOF  {ruta:<26} {len(antes.splitlines()):>6} -> {len(nuevo.splitlines()):>6} lineas "
          f"(+{len(nuevo.splitlines())-len(antes.splitlines())})")
print("  (los otros tres ficheros de EOF van en scripts propios: patterns, trends, market)")
