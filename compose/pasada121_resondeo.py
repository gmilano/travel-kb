#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-sondeo de la pasada 121 (travel). CON RED.

Puntua `121-P1`, `121-P1b`, `121-P2` y `121-P5`, todas selladas en
`compose/predictions_pasada121.md` (commit 6d017b4, ANTERIOR a este fichero).

Decisiones de instrumento, declaradas:
 - `curl -s -o /dev/null -w '%{http_code}'` para el codigo, NUNCA `curl -sI`
   (16 pasadas de la flota midiendo 403 en `-I`; aqui ademas `-I` a traves del
   proxy devuelve el 200 del CONNECT, que es PEOR que un 403: miente en
   direccion permisiva).
 - UNA SOLA RAMA por slug, la que `pasada120_alias.json` MIDIO con `ls-remote`.
 - 118-D3: ninguna familia por subcadena; se reutiliza `familias_in` del modulo
   leido, y si no hay familia se dice FAMILIA DESCONOCIDA, no «no concede».
 - 117-D: un 404 es «ausente en esta ruta», NUNCA «sin concesion».
 - Los errores de transporte se cuentan APARTE y se declaran (condicion de
   NO PUNTUABLE de `121-P1`: > 5 % de 1430).
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "compose"))
from lector_concesion_mod import NOMBRES   # 26 nombres, leidos del modulo

alias = json.load(open(os.path.join(RAIZ, "compose/pasada120_alias.json"), encoding='utf-8'))
RAMA = {d["slug"]: d["ramas"] for d in alias["filas"]}
RESUELVEN = sorted([s for s, r in RAMA.items() if r])          # 55
SIN_RAMA  = sorted([s for s, r in RAMA.items() if not r])      # 1: etalab

res119 = json.load(open(os.path.join(RAIZ, "compose/pasada119_resondeo.json"), encoding='utf-8'))
CON_MANIFIESTO_11 = sorted([f["slug"] for f in res119["filas"]
                            if f["ficheros_hallados_en_10_rutas"] > 0])

def get(url, cuerpo=False):
    """Devuelve (codigo, texto|None). Codigo '000' = error de transporte."""
    if cuerpo:
        p = subprocess.run(["curl", "-s", "-w", "\n%{http_code}", "--max-time", "25", url],
                           capture_output=True, text=True)
        o = p.stdout.rsplit("\n", 1)
        if len(o) != 2: return ("000", None)
        return (o[1].strip(), o[0])
    p = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                        "--max-time", "25", url], capture_output=True, text=True)
    return (p.stdout.strip() or "000", None)

RAW = "https://raw.githubusercontent.com/%s/%s/%s"

# ---------- controles del operador en los DOS sentidos, ANTES de usar nada ----------
CTRL = {
  "positivo_concesion_conocida": get(RAW % ("TelivityAI/otaip", "main", "LICENSE"))[0],
  "negativo_ruta_inventada":     get(RAW % ("TelivityAI/otaip", "main", "NO_EXISTE_XYZ"))[0],
  "negativo_repo_inventado":     get(RAW % ("gmilano/no-existe-xyz-121", "main", "LICENSE"))[0],
}

# ---------- 121-P1: los 55, 26 nombres, UNA rama medida ----------
def sonda_p1(slug):
    rama = RAMA[slug][0]
    hallados, err = [], 0
    for n in NOMBRES:
        c, _ = get(RAW % (slug, rama, n))
        if c == "200":
            c2, cuerpo = get(RAW % (slug, rama, n), cuerpo=True)
            hallados.append({"ruta": n, "rama": rama, "bytes": len(cuerpo or ""),
                             "primeros_200B": (cuerpo or "")[:200]})
        elif c not in ("404",):
            err += 1
    return {"slug": slug, "rama_medida": rama, "rutas_sondeadas": len(NOMBRES),
            "CUERPOS_HALLADOS": hallados, "errores_de_transporte": err}

with ThreadPoolExecutor(max_workers=12) as ex:
    P1 = list(ex.map(sonda_p1, RESUELVEN))

pet_p1 = len(RESUELVEN) * len(NOMBRES)
err_p1 = sum(f["errores_de_transporte"] for f in P1)
cuerpos_p1 = sum(len(f["CUERPOS_HALLADOS"]) for f in P1)
slugs_con_cuerpo = [f["slug"] for f in P1 if f["CUERPOS_HALLADOS"]]

