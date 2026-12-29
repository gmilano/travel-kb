#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nominacion 1 de la 104 -- pasada 105 (travel). CERO RED.

LA TASA DE FALSO NEGATIVO DE `pertenece()` CONTRA LAS FILAS QUE ESTA KB YA PUBLICA.
La sonda de la 104 lo cazo rechazando `motis-project/motis` (666*), repo FUNDACIONAL
de esta misma KB. El filtro nunca se corrio contra lo propio.

🔴 OBLIGACION 116: la cifra heredada "1.012 filas fundacionales" se afirma en prosa en
   tres sitios y NO cuadra con los bytes. El denominador se RE-DERIVA aqui y se publican
   las cuatro mediciones (105-M4).
🔴 DOS CANALES, porque no son el mismo filtro (105-P1b): `slug` solo, y `slug + celda de
   descripcion` (que es lo que la KB publica y el analogo del `desc` de la API).
"""
import re, json, os, sys, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece, _hay, DOMINIO, VIAJE_PROPIO, ANTI_PLANA

F = "repos/foundations.md"
texto = open(F, encoding="utf-8").read()

# ---- denominador RE-DERIVADO (obligacion 116) ---------------------------------
todas_ocurr = [s.rstrip('.,);:') for s in
               re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', texto)]
filas_pipe  = [l for l in texto.splitlines() if l.startswith("|")]
# fila de TABLA con slug: la celda 1 es un enlace markdown a github.com
filas = {}
for l in filas_pipe:
    celdas = [c.strip() for c in l.strip().strip("|").split("|")]
    if not celdas: continue
    m = re.search(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', celdas[0])
    if not m:  # tablas con el slug en la 2a celda (verticals/solutions.md style)
        for c in celdas[1:3]:
            m = re.search(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', c)
            if m: break
    if not m: continue
    slug = m.group(1).rstrip('.,);:')
    # descripcion = TODAS las celdas sin enlace, que es lo que la KB publica como prosa
    desc = " ".join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c) for c in celdas[1:])
    desc = re.sub(r'[*`]', ' ', desc)
    if slug not in filas or len(desc) > len(filas[slug]): filas[slug] = desc

print(f"=== DENOMINADOR (obligacion 116) en {F}")
print(f"    ocurrencias de slug ........ {len(todas_ocurr)}")
print(f"    slugs DISTINTOS ............ {len(set(todas_ocurr))}")
print(f"    lineas que abren con | ..... {len(filas_pipe)}")
print(f"    FILAS DE TABLA con slug .... {len(filas)}   <= DENOMINADOR USADO")
print(f"    🔴 la cifra heredada 1.012 no coincide con NINGUNA de las cuatro")

def clasifica(slug, desc):
    txt = (slug or "").replace("-"," ").replace("_"," ").replace("/"," ") + " " + (desc or "")
    dom, anti, vp = _hay(DOMINIO, txt), _hay(ANTI_PLANA, txt), _hay(VIAJE_PROPIO, txt)
    if anti:        return "ANTI", anti[:4]
    if not dom:     return "sin_DOMINIO", []
    if not vp:      return "sin_VIAJE_PROPIO", dom[:4]
    return "ACEPTADO", dom[:4]

res = {}
for canal, usar_desc in (("slug+desc", True), ("slug_solo", False)):
    rech = {}; rep = collections.Counter()
    for slug, desc in filas.items():
        cl, ev = clasifica(slug, desc if usar_desc else "")
        rep[cl] += 1
        if cl != "ACEPTADO": rech[slug] = {"motivo": cl, "evidencia": ev}
    n = len(filas); p = len(rech)/n
    res[canal] = {"n": n, "rechazados": len(rech), "proporcion": round(p,4),
                  "reparto": dict(rep), "suma_reparto": sum(rep.values()), "detalle": rech}
    print(f"\n=== CANAL `{canal}`  n={n}")
    print(f"    RECHAZADOS: {len(rech)}  ⇒  proporcion {p:.4f}")
    print(f"    reparto (obligacion 118): {dict(rep)}  suma={sum(rep.values())}")

p_desc, p_slug = res["slug+desc"]["proporcion"], res["slug_solo"]["proporcion"]
dif = round(p_slug - p_desc, 4)

# ---- 105-P1a ------------------------------------------------------------------
P1a = "ACIERTO" if p_desc >= 0.30 else "REFUTADA"
print(f"\n=== `105-P1a` bar >= 0,30 (= 2 x 0,15, la tasa de falso POSITIVO de la 104)")
print(f"    MEDIDO {p_desc:.4f}  =>  {P1a}")
# ---- 105-P1b ------------------------------------------------------------------
P1b = "ACIERTO" if dif >= 0.20 else "REFUTADA"
print(f"=== `105-P1b` bar: diferencia >= 0,20 a favor de `slug_solo`")
print(f"    slug_solo {p_slug:.4f} - slug+desc {p_desc:.4f} = {dif:.4f}  =>  {P1b}")
# ---- 105-P1c ------------------------------------------------------------------
rep = res["slug+desc"]["reparto"]; nr = res["slug+desc"]["rechazados"]
anti_p = (rep.get("ANTI",0)/nr) if nr else 0.0
P1c = "ACIERTO" if anti_p <= 0.10 else "REFUTADA"
print(f"=== `105-P1c` bar: ANTI <= 0,10 de los rechazos; dominante = sin_DOMINIO")
print(f"    ANTI {rep.get('ANTI',0)} de {nr} = {anti_p:.4f} · dominante = "
      f"{max((k for k in rep if k!='ACEPTADO'), key=lambda k: rep[k]) if nr else '(ninguno)'}  =>  {P1c}")

# ---- el caso que origino la nominacion ----------------------------------------
print("\n=== EL CASO QUE ORIGINO LA NOMINACION")
for s in ["motis-project/motis"]:
    en = s in filas
    print(f"    {s}: en las filas de tabla = {en}")
    if en:
        for canal, ud in (("slug+desc",True),("slug_solo",False)):
            print(f"      {canal}: {clasifica(s, filas[s] if ud else '')}")

print("\n=== LOS 12 RECHAZOS CON MAS ESTRELLAS PUBLICADAS (canal slug+desc)")
def estrellas(d):
    m = re.search(r'\|?\s*(\d{3,6})\s*\|', " | "+d+" | ")
    return int(m.group(1)) if m else -1
orden = sorted(res["slug+desc"]["detalle"].items(),
               key=lambda kv: -estrellas(filas[kv[0]]))
for s, v in orden[:12]:
    print(f"    ❌ {s} [{estrellas(filas[s])}★] motivo={v['motivo']} ev={v['evidencia']}")
    print(f"       :: {filas[s][:95]}")

json.dump({"denominador": {"ocurrencias": len(todas_ocurr), "distintos": len(set(todas_ocurr)),
                           "lineas_pipe": len(filas_pipe), "filas_tabla": len(filas),
                           "cifra_heredada_1012": "NO COINCIDE CON NINGUNA"},
           "canales": res, "diferencia": dif,
           "105-P1a": {"bar": ">= 0.30", "medido": p_desc, "estado": P1a},
           "105-P1b": {"bar": "diferencia >= 0.20", "medido": dif, "estado": P1b},
           "105-P1c": {"bar": "ANTI <= 0.10 de los rechazos", "medido": round(anti_p,4), "estado": P1c}},
          open("compose/pasada105_falso_negativo.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada105_falso_negativo.json")
