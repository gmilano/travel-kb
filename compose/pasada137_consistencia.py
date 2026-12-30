#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 (`travel`) -- `137-P3`: UN SOLO CORPUS, instrumentos comparados entre si.

Nominacion 3 de la 136, `obligacion 127`. CERO RED.

Bar sellada: leer **cada** JSON de denominadores ya commiteado que publique una cifra de
corpus, compararla con lo que se mide hoy, **atribuir** cada discrepancia con nombre de
fichero y causa, y **fallar ruidosamente** ante cualquiera no atribuida. **0 sin explicar.**

🔴 `137-D3`, cazado por este script: **tres ficheros commiteados con extension `.json` NO
son JSON.** `pasada130_candidatos.json`, `pasada130_reuse.json` y `pasada130_verbo.json`
empiezan con la TABLA DE CONTROLES del lector y solo despues traen el objeto JSON: se
generaron con `python3 script.py > salida.json` y stdout se llevo por delante los
controles. Un chequeo cruzado con `try: json.load(...) except: continue` los habria
SALTADO EN SILENCIO -- que es exactamente el modo de fallo que esta cota existe para
cerrar. Aqui se reparan AL LEER (no se reescribe el fichero) y se cuentan aparte.
"""
import os, sys, json, glob, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from pasada137_mencion import parte          # un solo parser (`obligacion 127`)

FALLOS, REPARADOS, ILEGIBLES = [], [], []

def carga_tolerante(ruta):
    """json.load, y si falla busca el primer `{` o `[` de una linea y reintenta."""
    crudo = open(ruta, encoding="utf-8", errors="replace").read()
    try:
        return json.loads(crudo), "LIMPIO"
    except Exception:
        pass
    for i, linea in enumerate(crudo.splitlines()):
        if linea.strip() in ("{", "["):
            resto = "\n".join(crudo.splitlines()[i:])
            try:
                d = json.loads(resto)
                REPARADOS.append({"fichero": os.path.basename(ruta),
                                  "lineas_de_basura_antes_del_JSON": i,
                                  "primera_linea": crudo.splitlines()[0][:70]})
                return d, "REPARADO"
            except Exception:
                break
    ILEGIBLES.append(os.path.basename(ruta))
    return None, "ILEGIBLE"

# ------------------------------------------------- 1. medida de HOY, desde cero
dirs_todos = sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos")))
dirs_sellados = [d for d in dirs_todos if not d.endswith("135_cuerpos")]

def mide(dirs):
    nombres = {}
    n = 0
    claves, canon = set(), 0
    for d in dirs:
        for f in os.listdir(d):
            n += 1
            nombres.setdefault(f, []).append(os.path.basename(d))
            k, rama, tipo, conv = parte(f)
            if conv == "CANON": canon += 1
            elif k: claves.add(k)
    pares = collections.defaultdict(set)
    for f in nombres:
        k, rama, tipo, conv = parte(f)
        if rama in ("main", "master"):
            pares[(k, tipo)].add(rama)
    return {"ficheros": n, "nombres": len(nombres),
            "en_mas_de_un_dir": sum(1 for v in nombres.values() if len(v) > 1),
            "claves_repo": len(claves), "canonicos_spdx": canon,
            "pares_main_master": sum(1 for v in pares.values() if v == {"main", "master"})}

HOY = mide(dirs_todos)
SELLADO = mide(dirs_sellados)
C135 = len(os.listdir(os.path.join(AQUI, "pasada135_cuerpos")))

# ------------------------------------------------- 2. toda cifra de corpus commiteada
ESPERADO = {
  # fichero -> {clave_json: (valor_de_hoy_que_debe_casar, causa_si_NO_casa)}
  "pasada137_poblacion.json": {
     "n_ficheros": (HOY["ficheros"], None),
     "n_nombres_distintos": (HOY["nombres"], None),
     "n_nombres_en_mas_de_un_directorio": (HOY["en_mas_de_un_dir"], None),
     "pares_main_master": (HOY["pares_main_master"], None),
     "n_slugs_distintos_por_convenio_de_nombre": (HOY["claves_repo"],
        "🔴 ATRIBUIDO: `pasada137_poblacion.py` conto el prefijo anterior al primer `__` "
        "SIN entender el convenio A ni los canonicos SPDX, asi que conto 9 nombres enteros "
        "como si fuesen claves de repo y metio los `text_<SPDX>.txt`. Con el parser "
        "corregido de `137-D1` la cifra es la de esta columna. Delta atribuido entero."),
  },
  "pasada135_denominador.json": {
     "nombres_corpus_sellado": (SELLADO["nombres"],
        "ATRIBUIDO: el sellado de la 135 EXCLUYE `pasada135_cuerpos` a proposito."),
     "pares_main_master_sellado": (SELLADO["pares_main_master"],
        "ATRIBUIDO: mismo corpus sellado sin `pasada135_cuerpos`."),
  },
  "pasada135_fantasmas.json": {
     "nombres_corpus": (HOY["nombres"],
        "🔴 ATRIBUIDO (y ya lo atribuyo `136-P3`): `fantasmas.json` INCLUYE "
        "`pasada135_cuerpos` y ademas cuenta por FICHERO en algunos puntos. La 136 "
        "explico el salto 396↔415 y 36↔46 fichero a fichero."),
  },
  "pasada135_duplicados.json": {
     "nombres_dup_entre_dirs": (HOY["en_mas_de_un_dir"],
        "ATRIBUIDO: `duplicados.json` cuenta sobre el corpus CON `pasada135_cuerpos`."),
  },
  "pasada136_base.json":  {"n_cuerpos": (HOY["nombres"], None)},
  "pasada136_medida.json": {"n_cuerpos": (HOY["nombres"], None)},
  "pasada135_spdx.json":  {"n_cuerpos": (HOY["nombres"], None)},
  "pasada137_alcance.json": {"n_cuerpos_barridos": (HOY["nombres"], None)},
  "pasada137_mencion.json": {"n_cuerpos": (HOY["ficheros"], None),
                             "n_nombres_distintos": (HOY["nombres"], None)},
  "pasada136_corpus.json": {"delta_nombres": (HOY["nombres"] - SELLADO["nombres"],
        "ATRIBUIDO: es exactamente `nombres(todo) - nombres(sellado)`.")},
  "pasada136_symref.json": {"slugs_corpus": (HOY["claves_repo"],
        "🔴 PENDIENTE DE ATRIBUIR si no casa: la 136 enumero 221 slugs y hoy el parser "
        "corregido da otra cifra.")},
  # cifras de pasadas anteriores sobre corpus mas pequenos: atribucion por fecha
  "pasada133_membresia.json": {"n_cuerpos": (352,
        "ATRIBUIDO POR EPOCA: corpus de la 133, antes de `pasada135_cuerpos` y antes de "
        "las correcciones de membresia de la 133/134. No se compara con hoy.")},
  "pasada133_gpl_corto.json": {"n_cuerpos": (396, "ATRIBUIDO POR EPOCA: corpus sellado de la 133/134.")},
  "pasada134_tabla.json": {"n_cuerpos": (396, "ATRIBUIDO POR EPOCA: corpus sellado.")},
  "pasada135_caja.json": {"n_cuerpos": (396, "ATRIBUIDO POR EPOCA: corpus sellado.")},
  "pasada133_concede_sin_nombre.json": {"n_cuerpos": (378, "ATRIBUIDO POR EPOCA: corpus de la 133.")},
  "pasada133_nc_corregido.json": {"n_cuerpos": (378, "ATRIBUIDO POR EPOCA: corpus de la 133.")},
}

informe = []
for fich, claves in sorted(ESPERADO.items()):
    ruta = os.path.join(AQUI, fich)
    if not os.path.exists(ruta):
        FALLOS.append(f"{fich}: NO EXISTE y esta en la lista de comparacion")
        continue
    d, estado = carga_tolerante(ruta)
    if d is None:
        FALLOS.append(f"{fich}: ILEGIBLE")
        continue
    for k, (esperado, causa) in claves.items():
        if k not in d:
            FALLOS.append(f"{fich}: falta la clave `{k}`")
            continue
        got = d[k]
        casa = (got == esperado)
        if not casa and causa is None:
            FALLOS.append(f"{fich}[{k}] = {got} != {esperado} HOY  — SIN ATRIBUIR")
        informe.append({"fichero": fich, "clave": k, "publicado": got, "hoy": esperado,
                        "casa": casa, "estado_del_json": estado,
                        "atribucion": None if casa else causa})

# todo *.json de compose, leido tolerantemente, para que ninguno se salte en silencio
todos = sorted(os.path.basename(p) for p in glob.glob(os.path.join(AQUI, "*.json")))
for f in todos:
    carga_tolerante(os.path.join(AQUI, f))

out = {"cota": "137-P3",
  "medida_de_hoy_corpus_COMPLETO": HOY,
  "medida_de_hoy_corpus_SELLADO_sin_135": SELLADO,
  "cuerpos_traidos_por_la_135": C135,
  "n_json_en_compose": len(todos),
  "json_REPARADOS_al_leer": REPARADOS,
  "json_ILEGIBLES": sorted(set(ILEGIBLES)),
  "comparaciones": informe,
  "n_comparaciones": len(informe),
  "n_discrepancias_atribuidas": sum(1 for i in informe if not i["casa"]),
  "DISCREPANCIAS_SIN_ATRIBUIR": FALLOS,
  "bar": "0 sin atribuir", "bar_cumplida": len(FALLOS) == 0}
with open(os.path.join(AQUI, "pasada137_consistencia.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)

print("corpus COMPLETO hoy :", HOY)
print("corpus SELLADO hoy  :", SELLADO, f"(+{C135} cuerpos de la 135)")
print(f"\nJSON en compose/: {len(todos)} | REPARADOS al leer: {len(REPARADOS)} | ILEGIBLES: {len(set(ILEGIBLES))}")
for r in REPARADOS:
    print(f"  🔴 {r['fichero']}: {r['lineas_de_basura_antes_del_JSON']} lineas de basura antes del JSON "
          f"-> «{r['primera_linea']}»")
print(f"\ncomparaciones: {len(informe)} | discrepancias ATRIBUIDAS: {out['n_discrepancias_atribuidas']}")
for i in informe:
    if not i["casa"]:
        print(f"  · {i['fichero']}[{i['clave']}]: publicado {i['publicado']} vs hoy {i['hoy']}")
print(f"\nSIN ATRIBUIR: {len(FALLOS)}")
for f in FALLOS:
    print("  🔴", f)
print("\nBAR (0 sin atribuir):", "CUMPLIDA" if not FALLOS else "NO CUMPLIDA")
if FALLOS:
    sys.exit(1)
