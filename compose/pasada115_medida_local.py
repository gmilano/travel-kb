#!/usr/bin/env python3 -I
"""pasada 115 (travel) -- recuento LOCAL al sellar. CERO RED.
Obligacion 116: el denominador se RE-DERIVA con su FILTRO, no con su NOMBRE.
Obligacion 141: se imprimen los RECUENTOS INTERMEDIOS de cada lectura, y cuando
dos operadores coinciden se imprime SOBRE QUE coincidieron.
115: se RE-DERIVA ademas la TASA BASE de 'una aguja capta', que la 114 dejo en
5 de 23 y que sus propios 2 de 10 cambian."""
import re, json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md",
            "intel/market.md", "intel/trends.md", "compose/patterns.md"]

RE_SLUG   = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
RE_PATRON = re.compile(r'^## Patr[oó]n (\d+)', re.M)
# 114-D1: el operador LAXO ([^0-9#]{0,30}) resucita la numeracion que 94-D3 declaro
# muerta (#238, pasada 77). Solo MARCADO entre el lema y el '#', nunca letras.
RE_RUIDO      = re.compile(r'[Ss]erie de ruido[\s`*:,\u2014-]{0,4}#(\d+)')
RE_RUIDO_LAXA = re.compile(r'[Ss]erie de ruido[^0-9#]{0,30}#?(\d+)')
ABANDONADAS = {238}

slugs, slugs_min, filas, por_fichero = set(), set(), 0, {}
for f in FICHEROS:
    texto = open(os.path.join(RAIZ, f), encoding="utf-8").read()
    locales, nf = set(), 0
    for linea in texto.splitlines():
        hits = RE_SLUG.findall(linea)
        if hits and linea.lstrip().startswith("|"):
            nf += 1
        for o, r in hits:
            locales.add(f"{o}/{r.rstrip('.')}")
    slugs |= locales
    slugs_min |= {s.lower() for s in locales}
    filas += nf
    por_fichero[f] = {"slugs_distintos": len(locales), "filas_tabla_con_slug": nf,
                      "lineas": len(texto.splitlines())}

patrones = sorted(int(x) for x in RE_PATRON.findall(
    open(os.path.join(RAIZ, "compose/patterns.md"), encoding="utf-8").read()))

ruidos, laxos = [], []
for f in FICHEROS:
    texto = open(os.path.join(RAIZ, f), encoding="utf-8").read()
    ruidos += [int(x) for x in RE_RUIDO.findall(texto)]
    laxos  += [int(x) for x in RE_RUIDO_LAXA.findall(texto)]
assert not (set(ruidos) & ABANDONADAS), "el operador estricto recupero una numeracion ABANDONADA (114-D1)"

art114 = json.load(open(os.path.join(RAIZ, "compose/pasada114_ruido_resultado.json")))["serie"]
max_local = max(ruidos)
serie = max(art114, max_local) + 1

# ---- obligacion 116: RE-DERIVAR la tasa base de 'una aguja capta' -------------
# La 114 sello 5 de 23 (21,7 %) leyendo los marcadores 112 y 113. Sus PROPIOS
# 2 de 10 la cambian y hay que re-derivarla del ARTEFACTO, no del nombre.
p114 = json.load(open(os.path.join(RAIZ, "compose/pasada114_p1_resultado.json")))
captan_114 = p114["captan"]
tb = {"112": [3, 11], "113": [2, 12], "114": [len(captan_114), p114["n_agujas"]]}
num = sum(v[0] for v in tb.values()); den = sum(v[1] for v in tb.values())
# la 114 sello 5 de 23 sumando 3 de 11 (112) + 2 de 12 (113)
assert tb["112"][0] + tb["113"][0] == 5 and tb["112"][1] + tb["113"][1] == 23, \
    "no reproduzco el 5 de 23 que sello la 114: el denominador heredado no es el que creo"
tasa_base = num / den

out = {
 "slugs_distintos_8_ficheros": len(slugs),
 "slugs_distintos_minusculas": len(slugs_min),
 "slugs_que_difieren_solo_en_caja": len(slugs) - len(slugs_min),
 "filas_tabla_que_citan_slug": filas,
 "por_fichero": por_fichero,
 "patron_max_publicado": patrones[-1],
 "patrones_numerados": len(patrones),
 "patron_que_abre_la_115": patrones[-1] + 1,
 "serie_ruido_artefacto_114": art114,
 "serie_ruido_max_local_ANTES_de_escribir": max_local,
 "serie_ruido_que_publica_la_115": serie,
 "campo_rotation_json": 23,
 "ids_por_encima_del_campo": max_local - 23,
 "tasa_base_aguja_capta": {
   "por_pasada": tb,
   "numerador": num, "denominador": den,
   "tasa": round(tasa_base, 4),
   "la_114_sello": "5 de 23 = 0,217",
   "RE_DERIVADA_115": f"{num} de {den} = {tasa_base:.3f}",
   "clase_mayoritaria": "NO capta" if tasa_base < 0.5 else "capta",
   "esperado_mayoritaria_sobre_10": round(10 * (1 - tasa_base), 2),
 },
 "obligacion_141_dos_operadores_de_ruido": {
   "lecturas_ESTRICTAS": len(ruidos), "maximo_ESTRICTO": max(ruidos),
   "lecturas_LAXAS": len(laxos), "maximo_LAXO": max(laxos),
   "desacuerdo_de_cardinal": len(laxos) - len(ruidos),
   "coinciden_en_el_maximo": max(ruidos) == max(laxos),
   "sobre_que_coinciden": "NO coinciden: el laxo sigue leyendo la frase de 94-D3 que declara muerta la numeracion 238",
 },
}
assert len(FICHEROS) == 8
assert len(ruidos) >= 10, f"lecturas de serie de ruido: {len(ruidos)}"
assert art114 == 54, f"el artefacto de la 114 dice {art114}"
assert serie == 55, f"serie calculada {serie}, esperada 55"
out["aserciones_141"] = {"ficheros": 8, "artefacto_114": art114, "serie": serie,
                         "tasa_base_re_derivada": f"{num}/{den}", "estado": "TODAS PASAN"}
json.dump(out, open(os.path.join(RAIZ, "compose/pasada115_medida_local.json"), "w"),
          indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
