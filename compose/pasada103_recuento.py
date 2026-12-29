#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""NOMINACION 3 de la 102 (`102-D7`): CABECERA DE DATO vs CABECERA DE RECUENTO.
pasada 103 (travel). CERO RED.

🔴 DOS VARIANTES, LAS DOS EN EL FICHERO, para que el descarte sea auditable y no
   silencioso (igual que `RE_VAR_A/B/C` de la 102):

   VARIANTE 1 -- POR VOCABULARIO DE CABECERA. Marca recuento si alguna de las
      OTRAS cabeceras esta en una lista de palabras que cuentan (`n`, `total`,
      `celdas`, `repos`...) y >=80 % de las celdas no-licencia son solo cifra.
      🔴 DESCARTADA: no caza la tabla que `102-D7` NOMBRA. Sus cabeceras son
      `Blobs`, `Longitudes crudas`, `Normalizadas a LF` -- ninguna esta en
      ninguna lista razonable, porque **una lista de vocabulario no puede
      enumerar las maneras en que una columna cuenta** (familia `96-D10`).

   VARIANTE 3 ✅ -- LA QUE SE ADOPTA. V1 y V2 cazan tablas DISTINTAS y ninguna
      es superconjunto de la otra: `| Licencia | Repos |` de `repos/foundations.md`
      la caza V1 y la pierde V2, porque **`Repos` es AMBIGUA** -- nombra al SUJETO
      en una tabla de declaracion y al RECUENTO en una de agregacion. 🔑 **La
      ambiguedad no se resuelve en el nombre de la columna sino en SUS CELDAS:**
      una columna sujeto contiene slugs; una columna de recuento contiene cifras.
      V3 = V2 pero probando las CELDAS de la columna sujeto candidata.

   VARIANTE 2 -- POR ESTRUCTURA, SIN VOCABULARIO DE RECUENTO. Lo que
      distingue una tabla de recuento no es como se llaman sus columnas: es que
      **la columna de licencia ES LA CLAVE DE LA FILA y no hay columna SUJETO**
      que nombre la cosa licenciada. En una tabla de declaracion siempre hay un
      Repo / Plataforma / Proyecto / Fichero del que la licencia es ATRIBUTO.
      La prueba numerica se hace **tras quitar el marcado** (`desmarca`) y los
      parentesis, porque en esta KB las celdas llevan emoji, negrita y huella.
