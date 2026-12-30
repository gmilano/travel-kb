#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 135 -- `135-D1`. **NO ESTABA SELLADO.** Se mide porque el barrido de `135-P6`
devolvio 200 en `main` Y en `master` para SEIS de seis repositorios, con el MISMO numero de
bytes, y `ls-remote --heads` dice que varios de ellos **no tienen rama `master`**.

PREGUNTA: ¿es `master` un CANAL distinto de `main` en `raw.githubusercontent.com`, o es un
ALIAS de la rama por defecto?

CONTROL NEGATIVO ya medido: un nombre inventado (`noexiste-135`, `refs-basura`) da **404**.
Luego raw NO sirve cualquier cosa; la pregunta es si sirve especificamente `master`.
"""
import subprocess, hashlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))

def ramas(slug):
    o = subprocess.run(["git", "ls-remote", "--heads", "https://github.com/" + slug],
                       capture_output=True, text=True, timeout=120)
    return {l.split("refs/heads/")[1] for l in o.stdout.splitlines() if "refs/heads/" in l}

def cuerpo(slug, rama, fich):
    o = subprocess.run(["curl", "-s", "-w", "\n%{http_code}",
                        "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, fich)],
                       capture_output=True, text=True, timeout=120)
    txt = o.stdout.rsplit("\n", 1)
    return txt[1].strip(), txt[0]

CASOS = [("IamWarlock/opentravel-crm", "LICENSE"),
         ("cgarza880615/erp-agencia-viajes", "LICENSE.md"),
         ("LetsFG/LetsFG", "LICENSE"),
         ("borski/travel-hacking-toolkit", "LICENSE"),
         ("Azure-Samples/azure-ai-travel-agents", "LICENSE.md"),
         # CONTROL POSITIVO: un repo de ESTA KB cuya rama real es `master` (medido por la 133)
         ("Project-OSRM/osrm-backend", "LICENSE.TXT")]

if __name__ == "__main__":
    salida, alias, canal = {}, 0, 0
    print("%-40s %-22s %-6s %-6s %s" % ("repo", "ramas reales", "main", "master", "veredicto"))
    for slug, fich in CASOS:
        rs = ramas(slug)
        cm, bm = cuerpo(slug, "main", fich)
        cs, bs = cuerpo(slug, "master", fich)
        hm = hashlib.sha256(bm.encode()).hexdigest()[:12] if cm == "200" else None
        hs = hashlib.sha256(bs.encode()).hexdigest()[:12] if cs == "200" else None
        tiene_master, tiene_main = "master" in rs, "main" in rs
        # ALIAS = sirve 200 por una rama QUE NO EXISTE, con el cuerpo de la que si existe
        es_alias = ((cs == "200" and not tiene_master) or (cm == "200" and not tiene_main)) \
                   and hm == hs and hm is not None
        es_canal = hm is not None and hs is not None and hm != hs
        alias += es_alias; canal += es_canal
        ver = "🔴 ALIAS (master no existe)" if es_alias else \
              ("CANAL DISTINTO" if es_canal else "ambas ramas existen" if (tiene_master and tiene_main)
               else "una sola sirve")
        print("%-40s %-22s %-6s %-6s %s" % (
            slug[:40], ("main" if tiene_main else "") + ("+master" if tiene_master else "") or "otras",
            cm, cs, ver))
        salida[slug] = {"ramas_reales_main": tiene_main, "ramas_reales_master": tiene_master,
                        "n_ramas": len(rs), "http_main": cm, "http_master": cs,
                        "sha_main": hm, "sha_master": hs, "es_alias": es_alias,
                        "es_canal_distinto": es_canal}
    print("\nALIAS confirmados: %d de %d   ·   canales REALMENTE distintos: %d de %d"
          % (alias, len(CASOS), canal, len(CASOS)))
    json.dump({"n_casos": len(CASOS), "alias": alias, "canal_distinto": canal,
               "detalle": salida}, open(os.path.join(AQUI, "pasada135_ramas.json"), "w"),
              ensure_ascii=False, indent=1)
