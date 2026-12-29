#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inserta AL FINAL (EOF) en los ficheros que APPENDEAN en travel. CERO RED.
Convencion MEDIDA: `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`,
`compose/patterns.md`, `intel/trends.md` e `intel/market.md` APPENDEAN AL FINAL.
Los dos `trending.md` PREPENDEN (ver `pasada112_insercion_trending.py`)."""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BLOQUES = {}

BLOQUES["repos/foundations.md"] = r"""
## Plano del DOCUMENTO QUE VIAJA — tarjeta de embarque, chip de pasaporte y contenedor de pase, pasada 112 (2026-12-29)

> 🥇🥇🥇 **La 111 inventarió lo que está IMPRESO en el documento (la banda `MRZ`). Esta pasada inventaría las
> otras tres capas del mismo objeto: lo que está CODIFICADO en el código de barras de la tarjeta de embarque
> (`BCBP`, Resolución 792 de IATA), lo que está en el CHIP (`eMRTD`, ICAO 9303) y el CONTENEDOR en que el
> viajero lo lleva encima (`.pkpass`).**
> **26 filas nuevas**, y las tres capas se comportan de forma distinta: `bcbp` y `emrtd` estaban **a medio
> inventariar** por la pasada del MRZ; **`pkpass` estaba entero sin ver: 27 de 27 positivos nuevos.**
> **Toda concesión LEÍDA DEL FICHERO**, barrido de **22 nombres × 2 ramas = 44 rutas por repo**; existencia,
> estrellas y `pushed_at` por `gh api search/repositories` (`pasada112_concesiones.json`).

### `BCBP` — el código de barras de la tarjeta de embarque (IATA Resolución 792)

**Aguja `bcbp`: `total_count` 96 en todo GitHub, 30 fichas leídas, 21 de dominio (70,0 %), 15 nuevas.**
Es el estrato más PEQUEÑO del vertical que esta KB ha medido —96 repositorios en el mundo— y el más
homogéneo: casi todo es un parser de la misma cadena de 60 caracteres.

