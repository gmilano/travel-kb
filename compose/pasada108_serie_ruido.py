#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido de la pasada 108 (travel). Obligacion 114: SE EJECUTA, NO SE PREDICE.

EL ID SE DERIVA EN CODIGO por OBLIGACION 124:
   `compose/pasada107_ruido_resultado.json` campo `serie` = 47  =>  ID = 48
NO de `rotation.json` (campo `travel` = 23, 25 ids por debajo).
La cadena de arriba, el `print` y el `json.dump` dicen los tres 107 -> 48 -> pasada108 (`106-D4`).

AGUJAS: las SEIS normas de transporte de la nominacion 3 de la 107, nunca sondeadas.
  `ATOC CIF`, `SIRI`, `TransModel`, `DATEX II`, `IATA ONE Order`, `EDIFACT PNR`.
  Miden `108-P2a/b/c`. Se imprimen tambien los NO con su descripcion (`100-D5`/`Patron 136`).
🔴 `107-D8`-evitado: se comprueba `total_count == 0` => AGUJA MAL FORMADA, no inventario ausente.
"""
import subprocess, json, re, os, sys, statistics
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

prev = json.load(open("compose/pasada107_ruido_resultado.json", encoding="utf-8"))
serie_anterior = prev["serie"]; ID = serie_anterior + 1
campo = json.load(open("/home/user/globant-kb/rotation.json"))["noise_series_by_industry"]["travel"]

texto = {f: open(f, encoding="utf-8").read() for f in CONTENIDO}
crudos, reales = [], []
for f, t in texto.items():
    for m in re.finditer(re.escape(f"#{ID}"), t):
        sig = t[m.end():m.end()+1]
        crudos.append({"fichero": f, "contexto": t[max(0,m.start()-60):m.end()+25].replace("\n"," "),
                       "caracter_siguiente": sig, "ES_PREFIJO_DE_OTRO_ID": sig.isdigit()})
    for m in re.finditer(r'[Ss]erie de ruido[^\n]{0,40}?#(\d{1,4})', t):
        if m.group(1) == str(ID): reales.append({"fichero": f, "contexto": m.group(0)})
print(f"=== SERIE DE RUIDO #{ID} (serie(107)={serie_anterior} + 1, obligacion 124)")
print(f"    campo `travel` de rotation.json = {campo}  ({ID-campo} ids por debajo: NO se usa)")
print(f"    aciertos CRUDOS por subcadena `#{ID}`: {len(crudos)}")
for c in crudos:
    print(f"      {'🔴 FALSO POSITIVO (prefijo)' if c['ES_PREFIJO_DE_OTRO_ID'] else '⚠️ USO REAL'}"
          f" en {c['fichero']}: ...{c['contexto']}...")
print(f"    aciertos como SERIE DE RUIDO: {len(reales)} => {'LIBRE' if not reales else '🔴 YA USADO'}")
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

AGUJAS = ["ATOC CIF", "SIRI", "TransModel", "DATEX II", "IATA ONE Order", "EDIFACT PNR"]
sondas = []
for a in AGUJAS:
    d, err = busca(a)
    if err:
        print(f"\n--- aguja `{a}`: 🔴 {err}")
        sondas.append({"aguja": a, "error": err}); continue
    items = d.get("items", [])
    si, no = [], []
    for it in items:
        slug = it["full_name"]; desc = (it.get("description") or "")
        ok, motivo = pertenece(slug, desc)
        fila = {"slug": slug, "estrellas": it["stargazers_count"], "desc": desc,
                "lic_api": (it.get("license") or {}).get("spdx_id"),
                "ya_en_la_kb": slug in ya, "motivo": motivo}
        (si if ok else no).append(fila)
    est = [r["estrellas"] for r in si]
    med = statistics.median(est) if est else None
    s = {"aguja": a, "total_count": d.get("total_count"), "devueltos": len(items),
         "DOMINIO_si": len(si), "DOMINIO_no": len(no),
         "ya_en_la_kb": sum(1 for r in si if r["ya_en_la_kb"]),
         "NUEVOS_de_dominio": sum(1 for r in si if not r["ya_en_la_kb"]),
         "mediana_estrellas": med, "si": si, "no": no}
    sondas.append(s)
    print(f"\n--- aguja `{a}`: total_count={s['total_count']} devueltos={s['devueltos']} "
          f"DOMINIO si/no={s['DOMINIO_si']}/{s['DOMINIO_no']} ya_en_kb={s['ya_en_la_kb']} "
          f"NUEVOS={s['NUEVOS_de_dominio']} mediana★={med}")
    if s["total_count"] == 0:
        print("    🔴 `total_count` = 0: AGUJA MAL FORMADA, no inventario ausente (obligacion 82)")
    for r in si[:10]:
        print(f"    ✅ {r['slug']} [{r['estrellas']}★] lic_api={r['lic_api']} ya={r['ya_en_la_kb']}")
        print(f"       :: {r['desc'][:150]}")
    for r in no[:6]:
        print(f"    ❌ {r['slug']} [{r['estrellas']}★] motivo={r['motivo']}")
        print(f"       :: {r['desc'][:120]}")

dom = sum(s.get("DOMINIO_si",0) for s in sondas)
nue = sum(s.get("NUEVOS_de_dominio",0) for s in sondas)
flacas = sum(1 for s in sondas if s.get("DOMINIO_si",0) < 5)
print(f"\n=== 108-P2a dominio sumado = {dom}  (bar: clase DECENAS 10-99)")
print(f"=== 108-P2b NUEVOS para la KB = {nue}  (bar: >= 5)")
print(f"=== 108-P2c agujas con < 5 de dominio = {flacas} de 6  (bar: entre 1 y 4)")
json.dump({"serie": ID, "id_publicado": ID, "serie_pasada_anterior": serie_anterior,
           "campo_rotation_json": campo, "ids_por_debajo_del_campo": ID - campo,
           "regla": "obligacion 124: serie(N-1) del ARTEFACTO + 1, nunca la forma tipografica ni el campo",
           "colision_cruda": crudos, "colision_real": reales,
           "slugs_ya_en_la_kb": len(ya), "sondas": sondas,
           "108-P2a_dominio": dom, "108-P2b_nuevos": nue, "108-P2c_agujas_flacas": flacas},
          open("compose/pasada108_ruido_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada108_ruido_resultado.json")
