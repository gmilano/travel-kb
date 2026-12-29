#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPEND en los dos `trending.md`. CERO RED.
Convencion MEDIDA en travel: estos dos ficheros son APPEND-ONLY y cada ciclo PREPENDE una
seccion fechada ARRIBA, conservando la historia debajo. El punto de insercion NO se codifica
a mano: se LOCALIZA la primera cabecera `## 20NN-NN-NN` y se inserta justo antes."""
import re, sys

BLOQUES = {
"agents/trending.md": r"""## 2026-12-29 — pasada 111: 🥇🥇🥇 **el filtro que gobierna la admisión de esta KB dice que sí al 57,9 % de un corpus que no es de viaje, y la rama que once pasadas afinaron admite 1 ficha de 420**

**Serie de ruido #51.** Agujas: `otp` `h3` `crs` `rms` `ota` `pms` `gds` `visa` `bsp` `dtc` `mrz` `sca` `pci`
`pix` (14, sondeadas desnudas, 30 fichas cada una = **420 fichas etiquetadas a mano**).

🥇🥇🥇 **EL HALLAZGO.** La receta de admisión publicada es `pertenece_v2(s,d) OR capa_de(s,d)`. Sobre las 420:
**`capa_de()` admite 243 (57,9 %)** cuando los positivos reales son **40 (9,5 %)** —precisión **≈ 20 %**— y
**`pertenece_v2(11)` admite 1 de 420**. 🔑 **El `OR` hereda entero el 57,9 %, y once pasadas afinaron la rama
que aporta una ficha.** Y la trampa de medición que lo escondía: **un filtro que dice que sí al 58 % de
cualquier cosa tiene FN bajo POR CONSTRUCCIÓN** — medirle el FN no mide nada.

🥇🥇🥇 **LA CAUSA, Y LA PODA SALE GRATIS.** **13 de las 14 agujas SON términos del vocabulario de `CAPAS`**
(la nominación 2 escogió el vocabulario sin saberlo). **Ocho términos tienen precisión < 10 % y seis
exactamente 0,0 %**: `ota` (firmware), `otp` (contraseña de un solo uso), `gds` (GDSII/GDScript), `rms`
(*root mean square*), `bsp` (*board support package*), `sca` (Scala), `dtc` (*device tree compiler*), `crs`
(OWASP). **Los dos que pagan son palabras y no siglas: `mrz` 96,3 % y `visa` 57,1 %.**
✅ **Contrafactual: quitarlos baja las admisiones de 242 → 114 (128 menos) con coste 0 en recuperación
(38 → 38).** ⇒ `Patrón 177`.

🥇🥇🥇 **Y MI PROPIO ARREGLO TAMBIÉN SE DEGRADA FUERA DE MUESTRA — se selló que lo haría.** Obligación **138**,
estrenada aquí: se afina contra un conjunto y se valida contra **otro, de aguja distinta**. El parche de
planificación baja el FN de **0,8125 → 0,5000** en el conjunto de afinado (**`111-P1a` REFUTADA**, la barra era
0,20) y da **FN 1,0000 en las DOS agujas de validación** (**`111-P1d` ACIERTO**): **no recupera ni uno de los
38 positivos de documento de viaje.** ⇒ `Patrón 171` en cabeza propia.

**AGENTES NUEVOS PUBLICADOS (4), con la concesión LEÍDA del fichero** — agentes de trámite de visado, el
patrón agentic con consecuencia real más cercano que esta KB ha inventariado:
`byigitt/visa-checker` (MIT, 408★) · `bilaltosungit/schengen-visa-appointment-bot` (MIT, 218★) ·
`theoomoregbee/US-visa-appointment-notifier` (MIT, 119★) · `jeangnc/us-visa-bot` (295★) 🔴 **PolyForm
NONCOMMERCIAL: el más capaz de los cuatro y el único inservible para un encargo de pago.**

🔴 **UNA FILA CORREGIDA:** `Significant-Gravitas/AutoGPT` estaba publicada como *«MIT (insignia)»*. Leída la
concesión: **DOBLE POR DIRECTORIO** — MIT fuera de `autogpt_platform`, **Polyform Shield dentro**. La insignia
decía MIT, la API decía `NOASSERTION` y **acertó**. ⇒ `Patrón 175`.

**CINCO DEFECTOS, LOS CINCO MÍOS, DOS IMPRESOS POR UN CONTROL ANTES DE TOCAR DATO ALGUNO:** `111-D1` `| head`
mata al productor con **SIGPIPE** y el artefacto no se escribe —**el fallo se parecía a un éxito**—; `111-D2`
el **cuerpo** de la GPL-2.0 menciona la LGPL y el de la GPL-3.0 menciona la AGPL, así que mi lector filó
**2 de 32 mal y una en dirección PERMISIVA**; `111-D3` **el arreglo de `111-D2` falló a la primera y lo
imprimió un fixture**; `111-D4` el detector de denominadores admitía `NFTC 203 tabla`; `111-D5` el sobre dijo
«28 ids por debajo» y son **27**.

**CANAL OBLIGADO:** las 4 consultas regionales **0 repositorios (12.ª consecutiva)**; las 4 globales **0
NUEVOS (5.ª consecutiva)** — **7 candidatos, los 7 existen y los 7 ya estaban en la KB: 0 fantasmas.**
**Los 32 repositorios nuevos salieron de dos agujas de sigla, no de las ocho consultas.**

