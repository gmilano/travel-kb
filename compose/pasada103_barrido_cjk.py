#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""NOMINACION 2 de la 102: EL BARRIDO EN CHINO, JAPONES Y COREANO. pasada 103 (travel).
`103-P2a` (el canal) / `103-P2b` (proporcion de nuevos) / `103-P2c` (atribucion a APAC).

🔴 Riesgo declarado de antemano por la propia nominacion: `gh api` puede no indexar CJK.
   La sonda de ruido #43 ya lo midio ANTES (aguja `旅游`: total_count 8.863, 30/30 de
   DOMINIO) -- por eso `103-P2a` se corre sabiendo que el canal responde.
🔴 `102-D1`: FRONTERA DE PALABRA en todo marcador. Para CJK no hay frontera de palabra
   latina: la pertenencia por ideograma se declara como SUBCADENA, explicitamente.
"""
import subprocess, json, re, os, time
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import importlib.util
def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m); return m
ad = carga("compose/pasada103_antidominio.py", "ad")

FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
CORPUS = " ".join(open(f, encoding='utf-8').read() for f in FICHEROS).lower()

AGUJAS = [("旅游","zh: turismo"), ("酒店","zh: hotel"), ("机票","zh: billete de avion"),
          ("旅行代理","zh: agencia de viajes"), ("民宿","zh: alojamiento/minshuku"),
          ("ホテル予約","ja: reserva de hotel"), ("航空券","ja: billete de avion"),
          ("여행","ko: viaje"), ("호텔 예약","ko: reserva de hotel")]
# ideogramas de dominio: SUBCADENA DECLARADA (no hay frontera de palabra en CJK)
CJK_DOMINIO = ["旅游","旅行","酒店","机票","民宿","航空","ホテル","予約","航空券","旅館",
               "観光","여행","호텔","항공","숙소","예약","飛行","訂房","訂票","出行","景点","攻略"]
# marcadores de REGION por ARTEFACTO (nunca por antroponimo -- `102-D1`)
APAC_MARCA = ["携程","ctrip","飞猪","fliggy","去哪儿","qunar","美团","meituan","马蜂窝",
              "同程","艺龙","elong","支付宝","alipay","微信","wechat","高德","amap",
              "百度地图","jalan","rakuten","楽天","じゃらん","yanolja","야놀자",
              "interpark","12306","铁路","新干线","新幹線","korail","oktoberfest_no"]
PUSHED = "pushed:>2026-06-01"

def api(q, per=50):
    p = subprocess.run(["gh","api","-X","GET","search/repositories",
                        "-f","q="+q, "-f","per_page=%d"%per, "-f","sort=stars"],
                       capture_output=True, text=True, timeout=180)
    if p.returncode != 0: return {"__error__": (p.stderr or "")[:300]}
    try: return json.loads(p.stdout or "{}")
    except Exception as e: return {"__error__": str(e)[:200]}

items, errores, por_aguja = {}, [], {}
for a, sig in AGUJAS:
    d = api(a + " " + PUSHED)
    if "__error__" in d:
        errores.append({"aguja": a, "error": d["__error__"]}); por_aguja[a] = None; continue
    got = d.get("items", []) or []
    por_aguja[a] = {"significado": sig, "total_count": d.get("total_count"),
                    "devueltos": len(got)}
    for it in got:
        items.setdefault(it["full_name"], it)
    time.sleep(2)

def es_cjk_dominio(txt):
    return [w for w in CJK_DOMINIO if w in txt]

clas = {"industria": {}, "descartes": {}}
for slug, it in items.items():
    desc = it.get("description") or ""
    txt = slug + " " + desc
    cjk = es_cjk_dominio(txt)
    ok_lat, mot = ad.pertenece(slug, desc)
    ok = bool(cjk) or ok_lat
    # anti-dominio TAMBIEN sobre el resultado CJK (Gran Turismo etc.)
    if mot["anti"]: ok = False
    reg = sorted({w for w in APAC_MARCA if w.lower() in txt.lower()})
    ent = {"slug": slug, "stars": it.get("stargazers_count"),
           "lic_api": (it.get("license") or {}).get("spdx_id"),
           "desc": desc[:160], "pushed": (it.get("pushed_at") or "")[:10],
           "lenguaje": it.get("language"),
           "cjk_dominio": cjk[:6], "anti": mot["anti"][:4],
           "marca_region_artefacto": reg,
           "ya_en_corpus": slug.lower() in CORPUS}
    (clas["industria"] if ok else clas["descartes"])[slug] = ent

ind = clas["industria"]
nuevos = {k: v for k, v in ind.items() if not v["ya_en_corpus"]}
apac = {k: v for k, v in nuevos.items()
        if v["marca_region_artefacto"] or v["cjk_dominio"]}
res = {
 "103-P2a": {"items_totales_devueltos": len(items),
   "veredicto": "ACIERTO" if len(items) >= 1 else "REFUTADA (limite de API, no ausencia)"},
 "103-P2b": {"industria": len(ind), "nuevos": len(nuevos),
   "proporcion_nuevos": round(len(nuevos)/len(ind), 4) if ind else None,
   "bar_sellado": ">= 0,50",
   "veredicto": ("ACIERTO" if ind and (len(nuevos)/len(ind)) >= 0.50 else "REFUTADA")},
 "103-P2c": {"atribuibles_APAC_por_artefacto": len(apac),
   "bar_sellado": ">= 1", "SIN_piso_de_estrellas": True,
   "veredicto": "ACIERTO" if len(apac) >= 1 else "REFUTADA"},
 "descartados_n": len(clas["descartes"]),
 "suma_comprobada": len(ind) + len(clas["descartes"]),
 "por_aguja": por_aguja, "errores": errores,
 "industria": ind, "descartes": clas["descartes"],
}
json.dump(res, open("compose/pasada103_barrido_cjk.json", "w", encoding='utf-8'),
          ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items()
                  if k not in ("industria","descartes")}, ensure_ascii=False, indent=1))
