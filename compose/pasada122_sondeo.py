#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""122-P1 / 122-P2 / 122-P6 (travel). SONDEO CON RED.

122-P6: `ls-remote --heads` sobre los 71 slugs de 122-M3 -> rama por defecto REAL.
        Patron 228: la dimension de rama NO es binaria (ofbiz = `trunk`).
122-P1: lector SELLADO sobre los cuerpos de los 20 -> contradicciones con la LINEA DE TITULO.
122-P2: lector CORREGIDO (titulo primero + familias que faltaban) -> aciertos y regresiones.

89-D9: 4 grafias NO son evidencia de ausencia -> se barren las 26 del modulo.
121/89: `curl -sI` da 403 en este entorno -> se usa `-s -w '\n%{http_code}'`.
89-D8: un objeto de error NO es un exito -> se exige code==200 Y cuerpo >= 20 bytes.
"""
import subprocess, json, re, sys, os, importlib.util

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(RAIZ, "compose/lector_concesion_mod.py"))
lector = importlib.util.module_from_spec(spec); spec.loader.exec_module(lector)
SELLADO = lector.familia          # NO SE TOCA
NOMBRES = lector.NOMBRES

MUESTRA = {
 "Qloapps/QloApps": "OSL", "fleetbase/fleetbase": "OSL", "webkul/hotelcommerce": "OSL",
 "hcengineering/platform": "EPL", "Henningzen/clj-transmodel": "EPL",
 "Jxck-S/plane-notify": "PolyForm", "MikkoParkkola/trvl": "PolyForm",
 "sepehr071/snapptrip-mcp": "PolyForm", "mater1996/travel-planning": "PolyForm",
 "entur/tiamat": "EUPL", "eurostat/eurostat-map": "EUPL",
 "eu-digital-identity-wallet/eudi-app-android-wallet-ui": "EUPL",
 "eurocontrol/pybada": "EUPL", "SEMICeu/sdep": "EUPL",
 "ConnectingEurope/eInvoicing-EN16931": "EUPL",
 "odoo/odoo": "LGPL", "OpenTripPlanner/OpenTripPlanner": "LGPL",
 "Project-OSRM/osrm-backend": "LGPL", "motis-project/motis": "LGPL",
 "GIScience/openrouteservice": "LGPL",
}
# control positivo de 122-P2: cuerpos que el lector SELLADO ya acertaba (se descargan AHORA)
CONTROL = ["graphhopper/graphhopper", "valhalla/valhalla", "google/or-tools",
           "medusajs/medusa", "tigerbeetle/tigerbeetle", "uber/h3",
           "pa11y/pa11y", "frappe/hrms"]

# ---------- lector CORREGIDO ----------
TITULO = [
 ("EPL-2.0",  r'Eclipse Public License\s*-?\s*v?\s*2\.0'),
 ("EPL-1.0",  r'Eclipse Public License\s*-?\s*v?\s*1\.0'),
 ("EUPL-1.2", r'EUROPEAN UNION PUBLIC LICEN[CS]E\s*v?\.?\s*1\.2'),
 ("EUPL",     r'EUROPEAN UNION PUBLIC LICEN[CS]E'),
 ("OSL-3.0",  r'Open Software License\s*\(?\s*"?OSL"?\s*\)?\s*v?\.?\s*3\.0|Open Software License'),
 ("AFL-3.0",  r'Academic Free License'),
 ("PolyForm", r'PolyForm\s+\w+'),
 ("SSPL-1.0", r'Server Side Public License'),
 ("CDDL",     r'COMMON DEVELOPMENT AND DISTRIBUTION LICENSE'),
 ("Artistic-2.0", r'The Artistic License 2\.0'),
 ("Zlib",     r'zlib License'),
 ("MPL-2.0",  r'Mozilla Public License\s*,?\s*v(ersion)?\.?\s*2\.0'),
 ("LGPL-3.0", r'GNU LESSER GENERAL PUBLIC LICENSE.{0,40}Version 3'),
 ("LGPL-2.1", r'GNU LESSER GENERAL PUBLIC LICENSE.{0,40}Version 2\.1'),
 ("LGPL",     r'GNU LESSER GENERAL PUBLIC LICENSE|GNU LIBRARY GENERAL PUBLIC LICENSE'),
 ("AGPL-3.0", r'GNU AFFERO GENERAL PUBLIC LICENSE'),
 ("GPL-3.0",  r'GNU GENERAL PUBLIC LICENSE.{0,40}Version 3'),
 ("GPL-2.0",  r'GNU GENERAL PUBLIC LICENSE.{0,40}Version 2'),
 ("Apache-2.0", r'Apache License.{0,40}Version 2\.0'),
 ("MIT",      r'\bMIT License\b'),
 ("BSD-3",    r'BSD 3-Clause'), ("BSD-2", r'BSD 2-Clause'),
 ("ISC",      r'\bISC License\b'),
 ("CC-BY-SA-4.0", r'Attribution-ShareAlike 4\.0'),
 ("CC-BY-4.0",    r'Attribution 4\.0'),
 ("CC0",      r'CC0 1\.0'),
 ("ODbL",     r'Open Database License'),
 ("Unlicense", r'\bThe Unlicense\b'),
 ("BUSL",     r'Business Source License'),
 ("Elastic",  r'Elastic License'),
 ("Prosperity", r'Prosperity Public License'),
]
def linea_de_titulo(txt):
    ls = [l.strip() for l in txt.splitlines() if l.strip()]
    return " \u00b7 ".join(ls[:3])

def por_titulo(txt):
    """Patron 226: la familia debe estar en la LINEA DE TITULO (3 primeras no vacias)."""
    t = linea_de_titulo(txt)
    for nom, pat in TITULO:
        if re.search(pat, t, re.I):
            return nom, t
    return None, t

def corregido(txt):
    f, t = por_titulo(txt)
    if f: return f, "TITULO"
    f2 = SELLADO(txt)                      # solo se cae al cuerpo si el titulo no nombra nada
    return f2, "CUERPO" if f2 else "NINGUNO"

def sh(args, m=25):
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=m)
        return r.stdout, r.returncode
    except Exception as e:
        return "", -1

def cabezas(slug):
    out, rc = sh(["git", "ls-remote", "--heads", "https://github.com/%s.git" % slug])
    if rc != 0: return None
    return sorted({l.split("refs/heads/")[1].strip()
                   for l in out.splitlines() if "refs/heads/" in l})

def baja(slug, rama, nombre):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, nombre)
    out, rc = sh(["curl", "-s", "-m", "20", "-w", "\n%{http_code}", url])
    p = out.rsplit("\n", 1)
    if len(p) != 2: return None
    cuerpo, code = p[0], p[1].strip()
    if code != "200" or len(cuerpo.strip()) < 20: return None   # 89-D8
    return cuerpo

def resolver(slug, ramas):
    """Devuelve TODOS los ficheros de concesion hallados (114: el permisivo puede ser el 2o)."""
    hall = []
    for rama in ramas:
        for n in NOMBRES:
            c = baja(slug, rama, n)
            if c: hall.append({"ruta": "%s/%s" % (rama, n), "bytes": len(c.encode()), "txt": c})
        if hall: break        # con una rama que da ficheros basta
    return hall

if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "P6":
        est = json.load(open(os.path.join(RAIZ, "compose/pasada122_estrato.json")))
        slugs = sorted(est["estrato"])
        res, raras, nores = {}, [], []
        # controles ANTES de usar el recuento (89-D2: un negativo solo es control si algo positivo pasa)
        ctrl_pos = cabezas("graphhopper/graphhopper")
        ctrl_neg = cabezas("gmilano/este-repo-no-existe-122")
        for s in slugs:
            h = cabezas(s)
            if h is None or not h:
                nores.append(s); res[s] = {"cabezas": None}; continue
            tiene = ("main" in h) or ("master" in h)
            res[s] = {"n_cabezas": len(h), "tiene_main_o_master": tiene,
                      "defecto": "main" if "main" in h else ("master" if "master" in h else None),
                      "cabezas_si_rara": None if tiene else h[:15]}
            if not tiene: raras.append({"slug": s, "cabezas": h[:15], "n": len(h)})
        print(json.dumps({
          "instrumento": "122-P6", "denominador": len(slugs),
          "CONTROLES": {"positivo_graphhopper_tiene_main":
                          bool(ctrl_pos and "main" in ctrl_pos),
                        "negativo_slug_inventado_no_resuelve": (not ctrl_neg)},
          "NO_RESUELVE": nores, "n_no_resuelve": len(nores),
          "SIN_main_NI_master": raras, "n_sin_main_ni_master": len(raras),
          "cota_sellada": ">= 2 NUEVOS",
          "veredicto": "ACIERTO" if len(raras) >= 2 else "REFUTADA",
          "por_slug": res}, ensure_ascii=False, indent=1))
    elif modo == "P12":
        out = {"instrumento": "122-P1 + 122-P2", "muestra": {}, "control_positivo": {}}
        for slug, clase in MUESTRA.items():
            h = cabezas(slug)
            if not h:
                out["muestra"][slug] = {"clase_afirmada_por_la_KB": clase,
                                        "ERROR": "ls-remote no resuelve"}; continue
            ramas = [r for r in ("main", "master") if r in h] or h[:3]
            hall = resolver(slug, ramas)
            if not hall:
                out["muestra"][slug] = {"clase_afirmada_por_la_KB": clase, "ramas": ramas,
                                        "ficheros": 0,
                                        "NOTA": "sin fichero en 26 grafias"}; continue
            # el fichero MAS GRANDE es el cuerpo principal; se guardan todos
            hall.sort(key=lambda x: -x["bytes"])
            reg = []
            for f in hall:
                fs = SELLADO(f["txt"]); fc, via = corregido(f["txt"])
                reg.append({"ruta": f["ruta"], "bytes": f["bytes"],
                            "linea_de_titulo": linea_de_titulo(f["txt"])[:160],
                            "SELLADO": fs, "CORREGIDO": fc, "via": via})
            out["muestra"][slug] = {"clase_afirmada_por_la_KB": clase, "ramas": ramas,
                                    "n_ficheros": len(hall), "ficheros": reg}
        for slug in CONTROL:
            h = cabezas(slug)
            if not h: out["control_positivo"][slug] = {"ERROR": "no resuelve"}; continue
            ramas = [r for r in ("main", "master") if r in h] or h[:2]
            hall = resolver(slug, ramas)
            if not hall: out["control_positivo"][slug] = {"ficheros": 0}; continue
            hall.sort(key=lambda x: -x["bytes"]); f = hall[0]
            fs = SELLADO(f["txt"]); fc, via = corregido(f["txt"])
            out["control_positivo"][slug] = {
                "ruta": f["ruta"], "bytes": f["bytes"],
                "linea_de_titulo": linea_de_titulo(f["txt"])[:120],
                "SELLADO": fs, "CORREGIDO": fc, "via": via,
                "REGRESION": bool(fs and fc != fs)}
        print(json.dumps(out, ensure_ascii=False, indent=1))