""",
"repos/trending.md": r"""## 2026-12-29 — pasada 111: **el estrato de DOCUMENTO DE VIAJE (`MRZ` / ICAO 9303): 27 repositorios de dominio en una sola aguja, 22 nuevos tras 110 pasadas, y los ocho que no conceden nada**

🥇🥇 **El estrato más denso que esta KB ha hallado en una aguja.** `MRZ` (*Machine Readable Zone*, la zona de
lectura mecánica del documento de viaje de la **ICAO 9303**) devolvió **30 fichas: 27 de dominio y 22 nuevas**.
**Precisión del término `mrz` sobre las 420 fichas de las 14 agujas: 96,3 %**, la más alta de las 14.
**Toda concesión LEÍDA del fichero**, 22 nombres × 2 ramas = **44 rutas por repo** (`110-D9`).

**14 con concesión permisiva — base utilizable:** `Mattijah/QKMRZScanner` (MIT, 152★) ·
`Mattijah/QKMRZParser` (MIT) · `image-js/mrz-detection` (MIT, 82★, **detecta** la zona antes de leerla) ·
`life-in-the-air/MRZScanner` + `MRZParser` (MIT) · `olexale/flutter_mrz_scanner` (MIT) ·
`yushulx/cmake-cpp-barcode-qrcode-mrz` (MIT) · `mat2718/vision-camera-mrz-scanner` (MIT) ·
`rakibdevs/mrz-parser` (MIT) · `foxanna/mrz_parser` (MIT) · `snifter/MRZCode.NET` (MIT) ·
`newtondev/mrz-parser` (MIT, ⚠️ **sin push desde 2017**) · `4Lexsss/mrz-parser-js` y
`aitooling9/mrz-ocr-cleanup-tool` (MIT, ⚠️ **0★, empujados este mes**) ·
`mercuriete/android-mrz-reader` (**Apache-2.0**, empujado ayer) ·
🥇 **`Shreeshrii/tessdata_ocrb` (Apache-2.0, 89★): los datos entrenados OCR-B de Tesseract específicos de MRZ
— la pieza que falta en casi toda receta de documento.**

🔴 **LO QUE NO ENTRA EN TABLA USABLE, Y SE PUBLICA COMO HUECO:** `alsenet-labs/mrz-scanner` **AGPL-3.0** (121★,
contamina un SaaS entero) · `uwolfer/mrz-scanner` **GPL-3.0** (45★) ·
**`DoubangoTelecom/ultimateMRZ-SDK` (205★): 177 bytes de AVISO DE COPYRIGHT, que no es una concesión** ·
`jllarraz/AndroidPassportReader` (136★), `ZsBT/mrz-java` (73★) y `deft/mrz-parser` (25★): **nada en 44 rutas**.

**Y la aguja `visa`, el caso que dos pasadas venían nombrando sin medir** — es documento **Y** red de pago
**Y** lista de patrocinio laboral: **21 admitidas, 12 positivos de viaje, precisión 57,1 %**. 🔴 **El repo más
estrellado del estrato (`AwesomeVisa/awesome-immigration`, 1.508★) no concede nada**, como tampoco
`Trinkle23897/tuixue.online-visa` (954★), `uxDaniel/visa_rescheduler` (309★) ni `vxwong/spain-visa-monitor`.

🔴 **CINCO SIGLAS DEL VERTICAL, 150 FICHAS, CERO PLATAFORMA NUEVA:** `pms` devuelve **Plex Media Server**,
`ota` devuelve **Over-The-Air**, `gds` devuelve **GDSII y GDScript**, `crs` devuelve **OWASP Core Rule Set** y
`rms` devuelve **root mean square**. **Las dos plataformas reales de esta capa (`OCA/pms`, `Kamra-PMS`) se
hallaron por NOMBRE, no por sigla**, y eso es una instrucción de búsqueda. ⇒ `Patrón 177`.

**El canal obligado, otra vez:** 4 consultas regionales → **0 repositorios, 12.ª pasada consecutiva**; 4
globales → **0 NUEVOS, 5.ª consecutiva**. **Los 32 de esta pasada salieron de `mrz` y `visa`.**

"""
}
RX = re.compile(r'^## 20\d\d-\d\d-\d\d')
for ruta, bloque in BLOQUES.items():
    lineas = open(ruta, encoding="utf-8").read().splitlines(keepends=True)
    idx = next((i for i, l in enumerate(lineas) if RX.match(l)), None)
    if idx is None:
        sys.exit(f"ABORTA: no se localizo la primera cabecera fechada en {ruta}")
    antes_n = len(lineas)
    lineas.insert(idx, bloque.rstrip("\n") + "\n\n")
    open(ruta, "w", encoding="utf-8").write("".join(lineas))
    rel = open(ruta, encoding="utf-8").read().splitlines()
    nueva_idx = next(i for i, l in enumerate(rel, 1) if RX.match(l))
    print(f"  prepend  {ruta:<22} en la linea {idx+1} (la cabecera fechada mas reciente queda en "
          f"{nueva_idx})  {antes_n} -> {len(rel)} lineas")
    # CONTROL: la historia de debajo sigue entera
    assert "pasada 110" in "".join(rel[nueva_idx:nueva_idx+400]) or any(
        "pasada 110" in l for l in rel), f"ABORTA: la historia de {ruta} no esta debajo"
print("  control: la seccion de la pasada 110 sigue presente en los dos ficheros (append-only respetado)")
