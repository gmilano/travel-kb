#!/usr/bin/env python3
"""Puerta de calidad de la KB travel - pasada 66.

Hereda de `pasada65_puerta.py` y corrige lo que la 65 dejo dicho:
  - la regla de "fila de cabecera" se IMPLEMENTA, no se comenta;
  - no se cuenta dos veces la misma linea;
  - el vocabulario de placeholder no matchea dato legitimo;
  - los bloques de codigo cercado se EXCLUYEN del corpus (la 65 se auto-marco los tests).

TODOS los controles se asertan ANTES de tocar el corpus.
"""
import os, re, sys, hashlib

REGIONES = {"North America", "EMEA", "APAC", "LATAM", "Global"}
ANCLA = "## Opportunities by region"
FICHEROS = ["README.md", "agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

# Vocabulario de placeholder: SOLO tokens que jamas son dato legitimo en esta KB.
PLACEHOLDER = {"nombre", "repo", "licencia", "descripcion", "descripción", "url",
               "ejemplo", "placeholder", "tbd", "todo", "xxx", "lorem", "foo", "bar"}

def strip_fences(text):
    """Quita bloques ``` para que la puerta no se mida a si misma."""
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence:
            out.append(line)
    return "\n".join(out)

def cells(row):
    r = row.strip()
    if not (r.startswith("|") and r.endswith("|")):
        return None
    return [c.strip() for c in r[1:-1].split("|")]

def is_separator(cs):
    return cs is not None and all(re.fullmatch(r":?-{2,}:?", c or "") for c in cs if c != "")

def scan_tables(text):
    """Devuelve (tablas, filas_de_datos, defectos). Una fila de CABECERA es la que
    precede a un separador: nunca cuenta como dato."""
    lines = text.split("\n")
    tablas = filas = 0
    defectos = []
    i = 0
    while i < len(lines):
        cs = cells(lines[i])
        nxt = cells(lines[i + 1]) if i + 1 < len(lines) else None
        if cs and is_separator(nxt):
            tablas += 1
            header_idx = i
            j = i + 2
            datos = 0
            while j < len(lines):
                d = cells(lines[j])
                if d is None or is_separator(d):
                    break
                datos += 1
                low = [re.sub(r"[`*_\[\]()]", "", c).strip().lower() for c in d]
                # placeholder real = la fila de DATOS repite el vocabulario de cabecera
                hits = {c for c in low if c in PLACEHOLDER}
                if hits and len([c for c in low if c]) >= 2 and len(hits) >= 2:
                    defectos.append(("cabecera-como-dato", j + 1, lines[j][:90]))
                if all(c == "" for c in low):
                    defectos.append(("fila-vacia", j + 1, ""))
                j += 1
            if datos == 0:
                defectos.append(("tabla-sin-datos", header_idx + 1, lines[header_idx][:90]))
            filas += datos
            i = j
        else:
            i += 1
    return tablas, filas, defectos

# ----------------- CONTROLES, ANTES DEL CORPUS -----------------
def controles():
    pos = [
        "| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| Nombre | Repo | Licencia |\n",
        "| a | b |\n| --- | --- |\n| ejemplo | placeholder |\n",
        "| a | b |\n| --- | --- |\n|  |  |\n",
        "| a | b |\n| --- | --- |\n",
        "| x | y |\n| --- | --- |\n| TBD | TODO |\n",
    ]
    for k, p in enumerate(pos, 1):
        t, f, d = scan_tables(p)
        assert d, f"CONTROL POSITIVO {k} NO disparo: {p!r}"
    neg = [
        # dato legitimo que CONTIENE una palabra del vocabulario
        "| Repo | Licencia |\n| --- | --- |\n| [mwgg/Airports](u) | **MIT** 1.072 B |\n",
        # una sola coincidencia no basta
        "| Campo | Valor |\n| --- | --- |\n| url | https://example.org/a |\n",
        # N/A es dato legitimo cuando el hallazgo ES la ausencia
        "| Region | Emisor |\n| --- | --- |\n| LATAM | N/A (cero emisores) |\n",
    ]
    for k, p in enumerate(neg, 1):
        t, f, d = scan_tables(p)
        assert not d, f"CONTROL NEGATIVO {k} dio FALSO POSITIVO: {d}"
    # la cabecera nunca es dato
    t, f, d = scan_tables("| A | B |\n| --- | --- |\n| 1 | 2 |\n")
    assert (t, f) == (1, 1), f"control de conteo: {(t, f)}"
    # los bloques cercados se excluyen
    assert "| Nombre |" not in strip_fences("```\n| Nombre | Repo |\n```\n")
    return 5, 3

P, N = controles()
print(f"CONTROLES: {P}/{P} positivos y {N}/{N} negativos asertados ANTES del escaneo del corpus")

# ----------------- CORPUS -----------------
base = sys.argv[1] if len(sys.argv) > 1 else "."
fm_ok = nl_ok = 0
T = F = 0
defectos_tot = []
for rel in FICHEROS:
    path = os.path.join(base, rel)
    raw = open(path, encoding="utf-8").read()
    if raw.endswith("\n"):
        nl_ok += 1
    head = raw.split("\n")[:6]
    ind = any(l.strip() == "industry: travel" for l in head)
    reg = [l.split(":", 1)[1].strip() for l in head if l.startswith("region:")]
    if ind and reg and reg[0] in REGIONES:
        fm_ok += 1
    else:
        print(f"  FRONTMATTER SOSPECHOSO: {rel} industry={ind} region={reg}")
    t, f, d = scan_tables(strip_fences(raw))
    T += t; F += f
    for kind, ln, snip in d:
        defectos_tot.append((rel, kind, ln, snip))

print(f"FRONTMATTER: {fm_ok}/{len(FICHEROS)}   NEWLINE FINAL: {nl_ok}/{len(FICHEROS)}")
print(f"TABLAS: {T}   FILAS DE DATOS: {F}")
print(f"PLACEHOLDERS REALES: {len(defectos_tot)}")
for d in defectos_tot:
    print(f"   {d[0]}:{d[2]} [{d[1]}] {d[3]}")

# ----------------- ANCLA Y CENSO REGIONAL -----------------
mk = open(os.path.join(base, "intel/market.md"), encoding="utf-8").read().split("\n")
exact = sum(1 for l in mk if l.rstrip() == ANCLA)
loose = sum(1 for l in mk if "opportunities by region" in l.lower())
print(f"\nANCLA EXACTA '{ANCLA}': {exact}   SUBCADENA LAXA: {loose}")
assert exact == 1, "el ancla debe aparecer EXACTAMENTE una vez"

ai = next(i for i, l in enumerate(mk) if l.rstrip() == ANCLA)
censo, fuera = {}, 0
for i, l in enumerate(mk):
    if l.startswith("#### Añadido 2026-12-14 (pasada 66)"):
        # caminar HACIA ARRIBA hasta el encabezado de region
        r = None
        for j in range(i, -1, -1):
            if mk[j].startswith("### ") and mk[j][4:].strip() in REGIONES:
                r = mk[j][4:].strip(); break
            if mk[j].startswith("## ") and j != ai:
                break
        if r is None or i < ai:
            fuera += 1
        else:
            censo[r] = censo.get(r, 0) + 1
print(f"CENSO REGIONAL pasada 66: {censo}  (bloques fuera del ancla: {fuera})")
assert set(censo) == {"North America", "EMEA", "APAC", "LATAM"}, f"censo incompleto: {censo}"
assert fuera == 0 and all(v == 1 for v in censo.values()), "bloque mal colocado o duplicado"
print("\nPUERTA: OK" if not defectos_tot else "\nPUERTA: DEFECTOS PENDIENTES")
