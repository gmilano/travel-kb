#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""119-P5 -- el estrato `wallet`, con TOKENS DE OBJETO. Octava pasada nominado, primera medido.

Patron 192 (pasada 114): las agujas que son NOMBRE DE OBJETO del vertical recuperan por
encima del 50 %; las PALABRAS GENERICAS recuperan cero. `wallet` es generica y dio 0 de 17.
Los tokens de objeto van SELLADOS en el sobre y no se tocan tras ver el dato:
  openid4vp, mdoc, mdl, sd-jwt, eudi, "pid issuer", "iso 18013-5"
114-D?: un estrato VACIO no es un recall 0 (Patron 193). Aqui el estrato tiene 20 miembros.
"""
import json, subprocess, re, time

SELLADOS = ["openid4vp", "mdoc", "mdl", "sd-jwt", "eudi", "pid issuer", "iso 18013-5"]
MED = json.load(open("/home/user/travel-kb/compose/pasada119_medida_local.json", encoding="utf-8"))
ESTRATO = MED["NOMINACION_6_estrato_wallet_MEDIDO"]["slugs"]
ESTRATO_L = {s.lower() for s in ESTRATO}

def busca(q, paginas=2):
    vistos = []
    for p in range(1, paginas + 1):
        r = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                            "-f", "q=%s" % q, "-f", "per_page=100", "-f", "page=%d" % p,
                            "--jq", ".items[].full_name"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            return vistos, r.stderr.strip()[:200]
        nombres = [x.strip() for x in r.stdout.splitlines() if x.strip()]
        vistos += nombres
        if len(nombres) < 100:
            break
        time.sleep(2)
    return vistos, None

por_token, recuperados = {}, {}
for t in SELLADOS:
    nombres, err = busca(t)
    bajos = {n.lower() for n in nombres}
    hit = sorted(ESTRATO_L & bajos)
    por_token[t] = {"total_devuelto": len(nombres), "error": err,
                    "recupera_del_estrato": len(hit), "quienes": hit}
    for h in hit:
        recuperados.setdefault(h, []).append(t)
    time.sleep(3)

# control del canal, los dos sentidos, ANTES de leer el veredicto
ctrl_pos, e1 = busca("repo:eu-digital-identity-wallet/eudi-srv-pid-issuer", 1)
ctrl_neg, e2 = busca("zzqxinventadonoexiste-travel-kb", 1)

cuantos = len(recuperados)
out = {
 "COTA_119_P5": {
   "enunciado": ">= 10 de los 20 miembros del estrato, con tokens de OBJETO",
   "denominador": len(ESTRATO), "RECUPERADOS": cuantos,
   "VEREDICTO": "ACIERTO" if cuantos >= 10 else "REFUTADA",
   "porcentaje": round(100.0 * cuantos / len(ESTRATO), 1),
 },
 "COTA_119_P5a": {
   "enunciado": ">= 1 del estrato NO recuperable por ningun token de objeto",
   "NO_RECUPERADOS": sorted(ESTRATO_L - set(recuperados)),
   "cuantos": len(ESTRATO_L - set(recuperados)),
   "VEREDICTO": "ACIERTO" if len(ESTRATO_L - set(recuperados)) >= 1 else "REFUTADA",
 },
 "CONTROL_DEL_CANAL": {
   "positivo_espera_1": len(ctrl_pos), "error_pos": e1,
   "negativo_espera_0": len(ctrl_neg), "error_neg": e2,
 },
 "comparacion_con_la_palabra_generica": "la aguja `wallet` dio 0 de 17 en la pasada 114",
 "por_token": por_token,
 "recuperados_y_por_que_token": recuperados,
 "estrato": ESTRATO,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
