#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Medida local -- pasada 117 (travel). Obligaciones 116 (re-derivar), 133 (denominadores
al sellar), 140 (control del operador) y 143 (ANCLAR EN LA ETIQUETA, no en la marca).

CERO RED. Solo lee los ocho ficheros de contenido del clon y artefactos de pasadas previas.
Se ejecuta ANTES del sello.

116-D1 => obligacion 143: el operador de serie de ruido se ancla en la ETIQUETA SEMANTICA
          `Serie de ruido #NN`, NUNCA en la marca tipografica `#NN`. Se mide TAMBIEN el
          operador anclado en la marca para DECLARAR el cardinal de lo que admite de mas.
116-D4:   `Patr[oó]n` NO coincide con `Patrón` (multibyte en clase POSIX) => `Patr.{0,4}n`.
115-D3:   contar por RUTA infla 51x => todo recuento de slugs se deduplica POR NOMBRE.
116-D9:   las cabeceras se LOCALIZAN y se COMPRUEBAN con la MISMA regex anclada a linea.
"""
import re, json, os, sys, collections, subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

RE_SLUG   = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
RE_PATRON = re.compile(r'Patr.{0,4}n\s+(\d+)')
RE_OBLIG  = re.compile(r'obligaci.{0,4}n(?:es)?\s+(\d+)', re.IGNORECASE)
# obligacion 143: ANCLADO EN LA ETIQUETA
RE_RUIDO_ETIQUETA = re.compile(r'Serie de ruido\s+#(\d+)')
# el mismo operador que 116-D1 declaro LAXO, medido aqui solo para declarar el excedente
RE_RUIDO_MARCA    = re.compile(r'(?<![\w#])#(\d{1,4})(?![\w])')

textos = {f: open(os.path.join(RAIZ, f), encoding='utf-8').read() for f in FICHEROS}
texto_todo = "\n".join(textos.values())

por_fichero, todos, filas_con_slug = {}, set(), 0
for f, txt in textos.items():
    slugs = set()
    for o, r in RE_SLUG.findall(txt):
        r = r.rstrip('.')
        if r.lower().endswith('.git'): r = r[:-4]
        slugs.add(f"{o}/{r}")
    por_fichero[f] = slugs
    todos |= slugs
    for linea in txt.splitlines():
        if linea.lstrip().startswith('|') and RE_SLUG.search(linea):
            filas_con_slug += 1
minus = {s.lower() for s in todos}

patrones = sorted({int(x) for x in RE_PATRON.findall(texto_todo)})
obligs   = sorted({int(x) for x in RE_OBLIG.findall(texto_todo)})

# --- SERIE DE RUIDO, obligacion 143: etiqueta vs marca, y el excedente DECLARADO ---
etiq = sorted({int(x) for x in RE_RUIDO_ETIQUETA.findall(texto_todo)})
marca = sorted({int(x) for x in RE_RUIDO_MARCA.findall(texto_todo)})
excedente = [n for n in marca if n not in set(etiq)]
# control de los DOS sentidos (obligacion 140), ANTES de usar el valor
ctrl_pos_ruido = RE_RUIDO_ETIQUETA.findall("**Serie de ruido #56**. Diez agujas")
ctrl_neg_ruido = RE_RUIDO_ETIQUETA.findall("issue #1758 y NAIC #632 y #238 abandonada")
siguiente_id = max(etiq) + 1 if etiq else None
# el id siguiente NO debe aparecer en ningun fichero
apariciones_siguiente = len(re.findall(r'Serie de ruido\s+#%d\b' % siguiente_id, texto_todo)) if siguiente_id else None

# control del operador de patrones (obligacion 140), los dos sentidos
ctrl_neg_pat = RE_PATRON.findall("Patron de diseno sin numero; Patrones varios")
ctrl_pos_pat = RE_PATRON.findall("=> `Patrón 208`. y Patron 143")

# --- cabeceras de market.md: LOCALIZAR y COMPROBAR con la MISMA regex (116-D9) ---
mkt = textos['intel/market.md']
RE_REG = lambda r: re.compile(r'^### ' + re.escape(r) + r'\s*$', re.M)
cab_opp = len(re.findall(r'^## Opportunities by region', mkt, re.M))
cab_reg = {r: len(RE_REG(r).findall(mkt)) for r in ("North America","EMEA","APAC","LATAM","Global")}
def fronteras(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(), 1):
        for r in ("North America","EMEA","APAC","LATAM"):
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out
puntero_en_HEAD = fronteras(subprocess.run(["git","-C",RAIZ,"show","HEAD:intel/market.md"],
                                           capture_output=True, text=True).stdout)

# --- NOMINACION 1 (zero red): que filas estan escritas como ausencia o no-resolucion ---
RE_SIN_52 = re.compile(r'[Ss]in (?:ninguna )?concesi[oó]n en (?:las )?52 rutas')
RE_NO_RESUELVE = re.compile(r'no resuelve a (?:ninguna )?familia|no resuelve a familia')
RE_SIN_CONC = re.compile(r'SIN concesi[oó]n', re.IGNORECASE)
# filas de tabla (empiezan por |) que citan un slug Y declaran ausencia
filas_ausencia = []
for f, txt in textos.items():
    for i, linea in enumerate(txt.splitlines(), 1):
        if linea.lstrip().startswith('|') and RE_SLUG.search(linea) and \
           (RE_SIN_52.search(linea) or RE_NO_RESUELVE.search(linea) or RE_SIN_CONC.search(linea)):
            m = RE_SLUG.search(linea)
            filas_ausencia.append({"fichero": f, "linea": i,
                                   "slug": f"{m.group(1)}/{m.group(2).rstrip('.')}"})
slugs_ausencia = sorted({x["slug"] for x in filas_ausencia})

# --- NOMINACION 6 (zero red): familia NO COMERCIAL / source-available nombrada en los ficheros ---
NO_COMERCIAL = ["PolyForm","Prosperity","BUSL","Business Source","Elastic License","SSPL",
                "Commons Clause","Fair Source","Functional Source"]
menciones_nc = {k: len(re.findall(re.escape(k), texto_todo)) for k in NO_COMERCIAL}

# --- lineas de prepend de los dos trending (MEDIDAS, no supuestas) ---
def linea_primera_cabecera(txt):
    for i, l in enumerate(txt.splitlines(), 1):
        if re.match(r'^## \d{4}-\d{2}-\d{2}', l): return i
    return None
prepend = {f: linea_primera_cabecera(textos[f]) for f in ("agents/trending.md","repos/trending.md")}

out = {
 "slugs_distintos": len(todos),
 "slugs_distintos_minuscula": len(minus),
 "difieren_solo_en_caja": len(todos) - len(minus),
 "filas_de_tabla_que_citan_slug": filas_con_slug,
 "por_fichero": {k: len(v) for k, v in por_fichero.items()},
 "patron_maximo": patrones[-1], "patron_siguiente": patrones[-1] + 1,
 "patrones_distintos": len(patrones),
 "obligacion_maxima": obligs[-1], "obligacion_siguiente": obligs[-1] + 1,
 "SERIE_DE_RUIDO_obligacion_143": {
   "operador": "Serie de ruido #(\\d+)  -- ANCLADO EN LA ETIQUETA",
   "lecturas_etiquetadas": len(etiq), "maximo_etiquetado": max(etiq) if etiq else None,
   "serie_etiquetada": etiq,
   "huecos_en_la_serie_etiquetada": [n for n in range(min(etiq), max(etiq)) if n not in set(etiq)] if etiq else [],
   "id_de_esta_pasada": siguiente_id,
   "apariciones_previas_del_id_siguiente_debe_ser_0": apariciones_siguiente,
   "operador_de_MARCA_lecturas": len(marca),
   "operador_de_MARCA_maximo": max(marca) if marca else None,
   "CARDINAL_DEL_EXCEDENTE_QUE_LA_MARCA_ADMITE_DE_MAS": len(excedente),
   "excedente_mas_alto": sorted(excedente)[-8:],
   "control_positivo_debe_traer_56": ctrl_pos_ruido,
   "control_negativo_debe_ser_vacio": ctrl_neg_ruido,
 },
 "control_negativo_patron_debe_ser_vacio": ctrl_neg_pat,
 "control_positivo_patron_debe_traer_208_y_143": ctrl_pos_pat,
 "market_cabeceras_opportunities": cab_opp,
 "market_cabeceras_region": cab_reg,
 "PUNTERO_REGIONAL_EN_HEAD": puntero_en_HEAD,
 "NOMINACION_1_candidatos": {
   "filas_de_tabla_que_declaran_AUSENCIA_y_citan_slug": len(filas_ausencia),
   "slugs_distintos_declarados_sin_concesion": len(slugs_ausencia),
   "primeros_20": slugs_ausencia[:20],
 },
 "NOMINACION_6_menciones_no_comercial": menciones_nc,
 "lineas_de_prepend_MEDIDAS": prepend,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
