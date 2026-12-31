#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P1` — nominacion 1 de la 143 (`143-D8`). CERO RED.

Re-enumera la poblacion de AUSENCIA con una REGLA DE PERTENENCIA EXPLICITA, sellada en
`compose/predictions_pasada144.md` antes de correr:

  R1 — es celda          : la linea con lstrip() empieza por `|`
  R2 — el slug es SUJETO : la linea contiene EXACTAMENTE UN slug (143-D6). Dos o mas = AMBIGUA,
                           sale de la poblacion, NO se reparte.
  R3 — afirma ausencia   : casa el vocabulario AUS de clase143.py, que lleva frontera por la
                           derecha (143-D5): `SIN LICENCIA\\b(?!\\s+comercial)`.

El denominador de la 142 (300 celdas) se reproduce con SU PROPIA regex como control.
"""
import re, sys, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]

# ---- SLUG: copiado literal de censo142.py, incluido su filtro NO_REPO ----
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs", "topics", "search", "features", "apps", "settings", "about",
           "pricing", "collections", "sponsors", "login", "marketplace"}

# ---- AUSENCIA de la 142: el vocabulario que INFLO. Solo para reproducir el 300. ----
AUS_142 = re.compile(
    r"(sin\s+(archivo\s+de\s+)?licencia"
    r"|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
    r"|sin\s+concesi[oó]n"
    r"|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
    r"|no\s+(tiene|hay)\s+licencia"
    r"|SIN\s+ARCHIVO\s+DE\s+LICENCIA)", re.IGNORECASE)

# ---- AUSENCIA estricta: copiada LITERAL de clase143.py (R3) ----
AUS_143 = re.compile(r'sin concesi[oó]n(?!\s+del\s+autor\s+\(modo)|SIN LICENCIA\b(?!\s+comercial)|'
                     r'Sin licencia\b(?!\s+comercial)|NO USAR|no le[ií]do|404 en las|'
                     r'0 de \d+ graf|FICHERO SIN CONCESI[OÓ]N', re.I)

def slugs_de(linea):
    out = []
    for owner, repo in SLUG.findall(linea):
        if owner.lower() in NO_REPO:
            continue
        if repo.endswith(".git"):
            repo = repo[:-4]
        out.append(f"{owner}/{repo}")
    return list(dict.fromkeys(out))          # distintos, en orden de aparicion

def enumera():
    filas = []                               # toda fila-celda con >=1 slug
    for f in DELIV:
        for i, linea in enumerate(open(f, encoding="utf-8"), 1):
            if not linea.lstrip().startswith("|"):        # R1
                continue
            ss = slugs_de(linea)
            if not ss:
                continue
            filas.append({"f": f, "i": i, "slugs": ss, "linea": linea.rstrip()})
    return filas

def main():
    filas = enumera()
    print("=== CONTROL DE REPRODUCCION: el denominador de la 142 ===")
    print(f"   filas entregables con slug           : {len(filas)}   (censo142.json dice 3134)")
    f142 = [r for r in filas if AUS_142.search(r["linea"])]
    celdas142 = [(r, s) for r in f142 for s in r["slugs"]]
    print(f"   filas que afirman ausencia (regex 142): {len(f142)}   (censo142.json dice 292)")
    print(f"   CELDAS (fila x slug)                 : {len(celdas142)}   (censo142.json dice 300)")
    repro = (len(celdas142) == 300)
    print(f"   {'OK  reproduce el 300' if repro else '🔴 NO reproduce el 300: se publica el numero nuevo y se dice'}")
    print()

    # ---------- CONTROLES, misma ruta de codigo, ANTES del veredicto (Patron 304) ----------
    print("=== CONTROLES DE `144-P1` (misma ruta de codigo que la medicion) ===")
    ctl, ok = [], 0

    def pertenece(linea):
        return bool(linea.lstrip().startswith("|")) and len(slugs_de(linea)) == 1 and bool(AUS_143.search(linea))

    # POS 1: celda de ausencia de UN solo slug, citada por la tabla de clase B de la 143
    l1 = [r for r in filas if r["f"] == "verticals/solutions.md" and r["i"] == 3481]
    p1 = pertenece(l1[0]["linea"]) if l1 else False
    print(f"POS  verticals/solutions.md:3481 (AIS-catcher)      entra={p1}   (esperado True)")
    ok += int(p1); ctl.append(("POS AIS-catcher", p1, True))
    # POS 2: la fila de trip-optimizer publicada como «404 en las 15 grafias»
    l2 = [r for r in filas if "trip-optimizer" in r["linea"] and AUS_143.search(r["linea"]) and len(r["slugs"]) == 1]
    p2 = len(l2) > 0
    print(f"POS  michaelpersonal/trip-optimizer «404 en las»    entra={p2}   (esperado True; {len(l2)} filas)")
    ok += int(p2); ctl.append(("POS trip-optimizer", p2, True))
    # NEG 1: agents/top.md:8090 debe SALIR por R2 (dos slugs en la linea)
    l3 = [r for r in filas if r["f"] == "agents/top.md" and r["i"] == 8090]
    n1 = (len(l3) == 1) and (len(l3[0]["slugs"]) >= 2) and (not pertenece(l3[0]["linea"]))
    print(f"NEG  agents/top.md:8090 (143-D6)                    sale={n1}   (esperado True; slugs={l3[0]['slugs'] if l3 else '?'})")
    ok += int(n1); ctl.append(("NEG 8090 por R2", n1, True))
    # NEG 2: fila sintetica que debe SALIR por R3 (frontera por la derecha)
    syn = "| x | https://github.com/a/b | **AGPL-3.0** | No sin licencia comercial |"
    n2 = not pertenece(syn)
    print(f"NEG  fila sintetica «sin licencia comercial»        sale={n2}   (esperado True)")
    ok += int(n2); ctl.append(("NEG R3 frontera", n2, True))
    print(f"CONTROLES: {ok}/4")
    if ok != 4:
        print("🔴 CONTROLES NO PASAN — no se publica numero")
        sys.exit(1)
    print()

    # ---------- LA COTA: de las 300 celdas de la 142, cuantas sobreviven R1^R2^R3 ----------
    print("=== `144-P1` MEDIDO ===")
    print("   (sellado: 258 de 300 · ACIERTO [240,276] · REFUTADA [0,239] y [277,300])")
    sobrevive, fuera_R2, fuera_R3, fuera_ambas = [], [], [], []
    for r, s in celdas142:
        amb = len(r["slugs"]) != 1
        aus = bool(AUS_143.search(r["linea"]))
        if not amb and aus:
            sobrevive.append((r, s))
        elif amb and not aus:
            fuera_ambas.append((r, s))
        elif amb:
            fuera_R2.append((r, s))
        else:
            fuera_R3.append((r, s))
    print(f"   celdas que SOBREVIVEN R1^R2^R3      : {len(sobrevive)}   <-- LA COTA")
    print(f"   fuera solo por R2 (linea ambigua)   : {len(fuera_R2)}")
    print(f"   fuera solo por R3 (no afirma ausencia): {len(fuera_R3)}")
    print(f"   fuera por LAS DOS                   : {len(fuera_ambas)}")
    resid = len(fuera_R2) + len(fuera_R3) + len(fuera_ambas)
    print(f"   suma de causas {resid} + supervivientes {len(sobrevive)} = {resid + len(sobrevive)}  (debe ser {len(celdas142)})")
    assert resid + len(sobrevive) == len(celdas142), "una celda cayo fuera sin causa nombrada"
    print("   OK  ninguna celda cae fuera sin causa nombrada: NO hay clase residual")
    print()

    slugs_antes = {s for _, s in celdas142}
    slugs_despues = {s for _, s in sobrevive}
    print(f"=== SLUGS DISTINTOS: {len(slugs_antes)} -> {len(slugs_despues)}  (censo142.json dice 238) ===")
    print(f"   slugs que PIERDEN toda celda de ausencia: {len(slugs_antes - slugs_despues)}")
    print()

    for nombre, lst in [("R2 — LINEA AMBIGUA, el veredicto no es de este slug", fuera_R2),
                        ("R3 — NO AFIRMA AUSENCIA con frontera por la derecha", fuera_R3),
                        ("R2 y R3 A LA VEZ", fuera_ambas)]:
        print(f"--- EJEMPLOS, causa {nombre} ({len(lst)}) ---")
        for r, s in lst[:4]:
            print(f"   {r['f']}:{r['i']}  slug={s}")
            print(f"      {r['linea'].strip()[:190]}")
        print()

    json.dump({"reproduce_300": repro, "filas_con_slug": len(filas),
               "filas_ausencia_142": len(f142), "celdas_142": len(celdas142),
               "cota_144_P1": len(sobrevive), "fuera_R2": len(fuera_R2),
               "fuera_R3": len(fuera_R3), "fuera_ambas": len(fuera_ambas),
               "slugs_antes": len(slugs_antes), "slugs_despues": len(slugs_despues),
               "controles": f"{ok}/4",
               "slugs_supervivientes": sorted(slugs_despues),
               "ejemplos_R2": [f"{r['f']}:{r['i']}|{s}" for r, s in fuera_R2[:40]],
               "ejemplos_R3": [f"{r['f']}:{r['i']}|{s}" for r, s in fuera_R3[:40]]},
              open("compose/code/p144-pertenencia/pertenencia144.json", "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
