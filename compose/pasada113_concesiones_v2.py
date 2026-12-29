#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`113-D3` y `113-D4`: CORRECCION del lector, en un instrumento NUEVO (`108-D2`: no se reescribe
el clasificador sellado de la 111; se post-procesa su salida).

`113-D3` 🔴 EL BARRIDO DE 22 NOMBRES NO INCLUIA `COPYING.LESSER`. `marcplouhinec/opentravelmate`
  publica `COPYING` (texto GPL-3.0) **y** `COPYING.LESSER` (LGPL-3.0, 7651 B, HTTP 200). La
  concesion real es **LGPL-3.0**: el texto GPL es la base que la LGPL incorpora por referencia.
  El lector publico `GPL-3.0`. **Direccion RESTRICTIVA: el inverso exacto de `Patron 182`.**
  🔑 El barrido completo (no parar en el primer acierto) es NECESARIO y NO SUFICIENTE: el limite
  real es la LISTA DE NOMBRES.
`113-D4` 🔴 `MIT No Attribution` SE CLASIFICA COMO `MIT`. El titulo de
  `Price-Win/pricewin-skills-hub` dice literalmente *MIT No Attribution* (= MIT-0, MAS permisiva:
  sin obligacion de atribuir). **La API acerto (`MIT-0`) y mi lector de fichero fallo.**
  🔑 PRIMER caso en esta KB en que el campo `license` de la API GANA al lector de fichero. La
  lectura correcta de `Patron 166` no es "la API miente": es que los dos canales fallan en sitios
  DISTINTOS -- el fichero falla en la RESOLUCION DE TITULO, la API en los repos sin match.
"""
import concurrent.futures as cf, json, os, re, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = json.load(open("compose/pasada113_concesiones.json", encoding="utf-8"))
EXTRA = ["COPYING.LESSER","COPYING.LIB","LICENSE.LESSER","COPYING.lesser","LGPL-LICENSE",
         "LICENSE-LGPL","COPYING-LESSER"]
RAMAS = ["main","master"]

def pide(args):
    slug, rama, nombre = args
    try:
        p = subprocess.run(["curl","-s","-w","\n%{http_code}",
                            f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"],
                           capture_output=True, text=True, timeout=45)
    except subprocess.TimeoutExpired: return slug, nombre, rama, "", "timeout"
    pr = p.stdout.rsplit("\n", 1); cod = pr[-1].strip() if len(pr) > 1 else ""
    return slug, nombre, rama, (pr[0] if cod == "200" else ""), cod

slugs = [r["slug"] for r in C["lecturas"]]
tareas = [(s, ra, n) for s in slugs for ra in RAMAS for n in EXTRA]
print(f"=== `113-D3`: re-barrido de {len(slugs)} repos x {len(EXTRA)} nombres LESSER x {len(RAMAS)} "
      f"ramas = {len(tareas)} rutas que el barrido de 44 NO cubria")
lesser = {}
with cf.ThreadPoolExecutor(max_workers=24) as ex:
    for slug, nombre, rama, txt, cod in ex.map(pide, tareas):
        if cod == "200" and txt.strip():
            lesser.setdefault(slug, []).append({"ruta": f"{rama}/{nombre}", "bytes": len(txt),
                                                "titulo": txt.strip().splitlines()[0].strip()[:70]})
print(f"    hallados en {len(lesser)} repositorios:")
for s, v in lesser.items():
    for f in v: print(f"    🔴 {s}  {f['ruta']}  ({f['bytes']} B)  titulo: {f['titulo']!r}")

RX_NOATTR = re.compile(r'\bMIT\s+No\s+Attribution\b|\bNo\s+Attribution\s+License\b', re.I)
print(f"\n=== `113-D4`: resolucion de titulo para la variante SIN ATRIBUCION")
noattr = {}
tar2 = [(r["slug"], f["ruta"].split("/")[0], f["ruta"].split("/",1)[1])
        for r in C["lecturas"] for f in r["ficheros"] if r["concesion"].startswith("MIT")]
with cf.ThreadPoolExecutor(max_workers=12) as ex:
    for slug, nombre, rama, txt, cod in ex.map(pide, [(s, ra, n) for s, ra, n in tar2]):
        if cod == "200" and RX_NOATTR.search(txt[:400]):
            noattr[slug] = txt.strip().splitlines()[0].strip()[:70]
for s, t in noattr.items(): print(f"    🔴 {s}: titulo {t!r} => MIT-0, no MIT (MAS permisiva)")
if not noattr: print("    ninguno")

corr = []
for r in C["lecturas"]:
    s, antes = r["slug"], r["concesion"]
    nueva = antes
    motivo = None
    if s in lesser and antes.startswith("GPL"):
        nueva = "LGPL-3.0"; motivo = "113-D3: COPYING.LESSER presente => la concesion es LGPL, no GPL"
    if s in noattr:
        nueva = "MIT-0"; motivo = "113-D4: el titulo dice `MIT No Attribution` => MIT-0, no MIT"
    if nueva != antes:
        corr.append({"slug": s, "antes": antes, "despues": nueva, "motivo": motivo,
                     "api": r["lic_api"],
                     "direccion": "RESTRICTIVA (mi lector era mas severo que la verdad)"})
print(f"\n=== CORRECCIONES APLICADAS: {len(corr)}")
for c in corr:
    print(f"    {c['slug']}: {c['antes']} -> {c['despues']}  (API decia {c['api']})  [{c['direccion']}]")
print(f"\n🔑 Las {len(corr)} van en la MISMA direccion: mi lector de fichero publico una concesion MAS")
print(f"   RESTRICTIVA que la real, y en las dos la API estaba MAS CERCA. La 112 midio el error")
print(f"   opuesto (`Patron 182`, permisivo). **El lector de fichero no es un canal mejor: es un")
print(f"   canal DISTINTO, y esta pasada mide por fin su direccion de fallo.**")
json.dump({"113-D3_lesser": lesser, "113-D4_no_attribution": noattr, "correcciones": corr,
  "nombres_extra_barridos": EXTRA, "rutas_extra": len(tareas),
  "leccion": "el barrido completo es NECESARIO y NO SUFICIENTE: el limite es la lista de nombres"},
 open("compose/pasada113_concesiones_v2.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
