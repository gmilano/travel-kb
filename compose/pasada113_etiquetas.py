#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ETIQUETAS de la pasada 113, escritas LEYENDO las 358 fichas una por una (obligacion 135: NO
las escribe el instrumento que luego se juzga). CERO RED: solo lee el crudo ya descargado.

REGLA DE ETIQUETADO, declarada ANTES de aplicarla:
 - POSITIVO de dominio = el repositorio trata un artefacto, norma o proceso de VIAJE o de
   TRANSPORTE DE PASAJEROS (documento de viaje, tarjeta de embarque, reserva, itinerario,
   alojamiento, horario, tarifa, distribucion).
 - ADYACENTE = infraestructura que la capa base usa pero que no es de viaje (geo, pago, cripto,
   EDI generico de logistica o sanidad). Se cuenta aparte y NO suma como positivo (criterio de la
   111 con `uber/h3` y de la 112 con `maplibre`).
 - DIFICIL = negativo que comparte el token con el dominio (homonimia), no basura trivial.
 - 🔴 SIN EVIDENCIA = nombre del repositorio compatible con el dominio pero SIN descripcion y con
   0-1 estrellas. **NO se cuenta como positivo.** Un hueco informado es informacion; suponerlo
   positivo seria exactamente el padding que esta KB persigue.
