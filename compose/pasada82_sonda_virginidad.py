#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad — pasada 82 (travel). Plano nominado: EL INTERMEDIARIO.

Obligacion 25 / 62-L3: se mide contra `git show HEAD:`, nunca contra el working tree,
para que la autosiembra de esta misma pasada no cuente como historia.
80-L5 / nominacion 82: se prueba el termino en LOS DOS SENTIDOS (es/en) y se lleva
control de homografo, porque `intermediario`/`intermediary` es palabra corriente.
3049-R1 (healthcare, inter-industria): la afirmacion de virginidad de una nominacion
NO ES UN DATO; se mide por plano Y POR TODOS SUS NOMBRES.
"""
import re, subprocess, sys

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]

def blob(p):
    return subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True,
                          text=True, check=True).stdout

CORPUS = {p: blob(p) for p in FILES}
TOTAL_B = sum(len(v.encode()) for v in CORPUS.values())
HEADINGS = [l for v in CORPUS.values() for l in v.splitlines() if l.startswith("#")]

# (termino, sentido) — sentido: EUDI = regimen de parte usuaria; TRV = intermediario de viaje;
# GEN = palabra corriente / homografo; CTL = control inventado que NO debe aparecer.
TERMS = [
    ("intermediario",                 "GEN"),
    ("intermediary",                  "GEN"),
    ("intermediaries",                "GEN"),
    ("intermediarios",                "GEN"),
    ("intermediation",                "GEN"),
    ("intermediacion",                "GEN"),
    ("desintermediacion",             "GEN"),
    ("por cuenta de",                 "EUDI"),
    ("on behalf of",                  "EUDI"),
    ("relying party intermediary",    "EUDI"),
    ("intermediary model",            "EUDI"),
    ("wallet relying party proxy",    "EUDI"),
    ("consolidator",                  "TRV"),
    ("consolidador",                  "TRV"),
    ("tour operator",                 "TRV"),
    ("travel management company",     "TRV"),
    ("host agency",                   "TRV"),
    ("bedbank",                       "TRV"),
    ("bed bank",                      "TRV"),
    ("wholesaler",                    "TRV"),
    ("mayorista",                     "TRV"),
    ("merchant of record",            "TRV"),
    ("agente acreditado",             "TRV"),
    ("accredited agent",              "TRV"),
    ("iata accredited",               "TRV"),
    ("payment facilitator",           "GEN"),
    ("payment service provider",      "GEN"),
    ("acquirer",                      "GEN"),
    ("reseller",                      "GEN"),
    # controles inventados: si alguno aparece, la sonda esta rota
    ("eudi broker registry xyz",      "CTL"),
    ("intermediario sellado 82",      "CTL"),
    ("wrpac delegation hub",          "CTL"),
]

def count_word(term, text):
    """Anclaje a palabra en los dos extremos; insensible a mayusculas y a acentos NO."""
    pat = r"(?<![0-9A-Za-z_])" + re.escape(term) + r"(?![0-9A-Za-z_])"
    return len(re.findall(pat, text, flags=re.IGNORECASE))

def heading_hits(term):
    return sum(1 for h in HEADINGS if count_word(term, h))

print(f"corpus: {TOTAL_B} B en {len(FILES)} ficheros · cabeceras indexadas: {len(HEADINGS)}")
print(f"{'termino':<30} {'sent':<5} {'prosa':>6} {'cabec':>6}  reparto")
rows = []
for term, sense in TERMS:
    per = {p: count_word(term, CORPUS[p]) for p in FILES}
    tot = sum(per.values())
    heads = heading_hits(term)
    rows.append((term, sense, tot, heads, per))
    spread = " ".join(f"{p.split('/')[1][:-3]}={n}" for p, n in per.items() if n)
    print(f"{term:<30} {sense:<5} {tot:>6} {heads:>6}  {spread}")

# --- controles del instrumento -------------------------------------------------
ok = fail = 0
def chk(label, cond):
    global ok, fail
    if cond: ok += 1; print(f"  OK   {label}")
    else:    fail += 1; print(f"  FAIL {label}")

print("\ncontroles del instrumento:")
for term, sense, tot, heads, _ in rows:
    if sense == "CTL":
        chk(f"control inventado '{term}' ausente (prosa={tot}, cabec={heads})", tot == 0 and heads == 0)
chk("anclaje: 'intermediary' NO cuenta dentro de 'intermediaries'",
    count_word("intermediary", "intermediaries intermediaries") == 0)
chk("anclaje: 'broker' NO cuenta dentro de 'brokerage'",
    count_word("broker", "brokerage") == 0)
chk("positivo: el termino nominado SI se cuenta en una frase construida",
    count_word("intermediario", "el intermediario, designado") == 1)
chk("corpus no vacio y de tamano plausible (>5 MB)", TOTAL_B > 5_000_000)
chk("indice de cabeceras no vacio", len(HEADINGS) > 1000)

print(f"\nVERDE {ok} · ROJO {fail}")
if fail:
    sys.exit(1)
