#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`115-P1` CONTROL DEL OPERADOR (obligacion 140) + DISJUNCION (138) + RECUENTOS (141).
Se ejecuta ANTES de descargar una sola ficha nueva.
CERO RED salvo la verificacion de EXISTENCIA DE CUENTA, que el sobre declara que exige consulta.
108-D2: los crudos de la 111/112/113/114 se LEEN, no se reescriben."""
import json, os, subprocess, time

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

AGUJAS = ["GTFS","AIXM","FIXM","OCPI","ITxPT","SIRI","ACRIS","ARINC","OAG","TAP TSI"]
# columna SELLADA a priori en el sobre: cuenta nombrada o None
CUENTA_A_PRIORI = {"GTFS":"MobilityData","AIXM":"aixm","FIXM":"FIXM","OCPI":"ocpi",
                   "ITxPT":"ITxPT","SIRI":None,"ACRIS":None,"ARINC":None,
                   "OAG":None,"TAP TSI":None}
REGLA_A_PRIORI = {a:(CUENTA_A_PRIORI[a] is not None) for a in AGUJAS}

# ---------- 1. DISJUNCION, re-derivada de los artefactos (116), no tecleada ----------
# 🔴 los cuatro crudos NO comparten esquema (111 usa `agujas`, 112/113/114 usan
# `por_termino`). Obligacion 141: se imprime POR FICHERO la clave usada y el cardinal
# leido, porque un lector que devolviera 0 por no encontrar su clave pareceria disjuncion.
pasadas, proc, lectura = set(), {}, {}
for f in ["compose/pasada111_agujas14_crudo.json","compose/pasada112_agujas8_crudo.json",
          "compose/pasada113_agujas12_crudo.json","compose/pasada114_agujas10_crudo.json"]:
    d = json.load(open(f, encoding="utf-8"))
    clave = "por_termino" if "por_termino" in d else "agujas"
    ks = list(d[clave]) if isinstance(d[clave], (dict, list)) else []
    assert ks, f"{f}: clave `{clave}` vacia -- un 0 aqui pareceria disjuncion"
    lectura[f] = {"clave": clave, "cardinal": len(ks)}
    for a in ks:
        pasadas.add(a.lower()); proc.setdefault(a.lower(), f)
for f, v in lectura.items():
    print(f"  leido {f.split('/')[-1]:<34} clave=`{v['clave']}`  cardinal={v['cardinal']}")
inter = sorted({a.lower() for a in AGUJAS} & pasadas)
print("="*104)
print("DISJUNCION (138 + mitad barata de la 140), ANTES de descargar nada:")
print(f"  agujas ya sondeadas, RE-DERIVADAS de 4 crudos : {len(pasadas)}")
print(f"  agujas nuevas de esta pasada                  : {len(AGUJAS)}")
print(f"  CARDINAL DE LA INTERSECCION                   : {len(inter)}  {inter or '(vacia)'}")
print(f"  conjunto leido: {sorted(pasadas)}")
print(f"  🔴 GTFS no es GBFS: 'gbfs' in pasadas={'gbfs' in pasadas} / 'gtfs' in pasadas={'gtfs' in pasadas}")
print(f"  🔴 OCPI no es OJP ni OTA: 'ota' in pasadas={'ota' in pasadas} / 'ocpi' in pasadas={'ocpi' in pasadas}")
assert not inter, f"SOLAPE: {inter} sale del denominador ANTES de medir"
print("="*104)

# ---------- 2. CONTROL DEL OPERADOR sobre etiquetas AJENAS (135) ----------
et114 = json.load(open("compose/pasada114_etiquetas.json", encoding="utf-8"))["por_aguja"]
et113 = json.load(open("compose/pasada113_etiquetas.json", encoding="utf-8"))["por_aguja"]
captan_114 = sorted(a for a,v in et114.items() if v["CAPTA"])
print("CONTROL POSITIVO (89-D2 de retail): reproducir las etiquetas de la 114 leyendo SU crudo")
print(f"  captan segun el artefacto : {captan_114}")
assert captan_114 == ["HAFAS","VDV"], f"no reproduzco las etiquetas de la 114: {captan_114}"
print("  ⇒ CONTROL POSITIVO PASA (HAFAS y VDV captan, las otras ocho no)\n")

# la regla aplicada a las 10 agujas YA ETIQUETADAS de la 114 (cuentas nombradas a priori)
CUENTA_114 = {"ONE Record":"IATA-Cargo","DATEX":"DATEX-II-EU","IFOPT":None,"HAFAS":None,
              "ATPCO":None,"AIDX":None,"TOMP":"TOMP-API","HTNG":"HTNG","MDS":"openmobilityfoundation",
              "VDV":"VDVde"}
print("CONTROL NEGATIVO (la regla DEBE poder devolver el valor que la falsa), sobre la 114:")
mal, bien = [], []
for a,v in et114.items():
    pred = CUENTA_114[a] is not None
    (bien if pred == v["CAPTA"] else mal).append(
        f"{a}(regla={'SI' if pred else 'no'},real={'CAPTA' if v['CAPTA'] else 'no'})")
print(f"  aciertos de la regla sobre las 10 de la 114 : {len(bien)} de 10")
print(f"  🔴 MAL CLASIFICADAS                          : {len(mal)}  {mal}")
assert mal, "la regla acierta 10 de 10 sobre etiquetas ajenas ⇒ el operador NO PUEDE ERRAR ⇒ 115-P1a/b NO MEDIBLES"
print("  ⇒ CONTROL NEGATIVO PASA: la regla yerra y por tanto puede falsarse\n")
print(f"  (141) mayoritaria sobre esas mismas 10 : {10-len(captan_114)} de 10  "
      f"⇒ la regla {'GANA' if len(bien)>10-len(captan_114) else 'EMPATA' if len(bien)==10-len(captan_114) else 'PIERDE'} en muestra ajena")

# ---------- 3. VERIFICAR LA MITAD QUE EXIGE CONSULTA ----------
print("\n" + "="*104)
print("VERIFICACION de la mitad «la organizacion tiene CUENTA PROPIA» (el sobre la declaro no-a-priori):")
def cuenta_viva(login):
    r = subprocess.run(["gh","api","-X","GET","search/repositories",
                        "-f",f"q=user:{login}","-f","per_page=1"],
                       capture_output=True, text=True)
    if r.returncode != 0: return None, (r.stderr or "")[:90]
    try: d = json.loads(r.stdout)
    except Exception as e: return None, f"json:{e}"
    if not isinstance(d, dict) or "total_count" not in d: return None, f"forma:{str(d)[:80]}"
    return d["total_count"], None

verif = {}
for a in AGUJAS:
    log = CUENTA_A_PRIORI[a]
    if log is None:
        verif[a] = {"cuenta_a_priori": None, "repos": None, "existe": False, "coincide": True}
        print(f"  {a:<9} a priori=SIN CUENTA  (no se consulta)")
        continue
    n, err = cuenta_viva(log)
    existe = bool(n)
    verif[a] = {"cuenta_a_priori": log, "repos": n, "existe": existe,
                "coincide": existe is True, "error": err}
    print(f"  {a:<9} a priori=`{log}`  repos_publicos={n}  existe={existe}"
          + ("  🔴 CONTRADICE MI VALOR A PRIORI" if not existe else ""))
    time.sleep(1)
# control negativo de ESTE operador: una cuenta fabricada debe dar 0 / no existir
fab, _ = cuenta_viva("xxtexnosuchorg99")
print(f"  CONTROL NEGATIVO del verificador: cuenta fabricada `xxtexnosuchorg99` ⇒ repos={fab}")
assert not fab, "una cuenta fabricada devuelve repositorios ⇒ el verificador no verifica nada"

discrepan = [a for a in AGUJAS if not verif[a]["coincide"]]
out = {"agujas": AGUJAS, "regla_a_priori": REGLA_A_PRIORI,
       "disjuncion": {"cardinal_interseccion": len(inter), "agujas_pasadas": len(pasadas),
                      "lectura_por_fichero": lectura},
       "control_positivo_114": {"captan": captan_114, "estado": "PASA"},
       "control_negativo_114": {"aciertos_regla": len(bien), "mal_clasificadas": mal,
                                "mayoritaria": 10-len(captan_114), "estado": "PASA"},
       "verificacion_cuentas": verif,
       "cuentas_que_contradicen_el_a_priori": discrepan,
       "control_negativo_verificador": {"cuenta_fabricada_repos": fab, "estado": "PASA"}}
json.dump(out, open("compose/pasada115_control_operador.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n🔴 cuentas que CONTRADICEN mi valor a priori: {len(discrepan)} {discrepan or '(ninguna)'}")
print("=== escrito compose/pasada115_control_operador.json")
