#!/usr/bin/env python3
"""138-P3 -- los 25 repositorios cuya rama por defecto NO es `main` ni `master`: leer la
concesion de SU rama y contar cuantos CAMBIAN de familia respecto de lo publicado/archivado.
Predicho y sellado: 2 de 25. ACIERTO en [1,6]. REFUTADA en 0 y REFUTADA en >=7.
El 0 refuta a proposito: si ninguna cambia, la alarma de tres pasadas era ruido.
"""
import hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUERPOS = sorted(d for d in os.listdir(os.path.join(ROOT, "compose"))
                 if re.match(r"pasada\d+_cuerpos$", d))
IDX = {}
for d in CUERPOS:
    for f in os.listdir(os.path.join(ROOT, "compose", d)):
        IDX.setdefault(f, os.path.join(ROOT, "compose", d, f))

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "COPYING",
           "COPYING.txt", "LICENSE-MIT", "LICENSE-APACHE", "license", "license.txt",
           "LICENSE.rst", "COPYRIGHT", "LICENSES/AGPL-3.0-or-later.txt", "LICENSES/MIT.txt",
           "LICENSES/CC0-1.0.txt", "LICENSES/Apache-2.0.txt", "REUSE.toml"]
# ficheros de ALCANCE: su sola presencia parte la concesion (Patron 277/279, P89-4 de retail)
ALCANCE = ["ENTERPRISE-LICENSE.md", "LICENSE-ENTERPRISE.md", "COMMERCIAL-LICENSE.md",
           "ee/LICENSE", "LICENSE.enterprise"]

def code(u):
    return subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","-m","30",u],
                          capture_output=True, text=True).stdout.strip()
def body(u):
    return subprocess.run(["curl","-s","-m","30",u], capture_output=True, text=True,
                          errors="replace").stdout

def familia(t):
    if not t or len(t) < 120: return None
    u = t.upper()
    if "PERMISSION IS HEREBY GRANTED, FREE OF CHARGE" in u and "MERCHANTABILITY" in u: return "MIT"
    if "APACHE LICENSE" in u and "VERSION 2.0" in u: return "Apache-2.0"
    if "GNU AFFERO GENERAL PUBLIC LICENSE" in u: return "AGPL-3.0"
    if "GNU LESSER GENERAL PUBLIC LICENSE" in u: return "LGPL"
    if "GNU GENERAL PUBLIC LICENSE" in u: return "GPL"
    if "REDISTRIBUTION AND USE IN SOURCE AND BINARY FORMS" in u: return "BSD"
    if "MOZILLA PUBLIC LICENSE" in u: return "MPL-2.0"
    if "CREATIVE COMMONS" in u or "CC0 1.0" in u: return "CC"
    if "OPEN SOFTWARE LICENSE" in u: return "OSL-3.0"
    if "ACADEMIC FREE LICENSE" in u: return "AFL-3.0"
    if "ECLIPSE PUBLIC LICENSE" in u: return "EPL"
    return "OTRA"

def autotest():
    ok = [("pos_200", code("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING") == "200"),
          ("neg_404", code("https://raw.githubusercontent.com/valhalla/valhalla/master/NOPE_XYZ") == "404"),
          ("pos_mit", familia(body("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING")) == "MIT"),
          ("neg_vacio", familia("") is None),
          ("neg_corto", familia("MIT") is None)]
    bad = [n for n, v in ok if not v]
    if bad: sys.exit("CONTROLES FALLIDOS: %s" % bad)
    return ok

ctrl = autotest()
print("controles:", [n for n, v in ctrl], "TODOS PASAN")

censo = json.load(open(os.path.join(ROOT, "compose", "pasada138_censo.json")))
objetivo = censo["no_main_ni_master"]["repos"]
print("poblacion:", len(objetivo), "repositorios")

# familia ARCHIVADA: la leida de los cuerpos que esta KB ya tiene para ese repo
def archivada(slug):
    pref = slug.replace("/", "_")
    fams = {}
    for n, p in IDX.items():
        if n.startswith(pref + "__") and "README" not in n.upper():
            f = familia(open(p, encoding="utf-8", errors="replace").read())
            if f: fams[n] = f
    return fams

res, cambian, sin_concesion, con_alcance = [], [], [], []
for slug in objetivo:
    rama = json.load(open(os.path.join(ROOT, "compose", "pasada137_ramas.json")))["ramas"][slug]
    arch = archivada(slug)
    hall = []
    for g in GRAFIAS:
        u = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, g)
        if code(u) == "200":
            t = body(u)
            hall.append({"fichero": g, "bytes": len(t), "familia": familia(t),
                         "sha": hashlib.sha256(t.encode("utf-8", "replace")).hexdigest()[:12]})
    alc = [a for a in ALCANCE if code("https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, a)) == "200"]
    fam_rama = next((h["familia"] for h in hall if h["familia"] and h["familia"] != "OTRA"), None)
    fam_arch = sorted(set(arch.values()))
    e = {"slug": slug, "rama_real": rama, "familia_archivada": fam_arch,
         "familia_en_su_rama": fam_rama, "ficheros_en_su_rama": hall,
         "ficheros_de_alcance": alc, "grafias_probadas": len(GRAFIAS)}
    if alc:
        e["cambio"] = "ALCANCE PARTIDO: la concesion esta RECORTADA en su propia rama"
        cambian.append(e); con_alcance.append(e)
    elif not hall:
        e["cambio"] = "SIN CONCESION en su rama por defecto"
        sin_concesion.append(e); cambian.append(e)
    elif fam_arch and fam_rama and fam_rama not in fam_arch:
        e["cambio"] = "FAMILIA DISTINTA: archivada %s -> en su rama %s" % (fam_arch, fam_rama)
        cambian.append(e)
    else:
        e["cambio"] = None
    res.append(e)
    print("%-52s %-26s arch=%-14s rama=%-11s %s" % (
        slug, rama, ",".join(fam_arch) or "-", fam_rama or "-", e["cambio"] or "igual"))

out = {"prediccion": 2, "bar": "[1,6] ACIERTO; 0 REFUTADA; >=7 REFUTADA",
       "poblacion": len(objetivo), "cambian": len(cambian),
       "con_alcance_partido": len(con_alcance), "sin_concesion_en_su_rama": len(sin_concesion),
       "controles": [[n, v] for n, v in ctrl], "filas": res}
json.dump(out, open(os.path.join(ROOT, "compose", "pasada138_ramas_propias.json"), "w"),
          ensure_ascii=False, indent=1)
print()
print("CAMBIAN:", len(cambian), "de", len(objetivo), " (predicho 2, bar [1,6])")
print("  de los cuales ALCANCE PARTIDO:", len(con_alcance), "| SIN CONCESION en su rama:", len(sin_concesion))
