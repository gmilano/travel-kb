#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPEND en los dos `trending.md`. CERO RED. El punto de insercion NO se codifica a mano:
se LOCALIZA la primera cabecera `## 20NN-NN-NN` y se inserta justo antes.
🔴 `111-D6a`: la publicacion canonica de la serie de ruido va en `agents/trending.md` y en
   NINGUN otro fichero. Aqui se escribe con el punto FUERA de la negrita."""
import re, sys
BLOQUES = {
"agents/trending.md": r"""## 2026-12-29 — pasada 112: 🥇🥇🥇 **el vocabulario de admisión no trae nada: un término FILTRA y sólo una aguja TRAE, y el estrato que llevaba seis pasadas dentro del filtro estaba entero sin ver**

**Serie de ruido #52**. Agujas-palabra: `availability` `inventory distribution` `credential` `wallet` `ledger`
`refund` `tile` `spatial` (**8**, desnudas, 30 fichas cada una = **240 fichas etiquetadas a mano**). Agujas de
documento: `bcbp` `pkpass` `emrtd` (**3**, 90 fichas más).

🥇🥇🥇 **EL HALLAZGO, Y ESTABA A LA VISTA DESDE LA PASADA 106.** El término `pkpass` lleva **seis pasadas**
dentro del vocabulario de `capa_de()` (capa `documento`) y había producido **cero** filas. Sondeado como
aguja devuelve **27 positivos de dominio de 30 fichas (90,0 %) y LOS 27 SON NUEVOS**: el contenedor
`.pkpass` —donde el viajero lleva encima la tarjeta de embarque— **nunca se había mirado**. 🔑 **Un término
del vocabulario FILTRA lo que ya se trajo; no TRAE nada. Sólo una aguja trae.** ⇒ `Patrón 180`.

🥇🥇🥇 **LA HIPÓTESIS DE LA LONGITUD, REFUTADA EN LA DIRECCIÓN CONTRARIA.** La nominación 3 escribió antes de
sondear que *«la precisión correlaciona con la LONGITUD del término, no con la capa»*. Medido: **8 de 8
términos-palabra tienen precisión 0,0 % — 240 fichas, CERO de viaje** (`112-P3a` **REFUTADA**, la cota era
≤ 2 de 8; la tasa base de las siglas era 8 de 14). `wallet` devuelve carteras de criptomoneda, `availability`
alta disponibilidad de bases de datos, `credential` gestores de contraseñas, `tile` **gestores de ventanas en
mosaico**. 🔑 **No es la longitud: es que `mrz`, `visa`, `bcbp`, `pkpass` y `emrtd` NOMBRAN EL OBJETO y
`availability`, `refund` o `ledger` nombran una FUNCIÓN — y la función la posee el software general.**

🥇🥇 **LA PODA EJECUTADA, Y EL 3 % QUE NO ES UN 3 %.** `Patrón 177` se ejecuta: **242 → 114** admisiones sobre
las 420 con **coste 0** en recuperación (`112-P1a` **ACIERTO**) y pérdida de **3,18 %** en
`repos/foundations.md` (`112-P1c` **ACIERTO**). 🔴 **Pero 6 de las 7 filas perdidas llevan la sigla en su
acepción del VERTICAL:** `ota` es **OpenTravel Alliance** (dos filas), `otp` es **OpenTripPlanner**, `gds` es
**Global Distribution System** (dos filas, una de 3.510★) y `crs` es el **código de estación de National
Rail**. ⇒ `Patrón 181`: **la precisión es propiedad del término Y DEL CORPUS**, así que la poda vale para
ADMITIR y no para RETENER.

🥇 **MI PROPIA HIPÓTESIS, MUERTA, Y DOS DE TRES VALIDACIONES CONTAMINADAS POR MI PROPIO SOBRE.** `112-P2c`
proponía partir `Patrón 171`: que una receta sí generaliza *dentro* de su estrato. Medido sobre la **única**
aguja tercera limpia (`pkpass`): **FN 1,0000 — no recupera ni uno de los 27**. `bcbp` (0,0952) y `emrtd`
(0,1538) **parecían confirmarla y están contaminadas**: sellé sus nombres DENTRO de los 6 términos de la
receta y además las nombré como agujas terceras candidatas. **Lo imprimió una comprobación escrita en
código, no una relectura.** ⇒ `Patrón 171` queda **reforzado**.

**26 FILAS NUEVAS, TODAS CON LA CONCESIÓN LEÍDA DEL FICHERO** (22 nombres × 2 ramas = 44 rutas por repo),
en `repos/foundations.md` y `verticals/solutions.md`: **17 MIT · 5 Apache-2.0 · 4 GPL-3.0 · 1 AGPL-3.0 ·
1 MPL-2.0 · 1 EUPL-1.2 · 2 sin concesión en 44 rutas.** Lo más usable: `tschoffelen/php-pkpass` (MIT, 985★),
`tutu-wallet/passes-android` (Apache-2.0, 197★, **verifica la firma del pase**),
`tomasmcguinness/dotnet-passbook-validator` (MIT, 109★) y `georgesmith46/bcbp` (MIT, 65★).

