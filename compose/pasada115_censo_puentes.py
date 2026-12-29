#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`115-P2`: CENSO del puente NORMA NACIONAL -> NORMA GLOBAL.
El padron de 8 normas se cerro EN EL SOBRE, antes de medir.
Obligacion 140: control NEGATIVO = una norma FABRICADA (`XXTEX`) debe dar CERO candidatos.
               control POSITIVO = `TransXChange`, cuyo conversor la 114 ya nombro, debe dar >= 1.
Obligacion 141: por norma se imprime el CARDINAL DE CANDIDATOS EXAMINADOS, no solo el
               resultado -- un 0 con 0 candidatos no es un cero (`Patron 193`)."""
import json, os, subprocess, time
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# padron SELLADO en el sobre + la norma GLOBAL de su plano
PADRON = {
 "NeTEx":        ("GTFS",     ["netex gtfs", "netex convert", "netex2gtfs"]),
 "TransXChange": ("GTFS",     ["transxchange gtfs", "txc gtfs"]),
 "VDV":          ("GTFS-RT",  ["vdv gtfs", "vdv454 gtfs", "vdv 452 gtfs"]),
 "TRIAS/OJP":    ("GTFS",     ["trias gtfs", "ojp trias", "ojp journey planning"]),
 "SIRI":         ("GTFS-RT",  ["siri gtfs", "siri gtfs-rt", "siri realtime transit"]),
 "DATEX II":     ("GTFS",     ["datex2 gtfs", "datex ii convert", "datex2 geojson"]),
 "SSIM":         ("NDC",      ["ssim parser", "ssim schedule iata", "ssim converter"]),
 "EDIFACT/PADIS":("NDC",      ["padis edifact ndc", "edifact ndc", "iata edifact parser"]),
 "XXTEX":        ("GTFS",     ["xxtex gtfs", "xxtex convert"]),   # CONTROL NEGATIVO
}

def busca(q):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f","per_page=12"],
                       capture_output=True, text=True)
    if r.returncode != 0: return None, (r.stderr or "")[:120]
    try: d = json.loads(r.stdout)
    except Exception as e: return None, f"json:{e}"
    if not isinstance(d, dict) or "items" not in d: return None, f"forma:{str(d)[:80]}"
    return d["items"], None

out = {"padron": {k: v[0] for k, v in PADRON.items()}, "por_norma": {}}
for norma, (global_, consultas) in PADRON.items():
    vistos, cands = set(), []
    for q in consultas:
        items, err = busca(q)
        if items is None:
            print(f"  🔴 {norma} / `{q}`: {err}"); continue
        for it in items:
            if it["full_name"] in vistos: continue
            vistos.add(it["full_name"])
            cands.append({"slug": it["full_name"], "estrellas": it["stargazers_count"],
                          "lic_api": (it.get("license") or {}).get("spdx_id"),
                          "pushed_at": (it.get("pushed_at") or "")[:10],
                          "desc": (it.get("description") or "")[:150]})
        time.sleep(1)
    cands.sort(key=lambda c: -c["estrellas"])
    out["por_norma"][norma] = {"norma_global": global_, "consultas": consultas,
                               "candidatos_examinados": len(cands), "candidatos": cands[:12]}
    print(f"\n{'='*100}\n=== {norma} -> {global_}   CANDIDATOS EXAMINADOS: {len(cands)}")
    for c in cands[:12]:
        print(f"  {c['slug']:<50} {c['estrellas']:>5}* {str(c['lic_api'] or '-'):<13} "
              f"{c['pushed_at']}  {c['desc'][:70]}")

neg = out["por_norma"]["XXTEX"]["candidatos_examinados"]
pos = out["por_norma"]["TransXChange"]["candidatos_examinados"]
print(f"\n{'='*100}")
print(f"CONTROL NEGATIVO (140): norma FABRICADA `XXTEX` ⇒ {neg} candidatos")
print(f"CONTROL POSITIVO (140): `TransXChange` ⇒ {pos} candidatos")
out["controles"] = {"negativo_XXTEX": neg, "positivo_TransXChange": pos,
                    "estado": "PASA" if (neg == 0 and pos > 0) else "🔴 FALLA"}
json.dump(out, open("compose/pasada115_censo_puentes_crudo.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"⇒ controles: {out['controles']['estado']}")
