#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`112-P2`: la receta de admision con los 6 terminos del estrato de DOCUMENTO. CERO RED.
Obligacion 138: la validacion va en una aguja TERCERA. Obligacion 135: las etiquetas de
validacion las escribio `pasada112_etiquetas.py` LEYENDO, no este instrumento.

🔴 CONTAMINACION, COMPROBADA EN CODIGO Y NO SUPUESTA: se mide cuales de las agujas terceras
   tienen su PROPIO NOMBRE dentro de la lista de terminos sellada. Si lo tienen, su cifra NO es
   una validacion limpia -- es la trampa que la 109 y la 111 ya pagaron.
"""
import json, os, sys, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
capa_de, _hay_b = lib.capa_de, lib._NS["_hay_b"]

V2   = ["bus","coach","timetable","transport","tube","metro","stop","route","departure","arrival","tnds"]
DOC6 = ["mrz","passport","emrtd","icao 9303","doc 9303","bcbp"]          # sellados, 6
assert len(V2) == 11 and len(DOC6) == 6

def v2(slug, desc, extra=()):
    txt = (slug or "").replace("-"," ").replace("_"," ").replace("/"," ") + " " + (desc or "")
    return bool(_hay_b(list(V2) + list(extra), txt))

# ---------- CONTROLES (89-D2: una POSITIVA al lado de cada NEGATIVA) ---------------------
print("=== CONTROLES")
CTRL = [("ZeroPass/pymrtd","Python implementation of ICAO 9303 biometric passport standard",True,"positivo: dice passport e icao 9303"),
        ("SwedbankAB/Swedbank","",False,"negativo: banco"),
        ("olcf/pkpass","PKI based password manager",False,"negativo DIFICIL: homonimo de pkpass")]
ok = True
for s,d_,esp,por in CTRL:
    got = v2(s,d_,DOC6); ok &= (got==esp)
    print(f"  {'OK ' if got==esp else 'MAL'} {s:<28} -> {got} (esperado {esp})  {por}")
if not ok: sys.exit("🔴 ABORTA: controles")

cru = json.load(open("compose/pasada112_agujas8_crudo.json", encoding="utf-8"))
etq = json.load(open("compose/pasada112_etiquetas.json", encoding="utf-8"))
e111 = json.load(open("compose/pasada111_etiquetas.json", encoding="utf-8"))

# ---------- `112-P2a`/`112-P2b`: los 38 positivos y los 22 negativos de `mrz`+`visa` -----
fichas111 = {f["slug"]: f for f in e111["filas"]}
val_pos, val_neg = [], []
for f in e111["filas"]:
    if f["aguja"] not in ("mrz","visa"): continue
    (val_pos if f["slug"] in e111["positivos_declarados"] else val_neg).append(f)
print(f"\n=== denominadores RE-DERIVADOS: positivos {len(val_pos)} (sellado 38) · "
      f"negativos {len(val_neg)} (sellado 22)")
fn = [f for f in val_pos if not v2(f["slug"], f.get("desc",""), DOC6)]
fp = [f for f in val_neg if     v2(f["slug"], f.get("desc",""), DOC6)]
FN = len(fn)/len(val_pos); 
print(f"=== `112-P2a` FN sobre los {len(val_pos)} = {FN:.4f} (cota < 0,20; base 1,0000) => "
      f"{'ACIERTO' if FN < 0.20 else 'REFUTADA'}")
for f in fn: print(f"      FN  {f['slug']:<44} {f.get('desc','')[:60]}")
base_fp = len([f for f in val_neg if capa_de(f["slug"], f.get("desc",""))[0]])
print(f"=== `112-P2b` FP sobre los {len(val_neg)} = {len(fp)} (cota <= 4; base `capa_de()` = {base_fp}) => "
      f"{'ACIERTO' if len(fp) <= 4 else 'REFUTADA'}")
for f in fp: print(f"      FP  {f['slug']:<44} {f.get('desc','')[:60]}")

# ---------- `112-P2c`: aguja TERCERA + LA COMPROBACION DE CONTAMINACION ------------------
print("\n=== `112-P2c` -- contaminacion de cada aguja tercera, COMPROBADA en codigo")
out = {}
for a in ("bcbp","pkpass","emrtd"):
    contaminada = a in DOC6
    pos = [f for f in cru["por_termino"][a]["fichas"] if f["slug"] in etq["por_aguja"][a]["positivos"]]
    neg = [f for f in cru["por_termino"][a]["fichas"] if f["slug"] in etq["por_aguja"][a]["dificiles"]]
    fn_a = [f for f in pos if not v2(f["slug"], f.get("desc",""), DOC6)]
    fp_a = [f for f in neg if     v2(f["slug"], f.get("desc",""), DOC6)]
    fnr = len(fn_a)/len(pos) if pos else None
    out[a] = {"contaminada": contaminada, "positivos": len(pos), "FN": fnr,
              "FN_n": len(fn_a), "negativos_dificiles": len(neg), "FP": len(fp_a),
              "cobrable": len(pos) >= 5}
    print(f"  {'🔴 CONTAMINADA' if contaminada else '✅ LIMPIA      '} `{a}`: "
          f"pos={len(pos)} FN={fnr:.4f} ({len(fn_a)}) · dificiles={len(neg)} FP={len(fp_a)}"
          + ("   <- su nombre ESTA en los 6 terminos sellados" if contaminada else
             "   <- su nombre NO esta en los 6: unica validacion limpia"))
limpias = [a for a in out if not out[a]["contaminada"]]
print(f"\n  🔑 agujas terceras LIMPIAS: {limpias}  ·  CONTAMINADAS: {[a for a in out if out[a]['contaminada']]}")
if limpias:
    a = limpias[0]
    v = "ACIERTO (no se degrada)" if out[a]["FN"] is not None and out[a]["FN"] <= 0.20 else "REFUTADA (se degrada)"
    print(f"  => `112-P2c` sobre la UNICA aguja limpia (`{a}`): FN={out[a]['FN']:.4f} => {v}")

json.dump({"V2": V2, "DOC6": DOC6,
  "112-P2a": {"positivos": len(val_pos), "FN": FN, "FN_n": len(fn), "cota": 0.20,
              "base": 1.0, "fallos": [f["slug"] for f in fn],
              "veredicto": "ACIERTO" if FN < 0.20 else "REFUTADA"},
  "112-P2b": {"negativos": len(val_neg), "FP": len(fp), "cota": 4, "base_capa_de": base_fp,
              "falsos": [f["slug"] for f in fp],
              "veredicto": "ACIERTO" if len(fp) <= 4 else "REFUTADA"},
  "112-P2c": {"por_aguja": out, "agujas_limpias": limpias,
              "veredicto_sobre_la_limpia": ("ACIERTO" if limpias and out[limpias[0]]["FN"] is not None
                                            and out[limpias[0]]["FN"] <= 0.20 else "REFUTADA"),
              "defecto": "el sobre sello `bcbp` y `emrtd` DENTRO de los 6 terminos y ademas los "
                         "nombro como agujas terceras candidatas: 2 de 3 quedan contaminadas por "
                         "construccion y solo `pkpass` valida limpio"}},
 open("compose/pasada112_admision_v4.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n=== escrito compose/pasada112_admision_v4.json")
