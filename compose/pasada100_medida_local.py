#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Medida LOCAL antes de sellar -- pasada 100 (travel).

🔴 TODO lo que este fichero mide se mide con `os.walk` + regex SOBRE EL CLON
   LOCAL. Cero red, cero API, cero `raw`. Sellar despues de leer seria sellar
   sabiendo.

Obligacion 116: UNA CIFRA HEREDADA DE UNA NOMINACION SE RE-DERIVA DE LOS BYTES
ANTES DE USARSE COMO DENOMINADOR. Aqui se re-derivan las DOS que las
nominaciones de la 99 traen como numero: las **26** afirmaciones de huella
(nominacion 1) y las **95** celdas `INFRAESPECIFICADA` (nominacion 3).

Obligacion 111: UNA AFIRMACION HEREDADA ES UNA HIPOTESIS. La nominacion 1 dice
*"Cero red: los bytes ya estan descargados"*. Eso se AUDITA (seccion 5), no se
cree.
"""
import os, re, json, collections, unicodedata

FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

RE_SLUG  = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*)/([\w.-]+)')
RE_SHA   = re.compile(r'sha256[^`]{0,30}`([0-9a-f]{12,64})`')
RE_BT    = re.compile(r'`([A-Za-z0-9][\w.-]*)/([\w.-]+)`')

def texto(f):
    return open(f, encoding="utf-8").read()

# ---------- 0.1 tamanyo ----------
def tamanyo():
    b8 = sum(os.path.getsize(f) for f in FICHEROS)
    tot = 0
    for r, d, fs in os.walk("."):
        if ".git" in r.split(os.sep): continue
        for x in fs: tot += os.path.getsize(os.path.join(r, x))
    return b8, tot

# ---------- 100-M1 slugs ----------
def slugs():
    s = set()
    for f in FICHEROS:
        for o, rp in RE_SLUG.findall(texto(f)):
            s.add(f"{o}/{rp}".rstrip('.').lower())
    return s

# ---------- 100-M2 afirmaciones de huella (definicion SELLADA de la 99) ----------
def afirmaciones():
    """(a) rotulo literal `sha256` + hex 12-64 entre comillas invertidas EN LA
    MISMA LINEA, y (b) un slug owner/repo. Canal 1 = enlace github.com en la
    linea. Canal 2 = slug en prosa con backticks."""
    c1, c2 = [], []
    for f in FICHEROS:
        for i, l in enumerate(open(f, encoding="utf-8"), 1):
            if "sha256" not in l.lower(): continue
            hs = RE_SHA.findall(l)
            if len(hs) != 1: continue
            en = RE_SLUG.findall(l)
            if en:
                c1.append((f, i, f"{en[0][0]}/{en[0][1]}", hs[0], l.strip()))
            else:
                bt = [f"{o}/{r}" for o, r in RE_BT.findall(l)
                      if not r.lower().startswith(("licen","copying","notice"))]
                if len(bt) == 1:
                    c2.append((f, i, bt[0], hs[0], l.strip()))
    return c1, c2

def lineas_sha_totales():
    n = 0
    for f in FICHEROS:
        for l in open(f, encoding="utf-8"):
            if "sha256" in l.lower() and RE_SHA.findall(l): n += 1
    return n

# ---------- 100-M3 celdas INFRAESPECIFICADA ----------
def infraespecificada():
    """Se cuenta por POSICION en la fila de tabla (nominacion 2: por POSICION o
    por PALABRA, NUNCA por forma)."""
    cel = []
    for f in FICHEROS:
        for i, l in enumerate(open(f, encoding="utf-8"), 1):
            if "INFRAESPECIFICADA" not in l: continue
            cel.append((f, i, l.strip()))
    return cel

# ---------- 100-M4 declaraciones de AUSENCIA fuera de tablas (nominacion 2) ----------
# 🔴 `99-D9` APLICADO: USO vs MENCION. Un tramo entre comillas invertidas es una
#    MENCION y se quita ANTES de buscar. Y frontera de palabra, nunca subcadena:
#    `99-D9` midio que `TODO` es subcadena de `todos` en un corpus castellano.
RE_CODIGO = re.compile(r'`[^`]*`')
VOCAB_AUSENCIA = [
    r'sin licencia', r'sin concesi[oó]n', r'sin conceder', r'no concede',
    r'ninguna concesi[oó]n', r'sin fichero de licencia', r'sin manifiesto',
    r'no declara', r'nada declara', r'sin declaraci[oó]n',
    r'ausente', r'AUSENTE', r'no existe o es privado',
]

def es_fila_tabla(l):
    t = l.strip()
    return t.startswith("|") and t.count("|") >= 3

def ausencias():
    """Fuera de las tablas: prosa. Se devuelve (fichero, linea, vocablo)."""
    fuera, dentro = [], []
    rx = [(v, re.compile(r'(?<![\w])' + v + r'(?![\w])', re.I)) for v in VOCAB_AUSENCIA]
    for f in FICHEROS:
        for i, l in enumerate(open(f, encoding="utf-8"), 1):
            limpia = RE_CODIGO.sub(" ", l)          # MENCION fuera
            for v, r in rx:
                if r.search(limpia):
                    (dentro if es_fila_tabla(l) else fuera).append((f, i, v, l.strip()[:160]))
                    break
    return fuera, dentro

# ---------- 5. auditoria de la premisa "cero red" de la nominacion 1 ----------
def auditoria_premisa():
    """La nominacion 1 afirma *"Cero red: los bytes ya estan descargados"*.
    ¿Estan? Se busca cualquier artefacto de bytes de licencia en el clon."""
    hallados = []
    for r, d, fs in os.walk("."):
        if ".git" in r.split(os.sep): continue
        for x in fs:
            p = os.path.join(r, x)
            bajo = x.lower()
            if (bajo.startswith(("licen","copying","notice"))
                    or ".bin" in bajo or bajo.endswith((".sha256",".cache"))):
                hallados.append(p)
    # ¿guardan los JSON de la 99 los BYTES, o solo metadatos?
    campos = {}
    for n in ("compose/pasada99_huellas_resultado.json",):
        if os.path.exists(n):
            d = json.load(open(n, encoding="utf-8"))
            campos[n] = sorted({k for e in d for k in e}) if isinstance(d, list) else sorted(d)
    return hallados, campos

if __name__ == "__main__":
    b8, tot = tamanyo()
    print("="*78)
    print("0.1 — TAMAÑO DEL CORPUS, HOY (la 99 cerró en 7.105.994 B / 9.705.117 B)")
    print("="*78)
    print(f"  los 8 ficheros de contenido : {b8:,} B   (99: 7.105.994 ⇒ {b8-7105994:+,} B)")
    print(f"  el repositorio sin .git     : {tot:,} B   (99: 9.705.117 ⇒ {tot-9705117:+,} B)")

    s = slugs()
    print(f"\n  100-M1 slugs distintos en los 8 ficheros: {len(s):,}   (99: 1.712)")

    c1, c2 = afirmaciones()
    tl = lineas_sha_totales()
    print("\n" + "="*78)
    print("0.2 — 100-M2: LAS AFIRMACIONES DE HUELLA, RE-DERIVADAS (obligación 116)")
    print("="*78)
    print(f"  canal 1 (enlace github.com en la línea) : {len(c1)}   (99: 19)")
    print(f"  canal 2 (slug en prosa con backticks)   : {len(c2)}   (99: 7)")
    print(f"  100-M2 TOTAL de candidatos              : {len(c1)+len(c2)}   (99-M4: 26)")
    print(f"  líneas con rótulo sha256 + hex en total : {tl}   (99: 47)")
    print(f"  ⇒ fuera del denominador (sin slug en la línea): {tl-len(c1)-len(c2)}   (99: 28)")

    cel = infraespecificada()
    print("\n" + "="*78)
    print("0.3 — 100-M3: LAS CELDAS `INFRAESPECIFICADA`, RE-DERIVADAS (obligación 116)")
    print("="*78)
    print(f"  líneas que contienen el marcador: {len(cel)}   (la nominación 3 dice «95 celdas»)")
    porf = collections.Counter(f for f, _, _ in cel)
    for f, n in porf.most_common(): print(f"     {f:<28} {n}")

    fuera, dentro = ausencias()
    print("\n" + "="*78)
    print("0.4 — 100-M4: DECLARACIONES DE AUSENCIA (nominación 2)")
    print("="*78)
    print(f"  en PROSA (fuera de tablas) : {len(fuera)}")
    print(f"  en FILAS de tabla          : {len(dentro)}")
    vf = collections.Counter(v for _, _, v, _ in fuera)
    print("  vocabulario en prosa, por frecuencia:")
    for v, n in vf.most_common(): print(f"     {v:<34} {n}")
    pf = collections.Counter(f for f, _, _, _ in fuera)
    print("  por fichero:")
    for f, n in pf.most_common(): print(f"     {f:<28} {n}")

    hall, campos = auditoria_premisa()
    print("\n" + "="*78)
    print("5 — AUDITORÍA DE LA PREMISA «CERO RED» DE LA NOMINACIÓN 1 (obligación 111)")
    print("="*78)
    print(f"  artefactos de bytes de licencia en el clon: {len(hall)}")
    for p in hall[:10]: print(f"     {p}")
    for n, ks in campos.items():
        print(f"  campos de {n}:")
        print(f"     {ks}")

    json.dump({"bytes_8": b8, "bytes_repo": tot, "M1": len(s),
               "M2_canal1": len(c1), "M2_canal2": len(c2), "M2": len(c1)+len(c2),
               "lineas_sha": tl, "M3": len(cel),
               "M4_prosa": len(fuera), "M4_tabla": len(dentro),
               "M4_vocab": dict(vf), "M4_por_fichero": dict(pf),
               "bytes_cacheados": len(hall)},
              open("compose/pasada100_medida_local.json","w"), indent=1, ensure_ascii=False)
    print("\n  escrito compose/pasada100_medida_local.json")
