#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-P3` -- NOMINACION 3 (la capa de planificacion) Y EL COSTE POR TERMINO. CERO RED.

🔑 Lo que aparecio al leer `CAPAS`: **13 de las 14 agujas de `111-P2` SON TERMINOS DEL
VOCABULARIO** (`ota`,`gds`,`pms`,`crs`,`rms` en `pms_ota_gds`; `bsp`,`pci`,`pix`,`sca` en
`pago`; `dtc`,`mrz`,`visa` en `documento`; `otp` en `ruteo`; `h3` en `geo`).
Por eso `capa_de()` admitio 243 de 420. La nominacion 2 escogio, sin saberlo, EL VOCABULARIO.
=> aqui se mide el COSTE POR TERMINO y no solo la capa que falta.
"""
import json, os, re, sys, importlib.util, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
CAPAS_ORIG, capa_de_orig, _hay_b, _norm = lib.CAPAS, lib.capa_de, lib._NS["_hay_b"], lib._norm
print("=== " + lib.PROCEDENCIA)

def capa_de_con(capas, slug, desc=""):
    """Reimplementa la decision de `capa_de` sobre un diccionario DADO, con la misma
    `_hay_b` del original (frontera de palabra). No toca el artefacto de la 106."""
    txt = (slug or "").replace("-"," ").replace("_"," ").replace("/"," ") + " " + (desc or "")
    hits = {}
    for capa, voc in capas.items():
        h = _hay_b(list(voc), txt)
        if h: hits[capa] = h
    if not hits: return None, {}
    return max(hits, key=lambda c: len(hits[c])), hits

# --- CONTROL: la reimplementacion debe COINCIDIR con `capa_de` en los 5 controles positivos
print("\n=== CONTROL de equivalencia (la reimplementacion contra el original)")
ok = True
for s in lib.CONTROL_POS + ["SwedbankAB/Swedbank", "ManojKumarPatnaik/Major-project-list"]:
    a, _ = capa_de_orig(s, ""); b, _ = capa_de_con(CAPAS_ORIG, s, "")
    bien = (a == b); ok &= bien
    print(f"  {'OK ' if bien else 'MAL'} {s:<40} original={a}  reimplementada={b}")
if not ok: sys.exit("ABORTA: la reimplementacion no es equivalente; nada de lo que siga seria legible")

e111 = json.load(open("compose/pasada111_etiquetas.json", encoding="utf-8"))
filas420 = e111["filas"]
etq110 = json.load(open("compose/pasada110_etiquetas.json", encoding="utf-8"))
cru = json.load(open("compose/pasada110_fabrica_crudo.json", encoding="utf-8"))
pos_slugs = set(etq110["resumen"]["TRIAS"]["positivos"]) | set(etq110["resumen"]["OJP"]["positivos"])
fichas = {f["slug"]: f for a in ("TRIAS","OJP") for f in cru["agujas"][a]["fichas"]}
POS16 = [{"slug": s, "desc": fichas[s]["desc"]} for s in pos_slugs if s in fichas]
NEG_TRIAS = [n for n in etq110["negativos"] if n["aguja"] == "TRIAS"]

def dominio_si(capas, filas):
    return sum(1 for f in filas if capa_de_con(capas, f["slug"], f.get("desc",""))[0])

base16 = dominio_si(CAPAS_ORIG, POS16)
print(f"\n=== `111-P3a` -- la capa que falta")
print(f"    DOMINIO_si sobre los 16 positivos con las {len(CAPAS_ORIG)} capas de hoy: {base16}/16")
NUEVA = {**CAPAS_ORIG, "normas_planificacion":
         ["ojp","open journey planner","trias","journey planning","trip planning",
          "journey plan", "vdv 431", "cen/ts 17118"]}
con16 = dominio_si(NUEVA, POS16)
p3a = con16 > base16
print(f"    DOMINIO_si con la capa `normas_planificacion` ({len(NUEVA)} capas):      {con16}/16")
print(f"    `111-P3a` (sube): {'ACIERTO' if p3a else 'REFUTADA'}"
      + ("" if p3a else "  <= `ruteo` YA trae `journey planner`, `otp` y `multimodal`, y"
                        " `normas_transporte` YA trae `trias`: la capa no estaba ausente"))

# --- `111-P3b`: sacar `trias` del vocabulario -------------------------------------------
SIN_TRIAS = {c: [w for w in v if w != "trias"] for c, v in CAPAS_ORIG.items()}
fp_con  = sum(1 for n in NEG_TRIAS if capa_de_con(CAPAS_ORIG, n["slug"], n.get("desc",""))[0])
fp_sin  = sum(1 for n in NEG_TRIAS if capa_de_con(SIN_TRIAS,  n["slug"], n.get("desc",""))[0])
tp_con  = dominio_si(CAPAS_ORIG, POS16); tp_sin = dominio_si(SIN_TRIAS, POS16)
p3b = (fp_sin == 0) and (tp_sin == tp_con)
print(f"\n=== `111-P3b` -- `trias` fuera del vocabulario")
print(f"    FP sobre los 26 negativos de TRIAS: con `trias` = {fp_con}  ->  sin = {fp_sin}")
print(f"    TP sobre los 16 positivos:          con `trias` = {tp_con}  ->  sin = {tp_sin}")
print(f"    `111-P3b` (FP->0 y coste 0): {'ACIERTO' if p3b else 'REFUTADA'}")

# --- EL COSTE POR TERMINO sobre las 420 fichas (NO sellado: se declara como tal) ---------
AGUJA_DE_TERMINO = {"otp":"ruteo","h3":"geo","crs":"pms_ota_gds","rms":"pms_ota_gds",
                    "ota":"pms_ota_gds","pms":"pms_ota_gds","gds":"pms_ota_gds",
                    "visa":"documento","bsp":"pago","dtc":"documento","mrz":"documento",
                    "sca":"pago","pci":"pago","pix":"pago"}
print(f"\n=== EL COSTE POR TERMINO sobre las 420 fichas (NO SELLADO -- se declara)")
print(f"    {'termino':<8} {'capa':<14} {'admite':>7} {'de ellos POS':>13} {'FP':>5} {'precision':>10}")
coste = {}
for t, capa in AGUJA_DE_TERMINO.items():
    if t not in CAPAS_ORIG.get(capa, []):
        coste[t] = {"en_vocabulario": False}; continue
    adm = [f for f in filas420 if _hay_b([t], (f["slug"] or "").replace("-"," ")
           .replace("_"," ").replace("/"," ") + " " + (f.get("desc") or ""))]
    pos = [f for f in adm if f["etiqueta"] == "POSITIVO"]
    ady = [f for f in adm if f["etiqueta"] == "ADYACENTE"]
    fp  = [f for f in adm if f["etiqueta"] == "NEGATIVO"]
    prec = (len(pos)+len(ady))/len(adm) if adm else 0.0
    coste[t] = {"en_vocabulario": True, "capa": capa, "admite": len(adm),
                "positivos": len(pos), "adyacentes": len(ady), "fp": len(fp), "precision": prec}
    print(f"    {t:<8} {capa:<14} {len(adm):>7} {len(pos):>13} {len(fp):>5} {prec:>9.1%}")
candidatos_fuera = [t for t, v in coste.items() if v.get("en_vocabulario") and v["precision"] < 0.10]
print(f"\n    🔴 terminos con precision < 10 % sobre 420 fichas: {len(candidatos_fuera)} -> {sorted(candidatos_fuera)}")
print(f"    ✅ terminos que PAGAN: "
      f"{sorted(t for t,v in coste.items() if v.get('en_vocabulario') and v['precision'] >= 0.50)}")

# contrafactual: quitar los de precision < 10 % de sus capas
PODADA = {c: [w for w in v if w not in candidatos_fuera] for c, v in CAPAS_ORIG.items()}
adm_orig = sum(1 for f in filas420 if capa_de_con(CAPAS_ORIG, f["slug"], f.get("desc",""))[0])
adm_pod  = sum(1 for f in filas420 if capa_de_con(PODADA,     f["slug"], f.get("desc",""))[0])
tp_pod16 = dominio_si(PODADA, POS16)
pos420 = [f for f in filas420 if f["etiqueta"] == "POSITIVO"]
tp_orig = sum(1 for f in pos420 if capa_de_con(CAPAS_ORIG, f["slug"], f.get("desc",""))[0])
tp_pod  = sum(1 for f in pos420 if capa_de_con(PODADA,     f["slug"], f.get("desc",""))[0])
print(f"\n=== CONTRAFACTUAL de la PODA (quitar los {len(candidatos_fuera)} terminos)")
print(f"    admite sobre 420:          {adm_orig} -> {adm_pod}  ({adm_orig-adm_pod} menos)")
print(f"    recupera de los {len(pos420)} POS: {tp_orig} -> {tp_pod}  ({tp_orig-tp_pod} de coste)")
print(f"    DOMINIO_si sobre los 16:   {base16} -> {tp_pod16}")

json.dump({"capas_hoy": {k: len(v) for k, v in CAPAS_ORIG.items()},
           "111-P3a": {"base16": base16, "con_capa_nueva": con16,
                       "veredicto": "ACIERTO" if p3a else "REFUTADA"},
           "111-P3b": {"fp_con": fp_con, "fp_sin": fp_sin, "tp_con": tp_con, "tp_sin": tp_sin,
                       "veredicto": "ACIERTO" if p3b else "REFUTADA"},
           "coste_por_termino": coste, "candidatos_a_poda": sorted(candidatos_fuera),
           "contrafactual_poda": {"admite_antes": adm_orig, "admite_despues": adm_pod,
                                  "tp_antes": tp_orig, "tp_despues": tp_pod,
                                  "dominio16_despues": tp_pod16, "positivos_420": len(pos420)}},
          open("compose/pasada111_capa_termino.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada111_capa_termino.json")
