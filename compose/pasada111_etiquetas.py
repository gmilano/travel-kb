#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Etiquetado A MANO de las 420 fichas de las 14 agujas. CERO RED.

Obligacion 132: la clase es INDEPENDIENTE del instrumento (sale de `search/repositories`).
Obligacion 135: las etiquetas NO las escribe el instrumento juzgado -- se asignan LEYENDO
   slug + descripcion. Los instrumentos juzgados son `capa_de()` y `pertenece_v2(11)`.
Obligacion 134: "DIFICIL" = negativo que el instrumento SI admite (es decir, un falso
   positivo): comparte token con la aguja y el filtro no sabe distinguirlo. Misma definicion
   que `pasada110_etiquetas.json`.

🔴 La FRONTERA del dominio se declara en vez de disimularse:
   POSITIVO  = documento de viaje, transporte/ruteo, planificacion de viaje, reserva/alojamiento.
   ADYACENTE = rail de pago o geoespacial generico: se cuenta APARTE, no como positivo de viaje.
   NEGATIVO  = todo lo demas.
"""
import json

# --- POSITIVOS de VIAJE, leidos uno a uno -------------------------------------------------
POSITIVOS = {
 # aguja `mrz` -- zona de lectura mecanica = documento de viaje. El estrato mas denso hallado.
 "Arg0s1080/mrz": "generador/validador de MRZ de documento oficial de viaje",
 "mercuriete/android-mrz-reader": "lector de MRZ por camara",
 "DoubangoTelecom/ultimateMRZ-SDK": "detector MRZ/MRTD de documento de viaje",
 "jllarraz/AndroidPassportReader": "lee pasaportes por MRZ",
 "alsenet-labs/mrz-scanner": "detecta y parsea la MRZ",
 "DoubangoTelecom/tesseractMRZ": "MRZ/MRTD listo para usar",
 "ZsBT/mrz-java": "parser de MRZ para Java",
 "olexale/flutter_mrz_scanner": "escanea MRZ de documento de identidad",
 "image-js/mrz-detection": "detecta MRZ en imagenes de documento de identidad",
 "evermeer/PassportScanner": "escanea la MRZ de un pasaporte",
 "life-in-the-air/MRZParser": "parser MRZ TD1/TD2/TD3",
 "life-in-the-air/MRZScanner": "escaneo de documento via MRZ",
 "Mattijah/QKMRZScanner": "escanea MRZ de documento de identidad",
 "mat2718/vision-camera-mrz-scanner": "reconoce pasaportes por MRZ",
 "konstantint/PassportEye": "extrae MRZ de pasaportes",
 "sivakumar-mahalingam/fastmrz": "extrae la MRZ de pasaporte",
 "newtondev/mrz-parser": "parsea la MRZ de pasaporte y documento de viaje",
 "Shreeshrii/tessdata_ocrb": "traineddata OCR-B especifico de MRZ",
 "uwolfer/mrz-scanner": "PWA de reconocimiento de MRZ",
 "deft/mrz-parser": "parsea MRZ de pasaportes",
 "foxanna/mrz_parser": "parsea MRZ de documento de identidad",
 "rakibdevs/mrz-parser": "parser MRZ en PHP",
 "4Lexsss/mrz-parser-js": "parser MRZ de pasaporte y DNI",
 "snifter/MRZCode.NET": "parser MRZ para .NET",
 "Mattijah/QKMRZParser": "parsea MRZ de documento de identidad",
 "aitooling9/mrz-ocr-cleanup-tool": "corrector de OCR sobre MRZ",
 "yushulx/cmake-cpp-barcode-qrcode-mrz": "lector 1D/2D con MRZ",
 # aguja `visa` -- cita y documento de visado. Frontera: SI el tramite de viaje.
 "uxDaniel/visa_rescheduler": "reprogramador de cita de visado de EE.UU.",
 "jeangnc/us-visa-bot": "bot de cita de visado de EE.UU.",
 "Trinkle23897/tuixue.online-visa": "panel en vivo de citas de visado de EE.UU.",
 "AwesomeVisa/awesome-immigration": "indice de visados de larga estancia",
 "byigitt/visa-checker": "seguimiento automatico de citas de visado Schengen",
 "vxwong/spain-visa-monitor": "monitor de cita de visado de Espana",
 "theoomoregbee/US-visa-appointment-notifier": "notificador de cita de visado",
 "fxlrnrpt/uk-global-talent-visa-guide": "guia de visado del Reino Unido",
 "bilaltosungit/schengen-visa-appointment-bot": "bot de cita de visado Schengen",
 "daydos/us-visa-appointment": "agenda cita de visado de EE.UU.",
 "ilyankou/passport-index-dataset": "requisitos de visado de 199 paises",
 # aguja `pms` -- Property Management System de hoteleria
 "OCA/pms": "Property Management System sobre Odoo",
 "Kamra-PMS/kamra-pms": "PMS de hotel libre, sin cuota por habitacion",
}
# --- ADYACENTES: se cuentan APARTE, no como positivos de viaje ----------------------------
ADYACENTES = {
 "uber/h3": "indice geoespacial hexagonal (capa geoespacial, no viaje)",
 "uber/h3-js": "bindings JS de H3", "uber/h3-py": "bindings Python de H3",
 "uber/h3-go": "bindings Go de H3", "uber/h3-java": "bindings Java de H3",
 "uber/h3-py-notebooks": "cuadernos de H3",
 "OSGeo/spatialreference.org": "sistemas de referencia de coordenadas",
 "perliedman/reproject": "reproyecta GeoJSON entre CRS",
 "karimbahgat/PyCRS": "creacion y conversion de CRS",
 "bacen/pix-api": "API del rail de pago instantaneo brasileno (plano de pago, LATAM)",
 "ovh/debian-cis": "endurecimiento PCI-DSS (plano de pago)",
 "GoogleCloudPlatform/pci-gke-blueprint": "arquitectura PCI-DSS (plano de pago)",
}

d = json.load(open("compose/pasada111_agujas14_crudo.json", encoding="utf-8"))
res = d["resultado"]
filas, por_aguja = [], {}
for a, r in res.items():
    if "error" in r: por_aguja[a] = {"error": r["error"]}; continue
    pos = neg = ady = dif = nuevos_pos = 0
    det = []
    for f in r["fichas"]:
        s = f["slug"]
        if s in POSITIVOS:      et = "POSITIVO"
        elif s in ADYACENTES:   et = "ADYACENTE"
        else:                   et = "NEGATIVO"
        # DIFICIL: negativo que `capa_de()` SI admite => falso positivo del instrumento
        dificil = (et == "NEGATIVO" and bool(f["capa"]))
        fila = {"aguja": a, "slug": s, "etiqueta": et, "dificil": dificil,
                "capa": f["capa"], "admite_v2": f["admite_v2"],
                "ya_en_la_kb": f["ya_en_la_kb"], "estrellas": f["estrellas"],
                "lic_api": f["lic_api"], "pushed_at": f["pushed_at"], "desc": f["desc"]}
        filas.append(fila); det.append(fila)
        pos += et == "POSITIVO"; ady += et == "ADYACENTE"; neg += et == "NEGATIVO"
        dif += dificil
        nuevos_pos += (et == "POSITIVO" and not f["ya_en_la_kb"])
    por_aguja[a] = {"total_count": r["total_count"], "devueltos": r["devueltos"],
                    "positivos": pos, "adyacentes": ady, "negativos": neg,
                    "negativos_DIFICILES": dif, "positivos_NUEVOS": nuevos_pos,
                    "capa_si": r["capa_si"], "v2_si": r["v2_si"]}

print(f"=== {len(filas)} fichas etiquetadas a mano sobre {len(por_aguja)} agujas\n")
print(f"{'aguja':<7} {'tot_count':>10} {'POS':>4} {'ADY':>4} {'NEG':>4} {'DIFICIL':>8} "
      f"{'NUEVOS':>7} {'capa_si':>8} {'v2_si':>6}")
for a, v in por_aguja.items():
    if "error" in v: print(f"{a:<7}  ERROR"); continue
    print(f"{a:<7} {v['total_count']:>10} {v['positivos']:>4} {v['adyacentes']:>4} "
          f"{v['negativos']:>4} {v['negativos_DIFICILES']:>8} {v['positivos_NUEVOS']:>7} "
          f"{v['capa_si']:>8} {v['v2_si']:>6}")

con10 = [a for a, v in por_aguja.items() if "error" not in v and v["negativos_DIFICILES"] >= 10]
con1n = [a for a, v in por_aguja.items() if "error" not in v and v["positivos_NUEVOS"] >= 1]
tot_dif = sum(v["negativos_DIFICILES"] for v in por_aguja.values() if "error" not in v)
tot_pos = sum(v["positivos"] for v in por_aguja.values() if "error" not in v)
tot_nue = sum(v["positivos_NUEVOS"] for v in por_aguja.values() if "error" not in v)
tot_v2  = sum(v["v2_si"] for v in por_aguja.values() if "error" not in v)
tot_capa= sum(v["capa_si"] for v in por_aguja.values() if "error" not in v)

print(f"\n=== `111-P2a` (>= 4 de 14 agujas con >= 10 negativos DIFICILES): "
      f"MEDIDO {len(con10)} de 14 -> {sorted(con10)}")
print(f"    {'ACIERTO' if len(con10) >= 4 else 'REFUTADA'}   (base de la 110: 1 de 3)")
print(f"=== `111-P2b` (`visa` entre ellas): visa tiene "
      f"{por_aguja['visa']['negativos_DIFICILES']} dificiles -> "
      f"{'ACIERTO' if 'visa' in con10 else 'REFUTADA'}")
print(f"=== `111-P2c` (>= 2 de 14 aportan >= 1 positivo NUEVO): MEDIDO {len(con1n)} -> "
      f"{sorted(con1n)}  {'ACIERTO' if len(con1n) >= 2 else 'REFUTADA'}")
print(f"\n=== LOS DOS INSTRUMENTOS, sobre las MISMAS 420 fichas:")
print(f"    `capa_de()`        admite {tot_capa}/420 = {tot_capa/len(filas):.4f}")
print(f"    `pertenece_v2(11)` admite {tot_v2}/420 = {tot_v2/len(filas):.4f}")
print(f"    positivos de viaje reales: {tot_pos}/420  (NUEVOS para la KB: {tot_nue})")
print(f"    negativos DIFICILES totales: {tot_dif}")

json.dump({"positivos_declarados": POSITIVOS, "adyacentes_declarados": ADYACENTES,
           "por_aguja": por_aguja, "filas": filas,
           "denominador": len(filas),
           "111-P2a": {"con_10_dificiles": sorted(con10), "n": len(con10), "bar": 4,
                       "veredicto": "ACIERTO" if len(con10) >= 4 else "REFUTADA"},
           "111-P2b": {"visa_dificiles": por_aguja["visa"]["negativos_DIFICILES"],
                       "veredicto": "ACIERTO" if "visa" in con10 else "REFUTADA"},
           "111-P2c": {"con_1_nuevo": sorted(con1n), "n": len(con1n), "bar": 2,
                       "veredicto": "ACIERTO" if len(con1n) >= 2 else "REFUTADA"},
           "capa_admite": tot_capa, "v2_admite": tot_v2,
           "positivos_totales": tot_pos, "positivos_nuevos": tot_nue,
           "dificiles_totales": tot_dif},
          open("compose/pasada111_etiquetas.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada111_etiquetas.json")
