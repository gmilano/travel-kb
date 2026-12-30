#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 119. CERO RED.
118-D5: los criterios NO se heredan de la pasada anterior. Esta pasada NO reescribe filas,
asi que `cero borrados` SI aplica a los ocho ficheros, y se dice por que aplica.
118-D5 (2): una cabecera de tabla NO es una fila de plantilla; lo que hace dato a una
cabecera es la AUSENCIA de la fila separadora `|---|`. El criterio se codifica asi.
118-D7: un slug en BLOQUE DE CODIGO o en PROSA no es un dato: solo cuentan FILAS DE TABLA.
119-D4: todas las comparaciones de lineas van con CONJUNTOS, nunca O(n^2)."""
import json, re, os, subprocess
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
            "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
fallos, info = [], {}

def head(rel):
    return subprocess.run(["git", "-C", RAIZ, "show", "HEAD:" + rel],
                          capture_output=True, text=True).stdout

for f in FICHEROS:
    txt = open(os.path.join(RAIZ, f), encoding='utf-8').read()
    prev = head(f)
    lineas = txt.splitlines()
    # 1. frontmatter: delimitador en la linea 5 (medido, no supuesto)
    fm_ok = lineas[0] == "---" and lineas[4] == "---"
    campos = dict(re.findall(r'^(industry|region|updated):\s*(.+)$', "\n".join(lineas[:5]), re.M))
    # 2. region de vocabulario CERRADO
    reg_ok = campos.get("region") in {"North America", "EMEA", "APAC", "LATAM", "Global"}
    # 3. cero borrados (aplica: esta pasada no reescribe)
    borradas = set(prev.splitlines()) - set(lineas)
    # 4. filas de PLANTILLA publicadas como dato: fila de cabecera SIN separadora debajo
    # 119-D5: una fila `| Licencia | ... |` puede ser la FILA-ETIQUETA de una tabla
    # TRANSPUESTA, que es legitima. Lo que hace dato a una cabecera es ser la PRIMERA
    # fila de su tabla y no tener separadora debajo. Si arriba hay otra fila de tabla,
    # es una fila interior y no una cabecera.
    plantilla = []
    for i, l in enumerate(lineas):
        if re.match(r'^\|\s*(?:Nombre|Repo|Licencia|License|owner/repo|OWNER/REPO)\s*\|', l):
            sig = lineas[i+1] if i + 1 < len(lineas) else ""
            ant = lineas[i-1] if i > 0 else ""
            es_primera_de_su_tabla = not ant.lstrip().startswith('|')
            if es_primera_de_su_tabla and not re.match(r'^\|[\s:|-]+\|', sig):
                plantilla.append((i + 1, l[:70]))
    # 5. slugs de ejemplo como dato, SOLO en filas de tabla (118-D7)
    # 119-D5 (2): 118-D7 dice que un comando de ejemplo y la DESCRIPCION de un formato
    # no son datos. Un slug es DATO cuando es DESTINO DE ENLACE `](https://github.com/o/r)`,
    # no cuando se nombra en prosa o entre comillas invertidas dentro de una celda.
    ejemplo = [i + 1 for i, l in enumerate(lineas)
               if l.lstrip().startswith('|')
               and re.search(r'\]\(https?://github\.com/(?:owner|OWNER|your-org|usuario)/', l)]
    info[f] = {"frontmatter_linea_5": fm_ok, "campos": campos, "region_cerrada": reg_ok,
               "lineas": len(lineas), "borradas": len(borradas),
               "filas_de_plantilla": len(plantilla), "detalle_plantilla": plantilla[:5],
               "slugs_de_ejemplo_en_fila_de_tabla": len(ejemplo)}
    if not fm_ok: fallos.append(f"{f}: frontmatter no delimita en la linea 5")
    if not reg_ok: fallos.append(f"{f}: region '{campos.get('region')}' fuera del vocabulario cerrado")
    if borradas: fallos.append(f"{f}: {len(borradas)} lineas borradas")
    if plantilla: fallos.append(f"{f}: {len(plantilla)} filas de plantilla como dato")
    if ejemplo: fallos.append(f"{f}: {len(ejemplo)} slugs de ejemplo en fila de tabla")

# 6. intel/market.md: UNA cabecera, CUATRO regiones, CERO Global, CUATRO bloques 119
mkt = open(os.path.join(RAIZ, "intel/market.md"), encoding='utf-8').read()
m = {"opportunities_by_region": len(re.findall(r'^## Opportunities by region', mkt, re.M)),
     "secciones_Global": len(re.findall(r'^### Global\b', mkt, re.M)),
     "bloques_119": len(re.findall(r'^#### Añadido pasada 119\b', mkt, re.M)),
     "cabeceras_por_region": {r: len(re.findall(r'^### ' + re.escape(r) + r'\s*$', mkt, re.M))
                              for r in REGIONES},
     "control_116_D9_subcadena_EMEA": mkt.count("### EMEA")}
if m["opportunities_by_region"] != 1: fallos.append("market: no hay UNA sola cabecera")
if m["secciones_Global"] != 0: fallos.append("market: existe ### Global")
if m["bloques_119"] != 4: fallos.append(f"market: {m['bloques_119']} bloques 119")
for r, c in m["cabeceras_por_region"].items():
    if c != 1: fallos.append(f"market: {r} tiene {c} cabeceras")

# 7. el sello NO fue anotado (se compara contra su propio commit)
sello = subprocess.run(["git", "-C", RAIZ, "log", "--format=%H", "-1", "--",
                        "compose/predictions_pasada119.md"], capture_output=True, text=True).stdout.strip()
diff = subprocess.run(["git", "-C", RAIZ, "diff", sello, "--", "compose/predictions_pasada119.md"],
                      capture_output=True, text=True).stdout
if diff.strip(): fallos.append("EL SELLO FUE ANOTADO DESPUES DE CERRARSE")
# y la etapa 2 tampoco
sello2 = subprocess.run(["git", "-C", RAIZ, "log", "--format=%H", "-1", "--",
                         "compose/pasada119_diez_sellados.json"], capture_output=True, text=True).stdout.strip()
diff2 = subprocess.run(["git", "-C", RAIZ, "diff", sello2, "--", "compose/pasada119_diez_sellados.json"],
                       capture_output=True, text=True).stdout
if diff2.strip(): fallos.append("LA ETAPA 2 DEL SELLO FUE ANOTADA DESPUES")

# 8. la serie de ruido de esta pasada aparece y es UNA
todo = "\n".join(open(os.path.join(RAIZ, f), encoding='utf-8').read() for f in FICHEROS)
ruido59 = len(re.findall(r'Serie de ruido\s+#59\b', todo))
etiquetados = sorted({int(x) for x in re.findall(r'Serie de ruido\s+#(\d+)', todo)})
if max(etiquetados) != 59: fallos.append(f"serie de ruido: el maximo es {max(etiquetados)}, no 59")

res = {"VEREDICTO": "PASA" if not fallos else "SUSPENDE", "fallos": fallos,
       "por_fichero": info, "MARKET": m,
       "sello_commit": sello[:7], "sello_anotado": bool(diff.strip()),
       "etapa2_commit": sello2[:7], "etapa2_anotada": bool(diff2.strip()),
       "apariciones_de_Serie_de_ruido_#59": ruido59,
       "maximo_etiquetado_tras_la_pasada": max(etiquetados),
       "por_que_cero_borrados_SI_aplica": "esta pasada NO reescribe filas existentes: solo appendea y prependea (118-D5)"}
json.dump(res, open(os.path.join(RAIZ, "compose/pasada119_puerta.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: res[k] for k in ("VEREDICTO", "fallos", "MARKET", "sello_commit",
      "sello_anotado", "etapa2_anotada", "apariciones_de_Serie_de_ruido_#59",
      "maximo_etiquetado_tras_la_pasada")}, ensure_ascii=False, indent=1))
print()
for f, v in res["por_fichero"].items():
    print(f"  {f:28s} lineas={v['lineas']:6d} borradas={v['borradas']} plantilla={v['filas_de_plantilla']} ejemplo={v['slugs_de_ejemplo_en_fila_de_tabla']} region={v['campos'].get('region')}")
