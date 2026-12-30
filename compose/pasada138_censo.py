#!/usr/bin/env python3
"""pasada 138 (travel) -- CENSO PRE-SELLO. Denominadores, no resultados. CERO RED."""
import json, os, re, sys, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUERPOS = sorted(d for d in os.listdir(os.path.join(ROOT, "compose"))
                 if re.match(r"pasada\d+_cuerpos$", d))

def autotest():
    """Controles POSITIVOS y NEGATIVOS. 89-D2 de retail: una negacion sola puede
    pasar sin leer fichero alguno, asi que cada negativa va con una positiva."""
    ok = []
    # positivo: el corpus existe y tiene ficheros
    ok.append(("corpus_no_vacio", len(CUERPOS) > 0))
    # positivo: un nombre conocido parte en owner_repo__rama__fichero
    ok.append(("forma_nueva", bool(re.match(r"^(.+?)__([^_].*?)__(.+)$", "komoot_photon__master__README.md"))))
    # negativo CON positiva al lado: la convencion ANTIGUA no parte en la nueva
    ok.append(("forma_antigua_no_parte", not re.match(r"^(.+?)__([^_].*?)__(.+)$", "odoo_odoo_COPYRIGHT")))
    # positivo: slug.lower() colapsa el par real de esta KB
    ok.append(("lower_colapsa", "opentripplanner/opentripplanner" ==
               "OpenTripPlanner/OpenTripPlanner".lower() == "opentripplanner/OpenTripPlanner".lower()))
    # negativo: no colapsa dos repos distintos
    ok.append(("lower_no_colapsa_distintos", "a/b".lower() != "a/c".lower()))
    bad = [n for n, v in ok if not v]
    if bad:
        sys.exit("CONTROLES FALLIDOS: %s" % bad)
    return len(ok)

n_ctrl = autotest()

disco, nombres = 0, {}
for d in CUERPOS:
    p = os.path.join(ROOT, "compose", d)
    for f in os.listdir(p):
        disco += 1
        nombres.setdefault(f, []).append(d)

ramas = json.load(open(os.path.join(ROOT, "compose", "pasada137_ramas.json")))
mapa = ramas["ramas"]                      # slug -> rama por defecto REAL
mal = ramas["mal_archivados"]              # 65

# prefijos owner_repo tal como estan archivados
pref = set()
for n in nombres:
    m = re.match(r"^(.+?)__([^_].*?)__(.+)$", n)
    if m:
        pref.add(m.group(1))
prefijos = len(pref)

# slugs del mapa, normalizados
slugs_lower = {s.lower() for s in mapa}

# la particion de los 65 que la 137 declaro: 34 fantasma (hermano existe) / 31 unica copia
fantasma, unica = [], []
for e in mal:
    repo, archivada, real, fich = e["repo"], e["rama_archivada"], e["rama_real"], e["fichero"]
    owner_repo = repo.replace("/", "_")
    hermano = "%s__%s__%s" % (owner_repo, real, fich)
    (fantasma if hermano in nombres else unica).append(e | {"hermano": hermano})

# de los fantasma: ¿el hermano es byte-identico? (control de que borrar no pierde contenido)
def leer(nombre):
    d = nombres[nombre][0]
    with open(os.path.join(ROOT, "compose", d, nombre), "rb") as fh:
        return fh.read()

identicos, divergentes = 0, []
for e in fantasma:
    malo = "%s__%s__%s" % (e["repo"].replace("/", "_"), e["rama_archivada"], e["fichero"])
    if malo in nombres and e["hermano"] in nombres:
        a, b = hashlib.sha256(leer(malo)).hexdigest(), hashlib.sha256(leer(e["hermano"])).hexdigest()
        if a == b:
            identicos += 1
        else:
            divergentes.append({"malo": malo, "hermano": e["hermano"], "sha_malo": a[:12], "sha_hermano": b[:12]})

no_main_master = sorted(s for s, r in mapa.items() if r not in ("main", "master"))

# poblacion de 138-P1: los 11 cuerpos por DECLARACION DE README -> repos distintos
men = json.load(open(os.path.join(ROOT, "compose", "pasada137_mencion2.json")))
p1_cuerpos = [f for f in men["filas"] if f.get("celda_publicable") == "DECLARACION DE README"]
p1_repos = sorted({f["repo"] for f in p1_cuerpos})

out = {
    "controles_pasados": n_ctrl,
    "dirs": [[d, len(os.listdir(os.path.join(ROOT, "compose", d)))] for d in CUERPOS],
    "ficheros_en_disco": disco,
    "nombres_distintos": len(nombres),
    "prefijos_forma_nueva": prefijos,
    "nombres_sin_forma_nueva": sorted(n for n in nombres
                                      if not re.match(r"^(.+?)__([^_].*?)__(.+)$", n)),
    "slugs_mapa": len(mapa),
    "slugs_mapa_lower": len(slugs_lower),
    "mal_archivados": len(mal),
    "particion_137": {"fantasma_hermano_existe": len(fantasma), "unica_copia": len(unica)},
    "fantasma_byte_identicos": identicos,
    "fantasma_divergentes": divergentes,
    "no_main_ni_master": {"n": len(no_main_master), "repos": no_main_master},
    "p1_cuerpos": len(p1_cuerpos),
    "p1_repos": p1_repos,
    "p1_familia_publicada": {f["repo"]: f["familia"] for f in p1_cuerpos},
}
json.dump(out, open(os.path.join(ROOT, "compose", "pasada138_censo.json"), "w"),
          ensure_ascii=False, indent=1)
for k in ("controles_pasados","ficheros_en_disco","nombres_distintos","prefijos_forma_nueva",
          "slugs_mapa","slugs_mapa_lower","mal_archivados","particion_137",
          "fantasma_byte_identicos","p1_cuerpos"):
    print(k, "=", out[k])
print("fantasma_divergentes =", len(divergentes))
print("no_main_ni_master =", out["no_main_ni_master"]["n"])
print("p1_repos =", len(p1_repos), p1_repos)