"""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

POS = {
 # ---------------- agujas LIMPIAS (denominador de `113-P1`) ----------------
 "EDIFACT": ["EdiFabric/edifabric-examples-edifact",   # ejemplos IATA PNRGOV
             "AmadeusITGroup/Edison"],                 # parser EDIFACT publicado por un GDS
 "OSDM": ["UnionInternationalCheminsdeFer/OSDM", "UnionInternationalCheminsdeFer/OSDM-demo-app",
          "UnionInternationalCheminsdeFer/OSDM-testing", "UnionInternationalCheminsdeFer/OSDM-Converter",
          "mainmatter/reStations", "MENTZSchweiz/ojp-osdm-calculator"],
 "SSIM": [],   # 30 de 30 son structural similarity index: metrica de calidad de imagen
 "VDS":  [],   # 30 de 30 son VPS/VDS hosting, VDSR super-resolution y osciloscopios OWON
 "SSM":  [],   # 30 de 30 son Spring+SpringMVC+MyBatis, Mamba state-space models y AWS SSM
 "PADIS": ["EdiFabric/edifabric-examples-edifact", "adamf/jetway"],
 "OpenTravel": ["opentraveldata/opentraveldata", "OpenTravel/OTM-DE", "tansuluu/Opentravel",
   "OpenTravel/opentravel-specifications", "mihira/opentravel-xml-api", "iZiTTMarvin/OpenTravelQA",
   "davispeixoto/PHP-OTA", "opentraveldata/python-opentraveldata",
   "andya901/generic-ota-hotel-api-service", "marcplouhinec/opentravelmate-extensions",
   "tuananh/opentravel", "marcplouhinec/opentravelmate", "Price-Win/pricewin-skills-hub",
   "opentravelapp-xx/opentravel", "OpenTravel/OTA-Publication-Site", "tuukka/opentraveltime",
   "Opentours/opentravel-php", "api-evangelist/opentravel-alliance", "trep/opentraveldata-wrapper",
   "IamWarlock/opentravel-crm", "OpenTravel-Forum-2016/otaforum-tooling",
   "hoseinipeyrov/Online-Travel-Agent", "OhadNethanel/OpenTravel-AI-Application"],
 "CIN":  [],   # 30 de 30 son cinema/cinnamon/Cinder: el token casa como PREFIJO, no como palabra
 # ---------------- agujas CONTAMINADAS (sombra, NO puntuan: `112-D4`) ----------------
 "GBFS": ["MobilityData/gbfs", "motis-project/motis", "transitland/transitland-atlas",
   "mtransitapps/mtransit-for-android", "cascadiacollections/citibike",
   "MaxHalford/bike-sharing-history", "simonpcouch/gbfs", "MobilityData/mobility-feed-api",
   "MobilityData/gbfs-json-schema", "MobilityData/gbfs-validator",
   "transitland/distributed-mobility-feed-registry", "sargunv/mobility-data-kt",
   "gcaguilar/bizidashboard"],
 "NDC": ["TelivityAI/otaip"],
 "NeTEx": ["TransmodelEcosystem/NeTEx", "motis-project/motis", "hove-io/transit_model",
   "public-transport/european-transport-feeds", "dbinfrago/openstation-docs",
   "etalab/transport-profil-netex-fr", "entur/tiamat", "entur/netex-java-model",
   "entur/profile-examples", "enroute-mobi/chouette-core", "entur/netex-gtfs-converter-java",
   "oeg-upm/transmodel-ontology", "TransmodelEcosystem/NeTEx-Profile-EPIP"],
 "TransXChange": ["bustimes/bustimes.org", "itsleeds/UK2GTFS", "planarnetwork/transxchange2gtfs",
   "danbillingsley/TransXChange2GTFS", "HTenkanen/transx2gtfs", "swlines/TransXChange-Reader",
   "bustimes/transxchange-parser", "bristol-bus-bot/bristolbusbot", "ciaranmccormick/pytxc",
   "Transporter-Project/transxchange-to-gtfs", "ruaridhw/london-tube", "ciaranmccormick/transidate",
   "schurch/ferry-timetable-parser", "sitistas/bus_arrivals_application",
   "stev-0/TransXChange2GTFS", "Hillbert/transxchangeR", "georgejkaye/transxchange",
   "mem48/TransXchangeExamples", "aclong/download-transxchange-data",
   "pichustan3003/TransXchange-Parser", "vbfg1973/TransXChange-AnimatedTimetables",
   "JakeDickson/bodsParser", "SmartCambridge/operating_profile",
   "aclong/docker_for_transx_to_gtfs_conversion", "RhinogStudio/txc-suite",
   "aclong/transx_to_linebyline", "smalltown2kt/dft_bods_timetablexml", "chilapilli/bussin"],
}
# negativos DIFICILES: comparten el token y NO son de viaje (homonimia, obligaciones 132/134)
DIFICIL = {
 "EDIFACT": ["jf-tech/omniparser","indice-co/EDI.Net","php-edifact/edifact","nerdocs/pydifact",
             "xlate/staedi","ConnectingEurope/eInvoicing-EN16931","kdar/health"],
 "OSDM": ["pcm720/OSDMenu","JayKumarr/OSDM","yqx7150/OSDM","nahom-d54/osdm",
          "Multimodal-Intelligence-Lab-MIL/OSDMamba","cofl/Cofl.OSDManagement"],
 "SSIM": ["chaofengc/IQA-PyTorch","Po-Hsun-Su/pytorch-ssim","VainF/pytorch-msssim",
          "kornelski/dssim","jterrace/pyssim","obartra/ssim","cloudinary/ssimulacra2"],
 "VDS": ["florentbr/OWON-VDS1022","twtygqyy/pytorch-vdsr","oVirt/vdsm","hurryman2212/vds",
         "Lornatang/VDSR-PyTorch","dotnetrdf/vds-common","saulpw/vdsql"],
 "SSM": ["state-spaces/mamba","johnma2006/mamba-minimal","liyifeng1994/ssm","crossoverJie/SSM",
         "aws/amazon-ssm-agent","ZHENFENG13/ssm-demo"],
 "PADIS": ["karnovnik/PADI-Logbook-exporter","clickdimension/scubacalc","henryjuho/hjDivePlan",
           "dungnotnull/Scuba-Diving-Technique-Safety-Advisor-agent-skill",
           "vimal-isi-edu/PADISI_USC_Dataset","SWittouck/PADIS","jasonhu4/PaDIS"],
 "OpenTravel": ["thornveil-ai/opentraveler"],     # STEP-to-ERP de fabricacion: homonimo exacto
 "CIN": ["Leonxlnx/cinetic","makecindy/cindy","linuxmint/cinnamon","cinder/Cinder",
         "cinnyapp/cinny","cinemagoer/cinemagoer","Unity-Technologies/com.unity.cinemachine"],
 "GBFS": ["Sagisawa/GBF-Accelerator","awayz/gbf-counter","Masuzu/ZooeyBot","MizaGBF/GBFAL",
          "zhaohaojie1998/Path-Planning","hassanzadehmahdi/Romanian-problem-using-Astar-and-GBFS",
          "ncclab-sustech/GBFs","Songyosk/GBFS4MPPML","osvamsi/TurtleBot_PathPlanning"],
 "NDC": ["pmem/ndctl","czq142857/NDC","loco-3d/ndcurves","SteveSandersonMS/presentation-2019-06-NDCOslo",
         "fabkury/ndc_map","hasura/ndc-postgres","hasura/ndc-spec","timgabets/electron-atm"],
 "NeTEx": ["Pennyw0rth/NetExec","Pennyw0rth/NetExec-Lab","rodneyviana/netext","mahrz24/netext",
           "mrdoob/netex","seriotonctf/NetExec-Cheatsheet","mpgn/NetExec-mcp"],
 "TransXChange": [],
}
# SIN EVIDENCIA: nombre compatible, sin descripcion, 0-1 estrellas => NO cuenta como positivo
SIN_EVIDENCIA = {"OpenTravel": ["CkScarpo/desafio-opentravel","ngan2906hp/Opentravel","t3rrey/opentravel",
                                "mfariasduoc/opentravel","notsolanze/OpenTravel"]}

cru = json.load(open("compose/pasada113_agujas12_crudo.json", encoding="utf-8"))
LIMPIAS = cru["limpias"]; SOMBRA = cru["contaminadas_fuera_del_denominador"]
res, total_f, total_p = {}, 0, 0
for t, v in cru["por_termino"].items():
    fichas = {f["slug"] for f in v["fichas"]}
    pos = [s for s in POS.get(t, []) if s in fichas]
    huerfanos = [s for s in POS.get(t, []) if s not in fichas]
    assert not huerfanos, f"ABORTA: etiqueta POSITIVA de `{t}` que no esta en sus fichas: {huerfanos}"
    n = len(fichas)
    res[t] = {"n": n, "positivos": len(pos), "precision": round(len(pos)/n, 4) if n else 0.0,
              "total_count": v["total_count"], "largo": len(t),
              "clase_a_priori": "FORMATO" if t in ("NeTEx","TransXChange","EDIFACT","GBFS","OSDM",
                                                   "SSIM","VDS","SSM") else "PROGRAMA",
              "dificiles": len(DIFICIL.get(t, [])), "sin_evidencia": len(SIN_EVIDENCIA.get(t, [])),
              "grupo": "LIMPIA" if t in LIMPIAS else "SOMBRA", "slugs_positivos": pos}
    total_f += n; total_p += len(pos)

print(f"=== {total_f} fichas etiquetadas, {total_p} positivos de dominio ({total_p/total_f:.1%})\n")
cab = f"{'aguja':<14}{'grupo':<8}{'clase':<10}{'largo':>6}{'total_count':>13}{'n':>5}{'pos':>5}{'precision':>11}  >50%"
print(cab); print("-"*len(cab))
for t, r in sorted(res.items(), key=lambda kv: -kv[1]["precision"]):
    print(f"{t:<14}{r['grupo']:<8}{r['clase_a_priori']:<10}{r['largo']:>6}{r['total_count']:>13}"
          f"{r['n']:>5}{r['positivos']:>5}{r['precision']:>11.4f}  {'SI' if r['precision']>0.5 else 'no'}")
json.dump({"regla_de_etiquetado": __doc__, "por_aguja": res, "fichas": total_f,
           "positivos": total_p, "dificiles_total": sum(len(v) for v in DIFICIL.values()),
           "sin_evidencia_total": sum(len(v) for v in SIN_EVIDENCIA.values())},
          open("compose/pasada113_etiquetas.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
