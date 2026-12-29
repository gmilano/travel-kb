#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ETIQUETAS de la pasada 114, escritas LEYENDO las 295 fichas una por una.
Obligacion 135: la REGLA se hereda LITERAL de la 113; no la escribe el instrumento juzgado.
CERO RED: solo lee `pasada114_agujas10_crudo.json`.
Obligacion 141: se imprimen los recuentos INTERMEDIOS por clase, no solo la precision."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

REGLA = json.load(open("compose/pasada113_etiquetas.json", encoding="utf-8"))["regla_de_etiquetado"]

# ---- POSITIVOS de dominio, slug a slug, tras leer las 295 fichas ----
POS = {
"DATEX": ["MobilithekDE/AFIR-DATEX-II-Recharging-Profil","cdvcz/datex2","osoc16/datex2-linker",
  "osoc16/datex2-linker-api","OpenTransport/linked-datex2","osoc16/mobylink","Artens/datex2xml",
  "DATEX-II-EU/DatexII","SaturnEclipseUK/DATEXIIToolkitJava","datex2-tools/datex2-publications-issues",
  "datex2-tools/datex2-xml2json","MikiDi/MIV2DATEXII","vegvesen/datex-client",
  "esri-es/datex2-geojson-converter"],
"IFOPT": ["TrainyApp/germany-stations","Jugendhackt/APTR-Elescore-IFOPTifier"],
"HAFAS": ["schildbach/public-transport-enabler","public-transport/hafas-client",
  "vas3k/home-assistant-berlin-transport","public-transport/db-hafas","matsim-org/pt2matsim",
  "FahrplanDatenGarten/pyhafas","OpenTransitHub/Trainboard-App","deg0nz/MMM-PublicTransportBerlin",
  "mphasize/vbb-hafas-docs","raywo/MMM-PublicTransportHafas","public-transport/vbb-hafas",
  "hemulens/Public-Transport-Monitor-Berlin","akloeckner/hacs-hafas","public-transport/hafas-rest-api",
  "derhuerst/oebb-hafas","derf/Travel-Status-DE-HAFAS","FahrplanDatenGarten/FahrplanDatenGarten",
  "silviokennecke/ha-public-transport-connection-card","ArduinoHannover/DBAPI",
  "derhuerst/hafas-gtfs-rt-feed","derhuerst/db-hafas-stations","nocontent06/oebb.transport.rest",
  "public-transport/bvg-hafas","skinkie/hafasreader","gaudes/ioBroker.fahrplan",
  "public-transport/cached-hafas-client","crwntec/db-live-monitor",
  "KristjanESPERANTO/MMM-PublicTransportHub","public-transport/nahsh-hafas",
  "traines-source/db-hafas-gtfs-stops-mapping"],
"ATPCO": ["daedrics/atpco-api-sdk","PinedaMB/json-ATPCO-codes","lkbarcelos/atpco_glossary_scraping"],
"AIDX":  ["Zubia12/aidx-xml-to-json-converter"],
"TOMP":  ["TOMP-WG/TOMP-API"],
"HTNG":  ["HTNG/htng-express","justingarrick/htng-property-2009b-guestselfservice",
  "HTNG/Lightweight-Messaging","HTNG/OpenAPI"],
"MDS":   ["openmobilityfoundation/mobility-data-specification","transitland/transitland-atlas"],
"VDV":   ["user4223/ticket-decoder","VDVde/TRIAS","VDVde/VDV301","CatoLynx/pyIBISv2",
  "OneBusAway/onebusaway-vdv-modules","VDVde/VDV463","iUltimateLP/ArduinoIBIS",
  "OpenDataVBB/vdv-453-client","RWTH-i5-IDSG/ticketserver","laidig/vdv-453-doc",
  "OpenDataVBB/gtfs-rt-feed","geops/vdv2pg","OPENER-next/osm2vdv462","VDVde/VDV-435-IoM",
  "UlmApi/freeVDV421","derhuerst/vdv-451-reader","sebastianknopf/vdv736gtfsrt",
  "prazska-integrovana-doprava/VDV301CZ"],
"ONE Record": [],   # ver ADYACENTE_CARGA abajo: la regla heredada manda
}
# 🔴 LA LLAMADA DE REGLA QUE DECIDE `ONE Record`, declarada en vez de escondida:
# la regla heredada define POSITIVO como "artefacto, norma o proceso de VIAJE o de TRANSPORTE DE
# PASAJEROS" y clasifica como ADYACENTE el "EDI generico de LOGISTICA". ONE Record es la norma de
# datos de CARGA AEREA de IATA: es carga, no pasajero => ADYACENTE, no positivo.
ADYACENTE_CARGA = ["IATA-Cargo/ONE-Record","IATA-Cargo/one-record-server-java",
  "riege/one-record-converter","ddoeppner/awesome-one-record",
  "digital-cargo/good-practice-shipment-tracking","ddoeppner/one-record-server-first-steps",
  "IATA-Cargo/one-record-first-steps","IATA-Cargo/ONE-Record-Adoption",
  "DrPhilippBillion/1R_ShipmentTracking","riege/one-record-ontologymodel",
  "La-French-Team/ONE-Record-Hackathon-2020",
  "DrPhilippBillion/Co2-Transparency-in-ONE-Record_for_2023_Hackathon",
  "IATA-Cargo/one-record-demonstrator","ddoeppner/one-record-python",
  "CAUC-ONERecord-Laboratory/AWBPage-ONERecord","DrPhilippBillion/Checks-in-ONE-Record",
  "Jiahong-Que-9527/Recordchat"]
