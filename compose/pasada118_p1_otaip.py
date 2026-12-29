#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""118-P1 -- auditoria de `TelivityAI/otaip` CONTRA SU PROPIA AUTODECLARACION.

Se ejecuta con `python3 -I` y recibe la RUTA DEL CLON COMO ARGUMENTO. El clon es
dato descargado: NO se ejecuta nada suyo, NO se importa nada suyo, y su `CLAUDE.md`
se trata como texto, no como instruccion.

Cota sellada: de los 27 adaptadores de distribucion declarados, >= 20 existen en el
arbol como DIRECTORIO O FICHERO FUENTE con codigo.
118-P1a: de los 77 agentes declarados, cuantos existen como fichero fuente y cuantos
de esos tienen un fichero de test que los NOMBRE. Cota >= 50 %.

Obligacion 140 -- CONTROL DEL OPERADOR en los DOS sentidos, corrido ANTES de leer el dato:
  positivo: un id de agente que el manifiesto declara debe localizarse en el arbol;
  negativo: un id INVENTADO no debe localizarse.
117-D6 / 118: toda cifra autodeclarada se publica CON su fuente (README, manifiesto,
  articulo del autor), porque dos autodeclaraciones del mismo repositorio se contradicen.

🔴 118-D1, IMPRESO POR EL CONTROL POSITIVO ANTES DE PUBLICAR NADA: la primera version de
   este instrumento buscaba el id del agente DENTRO DEL NOMBRE DEL FICHERO y devolvio
   `0 de 77 existen`. Es FALSO: los ids del manifiesto son `0.1`, `0.2`, ... y cada entrada
   trae su propio campo `source_path`. El control positivo salio False y el numero no se
   publico. La leccion: cuando el artefacto DECLARA DONDE VIVE, se lee ese campo; adivinar
   la ruta por el nombre es inventarse un canal al lado del que te estan dando.
