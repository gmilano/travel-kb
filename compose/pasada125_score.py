#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 125 (travel) -- puntua 125-P1, 125-P2, 125-P3 sobre pasada125_cardinalidad.tsv."""
import json, os, collections
R = os.path.dirname(os.path.abspath(__file__))
filas = []
with open(os.path.join(R, "pasada125_cardinalidad.tsv"), encoding="utf-8") as f:
    cab = f.readline().rstrip("\n").split("\t")
    for l in f:
        filas.append(dict(zip(cab, l.rstrip("\n").split("\t"))))

por_slug = collections.OrderedDict()
for r in filas:
    por_slug.setdefault(r["slug"], []).append(r)

estados_raros = {s: v[0]["concede"] for s, v in por_slug.items()
                 if v[0]["concede"] in ("NO_RESUELVE", "CLON_FALLA", "SIN_CONCESION_EN_RAIZ")}
vivos = {s: v for s, v in por_slug.items() if s not in estados_raros}

# --- 125-P1: >= 2 blobs con forma de concesion en la raiz ---
n_cand = {s: int(v[0]["n_candidatas"]) for s, v in vivos.items()}
multi = {s: n for s, n in n_cand.items() if n >= 2}

# --- 125-P2: familias que DIFIEREN contando SOLO concesiones ---
difieren_grant, difieren_bruto = {}, {}
for s, v in vivos.items():
    fams_grant = sorted({r["familia"] for r in v
                         if r["concede"] == "CONCESION" and r["familia"] not in ("-", "DESCONOCIDA")})
    fams_bruto = sorted({r["familia"] for r in v if r["familia"] != "-"})
    if len(fams_grant) >= 2: difieren_grant[s] = fams_grant
    if len(fams_bruto) >= 2: difieren_bruto[s] = fams_bruto

# --- 125-P3: openrouteservice resuelve a LGPL ---
ors = vivos.get("GIScience/openrouteservice", [])
ors_fams = sorted({r["familia"] for r in ors if r["concede"] == "CONCESION"})
p3 = {"filas": [{"ruta": r["ruta"], "concede": r["concede"], "familia": r["familia"]} for r in ors],
      "familias_de_concesion": ors_fams,
      "LGPL_presente": "LGPL" in ors_fams,
      "publicada": "LGPL-3.0"}

# --- no-concesiones halladas, con motivo ---
noc = collections.Counter(r["concede"].split(":", 1)[1] for r in filas
                          if r["concede"].startswith("NO_CONCESION"))
# --- rutas fuera de las 36 grafias, con comparacion INSENSIBLE a caja ---
fuera = [{"slug": r["slug"], "ruta": r["ruta"]} for r in filas if r.get("fuera_de_grafias") == "SI"]

out = {
 "n_slugs_en_estrato": len(por_slug),
 "estados_que_no_pueden_tener_mas_de_uno": estados_raros,
 "denominador_vivo": len(vivos),
 "125-P1": {"bar": ">= 8 de 28 con n_candidatas >= 2",
            "medido": len(multi), "detalle": multi,
            "veredicto": "ACIERTO" if len(multi) >= 8 else "REFUTADA"},
 "125-P2": {"bar": ">= 2 slugs con familias DISTINTAS contando solo CONCESIONES",
            "medido_concesiones": len(difieren_grant), "detalle_concesiones": difieren_grant,
            "control_cuenta_BRUTA_con_no_concesiones": len(difieren_bruto),
            "veredicto": "ACIERTO" if len(difieren_grant) >= 2 else "REFUTADA"},
 "125-P3": dict(p3, veredicto="ACIERTO" if "LGPL" in ors_fams else "REFUTADA"),
 "no_concesiones_por_motivo": dict(noc),
 "rutas_fuera_de_las_36_grafias": fuera,
 "reparto_n_candidatas": dict(collections.Counter(n_cand.values())),
}
print(json.dumps(out, ensure_ascii=False, indent=1))