# SIN EVIDENCIA (nombre compatible, SIN descripcion, 0-1 estrellas) => NO suma como positivo
SIN_EVIDENCIA = ["polachok/atpco-types","eajay1111/atpco-knowledge-base","Lisitcyn/atpco_editor",
  "allanchappelear/atpco","zcxi007/atpco_training","pbezant/atpco-uxe-technical-assessment",
  "sbarale/datexplorerconfig"]

CRUDO = json.load(open("compose/pasada114_agujas10_crudo.json", encoding="utf-8"))
por_aguja, tot_pos, tot_fichas, tot_ady, tot_se = {}, 0, 0, 0, 0
for aguja, v in CRUDO["por_termino"].items():
    slugs = [f["slug"] for f in v["fichas"]]
    pos = [s for s in slugs if s in POS.get(aguja, [])]
    ady = [s for s in slugs if s in ADYACENTE_CARGA]
    se  = [s for s in slugs if s in SIN_EVIDENCIA]
    n = len(slugs)
    # obligacion 141: toda etiqueta debe corresponder a una ficha REALMENTE devuelta
    faltan = [s for s in POS.get(aguja, []) if s not in slugs]
    assert not faltan, f"{aguja}: etiquete positivos que la aguja no devolvio: {faltan}"
    por_aguja[aguja] = {"n": n, "positivos": len(pos),
        "precision": round(len(pos)/n, 4) if n else 0.0,
        "total_count": v["total_count"], "largo": len(aguja),
        "adyacentes": len(ady), "sin_evidencia": len(se),
        "CAPTA": (len(pos)/n > 0.50) if n else False,
        "slugs_positivos": pos}
    tot_pos += len(pos); tot_fichas += n; tot_ady += len(ady); tot_se += len(se)

out = {"regla_de_etiquetado": REGLA,
 "llamada_de_regla_ONE_Record": "ONE Record es CARGA AEREA (IATA). La regla heredada clasifica la "
   "logistica como ADYACENTE y reserva POSITIVO para viaje/transporte de PASAJEROS. Se aplica la "
   "regla heredada: 17 fichas ADYACENTES, 0 positivos. 🔴 SENSIBILIDAD DECLARADA: contando la carga "
   "como positivo, ONE Record daria 17/30 = 0,5667 y CAPTARIA; es la UNICA etiqueta de esta pasada "
   "que cambia un veredicto, y se publica en vez de esconderse.",
 "fichas": tot_fichas, "positivos": tot_pos, "adyacentes_total": tot_ady,
 "sin_evidencia_total": tot_se, "por_aguja": por_aguja}
json.dump(out, open("compose/pasada114_etiquetas.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{'aguja':<13}{'n':>4}{'tc':>8}{'largo':>7}{'pos':>5}{'prec':>8}{'ady':>5}{'s/ev':>6}  CAPTA")
for a,v in por_aguja.items():
    print(f"{a:<13}{v['n']:>4}{v['total_count']:>8}{v['largo']:>7}{v['positivos']:>5}"
          f"{v['precision']:>8}{v['adyacentes']:>5}{v['sin_evidencia']:>6}  {'SI' if v['CAPTA'] else 'no'}")
print(f"\nfichas={tot_fichas}  positivos={tot_pos}  adyacentes={tot_ady}  sin_evidencia={tot_se}")
print(f"CAPTAN: {[a for a,v in por_aguja.items() if v['CAPTA']]}")