🔴 **DOS TRAMPAS DE NOMBRE DE FICHERO COBRADAS OTRA VEZ** (`111-D9`): `ThatDesert/bcbp` ships **`LICENCE`**
(británica) y `pablo-s/passes` ships **`COPYING`**. Un barrido de cuatro nombres habría publicado las dos como
*sin concesión*. **Y una concesión DOBLE que ningún canal ve entera:** `wearekesk/identity-crates` publica
`LICENSE-MIT` **y** `LICENSE-APACHE` con 200 las dos — mi lector dijo MIT, la API dijo Apache-2.0, **los dos
informaron media concesión y la verdad es más permisiva que ambas**. ⇒ `Patrón 182`.

**CINCO DEFECTOS, LOS CINCO MÍOS:** `112-D1` **la 111 publicó el mismo denominador dos veces desde dos
caminos de código** (243 contra 242) y re-derivado son **242 filas / 241 slugs distintos / 1 slug duplicado**,
con `trilomix/GDS3D` admitido por el camino flojo y rechazado por `capa_de()` · `112-D2` 🥇 **la frontera de
palabra que `102-D1` introdujo para matar la subcadena también mata el PLURAL**: `passport` no casa
`passports`, y por eso `konstantint/PassportEye` es el único falso negativo de vocabulario de los 38 —
**13 de 420 y 6 de 897 filas sólo casan en plural, y todos los controles son en singular** · `112-D3` el
lector de concesiones **para en el primer fichero** y publica media disyunción · `112-D4` **mi sobre contaminó
2 de 3 agujas terceras** · `112-D5` 🥇 **`112-P4a` acertó con un criterio que casi no podía fallar**: `git
log -S` sobre un numeral desnudo da **373 de 373 (100 %)**, pero **sólo 49 (13,1 %) tienen un origen
inequívoco**. 🔑 **La obligación 139 que esta pasada estrena NO basta: un margen puede ser enorme y el
OPERADOR seguir siendo incapaz de devolver el valor que falsa.**

**CANAL OBLIGADO, Y LA PRIMERA VEZ QUE ESTA KB NO SE LO COBRA:** las 4 regionales **0 repositorios (13.ª
consecutiva)**, las 4 globales **0 NUEVOS (6.ª consecutiva)** — **6 candidatos vivos, los 6 ya en la KB, 0
fantasmas**. 🔴 **Las dos predicciones se sellaron NO PUNTUABLES por la obligación 139 (margen 0): doce y
cinco pasadas cobrándose un acierto cuya cota era exactamente su tasa base.**

""",
"repos/trending.md": r"""## 2026-12-29 — pasada 112: **las otras tres capas del documento de viaje — el código de barras (`BCBP`), el chip (`eMRTD`) y el CONTENEDOR (`.pkpass`), que estaba entero sin ver**

🥇🥇🥇 **La 111 inventarió lo IMPRESO en el documento (la banda MRZ). Esta pasada inventaría lo CODIFICADO, lo
que está EN EL CHIP y la caja en que el viajero lo lleva.** Tres agujas, 90 fichas, **74 positivos de dominio
y 26 filas nuevas publicadas con la concesión LEÍDA DEL FICHERO** (44 rutas por repo).

| Aguja | `total_count` en GitHub | Positivos de 30 | Precisión | Nuevos para la KB |
|---|---|---|---|---|
| `pkpass` | 256 | **27** | **90,0 %** | 🥇 **27 — el estrato ENTERO era nuevo** |
| `emrtd` | 92 | **26** | 86,7 % | 14 |
| `bcbp` | **96** (el estrato más pequeño medido en este vertical) | 21 | 70,0 % | 15 |

