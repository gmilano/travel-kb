#!/usr/bin/env python3
"""166-P4 - una sola afirmacion de concesion por repositorio en agents/top.md.

Cero red. Recorre las filas de tabla, extrae (slug, celda de licencia) y agrupa por slug.
Dos controles OBLIGATORIOS antes de leer el veredicto, ambos comprados por defectos previos:
  * 165-D2: una tabla TRANSPUESTA (`| Licencia | valor |` como fila de atributo) NO es
    una contradiccion.
  * re-medicion fechada: una fila que dice "la 164 decia X, hoy se lee Y" es exactamente
    lo que esta KB debe hacer. TAMPOCO cuenta.
"""
import re, sys, collections

FAM = [
    ("agpl",  r"\bagpl"), ("lgpl", r"\blgpl"), ("gpl", r"\bgplv?[23]?\b|\bgpl-"),
    ("mit",   r"\bmit\b"), ("apache", r"\bapache\b|\bapache-2"), ("bsd", r"\bbsd\b"),
    ("mpl",   r"\bmpl\b|mozilla public"), ("osl", r"\bosl\b"), ("afl", r"\bafl\b"),
    ("epl",   r"\bepl\b"), ("unlicense", r"\bunlicense\b"), ("cc0", r"\bcc0\b"),
    ("cc-by", r"\bcc[- ]by\b"), ("elastic", r"\belastic licen"), ("bsl", r"\bbusiness source\b|\bbsl\b"),
    ("propietario", r"\bpropietari|\bproprietary\b|todos los derechos reservados"),
    ("noassertion", r"noassertion"), ("desconocida", r"\bunknown\b|\bdesconocida\b|\bsin licencia\b|\bninguna\b"),
]
# palabras que marcan la fila como RE-MEDICION FECHADA, no como afirmacion independiente
REMED = re.compile(r"\b(decía|decia|hoy se lee|re-?medi|re-?verific|pasada \d+ (decía|decia)|antes decía|ahora dice|corrige|corregid)", re.I)
# cabecera de tabla
HEADER = re.compile(r"^\|[\s:|-]+\|$")
LICHDR = re.compile(r"\b(licencia|license|licence)\b", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?=[)\s|,.]|$)")

def families(text):
    t = text.lower()
    return frozenset(n for n, p in FAM if re.search(p, t))

def main(path):
    rows = []
    transposed = 0
    with open(path, encoding="utf-8") as fh:
        for ln, line in enumerate(fh, 1):
            if not line.startswith("|"):
                continue
            if HEADER.match(line.rstrip()):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 2:
                continue
            # CONTROL 165-D2: tabla transpuesta -> la primera celda ES el nombre del atributo
            if LICHDR.fullmatch(re.sub(r"[*`:]", "", cells[0]).strip() or "x"):
                transposed += 1
                continue
            slugs = {m.group(1).lower().rstrip(".") for m in SLUG.finditer(line)}
            if len(slugs) != 1:
                continue            # 0 slugs, o fila multi-slug: no se puede atribuir la celda
            slug = next(iter(slugs))
            # la celda de licencia es la que contiene una familia y NO es la celda del propio enlace
            best = None
            for c in cells:
                if "github.com/" in c:
                    continue
                f = families(c)
                if f:
                    best = (f, c)
                    break
            if not best:
                continue
            remed = bool(REMED.search(line))
            rows.append((slug, best[0], best[1], ln, remed))

    by = collections.defaultdict(list)
    for slug, fam, cell, ln, remed in rows:
        by[slug].append((fam, cell, ln, remed))

    print(f"filas con (slug unico + celda de licencia): {len(rows)}")
    print(f"filas de tabla TRANSPUESTA descartadas por el control 165-D2: {transposed}")
    print(f"slugs distintos con al menos una afirmacion: {len(by)}")
    strict, soft = [], []
    for slug, obs in sorted(by.items()):
        fams = {o[0] for o in obs}
        if len(fams) < 2:
            continue
        no_remed = [o for o in obs if not o[3]]
        if len({o[0] for o in no_remed}) < 2:
            soft.append((slug, obs))      # la divergencia la explica una re-medicion fechada
        else:
            strict.append((slug, no_remed))
    print(f"\n== CONTRADICCIONES DE FAMILIA, tras los dos controles: {len(strict)} ==")
    for slug, obs in strict:
        print(f"\n  {slug}")
        for fam, cell, ln, _ in obs:
            print(f"    :{ln}  {sorted(fam)}  <- {cell[:110]}")
    print(f"\n== divergencias EXPLICADAS por re-medicion fechada (NO cuentan): {len(soft)} ==")
    for slug, obs in soft[:10]:
        print(f"    {slug}: {sorted({tuple(sorted(o[0])) for o in obs})}")

if __name__ == "__main__":
    main(sys.argv[1])
