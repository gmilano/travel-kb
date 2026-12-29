#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`101-P2`: EL VOCABULARIO DE AUSENCIA ES AMBIGUO ENTRE DOS DOMINIOS -- pasada 101.

Nominacion 2 de la 100: *"«sin licencia» puede ser una AUTORIZACION DE VIAJE DE UN
MENOR, no una concesion de codigo"*. La 100 lo encontro en 1 linea de una muestra
de 60 y no lo censo.

DENOMINADOR: las 704 lineas de PROSA con vocabulario de ausencia (`100-M4`),
re-derivadas con el instrumento de la 100, NO con el ~106 estimado (que es el punto
central de un IC [42,169] y no un conteo -- declarado en el sobre, §0.5).

🔴 EXTRACTOR POR PALABRA Y LISTA AUDITADA (lo que la nominacion pide literal):
   - los tramos entre comillas invertidas se QUITAN antes de buscar (USO/MENCION,
     `99-D9`), porque `sin-licencia.md` es una MENCION, no un uso;
   - el vocabulario de DOCUMENTO DE PERSONA se busca con FRONTERA DE PALABRA y
     se pliega con NFKD antes (`100-D7`: `metodo` termina en `t-o-d-o` y la `e`
     acentuada abre frontera donde no hay palabra);
   - **se imprimen TODAS las coincidencias**, porque un chequeo de vocabulario no
     distingue COMETER de DENUNCIAR y esa es la leccion que esta KB ya pago tres
     veces (`95-D8`, `96-D10`, `99-D9`, `100-D7`).
"""
import re, json, unicodedata, collections, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
LOC = carga("compose/pasada100_medida_local.py", "loc101")

def pliega(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s)
                   if not unicodedata.combining(c)).lower()

# 🔴🔴 `101-D1`, DEFECTO MIO, CAZADO POR IMPRIMIR TODAS LAS COINCIDENCIAS.
# Mi primera lista metia `esta` como la AUTORIZACION DE VIAJE de EE.UU. (ESTA,
# Electronic System for Travel Authorization) **en minusculas**, y `esta` es una
# de las palabras mas frecuentes del castellano. Dio **73 coincidencias, de las
# que 53 eran el demostrativo/verbo**, y el reparto salio en los 8 ficheros.
# 🔑 ES LA LEY DEL ACRONIMO QUE LA SONDA DE RUIDO MIDE CADA PASADA, MORDIENDO EL
#    EXTRACTOR EN VEZ DEL CANAL DE BUSQUEDA: cuanto mas corto el acronimo, mas
#    sucio el canal. Y es el simetrico exacto de `100-D7` (`metodo` acaba en
#    `t-o-d-o`): alli la frontera de palabra se abria de mas, aqui el termino
#    mismo ERA una palabra comun.
# ⇒ Los acronimos se buscan **CON CAJA**, en MAYUSCULAS, que es como se escriben;
#   las locuciones, en minusculas plegadas.
ACRONIMOS = ["ESTA", "ETIAS", "DNI", "TSA", "APIS", "PNR"]   # case-SENSITIVE
DOC_PERSONA = [
 "autorizacion de viaje","autorizacion del menor","autorizacion paterna",
 "patria potestad","tutela","consentimiento","menor solo","nino solo",
 "grupo escolar","visado","pasaporte",
 "licencia de conducir","permiso de conducir","carne de conducir",
 "tarjeta de embarque","permiso de embarque","denied boarding",
 "laissez-passer","salvoconducto","permiso de residencia","permiso de trabajo",
 "restos mortales","mortal remains","repatriacion",
]
# terminos que, si aparecen, delatan que la linea habla de SOFTWARE
DOM_SOFTWARE = ["licencia","concesion","spdx","repositorio","fichero de licencia",
                "mit","apache","gpl","eupl","copyleft","osi","badge","api"]

RE_BT = re.compile(r'`[^`]*`')

def terminos_en(texto, lista):
    t = pliega(RE_BT.sub(" ", texto))
    hits = []
    for term in lista:
        if " " in term:
            if term in t: hits.append(term)
        elif re.search(rf'(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])', t):
            hits.append(term)
    return hits

fuera, dentro = LOC.ausencias()
print(f"denominador `100-M4` re-derivado: {len(fuera)} lineas de prosa")
print(f"  (en filas de tabla, fuera del denominador: {len(dentro)})\n")

hits = []
for f, i, _m, linea in fuera:
    dp = terminos_en(linea, DOC_PERSONA)
    # acronimos CON CAJA (`101-D1`): sobre el texto crudo sin comillas invertidas
    crudo = RE_BT.sub(" ", linea)
    dp += [a for a in ACRONIMOS
           if re.search(rf'(?<![A-Za-z0-9]){a}(?![A-Za-z0-9])', crudo)]
    if not dp: continue
    sw = terminos_en(linea, DOM_SOFTWARE)
    hits.append({"fichero": f, "linea": i, "doc_persona": dp,
                 "software": sw, "texto": linea.strip()[:300]})

print("="*78)
print(f"  `101-P2a` LINEAS CON VOCABULARIO DE DOCUMENTO DE PERSONA: {len(hits)}")
print(f"     (bar sellado: >= 3 ·  veredicto: "
      f"{'ACIERTO' if len(hits) >= 3 else 'REFUTADA'})")
print("="*78)
porf = collections.Counter(h["fichero"] for h in hits)
print(f"\n  `101-P2b` reparto por fichero: {len(porf)} ficheros"
      f"  (bar sellado: <= 2 · veredicto: "
      f"{'ACIERTO' if len(porf) <= 2 else 'REFUTADA'})")
for f, n in porf.most_common(): print(f"     {f:<28} {n:>3}")
print(f"     {'SUMA':<28} {sum(porf.values()):>3}   (obligacion 118)")

# --- las PURAS: documento de persona y NINGUN termino de software ---------
puras = [h for h in hits if not h["software"]]
print(f"\n  🥇 de ellas, PURAS (ni un termino de software en la linea): {len(puras)}")
print("\n  TODAS LAS COINCIDENCIAS, PARA QUE LA AUDITORIA SEA POSIBLE:")
for h in hits:
    marca = "🥇 PURA " if not h["software"] else "⚠️ mixta"
    print(f"\n   {marca} {h['fichero']}:{h['linea']}  persona={h['doc_persona']}"
          f" software={h['software'][:4]}")
    print(f"      «{h['texto'][:220]}»")

json.dump({"denominador": len(fuera), "hits": hits, "puras": len(puras),
           "por_fichero": dict(porf)},
          open("compose/pasada101_dos_dominios.json","w"), indent=1, ensure_ascii=False)
print("\n  escrito compose/pasada101_dos_dominios.json")