🥇🥇🥇 **EL CONTENEDOR ERA EL HUECO, Y EL TÉRMINO LLEVABA SEIS PASADAS EN EL FILTRO.** `pkpass` está en el
vocabulario de `capa_de()` desde la pasada 106 y nunca produjo una fila. **Un término filtra; no trae.**
Lo más usable, todo permisivo: [`tschoffelen/php-pkpass`](https://github.com/tschoffelen/php-pkpass) (MIT,
**985★**) · [`tutu-wallet/passes-android`](https://github.com/tutu-wallet/passes-android) (**Apache-2.0**,
197★, push de la semana pasada: parsea el pase **y verifica su firma**) ·
[`tomasmcguinness/dotnet-passbook-validator`](https://github.com/tomasmcguinness/dotnet-passbook-validator)
(MIT, 109★) · [`alvinbaena/passkit`](https://github.com/alvinbaena/passkit) (MIT, 121★, Go) ·
[`oscartrevio/passlet`](https://github.com/oscartrevio/passlet) (MIT, **el único que cubre Apple Wallet Y
Google Wallet**).
🔴 **Las dos APLICACIONES terminadas son copyleft** (`fosswallet` GPL-3.0 489★, `passes` GPL-3.0 111★) y **los
motores son permisivos**: tercera capa del vertical con esa misma forma. *Empotrá el motor, no forkees la
aplicación.*

**`BCBP` — 96 repositorios en todo GitHub.** [`georgesmith46/bcbp`](https://github.com/georgesmith46/bcbp)
(MIT, 65★) es el único que **codifica y decodifica**; hay parser en Rust, Java, C#, Node y Python, y
[`amandeep-oss/BoardingPassScanner`](https://github.com/amandeep-oss/BoardingPassScanner) (Apache-2.0) pone el
extremo de captura en Android con push de ayer. 📌 **El permisivo y el copyleft hacen lo MISMO en este
estrato —parsear 60 caracteres—, así que la licencia no cuesta capacidad.**

**`eMRTD` — el chip, un escalón por encima del MRZ** (el MRZ es la llave: de él se deriva la clave BAC/PACE).
Nuevos y permisivos: [`li0ard/tsemrtd`](https://github.com/li0ard/tsemrtd) (MIT) ·
[`chamnan/emrtd-dotnet`](https://github.com/chamnan/emrtd-dotnet) (MIT, pila completa en .NET) ·
[`juncaffe/android-emrtd-reader`](https://github.com/juncaffe/android-emrtd-reader) (Apache-2.0) ·
[`OVD-Kinegram-AG/emrtd-connector-sdk-android`](https://github.com/OVD-Kinegram-AG/emrtd-connector-sdk-android)
(MIT, **y es un fabricante de documentos de seguridad publicando su SDK**) ·
[`slimani-dev/eid-nfc-bridge`](https://github.com/slimani-dev/eid-nfc-bridge) (MIT).
🔴 **Y el emisor de la norma, otra vez sin conceder:**
[`ICAO-TRIP-ISO-WG3/39794-5-AP`](https://github.com/ICAO-TRIP-ISO-WG3/39794-5-AP) (12★), el perfil de
aplicación de la ISO/IEC 39794-5 publicado por el grupo de trabajo de la **propia OACI**, **no tiene concesión
en 44 rutas** ⇒ `Patrón 173`.

🔴 **LAS 8 AGUJAS-PALABRA: 240 FICHAS, CERO REPOSITORIO DE VIAJE.** `availability`, `inventory distribution`,
`credential`, `wallet`, `ledger`, `refund`, `tile` y `spatial` tienen **precisión 0,0 % las ocho**.
`inventory distribution` devuelve **28 cuadros de mando de Blinkit** (comercio rápido indio) y `tile` devuelve
**gestores de ventanas en mosaico**. **Ninguna plataforma, ningún agente, ninguna fila.** ⇒ `Patrón 180`.

**El canal obligado, 13.ª y 6.ª pasada:** 4 regionales → **0 repositorios**; 4 globales → **0 NUEVOS** (6
candidatos vivos, los 6 ya en la KB). **Las 26 filas de esta pasada salieron de tres agujas de formato.**

"""
}
RX = re.compile(r'^## 20\d\d-\d\d-\d\d')
for ruta, bloque in BLOQUES.items():
    lineas = open(ruta, encoding="utf-8").read().splitlines(keepends=True)
    idx = next((i for i, l in enumerate(lineas) if RX.match(l)), None)
    if idx is None: sys.exit(f"ABORTA: no se localizo la primera cabecera fechada en {ruta}")
    antes_n = len(lineas)
    lineas.insert(idx, bloque.rstrip("\n") + "\n\n")
    open(ruta, "w", encoding="utf-8").write("".join(lineas))
    rel = open(ruta, encoding="utf-8").read().splitlines()
    nueva = next(i for i, l in enumerate(rel, 1) if RX.match(l))
    print(f"  prepend  {ruta:<22} en la linea {idx+1} (cabecera mas reciente ahora en {nueva})  "
          f"{antes_n} -> {len(rel)} lineas")
    assert any("pasada 111" in l for l in rel), f"ABORTA: la historia de {ruta} no esta debajo"
print("  control: la seccion de la pasada 111 sigue presente en los dos ficheros (append-only respetado)")
# CONTROL `111-D6a`: la publicacion canonica del ruido esta en agents/trending.md y en ningun otro
import subprocess
for f in ["agents/trending.md","repos/trending.md","intel/trends.md","intel/market.md",
          "agents/top.md","repos/foundations.md","verticals/solutions.md","compose/patterns.md"]:
    n = open(f, encoding="utf-8").read().count("Serie de ruido #52")
    print(f"    #52 aparece {n} vez/veces en {f}")
