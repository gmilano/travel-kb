#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-sondeo CORREGIDO de la pasada 121 (travel). CON RED.

🔴 `121-D2`, que es el hallazgo de método de esta pasada: la v1 de este instrumento
declaraba «UNA SOLA RAMA por slug, la que `pasada120_alias.json` MIDIO» e implementaba
`RAMA[slug][0]`, que es la PRIMERA ALFABETICAMENTE. Para los 42 slugs de una sola rama
las dos cosas coinciden; para los **14 que tienen mas de una** NO, y el sondeo salio a
`gh-pages`, a `dependabot/pip/cryptography-41.0.6`, a `chore/landing-copy-align-eu` y a
`TimerShit#noideawhatimdoing`. **La regla declarada y la regla implementada eran
distintas y el veredicto salio igual (ACIERTO en 0), que es lo que lo hacia invisible.**
Misma familia que `120-D1`.

🔴 `121-D3`: la v1 definia la poblacion de `121-P1b` como «los slugs con `ramas` vacia»,
pero el artefacto de la 120 guarda las CABEZAS REALES, asi que
`etalab/transport-profil-netex-fr` tiene 12 y nunca entro. **`121-P1b` se puntuo
REFUTADA habiendo leido CERO bytes de su propio objetivo.** Un veredicto negativo de un
instrumento que no midio nada es la familia de `119-D1` / `89-D2`.

Regla correcta, implementada aqui y declarada una sola vez:
  MAIN_ONLY        -> `main`
  MASTER_ONLY      -> `master`
  NI_MAIN_NI_MASTER-> TODAS las cabezas
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "compose"))
from lector_concesion_mod import NOMBRES

alias = json.load(open(os.path.join(RAIZ, "compose/pasada120_alias.json"), encoding='utf-8'))
FILAS = {d["slug"]: d for d in alias["filas"]}

def rama_correcta(slug):
    c = FILAS[slug]["CLASE"]
    if c == "MAIN_ONLY":   return ["main"]
    if c == "MASTER_ONLY": return ["master"]
    if c == "AMBAS":       return ["main"]
    return FILAS[slug]["ramas"]          # NI_MAIN_NI_MASTER: todas

CON_RAMA_CANONICA = sorted([s for s in FILAS if FILAS[s]["CLASE"] in
                            ("MAIN_ONLY", "MASTER_ONLY", "AMBAS")])          # 55
SIN_RAMA_CANONICA = sorted([s for s in FILAS if FILAS[s]["CLASE"] == "NI_MAIN_NI_MASTER"])  # 1

# los 14 que la v1 sondeo mal, nombrados
MAL_SONDEADOS_V1 = sorted([s for s in FILAS if FILAS[s]["n_ramas"] > 1])

def get(url, cuerpo=False):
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

CTRL = {
  "positivo_concesion_conocida_espera_200": get(RAW % ("TelivityAI/otaip", "main", "LICENSE"))[0],
  "negativo_ruta_inventada_espera_404":     get(RAW % ("TelivityAI/otaip", "main", "NO_EXISTE_XYZ"))[0],
  "negativo_repo_inventado_espera_404":     get(RAW % ("gmilano/no-existe-xyz-121", "main", "LICENSE"))[0],
  "positivo_rama_rara_de_repo_vivo_espera_200":
      get(RAW % ("public-transport/transitous", "main", "README.md"))[0],
}

# ---------- 121-P1 CORREGIDA: 55 slugs, rama CANONICA, 26 nombres ----------
def sonda(slug, rama):
    hall, err = [], 0
    for n in NOMBRES:
        c, _ = get(RAW % (slug, rama, n))
        if c == "200":
            _, cuerpo = get(RAW % (slug, rama, n), cuerpo=True)
            hall.append({"ruta": n, "rama": rama, "bytes": len(cuerpo or ""),
                         "primeros_300B": (cuerpo or "")[:300]})
        elif c != "404":
            err += 1
    return hall, err

def sonda_p1(slug):
    rama = rama_correcta(slug)[0]
    hall, err = sonda(slug, rama)
    return {"slug": slug, "rama_CANONICA": rama, "CLASE": FILAS[slug]["CLASE"],
            "n_ramas_del_repo": FILAS[slug]["n_ramas"],
            "rama_que_sondeo_la_v1": FILAS[slug]["ramas"][0],
            "la_v1_sondeo_la_rama_equivocada": FILAS[slug]["ramas"][0] != rama,
            "rutas_sondeadas": len(NOMBRES),
            "CUERPOS_HALLADOS": hall, "errores_de_transporte": err}

