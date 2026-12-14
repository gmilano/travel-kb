#!/usr/bin/env python3
"""pasada 65 — peldano por ARTEFACTO, emisor constante. Instrumento corregido.

Cambio frente a la primera generacion: `C6` usaba UN SOLO locus por peldano y
Swagger 2.0 tiene TRES legitimos (`definitions`, `responses`, `parameters`),
asi que fallaba CERRADO en el peldano 2 y pasaba TRIVIALMENTE en el 3.
Se anaden C7-C10, identicas en significado en ambos peldanos.
"""
import json, subprocess, sys, collections

REPO = sys.argv[1]
LOCI = {"2": ("#/definitions/", "#/responses/", "#/parameters/"),
        "3": ("#/components/",)}

def git(*a):
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True).stdout

def walk(node, out, key=None):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "$ref" and isinstance(v, str):
                out["refs"].append(v)
            elif k == "operationId" and isinstance(v, str):
                out["opids"].append(v)
            else:
                walk(v, out, k)
    elif isinstance(node, list):
        for v in node:
            walk(v, out, key)
    return out

def resolve(doc, ref):
    if not ref.startswith("#/"):
        return None          # externo: no juzgable desde este fichero
    node = doc
    for part in ref[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        if isinstance(node, dict) and part in node:
            node = node[part]
        else:
            return False
    return True

def medir(doc):
    rung = "2" if isinstance(doc.get("swagger"), str) else ("3" if isinstance(doc.get("openapi"), str) else None)
    if rung is None:
        return None
    exact = doc.get("swagger") or doc.get("openapi")
    g = walk(doc, {"refs": [], "opids": []})
    c, det = {}, {}
    info = doc.get("info") if isinstance(doc.get("info"), dict) else {}
    c["C1"] = isinstance(doc.get("info"), dict) and isinstance(doc.get("paths"), dict)
    c["C2"] = bool(info.get("title")) and bool(info.get("version"))
    if rung == "2":
        c["C3"] = bool(doc.get("host"))
        c["C4"] = isinstance(doc.get("definitions"), dict) and len(doc["definitions"]) > 0
        intrusos = [k for k in ("servers", "components", "openapi") if k in doc]
    else:
        srv = doc.get("servers")
        c["C3"] = isinstance(srv, list) and len(srv) > 0 and bool(srv[0].get("url"))
        comp = doc.get("components") if isinstance(doc.get("components"), dict) else {}
        c["C4"] = isinstance(comp.get("schemas"), dict) and len(comp["schemas"]) > 0
        intrusos = [k for k in ("definitions", "host", "basePath", "schemes", "swagger") if k in doc]
    c["C5"] = len(intrusos) == 0
    internos = [r for r in g["refs"] if r.startswith("#/")]
    malos = [r for r in internos if not r.startswith(LOCI[rung])]
    c["C6"] = (len(malos) == 0) if internos else None
    det["C6_malos"] = malos[:4]
    colgados = [r for r in internos if resolve(doc, r) is False]
    c["C7"] = (len(colgados) == 0) if internos else None
    det["C7_colgados"] = colgados[:4]
    ops = [(p, m) for p, it in (doc.get("paths") or {}).items() if isinstance(it, dict)
           for m, o in it.items() if m in ("get", "post", "put", "patch", "delete") and isinstance(o, dict)]
    sin_resp = [f"{m.upper()} {p}" for p, m in ops
                if not (doc["paths"][p][m].get("responses"))]
    c["C8"] = (len(sin_resp) == 0) if ops else None
    det["C8_sin_respuesta"] = sin_resp[:4]
    c["C9"] = bool(info.get("version")) and all(x.isdigit() for x in str(info.get("version", "")).split(".")[:1])
    dup = [k for k, v in collections.Counter(g["opids"]).items() if v > 1]
    c["C10"] = (len(dup) == 0) if g["opids"] else None
    det["C10_dup"] = dup[:4]
    return dict(rung=rung, exact=exact, checks=c, det=det, intrusos=intrusos,
                nref=len(internos), nops=len(ops))

CHECKS = ("C1","C2","C3","C4","C5","C6","C7","C8","C9","C10")
paths = sorted(p for p in git("ls-tree","-r","--name-only","HEAD").split()
               if p.startswith("spec/json/") and p.endswith(".json"))
head, nc = {}, []
for p in paths:
    raw = subprocess.run(["git","-C",REPO,"show",f"HEAD:{p}"],capture_output=True).stdout
    if raw[:40].lstrip().startswith(b"version https://git-lfs"):
        nc.append((p,"puntero LFS",raw[:40])); continue
    try:
        head[p] = medir(json.loads(raw.decode("utf-8","replace")))
    except Exception as e:
        nc.append((p,f"no parsea: {type(e).__name__}",raw[:40]))

print(f"=== EMISOR CONSTANTE, UN MOMENTO (HEAD) ===")
print(f"DEN.1 CLASIFICADOS={len(head)}   DEN.2 NO CLASIFICABLES={len(nc)}")
for n in nc: print(f"   [NC] {n[0]} :: {n[1]} :: {n[2]!r}")
for rung in ("2","3"):
    sub = {p:r for p,r in head.items() if r["rung"]==rung}
    print(f"\n-- peldano {rung}: n={len(sub)}")
    for ch in CHECKS:
        ok = sum(1 for r in sub.values() if r["checks"][ch] is True)
        ko = [p for p,r in sub.items() if r["checks"][ch] is False]
        na = sum(1 for r in sub.values() if r["checks"][ch] is None)
        print(f"   {ch}: pasa={ok} falla={len(ko)} n/a={na}" + (f"  -> {[x.split('/')[-1][:34] for x in ko]}" if ko else ""))
        for p in ko:
            d = {k:v for k,v in head[p]["det"].items() if k.startswith(ch) and v}
            if d: print(f"        {p.split('/')[-1]}: {d}")

# --- historico del unico fichero que cruza, y del que estuvo roto ---
for p in ("spec/json/AirlineCodeLookUp_v1_swagger_specification.json",
          "spec/json/HotelSearch_v3_swagger_specification.json"):
    print(f"\n=== HISTORICO {p.split('/')[-1]} ===")
    for line in git("log","--format=%H|%ad","--date=short","--reverse","--",p).splitlines():
        if not line: continue
        sha,fecha = line.split("|")
        raw = subprocess.run(["git","-C",REPO,"show",f"{sha}:{p}"],capture_output=True).stdout
        try:
            r = medir(json.loads(raw.decode("utf-8","replace")))
            ko=[k for k,v in r["checks"].items() if v is False]
            print(f"   {fecha} {sha[:8]} peldano={r['rung']} ({r['exact']}) bytes={len(raw)} fallos={ko or '-'} refs={r['nref']} ops={r['nops']}")
        except Exception as e:
            print(f"   {fecha} {sha[:8]} NO CLASIFICABLE bytes={len(raw)} :: {type(e).__name__}: {e}")
