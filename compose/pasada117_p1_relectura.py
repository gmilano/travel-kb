#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""117-P1 -- RE-LECTURA del censo de AUSENCIAS con el lector CORREGIDO + los canales de
empaquetado. Conjunto CERRADO y declarado en el sello: los 65 slugs que una fila de tabla
de los ocho ficheros declara sin concesion. NO SE MUESTREA (nominacion 2 de la 116).

Canales, lista CERRADA y declarada en el sello:
  52 rutas de fichero de concesion (26 nombres x 2 ramas)  -- lector corregido (116-D2)
  + DESCRIPTION (R)            <- canal 5, 116-D3
  + pyproject.toml  (Python)   \
  + package.json    (JS)        > nominacion 4 de la 116
  + pom.xml         (Java)     /
  + Cargo.toml      (Rust)     /
  = 62 rutas por slug

GUARDIAS:
 116-D8 / 89-D8: un error de transporte NO es un 404 y NO es una ausencia. Se contabiliza
                 aparte y se DECLARA; nunca se suma a «sin concesion».
 retail 89-D9:   una sonda corta no es evidencia de ausencia => se declara el cardinal de rutas.
 116 (regla):    `null` no es un valor, es una pregunta sin responder => clase PLANTILLA aparte.
 115-D3:         se cuenta por NOMBRE de slug, nunca por ruta.
