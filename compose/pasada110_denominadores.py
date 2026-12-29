#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`110-P4` -- UN DENOMINADOR CADUCA SEGUN QUE LO RESPALDA. CERO RED.

Nominacion 4 de la 109. Hipotesis sellada: **no caducan todos, caducan los que cuentan el
CORPUS**. Un denominador respaldado por un ARTEFACTO congelado no puede moverse; uno respaldado
por los ocho ficheros de contenido se mueve cada vez que una pasada escribe.

🔴 `109-D2`: los denominadores se casan por NOMBRE, nunca por posicion.
🔴 Obligacion 116: cada uno se re-deriva con SU FILTRO.
"""
import os, re, sys, json, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def git(*a):
    return subprocess.run(["git"] + list(a), capture_output=True, text=True).stdout

# ---- EL FILTRO del denominador de CORPUS: EXTRAIDO, NO RE-ESCRITO ------------------------
# 🔴 `110-D5`, impreso por el CONTROL (2) antes de publicar cifra alguna: mi primer filtro,
#    escrito de memoria a partir del NOMBRE "celdas con bytes Y familia", dio **1.462** donde la
#    109 publico **1.712**. Habria publicado `110-P4b` como ACIERTO ("el corpus se movio") cuando
#    lo que diferia era MI FILTRO. Es `109-D5` y `89-D5` otra vez: un instrumento mas estrecho
#    que la regla que dice medir. Lo que fallaba: el separador de millares de esta KB es PUNTO,
#    NBSP **y ESPACIO** (`107-D2`), `RX_BYTES` admite ademas enteros desnudos de 3-6 digitos, y
#    `FAM` tiene 15 familias concretas (con OSL-3.0, ODbL, AFL-3.0) y NO las que yo supuse.
# ✅ Lo que se hace, y es el patron que `pasada109_capas_lib.py` ya establecio en esta KB: se
#    EXTRAEN por `ast` los nodos `CONTENIDO`, `SEP`, `RX_BYTES`, `FAM`, `familias_en` y `nb` del
#    propio `pasada108_locus7.py`. La identidad con el filtro de la 108 queda garantizada POR
#    CONSTRUCCION, no por disciplina.
import ast
_FUENTE = "compose/pasada108_locus7.py"
_QUIERO = {"CONTENIDO", "SEP", "RX_BYTES", "RX_URL", "FAM", "familias_en", "nb"}
def _cargar_filtro():
    src = open(_FUENTE, encoding="utf-8").read()
    arbol = ast.parse(src)
    nodos, vistos = [], set()
    for n in arbol.body:
        nom = (n.targets[0].id if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
               else n.name if isinstance(n, ast.FunctionDef) else None)
        if nom in _QUIERO: nodos.append(n); vistos.add(nom)
    faltan = _QUIERO - vistos
    if faltan: sys.exit(f"🔴 ABORTA: no se hallaron en {_FUENTE}: {sorted(faltan)}")
    ns = {"re": re, "json": json, "os": os}
    exec(compile(ast.Module(body=nodos, type_ignores=[]), _FUENTE, "exec"), ns)
    return ns, len(arbol.body), len(nodos)
_NS, _NT, _NU = _cargar_filtro()
CONTENIDO, RX_BYTES, familias_en = _NS["CONTENIDO"], _NS["RX_BYTES"], _NS["familias_en"]
print(f"=== FILTRO extraido por `ast` de {_FUENTE}: {_NU} nodos de {_NT} de nivel superior; "
      f"{len(_NS['FAM'])} familias")

def celdas_bytes_y_familia(lector):
    """EXACTAMENTE el bucle de `pasada108_locus7.py`: solo la CELDA, nunca la linea (`106-D6`)."""
    n = 0
    for f in CONTENIDO:
        t = lector(f)
        if t is None: continue
        for l in t.split("\n"):
            if not l.strip().startswith("|"): continue
            for celda in [c.strip() for c in l.strip().strip("|").split("|")]:
                if RX_BYTES.search(celda) and familias_en(celda): n += 1
    return n

def lector_de(sha):
    def leer(f):
        p = subprocess.run(["git", "show", f"{sha}:{f}"], capture_output=True, text=True)
        return p.stdout if p.returncode == 0 else None
    return leer

# ---- (1) `110-P4a`: los CINCO denominadores de ARTEFACTO -----------------------------------
print("=== (1) `110-P4a` -- los 5 denominadores con respaldo ARTEFACTO, re-derivados en HEAD")
censo = json.load(open("compose/pasada109_censo_cotas.json", encoding="utf-8"))
cn = json.load(open("compose/pasada109_clase_negativa.json", encoding="utf-8"))
oro = json.load(open("compose/pasada108_oro_ciego.json", encoding="utf-8"))
if isinstance(oro, dict): oro = oro.get("filas") or oro.get("oro") or list(oro.values())[0]
ART = [
 ("cotas de FILA de las 104-108", 18,
  len([i for i, v in censo["ids_censados"].items() if v.get("es_fila") and v.get("es_tasa")]),
  "es_fila AND es_tasa (🔴 `110-D1`: NO `es_fila` solo, que da 78)"),
 ("ids sellados en las 100-108", 131, len(censo["ids_censados"]), "todo id censado"),
 ("negativos de `SIRI-29`", 29, len([e for e in cn["etiquetas"] if not e["oro"]]), "oro == False"),
 ("estrato DIFICIL de `SIRI-29`", 11, cn["gate_134_dificiles"], "comparte >= 1 token con VOCAB_PLANO"),
 ("positivos del oro ciego", 55, len([o for o in oro if "api-evangelist/" not in (o.get("slug") or "")]),
  "slug sin `api-evangelist/`"),
]
difieren_art = []
for nombre, sellado, rederivado, filtro in ART:
    ok = sellado == rederivado
    if not ok: difieren_art.append(nombre)
    print(f"  {'✅' if ok else '🔴'} {nombre:<32} sellado {sellado:>5}  re-derivado {rederivado:>5}"
          f"   filtro: {filtro}")
P4a = len(difieren_art) == 0
print(f"  => `110-P4a`  difieren {len(difieren_art)} de 5  bar = EXACTAMENTE 0  -> "
      f"{'✅ ACIERTO' if P4a else '🔴 REFUTADA: ' + str(difieren_art)}")

# ---- (2) CONTROL del filtro de CORPUS: se valida contra la TRAZA, no contra una cifra ----
# 🔴 Primero valide el filtro contra UNA cifra ("1.712 en HEAD") y fallo. La leccion de `110-D5`
#    tiene SEGUNDA mitad: un control de UN PUNTO no distingue "mi filtro esta mal" de "la
#    etiqueta de la cifra esta mal". El control correcto es la TRAZA DE DOS PUNTOS que la propia
#    109 publico: 1.710 en el commit del SELLO de la 108 y 1.712 en el de su CONTENIDO.
print("\n=== (2) CONTROL del filtro de CORPUS contra la TRAZA publicada por la 109 (`89-D2`)")
SHA_108_SELLO, SHA_108_CONT = "e1a28bd", "be71374"
t1 = celdas_bytes_y_familia(lector_de(SHA_108_SELLO))
t2 = celdas_bytes_y_familia(lector_de(SHA_108_CONT))
print(f"    {SHA_108_SELLO} (sello de la 108)     -> {t1}   (la 109 publico 1710)  "
      f"{'✅' if t1 == 1710 else '🔴'}")
print(f"    {SHA_108_CONT} (contenido de la 108) -> {t2}   (la 109 publico 1712)  "
      f"{'✅' if t2 == 1712 else '🔴'}")
if (t1, t2) != (1710, 1712):
    sys.exit("🔴 ABORTA (`110-D5`): el filtro no reproduce la traza de dos puntos de la 109. "
             "Nada medido con el vale.")
print("    ✅ EL FILTRO ES EL DE LA 108/109, verificado en DOS puntos independientes")

# ---- (3) `110-P4b`: donde esta de verdad el 1.712, y donde estaba el HEAD de la 109 -------
print("\n=== (3) `110-P4b` -- el denominador de CORPUS re-derivado commit a commit")
SHA_109_SELLO, SHA_109_CONT = "dd73ef6", "6a6b94e"
sha109 = git("rev-list", "-1", "--grep=^marcador: pasada 109", "--extended-regexp", "HEAD").strip()
traza = [("sello de la 108", SHA_108_SELLO, t1), ("contenido de la 108", SHA_108_CONT, t2),
         ("sello de la 109", SHA_109_SELLO, celdas_bytes_y_familia(lector_de(SHA_109_SELLO))),
         ("contenido de la 109", SHA_109_CONT, celdas_bytes_y_familia(lector_de(SHA_109_CONT))),
         ("marcador de la 109", sha109[:7], celdas_bytes_y_familia(lector_de(sha109))),
         ("HEAD (sello de la 110)", "HEAD", celdas_bytes_y_familia(lambda f: open(f, encoding="utf-8").read()))]
for lab, sha, n in traza: print(f"    {lab:<24} {sha:<9} -> {n}")
n_head = traza[-1][2]
n_sello_109 = traza[2][2]
print(f"\n    🔑 LA 109 PUBLICO «HEAD -> 1712» Y 1.712 ES EL VALOR EN EL COMMIT DE SU *SELLO*")
print(f"       ({SHA_109_SELLO}), no en su HEAD real. Su propio contenido ({SHA_109_CONT}) ya")
print(f"       habia movido el corpus a {traza[3][2]}. 🔴 **La 109 cometio EXACTAMENTE el error que")
print(f"       diagnostico en la 108**, y lo cometio en el parrafo donde lo diagnosticaba.")
P4b = n_head != 1712
print(f"\n  => `110-P4b`  sellado 1712 vs HEAD {n_head}  bar = DIFIERE  -> "
      f"{'✅ ACIERTO' if P4b else '🔴 REFUTADA: sigue siendo 1.712'}  "
      f"(delta {n_head - 1712:+d} celdas, publicadas por la 109)")

# ---- (4) `110-P4c`/`110-P4d`: las pasadas 100-108, sello vs contenido ---------------------
print("\n=== (4) `110-P4c`/`110-P4d` -- sello vs contenido, pasada a pasada")
print(f"    {'pasada':<8} {'sello':<11} {'contenido':<11} {'celdas@sello':<13} {'celdas@contenido':<17} cambio")
filas, cambios = [], []
for n in range(100, 109):
    # 🔴 `110-D6`: los mensajes de commit de esta KB NO son uniformes --
    # `sello: sobre de predicciones de la pasada N`, `sello: sobre de predicciones pasada N` y
    # `sello: pasada N` conviven, igual que `ingest: travel KB pasada N` e `ingest: travel
    # pasada N`. Un solo patron encontraba 0 de 9 y el resultado parecia "no hay historia".
    # Y la 106 tiene DOS commits de contenido: se toma el ULTIMO, que es el que deja el corpus.
    sha_sello = git("rev-list", "-1", f"--grep=^sello:.*pasada {n}$", "--extended-regexp", "HEAD").strip() \
             or git("rev-list", "-1", f"--grep=^sello:.*pasada {n}[^0-9]", "--extended-regexp", "HEAD").strip()
    sha_cont = git("rev-list", "-1", f"--grep=^ingest:.*pasada {n}[^0-9]", "--extended-regexp", "HEAD").strip() \
            or git("rev-list", "-1", f"--grep=^ingest:.*pasada {n}$", "--extended-regexp", "HEAD").strip()
    if not sha_sello or not sha_cont:
        print(f"    {n:<8} {'🔴 sello no hallado' if not sha_sello else sha_sello[:9]:<11} "
              f"{'🔴 contenido no hallado' if not sha_cont else sha_cont[:9]:<11} -- NO MEDIBLE")
        filas.append({"pasada": n, "sello": sha_sello or None, "contenido": sha_cont or None,
                      "medible": False}); continue
    a = celdas_bytes_y_familia(lector_de(sha_sello))
    b = celdas_bytes_y_familia(lector_de(sha_cont))
    cam = b - a
    if cam: cambios.append((n, cam))
    filas.append({"pasada": n, "sello": sha_sello, "contenido": sha_cont,
                  "medible": True, "celdas_sello": a, "celdas_contenido": b, "cambio": cam})
    print(f"    {n:<8} {sha_sello[:9]:<11} {sha_cont[:9]:<11} {a:<13} {b:<17} "
          f"{'sin cambio' if not cam else ('+' if cam > 0 else '') + str(cam)}")

medibles = [f for f in filas if f["medible"]]
P4c = len(cambios) >= 3
P4d = all(c > 0 for _, c in cambios) if cambios else None
print(f"\n  => `110-P4c`  pasadas con cambio: {len(cambios)} de {len(medibles)} medibles "
      f"(de 9)  bar >= 3  -> {'✅ ACIERTO' if P4c else '🔴 REFUTADA'}")
print(f"  => `110-P4d`  todos los cambios son AUMENTO: "
      f"{'✅ ACIERTO' if P4d else ('🔴 REFUTADA: hay disminuciones ' + str([c for c in cambios if c[1] < 0])) if cambios else '⚠️ sin casos'}")

json.dump({"110-P4a": {"artefacto": [{"nombre": n, "sellado": s, "rederivado": r, "filtro": f,
                                      "cuadra": s == r} for n, s, r, f in ART],
                       "difieren": difieren_art, "bar": 0,
                       "veredicto": "ACIERTO" if P4a else "REFUTADA"},
           "control_filtro_corpus": {"traza_dos_puntos": {"108_sello": t1, "108_contenido": t2},
                                     "esperado": [1710, 1712], "reproduce": (t1, t2) == (1710, 1712),
                                     "procedencia_filtro": f"ast de {_FUENTE}: {_NU}/{_NT} nodos"},
           "traza_corpus": [{"hito": l, "sha": sh, "celdas": n} for l, sh, n in traza],
           "110-D5b_la_109_publico_el_valor_de_su_sello": {"sello_109": n_sello_109,
               "contenido_109": traza[3][2], "etiqueta_publicada": "HEAD", "real_en_HEAD": n_head},
           "110-P4b": {"sellado": 1712, "rederivado_HEAD": n_head,
                       "veredicto": "ACIERTO" if P4b else "REFUTADA"},
           "110-P4c": {"cambios": len(cambios), "medibles": len(medibles), "de": 9, "bar": 3,
                       "veredicto": "ACIERTO" if P4c else "REFUTADA",
                       "lista": [{"pasada": p, "cambio": c} for p, c in cambios]},
           "110-P4d": {"todos_aumento": P4d,
                       "veredicto": ("ACIERTO" if P4d else "REFUTADA") if cambios else "SIN CASOS"},
           "filas": filas},
          open("compose/pasada110_denominadores.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada110_denominadores.json")