| Repo | Licencia (leída del fichero) | Stars | Último push | Qué hace | ¿Base para AI? |
|------|------------------------------|-------|-------------|----------|----------------|
| [`georgesmith46/bcbp`](https://github.com/georgesmith46/bcbp) | **MIT** (`master/LICENSE`) | 65 | 2026-09-01 | Codifica **y** decodifica BCBP en JS/TS. El más estrellado del estrato y el único que hace las dos direcciones. | Sí — la pieza de referencia |
| [`cluny85/bcbp-parser`](https://github.com/cluny85/bcbp-parser) | **Apache-2.0** (`master/LICENSE`) | 9 | 2024-03-13 | Parser de BCBP en Node. ⚠️ sin push desde 2024. | Sí, con la reserva de actividad |
| [`martinmroz/iata_bcbp`](https://github.com/martinmroz/iata_bcbp) | **MIT** (`master/LICENSE`) | 6 | 2019-10-28 | Parser en **Rust**. ⚠️ sin push desde 2019, pero la norma apenas cambia. | Sí — empotrable |
| [`nielstron/BCBPParser`](https://github.com/nielstron/BCBPParser) | **MIT** (`main/LICENSE`) | 1 | 2026-09-28 | Parser en **Java**, el único del estrato. | Sí |
| [`amandeep-oss/BoardingPassScanner`](https://github.com/amandeep-oss/BoardingPassScanner) | **Apache-2.0** (`master/LICENSE`) | 3 | **2026-12-28** | App Android que **escanea** la tarjeta y muestra lo codificado. Push de ayer. | Sí — es el extremo de captura |
| [`ahmethasmerdogan/bcbp`](https://github.com/ahmethasmerdogan/bcbp) | **MIT** (`main/LICENSE`) | 1 | 2026-07-12 | CLI de Node **sin dependencias** que decodifica el barcode. | Sí — útil en pipeline |
| [`cornjosh/one-boarding`](https://github.com/cornjosh/one-boarding) | **MIT** (`main/LICENSE`) | 2 | 2025-09-17 | **Generador** de tarjetas con QR BCBP reales, multilingüe. | Sí — para banco de pruebas |
| [`greyllmmoder/python-aztec`](https://github.com/greyllmmoder/python-aztec) | **MIT** (`main/LICENSE`) | 1 | 2026-04-09 | Generador de **código Aztec** puro-Python, declara conformidad BCBP de IATA. | Sí — el Aztec es el símbolo de la tarjeta |
| [`BB-Computerteknikk-AS/BCBPSharp`](https://github.com/BB-Computerteknikk-AS/BCBPSharp) | **MPL-2.0** (`main/LICENSE`) | 2 | 2023-04-28 | Parser en C#. ⚠️ **MPL-2.0**: copyleft por FICHERO, no contamina el binario entero. | Con cuidado — ver abajo |

🔴 **Fuera de tabla usable, con el motivo escrito:**
[`ThatDesert/bcbp`](https://github.com/ThatDesert/bcbp) (8★) **GPL-3.0** —y su fichero se llama
**`LICENCE`**, la ortografía británica: un barrido de cuatro nombres lo habría publicado como *sin
concesión* (`111-D9`, segunda pasada que lo cobra)— ·
[`mlfunston/node-red-contrib-iata-bcbp`](https://github.com/mlfunston/node-red-contrib-iata-bcbp) (7★)
**GPL-3.0** · [`jqssun/iata-api`](https://github.com/jqssun/iata-api) (2★) **AGPL-3.0**, que contaminaría un
SaaS entero.
📌 **El estrato permisivo y el copyleft hacen LO MISMO aquí** —parsear 60 caracteres— así que la elección de
licencia no cuesta capacidad: cuesta sólo saber cuál se eligió.

### `eMRTD` — el chip del pasaporte (ICAO 9303: BAC, PACE, Chip Authentication)

**Aguja `emrtd`: `total_count` 92, 30 fichas, 26 de dominio (86,7 %), 14 nuevas.** Es la capa de **lectura
del chip por NFC**, un escalón por encima del MRZ: el MRZ es la llave (la clave de acceso BAC/PACE se deriva
de él) y el chip es la caja fuerte.

| Repo | Licencia (leída del fichero) | Stars | Último push | Qué hace | ¿Base para AI? |
|------|------------------------------|-------|-------------|----------|----------------|
| [`li0ard/tsemrtd`](https://github.com/li0ard/tsemrtd) | **MIT** (`main/LICENSE`) | 7 | 2026-09-28 | Librería eMRTD para navegador, Node y Bun. | Sí — la más portable |
| [`chamnan/emrtd-dotnet`](https://github.com/chamnan/emrtd-dotnet) | **MIT** (`main/LICENSE`) | 2 | 2026-10-19 | .NET: OCR del MRZ + **PACE/BAC sobre PC/SC** + autenticación pasiva. | Sí — pila completa en .NET |
| [`juncaffe/android-emrtd-reader`](https://github.com/juncaffe/android-emrtd-reader) | **Apache-2.0** (`main/LICENSE`) | 2 | 2026-06-29 | Lector eMRTD por NFC en Android con BAC, PACE y Chip Authentication. | Sí |
| [`OVD-Kinegram-AG/emrtd-connector-sdk-android`](https://github.com/OVD-Kinegram-AG/emrtd-connector-sdk-android) | **MIT** (`main/LICENSE`) | 2 | 2026-12-03 | SDK Android de un **fabricante de documentos de seguridad** (OVD Kinegram). | Sí — y es proveedor del sector |
| [`slimani-dev/eid-nfc-bridge`](https://github.com/slimani-dev/eid-nfc-bridge) | **MIT** (`main/LICENSE`) | 2 | 2026-09-08 | Puente HTTP local para leer el chip con un lector NFC USB. | Sí — desacopla el kiosco del backend |
| [`filipsedivy/emrtd-flipperzero`](https://github.com/filipsedivy/emrtd-flipperzero) | **MIT** (`master/LICENSE`) | 6 | 2026-09-24 | Lector de documento electrónico para **Flipper Zero**. | Como banco de pruebas de campo |

📌 **Corroborados en esta pasada (ya estaban en la KB; se re-leyó la concesión del fichero y coincide):**
[`zkpassport/circuits`](https://github.com/zkpassport/circuits) **Apache-2.0** 97★ ·
[`aveao/passauf`](https://github.com/aveao/passauf) **MIT** 21★ ·
[`masadchattha/IDVKit`](https://github.com/masadchattha/IDVKit) **MIT** ·
[`gmrtd/gmrtd-ios`](https://github.com/gmrtd/gmrtd-ios) **MIT** ·
[`li0ard/vds`](https://github.com/li0ard/vds) **MIT** (sellos digitales visibles de la ICAO) ·
[`Eginn-33/csca-masterlist-tools`](https://github.com/Eginn-33/csca-masterlist-tools) **MIT** (la lista
maestra CSCA, que es lo que permite VERIFICAR la firma del chip) ·
[`ismoilovdevml/chipid`](https://github.com/ismoilovdevml/chipid) **MIT** ·
[`mgdx/Sceau`](https://github.com/mgdx/Sceau) **GPL-3.0** 16★.

🔴 **La concesión DOBLE que ningún canal ve entera** ⇒ `Patrón 182`:
[`wearekesk/identity-crates`](https://github.com/wearekesk/identity-crates) (3★, crates puros de Rust para
leer y verificar eMRTD) publica **`LICENSE-MIT` Y `LICENSE-APACHE`, las dos con HTTP 200**. Mi lector, que
para en el primer nombre que encuentra, publicó **MIT**; el campo `license` de la API dice **Apache-2.0**.
**Ninguno de los dos miente y ninguno de los dos acierta: el repositorio es MIT *O* Apache-2.0 a elección del
licenciatario, que es MÁS permisivo que lo que cualquiera de los dos canales informó.** 1 de 40 leídos.

🔴 **Sin concesión en 44 rutas, y es el emisor de la norma otra vez** (`Patrón 173`, enésima pasada):
[`ICAO-TRIP-ISO-WG3/39794-5-AP`](https://github.com/ICAO-TRIP-ISO-WG3/39794-5-AP) (12★) — el **perfil de
aplicación de la ISO/IEC 39794-5 para eMRTD**, publicado por el grupo de trabajo de la propia OACI, **no
concede nada**. Es exactamente la forma que esta KB lleva midiendo desde el plano de norma terrestre: **el
organismo publica el documento y no licencia el documento.**

### `.pkpass` — el CONTENEDOR, y el estrato que llevaba 112 pasadas invisible

**Aguja `pkpass`: `total_count` 256, 30 fichas, 27 de dominio (90,0 %) y 🥇🥇🥇 LAS 27 NUEVAS.**
Precisión **90,0 %**, la segunda más alta jamás medida en esta KB tras `mrz` (96,3 %).
🔑 **Y el término `pkpass` ESTABA en el vocabulario de `capa_de()` desde la pasada 106.** Seis pasadas con el
término dentro del filtro y **cero** filas: porque **el vocabulario FILTRA lo que ya se trajo, no TRAE nada.**
Sólo una aguja trae. ⇒ `Patrón 180`.

> **Frontera declarada ANTES de etiquetar** (y no después): POSITIVO = crea, firma, analiza o muestra un pase
> `.pkpass`/PassKit, que es el contenedor en que viaja una tarjeta de embarque o un billete. NEGATIVO =
> cualquier otra cosa. Los tres negativos difíciles son homónimos limpios:
> [`olcf/pkpass`](https://github.com/olcf/pkpass) es un **gestor de contraseñas PKI**.

| Repo | Licencia (leída del fichero) | Stars | Último push | Qué hace | ¿Base para AI? |
|------|------------------------------|-------|-------------|----------|----------------|
| [`tschoffelen/php-pkpass`](https://github.com/tschoffelen/php-pkpass) | **MIT** (`master/LICENSE`) | **985** | 2026-01-02 | Clase PHP para **crear** pases de Wallet. El más estrellado del estrato entero. | Sí — emisión del pase |
| [`tutu-wallet/passes-android`](https://github.com/tutu-wallet/passes-android) | **Apache-2.0** (`main/LICENSE`) | 197 | **2026-12-23** | **Núcleo de manejo de pases**: parseo PKPASS **y verificación de firma**. Activo. | 🥇 Sí — es el que VALIDA |
| [`alvinbaena/passkit`](https://github.com/alvinbaena/passkit) | **MIT** (`master/LICENSE`) | 121 | 2026-08-19 | Crea pases de Apple Wallet en **Go**. | Sí — servicio de emisión |
| [`tomasmcguinness/dotnet-passbook-validator`](https://github.com/tomasmcguinness/dotnet-passbook-validator) | **MIT** (`master/LICENSE`) | 109 | 2026-10-22 | **Comprueba la validez** de un `.pkpass`: firma y contenido contra el certificado. | 🥇 Sí — control de admisión |
| [`ryantenney/passkit4j`](https://github.com/ryantenney/passkit4j) | **Apache-2.0** (`master/LICENSE`) | 81 | 2022-01-15 | Generador en **Java**. ⚠️ sin push desde 2022. | Sí, con reserva |
| [`devartis/passbook`](https://github.com/devartis/passbook) | **MIT** (`master/LICENSE.txt`) | 297 | 2023-12-31 | Librería **Python** para crear `.pkpass`. ⚠️ sin push desde 2023. | Sí, con reserva |
| [`frozon/passbook`](https://github.com/frozon/passbook) | **MIT** (`master/LICENSE`) | 231 | 2023-01-18 | Gema **Ruby**. ⚠️ sin push desde 2023. | Sí, con reserva |
| [`oscartrevio/passlet`](https://github.com/oscartrevio/passlet) | **MIT** (`main/LICENSE`) | 15 | **2026-12-22** | 🥇 **API unificada para Apple Wallet Y Google Wallet** — el único del estrato que cubre las dos tiendas. | Sí — neutralidad de plataforma |

🔴 **Fuera de tabla usable, con el motivo:**
[`SeineEloquenz/fosswallet`](https://github.com/SeineEloquenz/fosswallet) (489★, **GPL-3.0**) y
[`pablo-s/passes`](https://github.com/pablo-s/passes) (111★, **GPL-3.0**, y su fichero se llama **`COPYING`**:
tercera forma de nombre que un barrido corto habría perdido) son las dos **aplicaciones** terminadas del
estrato, y las dos son copyleft — **la misma forma que el plano del dinero anticipado (pasada 15): los
MOTORES embebibles son permisivos y las APLICACIONES terminadas son copyleft.** Regla igual: *empotrá el
motor, no forkees la aplicación.* ·
[`edutap-eu/edutap.wallet_apple`](https://github.com/edutap-eu/edutap.wallet_apple) (9★) es **EUPL-1.2**,
copyleft europea con cláusula de compatibilidad — y es **la única EUPL de todo el inventario de esta KB** ·
[`ueman/passkit`](https://github.com/ueman/passkit) (26★, paquetes Dart/Flutter) **no concede nada en 44
rutas**.

🔑 **Lo que el estrato del contenedor habilita y los otros dos no:** `bcbp` y `emrtd` **leen** un documento
que ya existe; `.pkpass` es donde un agente **pone** algo en el bolsillo del viajero y, con
`dotnet-passbook-validator` o `passes-android`, donde alguien **comprueba la firma** de lo que le pusieron.
**Es la única de las tres capas en la que el estudio escribe en vez de leer.**
"""

BLOQUES["verticals/solutions.md"] = r"""
## La capa de PASE como vertical customizable — pasada 112 (2026-12-29)

> Esta KB mide «vertical de partida» como *algo que ya opera y se le monta AI encima*. El estrato `.pkpass`
> de la pasada 112 aporta **dos aplicaciones terminadas** y **un núcleo empotrable**, con una forma de
> licencia que repite exactamente la del plano del dinero anticipado (pasada 15).

| Plataforma | Repo | Licencia (verificada, leída del fichero) | Stars | Stack | Caso de uso |
|------------|------|------------------------------------------|-------|-------|-------------|
| **FOSS Wallet** | [`SeineEloquenz/fosswallet`](https://github.com/SeineEloquenz/fosswallet) | **GPL-3.0** (`main/LICENSE`) | 489 | Kotlin / Android, Material Design 3 | Cartera `.pkpass` libre para Android. **Es la app del viajero**: si el encargo es «que el pasajero lleve el pase sin Google/Apple Wallet», esto ya funciona. 🔴 **GPL-3.0: se distribuye, no se cierra.** |
| **Passes** | [`pablo-s/passes`](https://github.com/pablo-s/passes) | **GPL-3.0** (`main/COPYING`) | 111 | GTK / Linux de escritorio | Gestor de pases digitales de escritorio. Nicho, pero es el único con interfaz de escritorio. |
| **Walt / passes-android (núcleo)** | [`tutu-wallet/passes-android`](https://github.com/tutu-wallet/passes-android) | **Apache-2.0** (`main/LICENSE`) | 197 | Kotlin, librería | 🥇 **El núcleo EMPOTRABLE y permisivo**: parsea PKPASS y **verifica la firma**. Es lo que se mete dentro de una app de marca blanca sin heredar copyleft. |
| **edutap wallet_apple** | [`edutap-eu/edutap.wallet_apple`](https://github.com/edutap-eu/edutap.wallet_apple) | **EUPL-1.2** (`main/LICENSE`) | 9 | Python | API de servidor para emitir pases de Apple. **Única EUPL-1.2 del inventario**: copyleft europea, compatible por cláusula con GPL/AGPL/MPL. Relevante si el cliente es administración pública de la UE, que es donde la EUPL se exige. |

🔑 **La regla de la capa, medida y no supuesta:** de los **12** repositorios `.pkpass` cuya concesión se leyó,
**las dos aplicaciones terminadas son copyleft (2/2)** y **los motores y librerías son permisivos (9 de 10,
la décima sin concesión)**. 📌 **Es la tercera capa del vertical en la que sale la misma forma** —motores
permisivos, aplicaciones copyleft— tras los libros contables (pasada 15) y los lectores de MRZ (pasada 111).
⇒ se propone como regla de arquitectura, no como anécdota: **el producto terminado de open source en este
vertical casi siempre es copyleft, así que el estudio compra la LIBRERÍA y construye el PRODUCTO.**

🔴 **Y la trampa de búsqueda de esta capa, por si se repite el ejercicio:** las cinco siglas del vertical
(`pms`, `ota`, `gds`, `crs`, `rms`) no trajeron una sola plataforma en la pasada 111, y los ocho
términos-FUNCIÓN de la 112 (`availability`, `inventory distribution`, `credential`, `wallet`, `ledger`,
`refund`, `tile`, `spatial`) **no trajeron ninguna en 240 fichas**: `wallet` devuelve **carteras de
criptomoneda** y `availability` devuelve **alta disponibilidad de bases de datos**. **Las cuatro plataformas
de esta capa se hallaron con `pkpass`, que es el NOMBRE DEL FORMATO.** ⇒ `Patrón 180`.
"""

BLOQUES["agents/top.md"] = r"""
## Pasada 112 (2026-12-29) — el filtro de admisión de este fichero, podado y medido en los dos corpus

> **Este fichero NO gana filas de agente en esta pasada, y conviene decir por qué antes que rellenarlo.**
> Las **ocho consultas obligadas** devolvieron **6 candidatos vivos y los 6 ya estaban aquí** (13.ª pasada
> consecutiva de las regionales en cero, 6.ª de las globales). Las **8 agujas-palabra** de la nominación 3
> devolvieron **240 fichas y CERO de dominio de viaje**. Lo que esta pasada sí trae es documento, y va en
> `repos/foundations.md`. ⇒ `Patrón 176` sigue vigente: *rellenar con lo que el filtro admite es rellenar con
> un filtro roto por aval.*

### La poda de `Patrón 177`, ejecutada

`Patrón 177` (pasada 111) dejó el número hecho en un contrafactual: quitar los **8 términos con precisión
< 10 %** (`bsp` `crs` `dtc` `gds` `ota` `otp` `rms` `sca`) bajaba las admisiones de **242 → 114**. Esta pasada
**la ejecuta** sobre el diccionario `CAPAS` —mutando el MISMO objeto que ve `capa_de()`, de modo que la
función medida antes y después es literalmente la misma— y **la mide en los dos corpus**
(`pasada112_poda.json`):

| Corpus | Admite antes | Admite después | Recuperación de positivos | Veredicto |
|---|---|---|---|---|
| Las **420 fichas** de las 14 agujas (basura mayoritaria) | **242** (57,6 %) | **114** (27,1 %) | **38 → 38**, coste 0 | ✅ `112-P1a` **ACIERTO** (cota ≤ 120) |
| **`repos/foundations.md`** (897 filas, corpus curado) | **220** | **213** | — | ✅ `112-P1c` **ACIERTO** (pierde 3,18 %, cota < 10 %) |
| Controles positivos del clasificador | 5/5 | **5/5** | `DOMINIO_sí` sobre los 16: **9 → 9** | ⬜ `112-P1b` **NO PUNTUABLE** (ob. 139) |

🔴 **PERO LA CIFRA DEL 3,18 % ES LA QUE MENOS IMPORTA, Y ESTO ES EL HALLAZGO:** de las **7 filas** que la
poda pierde en `foundations.md`, **6 llevan la sigla en su ACEPCIÓN DEL VERTICAL**, no en la homónima:

| Fila perdida | Término que la sostenía | Lo que la sigla significa AHÍ |
|---|---|---|
| [`OpenTravel/opentravel-specifications`](https://github.com/OpenTravel/opentravel-specifications) | `ota` (desc) | 🥇 **OpenTravel Alliance** — el organismo de esquemas del propio vertical |
| [`shokki-technologies/protobuf-ota`](https://github.com/shokki-technologies/protobuf-ota) | `ota` (slug) | **OTA 2017B** remodelado a protobuf — el mismo esquema |
| [`odileeds/OTP4GB`](https://github.com/odileeds/OTP4GB) | `otp` (desc) | **OpenTripPlanner** — el motor de ruteo multimodal |
| [`punitarani/fli`](https://github.com/punitarani/fli) (**3.510★, MIT**) | `gds` (desc) | **Global Distribution System** — «sin contrato de GDS» |
| [`adamf/jetway`](https://github.com/adamf/jetway) | `gds` (desc) | GDS otra vez: pasarela de mensajería de reservas |
| [`fasteroute/national-rail-stations`](https://github.com/fasteroute/national-rail-stations) | `crs` (desc) | **CRS**, el código de estación de National Rail (`TIPLOC → CRS`) |
| [`QF-CRS/catenary-lab`](https://github.com/QF-CRS/catenary-lab) | `crs` (slug) | único homónimo real: `CRS` en el nombre de una organización de catenaria |

🔑 **La precisión de un término NO es propiedad del término: es propiedad del término Y DEL CORPUS donde se
mide.** Los 8 términos tienen precisión < 10 % sobre un corpus obtenido **buscándolos en GitHub** —donde gana
el homónimo de electrónica y de informática— y acepción correcta sobre un corpus de **filas ya curadas de
viaje**. ⇒ `Patrón 181`, y la consecuencia operativa es que **la poda vale para ADMITIR (ingesta desde
búsqueda) y NO para RETENER (clasificar lo que ya está en la KB)**: el vocabulario tiene que tener alcance por
USO, no uno solo global.

### Una concesión corregida, y es más permisiva de lo que cualquiera de los dos canales dijo

[`wearekesk/identity-crates`](https://github.com/wearekesk/identity-crates) publica `LICENSE-MIT` **y**
`LICENSE-APACHE`, las dos con HTTP 200: es **MIT *O* Apache-2.0 a elección del licenciatario**. Mi lector dijo
`MIT` (para en el primer fichero hallado) y la API dijo `Apache-2.0`. **Los dos informaron media concesión.**
⇒ `Patrón 182`. **1 de 40 repositorios leídos esta pasada.**
"""

for ruta, bloque in BLOQUES.items():
    antes = open(ruta, encoding="utf-8").read()
    if not antes.endswith("\n"): bloque = "\n" + bloque
    with open(ruta, "a", encoding="utf-8") as fh: fh.write(bloque)
    desp = open(ruta, encoding="utf-8").read()
    print(f"  append EOF  {ruta:<26} {len(antes.splitlines())} -> {len(desp.splitlines())} lineas "
          f"(+{len(desp.splitlines())-len(antes.splitlines())})")
    assert desp.startswith("---\nindustry: travel\n"), f"ABORTA: frontmatter tocado en {ruta}"
print("  control: el frontmatter de los tres ficheros sigue intacto en la linea 1")
