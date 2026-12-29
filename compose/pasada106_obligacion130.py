#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OBLIGACION 130 -- pasada 106 (travel). SE CORRE **ANTES** DE SELLAR. CERO RED.

🔴 POR QUE EXISTE: `104-D1` sello contra un conjunto cuyas clases se SOLAPABAN
   (`sin_palabra_dominio` 48 subset de `industria` 56) y la obligacion 125 PASO, porque
   `type(v).__name__` no dice nada sobre solapamiento. Esta obligacion mide el SOLAPAMIENTO
   de los conjuntos contra los que la pasada va a medir, y su resultado es LO UNICO que el
   sobre sabe de ellos.

🔴 LIMITE DECLARADO: aqui se leen TAMANYOS y SOLAPES, nunca etiquetas por item. Los slugs se
   usan solo como CLAVES DE CONJUNTO para intersectar; ninguna familia de licencia, ninguna
   clase de dominio y ningun veredicto por item se lee antes del sello.
"""
import json, re, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX_SLUG = r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)'
out = {}

# ---- CONJUNTO A: lineas con ETIQUETA CC en el corpus (nominacion 1) --------------
# 🔴 `105-D4`: la magnitud vive en el ANCHO de la linea, no en un extractor estricto.
#    Se cuentan LINEAS con etiqueta CC y los SLUGS que viven en ellas.
RX_CC = r'\bCC[ \-]?BY\b|\bCC0\b|Creative Commons'
A_lineas, A = 0, set()
por_fichero = {}
for f in CONT:
    n_f, s_f = 0, set()
    for linea in open(f, encoding="utf-8"):
        if re.search(RX_CC, linea, re.I):
            n_f += 1
            s_f |= {s.rstrip('.,);:') for s in re.findall(RX_SLUG, linea)}
    A_lineas += n_f; A |= s_f
    por_fichero[f] = {"lineas_CC": n_f, "slugs_en_esas_lineas": len(s_f)}
out["A_etiqueta_CC"] = {"lineas": A_lineas, "slugs_distintos": len(A),
                        "por_fichero": por_fichero,
                        "cota_publicada_105-D4": ">= 25 slugs en lineas con etiqueta CC"}

# ---- CONJUNTO B: las 824 filas de `pertenece()` (nominacion 2) -------------------
# 🔴 `106-D1`, cazado por esta misma obligacion en su PRIMERA ejecucion: leer el conjunto B de
#    `pasada105_falso_negativo.json` devolvio **|B| = 0**, porque ese artefacto guarda CIFRAS,
#    no items. Con un lado VACIO, `DISJUNTOS` salio `true` en DOS de las tres parejas -- es
#    decir, la obligacion que existe para que un solape no pase inadvertido PASO VACUAMENTE.
#    Familia exacta de `105-D5`/`89-D8`: la FORMA del resultado no se comprobo.
#    ⇒ B se RE-DERIVA del fichero vivo, con el mismo enumerador que la 105 (obligacion 116).
fn = json.load(open("compose/pasada105_falso_negativo.json", encoding="utf-8"))
out["B_denominador_824"] = {k: (len(v) if isinstance(v, (list, dict)) else v)
                            for k, v in fn["denominador"].items()}
out["B_denominador_824"]["🔴 el artefacto NO guarda items"] = (
    "guarda cifras; |B| leido de el = 0. B se re-deriva del fichero vivo.")

def filas_de(fichero):
    """Enumerador de la 105, re-derivado (obligacion 116): fila de tabla cuyo slug vive en la
    celda 1, o en las celdas 2-3 para el estilo de `verticals/solutions.md`."""
    filas = {}
    for l in open(fichero, encoding="utf-8").read().splitlines():
        if not l.startswith("|"): continue
        celdas = [c.strip() for c in l.strip().strip("|").split("|")]
        if not celdas: continue
        m = re.search(RX_SLUG, celdas[0])
        if not m:
            for c in celdas[1:3]:
                m = re.search(RX_SLUG, c)
                if m: break
        if not m: continue
        slug = m.group(1).rstrip('.,);:')
        desc = " ".join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c) for c in celdas[1:])
        desc = re.sub(r'[*`]', ' ', desc)
        if slug not in filas or len(desc) > len(filas[slug]): filas[slug] = desc
    return filas

# ---- CONJUNTO C: los 86 del eje de artefacto (nominacion 5) ----------------------
cr = json.load(open("compose/pasada105_canal_resultado.json", encoding="utf-8"))
out["C_eje_artefacto"] = {k: {kk: (len(vv) if isinstance(vv, (list, dict)) else vv)
                              for kk, vv in v.items()} for k, v in cr.items()}

# ---- SOLAPAMIENTO real entre los conjuntos, que es el punto de la obligacion -----
def slugs_de(obj, acc):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("slug", "full_name") and isinstance(v, str) and "/" in v: acc.add(v)
            else: slugs_de(v, acc)
    elif isinstance(obj, list):
        for v in obj: slugs_de(v, acc)
    elif isinstance(obj, str):
        if re.fullmatch(r'[A-Za-z0-9][\w.\-]*/[\w.\-]+', obj): acc.add(obj)
B, C = set(), set()
slugs_de(fn, B); slugs_de(cr, C)
B_artefacto = len(B)
FILAS_B = filas_de("repos/foundations.md")
B = set(FILAS_B)                      # <= el conjunto REAL, re-derivado del fichero vivo
out["B_denominador_824"]["|B| leido del artefacto"] = B_artefacto
out["B_denominador_824"]["|B| RE-DERIVADO del fichero vivo"] = len(B)
def par(n1, s1, n2, s2):
    i = s1 & s2
    return {"pareja": f"{n1} ∩ {n2}", "|A|": len(s1), "|B|": len(s2), "interseccion": len(i),
            "jaccard": round(len(i) / len(s1 | s2), 4) if (s1 | s2) else None,
            "DISJUNTOS": not i, "ejemplos": sorted(i)[:5]}
# 🔴 CONTROL POSITIVO DE LA PROPIA OBLIGACION (`106-D1`): sin una pareja que DEBA
#    intersectar, un `DISJUNTOS: true` no distingue «no se solapan» de «un lado esta vacio».
ctrl_pos = par("CTRL+ A", A, "CTRL+ A∪{x}", A | {"zzz/zzz"})
ctrl_neg = par("CTRL- {a/b}", {"a/b"}, "CTRL- {c/d}", {"c/d"})
print(f"CONTROL POSITIVO (debe intersectar {len(A)}): {ctrl_pos['interseccion']} "
      f"{'✅' if ctrl_pos['interseccion'] == len(A) and len(A) > 0 else '🔴'}")
print(f"CONTROL NEGATIVO (debe dar 0 con los dos lados NO vacios): "
      f"{ctrl_neg['interseccion']} {'✅' if ctrl_neg['interseccion'] == 0 else '🔴'}")
if not (ctrl_pos["interseccion"] == len(A) and len(A) > 0 and ctrl_neg["interseccion"] == 0):
    sys.exit("🔴 ABORTA: los controles de la obligacion 130 no pasan")
out["controles"] = {"positivo": ctrl_pos, "negativo": ctrl_neg}
parejas = [par("A_CC", A, "B_824", B), par("A_CC", A, "C_86", C), par("B_824", B, "C_86", C)]
for p_ in parejas:
    # 🔴 un lado vacio INVALIDA el veredicto de disyuncion, no lo confirma
    p_["VEREDICTO_LEGIBLE"] = p_["|A|"] > 0 and p_["|B|"] > 0
    if not p_["VEREDICTO_LEGIBLE"]:
        p_["DISJUNTOS"] = None
        p_["nota"] = "🔴 un lado VACIO: la disyuncion no es legible (106-D1)"
out["solapamiento"] = parejas
out["LIMITE"] = ("Se leyeron TAMANYOS y SOLAPES. Ninguna etiqueta por item, ninguna familia "
                 "de licencia y ningun veredicto de dominio se leyo antes del sello.")

json.dump(out, open("compose/pasada106_obligacion130.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1)[:4000])
