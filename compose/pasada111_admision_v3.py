#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-P1` -- NOMINACION 1 de la 110: ARREGLAR LA RECETA DE ADMISION Y VALIDARLA FUERA DE
MUESTRA. Estrena la OBLIGACION 138. CERO RED.

La receta publicada hoy gobierna la admision de los ocho ficheros:
    `compuesto(s,d) = pertenece_v2(s,d) OR capa_de(s,d)`
La 109 la publico con FN 0,0000 (en su oro ciego) y la 110 la midio con FN 0,8125 fuera de
muestra. Aqui se la parchea con la capa de PLANIFICACION y -- obligacion 138 -- se la valida
en una aguja TERCERA, que no es ninguna de las dos con las que se afina.

🔴 `108-D2`-evitado: `capa_de` entra por `pasada109_capas_lib` (extraccion `ast`, sin efectos).
🔴 Obligacion 135: las etiquetas de afinado son las de `pasada110_etiquetas.json` (escritas por
   la 110) y las de validacion las de `pasada111_etiquetas.json` (escritas LEYENDO, no por el
   instrumento juzgado).
🔴 Obligacion 116: los denominadores 16 / 26 / 18 / 29 se RE-DERIVAN aqui.
"""
import json, os, sys, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
capa_de, PROC = lib.capa_de, lib.PROCEDENCIA
_hay_b = lib._NS["_hay_b"]
print("=== " + PROC)

# ---- LAS LISTAS, tal como se SELLARON -----------------------------------------------------
V2 = ["bus","coach","timetable","transport","tube","metro","stop","route","departure","arrival","tnds"]
LIMPIA      = ["journey","planner","itinerary","multimodal"]          # 4, sin nombre de aguja
CONTAMINADA = LIMPIA + ["ojp","trias"]                                # 6, con nombre de aguja
assert len(V2) == 11 and len(LIMPIA) == 4 and len(CONTAMINADA) == 6

def v2(slug, desc, extra=()):
    txt = (slug or "").replace("-"," ").replace("_"," ").replace("/"," ") + " " + (desc or "")
    return bool(_hay_b(list(V2) + list(extra), txt))
def compuesto(slug, desc, extra=()):
    return v2(slug, desc, extra) or bool(capa_de(slug, desc)[0])

# ---- CONTROLES antes de todo veredicto (`89-D2`: un POSITIVO al lado de cada NEGATIVO) ----
print("\n=== CONTROLES (ninguna cifra se lee antes de que pasen)")
CTRL = [("openTdataCH/ojp-js", "Open Journey Planner JS", True, LIMPIA, "positivo: la desc dice journey planner"),
        ("SwedbankAB/Swedbank", "", False, LIMPIA, "negativo: banco"),
        ("ManojKumarPatnaik/Major-project-list", "", False, LIMPIA, "negativo: lista generica"),
        ("foo/trias-explorer", "The lightweight trias block explorer", True, CONTAMINADA,
         "positivo SOLO con la lista contaminada: mide que `trias` admite basura")]
ok = True
for s, d_, esp, lst, por_que in CTRL:
    got = v2(s, d_, lst); bien = (got == esp); ok &= bien
    print(f"  {'OK ' if bien else 'MAL'} {s:<40} v2+{len(lst)} -> {got} (esperado {esp})  {por_que}")
if not ok: sys.exit("ABORTA: los controles no pasan; el veredicto no seria legible")

# ---- CONJUNTO DE AFINADO: TRIAS + OJP (obligacion 116, re-derivado) -----------------------
cru = json.load(open("compose/pasada110_fabrica_crudo.json", encoding="utf-8"))
etq = json.load(open("compose/pasada110_etiquetas.json", encoding="utf-8"))
pos_slugs = set(etq["resumen"]["TRIAS"]["positivos"]) | set(etq["resumen"]["OJP"]["positivos"])
fichas = {f["slug"]: f for a in ("TRIAS","OJP") for f in cru["agujas"][a]["fichas"]}
POS16 = [{"slug": s, "desc": fichas[s]["desc"]} for s in pos_slugs if s in fichas]
NEG_TRIAS = [n for n in etq["negativos"] if n["aguja"] == "TRIAS"]
NEG_OJP   = [n for n in etq["negativos"] if n["aguja"] == "OJP"]
cn = json.load(open("compose/pasada109_clase_negativa.json", encoding="utf-8"))
SIRI29 = [e for e in cn["etiquetas"] if not e["oro"]]
print(f"\n=== DENOMINADORES RE-DERIVADOS (obligacion 116)")
for nom, got, sell in [("positivos de afinado TRIAS+OJP", len(POS16), 16),
                       ("negativos de TRIAS", len(NEG_TRIAS), 26),
                       ("negativos de OJP", len(NEG_OJP), 18),
                       ("negativos SIRI-29", len(SIRI29), 29)]:
    print(f"    {nom:<34} {got:>4} (sellado {sell}) {'OK' if got == sell else 'DIFIERE'}")

def fn(pos, extra, comp=False):
    f = [p for p in pos if not (compuesto(p["slug"], p.get("desc",""), extra) if comp
                                else v2(p["slug"], p.get("desc",""), extra))]
    return len(f), len(f)/len(pos), [p["slug"] for p in f]
def fp(neg, extra, comp=False):
    f = [n for n in neg if (compuesto(n["slug"], n.get("desc",""), extra) if comp
                            else v2(n["slug"], n.get("desc",""), extra))]
    return len(f), len(f)/len(neg), [n["slug"] for n in f]

print(f"\n=== `111-P1a/b/c` -- sobre el conjunto de AFINADO (y se etiqueta como tal)")
print(f"    {'variante':<34} {'FN/16':>10} {'FP/26 TRIAS':>13} {'FP/18 OJP':>11} {'FP/29 SIRI':>12}")
VAR = {"pertenece_v2(11) -- la publicada": (),
       "v2 + LIMPIA (4)": tuple(LIMPIA),
       "v2 + CONTAMINADA (6)": tuple(CONTAMINADA)}
tabla = {}
for nom, extra in VAR.items():
    a, ta, slugs = fn(POS16, extra)
    b, tb, _ = fp(NEG_TRIAS, extra); c, tc, _ = fp(NEG_OJP, extra); e, te, _ = fp(SIRI29, extra)
    tabla[nom] = {"fn": a, "tasa_fn": ta, "fn_slugs": slugs, "fp_trias": b, "fp_ojp": c, "fp_siri": e}
    print(f"    {nom:<34} {a:>2}/16={ta:.4f} {b:>6}/26     {c:>6}/18   {e:>6}/29")

base_fn  = tabla["pertenece_v2(11) -- la publicada"]["tasa_fn"]
base_siri= tabla["pertenece_v2(11) -- la publicada"]["fp_siri"]
L = tabla["v2 + LIMPIA (4)"]; C = tabla["v2 + CONTAMINADA (6)"]
p1a = L["tasa_fn"] < 0.20
p1b = C["fp_trias"] >= 10
p1c = L["fp_siri"] <= base_siri
print(f"\n    `111-P1a` FN(LIMPIA) < 0,20          MEDIDO {L['tasa_fn']:.4f} (base {base_fn:.4f})  "
      f"=> {'ACIERTO' if p1a else 'REFUTADA'}")
print(f"    `111-P1b` FP(CONTAMINADA)/26 >= 10   MEDIDO {C['fp_trias']}  "
      f"=> {'ACIERTO' if p1b else 'REFUTADA'}")
print(f"    `111-P1c` FP(LIMPIA)/29 <= {base_siri}         MEDIDO {L['fp_siri']}  "
      f"=> {'ACIERTO' if p1c else 'REFUTADA'}")
if L["fn_slugs"]:
    print(f"\n    los {len(L['fn_slugs'])} falsos negativos que la LIMPIA deja en el afinado:")
    for s in L["fn_slugs"]: print(f"      -- {s}")

# ---- `111-P1d`: VALIDACION en agujas TERCERAS (OBLIGACION 138) ----------------------------
e111 = json.load(open("compose/pasada111_etiquetas.json", encoding="utf-8"))
val = {}
for aguja in ("mrz", "visa"):
    p = [{"slug": f["slug"], "desc": f["desc"]} for f in e111["filas"]
         if f["aguja"] == aguja and f["etiqueta"] == "POSITIVO"]
    n = [{"slug": f["slug"], "desc": f["desc"]} for f in e111["filas"]
         if f["aguja"] == aguja and f["etiqueta"] == "NEGATIVO"]
    if len(p) < 5:
        val[aguja] = {"positivos": len(p), "cobrable": False}
        print(f"\n    `111-P1d` sobre `{aguja}`: {len(p)} positivos < 5 => NO COBRABLE, declarado")
        continue
    a, ta, slugs = fn(p, tuple(LIMPIA)); b, tb, _ = fp(n, tuple(LIMPIA))
    ac, tac, _   = fn(p, tuple(LIMPIA), comp=True); bc, tbc, _ = fp(n, tuple(LIMPIA), comp=True)
    val[aguja] = {"positivos": len(p), "negativos": len(n), "cobrable": True,
                  "fn_v2_limpia": a, "tasa_fn": ta, "fp_v2_limpia": b, "tasa_fp": tb,
                  "fn_compuesto": ac, "tasa_fn_compuesto": tac,
                  "fp_compuesto": bc, "tasa_fp_compuesto": tbc}
    print(f"\n    `111-P1d` VALIDACION sobre `{aguja}` ({len(p)} positivos, {len(n)} negativos):")
    print(f"        v2+LIMPIA     FN {a}/{len(p)} = {ta:.4f}   FP {b}/{len(n)} = {tb:.4f}")
    print(f"        COMPUESTO     FN {ac}/{len(p)} = {tac:.4f}   FP {bc}/{len(n)} = {tbc:.4f}")

cobrables = [a for a, v in val.items() if v["cobrable"]]
peor = max((val[a]["tasa_fn"] for a in cobrables), default=None)
p1d = (peor is not None) and (peor > L["tasa_fn"])
print(f"\n    `111-P1d` bar: FN de VALIDACION > FN de AFINADO ({L['tasa_fn']:.4f})")
print(f"        FN de validacion mas alto: {peor:.4f} sobre {cobrables}  "
      f"=> {'ACIERTO' if p1d else 'REFUTADA'}")

json.dump({"procedencia_capa": PROC, "V2": V2, "LIMPIA": LIMPIA, "CONTAMINADA": CONTAMINADA,
           "denominadores": {"pos_afinado": len(POS16), "neg_trias": len(NEG_TRIAS),
                             "neg_ojp": len(NEG_OJP), "neg_siri": len(SIRI29)},
           "afinado": tabla,
           "111-P1a": {"medido": L["tasa_fn"], "bar": 0.20, "tasa_base": base_fn,
                       "veredicto": "ACIERTO" if p1a else "REFUTADA"},
           "111-P1b": {"medido": C["fp_trias"], "bar": 10,
                       "veredicto": "ACIERTO" if p1b else "REFUTADA"},
           "111-P1c": {"medido": L["fp_siri"], "bar_base": base_siri,
                       "veredicto": "ACIERTO" if p1c else "REFUTADA"},
           "validacion_138": val,
           "111-P1d": {"fn_afinado": L["tasa_fn"], "fn_validacion_max": peor,
                       "agujas_cobrables": cobrables,
                       "veredicto": "ACIERTO" if p1d else "REFUTADA"}},
          open("compose/pasada111_admision_v3.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada111_admision_v3.json")
