#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`112-D2` CUANTIFICADO: la frontera de palabra que `102-D1` introdujo para matar los falsos
positivos por subcadena tambien mata el PLURAL. `passport` no casa `passports`, y el unico
positivo de documento que la receta pierde por vocabulario (no por `visa`) es `PassportEye`.
CERO RED. Mide el tamano del agujero en los dos corpus vivos."""
import json, os, re, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
CAPAS, _norm = lib._NS["CAPAS"], lib._NS["_norm"]
VOCAB = sorted({w for v in CAPAS.values() for w in v})

def casa(w, t):  return bool(re.search(r'(?<![a-z0-9])' + re.escape(_norm(w)) + r'(?![a-z0-9])', t))
def txt_de(slug, desc): return _norm((slug or "").replace("-"," ").replace("_"," ").replace("/"," ") + " " + (desc or ""))

CORPUS = {}
e = json.load(open("compose/pasada111_etiquetas.json", encoding="utf-8"))
CORPUS["420 fichas"] = [(f["slug"], f.get("desc","")) for f in e["filas"]]
RX = r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)'
fil = {}
for l in open("repos/foundations.md", encoding="utf-8").read().splitlines():
    if not l.startswith("|"): continue
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    m = re.search(RX, c[0]) or next((mm for x in c[1:3] if (mm := re.search(RX, x))), None)
    if not m: continue
    s = m.group(1).rstrip('.,);:')
    d = re.sub(r'[*`]', ' ', " ".join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', x) for x in c[1:]))
    if s not in fil or len(d) > len(fil[s]): fil[s] = d
CORPUS["repos/foundations.md"] = list(fil.items())

print("=== CONTROL (una asercion POSITIVA al lado de la negativa, `89-D2`)")
tc = txt_de("konstantint/PassportEye", "Extraction of machine-readable zone information from passports, visas and id-cards via OCR")
print(f"  {'OK ' if not casa('passport', tc) else 'MAL'} NEGATIVO  `passport` NO casa 'passports'")
print(f"  {'OK ' if casa('passports', tc) else 'MAL'} POSITIVO  `passports` SI casa 'passports'")
print(f"  {'OK ' if casa('visas', tc) else 'MAL'} POSITIVO  `visas` SI casa 'visas'  (y `visa` {'' if casa('visa', tc) else 'NO '}casa)")

res = {}
for nombre, pares in CORPUS.items():
    solo_plural = {}
    for slug, desc in pares:
        t = txt_de(slug, desc)
        for w in VOCAB:
            if " " in w: continue
            if (not casa(w, t)) and (casa(w + "s", t) or (w.endswith("y") and casa(w[:-1] + "ies", t))):
                solo_plural.setdefault(w, []).append(slug)
    n_filas = len({s for v in solo_plural.values() for s in v})
    res[nombre] = {"denominador_filas": len(pares), "terminos_afectados": len(solo_plural),
                   "filas_que_solo_casan_en_plural": n_filas,
                   "fraccion": round(n_filas / len(pares), 4),
                   "detalle": {w: v[:6] for w, v in sorted(solo_plural.items(), key=lambda kv: -len(kv[1]))}}
    print(f"\n=== {nombre}: {len(pares)} filas · terminos con agujero de plural: {len(solo_plural)} · "
          f"filas que SOLO casan en plural: {n_filas} ({n_filas/len(pares):.4f})")
    for w, v in sorted(solo_plural.items(), key=lambda kv: -len(kv[1]))[:9]:
        print(f"     {w:<18} +{len(v):>3}  p.ej. {', '.join(v[:3])}")
json.dump({"vocabulario": len(VOCAB), "corpus": res,
           "defecto": "la frontera de palabra de `102-D1` descarta el plural; los controles del "
                      "clasificador son todos en SINGULAR, asi que el agujero es invisible"},
          open("compose/pasada112_plural.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n=== escrito compose/pasada112_plural.json")
