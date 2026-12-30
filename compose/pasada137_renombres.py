#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- barrido de RENOMBRES sobre los 221 slugs del corpus.

Firma medida por `89-P3` de `retail`: `raw`/`ls-remote` SIGUEN un renombre de GitHub;
el indice de busqueda NO. Asi que:
  `ls-remote` OK  +  `search/repositories` sin resultado  =  candidato a RENOMBRE
  `search/repositories` devuelve `full_name` distinto      =  RENOMBRE o cambio de caja

🔴 `89-D8` de `retail`: un test de canal conto sus PROPIOS errores de API como aciertos.
Aqui el estado de cada slug se guarda explicito y los errores se cuentan aparte.
Throttle: `search/repositories` son 30 peticiones/minuto autenticadas.
"""
import os, sys, json, time, subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
SYM = json.load(open(os.path.join(AQUI, "pasada137_symref.json")))
slugs = sorted(SYM["ramas_por_defecto"])

res, err = {}, {}
for i, s in enumerate(slugs, 1):
    try:
        r = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                            "-f", "q=repo:%s" % s, "--jq",
                            ".total_count, (.items[0].full_name // \"\"), "
                            "(.items[0].archived // false)"],
                           capture_output=True, text=True, timeout=45)
    except subprocess.TimeoutExpired:
        err[s] = "TIMEOUT"; continue
    if r.returncode != 0:
        err[s] = (r.stderr or "").strip().replace("\n", " ")[:140]; continue
    ls = r.stdout.strip().splitlines()
    if len(ls) < 3:
        err[s] = "SALIDA INESPERADA: %r" % r.stdout[:80]; continue
    total, full, arch = ls[0].strip(), ls[1].strip().strip('"'), ls[2].strip()
    res[s] = {"total_count": total, "full_name": full, "archived": arch == "true"}
    if i % 30 == 0:
        print("... %d/%d" % (i, len(slugs)), flush=True)
        time.sleep(62)          # 30 req/min
    else:
        time.sleep(0.4)

cero = {s: v for s, v in res.items() if v["total_count"] == "0"}
distinto = {s: v["full_name"] for s, v in res.items()
            if v["full_name"] and v["full_name"] != s}
solo_caja = {s: f for s, f in distinto.items() if f.lower() == s.lower()}
renombre = {s: f for s, f in distinto.items() if f.lower() != s.lower()}
archivados = {s: v for s, v in res.items() if v["archived"]}

out = {"n_slugs": len(slugs), "n_consultados_OK": len(res), "n_errores_de_API": len(err),
       "errores_de_API": err,
       "SIN_RESULTADO_en_el_indice_pero_ls_remote_OK": sorted(cero),
       "n_sin_resultado": len(cero),
       "FULL_NAME_DISTINTO": distinto,
       "solo_cambio_de_CAJA": solo_caja,
       "RENOMBRES_reales": renombre,
       "ARCHIVADOS": sorted(archivados),
       "n_archivados": len(archivados)}
with open(os.path.join(AQUI, "pasada137_renombres.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)

print("\nconsultados OK: %d | errores de API: %d" % (len(res), len(err)))
print("SIN RESULTADO en el indice (ls-remote OK): %d" % len(cero))
for s in sorted(cero): print("   ·", s)
print("\nfull_name DISTINTO del consultado: %d" % len(distinto))
for s, f in sorted(distinto.items()): print("   · %-50s -> %s" % (s, f))
print("\nRENOMBRES reales (no solo caja): %d" % len(renombre))
print("ARCHIVADOS: %d" % len(archivados))
for s in sorted(archivados): print("   ·", s)
