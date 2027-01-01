#!/usr/bin/env python3
"""166-P4 v2 - corregido tras el defecto 166-D1.

v1 tomaba «la primera celda con una familia de licencia» como la afirmacion de concesion.
En esta KB eso es FALSO por diseno: buena parte de las tablas son COMPARACIONES DE CANAL
(insignia vs fichero vs API), donde varias celdas llevan familias DISTINTAS a proposito.
Leer una de ellas como «la afirmacion de la KB» FABRICA contradicciones a partir de un
desacuerdo de canales correctamente publicado. (Misma familia que `89-D4` de retail:
una multiplicidad MEDIDA leida como un error.)

v2: se localiza la CABECERA de cada tabla, se toma el INDICE de la columna cuyo encabezado
es de licencia, y solo se lee esa columna. Una tabla sin columna de licencia no se mira.
Si la tabla tiene MAS DE UNA columna de licencia, es una comparacion de canal: se EXCLUYE.
"""
import re, sys, collections

FAM = [
    ("agpl", r"\bagpl"), ("lgpl", r"\blgpl"), ("gpl", r"\bgplv?[23]?\b|\bgpl-"),
    ("mit", r"\bmit\b"), ("apache", r"\bapache\b"), ("bsd", r"\bbsd\b"),
    ("mpl", r"\bmpl\b|mozilla public"), ("osl", r"\bosl\b"), ("afl", r"\bafl\b"),
    ("epl", r"\bepl\b"), ("unlicense", r"\bunlicense\b"), ("cc0", r"\bcc0\b"),
    ("cc-by", r"\bcc[- ]by\b"), ("elastic", r"\belastic licen"),
    ("bsl", r"\bbusiness source\b|\bbsl\b"),
    ("propietario", r"\bpropietari|\bproprietary\b|todos los derechos reservados"),
    ("noassertion", r"noassertion"),
    ("desconocida", r"\bunknown\b|\bdesconocida\b|\bsin licencia\b|\bsin concesi|\bninguna\b|\bnone\b"),
]
LICHDR = re.compile(r"licenc|licens", re.I)
SEP = re.compile(r"^\|[\s:|-]+\|?\s*$")
SLUG = re.compile(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?=[)\s|,.]|$)")
REMED = re.compile(r"(decía|decia|hoy se lee|re-?medi|re-?verific|antes decía|ahora dice|corrig|«dos licencias»|una licencia|en realidad)", re.I)

def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]

def families(t):
    t = t.lower()
    return frozenset(n for n, p in FAM if re.search(p, t))

def main(path):
    obs = collections.defaultdict(list)
    tables = excl_multi = excl_nolic = 0
    hdr = None; licidx = None; ln_hdr = 0
    prev = None
    with open(path, encoding="utf-8") as fh:
        lines = fh.readlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("|") and i + 1 < len(lines) and SEP.match(lines[i+1].rstrip()):
            hdr = cells(line); ln_hdr = i + 1
            idxs = [k for k, h in enumerate(hdr) if LICHDR.search(re.sub(r"[*`]", "", h))]
            tables += 1
            if len(idxs) == 0:
                licidx = None; excl_nolic += 1
            elif len(idxs) > 1:
                licidx = None; excl_multi += 1     # comparacion de canal: se excluye entera
            else:
                licidx = idxs[0]
            i += 2
            continue
        if line.startswith("|") and licidx is not None:
            c = cells(line)
            if licidx < len(c):
                slugs = {m.group(1).lower().rstrip(".") for m in SLUG.finditer(line)}
                if len(slugs) == 1:
                    f = families(c[licidx])
                    if f:
                        obs[next(iter(slugs))].append(
                            (f, c[licidx], i + 1, bool(REMED.search(line)), ln_hdr))
        i += 1

    print(f"tablas con cabecera detectada: {tables}")
    print(f"  excluidas por NO tener columna de licencia: {excl_nolic}")
    print(f"  excluidas por tener VARIAS columnas de licencia (comparacion de canal): {excl_multi}")
    print(f"afirmaciones leidas de la columna de licencia: {sum(len(v) for v in obs.values())}")
    print(f"slugs distintos: {len(obs)}")
    strict, soft = [], []
    for slug, o in sorted(obs.items()):
        if len({x[0] for x in o}) < 2:
            continue
        nr = [x for x in o if not x[3]]
        (strict if len({x[0] for x in nr}) >= 2 else soft).append((slug, nr if nr else o))
    print(f"\n== CONTRADICCIONES DE FAMILIA en la columna de licencia: {len(strict)} ==")
    for slug, o in strict:
        print(f"\n  {slug}")
        for f, cell, ln, _, lh in o:
            print(f"    :{ln} (cabecera :{lh})  {sorted(f)}  <- {cell[:100]}")
    print(f"\n== explicadas por re-medicion fechada (NO cuentan): {len(soft)} ==")
    for slug, o in soft:
        print(f"    {slug}: {sorted({tuple(sorted(x[0])) for x in o})}")

main(sys.argv[1])
