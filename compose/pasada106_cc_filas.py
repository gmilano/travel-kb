#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`106-D6` 🥇🥇 + VEREDICTO FINAL de `106-P1b`. CERO RED: se lee LA FILA PUBLICADA.

🔴 `106-D6` -- LIGUE LA ETIQUETA CC AL SLUG POR CO-OCURRENCIA EN LA LINEA, Y ESO NO ES UNA
   LIGADURA. Al abrir las 17 filas que mi instrumento marco, **13 de ellas ya eran CORRECTAS**
   y mas precisas que mi lector: publican DOS licencias en una linea -- **codigo Y datos** --
   y yo ate la del dato al repositorio.
       `benct/iata-utils`      -> «**MIT** ... vendoriza `optd_por_public.csv`, que es CC-BY-4.0»
       `RHerAle/SkiNav`        -> «AGPL-3.0 (34.523 B) + **datos** CC-BY-SA-4.0»
       `open-meteo/open-meteo` -> «AGPL-3.0 (insignia) ... el deber de CC BY se mantiene sobre
                                   el **dato de origen**»
       `swlines/CIFReader`     -> «DOBLE, EN UN SOLO FICHERO: GPL v3 salvo dos CSV -> CC BY-SA»
   🔑 **Y la sentencia estaba escrita, en mayusculas, por la pasada ANTERIOR, en
   `compose/patterns.md` (`Patron 155`): «UNA FILA DE ESTA KB NO ES UN REGISTRO».** La lei
   antes de construir el instrumento y lo construi suponiendo UNA licencia por linea.
   Familia exacta de `105-D3` (ligar por POSICION), `104-D2` y `89-D7` de retail.

VEREDICTO POR FILA: cada slug marcado se re-juzga ABRIENDO SU LINEA. Tres salidas:
   KB_CORRECTA      -- la fila ya decia lo correcto; el fallo es del instrumento.
   ERROR_REAL       -- la fila afirma una familia que los bytes contradicen. ESTO es el hallazgo.
   APORTE           -- la fila no se equivoca pero los bytes anyaden algo que no consta.
