#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Familias de licencia PUBLICADAS en los 8 ficheros -- pasada 99 (travel).
Nominacion 1 de la 98: que la puerta compruebe `Patron 130` en cada pasada.

🔴 NO DETECTA POR FORMA (`98-D6`, `99-D1`). El candidato no sale de parecerse a
   `XXX-N.N` -- sale de estar en una POSICION DECLARATIVA: una celda de una
   columna cuya CABECERA dice "Licencia"/"License", **en una tabla markdown de
   verdad**, es decir con FILA SEPARADORA debajo de la cabecera. La posicion es
   estructura del documento, no parecido tipografico.

🔴 TRES DEFECTOS MIOS, CAZADOS POR LA AUDITORIA DE LA PRIMERA VERSION:
   `99-D1` la ruta `license-files` (campo de pyproject) tomada por fichero.
   `99-D3` el valor publicado arrastra `, 1.089 B sha256 1c9416eae30e`: sin
          quitarlo, `MIT` no resuelve y el "hueco" es de mi extractor.
   `99-D4` sin exigir fila separadora, la cabecera se detectaba en filas de
          DATOS y la columna salia desplazada: por eso aparecian `0`, `6`, `Si`,
          `No`, `?` y `license_spdx_id` como "familias publicadas".
"""
import re, sys, importlib.util, collections, json

FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

def carga(p, nombre):
    spec = importlib.util.spec_from_file_location(nombre, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

RE_CAB = re.compile(r'licen[cs]ia|licen[cs]e', re.I)
RE_SEP = re.compile(r'^\|?[\s:|-]*-{2,}[\s:|-]*\|?$')

def _fila(l):
    return [c.strip() for c in l.strip().strip("|").split("|")]

def celdas_de_columna_licencia():
    """(valor_crudo, fichero, linea). Cabecera VALIDA = fila con separadora debajo."""
    out, tablas = [], 0
    for f in FICHEROS:
        lineas = open(f, encoding='utf-8').read().split("\n")
        col = None
        for i, l in enumerate(lineas):
            ls = l.lstrip()
            if not ls.startswith("|"):
                col = None
                continue
            sig = lineas[i+1] if i+1 < len(lineas) else ""
            if RE_SEP.match(sig.strip()) and sig.count("|") >= 2:
                partes = _fila(l)
                idx = [k for k, c in enumerate(partes) if RE_CAB.search(c)]
                col = idx[0] if idx else None
                if col is not None: tablas += 1
                continue
            if RE_SEP.match(ls.strip()):
                continue
            if col is not None:
                partes = _fila(l)
                if col < len(partes):
                    out.append((partes[col], f, i+1))
    return out, tablas

RE_ENLACE = re.compile(r'\[([^\]]*)\]\([^)]*\)')
RE_PAREN  = re.compile(r'\s*\((?:[^()]*|\([^()]*\))*\)')
# 🔴 `99-D3`: el tamanyo y la huella son METADATO de la lectura, no parte del id
RE_METRICA = re.compile(r'[,;]?\s*\b[0-9][0-9.,  ]*\s*B\b.*$', re.I)
RE_HUELLA  = re.compile(r'[,;/]?\s*\b(?:sha256\s*)?[0-9a-f]{12,64}\b', re.I)
RE_RUTA_CITADA = re.compile(r'[,;]?\s*\b(?:main|master)?/?(?:LICEN[CS]E|COPYING|NOTICE)[\w./-]*', re.I)
RE_COLA   = re.compile(r'\s+(?:—|--|·|:|;).*$')

def desmarca(s):
    s = RE_ENLACE.sub(r'\1', s)
    return s.replace("**", "").replace("*", "").replace("`", "").strip()

def valor_declarado(celda):
    s = desmarca(celda)
    s = RE_PAREN.sub("", s)
    s = RE_METRICA.sub("", s)
    s = RE_HUELLA.sub("", s)
    s = RE_RUTA_CITADA.sub("", s)
    s = RE_COLA.sub("", s)
    return s.strip(" .,;/-")

# --- CLASIFICACION DEL RESIDUO, AUDITADA A MANO -------------------------
# 🔑 `retail` `89`: un residuo con clase residual no se puede puntuar. Aqui el
#    residuo se PARTE y cada parte dice de QUIEN es el defecto.
RE_AUSENCIA_ES = re.compile(
    r'^(?:[🔴⛔⚠️✅\s]*)(?:ning[uú]n[oa]?|sin\s+(?:licencia|concesi[oó]n|fichero|archivo)'
    r'|no\s+hay\s+(?:archivo|fichero|licencia)|ausente|sin\s+fichero\s+de\s+licencia'
    r'|ning[uú]n\s+fichero\s+de\s+licencia|no\s+existe)', re.I)
RE_NO_ES_VALOR = re.compile(r'^(?:[—\-–]|\?|s[ií]|no|n/?d|[0-9]+|[0-9]+f?|ídem|idem)$', re.I)

if __name__ == "__main__":
    norm = carga("compose/pasada98_normalizador.py", "norm99")
    celdas, tablas = celdas_de_columna_licencia()
    print(f"tablas con columna de licencia (cabecera + separadora): {tablas}")
    print(f"celdas bajo esa columna: {len(celdas)}")
    vals, donde = collections.Counter(), {}
    for c, f, i in celdas:
        v = valor_declarado(c)
        if not v or len(v) > 60: continue
        vals[v] += 1; donde.setdefault(v, (f, i))
    print(f"valores declarados distintos: {len(vals)}")

    clases = collections.defaultdict(list)
    for v, n in vals.most_common():
        can = norm.canonizar(v)
        if can and not str(can).startswith("DESCONOCIDO"):
            clases["RESUELTO"].append((v, n, can)); continue
        if RE_NO_ES_VALOR.match(v):
            clases["NO_ES_UN_VALOR"].append((v, n, can))
        elif RE_AUSENCIA_ES.match(v):
            clases["AUSENCIA_NO_LEIDA"].append((v, n, can))
        else:
            clases["FAMILIA_SIN_RESOLVER"].append((v, n, can))

    print()
    for k in ("RESUELTO", "AUSENCIA_NO_LEIDA", "FAMILIA_SIN_RESOLVER", "NO_ES_UN_VALOR"):
        tot = sum(n for _, n, _ in clases[k])
        print(f"  {k:<22} {len(clases[k]):>4} valores distintos · {tot:>5} celdas")

    print("\n🔴 AUSENCIA_NO_LEIDA — lo que estas tablas declaran y el lector NO sabe leer:")
    for v, n, _ in clases["AUSENCIA_NO_LEIDA"][:16]:
        print(f"    [{n:>3}x] {v!r}")
    print("\n🔴 FAMILIA_SIN_RESOLVER — candidatos, PARA AUDITAR A MANO (98-D6):")
    for v, n, can in clases["FAMILIA_SIN_RESOLVER"]:
        f, i = donde[v]
        print(f"    [{n:>3}x] {v!r:<44} ({f}:{i})")
    if "--json" in sys.argv:
        json.dump({k: [(v, n, str(c)) for v, n, c in vv] for k, vv in clases.items()},
                  open("compose/pasada99_familias_resultado.json", "w"), indent=1, ensure_ascii=False)
