#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ETIQUETAS de la pasada 115, escritas LEYENDO las 252 fichas una por una.
Obligacion 135: NO las escribe el instrumento que luego se juzga. CERO RED.
La REGLA DE ETIQUETADO es la HEREDADA de la 113/114, palabra por palabra -- si cambiara,
la comparacion fuera de muestra con la 114 no significaria nada (obligacion 138)."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

REGLA = """REGLA DE ETIQUETADO, HEREDADA de la 113/114 sin cambiar una palabra:
 - POSITIVO de dominio = el repositorio trata un artefacto, norma o proceso de VIAJE o de
   TRANSPORTE DE PASAJEROS (documento de viaje, tarjeta de embarque, reserva, itinerario,
   alojamiento, horario, tarifa, distribucion).
 - ADYACENTE = infraestructura que la capa base usa pero que no es de viaje (geo, pago, cripto,
   EDI generico de logistica o sanidad). Se cuenta aparte y NO suma como positivo.
 - DIFICIL = negativo que comparte el token con el dominio (homonimia), no basura trivial.
 - SIN EVIDENCIA = nombre compatible con el dominio pero SIN descripcion y con 0-1 estrellas.
   NO se cuenta como positivo."""

# slugs POSITIVOS, leidos uno por uno del crudo. Lo que no esta aqui no es positivo.
POS = {
 "GTFS": ["MobilityData/awesome-transit","MobilityData/gtfs","public-transport/transitous",
          "google/transitfeed","motis-project/motis","BlinkTagInc/node-gtfs","hove-io/navitia",
          "MobilityData/gtfs-realtime-bindings","MobilityData/gtfs-validator","conveyal/r5",
          "mapnificent/mapnificent","ad-freiburg/pfaedle","UDST/urbanaccess","ipea/r5r",
          "OneBusAway/onebusaway-application-modules","BlinkTagInc/gtfs-to-html","kuanb/peartree",
          "transitland/transitland-atlas","Esri/public-transit-tools","econaxis/time2reach",
          "remix/partridge","OpenTransitTools/gtfsdb"],
 "AIXM": [],
 "FIXM": [],
 "OCPI": [],
 "ITxPT": ["ITxPT/S03","keolis-metropole-orleans/ITxPT","LMontalbano/Tests_Services_ITxPT",
           "RuterNo/ota-schemas","atoropov/itxpt_avms_server","Bradley-Akers-vontas/ITxPT",
           "A-Fromell-Private/itxpt-free","NiklasBroden/itxpt-docs-comments",
           "LassiHeikkila/xstatusParsing"],
 "SIRI": ["motis-project/motis"],
 "ACRIS": ["ACIWorld/ACRIS_Seamless_Travel","ACIWorld/ACRIS","smart-data-models/dataModel.ACRIS"],
 "ARINC": [],
 "OAG": [],
 "TAP TSI": ["Matdata-eu/slides-telematics-xsd-source-issues"],
}
ADY = {"AIXM": 29, "OCPI": 30, "ARINC": 26, "FIXM": 0, "GTFS": 0, "ITxPT": 0,
       "SIRI": 0, "ACRIS": 0, "OAG": 0, "TAP TSI": 0}
SINEV = {"ITxPT": 1, "GTFS": 0, "AIXM": 1, "FIXM": 0, "OCPI": 0, "SIRI": 0,
         "ACRIS": 0, "ARINC": 4, "OAG": 0, "TAP TSI": 0}

LLAMADAS = {
 "AIXM": ("AIXM es INFORMACION AERONAUTICA (espacio aereo, radioayudas, aerodromos), no un "
   "artefacto de viaje de pasajeros. La regla HEREDADA clasifica la infraestructura como ADYACENTE "
   "y reserva POSITIVO para documento/reserva/itinerario/horario/tarifa/distribucion -- es la MISMA "
   "llamada que la 114 hizo con `ONE Record` (carga aerea) y se hace en la MISMA direccion. "
   "🔴 SENSIBILIDAD DECLARADA: contando la infraestructura aeronautica como positivo, AIXM daria "
   "29/30 = 0,967 y CAPTARIA, y `115-P1a` subiria la regla a 9 de 10."),
 "OCPI": ("OCPI es itinerancia de RECARGA ELECTRICA. Es el vertical de energia/automocion, que en "
   "esta rotacion tiene KB PROPIA (`energy`, `automotive`). ADYACENTE por la regla heredada. "
   "🔴 SENSIBILIDAD: contandolo positivo, OCPI daria 30/30 y CAPTARIA."),
 "ARINC": ("ARINC 429/424/653 es AVIONICA (bus de datos, base de navegacion, particionado RTOS). "
   "ADYACENTE por la regla heredada. 🔴 SENSIBILIDAD: contando la avionica como positivo, ARINC "
   "daria 26/30 = 0,867 y CAPTARIA -- pero la regla predecia `no` para ARINC, asi que contarlo "
   "positivo EMPEORA la regla en vez de mejorarla."),
 "TAP TSI": ("🔴 ESTRATO CASI VACIO: total_count=2, devueltos=2. Una precision sobre 2 NO es una "
   "precision sobre 30 (`Patron 193`): se publica con su denominador a la vista y NO se promueve a "
   "clase. El unico positivo es la baraja de ERA sobre los esquemas TAF/TAP TSI."),
 "ITxPT": ("total_count=10, devueltos=10: el estrato ENTERO cabe en la sonda. Precision 9/10 sobre "
   "un denominador de 10, declarado."),
}

crudo = json.load(open("compose/pasada115_agujas10_crudo.json", encoding="utf-8"))["por_termino"]
por_aguja, tot_f, tot_p = {}, 0, 0
for t, v in crudo.items():
    n = len(v["fichas"]); slugs = {f["slug"] for f in v["fichas"]}
    faltan = [s for s in POS[t] if s not in slugs]
    assert not faltan, f"{t}: etiquete positivos que NO estan en el crudo: {faltan}"
    p = len(POS[t])
    assert p + ADY[t] + SINEV[t] <= n, f"{t}: {p}+{ADY[t]}+{SINEV[t]} > {n} fichas"
    por_aguja[t] = {"n": n, "positivos": p, "precision": round(p/n, 4) if n else None,
                    "total_count": v["total_count"], "largo": len(t), "adyacentes": ADY[t],
                    "sin_evidencia": SINEV[t], "CAPTA": (p/n > 0.50) if n else False,
                    "slugs_positivos": POS[t]}
    if t in LLAMADAS: por_aguja[t]["llamada_de_regla"] = LLAMADAS[t]
    tot_f += n; tot_p += p

out = {"regla_de_etiquetado": REGLA, "fichas": tot_f, "positivos": tot_p,
       "adyacentes_total": sum(ADY.values()), "sin_evidencia_total": sum(SINEV.values()),
       "por_aguja": por_aguja,
       "captan": sorted(t for t,v in por_aguja.items() if v["CAPTA"])}
json.dump(out, open("compose/pasada115_etiquetas.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"fichas={tot_f} positivos={tot_p} adyacentes={sum(ADY.values())} sin_evidencia={sum(SINEV.values())}")
for t,v in por_aguja.items():
    print(f"  {t:<9} n={v['n']:>2} pos={v['positivos']:>2} prec={v['precision']:<7} "
          f"tc={str(v['total_count']):<6} largo={v['largo']} ady={v['adyacentes']:>2} "
          f"sinev={v['sin_evidencia']} CAPTA={v['CAPTA']}")
print(f"\nCAPTAN: {out['captan']}  ({len(out['captan'])} de 10)")