"""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = json.load(open("compose/pasada106_cc_auditado.json", encoding="utf-8"))

# Veredicto asignado LEYENDO la linea publicada, una a una. El motivo queda escrito.
V = {
 "0lucamarangon-qhse/green-claims-it": ("KB_CORRECTA",
   "la fila ya publica «DOBLE: MIT (scripts/) + CC BY 4.0 (todo lo demas)»; mi lector solo "
   "abrio main/LICENSE"),
 "MobilityData/mobility-database-catalogs": ("ERROR_REAL",
   "la fila afirma CC0-1.0 y los bytes de main/LICENSE son Apache-2.0, 11.357 B, 58d1e17ffe51"),
 "Mrwwwwwwww/PetWaymark": ("KB_CORRECTA",
   "la fila ya publica «Apache-2.0 codigo + CC-BY-4.0 datos» con LAS DOS huellas"),
 "RHerAle/SkiNav": ("KB_CORRECTA", "la fila ya publica «AGPL-3.0 + datos CC-BY-SA-4.0»"),
 "benct/iata-utils": ("KB_CORRECTA",
   "la fila publica MIT; el CC-BY-4.0 de la linea es del CSV VENDORIZADO, y lo dice"),
 "gtfs-zone/gtfs-zone-feed-list": ("APORTE",
   "la fila describe un LICENSES/CC-BY-4.0.txt sin ruta; los bytes anyaden que "
   "main/LICENSE.txt es AGPL-3.0, 34.523 B, 0d96a4ff68ad"),
 "legalize-dev/legalize-eu": ("KB_CORRECTA",
   "la fila ya reparte en tres: pipeline MIT, editorial CC BY 4.0, metadatos CC0 1.0"),
 "open-meteo/open-meteo": ("KB_CORRECTA",
   "la fila publica AGPL-3.0; el CC BY de la linea es del DATO DE ORIGEN, y lo dice"),
 "swlines/CIFReader": ("KB_CORRECTA",
   "la fila ya publica el doble reparto DENTRO de un solo fichero LICENCE de 32.607 B"),
 "ApertureLabsLtd/RFIDler": ("KB_CORRECTA",
   "la fila ya publica «COPYING 776 B = tabla de ruteo a 3 licencias»; es el modo 18.o, "
   "ya documentado, no un hallazgo nuevo"),
 "HL7/davinci-pas": ("KB_CORRECTA",
   "la fila ya publica CC0 en 167 B y que GitHub dice NOASSERTION y se equivoca"),
 "HL7/fhir-ips": ("KB_CORRECTA",
   "la fila ya publica CC0 en 167 B «que NOMBRA la licencia en prosa», modo 43.o"),
 "YONHKAN11/child-abduction-family-law-research": ("KB_CORRECTA",
   "la fila ya publica «CC0 1.0 en 7 bytes (sin texto de cesion)»"),
 "baturin/wikivoyage-listings": ("KB_CORRECTA",
   "la fila ya publica «GPL + CC BY-SA, aviso a medida 1.291 B»"),
 "eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework": ("KB_CORRECTA",
   "la fila ya publica «CC BY 4.0 (LICENCE, 249B)», grafia britanica incluida"),
 "mak4lab/aphis-pet-travel-data": ("ERROR_REAL",
   "la fila afirma «CC-BY (Creative Commons), 7.048 B, a2010f343487» y los bytes son CC0. "
   "🔑 7.048 B es el TAMANYO CANONICO de CC0, medido otras CUATRO veces en este mismo "
   "barrido (uscensusbureau, usdot-jpo-ode/wzdx, vacationrentalprotocol, vradarserver): "
   "la propia guardia de tamanyo de esta KB lo habria cazado"),
 "not-a-bank/open-banking-tracker-data": ("KB_CORRECTA",
   "la fila ya publica «CC BY-NC-SA 4.0» y lo marca INUTILIZABLE en entregable de cliente"),
}
marcados = [r["slug"] for k in ("CAMBIO_REAL", "SIN_FAMILIA_LEGIBLE", "ESPECIFICACION")
            for r in A["detalle"][k]]
assert set(marcados) == set(V), set(marcados) ^ set(V)
cnt = {}
for s in marcados: cnt.setdefault(V[s][0], []).append(s)
legibles = A["106-P1b_RE-PUNTUADA"]["legibles"]
err = cnt.get("ERROR_REAL", [])
print(f"=== VEREDICTO POR FILA de los {len(marcados)} slugs marcados (se abrio CADA linea)")
for k in ("KB_CORRECTA", "APORTE", "ERROR_REAL"):
    print(f"    {k:<14} {len(cnt.get(k, []))}")
for k in ("ERROR_REAL", "APORTE", "KB_CORRECTA"):
    print(f"\n--- {k} ---")
    for s in sorted(cnt.get(k, [])): print(f"  {'🔴' if k=='ERROR_REAL' else '·'} {s}\n      {V[s][1]}")
tasa = len(err) / legibles
print(f"\n{'='*72}")
print(f"=== `106-P1b` VEREDICTO FINAL (bar sellado >= 0,33)")
print(f"    instrumento roto ..... 23/{legibles} = 0,3433   decia ACIERTO")
print(f"    tras `106-D5` ........ 9/{legibles} = 0,1343    REFUTADA")
print(f"    tras `106-D6` ........ {len(err)}/{legibles} = {tasa:.4f}    REFUTADA POR UN ORDEN DE MAGNITUD")
print(f"\n🔑 LA NOMINACION QUE TRES PASADAS RANKEARON 🥇🥇🥇 MIDE **{len(err)} DE {legibles}**.")
print(f"🔑 De las {len(marcados)} filas que mi instrumento acuso, **{len(cnt.get('KB_CORRECTA',[]))} YA ERAN")
print(f"   CORRECTAS y mas precisas que mi lector.** El corpus estaba MEJOR de lo que la")
print(f"   nominacion suponia y el instrumento PEOR de lo que yo supuse.")
json.dump({"veredicto_por_fila": {s: {"clase": V[s][0], "motivo": V[s][1]} for s in V},
           "recuento": {k: len(v) for k, v in cnt.items()},
           "106-P1b_FINAL": {"bar": ">= 0,33", "errores_reales": len(err),
                             "legibles": legibles, "tasa": round(tasa, 4),
                             "estado": "REFUTADA", "errores": err,
                             "cadena_de_correcciones": ["0,3433 instrumento roto",
                                                        "0,1343 tras 106-D5",
                                                        f"{tasa:.4f} tras 106-D6"]}},
          open("compose/pasada106_cc_filas.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada106_cc_filas.json")
