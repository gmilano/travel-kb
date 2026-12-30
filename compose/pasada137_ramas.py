#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-P4`: LA RAMA POR DEFECTO DE LOS 221 SLUGS, y los cuerpos archivados
bajo una rama que NO es la suya.

🔴 `owner_repo` NO se puede partir por el `_`: tanto el owner como el repo pueden llevarlo
(`0lucamarangon-qhse_green-claims-it`, `Matdata-eu_slides-telematics-xsd-source-issues`).
Partir por el primer `_` habria inventado slugs. El slug real se RECUPERA de las URL
`github.com/owner/repo` ya publicadas en los ocho ficheros, casando `owner/repo` -> `owner_repo`.
Lo que no se recupere se declara NO RESUELTO; no se adivina.
"""
import os, sys, json, glob, re, subprocess, collections
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
CONTENIDO = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
             "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*)/([\w.-]+?)(?=[)\]\s`,/#]|$)')

def slugs_publicados():
    out = set()
    for f in CONTENIDO:
        t = open(os.path.join(RAIZ, f), encoding="utf-8").read()
        for o, r in SLUG.findall(t):
            out.add("%s/%s" % (o, r.rstrip(".")))
    return out

def symref(slug):
    try:
        p = subprocess.run(["git", "ls-remote", "--symref",
                            "https://github.com/%s" % slug, "HEAD"],
                           capture_output=True, text=True, timeout=60)
        m = re.search(r'ref:\s+refs/heads/(\S+)\s+HEAD', p.stdout)
        if m: return slug, m.group(1), None
        return slug, None, (p.stderr.strip().splitlines() or ["sin ref"])[0][:70]
    except Exception as e:
        return slug, None, type(e).__name__

def main():
    idx = {}
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        for f in sorted(os.listdir(d)): idx.setdefault(f, os.path.join(d, f))
    # prefijo -> {rama -> [ficheros]}
    pref = collections.defaultdict(lambda: collections.defaultdict(list))
    for n in idx:
        m = re.match(r'^(.+?)__([^_]+(?:_[^_]+)*?)__(.+)$', n)
        if m: pref[m.group(1)][m.group(2)].append(m.group(3))
    print("prefijos con forma de rama: %d" % len(pref))

    pub = slugs_publicados()
    mapa, sin_mapa = {}, []
    for p in pref:
        cand = [s for s in pub if s.replace("/", "_") == p]
        if len(cand) == 1: mapa[p] = cand[0]
        else: sin_mapa.append((p, len(cand)))
    print("slugs recuperados de las URL publicadas: %d · NO resueltos: %d"
          % (len(mapa), len(sin_mapa)))
    for p, n in sin_mapa[:15]: print("   (sin slug) %-50s candidatos=%d" % (p[:50], n))
    print()

    print("=== `git ls-remote --symref` sobre %d slugs ===" % len(mapa))
    res = {}
    with ThreadPoolExecutor(max_workers=12) as ex:
        for slug, rama, err in ex.map(symref, sorted(mapa.values())):
            res[slug] = (rama, err)
    okn = sum(1 for r, e in res.values() if r)
    print("  resueltos: %d de %d · sin resolver: %d" % (okn, len(res), len(res) - okn))
    print("  reparto de ramas por defecto: %s"
          % collections.Counter(r for r, e in res.values() if r).most_common())
    print()

    # --------- cuerpos archivados bajo una rama que NO es la por defecto
    malos, buenos, indet = [], 0, []
    for p, ramas in sorted(pref.items()):
        slug = mapa.get(p)
        if not slug or not res.get(slug, (None,))[0]:
            indet.append(p); continue
        real = res[slug][0]
        for rama, fichs in sorted(ramas.items()):
            for f in sorted(fichs):
                if rama == real: buenos += 1
                else: malos.append({"repo": slug, "rama_archivada": rama,
                                    "rama_real": real, "fichero": f})
    print("=== CUERPOS MAL ARCHIVADOS ===")
    print("    PREDICCION SELLADA: 30 · MEDIDO: %d · bar [15, 60] -> %s"
          % (len(malos), "ACIERTO" if 15 <= len(malos) <= 60 else "REFUTADA"))
    print("    bien archivados: %d · indeterminados: %d" % (buenos, len(indet)))
    print("    slugs resueltos: %d de 221 (la bar exige >= 180)" % okn)
    print()
    porrepo = collections.defaultdict(list)
    for m in malos: porrepo[m["repo"]].append(m)
    print("  %-46s %-10s %-10s %s" % ("repo", "archivada", "real", "ficheros"))
    for r in sorted(porrepo):
        ms = porrepo[r]
        print("  %-46s %-10s %-10s %s" % (r[:46], ms[0]["rama_archivada"], ms[0]["rama_real"],
              ",".join(sorted({x["fichero"] for x in ms}))[:34]))
    json.dump({"prediccion": 30, "medido": len(malos), "resueltos": okn, "total": len(res),
               "sin_slug": sin_mapa, "indeterminados": indet,
               "ramas": {s: r for s, (r, e) in res.items()},
               "errores": {s: e for s, (r, e) in res.items() if e},
               "mal_archivados": malos},
              open(os.path.join(AQUI, "pasada137_ramas.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
