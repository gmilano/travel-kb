#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`110-P2` -- LA FABRICA DE NEGATIVOS. Nominacion 2 de la 109. CON RED.

`109-M1` mostro que una aguja HOMONIMA produce clases negativas dificiles, y `Patron 164` sabe
reconocerlas (`total_count` alto con `DOMINIO_si` = 0 en la primera pagina). Se sondean DESNUDAS
las tres candidatas nombradas por la nominacion: `TRIAS`, `OJP`, `CIF`.

🔴 `108-D6`: `curl https://github.com/<slug>` es 403 UNIVERSAL. Canal: `gh api search/repositories`.
🔴 Obligacion 137: de cada aguja se mide la fabrica de NEGATIVOS **y** el rendimiento de
   DOMINIO, porque son las dos direcciones de la misma aguja.
"""
import os, re, sys, json, subprocess, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
CAPAS, capa_de, VOCAB = lib.CAPAS, lib.capa_de, lib.VOCAB_PLANO
_hay_b, _norm = lib._NS["_hay_b"], lib._norm
VOCABN = {_norm(w) for w in VOCAB}

# `pertenece_v2(11)` -- LA RECETA PUBLICADA POR LA 109 (11 terminos DESCONTAMINADOS, sin `OR capa`)
V2 = ["bus","coach","timetable","transport","tube","metro","stop","route","departure","arrival","tnds"]
def pertenece_v2(slug, desc):
    txt = (slug or "").replace("-"," ").replace("_"," ").replace("/"," ") + " " + (desc or "")
    return bool(_hay_b(V2, txt))

def api(q, per_page=30):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f",f"per_page={per_page}"], capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        return None, f"rc={p.returncode} {p.stderr.strip()[:160]}"
    try: return json.loads(p.stdout), None
    except Exception as e: return None, f"json: {e}"

# ---- CONTROLES DEL CANAL antes de juzgar nada (`89-D2`, `108-D6`) -------------------------
print("=== (0) CONTROLES DEL CANAL")
d, e = api("repo:torvalds/linux", 1)
pos_ok = bool(d and d.get("items"))
print(f"  {'✅' if pos_ok else '🔴'} POSITIVO `repo:torvalds/linux` -> items={len(d.get('items',[])) if d else None} {e or ''}")
# 🔴 `110-D7`: el control negativo de la 109 usaba `repo:<slug-inexistente>`, que NO devuelve
#    cero resultados: devuelve **HTTP 422 Validation Failed**. Su `try/except -> None` lo leia
#    como "no vive", es decir, **un ERROR DE LA API contado como un RESULTADO** -- la familia de
#    `89-D8` y de `108-D6`. Acertaba por el motivo equivocado, y sobre una aguja con sintaxis
#    valida habria callado igual. Control correcto: consulta VALIDA con CERO resultados.
d, e = api("qzxjvkwpnbrtmldghf-no-existe-110", 1)
neg_ok = bool(d is not None and d.get("total_count") == 0)
print(f"  {'✅' if neg_ok else '🔴'} NEGATIVO consulta valida sin resultados -> "
      f"total_count={d.get('total_count') if d else None} {e or ''}")
d422, e422 = api("repo:gmilano/no-existe-xyz-110", 1)
print(f"  📌 DECLARADO: `repo:<inexistente>` -> {e422 or 'sin error'} "
      f"(NO es cero resultados; es un ERROR y no debe contarse como dato)")
if not (pos_ok and neg_ok): sys.exit("🔴 ABORTA: el canal no pasa sus controles")

# ---- slugs YA EN LA KB, re-derivados de los ocho ficheros (ob. 116) ------------------------
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX_SLUG = re.compile(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?/[A-Za-z0-9._-]+)')
ya = set()
for f in CONT:
    for m in RX_SLUG.finditer(open(f, encoding="utf-8").read()):
        ya.add(m.group(1).rstrip(".,);").lower())
print(f"\n=== slugs ya en la KB, re-derivados de los 8 ficheros: {len(ya)}")

AGUJAS = ["TRIAS", "OJP", "CIF"]
res, todas_fichas = {}, []
for aguja in AGUJAS:
    d, err = api(aguja, 30)
    if d is None:
        print(f"\n🔴 {aguja}: {err}"); res[aguja] = {"error": err}; continue
    items = d.get("items", [])
    tc = d.get("total_count")
    fichas = []
    for it in items:
        slug = it["full_name"]
        desc = it.get("description") or ""
        c, hits = capa_de(slug, desc)
        fichas.append({"slug": slug, "estrellas": it.get("stargazers_count"),
                       "desc": desc[:170], "lic_api": (it.get("license") or {}).get("spdx_id"),
                       "pushed_at": it.get("pushed_at"),
                       "capa": c, "terminos_capa": sorted({w for ws in hits.values() for w in ws}),
                       "admite_v2": pertenece_v2(slug, desc),
                       "ya_en_la_kb": slug.lower() in ya})
    dom_si = [f for f in fichas if f["capa"]]
    res[aguja] = {"total_count": tc, "devueltos": len(items),
                  "DOMINIO_si_por_capa": len(dom_si), "fichas": fichas,
                  "firma_patron_164": bool(tc and tc >= 5000) and len(dom_si) == 0}
    todas_fichas += [dict(f, aguja=aguja) for f in fichas]
    print(f"\n=== `{aguja}` desnuda: total_count={tc}  devueltos={len(items)}  "
          f"DOMINIO_si(capa)={len(dom_si)}  firma `Patron 164`="
          f"{'✅ SI' if res[aguja]['firma_patron_164'] else '🔴 NO'}")
    for f in fichas[:30]:
        print(f"    {'[capa]' if f['capa'] else '      '} {f['slug'][:46]:<46} ★{str(f['estrellas']):<6}"
              f" {'KB' if f['ya_en_la_kb'] else '  '} {f['desc'][:66]}")

json.dump({"agujas": res, "slugs_ya_en_la_kb": len(ya), "V2": V2,
           "procedencia_capas": lib.PROCEDENCIA},
          open("compose/pasada110_fabrica_crudo.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n  escrito compose/pasada110_fabrica_crudo.json  ({len(todas_fichas)} fichas)")