"""
import concurrent.futures as cf, json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "compose"))
from lector_concesion_mod import NOMBRES, RAMAS, familia as familia_base

PERMISIVAS = {"MIT","Apache-2.0","ISC","BSD-3","BSD-2","Unlicense"}
RE_PLANTILLA = re.compile(r'^\s*(YEAR|COPYRIGHT HOLDER)\s*:', re.I | re.M)
MANIFIESTOS = ["DESCRIPTION","pyproject.toml","package.json","pom.xml","Cargo.toml"]

# 117-P2b: PolyForm y la familia no comercial, que el lector base NO conoce (116-D6)
EXTRA = [("PolyForm-NC", r'PolyForm Noncommercial'),
         ("PolyForm-Shield", r'PolyForm Shield'),
         ("Source-Available", r'Source-Available License'),
         ("CC-BY-3.0", r'Attribution 3\.0')]
def familia(txt):
    f = familia_base(txt)
    if f: return f
    for nom, pat in EXTRA:
        if re.search(pat, txt[:8000], re.I): return nom
    return None

def baja(url):
    """Devuelve (estado, cuerpo). estado in {'200','404','otro-NNN','ERROR_TRANSPORTE'}."""
    try:
        r = subprocess.run(["curl","-s","-m","15","-w","\n%{http_code}",url],
                           capture_output=True, text=True, timeout=40)
    except subprocess.TimeoutExpired:
        return ("ERROR_TRANSPORTE", "")
    if r.returncode != 0:
        return ("ERROR_TRANSPORTE", "")
    p = r.stdout.rsplit("\n", 1)
    if len(p) != 2: return ("ERROR_TRANSPORTE", "")
    code = p[1].strip()
    return (code if code in ("200","404") else "otro-"+code, p[0])

RE_LIC_MANIF = {
 "DESCRIPTION":    re.compile(r'^License:\s*(.+)$', re.M),
 "pyproject.toml": re.compile(r'^\s*license\s*=\s*(.+)$', re.M | re.I),
 "package.json":   re.compile(r'"license"\s*:\s*"([^"]+)"'),
 "pom.xml":        re.compile(r'<license>.*?<name>\s*(.*?)\s*</name>', re.S | re.I),
 "Cargo.toml":     re.compile(r'^\s*license(?:-file)?\s*=\s*"([^"]+)"', re.M | re.I),
}
def a_familia(decl):
    d = decl.strip().strip('"\'[]{}, ')
    if re.search(r'\bMIT\b', d): return "MIT"
    if re.search(r'Apache', d, re.I): return "Apache-2.0"
    if re.search(r'\bISC\b', d): return "ISC"
    if re.search(r'BSD[- ]?3', d, re.I): return "BSD-3"
    if re.search(r'BSD[- ]?2', d, re.I): return "BSD-2"
    if re.search(r'\bBSD\b', d, re.I): return "BSD (sin version)"
    if re.search(r'AGPL', d, re.I): return "AGPL-3.0"
    if re.search(r'LGPL', d, re.I): return "LGPL"
    if re.search(r'GPL', d, re.I): return "GPL"
    if re.search(r'MPL|Mozilla', d, re.I): return "MPL-2.0"
    if re.search(r'Unlicense|CC0|public domain', d, re.I): return "Unlicense"
    if re.search(r'PolyForm', d, re.I): return "PolyForm-NC"
    if re.search(r'proprietar|UNLICENSED|all rights reserved', d, re.I): return "PROPIETARIA"
    return None

def sonda(slug):
    ficheros, manif, errores, plantillas = [], [], 0, []
    for rama in RAMAS:
        for n in NOMBRES:
            est, cuerpo = baja(f"https://raw.githubusercontent.com/{slug}/{rama}/{n}")
            if est == "ERROR_TRANSPORTE": errores += 1; continue
            if est != "200": continue
            if RE_PLANTILLA.search(cuerpo) and len(cuerpo.strip()) < 200:
                plantillas.append({"ruta": f"{rama}/{n}", "bytes": len(cuerpo.encode()),
                                   "contenido": cuerpo.strip()[:70]})
                continue
            if len(cuerpo.strip()) < 20: continue
            ficheros.append({"ruta": f"{rama}/{n}", "bytes": len(cuerpo.encode()),
                             "familia": familia(cuerpo),
                             "primera_linea": cuerpo.strip().splitlines()[0][:90]})
        for m in MANIFIESTOS:
            est, cuerpo = baja(f"https://raw.githubusercontent.com/{slug}/{rama}/{m}")
            if est == "ERROR_TRANSPORTE": errores += 1; continue
            if est != "200": continue
            mm = RE_LIC_MANIF[m].search(cuerpo)
            if mm:
                decl = mm.group(1).strip()[:70]
                manif.append({"canal": m, "ruta": f"{rama}/{m}", "bytes": len(cuerpo.encode()),
                              "declara": decl, "familia": a_familia(decl)})
    fam_fichero = sorted({x["familia"] for x in ficheros if x["familia"]})
    fam_manif   = sorted({x["familia"] for x in manif if x["familia"]})
    todas = sorted(set(fam_fichero) | set(fam_manif))
    return {"slug": slug, "rutas_sondeadas": len(RAMAS)*(len(NOMBRES)+len(MANIFIESTOS)),
            "ficheros": ficheros, "manifiestos": manif,
            "PLANTILLA_sin_concesion": plantillas,
            "familias_por_FICHERO": fam_fichero, "familias_por_MANIFIESTO": fam_manif,
            "familias": todas, "RECUPERA": bool(todas),
            "recuperado_SOLO_por_manifiesto": bool(fam_manif) and not fam_fichero,
            "PERMISIVA": bool(PERMISIVAS & set(todas)),
            "errores_de_transporte": errores}

# ---------- 117-P1a: CONTROL DEL OPERADOR, LOS DOS SENTIDOS, ANTES DEL DATO ----------
print("=== 117-P1a CONTROL DEL OPERADOR (obligación 140), ANTES de leer el conjunto ===")
POS_MANIF = "ipea/gtfs2gps"                    # 116-D3: declara en DESCRIPTION
POS_FICH  = "public-transport/hafas-client"    # concesion en fichero, repo conocido de esta KB
NEG       = "gmilano/no-such-repo-117-xxtex"   # fabricado
cpm, cpf, cn = sonda(POS_MANIF), sonda(POS_FICH), sonda(NEG)
print(f"  + manifiesto `{POS_MANIF}` ⇒ RECUPERA={cpm['RECUPERA']} familias={cpm['familias']} "
      f"por_manifiesto={cpm['familias_por_MANIFIESTO']} plantilla={len(cpm['PLANTILLA_sin_concesion'])}")
print(f"  + fichero    `{POS_FICH}`  ⇒ RECUPERA={cpf['RECUPERA']} familias={cpf['familias']}")
print(f"  − fabricado  `{NEG}` ⇒ RECUPERA={cn['RECUPERA']} ficheros={len(cn['ficheros'])} "
      f"errores={cn['errores_de_transporte']}")
ok = (cpm["RECUPERA"] and cpm["familias_por_MANIFIESTO"] and cpf["RECUPERA"]
      and not cn["RECUPERA"] and cn["errores_de_transporte"] == 0)
if not ok:
    print("🔴 ABORTA: el operador no puede devolver «recupera» y «no recupera» en los dos sentidos "
          "⇒ 117-P1 se declara NO PUNTUABLE")
    json.dump({"CONTROL": {"pos_manifiesto": cpm, "pos_fichero": cpf, "negativo": cn},
               "VEREDICTO": "NO PUNTUABLE -- el control del operador no pasó"},
              open(os.path.join(RAIZ,"compose/pasada117_p1_resultado.json"),"w",encoding="utf-8"),
              ensure_ascii=False, indent=1)
    sys.exit(1)
print("  ⇒ CONTROL PASA en los dos sentidos\n")

CONJUNTO = json.load(open(os.path.join(RAIZ,"compose/pasada117_conjunto.json"), encoding="utf-8"))["slugs"]
print(f"=== conjunto CERRADO: {len(CONJUNTO)} slugs, {len(CONJUNTO)*62} rutas ===", flush=True)
with cf.ThreadPoolExecutor(max_workers=10) as ex:
    filas = list(ex.map(sonda, CONJUNTO))

den = len(filas)
rec = [f for f in filas if f["RECUPERA"]]
solo_manif = [f for f in rec if f["recuperado_SOLO_por_manifiesto"]]
perm = [f for f in rec if f["PERMISIVA"]]
plant = [f for f in filas if f["PLANTILLA_sin_concesion"] and not f["RECUPERA"]]
nada  = [f for f in filas if not f["RECUPERA"] and not f["PLANTILLA_sin_concesion"]
         and not f["ficheros"]]
fich_sin_fam = [f for f in filas if f["ficheros"] and not f["familias"]]
err = sum(f["errores_de_transporte"] for f in filas)
frac = round(100.0*len(rec)/den, 1)

import collections
duenos = collections.Counter(f["slug"].split("/")[0] for f in rec)
canales = collections.Counter(m["canal"] for f in rec for m in f["manifiestos"] if m["familia"])

res = {
 "cota_sellada_117_P1": ">= 20 % de los slugs sondeados recupera una concesión declarada",
 "CONTROL_117_P1a": {"pos_manifiesto": {"slug": POS_MANIF, "familias": cpm["familias"],
                                        "por_manifiesto": cpm["familias_por_MANIFIESTO"]},
                     "pos_fichero": {"slug": POS_FICH, "familias": cpf["familias"]},
                     "negativo": {"slug": NEG, "recupera": cn["RECUPERA"]},
                     "estado": "PASA en los dos sentidos"},
 "denominador": den, "rutas_por_slug": 62, "rutas_totales": den*62,
 "RECUPERAN": len(rec), "fraccion_recuperada": frac,
 "VEREDICTO_117_P1": "ACIERTO" if frac >= 20.0 else "REFUTADA",
 "de_los_recuperados_PERMISIVOS": len(perm),
 "recuperados_SOLO_por_canal_de_manifiesto": len(solo_manif),
 "canales_de_manifiesto_que_produjeron_familia": dict(canales),
 "117_P1b_concentracion_por_dueno": dict(duenos.most_common()),
 "117_P1c_PLANTILLA_sin_concesion_y_sin_recuperar": len(plant),
 "117_P1c_sin_NINGUN_fichero_en_62_rutas": len(nada),
 "ficheros_presentes_pero_sin_familia": len(fich_sin_fam),
 "errores_de_transporte_TOTAL_declarados_aparte": err,
 "filas": filas,
}
json.dump(res, open(os.path.join(RAIZ,"compose/pasada117_p1_resultado.json"),"w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps({k: res[k] for k in res if k != "filas"}, ensure_ascii=False, indent=1))
