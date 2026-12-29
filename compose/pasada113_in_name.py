#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`113-M2`: MEDIDO, NO SELLADO. Si el fallo de la sonda desnuda es de RECALL y no de
existencia del estrato (`113-M1`), entonces acotar el match al NOMBRE del repositorio
(`in:name`) debe recuperar los miembros que `sort=stars` sepulta bajo la homonimia.
Se prueba sobre las TRES agujas con precision 0,0000 y recall 0 en `113-M1`: `VDS`, `SSIM`, `SSM`,
mas `NDC`, la de 11 miembros en corpus y 0 devueltos.
🔴 Esto NO es un acierto de esta pasada: la prueba se concibio DESPUES de ver el dato. Se publica
como medida y se nomina SELLADA para la 114."""
import json, os, re, subprocess, time
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX = re.compile(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?/[A-Za-z0-9._-]+)')
corpus = set()
for f in CONT:
    corpus |= {m.group(1).rstrip('.,);:').lower() for m in RX.finditer(open(f, encoding="utf-8").read())}
E = json.load(open("compose/pasada113_etiquetas.json", encoding="utf-8"))["por_aguja"]
cru = json.load(open("compose/pasada113_agujas12_crudo.json", encoding="utf-8"))

def busca(q, n=30):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f",f"per_page={n}"],
                       capture_output=True, text=True)
    if r.returncode != 0: return None, (r.stderr or "")[:200]
    try: d = json.loads(r.stdout)
    except Exception as e: return None, f"json: {e}"
    if not isinstance(d, dict) or "items" not in d: return None, f"forma: {str(d)[:120]}"
    return d, None

out = {}
for t in ("VDS", "SSIM", "SSM", "NDC"):
    d, err = busca(f"{t} in:name")
    if err:
        print(f"🔴 `{t} in:name` ERROR: {err}"); out[t] = {"error": err}; continue
    fichas = [{"slug": it["full_name"], "estrellas": it["stargazers_count"],
               "lic_api": (it.get("license") or {}).get("spdx_id"),
               "pushed_at": (it.get("pushed_at") or "")[:10],
               "desc": (it.get("description") or "")[:130]} for it in d["items"]]
    desnuda = {f["slug"].lower() for f in cru["por_termino"][t]["fichas"]}
    miembros = {s for s in corpus if t.lower() in s.split("/")[-1].lower()}
    rec_desnuda = len(miembros & desnuda)
    rec_inname = len(miembros & {f["slug"].lower() for f in fichas})
    print(f"\n{'='*100}\n=== `{t} in:name`  total_count={d.get('total_count')} "
          f"(desnuda: {cru['por_termino'][t]['total_count']})  devueltos={len(fichas)}")
    print(f"    RECALL sobre los {len(miembros)} miembros que la KB ya publica: "
          f"desnuda {rec_desnuda} -> in:name {rec_inname}")
    for f in fichas:
        marca = "✅KB" if f["slug"].lower() in corpus else "  "
        print(f"  {marca} {f['slug']:<46} {f['estrellas']:>6}* {str(f['lic_api'] or '-'):<14} "
              f"{f['pushed_at']}  {f['desc'][:76]}")
    out[t] = {"total_count_in_name": d.get("total_count"),
              "total_count_desnuda": cru["por_termino"][t]["total_count"],
              "miembros_en_corpus": sorted(miembros), "recall_desnuda": rec_desnuda,
              "recall_in_name": rec_inname, "fichas": fichas}
    time.sleep(2)
json.dump(out, open("compose/pasada113_in_name.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
tot_d = sum(v.get("recall_desnuda",0) for v in out.values())
tot_i = sum(v.get("recall_in_name",0) for v in out.values())
tot_m = sum(len(v.get("miembros_en_corpus",[])) for v in out.values())
print(f"\n=== RECALL AGREGADO sobre las 4 agujas: {tot_d} de {tot_m} (desnuda) -> "
      f"{tot_i} de {tot_m} (in:name)")
