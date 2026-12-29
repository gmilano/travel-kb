#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Medida LOCAL de la pasada 103 (travel) -- seccion 0 del sobre. CERO RED.

Resuelve la NOMINACION 3 de la 102 (`102-D7`): el detector de columna heredado
lee una TABLA DE RECUENTO (`| BSD | 4 | 4 | 4 | 1 |` bajo cabecera "Licencia")
como celdas de declaracion. **El censo entero de esta KB descansa en ese
denominador.**

🔴 Obligacion 121: `celdas_de_columna_licencia()` se HEREDA sin modificar de
   `pasada99_familias_publicadas.py` (es el instrumento cuyo denominador se
   audita); el DISCRIMINADOR recuento/declaracion es NUEVO y propio.
🔴 Obligacion 116: toda cifra heredada (3.637 celdas / 625 tablas) se re-deriva
   de los bytes antes de usarse como denominador.
🔴 Obligacion 118: todo desglose se publica con su suma.
🔴 Obligacion 120: nada se localiza por numero de linea; se localiza por CONTENIDO.
"""
import re, os, json, importlib.util, collections, hashlib

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)

FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

def carga(p, nombre):
    spec = importlib.util.spec_from_file_location(nombre, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

p99 = carga("compose/pasada99_familias_publicadas.py", "p99")

res = {}

# ---------- 103-M0: tamanyo del corpus y censo de slugs -------------------
tot8 = sum(os.path.getsize(f) for f in FICHEROS)
tot_repo = 0
for r, d, fs in os.walk("."):
    if ".git" in r.split(os.sep): continue
    for x in fs: tot_repo += os.path.getsize(os.path.join(r, x))

RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?)/([A-Za-z0-9._-]{1,100})')
slugs = set()
for f in FICHEROS:
    t = open(f, encoding='utf-8').read()
    for o, rp in RE_SLUG.findall(t):
        rp = rp.rstrip('.,);:`*')
        if rp.lower().endswith('.git'): rp = rp[:-4]
        if rp and o.lower() not in ("sponsors","orgs","topics","search","about"):
            slugs.add(o + "/" + rp)
res["103-M0_bytes_8_ficheros"] = tot8
res["103-M0_bytes_repo_sin_git"] = tot_repo
res["103-M0_slugs_sin_plegar_caja"] = len(slugs)
res["103-M0p_slugs_plegando_minusculas"] = len({s.lower() for s in slugs})

# ---------- re-derivacion del denominador heredado (obligacion 116) -------
celdas, tablas = p99.celdas_de_columna_licencia()
res["103-M1_celdas_heredadas_re_derivadas"] = len(celdas)
res["103-M1_tablas_heredadas_re_derivadas"] = tablas

# ---------- 103-M2: NOMINACION 3 -- recuento vs declaracion ---------------
# Una tabla es de RECUENTO (no de declaracion) cuando la columna de licencia
# enumera FAMILIAS y las demas columnas de su fila son CIFRAS. El discriminador
# no mira la cabecera de licencia: mira las OTRAS cabeceras de la misma tabla.
RE_SEP = re.compile(r'^\|?[\s:|-]*-{2,}[\s:|-]*\|?$')
RE_CAB = re.compile(r'licen[cs]ia|licen[cs]e', re.I)
# cabecera de RECUENTO: la columna cuenta cosas, no las describe
RE_CAB_RECUENTO = re.compile(
    r'^\W*(?:n|n[ºo°]|num|núm|cantidad|conteo|recuento|celdas?|filas?|repos?|'
    r'repositorios?|items?|veces|total(?:es)?|frecuencia|apariciones|'
    r'count|cells?|rows?|freq)\b', re.I)
RE_SOLO_CIFRA = re.compile(r'^\W*[\d][\d.,  %]*\W*$')

def _fila(l): return [c.strip() for c in l.strip().strip("|").split("|")]

def tablas_con_columna_licencia():
    """Devuelve una lista de tablas: (fichero, cabeceras, col_lic, filas)."""
    out = []
    for f in FICHEROS:
        lineas = open(f, encoding='utf-8').read().split("\n")
        i = 0
        while i < len(lineas):
            l = lineas[i]; ls = l.lstrip()
            if ls.startswith("|"):
                sig = lineas[i+1] if i+1 < len(lineas) else ""
                if RE_SEP.match(sig.strip()) and sig.count("|") >= 2:
                    cabs = _fila(l)
                    idx = [k for k, c in enumerate(cabs) if RE_CAB.search(c)]
                    if idx:
                        col = idx[0]
                        filas, j = [], i + 2
                        while j < len(lineas) and lineas[j].lstrip().startswith("|"):
                            if not RE_SEP.match(lineas[j].lstrip().strip()):
                                filas.append(_fila(lineas[j]))
                            j += 1
                        out.append((f, cabs, col, filas))
                        i = j; continue
            i += 1
    return out

tbs = tablas_con_columna_licencia()
recuento, declaracion = [], []
for f, cabs, col, filas in tbs:
    otras = [c for k, c in enumerate(cabs) if k != col]
    cab_rec = sum(1 for c in otras if RE_CAB_RECUENTO.match(c))
    # proporcion de celdas NO-licencia que son solo cifra
    tot_c = num_c = 0
    for fl in filas:
        for k, c in enumerate(fl):
            if k == col or k >= len(cabs): continue
            if not c: continue
            tot_c += 1
            if RE_SOLO_CIFRA.match(c): num_c += 1
    frac = (num_c / tot_c) if tot_c else 0.0
    # RECUENTO = la mayoria de las otras cabeceras cuentan, Y sus celdas son cifras
    es_rec = bool(otras) and cab_rec >= 1 and frac >= 0.80 and len(otras) >= 1
    (recuento if es_rec else declaracion).append((f, cabs, col, filas, cab_rec, round(frac, 3)))

def n_celdas(grupo):
    n = 0
    for f, cabs, col, filas, _, _ in grupo:
        for fl in filas:
            if col < len(fl): n += 1
    return n

res["103-M2_tablas_total_con_col_licencia"] = len(tbs)
res["103-M2_tablas_RECUENTO"] = len(recuento)
res["103-M2_tablas_DECLARACION"] = len(declaracion)
res["103-M2_celdas_en_tablas_RECUENTO"] = n_celdas(recuento)
res["103-M2_celdas_en_tablas_DECLARACION"] = n_celdas(declaracion)
res["103-M2_suma_comprobada"] = n_celdas(recuento) + n_celdas(declaracion)
res["103-M2_tablas_RECUENTO_detalle"] = [
    {"fichero": f, "cabeceras": cabs, "cabeceras_de_recuento": cr,
     "fraccion_celdas_solo_cifra": fr, "n_filas": len(filas),
     "primera_fila": filas[0] if filas else []}
    for f, cabs, col, filas, cr, fr in recuento]

# ---------- serie de ruido: maximo LEIDO EN LOS FICHEROS ------------------
# Reimplementado (obligacion 121): no se usa el lector de la 102.
RE_RUIDO = re.compile(r'[Ss]erie de ruido[^\n]{0,40}?#(\d{1,4})')
mx, vistos = 0, []
for r, d, fs in os.walk("."):
    if ".git" in r.split(os.sep): continue
    for x in sorted(fs):
        if not x.endswith(".md"): continue
        try: t = open(os.path.join(r, x), encoding='utf-8').read()
        except Exception: continue
        for m in RE_RUIDO.findall(t):
            vistos.append((int(m), os.path.join(r, x)))
            mx = max(mx, int(m))
res["103_ruido_maximo_leido_en_ficheros"] = mx
res["103_ruido_campo_rotation_json"] = 23
res["103_ruido_id_a_publicar"] = max(23, mx) + 1
res["103_ruido_ids_vistos"] = sorted({v for v, _ in vistos})

print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open("compose/pasada103_medida_local.json", "w", encoding='utf-8'),
          ensure_ascii=False, indent=1)
