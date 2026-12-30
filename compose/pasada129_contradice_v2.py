#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 129 (travel) -- `129-P1` v2. Arregla TRES defectos de mi propio v1.

`129-D2` v1 contaba una fila porque el slug aparecia en la PROSA de una celda
        (`unseen1980/awesome-travel` imputada a `ddoeppner/awesome-one-record`).
        Fix: el slug debe aparecer dentro de un enlace `](https://github.com/slug)`.
`129-D2b` filas que enlazan DOS slugs (`transitous` + `transitous-licenses`):
        el veredicto por slug es indecidible. Fix: clase propia MULTI_SLUG.
`129-D3` v1 tomaba «la primera celda con token» como celda de licencia. En una
        TABLA DE AUDITORIA la primera es la celda ANTERIOR, citada a proposito.
        Fix: la columna se resuelve por la CABECERA de la tabla, no por forma.
        (Familia de `retail/89-D7`: detectar una columna por su forma.)
Cero red.
"""
import os, json, re

R  = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(R)
censo = json.load(open(os.path.join(R, "pasada129_censo.json"), encoding="utf-8"))
SLUGS = list(censo["slugs"])

FAM = [("CC0", r'CC0'), ("CC-BY", r'CC[-\s]?BY'), ("MIT", r'\bMIT\b'),
       ("Apache-2.0", r'Apache-?\s?2\.0'), ("BSD", r'\bBSD\b'), ("ISC", r'\bISC\b'),
       ("MPL-2.0", r'MPL-?2\.0'), ("GPL", r'\bA?GPL-?[23]'), ("LGPL", r'\bLGPL'),
       ("ODbL", r'ODbL'), ("Unlicense", r'Unlicense'), ("NOASSERTION", r'NOASSERTION'),
       ("SIN_CONCESION", r'sin concesi[oó]n|SIN CONCESI[OÓ]N|sin fichero|NING[UÚ]N FICHERO'),
       ("PROPIETARIO", r'propietari[ao]')]
def familias(t): return [n for n, p in FAM if re.search(p, t, re.I)]

# cabecera que nombra la concesion LEIDA (la que esta KB afirma)
CAB_LEIDA = re.compile(r'licencia|concesi[oó]n', re.I)
CAB_ANTERIOR = re.compile(r'anterior|registrad|recorded|celda\s+antes|antes\b|previa', re.I)

LIN = {f: open(os.path.join(KB, f), encoding="utf-8").read().splitlines()
       for f in ["agents/top.md","agents/trending.md","repos/foundations.md",
                 "repos/trending.md","verticals/solutions.md","intel/market.md",
                 "intel/trends.md","compose/patterns.md"]}

def cabecera_de(fich, nlin):
    """Sube hasta la fila de cabecera de la tabla a la que pertenece nlin."""
    lin = LIN[fich]; i = nlin - 1
    sep = None
    while i >= 0 and lin[i].lstrip().startswith("|"):
        if re.match(r'^\s*\|[\s:|-]+\|\s*$', lin[i]):
            sep = i
        i -= 1
    if sep is None or sep == 0: return None
    cab = lin[sep-1]
    if not cab.lstrip().startswith("|"): return None
    return [c.strip() for c in cab.strip().strip("|").split("|")]

def slugs_enlazados(fila):
    return [s for s in SLUGS
            if re.search(r'\]\(https://github\.com/%s[)/]' % re.escape(s), fila)]

out = {"filas": [], "resumen": {}}
cnt = {}
contra = []

for slug, ent in censo["slugs"].items():
    for r in ent["filas"]:
        fich, nlin = r["fichero"], r["linea"]
        fila = LIN[fich][nlin-1]
        enl = slugs_enlazados(fila)
        reg = {"slug": slug, "fichero": fich, "linea": nlin}

        if slug not in enl:
            reg.update(veredicto="NO_ES_SU_FILA",
                       motivo="el slug solo aparece en PROSA, no como repo enlazado (129-D2)")
        elif len(enl) > 1:
            reg.update(veredicto="FILA_MULTI_SLUG", enlazados=enl,
                       motivo="la fila cubre %d slugs; veredicto por slug indecidible (129-D2b)" % len(enl))
        else:
            cab = cabecera_de(fich, nlin)
            celdas = [c.strip() for c in fila.strip().strip("|").split("|")]
            idx = None
            if cab:
                cands = [j for j, h in enumerate(cab)
                         if CAB_LEIDA.search(h) and not CAB_ANTERIOR.search(h)]
                idx = cands[0] if cands else None
                reg["cabecera"] = cab
                reg["col_anterior_presente"] = any(CAB_ANTERIOR.search(h) for h in cab)
            if idx is None or idx >= len(celdas):
                reg.update(veredicto="SIN_COLUMNA_DE_LICENCIA",
                           motivo="la cabecera de la tabla no nombra columna de concesion")
            else:
                cel = celdas[idx]; fams = familias(cel)
                reg["celda"] = cel; reg["familias"] = fams
                if not fams:
                    reg.update(veredicto="NO_AFIRMA_LICENCIA", motivo="celda sin familia")
                elif "CC0" in fams:
                    reg.update(veredicto="CONCUERDA", motivo="afirma CC0 en la columna de concesion")
                else:
                    reg.update(veredicto="CONTRADICE",
                               motivo="la columna de concesion afirma %s y NO CC0" % ",".join(fams))
                    contra.append(reg)
        cnt[reg["veredicto"]] = cnt.get(reg["veredicto"], 0) + 1
        out["filas"].append(reg)

ps = {}
for c in contra: ps[c["slug"]] = ps.get(c["slug"], 0) + 1
out["resumen"] = {"total": len(out["filas"]), **cnt,
                  "contradicciones_por_slug": ps,
                  "n_slugs_con_contradiccion": len(ps),
                  "max_en_un_slug": max(ps.values()) if ps else 0}
json.dump(out, open(os.path.join(R, "pasada129_contradice_v2.json"), "w",
                    encoding="utf-8"), indent=1, ensure_ascii=False)

print("=== 129-P1 v2 (tres defectos de v1 arreglados) ===")
for k, v in sorted(out["resumen"].items(), key=lambda x: str(x[0])):
    print("  %-30s %s" % (k, v))
print()
print("--- CONTRADICCIONES REALES ---")
for c in contra:
    print("%-42s %-24s:%-6d" % (c["slug"], c["fichero"], c["linea"]))
    print("      cabecera: %s" % " | ".join(c.get("cabecera", [])[:6]))
    print("      celda:    %s" % c.get("celda", "")[:220])
print()
print("--- descartadas por 129-D2 / D2b ---")
for f in out["filas"]:
    if f["veredicto"] in ("NO_ES_SU_FILA", "FILA_MULTI_SLUG"):
        print("  %-20s %-42s %s:%d" % (f["veredicto"], f["slug"], f["fichero"], f["linea"]))
