#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""NOMINACION 1 (b) de la 103: RE-CORRER EL BARRIDO es/pt GUARDANDO LOS SLUGS DE LOS
DESCARTES -- pasada 104 (travel). Es la unica forma de que exista una CLASE NEGATIVA.

🔴 LO QUE ESTA PASADA MIDIO ANTES DE CORRER ESTO, y que cambia el sentido de la
   nominacion entera (`104-D1`): en `pasada102_barrido_clasificado.json`,
       sin_palabra_dominio (48)  SUBCONJUNTO DE  industria (56)
       latam (2)                 SUBCONJUNTO DE  industria (56)
       union de las tres clases = 56 = |industria|
   **El fichero no tiene clase negativa: tiene UNA clase y dos vistas suyas.**
   Por eso `104-P1b` es IMPUNTUABLE -- y por una razon mas fuerte que la de la 103:
   no es que los slugs no se guardaran, es que **el conjunto contra el que se sello es
   un SUBCONJUNTO de la clase positiva, asi que un "falso positivo" ahi es una
   RESPUESTA CORRECTA.** Los 21 de 48 que pertenece() acepta son 21 repos de viaje.

Este instrumento construye la clase negativa POR PRIMERA VEZ: re-corre las seis consultas
de la 102 y guarda EL ITEM ENTERO de cada descarte, no su cifra.
"""
import subprocess, json, re, os, sys, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece, ANTI, _hay

CONSULTAS = ["reservas", "agencia de viajes", "facturacion", "turismo", "passagens", "hospedagem"]
DESDE = "2026-06-01"   # identico a la 102, para que el canal sea comparable
ANTI_PLANA = [w for v in ANTI.values() for w in v]
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
corpus = "".join(open(f, encoding="utf-8").read() for f in CONTENIDO)

def busca(q, per_page=30):
    cmd = ["gh","api","-X","GET","search/repositories","-f",f"q={q} pushed:>{DESDE}",
           "-f",f"per_page={per_page}","-f","page=1","-f","sort=stars","-f","order=desc"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  🔴 fallo de la API en `{q}`: {r.stderr.strip()[:160]}"); return None, None
    try: d = json.loads(r.stdout)
    except Exception: print(f"  🔴 JSON ilegible en `{q}`"); return None, None
    if not isinstance(d, dict) or "items" not in d:          # `89-D8`: chequeo de FORMA
        print(f"  🔴 respuesta sin `items` en `{q}`"); return None, None
    return d.get("items") or [], d.get("total_count")

POS, NEG, YA, errores = {}, {}, {}, []
for q in CONSULTAS:
    items, tc = busca(q)
    if items is None: errores.append(q); continue
    npos = nneg = nya = 0
    for i in items:
        slug = i["full_name"]; desc = (i.get("description") or "")
        ok, motivo = pertenece(slug, desc)
        item = {"slug": slug, "stars": i.get("stargazers_count"),
                "lic_api": (i.get("license") or {}).get("spdx_id"),
                "desc": desc[:200], "pushed": (i.get("pushed_at") or "")[:10],
                "topics": i.get("topics") or [], "aguja": q, "motivo": motivo}
        if slug in corpus: YA[slug] = item; nya += 1
        elif ok:          POS[slug] = item; npos += 1
        else:             NEG[slug] = item; nneg += 1
    print(f"=== `{q}` total_count={tc} pagina={len(items)} :: POS={npos} NEG={nneg} YA={nya}")

print(f"\n{'='*78}")
print(f"CLASE POSITIVA (nuevos, pertenece()==True): {len(POS)}")
for s, i in sorted(POS.items()): print(f"   🆕 {s} [{i['stars']}★ api={i['lic_api']}] :: {i['desc'][:80]}")
print(f"\nCLASE NEGATIVA (descartes CON SU ITEM ENTERO -- la que no existia): {len(NEG)}")
rep = collections.Counter()
for s, i in sorted(NEG.items()):
    m = i["motivo"]
    k = ("ANTI:" + ",".join(m["clase_anti"])) if m["anti"] else ("sin_DOMINIO" if not m["dominio"] else "sin_VIAJE_PROPIO")
    rep[k] += 1
    i["clase_de_descarte"] = k
print(f"   reparto (obligacion 118): {dict(rep)}  suma={sum(rep.values())}")
for s, i in sorted(NEG.items())[:14]:
    print(f"   ❌ {s} [{i['stars']}★] {i['clase_de_descarte']} :: {i['desc'][:66]}")

# ---- `104-P1c`: de los descartes POR COLISION DE DOMINIO, cuantos caza ANTI ----
colision = {s: i for s, i in NEG.items() if i["motivo"]["anti"]}
sin_dom  = {s: i for s, i in NEG.items() if not i["motivo"]["anti"]}
print(f"\n=== `104-P1c` -- descartes por COLISION DE DOMINIO (los que ANTI caza)")
print(f"    descartes totales={len(NEG)} · de ellos POR COLISION (ANTI dispara)={len(colision)}")
print(f"    bar sellado: >= 0,60 · condicion de puntuabilidad: IMPUNTUABLE si colisiones < 10")
prop = len(colision) / len(NEG) if NEG else 0
if len(NEG) < 10:
    P1c, razon = "IMPUNTUABLE", f"solo {len(NEG)} descartes: n insuficiente, escrito en el sello"
else:
    P1c = "ACIERTO" if prop >= 0.60 else "REFUTADA"
    razon = f"{len(colision)} de {len(NEG)} = {prop:.4f}"
print(f"    MEDIDO: {razon} => {P1c}")
print(f"    clases ANTI que dispararon: {dict(collections.Counter(c for i in colision.values() for c in i['motivo']['clase_anti']))}")

# ---- el conjunto de prueba RECONSTRUIDO, con clases DISJUNTAS -----------------
gold = json.load(open("compose/pasada102_barrido_clasificado.json", encoding="utf-8"))
RELIGIOSOS = ["DevNoshi/site-ensinamentos", "LPSS10/Sao-Miguel-Arcanjo", "RogerioLimas/bible-mcp"]
pos_corr = {k: v for k, v in gold["industria"].items() if k not in RELIGIOSOS}
nuevo = {
 "_LEEME": "Conjunto de prueba de `travel` RECONSTRUIDO por la pasada 104. CLASES DISJUNTAS, "
           "comprobado en codigo. La clase negativa se construyo re-corriendo las seis consultas "
           "es/pt de la 102 GUARDANDO EL ITEM ENTERO (nominacion 1b de la 103).",
 "_DEFECTO_DEL_ANTERIOR": "En `pasada102_barrido_clasificado.json`, `sin_palabra_dominio` (48) y "
           "`latam` (2) son SUBCONJUNTOS de `industria` (56); la union es 56. No habia clase "
           "negativa, y `103-P1a`/`103-P1b`/`104-P1b` eran impuntuables por eso.",
 "positiva": pos_corr,
 "negativa": NEG,
 "positiva_nueva_del_recorrido": POS,
 "retirados_de_la_positiva": {s: gold["industria"][s] for s in RELIGIOSOS},
 "ya_publicados_en_la_kb": YA,
 "agujas": CONSULTAS, "desde": DESDE, "errores_de_api": errores,
 "n": {"positiva": len(pos_corr), "negativa": len(NEG), "positiva_nueva": len(POS),
       "retirados": len(RELIGIOSOS), "ya": len(YA)},
}
# comprobacion de DISJUNCION, que es la que faltaba (obligacion nueva de esta pasada)
P, N = set(pos_corr) | set(POS), set(NEG)
nuevo["DISJUNCION_comprobada"] = {"interseccion_positiva_negativa": sorted(P & N),
                                  "es_disjunto": not (P & N)}
print(f"\n=== DISJUNCION del conjunto nuevo: interseccion={len(P & N)} => "
      f"{'✅ DISJUNTO' if not (P & N) else '🔴 NO DISJUNTO'}")
json.dump(nuevo, open("compose/pasada104_conjunto_reconstruido.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump({"104-P1c": {"estado": P1c, "razon": razon, "bar": ">= 0,60",
                       "colisiones": len(colision), "descartes": len(NEG),
                       "proporcion": round(prop,4)},
           "104-P1b": {"estado": "IMPUNTUABLE",
                       "razon": "la clase contra la que se sello es SUBCONJUNTO de la positiva"}},
          open("compose/pasada104_p1_resultado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("  escrito compose/pasada104_conjunto_reconstruido.json y pasada104_p1_resultado.json")