"""
import re, os, json, importlib.util

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
p99 = carga("compose/pasada99_familias_publicadas.py", "p99")
desmarca = p99.desmarca

RE_SEP = re.compile(r'^\|?[\s:|-]*-{2,}[\s:|-]*\|?$')
RE_CAB = re.compile(r'licen[cs]ia|licen[cs]e', re.I)
RE_CAB_RECUENTO_V1 = re.compile(
    r'^\W*(?:n|n[ºo°]|num|núm|cantidad|conteo|recuento|celdas?|filas?|repos?|'
    r'repositorios?|items?|veces|total(?:es)?|frecuencia|apariciones|'
    r'count|cells?|rows?|freq)\b', re.I)
# SUJETO: la cosa de la que la licencia es atributo.
RE_CAB_SUJETO = re.compile(
    r'(repo|repositorio|proyecto|project|plataforma|platform|agente|agent|'
    r'herramienta|tool|libreria|librer|library|paquete|package|fichero|archivo|'
    r'file|slug|nombre|name|producto|product|solucion|soluci|servicio|service|'
    r'motor|engine|stack|componente|vertical|dataset|modelo|model|sdk|api)', re.I)
RE_PAREN = re.compile(r'\s*\((?:[^()]*|\([^()]*\))*\)')
RE_SOLO_CIFRA = re.compile(r'^\W*[\d][\d.,  %]*\W*$')

def _fila(l): return [c.strip() for c in l.strip().strip("|").split("|")]

def tablas():
    out = []
    for f in FICHEROS:
        L = open(f, encoding='utf-8').read().split("\n")
        i = 0
        while i < len(L):
            ls = L[i].lstrip()
            if ls.startswith("|"):
                sig = L[i+1] if i+1 < len(L) else ""
                if RE_SEP.match(sig.strip()) and sig.count("|") >= 2:
                    cabs = _fila(L[i])
                    idx = [k for k, c in enumerate(cabs) if RE_CAB.search(c)]
                    if idx:
                        col, filas, j = idx[0], [], i + 2
                        while j < len(L) and L[j].lstrip().startswith("|"):
                            if not RE_SEP.match(L[j].lstrip().strip()):
                                filas.append(_fila(L[j]))
                            j += 1
                        out.append((f, cabs, col, filas)); i = j; continue
            i += 1
    return out

def frac_numerica(cabs, col, filas):
    tot = num = 0
    for fl in filas:
        for k, c in enumerate(fl):
            if k == col or k >= len(cabs): continue
            c = RE_PAREN.sub("", desmarca(c)).strip()
            if not c or c in "—-–": continue
            tot += 1
            if RE_SOLO_CIFRA.match(c): num += 1
    return (num / tot) if tot else 0.0, tot

def n_celdas(g):
    return sum(1 for _, cabs, col, filas, *_ in g for fl in filas if col < len(fl))

T = tablas()
v1_rec, v1_dec, v2_rec, v2_dec = [], [], [], []
for f, cabs, col, filas in T:
    otras = [c for k, c in enumerate(cabs) if k != col]
    fr, tot = frac_numerica(cabs, col, filas)
    # --- variante 1 (vocabulario) ---
    cab_rec = sum(1 for c in otras if RE_CAB_RECUENTO_V1.match(c))
    (v1_rec if (otras and cab_rec >= 1 and fr >= 0.80) else v1_dec).append((f, cabs, col, filas, fr))
    # --- variante 2 (estructura: sin columna SUJETO y licencia como clave) ---
    hay_sujeto = any(RE_CAB_SUJETO.search(c) for c in otras)
    es_rec = (not hay_sujeto) and col == 0 and bool(otras) and fr >= 0.80 and tot > 0
    (v2_rec if es_rec else v2_dec).append((f, cabs, col, filas, fr))

res = {
 "denominador_heredado_celdas": n_celdas([(f,c,co,fi,0) for f,c,co,fi in T]),
 "tablas_con_columna_licencia": len(T),
 "VARIANTE_1_vocabulario": {
   "tablas_recuento": len(v1_rec), "celdas_recuento": n_celdas(v1_rec),
   "caza_la_tabla_de_102D7": any(f == "repos/trending.md" and "Blobs" in cabs
                                 for f, cabs, _, _, _ in v1_rec)},
 "VARIANTE_2_estructura": {
   "tablas_recuento": len(v2_rec), "celdas_recuento": n_celdas(v2_rec),
   "celdas_declaracion": n_celdas(v2_dec),
   "suma": n_celdas(v2_rec) + n_celdas(v2_dec),
   "caza_la_tabla_de_102D7": any(f == "repos/trending.md" and "Blobs" in cabs
                                 for f, cabs, _, _, _ in v2_rec)},
 "VARIANTE_2_detalle": [
   {"fichero": f, "cabeceras": cabs, "n_filas": len(filas),
    "frac_numerica": round(fr, 3),
    "clave_licencia": [desmarca(x[col]) for x in filas if col < len(x)][:12]}
   for f, cabs, col, filas, fr in v2_rec],
}
# reparto por fichero de las celdas de recuento (obligacion 118: con su suma)
rep = {}
for f, cabs, col, filas, fr in v2_rec:
    rep[f] = rep.get(f, 0) + sum(1 for x in filas if col < len(x))
res["VARIANTE_2_celdas_recuento_por_fichero"] = rep
res["VARIANTE_2_celdas_recuento_suma"] = sum(rep.values())

# --- VARIANTE 3: adoptada ---
v3_rec, v3_dec = [], []
for f, cabs, col, filas in T:
    otras = [(k, c) for k, c in enumerate(cabs) if k != col]
    fr, tot = frac_numerica(cabs, col, filas)
    sujeto = False
    for k, c in otras:
        if not RE_CAB_SUJETO.search(c): continue
        tc = nc = 0
        for fl in filas:
            if k >= len(fl): continue
            v = RE_PAREN.sub("", desmarca(fl[k])).strip()
            if not v or v in "\u2014-\u2013": continue
            tc += 1
            if RE_SOLO_CIFRA.match(v): nc += 1
        if tc == 0 or (nc / tc) < 0.80: sujeto = True; break
    es_rec = (not sujeto) and col == 0 and bool(otras) and fr >= 0.80 and tot > 0
    (v3_rec if es_rec else v3_dec).append((f, cabs, col, filas, fr))
res["VARIANTE_3_estructura_mas_celdas"] = {
  "tablas_recuento": len(v3_rec), "celdas_recuento": n_celdas(v3_rec),
  "celdas_declaracion": n_celdas(v3_dec),
  "suma": n_celdas(v3_rec) + n_celdas(v3_dec),
  "caza_la_tabla_de_102D7": any(f == "repos/trending.md" and "Blobs" in cabs
                                for f, cabs, _, _, _ in v3_rec),
  "caza_tambien_la_que_V2_pierde": any(f == "repos/foundations.md"
                                for f, cabs, _, _, _ in v3_rec)}
res["VARIANTE_3_detalle"] = [
  {"fichero": f, "cabeceras": cabs, "n_filas": len(filas),
   "claves_de_la_columna_licencia": [desmarca(x[col]) for x in filas if col < len(x)]}
  for f, cabs, col, filas, fr in v3_rec]

print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open("compose/pasada103_recuento.json", "w", encoding='utf-8'),
          ensure_ascii=False, indent=1)
