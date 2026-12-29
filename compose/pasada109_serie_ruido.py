#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido de la pasada 109 (travel). Obligacion 114: SE EJECUTA, NO SE PREDICE.
ID por OBLIGACION 124: `pasada108_ruido_resultado.json` campo `serie` = 48  =>  ID = 49.
NO de `rotation.json` (campo `travel` = 23, 26 ids por debajo).

AGUJAS: `109-P4`, las TRES variantes de la nominacion 4 para desambiguar `SIRI`.
🔴 `107-D8`: `total_count == 0` => AGUJA MAL FORMADA, no inventario ausente.
🔴 `108-D6`: NO se usa `curl https://github.com/<slug>` (403 UNIVERSAL). Canal: search/repositories.
"""
import subprocess, json, re, os, sys, statistics
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
from pasada109_admision_v2 import compuesto, LIMPIOS_11
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

prev = json.load(open("compose/pasada108_ruido_resultado.json", encoding="utf-8"))
serie_anterior = prev["serie"]; ID = serie_anterior + 1
campo = json.load(open("/home/user/globant-kb/rotation.json"))["noise_series_by_industry"]["travel"]
texto = {f: open(f, encoding="utf-8").read() for f in CONTENIDO}
reales = []
for f, t in texto.items():
    for m in re.finditer(r'[Ss]erie de ruido[^\n]{0,40}?#(\d{1,4})', t):
        if m.group(1) == str(ID): reales.append({"fichero": f, "contexto": m.group(0)})
print(f"=== SERIE DE RUIDO #{ID} (serie(108)={serie_anterior} + 1, obligacion 124)")
print(f"    campo `travel` de rotation.json = {campo}  ({ID-campo} ids por debajo: NO se usa)")
print(f"    usos previos como SERIE DE RUIDO: {len(reales)} => {'LIBRE ✅' if not reales else '🔴 YA USADO'}")
if reales: sys.exit("🔴 ABORTA: el id esta realmente usado")

ya = set()
for t in texto.values():
    ya |= {s.rstrip('.,);:') for s in re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', t)}
print(f"    slugs ya en la KB (los 8 ficheros): {len(ya)}")

def busca(q, n=30):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f",f"per_page={n}"],
                       capture_output=True, text=True, timeout=180)
    if p.returncode != 0: return None, f"ERROR rc={p.returncode}: {p.stderr[:160]}"
    try: return json.loads(p.stdout), None
    except Exception as e: return None, f"JSON invalido: {e}"

AGUJAS = ["SIRI NeTEx", "SIRI-SX", "SIRI realtime transport"]
sondas = []
for a in AGUJAS:
    d, err = busca(a)
    if err:
        print(f"\n--- aguja `{a}`: 🔴 {err}"); sondas.append({"aguja": a, "error": err}); continue
    items = d.get("items", [])
    si, no = [], []
    for it in items:
        slug = it["full_name"]; desc = (it.get("description") or "")
        ok, _ = compuesto(slug, desc, LIMPIOS_11, True)       # filtro v2 de ESTA pasada
        ok_viejo, _ = pertenece(slug, desc)
        fila = {"slug": slug, "estrellas": it["stargazers_count"], "desc": desc,
                "lic_api": (it.get("license") or {}).get("spdx_id"),
                "pushed_at": it.get("pushed_at"),
                "ya_en_la_kb": slug in ya, "admite_v2": ok, "admite_pertenece": ok_viejo}
        (si if ok else no).append(fila)
    est = [r["estrellas"] for r in si]
    s = {"aguja": a, "total_count": d.get("total_count"), "devueltos": len(items),
         "DOMINIO_si": len(si), "DOMINIO_no": len(no),
         "si_con_pertenece": sum(1 for r in si+no if r["admite_pertenece"]),
         "ya_en_la_kb": sum(1 for r in si if r["ya_en_la_kb"]),
         "NUEVOS_de_dominio": sum(1 for r in si if not r["ya_en_la_kb"]),
         "mediana_estrellas": statistics.median(est) if est else None, "si": si, "no": no}
    sondas.append(s)
    print(f"\n--- aguja `{a}`: total_count={s['total_count']} devueltos={s['devueltos']} "
          f"v2 si/no={s['DOMINIO_si']}/{s['DOMINIO_no']} (pertenece(): {s['si_con_pertenece']}) "
          f"ya_en_kb={s['ya_en_la_kb']} NUEVOS={s['NUEVOS_de_dominio']}")
    if s["total_count"] == 0:
        print("    🔴 `total_count` = 0: AGUJA MAL FORMADA, no inventario ausente (obligacion 82)")
    for r in si[:12]:
        print(f"    ✅ {r['slug']} [{r['estrellas']}★] lic_api={r['lic_api']} "
              f"push={(r['pushed_at'] or '')[:10]} ya={r['ya_en_la_kb']}")
        print(f"       :: {r['desc'][:140]}")

print(f"\n=== `109-P4a` variantes con total_count < 5.000 (la aguja desnuda dio 25.597):")
bajas = [s for s in sondas if isinstance(s.get("total_count"), int) and s["total_count"] < 5000]
print(f"    {len(bajas)} de 3  -> {[(s['aguja'], s['total_count']) for s in sondas if 'total_count' in s]}")
print(f"    bar: >= 2  =>  {'✅ ACIERTO' if len(bajas) >= 2 else '🔴 REFUTADA'}")
nue = sum(s.get("NUEVOS_de_dominio", 0) for s in sondas)
print(f"\n=== `109-P4b` NUEVOS de dominio para la KB: {nue}   bar: >= 1  =>"
      f" {'✅ ACIERTO' if nue >= 1 else '🔴 REFUTADA'}")
conf = [s for s in sondas if isinstance(s.get("total_count"), int)
        and s["total_count"] < 5000 and s.get("DOMINIO_si", 0) >= 1]
print(f"\n=== `109-P4c` variantes con total_count < 5.000 Y DOMINIO_si >= 1: {len(conf)}"
      f"   bar: >= 1  =>  {'✅ ACIERTO' if len(conf) >= 1 else '🔴 REFUTADA'}")

json.dump({"serie": ID, "id_publicado": ID, "serie_pasada_anterior": serie_anterior,
           "campo_rotation_json": campo, "ids_por_debajo_del_campo": ID - campo,
           "regla": "obligacion 124: serie(N-1) del ARTEFACTO + 1, nunca el campo",
           "slugs_ya_en_la_kb": len(ya), "sondas": sondas,
           "109-P4a": {"bajas": len(bajas), "bar": 2,
                       "veredicto": "ACIERTO" if len(bajas) >= 2 else "REFUTADA"},
           "109-P4b": {"nuevos": nue, "bar": 1,
                       "veredicto": "ACIERTO" if nue >= 1 else "REFUTADA"},
           "109-P4c": {"confirman": len(conf), "bar": 1,
                       "veredicto": "ACIERTO" if len(conf) >= 1 else "REFUTADA"}},
          open("compose/pasada109_ruido_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada109_ruido_resultado.json")
