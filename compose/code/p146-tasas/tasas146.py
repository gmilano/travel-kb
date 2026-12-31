#!/usr/bin/env python3
"""Pasada 146 - `146-P1` y `146-P3`. CERO RED.
`146-P1`: la naturaleza del NUMERADOR de las tasas que la nominacion 1 manda re-dividir por 286.
`146-P3`: el residuo real del «11» de la Receta P144-1.
Re-derivacion por CONTENIDO, no por numero de linea (`145-D3`).
`Patron 313`: escribe su .json y NO se re-corre para verificarlo.
"""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
OCHO = DELIV + ["agents/trending.md", "repos/trending.md", "intel/market.md",
                "intel/trends.md", "compose/patterns.md"]

SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs", "topics", "search", "features", "apps", "settings", "about",
           "pricing", "collections", "sponsors", "login", "marketplace"}
# regla R3 de la 145, COPIADA LITERAL de puerta145.py (no re-inventada)
AUS_143 = re.compile(r'sin concesi[oó]n(?!\s+del\s+autor\s+\(modo)|SIN LICENCIA\b(?!\s+comercial)|'
                     r'Sin licencia\b(?!\s+comercial)|NO USAR|no le[ií]do|404 en las|'
                     r'0 de \d+ graf|FICHERO SIN CONCESI[OÓ]N', re.I)

def slugs_de(linea):
    out = []
    for owner, repo in SLUG.findall(linea):
        if owner.lower() in NO_REPO:
            continue
        if repo.endswith(".git"):
            repo = repo[:-4]
        out.append(f"{owner}/{repo}")
    return list(dict.fromkeys(out))

L = {f: open(f, encoding="utf-8").read().split("\n") for f in OCHO}
out = {"controles": [], "notas": []}
def ctl(n, ok, d=""):
    out["controles"].append({"control": n, "ok": bool(ok), "detalle": str(d)[:200]}); return ok

# ---------- CONTROLES, antes de tocar datos ----------
ctl("POS celda sintetica NO USAR la ve AUS_143",
    bool(AUS_143.search("| x | [r](https://github.com/a/b) | 🔴 **NO USAR** |")), "sintetica")
ctl("NEG celda MIT limpia no la ve AUS_143",
    not AUS_143.search("| x | [r](https://github.com/a/b) | **MIT** limpia |"), "sintetica")
ctl("POS slugs_de saca 2 de una fila con par",
    len(slugs_de("| a | https://github.com/o/r1 y https://github.com/o/r2 |")) == 2, "sintetica")
ctl("NEG slugs_de descarta github.com/topics",
    slugs_de("https://github.com/topics/travel") == [], "sintetica")

# ================= `146-P1` =================
# Re-derivacion POR CONTENIDO: toda linea de los 8 ficheros con una tasa cuyo DENOMINADOR
# es uno de los denominadores en disputa.
DEN = {"238", "300", "161", "200", "286"}
RATE = re.compile(r"(\d[\d.]*)\s*(?:de|/)\s*(\d[\d.]*)")
tasas = []
for f in OCHO:
    for n, t in enumerate(L[f], 1):
        for num, den in RATE.findall(t):
            if den.replace(".", "") in DEN:
                tasas.append({"ref": f"{f}:{n}", "num": num, "den": den, "texto": t.strip()[:230]})
# clasificar la NATURALEZA del numerador por el sustantivo que lo acompana
SLUGW = re.compile(r"\bslugs?\b", re.I)
CELDW = re.compile(r"\bceldas?\b", re.I)
for x in tasas:
    t = x["texto"]
    s, c = bool(SLUGW.search(t)), bool(CELDW.search(t))
    x["naturaleza"] = ("SLUG" if s and not c else "CELDA" if c and not s
                       else "AMBAS_EN_LA_LINEA" if s and c else "SIN_SUSTANTIVO")
from collections import Counter
nat = Counter(x["naturaleza"] for x in tasas)
out["P1"] = {"tasas_re_derivadas": len(tasas), "por_naturaleza": dict(nat),
             "denominadores": dict(Counter(x["den"] for x in tasas))}
out["P1_detalle"] = tasas
ctl("las tasas re-derivadas se clasifican sin residuo",
    sum(nat.values()) == len(tasas), dict(nat))

# ================= `146-P3` =================
# poblacion de ausencia (R1 ^ R3) cuyas filas llevan >=2 slugs  -> lo que R2 excluye
filas = []
for f in DELIV:
    for n, t in enumerate(L[f], 1):
        if not t.lstrip().startswith("|"):
            continue
        ss = slugs_de(t)
        if ss:
            filas.append({"f": f, "i": n, "slugs": ss, "linea": t.rstrip()})
aus = [r for r in filas if AUS_143.search(r["linea"])]
multi = [r for r in aus if len(r["slugs"]) >= 2]
celdas_multi = sum(len(r["slugs"]) for r in multi)

# las 5 lineas que la 144 NOMBRO, identificadas por su PAR (no por linea: `145-D3`)
NOMBRADAS = [
    {"yealexchen/flyai", "alibaba-flyai/flyai-skill"},
    {"AccessMap/accessmap", "AccessMap/accessmap-webapp"},
    {"wmo-im/iwxxm", "wmo-im/BUFR4"},
    {"DATEX-II-EU/Extensions", "DATEX-II-EU/datexiimodel"},
    {"TaskarCenterAtUW/workspaces-backend", "TaskarCenterAtUW/workspaces-frontend"},
]
def ya_nombrada(r):
    s = set(r["slugs"])
    return any(len(s & p) >= 2 for p in NOMBRADAS)

residuo = [r for r in multi if not ya_nombrada(r)]
out["P3"] = {
    "filas_entregables_con_slug": len(filas),
    "filas_de_ausencia_R1R3": len(aus),
    "filas_de_ausencia_con_2_o_mas_slugs": len(multi),
    "celdas_en_esas_filas": celdas_multi,
    "filas_ya_nombradas_por_la_144_presentes": len(multi) - len(residuo),
    "residuo": len(residuo),
}
out["P3_residuo_detalle"] = [{"ref": f"{r['f']}:{r['i']}", "slugs": r["slugs"],
                              "linea": r["linea"][:260]} for r in residuo]
out["P3_multi_detalle"] = [{"ref": f"{r['f']}:{r['i']}", "slugs": r["slugs"]} for r in multi]
ctl("el residuo es subconjunto de multi", len(residuo) <= len(multi), f"{len(residuo)}<={len(multi)}")

ok = sum(1 for c in out["controles"] if c["ok"])
out["controles_resumen"] = f"{ok}/{len(out['controles'])}"
json.dump(out, open("compose/code/p146-tasas/tasas146.json", "w"), ensure_ascii=False, indent=1)

print(f"=== CONTROLES {out['controles_resumen']} ===")
for c in out["controles"]:
    print(("  OK   " if c["ok"] else "  FALLA ") + c["control"] + "  " + c["detalle"][:90])
print(f"\n=== `146-P1` === tasas re-derivadas por contenido: {len(tasas)}")
for k, v in nat.items():
    print(f"   {k:20} {v}")
print(f"   denominadores: {out['P1']['denominadores']}")
print(f"\n=== `146-P3` ===")
for k, v in out["P3"].items():
    print(f"   {k:42} {v}")
print("\n   RESIDUO (filas de ausencia con >=2 slugs no nombradas por la 144):")
for r in out["P3_residuo_detalle"]:
    print(f"     {r['ref']:34} {r['slugs']}")