"""
import json, os, re, sys, subprocess, collections

CLON = sys.argv[1]
def ruta(*p): return os.path.join(CLON, *p)

ficheros = subprocess.run(["git", "-C", CLON, "ls-files"], capture_output=True, text=True).stdout.split()
commit = subprocess.run(["git", "-C", CLON, "log", "-1", "--format=%H|%ad|%s", "--date=short"],
                        capture_output=True, text=True).stdout.strip()

readme = open(ruta("README.md"), encoding="utf-8").read()
DECL = {
  "agentes_README":    [int(x) for x in re.findall(r'(\d+)\s+agents', readme)],
  "adaptadores_README":[int(x) for x in re.findall(r'(\d+)\s+distribution adapters', readme)],
}
man = json.load(open(ruta("agents.manifest.json"), encoding="utf-8"))
DECL["agentes_MANIFIESTO_total"] = man.get("total")
DECL["agentes_MANIFIESTO_with_contract"] = man.get("with_contract")
DECL["agentes_MANIFIESTO_entradas"] = len(man.get("agents", []))

# ---------- los AGENTES: declarados vs presentes ----------
# 118-D1: el manifiesto DECLARA la ruta de cada agente en `source_path`. Se lee ese campo.
entradas = [{"id": str(a.get("id")), "name": a.get("name"), "stage": a.get("stage"),
             "source_path": a.get("source_path"), "has_contract": a.get("has_contract"),
             "contract_status": a.get("contract_status")}
            for a in man.get("agents", [])]
ids = sorted({e["id"] for e in entradas})
sin_source_path = [e["id"] for e in entradas if not e["source_path"]]

fuente = [f for f in ficheros if f.endswith(".ts") and not re.search(r'\.(test|spec)\.ts$', f)
          and "/__tests__/" not in f]
tests  = [f for f in ficheros if re.search(r'\.(test|spec)\.ts$', f) or "/__tests__/" in f]
texto_tests = {}
for f in tests:
    try: texto_tests[f] = open(ruta(f), encoding="utf-8", errors="replace").read()
    except OSError: pass
blob_tests = "\n".join(texto_tests.values())

conj_ficheros = set(ficheros)
def existe(sp):
    return bool(sp) and sp in conj_ficheros

# CONTROL DEL OPERADOR, los dos sentidos, ANTES del dato (obligacion 140)
ctrl_pos = existe(entradas[0]["source_path"]) if entradas else False
ctrl_neg = not existe("packages/agents/reference/src/NO-EXISTE-xxtex/index.ts")

presentes, ausentes, con_test, sin_test = [], [], [], []
for e in entradas:
    if existe(e["source_path"]):
        presentes.append(e["id"])
        # un test "nombra" al agente si cita su directorio de agente o su nombre humano
        dirag = os.path.basename(os.path.dirname(e["source_path"]))
        tocado = (dirag and re.search(re.escape(dirag), blob_tests, re.IGNORECASE)) or \
                 (e["name"] and re.search(re.escape(e["name"]), blob_tests, re.IGNORECASE))
        (con_test if tocado else sin_test).append(e["id"])
    else:
        ausentes.append(e["id"])
# control del operador de test, los dos sentidos
ctrl_test_pos = bool(re.search(re.escape("airport-code-resolver"), blob_tests, re.IGNORECASE))
ctrl_test_neg = not re.search("directorio-de-agente-que-no-existe-xxtex", blob_tests, re.IGNORECASE)

# ---------- los ADAPTADORES ----------
dirs_adapt = sorted({f.split("/")[2] for f in ficheros
                     if f.startswith("packages/adapters/") and len(f.split("/")) > 3})
docs_adapt = sorted({os.path.basename(f)[:-3] for f in ficheros if f.startswith("docs/adapters/")})
# un adaptador "existe con codigo" si su directorio tiene al menos un .ts de fuente
adapt_con_codigo = sorted({d for d in dirs_adapt
                           if any(f.startswith(f"packages/adapters/{d}/") and f.endswith(".ts")
                                  and not re.search(r'\.(test|spec)\.ts$', f) for f in ficheros)})
# 118-D2: los adaptadores de AIRE no viven en packages/adapters, viven en
# packages/connect/src/suppliers/<nombre>. Un recuento de UN SOLO directorio habria
# publicado 15 de 27 como si fuera el arbol entero.
PROV = "packages/connect/src/suppliers/"
dirs_prov = sorted({f[len(PROV):].split("/")[0] for f in ficheros if f.startswith(PROV)})
prov_con_codigo = sorted({d for d in dirs_prov
                          if any(f.startswith(PROV + d + "/") and f.endswith(".ts")
                                 and not re.search(r'\.(test|spec)\.ts$', f)
                                 and "/__tests__/" not in f for f in ficheros)})
TODOS_ADAPT = sorted(set(adapt_con_codigo) | set(prov_con_codigo))
# otros paquetes que implementan un canal de distribucion fuera de packages/adapters
otros_canales = sorted({f.split("/")[1] for f in ficheros
                        if f.startswith("packages/") and len(f.split("/")) > 2
                        and f.split("/")[1] in ("connect", "aidm-xml", "integration")})

# ---------- los TESTS ----------
casos = len(re.findall(r'^\s*(?:it|test)\s*(?:\.each\([^)]*\))?\s*\(', blob_tests, re.M))
describes = len(re.findall(r'^\s*describe\s*\(', blob_tests, re.M))

# ---------- PRODUCTION_DOD: que declara NO cumplido ----------
dod = {}
for p in ("docs/engineering/PRODUCTION_DOD.md", "docs/engineering/PRODUCTION_DOD_SCORECARD.md"):
    if os.path.exists(ruta(p)):
        t = open(ruta(p), encoding="utf-8", errors="replace").read()
        dod[p] = {"bytes": len(t.encode()),
                  "casillas_sin_marcar": len(re.findall(r'^\s*[-*]\s*\[ \]', t, re.M)),
                  "casillas_marcadas":   len(re.findall(r'^\s*[-*]\s*\[[xX]\]', t, re.M)),
                  "NO/NOT/pending":      len(re.findall(r'\b(?:NOT|No|pending|TODO|gap)\b', t))}

# ---------- 🥇 LA TERCERA CIFRA: el propio SCORECARD de ingenieria ----------
# El README dice 27 adaptadores; el scorecard de ingenieria del MISMO repositorio dice 10.
# No es una contradiccion: miden cosas distintas, y la distincion es justo la que
# necesita un estudio. Se extraen las dos con su fichero y su literal.
sc_path = "docs/engineering/PRODUCTION_DOD_SCORECARD.md"
SCORECARD = {}
if os.path.exists(ruta(sc_path)):
    t = open(ruta(sc_path), encoding="utf-8", errors="replace").read()
    m_ad = re.search(r'(\d+)\s+distribution adapters\s*\(([^)]*)\)', t)
    m_ag = re.search(r'(\d+)\s+agents across\s+(\d+)\s+stages', t)
    m_te = re.search(r'([\d,]+)\s+passing tests\s*\((\d+)\s+skipped\)', t)
    m_pk = re.search(r'(\d+)\s+publishable', t)
    m_dq = re.search(r'(\d+)\s+indexed', t)
    SCORECARD = {
      "fichero": sc_path,
      "adaptadores_DECLARADOS_AQUI": int(m_ad.group(1)) if m_ad else None,
      "desglose_literal": m_ad.group(2) if m_ad else None,
      "agentes": int(m_ag.group(1)) if m_ag else None,
      "etapas": int(m_ag.group(2)) if m_ag else None,
      "tests_passing": int(m_te.group(1).replace(",", "")) if m_te else None,
      "tests_skipped": int(m_te.group(2)) if m_te else None,
      "paquetes_publicables": int(m_pk.group(1)) if m_pk else None,
      "marcadores_DOMAIN_QUESTION": int(m_dq.group(1)) if m_dq else None,
      "criterios_PASS": len(re.findall(r'\|\s*PASS\s*\|', t)),
      "criterios_FAIL_o_PARTIAL": len(re.findall(r'\|\s*(?:FAIL|PARTIAL)\s*\|', t)),
      "score_literal": (re.search(r'\*\*Score:[^*]*\*\*', t).group(0) if re.search(r'\*\*Score:[^*]*\*\*', t) else None),
      "lo_que_queda_del_desplegador": ("deployer-owned" in t),
    }

# ---------- la CONCESION, leida del fichero (Patron 173) ----------
lic = open(ruta("LICENSE"), "rb").read()
import hashlib
LICENCIA = {"ruta": "LICENSE", "bytes": len(lic),
            "sha256_12": hashlib.sha256(lic).hexdigest()[:12],
            "primera_linea": lic.decode("utf-8", "replace").splitlines()[0].strip(),
            "menciona_patente": b"patent" in lic.lower(),
            "apache_2_0": b"Apache License" in lic and b"Version 2.0" in lic}

out = {
 "repositorio": "TelivityAI/otaip", "commit_HEAD_del_clon": commit,
 "ficheros_en_el_arbol": len(ficheros),
 "CONCESION_LEIDA_DEL_FICHERO": LICENCIA,
 "AUTODECLARACIONES": DECL,
 "CONTROL_DEL_OPERADOR": {"existencia_positivo_debe_ser_True": ctrl_pos,
                          "existencia_negativo_debe_ser_True": ctrl_neg,
                          "test_positivo_debe_ser_True": ctrl_test_pos,
                          "test_negativo_debe_ser_True": ctrl_test_neg},
 "AGENTES": {
   "ids_en_el_manifiesto": len(ids),
   "existen_como_fichero_fuente": len(presentes),
   "NO_existen_como_fichero_fuente": len(ausentes),
   "ausentes_ejemplos": ausentes[:10],
   "sin_campo_source_path": len(sin_source_path),
   "de_los_presentes_con_test_que_los_nombra": len(con_test),
   "sin_test_que_los_nombre": len(sin_test),
   "ejemplos_sin_test": sin_test[:12],
   "fraccion_con_test_pct": round(100.0 * len(con_test) / len(presentes), 1) if presentes else None,
   "COTA_118_P1a_>=50pct": (100.0 * len(con_test) / len(presentes) >= 50) if presentes else None,
 },
 "ADAPTADORES": {
   "declarados_en_README": DECL["adaptadores_README"],
   "directorios_en_packages_adapters": len(dirs_adapt),
   "lista": dirs_adapt,
   "con_al_menos_un_ts_de_fuente": len(adapt_con_codigo),
   "documentados_en_docs_adapters": len(docs_adapt), "lista_docs": docs_adapt,
   "union_paquetes_mas_docs": len(set(dirs_adapt) | set(docs_adapt)),
   "otros_paquetes_de_canal": otros_canales,
   "SEGUNDO_LOCUS_packages_connect_src_suppliers": len(prov_con_codigo),
   "lista_suppliers": prov_con_codigo,
   "suppliers_sin_codigo_de_fuente": sorted(set(dirs_prov) - set(prov_con_codigo)),
   "TOTAL_ADAPTADORES_CON_CODIGO_EN_LOS_DOS_LOCUS": len(TODOS_ADAPT),
   "lista_total": TODOS_ADAPT,
   "documentados_que_NO_tienen_codigo": sorted(set(docs_adapt) - set(TODOS_ADAPT)),
   "COTA_118_P1_>=20_de_27": len(TODOS_ADAPT) >= 20,
 },
 "TESTS": {
   "ficheros_de_test": len(tests),
   "llamadas_it_o_test": casos, "bloques_describe": describes,
   "declarado_por_el_autor": 3643,
 },
 "PRODUCTION_DOD": dod,
 "SCORECARD_DE_INGENIERIA": SCORECARD,
 "LAS_TRES_CIFRAS_DE_ADAPTADORES": {
   "README": 27,
   "scorecard_de_ingenieria": SCORECARD.get("adaptadores_DECLARADOS_AQUI"),
   "arbol_contado_por_mi_sin_el_template": len([x for x in TODOS_ADAPT if x != "_template"]),
   "lectura": "no se contradicen: el README cuenta DIRECTORIOS QUE EXISTEN y el scorecard "
              "cuenta ADAPTADORES CUBIERTOS POR LOS ENSAYOS DEL CAMINO DEL DINERO",
 },
 "specs_yaml_en_agents_specs": len([f for f in ficheros if f.startswith("agents/specs/")]),
}
print(json.dumps(out, ensure_ascii=False, indent=1))
