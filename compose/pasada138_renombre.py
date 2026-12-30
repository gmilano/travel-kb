#!/usr/bin/env python3
"""138-P2 -- de los 31 cuerpos «unica copia mal nombrada», cuantos son BYTE-IDENTICOS al mismo
fichero traido de la rama por defecto REAL. Predicho y sellado: 28 de 31. ACIERTO en [24,31].

Por que importa: renombrar `__master__` a `__main__` AFIRMA que el cuerpo es el de `main`.
Patron 281: el alias de `raw` devuelve 200 para una rama que no existe, asi que el fetch
original NO prueba nada. Si el byte no coincide, renombrar FABRICA una afirmacion.
"""
import hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUERPOS = sorted(d for d in os.listdir(os.path.join(ROOT, "compose"))
                 if re.match(r"pasada\d+_cuerpos$", d))
IDX = {}
for d in CUERPOS:
    for f in os.listdir(os.path.join(ROOT, "compose", d)):
        IDX.setdefault(f, os.path.join(ROOT, "compose", d, f))

censo = json.load(open(os.path.join(ROOT, "compose", "pasada138_censo.json")))
ramas = json.load(open(os.path.join(ROOT, "compose", "pasada137_ramas.json")))
mal = ramas["mal_archivados"]

def sha(b):
    return hashlib.sha256(b).hexdigest()

def fetch(u):
    r = subprocess.run(["curl", "-s", "-m", "30", u], capture_output=True)
    return r.stdout

def code(u):
    return subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","-m","30",u],
                          capture_output=True, text=True).stdout.strip()

def autotest():
    ok = []
    # POSITIVO: traer un fichero conocido dos veces da el mismo sha
    a = sha(fetch("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING"))
    b = sha(fetch("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING"))
    ok.append(("pos_sha_estable", a == b and len(a) == 64))
    # POSITIVO: el cuerpo traido no esta vacio
    ok.append(("pos_no_vacio", len(fetch("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING")) > 500))
    # NEGATIVO con positiva al lado: dos ficheros distintos NO dan el mismo sha
    c = sha(fetch("https://raw.githubusercontent.com/valhalla/valhalla/master/README.md"))
    ok.append(("neg_sha_distinto", a != c))
    # 138-D1: NUNCA -sI. Control de que el canal de codigo distingue 404 de 200.
    ok.append(("pos_codigo_200", code("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING") == "200"))
    ok.append(("neg_codigo_404", code("https://raw.githubusercontent.com/valhalla/valhalla/master/NOPE_XYZ") == "404"))
    bad = [n for n, v in ok if not v]
    if bad:
        sys.exit("CONTROLES FALLIDOS: %s" % bad)
    return ok

ctrl = autotest()
print("controles:", [n for n, v in ctrl], "TODOS PASAN")

# los 31 «unica copia»: el hermano bajo la rama real NO existe en el corpus
unica = []
for e in mal:
    owner_repo = e["repo"].replace("/", "_")
    hermano = "%s__%s__%s" % (owner_repo, e["rama_real"], e["fichero"])
    if hermano not in IDX:
        unica.append(e | {"nombre_actual": "%s__%s__%s" % (owner_repo, e["rama_archivada"], e["fichero"]),
                          "nombre_nuevo": hermano})
print("poblacion «unica copia»:", len(unica))

ident, difer, ausente, roto = [], [], [], []
for e in unica:
    n = e["nombre_actual"]
    if n not in IDX:
        roto.append(e); continue
    local = open(IDX[n], "rb").read()
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (e["repo"], e["rama_real"], e["fichero"])
    c = code(url)
    e["http_rama_real"] = c
    if c != "200":
        e["veredicto"] = "NO EXISTE EN LA RAMA REAL"
        ausente.append(e); continue
    remoto = fetch(url)
    e["sha_local"], e["sha_remoto"] = sha(local)[:16], sha(remoto)[:16]
    e["bytes_local"], e["bytes_remoto"] = len(local), len(remoto)
    if e["sha_local"] == e["sha_remoto"]:
        e["veredicto"] = "IDENTICO"; ident.append(e)
    else:
        e["veredicto"] = "DIFIERE"; difer.append(e)

for e in unica:
    print("%-62s %-12s %s" % (e["repo"], e["rama_real"], e.get("veredicto", "??")))

out = {"prediccion": 28, "bar": "[24,31] ACIERTO",
       "poblacion": len(unica), "identicos": len(ident), "difieren": len(difer),
       "ausentes_en_rama_real": len(ausente), "sin_fichero_local": len(roto),
       "controles": [[n, v] for n, v in ctrl], "filas": unica}
json.dump(out, open(os.path.join(ROOT, "compose", "pasada138_renombre.json"), "w"),
          ensure_ascii=False, indent=1)
print()
print("IDENTICOS:", len(ident), "| DIFIEREN:", len(difer),
      "| AUSENTES en la rama real:", len(ausente), "| sin fichero local:", len(roto))
print("MEDIDO:", len(ident), "de", len(unica), "  (predicho 28, bar [24,31])")