# ---------- 121-P1b: etalab, sus cabezas REALES ----------
P1B = {"slug": SIN_RAMA[0] if SIN_RAMA else None}
if SIN_RAMA:
    s = SIN_RAMA[0]
    ls = subprocess.run(["git", "ls-remote", "--heads", "https://github.com/%s" % s],
                        capture_output=True, text=True)
    cabezas = [l.split("refs/heads/")[1] for l in ls.stdout.splitlines() if "refs/heads/" in l]
    P1B["cabezas"] = cabezas
    P1B["n_cabezas"] = len(cabezas)
    hall = []
    def sonda_1b(par):
        cab, n = par
        c, _ = get(RAW % (s, cab, n))
        if c == "200":
            _, cuerpo = get(RAW % (s, cab, n), cuerpo=True)
            return {"cabeza": cab, "ruta": n, "bytes": len(cuerpo or ""),
                    "primeros_300B": (cuerpo or "")[:300]}
        return None
    pares = [(cab, n) for cab in cabezas for n in NOMBRES]
    with ThreadPoolExecutor(max_workers=12) as ex:
        hall = [h for h in ex.map(sonda_1b, pares) if h]
    P1B["peticiones"] = len(pares)
    P1B["CUERPOS_HALLADOS"] = hall
    P1B["n_cuerpos"] = len(hall)

# ---------- 121-P2: README, declaracion sin concesion ----------
RE_SEC   = re.compile(r'^#{1,4}\s*Licen[cs]e\b', re.IGNORECASE | re.MULTILINE)
RE_BADGE = re.compile(r'img\.shields\.io/[^)\s]*[Ll]icen[cs]e|badge/[Ll]icen[cs]e|'
                      r'shields\.io/github/license', re.IGNORECASE)
# control del operador en los dos sentidos (obligacion 140)
CTRL["P2_seccion_positivo"] = bool(RE_SEC.search("algo\n## License\nMIT\n"))
CTRL["P2_seccion_negativo"] = bool(RE_SEC.search("se licencia bajo MIT en prosa"))
CTRL["P2_badge_positivo"]   = bool(RE_BADGE.search("![](https://img.shields.io/badge/License-MIT-green)"))
CTRL["P2_badge_negativo"]   = bool(RE_BADGE.search("![](https://img.shields.io/badge/build-passing-green)"))

def sonda_p2(slug):
    rama = RAMA[slug][0] if RAMA[slug] else None
    if not rama:
        return {"slug": slug, "rama_medida": None, "README": "sin rama que sondear"}
    c, cuerpo = get(RAW % (slug, rama, "README.md"), cuerpo=True)
    if c != "200":
        return {"slug": slug, "rama_medida": rama, "README_http": c, "tiene_README": False}
    sec = RE_SEC.findall(cuerpo or "")
    bad = RE_BADGE.findall(cuerpo or "")
    # que dice la seccion: primeras lineas tras la cabecera
    cuerpo_sec = None
    if sec:
        m = RE_SEC.search(cuerpo)
        cuerpo_sec = cuerpo[m.end():m.end()+180].strip()
    return {"slug": slug, "rama_medida": rama, "README_http": c, "tiene_README": True,
            "bytes": len(cuerpo or ""),
            "SECCION_LICENCIA": bool(sec), "BADGE_LICENCIA": bool(bad),
            "DECLARA": bool(sec or bad),
            "cuerpo_de_la_seccion": cuerpo_sec,
            "badge_hallado": bad[:2]}

TODOS_56 = sorted(RAMA)
with ThreadPoolExecutor(max_workers=12) as ex:
    P2 = list(ex.map(sonda_p2, TODOS_56))
declaran = [f["slug"] for f in P2 if f.get("DECLARA")]
con_readme = [f["slug"] for f in P2 if f.get("tiene_README")]

# ---------- 121-P5: los 11 manifiestos, clave `license` ----------
MANIF = ["package.json", "pyproject.toml"]
RE_PKG_LIC = re.compile(r'"license"\s*:', re.IGNORECASE)
RE_PYP_LIC = re.compile(r'^\s*license\s*=|^\s*license\s*=\s*\{', re.IGNORECASE | re.MULTILINE)
CTRL["P5_pkg_positivo"] = bool(RE_PKG_LIC.search('{"name":"x","license":"MIT"}'))
CTRL["P5_pkg_negativo"] = bool(RE_PKG_LIC.search('{"name":"x","licenseCheck":true}'.replace('licenseCheck','licence_note')))
CTRL["P5_pyp_positivo"] = bool(RE_PYP_LIC.search('[project]\nlicense = "MIT"\n'))
CTRL["P5_pyp_negativo"] = bool(RE_PYP_LIC.search('[project]\nname = "x"\n'))

