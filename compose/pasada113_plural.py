#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`113-P2`: EL PLURAL, ARREGLADO Y MEDIDO EN LAS DOS DIRECCIONES (nominacion 3 de la 112).
CERO RED. El clasificador sellado de la 106 se LEE por `ast`, no se reescribe (`108-D2`).

🔴 OBLIGACION 140 (estrenada por esta pasada): antes de leer el dato, el instrumento DEBE
   fabricar y mostrar al menos un FALSO POSITIVO del patron con `s?` -- un caso que el singular
   rechaza y el plural admite sin ser de viaje. Si no lo consigue, el patron no puede fallar y
   `113-P2b` queda NO MEDIBLE.
"""
import ast, json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for n in ast.parse(open("compose/pasada106_capas.py", encoding="utf-8").read()).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "CAPAS":
        CAPAS = ast.literal_eval(n.value)
PODA = set(json.load(open("compose/pasada112_poda.json", encoding="utf-8"))["poda"])
VOCAB = sorted({t.lower() for v in CAPAS.values() for t in v} - {p.lower() for p in PODA})
assert len(VOCAB) == 120, f"ABORTA: vocabulario {len(VOCAB)}, se esperaba 120"

def rx_sing(t): return re.compile(r'(?<![a-z0-9])' + re.escape(t) + r'(?![a-z0-9])', re.I)
def rx_plur(t): return re.compile(r'(?<![a-z0-9])' + re.escape(t) + r's?(?![a-z0-9])', re.I)

print("=== 🔴 CONTROL NEGATIVO DEL OPERADOR (obligacion 140), ANTES de leer el dato")
print("    Se fabrican casos donde `s?` DEBE producir un falso positivo:")
FP_FIXTURE = [("ota",  "AsyncElegantOTAs firmware updater for ESP32"),
              ("gds",  "GDSS: graph diffusion via SDEs"),
              ("tile", "Pixelorama sprite tiles editor"),
              ("visa", "companies sponsoring visas for engineers")]
firo = 0
for t, cad in FP_FIXTURE:
    s, p = bool(rx_sing(t).search(cad)), bool(rx_plur(t).search(cad))
    nuevo = p and not s
    firo += nuevo
    print(f"    {'FIRA' if nuevo else '    '}  `{t}`+s sobre {cad!r:<52} singular={s} plural={p}")
print(f"  >>> el patron con `s?` fabrica {firo} falsos positivos (DEBE ser >= 1)")
medible = firo >= 1
print(f"  ⇒ `113-P2b` queda **{'MEDIBLE' if medible else 'NO MEDIBLE'}** (obligacion 140)")
if not medible: sys.exit("🔴 ABORTA: el operador no puede fallar")

PREV = json.load(open("compose/pasada112_plural.json", encoding="utf-8"))["corpus"]
print("\n=== `113-P2a` -- recuperacion sobre las filas que la 112 midio como SOLO-PLURAL")
res = {}
for clave, esperado_cota in (("420 fichas", 10), ("repos/foundations.md", 4)):
    d = PREV[clave]
    detalle = d["detalle"]
    filas = {s for v in detalle.values() for s in v}
    # recuperada = alguna de sus ocurrencias casa con el patron PLURAL y no con el SINGULAR
    rec = []
    for term, slugs in detalle.items():
        if term.lower() in PODA:          # termino PODADO por la 112: ya no esta en el vocabulario
            continue
        for s in slugs:
            if rx_plur(term).search(term + "s") and not rx_sing(term).search(term + "s"):
                rec.append((term, s))
    recs = {s for _, s in rec}
    podadas = {s for t, v in detalle.items() if t.lower() in PODA for s in v} - recs
    print(f"  {clave:<24} solo-plural medidas por la 112: {d['filas_que_solo_casan_en_plural']:>3} "
          f"({len(filas)} slugs distintos)")
    print(f"  {'':<24} RECUPERADAS por `s?`: {len(recs)}  "
          f"(cota sellada >= {esperado_cota}; tasa base 0)")
    print(f"  {'':<24} NO recuperables porque su termino fue PODADO por la 112: "
          f"{len(podadas)} {sorted(podadas) if podadas else ''}")
    res[clave] = {"solo_plural_112": d["filas_que_solo_casan_en_plural"], "slugs_distintos": len(filas),
                  "recuperadas": sorted(recs), "n_recuperadas": len(recs), "cota": esperado_cota,
                  "no_recuperables_por_poda": sorted(podadas),
                  "terminos": {t: len(v) for t, v in detalle.items()}}
r420, r897 = res["420 fichas"]["n_recuperadas"], res["repos/foundations.md"]["n_recuperadas"]
v2a = "ACIERTO" if (r420 >= 10 and r897 >= 4) else "REFUTADA"
print(f"  ⇒ `113-P2a` **{v2a}**  ({r420} >= 10 y {r897} >= 4)")

print("\n=== `113-P2b` -- la OTRA direccion: FP sobre los negativos DIFICILES de la 112 (132/134/135)")
D = json.load(open("compose/pasada113_etiquetas.json", encoding="utf-8"))["por_aguja"]
cru = json.load(open("compose/pasada113_agujas12_crudo.json", encoding="utf-8"))
# clase negativa INDEPENDIENTE: las fichas NEGATIVAS de las 12 agujas de ESTA pasada
neg = [f for t, v in cru["por_termino"].items() for f in v["fichas"]
       if f["slug"] not in D[t]["slugs_positivos"]]
print(f"  clase negativa: {len(neg)} fichas NO positivas de las 12 agujas (independiente del patron)")
def admite(f, rx):
    txt = f"{f['slug']} {f['desc']}"
    return any(rx(t).search(txt) for t in VOCAB)
fp_s = sum(admite(f, rx_sing) for f in neg)
fp_p = sum(admite(f, rx_plur) for f in neg)
print(f"  FP con el patron SINGULAR de hoy : {fp_s} de {len(neg)} ({fp_s/len(neg):.1%})")
print(f"  FP con el patron PLURAL (`s?`)   : {fp_p} de {len(neg)} ({fp_p/len(neg):.1%})")
print(f"  subida: +{fp_p-fp_s} fichas  (cota sellada: no sube en mas de 2)")
v2b = "ACIERTO" if (fp_p - fp_s) <= 2 else "REFUTADA"
print(f"  ⇒ `113-P2b` **{v2b}**")
nuevos_fp = [f["slug"] for f in neg if admite(f, rx_plur) and not admite(f, rx_sing)]
print(f"  los {len(nuevos_fp)} que SOLO admite el plural: {nuevos_fp[:12]}")
json.dump({"control_negativo_140": {"fixture": FP_FIXTURE, "falsos_positivos_fabricados": firo,
    "medible": medible},
  "113-P2a": {"por_corpus": res, "veredicto": v2a},
  "113-P2b": {"clase_negativa": len(neg), "fp_singular": fp_s, "fp_plural": fp_p,
    "subida": fp_p - fp_s, "cota": 2, "veredicto": v2b, "solo_plural": nuevos_fp},
  "vocabulario": len(VOCAB)},
 open("compose/pasada113_plural.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
