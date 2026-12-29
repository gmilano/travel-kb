#!/usr/bin/env python3 -I
"""pasada 114 (travel) -- recuento LOCAL al sellar. Cero red.
Obligacion 116: el denominador se RE-DERIVA con su FILTRO, no con su NOMBRE.
Obligacion 141 (estrenada esta pasada): se imprimen los RECUENTOS INTERMEDIOS,
no solo el resultado final."""
import re, json, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md",
            "intel/market.md", "intel/trends.md", "compose/patterns.md"]

RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
RE_PATRON = re.compile(r'^## Patr[oó]n (\d+)', re.M)
# 114-D1: la version LAXA de esta regex ([^0-9#]{0,30}) devuelve 239 porque captura
# 'la serie de ruido salio `#238` y es de una numeracion ABANDONADA' -- el propio 94-D3.
# El operador correcto admite SOLO MARCADO entre el lema y el '#', nunca palabras.
RE_RUIDO = re.compile(r'[Ss]erie de ruido[\s`*:,\u2014-]{0,4}#(\d+)')
RE_RUIDO_LAXA = re.compile(r'[Ss]erie de ruido[^0-9#]{0,30}#?(\d+)')
ABANDONADAS = {238}  # 94-D3: numeracion de la pasada 77, abandonada

slugs, filas_con_slug, por_fichero = set(), 0, {}
for f in FICHEROS:
    p = os.path.join(RAIZ, f)
    texto = open(p, encoding="utf-8").read()
    locales = set()
    nf = 0
    for linea in texto.splitlines():
        hits = RE_SLUG.findall(linea)
        if hits and linea.lstrip().startswith("|"):
            nf += 1
        for o, r in hits:
            locales.add(f"{o}/{r.rstrip('.')}")
    slugs |= locales
    filas_con_slug += nf
    por_fichero[f] = {"slugs_distintos": len(locales), "filas_tabla_con_slug": nf,
                      "lineas": len(texto.splitlines())}

patrones = sorted(int(x) for x in RE_PATRON.findall(
    open(os.path.join(RAIZ, "compose/patterns.md"), encoding="utf-8").read()))
ruidos, ruidos_laxos = [], []
for f in FICHEROS:
    texto = open(os.path.join(RAIZ, f), encoding="utf-8").read()
    ruidos += [int(x) for x in RE_RUIDO.findall(texto)]
    ruidos_laxos += [int(x) for x in RE_RUIDO_LAXA.findall(texto)]
assert not (set(ruidos) & ABANDONADAS), "el operador estricto recupero una numeracion abandonada"


# serie de ruido: obligacion 124 + 112-D6 -> ANTES de escribir contenido
artefacto_anterior = json.load(open(os.path.join(RAIZ, "compose/pasada113_ruido_resultado.json")))["serie"]
max_local = max(ruidos)
serie = max(artefacto_anterior, max_local) + 1

out = {
 "slugs_distintos_8_ficheros": len(slugs),
 "filas_tabla_que_citan_slug": filas_con_slug,
 "por_fichero": por_fichero,
 "patron_max_publicado": patrones[-1],
 "patrones_numerados": len(patrones),
 "patron_que_abre_la_114": patrones[-1] + 1,
 "serie_ruido_artefacto_113": artefacto_anterior,
 "serie_ruido_max_local_ANTES_de_escribir": max_local,
 "serie_ruido_que_publica_la_114": serie,
 "campo_rotation_json": 23,
 "ids_por_encima_del_campo": max_local - 23,
 "regla_ruido": "obligacion 124 + 112-D6: max(serie del ARTEFACTO 113, maximo LOCAL leido ANTES de escribir) + 1",
 "114-D1": {
   "defecto": "mi primer operador uso [^0-9#]{0,30} entre el lema y el numero, admitiendo PALABRAS",
   "max_operador_LAXO": max(ruidos_laxos),
   "max_operador_ESTRICTO": max(ruidos),
   "lecturas_laxas": len(ruidos_laxos),
   "lecturas_estrictas": len(ruidos),
   "que_capturo_de_mas": "'la serie de ruido salio `#238` y es de una numeracion ABANDONADA' (94-D3, pasada 77) y 'Serie de ruido`, linea viva **#10'",
   "consecuencia_evitada": "habria publicado #239, saltando 185 ids y resucitando la numeracion que 94-D3 declaro muerta",
   "lo_atrapo": "una ASERCION sobre el valor esperado, no una revision a ojo"
 },
}
# obligacion 141, estrenada: aserciones sobre los recuentos INTERMEDIOS
assert len(FICHEROS) == 8, "el corpus son 8 ficheros de contenido"
assert len(ruidos) >= 10, f"lecturas de serie de ruido halladas: {len(ruidos)}"
assert artefacto_anterior == 53, f"el artefacto de la 113 dice {artefacto_anterior}"
assert serie == 54, f"serie calculada {serie}"
out["aserciones_141"] = {"ficheros": 8, "lecturas_ruido": len(ruidos),
                         "lecturas_ruido_operador_laxo": len(ruidos_laxos),
                         "desacuerdo_de_cardinal": len(ruidos_laxos) - len(ruidos),
                         "artefacto_113": artefacto_anterior, "serie": serie, "estado": "TODAS PASAN"}
json.dump(out, open(os.path.join(RAIZ, "compose/pasada114_medida_local.json"), "w"),
          indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
