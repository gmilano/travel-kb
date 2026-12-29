#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-P4` -- nominacion 4 de la 106: `repos/foundations.md` MEZCLA DOS VERTICALES Y NO LO MARCA.
CERO RED. Denominador 824, conocido al sellar y RE-DERIVADO aqui (obligacion 116).

La 106 nombro CUATRO filas (`HL7/*`, `CMSgov/*`). El lado bajo del falsador es 5, no 0: si no hay
al menos una mas que las cuatro ya conocidas, la nominacion no tenia cuerpo.

🔴 LA DISTINCION QUE HAY QUE HACER Y QUE EL LEXICO SOLO NO HACE: el certificado de vacunacion
   (ICVP / SMART Health Cards / DIVOC) es a la vez CLINICO y DE FRONTERA. Esta KB documenta el
   plano del certificado a proposito, asi que esas filas NO son contaminacion: pertenecen al
   plano `documento` del vertical. Por eso el lexico solo PROPONE y cada acierto se LEE y se
   clasifica en CLINICO_PURO vs FRONTERA_VIAJE. Sin ese paso, el instrumento contaria como error
   lo que la KB tiene bien.
"""
import re, json, os, sys, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import _norm
RX_SLUG = r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)'
F = "repos/foundations.md"

CLINICO = ["fhir","hl7","openmrs","openehr","snomed","loinc","icd-10","icd10","dicom","omop",
           "ehr","emr","cda","ccda","hapi","smart on fhir","patient","clinical","diagnosis",
           "medication","pharmacy","hospital","physician","nurse","lab result","hie",
           "interoperability resource","us core","carin","da vinci","medicaid","medicare","cms"]
# el certificado de vacunacion es CLINICO *y* DE FRONTERA: el lexico lo propone, el humano decide
FRONTERA = ["icvp","vaccination certificate","smart health card","divoc","dgc","eu dcc",
            "digital covid","yellow card","vaccine passport","health pass","ddcc"]

def _b(ws, t):
    t=_norm(t); return [w for w in ws if re.search(r'(?<![a-z0-9])'+re.escape(_norm(w))+r'(?![a-z0-9])', t)]

# CONTROLES antes de cualquier veredicto (104-D2)
print("=== CONTROLES del lexico clinico")
POS=[("HL7/fhir-core","FHIR core spec"),("CMSgov/qpp-claims-to-quality","Medicare claims")]
NEG=[("graphhopper/graphhopper","routing engine"),("MobilityData/gbfs","bikeshare feed spec")]
ok=True
for s,d in POS:
    hit=_b(CLINICO,s+" "+d); print(f"  {'✅' if hit else '🔴'} POSITIVO {s:<34} -> {hit}"); ok&=bool(hit)
for s,d in NEG:
    hit=_b(CLINICO,s+" "+d); print(f"  {'✅' if not hit else '🔴'} NEGATIVO {s:<34} -> {hit}"); ok&=not hit
if not ok: sys.exit("🔴 ABORTA: controles del lexico clinico")

lineas=open(F,encoding="utf-8").read().splitlines()
sec, filas = None, {}
for l in lineas:
    if l.startswith("## "): sec=l[3:].strip()
    if not l.startswith("|"): continue
    celdas=[c.strip() for c in l.strip().strip("|").split("|")]
    if not celdas: continue
    m=re.search(RX_SLUG, celdas[0])
    if not m:
        for c in celdas[1:3]:
            m=re.search(RX_SLUG,c)
            if m: break
    if not m: continue
    slug=m.group(1).rstrip('.,);:')
    desc=" ".join(re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',c) for c in celdas[1:])
    desc=re.sub(r'[*`]',' ',desc)
    if slug not in filas or len(desc)>len(filas[slug]["desc"]):
        filas[slug]={"desc":desc,"seccion":sec}
print(f"\n=== DENOMINADOR re-derivado: {len(filas)} (sello 824) "
      f"{'✅' if len(filas)==824 else '🔴 CAMBIO'}")

prop={}
for s,v in filas.items():
    t=s+" "+v["desc"]
    hc,hf=_b(CLINICO,t),_b(FRONTERA,t)
    if hc or hf: prop[s]={"clinico":hc,"frontera":hf,"seccion":v["seccion"],"desc":v["desc"][:170]}
print(f"=== el LEXICO PROPONE {len(prop)} filas de {len(filas)}")
puro={s:v for s,v in prop.items() if v["clinico"] and not v["frontera"]}
front={s:v for s,v in prop.items() if v["frontera"]}
print(f"    con marca de FRONTERA (certificado: clinico Y de viaje, la KB los tiene bien): {len(front)}")
print(f"    candidatos a CLINICO_PURO (a leer uno a uno): {len(puro)}")
print("\n--- CLINICO_PURO propuestos, para lectura:")
for s,v in sorted(puro.items()):
    print(f"  · {s:<48} capas={v['clinico'][:4]}")
    print(f"      sec={str(v['seccion'])[:60]}")
    print(f"      :: {v['desc'][:140]}")
print("\n--- con marca de FRONTERA (NO son contaminacion):")
for s,v in sorted(front.items()): print(f"  ✅ {s:<48} {v['frontera'][:3]}")
json.dump({"denominador":len(filas),"propuestos":len(prop),"frontera":front,
           "clinico_puro_propuesto":puro},
          open("compose/pasada107_clinico.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(f"\n  escrito compose/pasada107_clinico.json")

# =====================================================================================
# `107-M3` -- LA PREMISA DE LA NOMINACION 4 ES FALSA: EL FICHERO SI DISTINGUE, POR SECCION
# -------------------------------------------------------------------------------------
# La nominacion 4 de la 106 dice literalmente «el fichero no distingue». Al leer los 21
# propuestos resulta que CADA UNO vive en una seccion cuyo TITULO declara por que un repo
# clinico esta en una KB de viaje: turismo medico electivo, traslado del paciente vivo,
# viajero fallecido, certificado internacional de vacunacion, garantia de pago, tripulacion.
# 🔑 La 106 leyo las FILAS sin leer lo que las CONTIENE -- que es `106-D6` otra vez, un nivel
#    mas arriba: la fila no es un registro, y la seccion es parte del registro.
# Se mide: ¿cuantos de los 21 estan en una seccion que NO declara plano de viaje?
JUSTIFICA = ["turismo m","viajero","traslado del paciente","paciente vivo","certificado",
             "vacunaci","tripulaci","repatriaci","frontera","garantia de pago","garantía de pago",
             "fallecido","aeromedic","evacuaci","salud del viajero","medico electivo","médico electivo"]
todos = dict(puro); todos.update(front)
marcados, sin_marcar = {}, {}
for s, v in todos.items():
    sec_l = _norm(str(v["seccion"] or ""))
    hits = [j for j in JUSTIFICA if _norm(j) in sec_l]
    (marcados if hits else sin_marcar)[s] = {**v, "justifica": hits}
print("\n=== `107-M3` ¿la SECCION declara por que el repo clinico esta aqui?")
print(f"    propuestos por el lexico (CLINICO_PURO + FRONTERA): {len(todos)}")
print(f"    en seccion que SI declara plano de viaje : {len(marcados)}")
print(f"    en seccion que NO lo declara             : {len(sin_marcar)}")
for s, v in sorted(sin_marcar.items()):
    print(f"      ❓ SIN MARCAR {s}")
    print(f"         sec = {v['seccion']}")
secs = collections.Counter(str(v["seccion"])[:62] for v in marcados.values())
print("\n    secciones que los justifican, con su recuento:")
for sc, n in secs.most_common(): print(f"      {n:>2}x  {sc}")
tasa = len(sin_marcar)/len(filas)
print(f"\n=== `107-P4a` filas del plano clinico SIN MARCAR / 824 = "
      f"{len(sin_marcar)}/{len(filas)} = {tasa:.4f}")
print(f"    bar sellado: [0,006 , 0,05] = 5 a 41 filas. Falsador de DOS LADOS: <= 4 o > 41")
est = "ACIERTO" if 5 <= len(sin_marcar) <= 41 else "REFUTADA"
print(f"    VEREDICTO: {est}"
      + ("  (refutada por el lado BAJO: la premisa de la nominacion era falsa)" if len(sin_marcar) <= 4 else ""))
_d = json.load(open("compose/pasada107_clinico.json", encoding="utf-8"))
_d["107-M3_la_seccion_si_distingue"] = {
   "propuestos": len(todos), "marcados_por_su_seccion": len(marcados),
   "sin_marcar": len(sin_marcar), "detalle_sin_marcar": sin_marcar,
   "secciones_justificantes": dict(secs),
   "leccion": ("la nominacion 4 afirmaba «el fichero no distingue»; distingue POR SECCION y la 106 "
               "leyo las filas sin leer lo que las contiene. 106-D6 un nivel mas arriba.")}
_d["107-P4a"] = {"bar": "[0,006 , 0,05] de 824 = 5 a 41", "denominador": len(filas),
                 "medido": len(sin_marcar), "tasa": round(tasa, 4), "estado": est}
json.dump(_d, open("compose/pasada107_clinico.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  actualizado compose/pasada107_clinico.json con `107-M3`")
