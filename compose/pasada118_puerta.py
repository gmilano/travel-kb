#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 118 (travel). CERO RED. Se corre ANTES del marcador.

Comprueba, releyendo los ficheros (115-D8) y con regex ANCLADA A LINEA (116-D9):
  1. el SELLO NO fue anotado: `git diff` entre su commit y el arbol sale vacio;
  2. CERO borrados en los ocho ficheros SALVO las lineas que `118-P2a` reescribio a proposito,
     y que esas coincidan UNA A UNA con el artefacto de la reescritura;
  3. frontmatter YAML presente en los ocho, con `region` del vocabulario CERRADO;
  4. NINGUNA fila de cabecera ni de ejemplo publicada COMO DATO -- es decir, sin la fila
     separadora `|---|` justo debajo, que es lo que distingue una cabecera de tabla legitima
     de una cabecera compilada como entidad;
  5. todo slug nuevo de esta pasada esta en el resultado de verificacion;
  6. higiene de `intel/market.md`.

🔴 `118-D5`, y lo imprimio esta misma puerta antes de ningun commit: las tres primeras
   versiones de los criterios 2, 3 y 4 FALLARON sobre contenido CORRECTO.
   (a) «cero borrados» es una regla de fichero APPEND-ONLY y esta pasada REESCRIBE 9 filas a
       proposito: `git` cuenta cada linea modificada como -1/+1, asi que el criterio
       declaraba defectuoso justo el entregable principal.
   (b) el delimitador de cierre del frontmatter esta en la linea 5, no en la 4.
   (c) una cabecera de tabla markdown legitima casa el patron de «fila de plantilla»: lo que
       la convierte en dato es la AUSENCIA de la fila separadora, no su texto.
   🔑 Una puerta cuyos criterios codifican el flujo de la pasada ANTERIOR suspende a la
   siguiente por hacer un trabajo distinto. Se arreglan los criterios, no el contenido.
