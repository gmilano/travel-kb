#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`114-P2` (nominacion 2 de la 113, `Patron 185`): el RECALL de toda aguja pasada contra el
corpus que esta KB YA PUBLICA. CERO RED: solo lee los crudos guardados y los 8 ficheros.

Medida: para cada aguja N, el ESTRATO es el conjunto de slugs que esta KB publica cuyo
owner/repo contiene el token N; el recall es cuantos de ellos devolvio la PROPIA aguja N.
Obligacion 141: se imprime el CARDINAL del estrato y el de las fichas. Un recall de 0 con
denominador 0 NO ES UN RECALL y se marca como tal."""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*)/([A-Za-z0-9][\w.-]*)')
corpus = set()
for f in F:
    for o, r in RE_SLUG.findall(open(f, encoding="utf-8").read()):
        corpus.add(f"{o}/{r.rstrip('.')}")
corpus_lc = {s.lower() for s in corpus}

# --- fichas devueltas por cada aguja, RE-DERIVADAS de los crudos (116) ---
dev = {}
c111 = json.load(open("compose/pasada111_agujas14_crudo.json", encoding="utf-8"))["resultado"]
for a, v in c111.items():
    dev[a] = {f["slug"].lower() for f in v.get("fichas", [])}
c112 = json.load(open("compose/pasada112_agujas8_crudo.json", encoding="utf-8"))["por_termino"]
for a, v in c112.items():
    dev[a] = {f["slug"].lower() for f in v.get("fichas", [])}

# ---------- CONTROL NEGATIVO Y POSITIVO DEL OPERADOR (140), antes del veredicto ----------
FABRICADO = "zzz-no-existe-999/zzz-no-existe-999"
neg = sum(1 for a in dev if FABRICADO in dev[a])
POS_SLUG, POS_AGUJA = "li0ard/vds", "emrtd"       # la 112 lo trajo por `emrtd`
pos_ok = POS_SLUG in dev.get(POS_AGUJA, set())
controles = {
 "CONTROL_NEGATIVO": {"exigencia": f"un slug FABRICADO ({FABRICADO}) devuelve 0 en las {len(dev)} agujas",
   "medido": neg, "resultado": "PASA" if neg == 0 else "FALLA"},
 "CONTROL_POSITIVO": {"exigencia": f"`{POS_SLUG}` DEBE aparecer entre las fichas de `{POS_AGUJA}`",
   "medido": pos_ok,
   "resultado": "PASA" if pos_ok else "FALLA => el 0 agregado seria del LECTOR, no del canal (113-D5)"},
}
print(json.dumps(controles, ensure_ascii=False, indent=1))
if not (neg == 0 and pos_ok):
    sys.exit("🔴 ABORTA: 114-P2 NO MEDIBLE")

# ---------- la medida ----------
def estrato(tok):
    t = tok.lower().replace(" ", "")
    if len(t) <= 3:            # token corto: exige frontera no alfabetica (102-D1 / Patron 177)
        rx = re.compile(r'(?<![a-z0-9])' + re.escape(t) + r'(?![a-z0-9])')
        return {s for s in corpus_lc if rx.search(s)}
    return {s for s in corpus_lc if t in s}

filas, num, den = [], 0, 0
for a in sorted(dev):
    est = estrato(a)
    rec = est & dev[a]
    filas.append({"aguja": a, "fichas_devueltas": len(dev[a]), "estrato_en_el_corpus": len(est),
                  "recuperados": len(rec), "recall": round(len(rec)/len(est), 4) if est else None,
                  "medible": bool(est), "ejemplos_no_recuperados": sorted(est - dev[a])[:4]})
    num += len(rec); den += len(est)
medibles = [f for f in filas if f["medible"]]
agg = round(100*num/den, 1) if den else 0.0
p2a = {"cota": "recall agregado <= 20 %", "numerador": num, "denominador": den,
  "recall_agregado_pct": agg, "agujas_medibles": len(medibles), "agujas_sin_estrato": len(filas)-len(medibles),
  "veredicto": "ACIERTO" if agg <= 20.0 else "REFUTADA",
  "tasa_base": "0 de 25 (0,0 %) en las 4 agujas de la 113"}
supera = [f["aguja"] for f in medibles if f["recall"] and f["recall"] > 0.50]
p2b = {"cota": "al menos UNA aguja con recall > 50 %", "agujas_que_lo_superan": supera,
  "veredicto": "ACIERTO" if supera else "REFUTADA"}
out = {"controles_140": controles, "corpus_slugs": len(corpus), "agujas": len(dev),
       "114-P2a": p2a, "114-P2b": p2b, "por_aguja": filas}
json.dump(out, open("compose/pasada114_recall.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"\n{'aguja':<24}{'fichas':>7}{'estrato':>9}{'recup':>7}{'recall':>9}")
for f in filas:
    print(f"{f['aguja']:<24}{f['fichas_devueltas']:>7}{f['estrato_en_el_corpus']:>9}"
          f"{f['recuperados']:>7}{(str(f['recall']) if f['medible'] else 'NO MEDIBLE'):>9}")
print(f"\nAGREGADO: {num} de {den} = {agg} %   |   P2a={p2a['veredicto']}  P2b={p2b['veredicto']} {supera}")