with ThreadPoolExecutor(max_workers=12) as ex:
    P1 = list(ex.map(sonda_p1, CON_RAMA_CANONICA))

pet = len(CON_RAMA_CANONICA) * len(NOMBRES)
err = sum(f["errores_de_transporte"] for f in P1)
cue = sum(len(f["CUERPOS_HALLADOS"]) for f in P1)
con_cuerpo = [f["slug"] for f in P1 if f["CUERPOS_HALLADOS"]]
corregidos = [f["slug"] for f in P1 if f["la_v1_sondeo_la_rama_equivocada"]]

# ---------- 121-P1b CORREGIDA: etalab, sus 12 cabezas REALES ----------
P1B = {}
if SIN_RAMA_CANONICA:
    s = SIN_RAMA_CANONICA[0]
    ls = subprocess.run(["git", "ls-remote", "--heads", "https://github.com/%s" % s],
                        capture_output=True, text=True)
    vivas = [l.split("refs/heads/")[1] for l in ls.stdout.splitlines() if "refs/heads/" in l]
    selladas = FILAS[s]["ramas"]
    def una(par):
        cab, n = par
        c, _ = get(RAW % (s, cab, n))
        if c == "200":
            _, cuerpo = get(RAW % (s, cab, n), cuerpo=True)
            return {"cabeza": cab, "ruta": n, "bytes": len(cuerpo or ""),
                    "primeros_300B": (cuerpo or "")[:300]}
        return None
    pares = [(cab, n) for cab in vivas for n in NOMBRES]
    with ThreadPoolExecutor(max_workers=12) as ex:
        hall = [h for h in ex.map(una, pares) if h]
    # control positivo: el repo esta vivo en al menos una cabeza
    ctrl_vivo = get(RAW % (s, vivas[0], "README.md"))[0] if vivas else "sin cabezas"
    P1B = {"slug": s, "cabezas_selladas_por_la_120": len(selladas),
           "cabezas_vivas_hoy": len(vivas), "cabezas": vivas,
           "las_cabezas_coinciden_con_el_sello": sorted(vivas) == sorted(selladas),
           "peticiones": len(pares), "control_README_en_primera_cabeza": ctrl_vivo,
           "CUERPOS_HALLADOS": hall, "n_cuerpos": len(hall)}

# ---------- 121-P2 CORREGIDA: README en la rama CANONICA ----------
RE_SEC   = re.compile(r'^#{1,4}\s*\**\s*Licen[cs]e', re.IGNORECASE | re.MULTILINE)
RE_BADGE = re.compile(r'img\.shields\.io/[^)\s]*[Ll]icen[cs]e|badge/[Ll]icen[cs]e|'
                      r'shields\.io/github/license', re.IGNORECASE)
CTRL["P2_seccion_positivo"] = bool(RE_SEC.search("algo\n## License\nMIT\n"))
CTRL["P2_seccion_negativo"] = bool(RE_SEC.search("se licencia bajo MIT en prosa"))
CTRL["P2_badge_positivo"]   = bool(RE_BADGE.search("![](https://img.shields.io/badge/License-MIT-green)"))
CTRL["P2_badge_negativo"]   = bool(RE_BADGE.search("![](https://img.shields.io/badge/build-passing-green)"))
# tercer canal, declarado: MIT/Apache en PROSA sin seccion ni badge (117-D: «MIT en prosa»)
RE_PROSA = re.compile(r'(?:under|licensed under|bajo)\s+(?:the\s+)?'
                      r'(MIT|Apache[- ]?2\.0|BSD[- ]?\d|GPL|AGPL|ISC)\b', re.IGNORECASE)
CTRL["P2_prosa_positivo"] = bool(RE_PROSA.search("FlyAI is fully open source under the MIT license"))
CTRL["P2_prosa_negativo"] = bool(RE_PROSA.search("under the bridge there is a license plate"))

