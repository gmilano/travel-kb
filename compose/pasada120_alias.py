#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""120-P1: cuanta de la «ausencia en N rutas» de esta KB era un ALIAS de rama.

Nominacion 1 de la 119, y la mitad barata ya la resolvio `120-M2` SIN RED: las 17
afirmaciones de ausencia publicadas usan LAS 17 un denominador PAR (5x2, 6x2, 26x2,
27x2, 31x2) = la firma del producto cartesiano de ramas que `Patron 219` denuncio.

Esta mitad exige red. Operador SELLADO en el sobre:
  `git ls-remote --heads <url>`, UNA llamada por slug, y se leen los NOMBRES DE RAMA.
  Nunca la API: `search/repositories` devuelve `default_branch`, que es UNA rama y no
  responde si la otra existe.

Cotas selladas:
  120-P1 : >= 40 de los 56 seran main-only (main SI, master NO)
  120-P1a: >= 1 sera master-only  (la corrección que propone la nominacion introduce
           una ceguera NUEVA: habria que sondear HEAD, no `main`)
  120-P1b: >= 1 tendra AMBAS como cabezas distintas (no se puede dividir por 2 en todas partes)
"""
import json, os, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cen = json.load(open(os.path.join(RAIZ, "compose/pasada117_p1_resultado.json"), encoding='utf-8'))
SLUGS = sorted([f["slug"] for f in cen["filas"] if not f.get("RECUPERA")])
assert len(SLUGS) == 56, len(SLUGS)

def heads(slug):
    """Devuelve (lista_de_ramas, error). NUNCA confunde 'sin ramas' con 'fallo'."""
    p = subprocess.run(["git", "ls-remote", "--heads",
                        "https://github.com/%s" % slug],
                       capture_output=True, text=True, timeout=90)
    if p.returncode != 0:
        return None, (p.stderr.strip().splitlines() or ["rc=%d" % p.returncode])[-1][:160]
    rs = []
    for l in p.stdout.splitlines():
        if "\trefs/heads/" in l:
            rs.append(l.split("\trefs/heads/", 1)[1].strip())
    return rs, None

# --- CONTROLES EN LOS DOS SENTIDOS (obligacion 140), ANTES de usar ningun recuento ---
ctrl_pos, e1 = heads("public-transport/transitous")          # vivo: debe traer ramas
ctrl_neg, e2 = heads("gmilano/no-existe-este-repo-120")      # inventado: debe FALLAR
CONTROLES = {
  "positivo_repo_vivo_trae_ramas": bool(ctrl_pos) and "main" in (ctrl_pos or []),
  "negativo_repo_inventado_falla": ctrl_neg is None,
  "error_del_negativo": e2,
}
if not CONTROLES["positivo_repo_vivo_trae_ramas"] or not CONTROLES["negativo_repo_inventado_falla"]:
    print(json.dumps({"ABORTADO": "los controles no sostienen el operador",
                      "CONTROLES": CONTROLES}, ensure_ascii=False, indent=1))
    sys.exit(1)

filas, errores = [], []
for s in SLUGS:
    try:
        rs, err = heads(s)
    except subprocess.TimeoutExpired:
        rs, err = None, "timeout 90s"
    if rs is None:
        filas.append({"slug": s, "CLASE": "NO_RESUELVE", "ramas": None, "error": err})
        errores.append(s); continue
    tiene_main, tiene_master = ("main" in rs), ("master" in rs)
    if tiene_main and tiene_master:   clase = "AMBAS"
    elif tiene_main:                  clase = "MAIN_ONLY"
    elif tiene_master:                clase = "MASTER_ONLY"
    else:                             clase = "NI_MAIN_NI_MASTER"
    filas.append({"slug": s, "CLASE": clase, "n_ramas": len(rs),
                  "ramas": rs if len(rs) <= 12 else rs[:12] + ["...(%d)" % len(rs)]})

def cl(c): return [f["slug"] for f in filas if f["CLASE"] == c]
main_only, master_only = cl("MAIN_ONLY"), cl("MASTER_ONLY")
ambas, ni, no_res = cl("AMBAS"), cl("NI_MAIN_NI_MASTER"), cl("NO_RESUELVE")
resueltos = len(SLUGS) - len(no_res)

out = {
 "repositorio_de_origen_del_censo": "compose/pasada117_p1_resultado.json (ARTEFACTO)",
 "CONTROLES": CONTROLES,
 "denominador_sellado": len(SLUGS),
 "resueltos_por_ls_remote": resueltos,
 "reparto": {"MAIN_ONLY": len(main_only), "MASTER_ONLY": len(master_only),
             "AMBAS": len(ambas), "NI_MAIN_NI_MASTER": len(ni), "NO_RESUELVE": len(no_res)},
 "COTA_120_P1": {
   "enunciado": ">= 40 de los 56 seran main-only",
   "medido": len(main_only),
   "VEREDICTO": "ACIERTO" if len(main_only) >= 40 else "REFUTADA",
   "fraccion_sobre_el_denominador_sellado": round(100.0*len(main_only)/len(SLUGS), 1),
   "fraccion_sobre_los_RESUELTOS": round(100.0*len(main_only)/resueltos, 1) if resueltos else None,
 },
 "COTA_120_P1a": {
   "enunciado": ">= 1 sera master-only => sondear `main` introduce una ceguera NUEVA",
   "medido": len(master_only), "quienes": master_only,
   "VEREDICTO": "ACIERTO" if len(master_only) >= 1 else "REFUTADA",
 },
 "COTA_120_P1b": {
   "enunciado": ">= 1 tendra AMBAS => la inflacion no se corrige dividiendo por 2 en todas partes",
   "medido": len(ambas), "quienes": ambas,
   "VEREDICTO": "ACIERTO" if len(ambas) >= 1 else "REFUTADA",
 },
 "MAIN_ONLY": main_only, "MASTER_ONLY": master_only, "AMBAS": ambas,
 "NI_MAIN_NI_MASTER": ni, "NO_RESUELVE": no_res,
 "AVISO": ("Esto mide la DIMENSION DE RAMA del denominador, no la ausencia de concesion. "
           "Toda ausencia de esta KB se sigue publicando como «ausente en N rutas»."),
 "filas": filas,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
