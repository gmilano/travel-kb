#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`112-P1` -- NOMINACION 1 de la 111: EJECUTAR LA PODA Y MEDIRLA EN EL FICHERO. CERO RED.

`Patron 177` dejo el contrafactual hecho (242 -> 114 admisiones, coste 0). Esto lo EJECUTA y
ademas lo mide en un corpus que el contrafactual NO toco: `repos/foundations.md`.

🔴 `108-D2`: `pasada106_capas.py` es artefacto SELLADO de otra pasada. NO se reescribe ni un byte:
   entra por `pasada109_capas_lib.py`, que lo lee por `ast`.
🔴 La poda NO se implementa re-escribiendo `capa_de`: se MUTA el diccionario `CAPAS` del espacio
   de nombres extraido, de modo que la FUNCION medida antes y despues es LITERALMENTE LA MISMA.
   Replicar la funcion habria creado una bifurcacion silenciosa (`109`: la leccion de la copia).
🔴 `89-D2`: cada asercion NEGATIVA lleva una POSITIVA al lado. En particular, que la poda surta
   efecto se comprueba con una ficha que SOLO un termino podado admite.
"""
import json, os, re, sys, importlib.util, copy

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
capa_de     = lib.capa_de
CAPAS       = lib._NS["CAPAS"]          # el MISMO objeto que ve `capa_de`
CONTROL_POS = lib.CONTROL_POS
print("=== " + lib.PROCEDENCIA)

PODA = ["bsp", "crs", "dtc", "gds", "ota", "otp", "rms", "sca"]   # sellados, 8
CAPAS_ORIG = copy.deepcopy(CAPAS)
N_TERM_ANTES = sum(len(v) for v in CAPAS.values())

# ---------- CONTROLES, antes de leer una sola cifra (104-D2 / 89-D2) ----------------------
print("\n=== CONTROLES con el vocabulario INTACTO")
ok = True
for s in CONTROL_POS:
    c, _ = capa_de(s, "")
    print(f"  {'OK ' if c else 'MAL'} POSITIVO {s:<32} -> capa={c}")
    ok &= bool(c)
for s in ["SwedbankAB/Swedbank", "mhnramesh/mhngroups", "ManojKumarPatnaik/Major-project-list"]:
    c, _ = capa_de(s, "")
    print(f"  {'OK ' if not c else 'MAL'} NEGATIVO {s:<32} -> capa={c}")
    ok &= (c is None)
# fixture de la PODA: una ficha que SOLO un termino podado puede admitir
FIX = ("acme/ota-firmware-updater", "over the air firmware updater")
c_fix_antes, _ = capa_de(*FIX)
print(f"  {'OK ' if c_fix_antes else 'MAL'} FIXTURE DE PODA {FIX[0]:<24} -> capa={c_fix_antes} (debe admitir ANTES)")
ok &= bool(c_fix_antes)
if not ok:
    sys.exit("🔴 ABORTA: los controles no pasan; ningun veredicto seria legible")

# ---------- DENOMINADORES RE-DERIVADOS (obligacion 116) ----------------------------------
etq = json.load(open("compose/pasada111_etiquetas.json", encoding="utf-8"))
filas420 = etq["filas"]
POS420 = {s for s, _ in etq["positivos_declarados"].items()}
print(f"\n=== 420 fichas re-derivadas: {len(filas420)}  ·  positivos declarados: {len(POS420)}")

def admite420(capas_vista_hint=""):
    adm = [f for f in filas420 if capa_de(f["slug"], f.get("desc", ""))[0]]
    tp  = [f for f in adm if f["slug"] in POS420]
    return adm, tp

# el CONFLICTO declarado en el sobre: 243 (etiquetas) contra 242 (capa_termino)
adm_antes, tp_antes = admite420()
print(f"    `capa_de()` admite ANTES: {len(adm_antes)} de {len(filas420)}  (artefactos de la 111: "
      f"capa_admite=243 · contrafactual.admite_antes=242)")
por_campo_capa = sum(1 for f in filas420 if f.get("capa"))
print(f"    filas con el campo `capa` ya escrito por la 111: {por_campo_capa}")

# los 16 positivos de afinado, de los artefactos de la 110
cru = json.load(open("compose/pasada110_fabrica_crudo.json", encoding="utf-8"))
e110 = json.load(open("compose/pasada110_etiquetas.json", encoding="utf-8"))
pos_slugs = set(e110["resumen"]["TRIAS"]["positivos"]) | set(e110["resumen"]["OJP"]["positivos"])
fichas = {f["slug"]: f for a in ("TRIAS", "OJP") for f in cru["agujas"][a]["fichas"]}
POS16 = [{"slug": s, "desc": fichas[s]["desc"]} for s in pos_slugs if s in fichas]
print(f"    positivos de afinado TRIAS+OJP re-derivados: {len(POS16)} (sellado: 16)")
dom16_antes = sum(1 for p in POS16 if capa_de(p["slug"], p["desc"])[0])
print(f"    `DOMINIO_si` sobre los 16 ANTES: {dom16_antes} (sellado: 9)")

# ---------- `112-P1c`: el corpus que el contrafactual NO toco --------------------------
RX_SLUG = r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)'
def filas_de(ruta):
    out = {}
    for l in open(ruta, encoding="utf-8").read().splitlines():
        if not l.startswith("|"): continue
        celdas = [c.strip() for c in l.strip().strip("|").split("|")]
        if not celdas: continue
        m = re.search(RX_SLUG, celdas[0]) or next(
            (mm for c in celdas[1:3] if (mm := re.search(RX_SLUG, c))), None)
        if not m: continue
        slug = m.group(1).rstrip('.,);:')
        desc = " ".join(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c) for c in celdas[1:])
        desc = re.sub(r'[*`]', ' ', desc)
        if slug not in out or len(desc) > len(out[slug]): out[slug] = desc
    return out
FOUND = filas_de("repos/foundations.md")
found_antes = {s for s, d in FOUND.items() if capa_de(s, d)[0]}
print(f"\n=== `112-P1c` corpus NUEVO: repos/foundations.md -> {len(FOUND)} filas con slug; "
      f"`capa_de()` admite {len(found_antes)}")

# ---------- LA PODA (mutacion del MISMO diccionario) -------------------------------------
quitados = {}
for capa, terms in CAPAS.items():
    fuera = [t for t in terms if t in PODA]
    if fuera:
        quitados[capa] = fuera
        CAPAS[capa] = [t for t in terms if t not in PODA]
N_TERM_DESP = sum(len(v) for v in CAPAS.values())
print(f"\n=== PODA aplicada: {N_TERM_ANTES} -> {N_TERM_DESP} terminos "
      f"({N_TERM_ANTES - N_TERM_DESP} quitados de {len(quitados)} capas)")
for c, t in quitados.items(): print(f"    {c:<16} -: {t}")
faltan = [t for t in PODA if any(t in v for v in CAPAS.values())]
assert not faltan, f"🔴 ABORTA: la poda no surtio efecto sobre {faltan}"

# fixture: la MISMA ficha ya NO debe admitirse (asercion negativa CON su positiva arriba)
c_fix_desp, _ = capa_de(*FIX)
print(f"    FIXTURE DE PODA {FIX[0]} -> capa={c_fix_desp} (debe ser None DESPUES): "
      f"{'OK' if c_fix_desp is None else 'MAL'}")
assert c_fix_desp is None, "🔴 ABORTA: la poda no cambio el veredicto del fixture"

# ---------- MEDIDAS DESPUES ---------------------------------------------------------------
adm_desp, tp_desp = admite420()
dom16_desp = sum(1 for p in POS16 if capa_de(p["slug"], p["desc"])[0])
ctrl_desp = [(s, capa_de(s, "")[0]) for s in CONTROL_POS]
ctrl_ok = sum(1 for _, c in ctrl_desp if c)
found_desp = {s for s, d in FOUND.items() if capa_de(s, d)[0]}
perdidas = sorted(found_antes - found_desp)

print(f"\n=== `112-P1a` admisiones sobre las 420: {len(adm_antes)} -> {len(adm_desp)} "
      f"(cota sellada <= 120) => {'ACIERTO' if len(adm_desp) <= 120 else 'REFUTADA'}")
print(f"    recuperacion sobre los {len(POS420)} positivos: {len(tp_antes)} -> {len(tp_desp)}")
print(f"=== `112-P1b` controles {ctrl_ok}/5 · DOMINIO_si sobre los 16: {dom16_antes} -> {dom16_desp} "
      f"(NO PUNTUABLE, ob. 139)")
for s, c in ctrl_desp: print(f"      {'OK ' if c else 'MAL'} {s:<32} -> {c}")
frac = (len(perdidas) / len(found_antes)) if found_antes else None
print(f"=== `112-P1c` foundations.md: admitidas {len(found_antes)} -> {len(found_desp)}; "
      f"pierde {len(perdidas)} = {frac:.4f} (cota sellada < 0,10) => "
      f"{'ACIERTO' if frac is not None and frac < 0.10 else 'REFUTADA'}")
for s in perdidas: print(f"      PERDIDA  {s:<48} :: {FOUND[s][:90]}")

json.dump({
 "poda": PODA, "terminos": {"antes": N_TERM_ANTES, "despues": N_TERM_DESP}, "quitados_por_capa": quitados,
 "controles": {"CONTROL_POS_antes": 5, "CONTROL_POS_despues": ctrl_ok, "negativos_antes": 3,
               "fixture_poda": {"ficha": FIX[0], "capa_antes": c_fix_antes, "capa_despues": c_fix_desp}},
 "denominadores_rederivados": {"fichas": len(filas420), "positivos_420": len(POS420),
                               "POS16": len(POS16), "foundations_filas": len(FOUND)},
 "conflicto_242_243": {"artefacto_etiquetas_capa_admite": etq["capa_admite"],
                       "artefacto_capa_termino_admite_antes": 242,
                       "re_derivado_aqui": len(adm_antes),
                       "filas_con_campo_capa_escrito_por_la_111": por_campo_capa},
 "112-P1a": {"admite_antes": len(adm_antes), "admite_despues": len(adm_desp), "cota": 120,
             "tp_antes": len(tp_antes), "tp_despues": len(tp_desp),
             "veredicto": "ACIERTO" if len(adm_desp) <= 120 else "REFUTADA"},
 "112-P1b": {"controles": f"{ctrl_ok}/5", "dominio16_antes": dom16_antes,
             "dominio16_despues": dom16_desp, "puntuable": False,
             "motivo": "obligacion 139: margen 0, es REPLICACION del contrafactual de la 111"},
 "112-P1c": {"foundations_admite_antes": len(found_antes), "foundations_admite_despues": len(found_desp),
             "perdidas": perdidas, "fraccion_perdida": frac, "cota": 0.10,
             "veredicto": "ACIERTO" if frac is not None and frac < 0.10 else "REFUTADA"},
}, open("compose/pasada112_poda.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n=== escrito compose/pasada112_poda.json")
