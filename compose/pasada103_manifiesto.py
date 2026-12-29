#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""NOMINACION 4 / `103-P4a`: EL MANIFIESTO DEL ECOSISTEMA DONDE NO HAY FICHERO DE LICENCIA.
pasada 103 (travel). `Patron 144`: `ruby-ije` no tiene fichero en 32 sondas y su gemspec
concede Apache 2.0.

Muestra DETERMINISTA sellada: los 20 primeros por orden alfabetico de slug, de los
`103-M4` = 314 marcados "sin concesion", que esten VIVOS y cuyo lenguaje tenga
manifiesto conocido. Un repo califica para la muestra si responde >=1 manifiesto.
"""
import json, re, os, subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

MANIFIESTOS = [("package.json", "node"), ("pyproject.toml", "python"),
               ("setup.py", "python"), ("setup.cfg", "python"),
               ("composer.json", "php"), ("pom.xml", "java"),
               ("build.gradle", "java"), ("DESCRIPTION", "r"), ("Gemfile", "ruby")]
RAMAS = ["main", "master"]

def get(slug, rama, path):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, path)
    p = subprocess.run(["curl","-sL","--max-time","18","-w","\\n%{http_code}",url],
                       capture_output=True, text=True)
    if p.returncode != 0: return None
    t = p.stdout.rsplit("\n", 1)
    return t[0] if (len(t) == 2 and t[1].strip() == "200") else None

# extractores de licencia POR ECOSISTEMA
def lic_node(t):
    try: d = json.loads(t)
    except Exception: return None
    v = d.get("license") or d.get("licenses")
    if isinstance(v, list) and v: v = v[0].get("type") if isinstance(v[0], dict) else v[0]
    if isinstance(v, dict): v = v.get("type")
    return v if isinstance(v, str) and v.strip() else None
def lic_php(t): return lic_node(t)
def lic_python(t):
    m = re.search(r'^\s*license\s*=\s*[\{\["\']?\s*(?:text\s*=\s*)?["\']?([^"\'\]\}\n,]{2,60})',
                  t, re.I | re.M)
    if m: return m.group(1).strip()
    m = re.search(r'License\s*::\s*(?:OSI Approved\s*::\s*)?([^"\'\n]{3,60})', t)
    return m.group(1).strip() if m else None
def lic_java(t):
    m = re.search(r'<licenses?>.*?<name>\s*([^<]{3,80})\s*</name>', t, re.S | re.I)
    return m.group(1).strip() if m else None
def lic_r(t):
    m = re.search(r'^License:\s*(.+)$', t, re.I | re.M)
    return m.group(1).strip() if m else None
def lic_ruby(t): return None
EXTRACT = {"node": lic_node, "php": lic_php, "python": lic_python,
           "java": lic_java, "r": lic_r, "ruby": lic_ruby}

def examina(slug):
    for rama in RAMAS:
        for path, eco in MANIFIESTOS:
            t = get(slug, rama, path)
            if t is None: continue
            lic = EXTRACT[eco](t)
            return {"slug": slug, "vivo": True, "manifiesto": "%s/%s" % (rama, path),
                    "ecosistema": eco, "licencia_en_manifiesto": lic,
                    "declara": bool(lic)}
    return {"slug": slug, "vivo": None, "manifiesto": None, "declara": False,
            "nota": "ningun manifiesto conocido responde (no existe o es privado)"}

slugs = sorted(json.load(open("compose/pasada103_sin_concesion.json",
                              encoding='utf-8'))["slugs"], key=str.lower)
muestra, examinados = [], []
with ThreadPoolExecutor(max_workers=6) as ex:
    for lote in [slugs[i:i+6] for i in range(0, len(slugs), 6)]:
        for r in ex.map(examina, lote):
            examinados.append(r)
            if r["manifiesto"]: muestra.append(r)
        if len(muestra) >= 20: break

muestra = muestra[:20]
declaran = [m for m in muestra if m["declara"]]
res = {"103-P4a": {
  "denominador_103-M4": 314, "slugs_examinados_hasta_completar": len(examinados),
  "muestra_n": len(muestra), "declaran_licencia_en_manifiesto": len(declaran),
  "proporcion": round(len(declaran)/len(muestra), 4) if muestra else None,
  "bar_sellado": ">= 0,20",
  "veredicto": ("ACIERTO" if muestra and len(declaran)/len(muestra) >= 0.20 else "REFUTADA")},
 "muestra": muestra,
 "sin_manifiesto_n": len(examinados) - len([e for e in examinados if e["manifiesto"]])}
print(json.dumps(res["103-P4a"], ensure_ascii=False, indent=1))
for m in muestra:
    print(f"  {m['slug']:52} {m['manifiesto']:22} {str(m['licencia_en_manifiesto'])[:28]}")
json.dump(res, open("compose/pasada103_manifiesto.json", "w", encoding='utf-8'),
          ensure_ascii=False, indent=1)
