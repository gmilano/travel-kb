#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sonda de virginidad — pasada 83 (travel).

Plano nominado por la pasada 82: EL CERO DE APAC — una obligacion de intermediario
VIGENTE desde 2026-04-01 (agente reconocido por AVS para el despacho animal en la
CAPQ de Changi, Singapur) con CERO codigo abierto medido.

Obligacion 25 / 62-L3: se mide contra `git show HEAD:`, nunca contra el working tree.
Obligacion 1 / 82-L1: se mide EN LOS DOS IDIOMAS **y en el INDICE DE CABECERAS**.
Obligacion 4 de la nominacion / 82-L4: `agent` es el peor sustantivo de rol posible
  en un corpus de codigo; se lleva CONTROL DE HOMOGRAFO *antes* de contar.
Obligacion 6 / 82-L5: el gate de cabeceras ya se vio salir ROJO una vez (pasada 82),
  asi que a partir de aqui se le concede poder discriminante.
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

# sentido: AVS = el caso singapurense nominado; PET = el plano animal/viaje;
# APAC = la region; GEN = palabra corriente / homografo; CTL = control inventado.
TERMS = [
    # --- el caso nominado, en los dos idiomas -------------------------------
    ("avs",                            "AVS"),
    ("animal and veterinary service",  "AVS"),
    ("changi",                         "AVS"),
    ("capq",                           "AVS"),
    ("agente reconocido",              "AVS"),
    ("recognised agent",               "AVS"),
    ("recognized agent",               "AVS"),
    # --- el plano animal ----------------------------------------------------
    ("pet relocation",                 "PET"),
    ("pet travel",                     "PET"),
    ("pet passport",                   "PET"),
    ("mascota",                        "PET"),
    ("mascotas",                       "PET"),
    ("animal health certificate",      "PET"),
    ("certificado zoosanitario",       "PET"),
    ("quarantine",                     "PET"),
    ("cuarentena",                     "PET"),
    ("microchip",                       "PET"),
    ("rabies",                         "PET"),
    ("rabia",                          "PET"),
    ("veterinary",                     "PET"),
    ("veterinario",                    "PET"),
    ("livestock",                      "PET"),
    ("import permit",                  "PET"),
    ("permiso de importacion",         "PET"),
    # --- la region ----------------------------------------------------------
    ("singapur",                       "APAC"),
    ("singapore",                      "APAC"),
    # --- homografos que la nominacion AVISA que contaminan ------------------
    ("agent",                          "GEN"),
    ("agente",                         "GEN"),
    ("agents",                         "GEN"),
    ("broker",                         "GEN"),
    ("clearance",                      "GEN"),
    ("despacho",                       "GEN"),
    # --- controles inventados: si alguno aparece, la sonda esta rota --------
    ("changi capq pet hub xyz",        "CTL"),
    ("mascota sellada 83",             "CTL"),
    ("avsrecognisedzzz",               "CTL"),
]

def count_word(term, text):
    """Anclaje a palabra en los dos extremos; insensible a mayusculas."""
    pat = r"(?<![0-9A-Za-z_])" + re.escape(term) + r"(?![0-9A-Za-z_])"
    return len(re.findall(pat, text, flags=re.IGNORECASE))

def heading_hits(term):
    return sum(1 for h in HEADINGS if count_word(term, h))

print(f"corpus: {TOTAL_B} B en {len(FILES)} ficheros · cabeceras indexadas: {len(HEADINGS)}")
print(f"{'termino':<32} {'sent':<5} {'prosa':>6} {'cabec':>6}  reparto")
rows = []
for term, sense in TERMS:
    per = {p: count_word(term, CORPUS[p]) for p in FILES}
    tot = sum(per.values())
    heads = heading_hits(term)
    rows.append((term, sense, tot, heads, per))
    spread = " ".join(f"{p.split('/')[1][:-3]}={n}" for p, n in per.items() if n)
    print(f"{term:<32} {sense:<5} {tot:>6} {heads:>6}  {spread}")

ok = fail = 0
def chk(label, cond):
    global ok, fail
    if cond: ok += 1; print(f"  OK   {label}")
    else:    fail += 1; print(f"  FAIL {label}")

print("\ncontroles del instrumento:")
for term, sense, tot, heads, _ in rows:
    if sense == "CTL":
        chk(f"control inventado '{term}' ausente (prosa={tot}, cabec={heads})",
            tot == 0 and heads == 0)
# anclaje a palabra en los dos extremos
chk("anclaje: 'agent' NO cuenta dentro de 'agents'",
    count_word("agent", "agents agents") == 0)
chk("anclaje: 'avs' NO cuenta dentro de 'avsrecognised'",
    count_word("avs", "avsrecognised") == 0)
chk("anclaje: 'rabia' NO cuenta dentro de 'rabiado'",
    count_word("rabia", "rabiado") == 0)
# positivos construidos
chk("positivo: 'agente reconocido' SI se cuenta en frase construida",
    count_word("agente reconocido", "un agente reconocido por AVS") == 1)
chk("positivo: 'capq' SI se cuenta aislado",
    count_word("capq", "la CAPQ de Changi") == 1)
# control de homografo exigido por 82-L4, ANTES de contar
ag  = dict(rows_d := {t: (tot, h) for t, s, tot, h, _ in rows})["agent"][0]
agp = rows_d["pet relocation"][0]
chk(f"homografo declarado: 'agent' ({ag}) supera en >1 orden a 'pet relocation' ({agp})",
    ag > 10 * max(agp, 1))
chk("corpus no vacio y de tamano plausible (>5 MB)", TOTAL_B > 5_000_000)
chk("indice de cabeceras no vacio", len(HEADINGS) > 1000)

print(f"\nVERDE {ok} · ROJO {fail}")
sys.exit(1 if fail else 0)
