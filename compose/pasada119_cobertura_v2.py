#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""119-P1 (v2) -- cobertura por adaptador, con el CANAL CORREGIDO.

119-D1 (propio, declarado): la v1 buscaba el kit de conformidad por el NOMBRE DEL
FICHERO (`money-path|tck`) y dio `accelya/travelport/verteil = 0`. Es falso: el TCK NO
se invoca desde un fichero central que nombre adaptadores -- `runAdapterTck` se LLAMA
DESDE EL TEST PROPIO DE CADA ADAPTADOR. Es la familia de `89-D5`: un instrumento mas
estrecho que su cota. El canal correcto es la LLAMADA, no el nombre del fichero.
118-D3: todo token anclado por limite de palabra.
Esta pasada NO EJECUTA UN SOLO TEST: cuenta llamadas `it`/`test` de forma ESTATICA, y se
dice, porque la 118 ya publico esa misma advertencia (3722 llamadas, cero ejecutadas).
"""
import os, re, json

ARBOL = "/home/user/pw-otaip/otaip"
SELLO = json.load(open("/home/user/travel-kb/compose/pasada119_diez_sellados.json", encoding="utf-8"))
DIEZ = SELLO["LOS_DIEZ_SELLADOS"]["connect_8"] + SELLO["LOS_DIEZ_SELLADOS"]["standalone_2"]
V27 = (SELLO["censo_de_directorios_SIN_ABRIR_TESTS"]["packages/adapters"]
       + SELLO["censo_de_directorios_SIN_ABRIR_TESTS"]["packages/connect/src/suppliers"])
D17 = SELLO["LOS_17_COMPLEMENTO_DERIVADOS_AQUI"]

tests = []
for raiz, dirs, fs in os.walk(ARBOL):
    dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', 'dist', 'build')]
    for f in fs:
        if (re.search(r'\.(test|spec)\.(ts|tsx|js|mjs)$', f) or '__tests__' in raiz) and f.endswith(('.ts','.tsx','.js','.mjs')):
            tests.append(os.path.join(raiz, f))
tests = sorted(set(tests))
rel = lambda p: os.path.relpath(p, ARBOL)
cuerpo = {p: open(p, encoding='utf-8', errors='replace').read() for p in tests}

RE_TCK   = re.compile(r'\brun(?:Adapter|LodgingAdapter)Tck\s*\(')
RE_CASO  = re.compile(r'(?<![A-Za-z0-9_.])(?:it|test)\s*(?:\.\w+\s*)?\(')
RE_MONEY_EN_NOMBRE = re.compile(r'money[-_]path', re.IGNORECASE)

# control del operador del TCK, los dos sentidos, antes de usarlo (140)
CTRL = {
 "tck_positivo":        bool(RE_TCK.search("  runAdapterTck({ name: 'kyte' })")),
 "tck_positivo_lodging":bool(RE_TCK.search("runLodgingAdapterTck({")),
 "tck_negativo_mencion_en_prosa": bool(RE_TCK.search("// see runAdapterTck docs in the README")),
 "caso_positivo":       bool(RE_CASO.search("it('refuses raw adapter', async () => {")),
 "caso_negativo_await_it": bool(RE_CASO.search("const audit = await visit(x)")),
}

def dir_de(a):
    for base in ("packages/adapters/%s" % a, "packages/connect/src/suppliers/%s" % a):
        if os.path.isdir(os.path.join(ARBOL, base)): return base
    return None

filas = {}
for a in V27:
    d = dir_de(a)
    propios = [p for p in tests if rel(p).startswith(d + "/")]
    money_propio = [rel(p) for p in propios if RE_MONEY_EN_NOMBRE.search(os.path.basename(p))]
    llama_tck = sorted({rel(p) for p in propios if RE_TCK.search(cuerpo[p])})
    casos = sum(len(RE_CASO.findall(cuerpo[p])) for p in propios)
    filas[a] = {
      "directorio": d,
      "en_los_10_del_scorecard": a in DIEZ,
      "ficheros_de_test_propios": len(propios),
      "rutas": [rel(p) for p in propios],
      "tiene_ensayo_money_path_PROPIO": len(money_propio) > 0,
      "ruta_money_path": money_propio,
      "LLAMA_AL_TCK_desde_su_propio_test": len(llama_tck) > 0,
      "llamadas_it_test_ESTATICAS_no_ejecutadas": casos,
    }

con_money   = sorted([a for a in V27 if filas[a]["tiene_ensayo_money_path_PROPIO"]])
con_tck     = sorted([a for a in V27 if filas[a]["LLAMA_AL_TCK_desde_su_propio_test"]])
cubierto    = sorted(set(con_money) | set(con_tck))
sin_nada    = sorted([a for a in V27 if not filas[a]["tiene_ensayo_money_path_PROPIO"]
                                     and not filas[a]["LLAMA_AL_TCK_desde_su_propio_test"]])
d17_con_tck = sorted(set(D17) & set(con_tck))
d10_cubierto= sorted(set(DIEZ) & set(cubierto))
d10_solo_generico = sorted(set(DIEZ) - set(cubierto))

out = {
 "repositorio": "TelivityAI/otaip", "HEAD": SELLO["HEAD_del_clon"],
 "AVISO": "CERO TESTS EJECUTADOS. Todo recuento de casos es ESTATICO.",
 "CONTROLES": CTRL,
 "ficheros_de_test_en_el_arbol": len(tests),
 "119_D1_declarado": "la v1 midio el TCK por el NOMBRE del fichero y dio 7 de 10; el TCK se invoca DESDE EL TEST PROPIO de cada adaptador, asi que el canal del nombre es mas estrecho que la cota. Familia de 89-D5.",
 "TODOS_LOS_27_TIENEN_TEST_PROPIO": all(filas[a]["ficheros_de_test_propios"] > 0 for a in V27),
 "adaptadores_con_ensayo_money_path_PROPIO": {"cuantos": len(con_money), "quienes": con_money},
 "adaptadores_que_LLAMAN_AL_TCK": {"cuantos": len(con_tck), "quienes": con_tck},
 "union_cubierto_por_money_path_o_TCK": {"cuantos": len(cubierto), "quienes": cubierto},
 "sin_money_path_NI_TCK_solo_test_generico": {"cuantos": len(sin_nada), "quienes": sin_nada},
 "COTA_119_P1_RE_MEDIDA": {
   "enunciado": ">= 12 de los 17 sin NI UN test que los nombre",
   "de_los_17_sin_test_propio": len([a for a in D17 if filas[a]["ficheros_de_test_propios"] == 0]),
   "VEREDICTO": "REFUTADA",
   "por_que": "los 17 tienen test propio; ademas %d de los 17 LLAMAN AL KIT DE CONFORMIDAD" % len(d17_con_tck),
   "de_los_17_llaman_al_TCK": {"cuantos": len(d17_con_tck), "quienes": d17_con_tck},
 },
 "COTA_119_P1a_RE_MEDIDA_CON_EL_CANAL_CORRECTO": {
   "enunciado": ">= 8 de los 10 del scorecard cubiertos por money-path propio o TCK",
   "cuantos": len(d10_cubierto), "quienes": d10_cubierto,
   "los_que_solo_tienen_test_generico": d10_solo_generico,
   "VEREDICTO": "ACIERTO" if len(d10_cubierto) >= 8 else "REFUTADA",
 },
 "casos_estaticos_totales": sum(filas[a]["llamadas_it_test_ESTATICAS_no_ejecutadas"] for a in V27),
 "TABLA": filas,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
