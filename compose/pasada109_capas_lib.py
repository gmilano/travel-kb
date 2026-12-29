#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LIBRERIA SIN EFECTOS de `capa_de` -- arregla `108-D2` de raiz. pasada 109 (travel). CERO RED.

`108-D2`: `from pasada106_capas import capa_de` REESCRIBIO `pasada106_capas.json`, artefacto
sellado de otra pasada, porque ese modulo hace su trabajo A NIVEL SUPERIOR.
🔴 La salida facil seria COPIAR el diccionario `CAPAS` aqui. Eso crea una BIFURCACION SILENCIOSA:
   si la 106 lo cambia, esta copia miente sin avisar.
✅ Lo que se hace: se LEE el fuente de `pasada106_capas.py`, se extraen por `ast` SOLO los nodos
   `CAPAS`, `CONTROL_POS`, `_hay_b` y `capa_de`, y se ejecutan en un espacio propio. Ningun nodo
   de nivel superior con efectos entra. **La identidad con el original queda garantizada por
   construccion, no por disciplina.**
"""
import ast, os, re, unicodedata

_AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(_AQUI, "pasada106_capas.py")
_QUIERO = {"CAPAS", "CONTROL_POS", "_hay_b", "capa_de"}

def _cargar():
    src = open(FUENTE, encoding="utf-8").read()
    arbol = ast.parse(src)
    nodos, vistos = [], set()
    for n in arbol.body:
        nombre = None
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            nombre = n.targets[0].id
        elif isinstance(n, ast.FunctionDef):
            nombre = n.name
        if nombre in _QUIERO:
            nodos.append(n); vistos.add(nombre)
    faltan = _QUIERO - vistos
    if faltan:
        raise SystemExit(f"🔴 ABORTA: no se hallaron en {FUENTE}: {sorted(faltan)}")
    ns = {"re": re, "unicodedata": unicodedata, "_norm": _norm}
    exec(compile(ast.Module(body=nodos, type_ignores=[]), FUENTE, "exec"), ns)
    return ns, len(arbol.body), len(nodos)

def _norm(s):
    s = (s or "").lower()
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))

_NS, _N_TOTAL, _N_USADOS = _cargar()
CAPAS       = _NS["CAPAS"]
CONTROL_POS = _NS["CONTROL_POS"]
capa_de     = _NS["capa_de"]
VOCAB_PLANO = [w for v in CAPAS.values() for w in v]
PROCEDENCIA = (f"extraido por `ast` de pasada106_capas.py: {_N_USADOS} nodos de {_N_TOTAL} "
               f"de nivel superior; {len(CAPAS)} capas, {len(VOCAB_PLANO)} terminos")

if __name__ == "__main__":
    print("=== " + PROCEDENCIA)
    print(f"    capas: {list(CAPAS)}")
    for s in CONTROL_POS:
        c, h = capa_de(s, "")
        print(f"  {'✅' if c else '🔴'} POSITIVO {s:<30} -> capa={c}")
    for s in ["SwedbankAB/Swedbank", "mhnramesh/mhngroups", "ManojKumarPatnaik/Major-project-list"]:
        c, _ = capa_de(s, "")
        print(f"  {'✅' if not c else '🔴'} NEGATIVO {s:<30} -> capa={c}")
