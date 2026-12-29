#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`104-P2a`/`104-P2b` -- NOMINACION 2 de la 103: integrar el anti-dominio CJK en
`pertenece()` y medirlo contra los 350 del barrido. CERO RED.

La 103 dejo las cuatro clases en `Patron 145` y los 20 items cazados en
`pasada103_anti_cjk.json`, pero **no lo metio en la funcion**. Esto lo mete y lo mide.

🔴 EL CJK NO TIENE FRONTERA DE PALABRA LATINA: la busqueda es por SUBCADENA, y se
   DECLARA como tal (es la excepcion que el propio diccionario de la 103 escribio).
   Por eso cada acierto se imprime CON SU CONTEXTO: `103-D2` / `Patron 145` midieron que
   un repo entra al corpus porque su descripcion dice `非旅游` ("NO es promocion
   turistica") -- la negacion contiene la palabra que niega.
"""
import json, os, sys, collections, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece

anti_cjk = json.load(open("compose/pasada103_anti_cjk.json", encoding="utf-8"))
CLASES = anti_cjk["anti_cjk"]
CAZADOS_103 = anti_cjk["cazados"]
PLANA = [(w, k) for k, v in CLASES.items() for w in v]

def _n(s): return (s or "").lower()

def anti_cjk_hits(txt):
    t = _n(txt); return sorted({(w, k) for w, k in PLANA if _n(w) in t})

def pertenece_v2(slug, desc="", topics=()):
    """pertenece() de la 103 + anti-dominio CJK. El descarte es AUDITABLE."""
    ok, motivo = pertenece(slug, desc)
    txt = f"{slug} {desc} {' '.join(topics or [])}"
    hits = anti_cjk_hits(txt)
    motivo["anti_cjk"] = [w for w, _ in hits][:8]
    motivo["clase_anti_cjk"] = sorted({k for _, k in hits})
    if hits: ok = False
    return ok, motivo

b = json.load(open("compose/pasada103_barrido_cjk.json", encoding="utf-8"))
TODOS = {}
for clase in ("industria", "descartes"):
    for slug, it in b[clase].items(): TODOS[slug] = dict(it, clase_103=clase)
print(f"=== DENOMINADOR RE-DERIVADO (obligacion 116): industria={len(b['industria'])} + "
      f"descartes={len(b['descartes'])} = {len(TODOS)} (suma publicada por la 103: {b['suma_comprobada']})")
assert len(TODOS) == b["suma_comprobada"], "🔴 la suma no cuadra -- ABORTA"

cambian, reparto = [], collections.Counter()
for slug, it in TODOS.items():
    hits = anti_cjk_hits(f"{slug} {it.get('desc') or ''}")
    era_industria = it["clase_103"] == "industria"
    if hits and era_industria:
        clases = sorted({k for _, k in hits})
        cambian.append({"slug": slug, "stars": it.get("stars"), "desc": (it.get("desc") or "")[:90],
                        "palabras": [w for w, _ in hits][:6], "clases": clases,
                        "ya_cazado_a_mano_por_la_103": slug in CAZADOS_103,
                        "ya_en_corpus": it.get("ya_en_corpus")})
        for k in clases: reparto[k] += 1

nuevos_que_la_103_no_cazo = [c for c in cambian if not c["ya_cazado_a_mano_por_la_103"]]
print(f"\n=== `104-P2a` -- items de los {len(TODOS)} que CAMBIAN DE CLASE al integrar anti_cjk")
print(f"    bar sellado: > 20 (= lo que la 103 cazo A MANO) · MEDIDO: {len(cambian)}")
print(f"    de ellos, NO estaban en los 20 de la 103: {len(nuevos_que_la_103_no_cazo)}")
print(f"    reparto por clase (obligacion 118): {dict(reparto)} suma={sum(reparto.values())}")
P2a = "ACIERTO" if len(cambian) > 20 else "REFUTADA"
print(f"    => {P2a}")
print(f"\n    LOS QUE LA 103 NO CAZO A MANO (ordenados por estrellas):")
for c in sorted(nuevos_que_la_103_no_cazo, key=lambda x: -(x["stars"] or 0))[:16]:
    print(f"    🆕❌ {c['slug']} [{c['stars']}★] {c['clases']} palabras={c['palabras']}")
    print(f"         :: {c['desc'][:80]}")

# ---- `104-P2b`: las dos mitades ------------------------------------------------
iptv_103 = [s for s, v in CAZADOS_103.items() if "iptv_hotel" in v]
iptv_ahora = [c["slug"] for c in cambian if "iptv_hotel" in c["clases"]]
cazados_de_los_16 = [s for s in iptv_103 if s in iptv_ahora]
print(f"\n=== `104-P2b` mitad 1 -- la clase `iptv_hotel` sobre los {len(iptv_103)} que la 103 nombro")
print(f"    MEDIDO: {len(cazados_de_los_16)} de {len(iptv_103)}")
faltan = [s for s in iptv_103 if s not in iptv_ahora]
for s in faltan: print(f"    🔴 NO CAZADO: {s} :: {(TODOS.get(s) or {}).get('desc','(no esta en los 350)')[:70]}")

# los 268 depurados = industria(296) - 20 cazados - 8 ya en corpus? se re-deriva:
depurados = [s for s in b["industria"] if s not in CAZADOS_103]
colateral = [c for c in cambian if c["slug"] in depurados and not c["ya_cazado_a_mano_por_la_103"]]
print(f"\n=== `104-P2b` mitad 2 -- daño colateral sobre los depurados")
print(f"    depurados re-derivados: {len(depurados)} · colateral MEDIDO: {len(colateral)}")
P2b = "ACIERTO" if (len(cazados_de_los_16) == len(iptv_103) and len(colateral) == 0) else "REFUTADA"
print(f"    => `104-P2b` {P2b} (exige 16/16 Y colateral 0 -- obligacion 110)")

json.dump({"104-P2a": {"estado": P2a, "bar": "> 20", "medido": len(cambian),
                       "no_cazados_a_mano_por_la_103": len(nuevos_que_la_103_no_cazo),
                       "reparto": dict(reparto), "detalle": cambian},
           "104-P2b": {"estado": P2b, "iptv_cazados": len(cazados_de_los_16),
                       "iptv_nombrados_por_la_103": len(iptv_103), "no_cazados": faltan,
                       "colateral": len(colateral), "detalle_colateral": colateral},
           "denominador": len(TODOS)},
          open("compose/pasada104_cjk_resultado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada104_cjk_resultado.json")