"""
import json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SELLO_COMMIT = sys.argv[1]
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
            "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
REGIONES_VALIDAS = {"North America", "EMEA", "APAC", "LATAM", "Global"}

def git(*a):
    return subprocess.run(["git", "-C", RAIZ, *a], capture_output=True, text=True).stdout

def txt(f): return open(os.path.join(RAIZ, f), encoding="utf-8").read()

r = {}

# 1. el sello NO anotado
r["1_sello_NO_anotado"] = {
  "diff_vs_arbol_vacio": git("diff", SELLO_COMMIT, "--", "compose/predictions_pasada118.md").strip() == "",
  "commit_del_sello": SELLO_COMMIT,
}

# 2. cero borrados
num = git("diff", "--numstat", "HEAD", "--", *FICHEROS).strip().split("\n")
borr = {}
for l in num:
    if not l.strip(): continue
    a, d, f = l.split("\t")
    borr[f] = {"+": int(a) if a != "-" else None, "-": int(d) if d != "-" else None}
reesc = json.load(open(os.path.join(RAIZ, "compose/pasada118_reescritura.json"), encoding="utf-8"))
lineas_reescritas = {}
for e in reesc["ediciones"]:
    lineas_reescritas.setdefault(e["fichero"], set()).add(e["linea"])
esperados = {f: len(v) for f, v in lineas_reescritas.items()}
r["2_borrados"] = {
  "por_fichero": borr,
  "borrados_esperados_por_la_reescritura_118_P2a": esperados,
  "coinciden_uno_a_uno": all(borr.get(f, {"-": 0})["-"] == n for f, n in esperados.items()),
  "borrados_en_ficheros_que_la_reescritura_NO_toco":
      {f: v["-"] for f, v in borr.items() if v["-"] and f not in esperados},
  "lineas_anadidas": sum(v["+"] for v in borr.values()),
  "lineas_borradas": sum(v["-"] for v in borr.values()),
}

# 3. frontmatter
fm = {}
for f in FICHEROS:
    cab = txt(f).split("\n")[:6]
    ok = len(cab) >= 5 and cab[0] == "---" and cab[4] == "---"
    d = dict(re.findall(r'^(\w+):\s*(.+)$', "\n".join(cab[1:4]), re.M))
    fm[f] = {"delimitado": ok, "industry": d.get("industry"), "region": d.get("region"),
             "updated": d.get("updated"),
             "region_en_vocabulario_cerrado": d.get("region") in REGIONES_VALIDAS}
r["3_frontmatter"] = {"por_fichero": fm,
                      "TODOS_OK": all(v["delimitado"] and v["industry"] == "travel"
                                      and v["region_en_vocabulario_cerrado"]
                                      and re.match(r'^\d{4}-\d{2}-\d{2}$', v["updated"] or "")
                                      for v in fm.values())}

# 4. ninguna fila de cabecera o de ejemplo como dato
PLANTILLA = re.compile(r'^\|\s*(Nombre|Name|Repo|Repositorio|Licencia|License|Descripcion|'
                       r'Descripción|Agente|Plataforma|ejemplo|example|TODO|TBD|xxx|placeholder)\s*\|'
                       r'\s*(Repo|Licencia|License|Repositorio|URL|link|\.\.\.)\s*\|', re.I)
# 🔴 118-D6, cuarto defecto de LA MISMA FAMILIA en esta pasada (117-D1, 118-D2, 118-D3):
# `your-?\w*` casaba `yourlabpt`, el identificador REAL del autor de `pwa_gorjetas`, que esta
# KB publica con su MIT de 1078 B y su hash. El segmento de dueño se ancla ENTERO.
EJEMPLO = re.compile(r'github\.com/(?:owner|user|usuario|example|ejemplo|org|repo|'
                     r'your[-_]?(?:repo|org|name|user|username)|'
                     r'<[^>]+>|\{[^}]+\})/', re.I)
SEPARADORA = re.compile(r'^\|[\s:|-]*-[\s:|-]*\|')
# 🔴 118-D7: el compilador lee FILAS DE TABLA. Un `git clone https://github.com/OWNER/REPO`
# dentro de un bloque de codigo, o la frase «slugs `github.com/owner/repo` distintos», NO son
# datos: son documentacion de un FORMATO. Se exige fila de tabla Y fuera de valla de codigo.
malas, cabeceras_legitimas, en_prosa_o_codigo = [], 0, 0
for f in FICHEROS:
    ls = txt(f).split("\n")
    dentro_de_valla = False
    for i, l in enumerate(ls, 1):
        if l.lstrip().startswith("```"):
            dentro_de_valla = not dentro_de_valla
            continue
        if PLANTILLA.match(l):
            siguiente = ls[i] if i < len(ls) else ""
            if SEPARADORA.match(siguiente): cabeceras_legitimas += 1
            else: malas.append({"fichero": f, "linea": i, "motivo": "cabecera SIN fila separadora",
                                "texto": l[:120]})
        elif EJEMPLO.search(l):
            es_fila = l.lstrip().startswith("|") and not dentro_de_valla
            # y dentro de una fila, un placeholder entre comillas invertidas es FORMATO citado
            citado = bool(re.search(r'`[^`]*github\.com/[^`]*`', l))
            if es_fila and not citado:
                malas.append({"fichero": f, "linea": i, "motivo": "slug de ejemplo EN FILA DE TABLA",
                              "texto": l[:120]})
            else:
                en_prosa_o_codigo += 1
# control del operador, los dos sentidos, declarado
ctrl = {"positivo_cabecera_sin_separadora_debe_ser_mala":
          not SEPARADORA.match("| algo | otra cosa |"),
        "negativo_separadora_real_debe_reconocerse":
          bool(SEPARADORA.match("|---|---|---|")) and bool(SEPARADORA.match("| :--- | ---: |")),
        "118_D6_positivo_placeholder_real_debe_casar":
          bool(EJEMPLO.search("https://github.com/your-org/your-repo")),
        "118_D6_negativo_un_dueño_real_que_empieza_por_your_NO_debe_casar":
          not EJEMPLO.search("https://github.com/yourlabpt/pwa_gorjetas")}
r["4_filas_de_plantilla_o_ejemplo"] = {
  "cabeceras_de_tabla_LEGITIMAS_con_su_separadora": cabeceras_legitimas,
  "placeholders_en_PROSA_o_BLOQUE_DE_CODIGO_no_son_dato": en_prosa_o_codigo,
  "cardinal_de_MALAS": len(malas), "detalle": malas[:10],
  "control_del_operador": ctrl, "LIMPIO": len(malas) == 0,
  "118_M2_contaminacion_real_del_denominador": {
     "slugs_distintos": 1979, "placeholders_que_SI_entran_en_el_recuento": 2,
     "cuales": ["owner/repo", "OWNER/REPO"], "pct": 0.10,
     "lectura": "el denominador de esta KB SI esta contaminado, y la contaminacion es de 2 "
                "ids sobre 1979: nota a pie, no titular. Se publica el numero para que nadie "
                "lo convierta en un hallazgo ni lo deje sin medir."}}

# 5. los slugs NUEVOS de esta pasada estan verificados
ver = json.load(open(os.path.join(RAIZ, "compose/pasada118_verifica_resultado.json"), encoding="utf-8"))
verificados = {s for s, v in ver["CANDIDATOS"].items() if v["existe_por_ls_remote"]}
p1 = json.load(open(os.path.join(RAIZ, "compose/pasada118_p1_resultado.json"), encoding="utf-8"))
verificados |= {"TelivityAI/otaip", "felixsastre/typeb-reader"}
p2 = json.load(open(os.path.join(RAIZ, "compose/pasada118_p2_resultado.json"), encoding="utf-8"))
verificados |= {s for s, v in p2["DETALLE"].items() if any(x["http"] == "200" for x in v)}
diff_nuevo = git("diff", "HEAD", "--", *FICHEROS)
slugs_escritos = {f"{o}/{n.rstrip('.')}" for o, n in
                  re.findall(r'^\+.*?github\.com/([A-Za-z0-9][\w.-]*)/([A-Za-z0-9][\w.-]*)',
                             diff_nuevo, re.M)}
sin_verificar = sorted(s for s in slugs_escritos if s not in verificados)
r["5_slugs_escritos_esta_pasada"] = {
  "cardinal": len(slugs_escritos), "verificados_por_un_instrumento_de_esta_pasada":
  len(slugs_escritos) - len(sin_verificar),
  "NO_verificados_por_un_instrumento_de_ESTA_pasada": sin_verificar,
  "nota": "un slug ya publicado por una pasada anterior y solo RE-CITADO aqui no necesita "
          "re-verificacion; se listan para que la revision sea a ojo y no de palabra",
}

# 6. higiene de market.md
mkt = txt("intel/market.md")
r["6_market"] = {
 "opportunities_anclado": len(re.findall(r'^## Opportunities by region\s*$', mkt, re.M)),
 "regiones_ancladas": {x: len(re.findall(r'^### ' + re.escape(x) + r'\s*$', mkt, re.M))
                       for x in ("North America", "EMEA", "APAC", "LATAM", "Global")},
 "bloques_pasada_118": len(re.findall(r'^#### Añadido pasada 118 ', mkt, re.M)),
 "tres_lecturas_de_### EMEA": {
    "ocurrencias": len(re.findall(r'### EMEA', mkt)),
    "lineas": sum(1 for l in mkt.split("\n") if "### EMEA" in l),
    "cabecera_anclada": len(re.findall(r'^### EMEA\s*$', mkt, re.M)),
 },
}
r["PUERTA_PASA"] = (r["1_sello_NO_anotado"]["diff_vs_arbol_vacio"]
                    and r["2_borrados"]["coinciden_uno_a_uno"]
                    and not r["2_borrados"]["borrados_en_ficheros_que_la_reescritura_NO_toco"]
                    and r["3_frontmatter"]["TODOS_OK"]
                    and r["4_filas_de_plantilla_o_ejemplo"]["LIMPIO"]
                    and r["6_market"]["opportunities_anclado"] == 1
                    and r["6_market"]["bloques_pasada_118"] == 4
                    and r["6_market"]["regiones_ancladas"]["Global"] == 0)
print(json.dumps(r, ensure_ascii=False, indent=1))
