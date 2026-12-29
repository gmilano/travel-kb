#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""116-P1 -- pasada 116 (travel). Nominacion 1 de la 115.

REGLA A PROBAR: "la sonda devuelve el ESTRATO ENTERO" <=> total_count <= per_page (30).
Se compara contra la CLASE MAYORITARIA ("ninguna capta" = 7,91 de 10) sobre EL MISMO
conjunto de 10 agujas nuevas. Cota sellada: >= 9 de 10. Un 8 es EMPATE => REFUTADA.

Patron 126: SLUG por SUBCADENA (identificador compuesto), DESCRIPCION por PALABRA (prosa).
Patron 124: lo que entra SOLO por owner o por descripcion se marca DEBIL y SE IMPRIME.
Patron 193 / 116-P1c: se publica el total_count de cada aguja junto a su veredicto.
Obligacion 141: se imprimen los RECUENTOS INTERMEDIOS de cada lectura.
"""
import subprocess, json, re, sys

AGUJAS = ["Transmodel","railML","NAPTAN","AODB","IATCI","OTDS","ACARS","OCPP","LOCODE","SKDUPD"]
PER_PAGE = 30

DOMINIO = ["travel","tourism","hotel","flight","airline","booking","itinerary","trip",
           "gtfs","transit","airport","hospitality","viaje","turismo","vuelo","reserva",
           "alojamiento","hoteler","aerolinea","pms","ota","gds","ndc","rail","train",
           "ferroviar","tren","bus","metro","timetable","horario","journey","fare",
           "tarifa","passenger","pasajero","mobility","movilidad","aviation","aeropuerto",
           "lodging","itinerar","cruise","crucero","tour","destination","destino",
           "boarding","checkin","check-in","baggage","equipaje","seat","asiento"]

def api(q, page=1):
    r = subprocess.run(["gh","api","-X","GET","search/repositories",
                        "-f",f"q={q}","-f","per_page=30","-f",f"page={page}"],
                       capture_output=True, text=True, timeout=90)
    if r.returncode != 0:
        return {"_error": r.stderr[:200]}
    try:
        return json.loads(r.stdout)
    except Exception as e:
        return {"_error": str(e)[:200]}

def capta(items):
    """Devuelve (fuertes, debiles). FUERTE: el termino de dominio esta en la mitad repo
    del slug (subcadena). DEBIL: solo en owner o en la descripcion (palabra)."""
    fuertes, debiles = [], []
    for it in items:
        full = it.get("full_name") or ""
        if "/" not in full:
            continue
        owner, repo = full.split("/", 1)
        desc = (it.get("description") or "")
        rl, ol, dl = repo.lower(), owner.lower(), desc.lower()
        fuerte = any(t in rl for t in DOMINIO)
        debil_owner = any(t in ol for t in DOMINIO)
        debil_desc = any(re.search(r'\b'+re.escape(t), dl) for t in DOMINIO)
        reg = {"slug": full, "stars": it.get("stargazers_count"),
               "lic_api": (it.get("license") or {}).get("spdx_id"),
               "desc": desc[:110]}
        if fuerte:
            fuertes.append(reg)
        elif debil_owner or debil_desc:
            reg["via"] = "owner" if debil_owner else "descripcion"
            debiles.append(reg)
    return fuertes, debiles

# ---- CONTROL NEGATIVO DEL OPERADOR (obligacion 140 / 116-P1a) -------------------
# El operador DEBE poder devolver el valor que FALSA la cota: una aguja con
# total_count > 30 que SI capta. Se construye con un termino del dominio cuyo
# estrato es notoriamente grande.
ctrl = api("gtfs")
ctrl_tc = ctrl.get("total_count")
ctrl_f, ctrl_d = capta(ctrl.get("items", []))
control_negativo = {
  "aguja_de_control": "gtfs",
  "total_count": ctrl_tc,
  "cabe_entero": (ctrl_tc is not None and ctrl_tc <= PER_PAGE),
  "capta": len(ctrl_f) > 0,
  "fuertes": len(ctrl_f),
  "el_operador_PUEDE_devolver_el_valor_que_falsa":
      (ctrl_tc is not None and ctrl_tc > PER_PAGE and len(ctrl_f) > 0),
}

res = {"control_negativo_operador_116_P1a": control_negativo, "por_aguja": {}}
captan = 0
for a in AGUJAS:
    d = api(a)
    if "_error" in d:
        res["por_aguja"][a] = {"error": d["_error"]}
        continue
    tc = d.get("total_count")
    items = d.get("items", [])
    f, w = capta(items)
    cabe = (tc is not None and tc <= PER_PAGE)
    hay = len(f) > 0
    if hay:
        captan += 1
    res["por_aguja"][a] = {
        "total_count": tc,
        "devueltos": len(items),
        "cabe_entero_tc_le_30": cabe,
        "CAPTA": hay,
        "fuertes": f,
        "n_fuertes": len(f),
        "debiles_IMPRESOS_no_contados": w[:6],
        "n_debiles": len(w),
        "regla_acierta": (cabe == hay),
    }

aciertos_regla = sum(1 for a,v in res["por_aguja"].items()
                     if "error" not in v and v["regla_acierta"])
mayoritaria = "ninguna capta"
aciertos_mayoritaria = sum(1 for a,v in res["por_aguja"].items()
                           if "error" not in v and v["CAPTA"] is False)
res["resumen"] = {
 "agujas": len(AGUJAS),
 "medibles": sum(1 for v in res["por_aguja"].values() if "error" not in v),
 "cuantas_CAPTAN": captan,
 "aciertos_de_la_REGLA_tc_le_30": aciertos_regla,
 "clase_MAYORITARIA": mayoritaria,
 "aciertos_de_la_MAYORITARIA": aciertos_mayoritaria,
 "cota_sellada": ">= 9 de 10; 8 es EMPATE => REFUTADA",
 "margen": aciertos_regla - aciertos_mayoritaria,
}
print(json.dumps(res, ensure_ascii=False, indent=1))