def sonda_p5(slug):
    rama = RAMA[slug][0] if RAMA[slug] else None
    out = {"slug": slug, "rama_medida": rama, "manifiestos": []}
    if not rama: return out
    for m in MANIF:
        c, cuerpo = get(RAW % (slug, rama, m), cuerpo=True)
        if c != "200": continue
        tiene = bool(RE_PKG_LIC.search(cuerpo)) if m == "package.json" \
                else bool(RE_PYP_LIC.search(cuerpo))
        val = None
        if tiene:
            mm = (re.search(r'"license"\s*:\s*("[^"]*"|\{[^}]*\})', cuerpo) if m == "package.json"
                  else re.search(r'^\s*license\s*=\s*(.+)$', cuerpo, re.MULTILINE))
            val = mm.group(1).strip()[:120] if mm else None
        out["manifiestos"].append({"fichero": m, "bytes": len(cuerpo),
                                   "TIENE_CLAVE_LICENSE": tiene, "valor": val})
    out["ALGUNA_CLAVE"] = any(x["TIENE_CLAVE_LICENSE"] for x in out["manifiestos"])
    return out

with ThreadPoolExecutor(max_workers=8) as ex:
    P5 = list(ex.map(sonda_p5, CON_MANIFIESTO_11))
p5_con_clave = [f["slug"] for f in P5 if f.get("ALGUNA_CLAVE")]

out = {
 "CONTROLES_DEL_OPERADOR": CTRL,
 "121_P1": {
   "cota": "aparecen 0 cuerpos de concesion al re-sondear los 55 con la rama MEDIDA",
   "poblacion": len(RESUELVEN), "nombres_sondeados": len(NOMBRES),
   "peticiones": pet_p1,
   "errores_de_transporte": err_p1,
   "umbral_de_NO_PUNTUABLE_5pc": round(0.05 * pet_p1, 1),
   "CUERPOS_HALLADOS_TOTAL": cuerpos_p1,
   "slugs_con_cuerpo": slugs_con_cuerpo,
   "VEREDICTO": ("NO PUNTUABLE" if err_p1 > 0.05 * pet_p1
                 else ("ACIERTO" if cuerpos_p1 == 0 else "REFUTADA")),
   "filas": P1,
 },
 "121_P1b": dict(P1B, cota="sondeando sus cabezas REALES aparece >= 1 cuerpo de concesion",
                 VEREDICTO=("ACIERTO" if P1B.get("n_cuerpos", 0) >= 1 else "REFUTADA")),
 "121_P2": {
   "cota": ">= 8 de los 56 declaran licencia en README sin tener fichero de concesion",
   "denominador": len(TODOS_56),
   "con_README": len(con_readme),
   "DECLARAN": len(declaran), "quienes_declaran": declaran,
   "solo_seccion": [f["slug"] for f in P2 if f.get("SECCION_LICENCIA") and not f.get("BADGE_LICENCIA")],
   "solo_badge":   [f["slug"] for f in P2 if f.get("BADGE_LICENCIA") and not f.get("SECCION_LICENCIA")],
   "ambos":        [f["slug"] for f in P2 if f.get("BADGE_LICENCIA") and f.get("SECCION_LICENCIA")],
   "VEREDICTO": "ACIERTO" if len(declaran) >= 8 else "REFUTADA",
   "filas": P2,
 },
 "121_P5": {
   "cota": "<= 2 de los 11 tienen clave `license` en su manifiesto",
   "denominador": len(CON_MANIFIESTO_11),
   "CON_CLAVE": len(p5_con_clave), "quienes": p5_con_clave,
   "VEREDICTO": "ACIERTO" if len(p5_con_clave) <= 2 else "REFUTADA",
   "filas": P5,
 },
 "AVISO_OBLIGADO": ("ausencia aqui = «ausente en 26 rutas» (26 nombres x 1 rama MEDIDA), "
                    "NUNCA «sin concesion». La 117 sondeo 62 = 2 x (26+5)."),
}
print(json.dumps(out, ensure_ascii=False, indent=1))