def sonda_p2(slug):
    ramas = rama_correcta(slug)
    for rama in ramas:
        c, cuerpo = get(RAW % (slug, rama, "README.md"), cuerpo=True)
        if c == "200":
            sec, bad = RE_SEC.findall(cuerpo), RE_BADGE.findall(cuerpo)
            pro = RE_PROSA.findall(cuerpo)
            cs = None
            if sec:
                m = RE_SEC.search(cuerpo); cs = cuerpo[m.end():m.end()+200].strip()
            return {"slug": slug, "rama_CANONICA": rama, "tiene_README": True,
                    "bytes": len(cuerpo),
                    "SECCION_LICENCIA": bool(sec), "BADGE_LICENCIA": bool(bad),
                    "PROSA_LICENCIA": bool(pro), "familias_en_prosa": sorted(set(x.upper() for x in pro)),
                    "DECLARA_seccion_o_badge": bool(sec or bad),
                    "DECLARA_cualquier_canal": bool(sec or bad or pro),
                    "cuerpo_de_la_seccion": cs, "badge_hallado": bad[:2]}
    return {"slug": slug, "rama_CANONICA": ramas[0] if ramas else None,
            "tiene_README": False, "README_http": c}

with ThreadPoolExecutor(max_workers=12) as ex:
    P2 = list(ex.map(sonda_p2, sorted(FILAS)))
decl_sb = [f["slug"] for f in P2 if f.get("DECLARA_seccion_o_badge")]
decl_any = [f["slug"] for f in P2 if f.get("DECLARA_cualquier_canal")]
con_rd = [f["slug"] for f in P2 if f.get("tiene_README")]

out = {
 "POR_QUE_EXISTE_ESTE_FICHERO": ("la v1 (`pasada121_resondeo.py`) declaraba una regla de rama "
   "e implementaba otra (121-D2) y definio mal la poblacion de 121-P1b (121-D3). Los dos "
   "ficheros se conservan: el veredicto que vale es el de ESTE."),
 "CONTROLES_DEL_OPERADOR": CTRL,
 "121_D2_DANO_MEDIDO": {
   "slugs_con_mas_de_una_rama": len(MAL_SONDEADOS_V1),
   "fraccion_del_censo": "%d de 56 (%.1f %%)" % (len(MAL_SONDEADOS_V1),
                                                100.0*len(MAL_SONDEADOS_V1)/56),
   "quienes_y_que_rama_sondeo_la_v1": {s: FILAS[s]["ramas"][0] for s in MAL_SONDEADOS_V1},
   "re_sondeados_en_la_rama_canonica_por_esta_v2": corregidos,
 },
 "121_P1": {
   "cota": "aparecen 0 cuerpos de concesion al re-sondear los 55 con la rama CANONICA",
   "poblacion": len(CON_RAMA_CANONICA), "nombres_sondeados": len(NOMBRES),
   "peticiones": pet, "errores_de_transporte": err,
   "umbral_de_NO_PUNTUABLE_5pc": round(0.05*pet, 1),
   "CUERPOS_HALLADOS_TOTAL": cue, "slugs_con_cuerpo": con_cuerpo,
   "VEREDICTO": ("NO PUNTUABLE" if err > 0.05*pet
                 else ("ACIERTO" if cue == 0 else "REFUTADA")),
   "filas": P1,
 },
 "121_P1b": dict(P1B,
   cota="sondeando sus cabezas REALES aparece >= 1 cuerpo de concesion",
   VEREDICTO=("ACIERTO" if P1B.get("n_cuerpos", 0) >= 1 else "REFUTADA")),
 "121_P2": {
   "cota": ">= 8 de los 56 declaran licencia en README (seccion o badge) sin fichero de concesion",
   "denominador": len(FILAS), "con_README": len(con_rd),
   "DECLARAN_seccion_o_badge": len(decl_sb), "quienes": decl_sb,
   "DECLARAN_cualquier_canal_incluida_PROSA": len(decl_any), "quienes_cualquier_canal": decl_any,
   "solo_seccion": [f["slug"] for f in P2 if f.get("SECCION_LICENCIA") and not f.get("BADGE_LICENCIA")],
   "solo_badge":   [f["slug"] for f in P2 if f.get("BADGE_LICENCIA") and not f.get("SECCION_LICENCIA")],
   "solo_PROSA":   [f["slug"] for f in P2 if f.get("PROSA_LICENCIA")
                    and not f.get("SECCION_LICENCIA") and not f.get("BADGE_LICENCIA")],
   "VEREDICTO": "ACIERTO" if len(decl_sb) >= 8 else "REFUTADA",
   "filas": P2,
 },
 "AVISO_OBLIGADO": ("ausencia aqui = «ausente en 26 rutas» (26 nombres x 1 rama CANONICA), "
                    "NUNCA «sin concesion». La 117 sondeo 62 = 2 x (26+5)."),
}
print(json.dumps(out, ensure_ascii=False, indent=1))
