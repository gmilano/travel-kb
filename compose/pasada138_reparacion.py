#!/usr/bin/env python3
"""138-M3 -- LA REPARACION, no puntuada (su reparto estaba medido antes de sellar).
 - 34 FANTASMAS (hermano existe bajo la rama real y es BYTE-IDENTICO) -> BORRAR.
 - 31 UNICA COPIA -> RENOMBRAR a la rama real.
   🔴 Y la leccion de `138-P2`: renombrar AFIRMA que el cuerpo es el de esa rama, y en 9 de 31
   NO lo era. Para esos 9 se renombra Y SE SUSTITUYE el contenido por el que la rama real sirve
   de verdad, para que nombre y contenido digan lo mismo. Ninguno se renombra a ciegas.
"""
import hashlib, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUERPOS = sorted(d for d in os.listdir(os.path.join(ROOT, "compose"))
                 if re.match(r"pasada\d+_cuerpos$", d))
IDX = {}
for d in CUERPOS:
    for f in os.listdir(os.path.join(ROOT, "compose", d)):
        IDX.setdefault(f, []).append(os.path.join(ROOT, "compose", d, f))

ramas = json.load(open(os.path.join(ROOT, "compose", "pasada137_ramas.json")))
ren = json.load(open(os.path.join(ROOT, "compose", "pasada138_renombre.json")))
P3 = json.load(open(os.path.join(ROOT, "compose", "pasada138_ramas_propias.json")))
sha = lambda b: hashlib.sha256(b).hexdigest()
def fetch(u): return subprocess.run(["curl","-s","-m","30",u], capture_output=True).stdout
def code(u): return subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","-m","30",u],
                                   capture_output=True, text=True).stdout.strip()

# contenido distinto ANTES de tocar nada, para probar que no se pierde ninguno
antes = {sha(open(p, "rb").read()) for ps in IDX.values() for p in ps}

borrados, renombrados, sustituidos, problemas = [], [], [], []

# --- 1. los 34 fantasmas ---
for e in ramas["mal_archivados"]:
    orx = e["repo"].replace("/", "_")
    malo = "%s__%s__%s" % (orx, e["rama_archivada"], e["fichero"])
    bueno = "%s__%s__%s" % (orx, e["rama_real"], e["fichero"])
    if bueno in IDX and malo in IDX:
        a = sha(open(IDX[malo][0], "rb").read()); b = sha(open(IDX[bueno][0], "rb").read())
        if a != b:
            problemas.append({"caso": "fantasma NO identico", "malo": malo}); continue
        for p in IDX[malo]:
            os.remove(p)
        borrados.append({"borrado": malo, "hermano": bueno, "sha": a[:12]})

# --- 2. los 31 unica copia ---
veredicto = {(f["repo"], f["fichero"]): f for f in ren["filas"]}
for e in ren["filas"]:
    orx = e["repo"].replace("/", "_")
    malo = e["nombre_actual"]; bueno = e["nombre_nuevo"]
    if malo not in IDX:
        problemas.append({"caso": "no esta en disco", "malo": malo}); continue
    if bueno in IDX:
        problemas.append({"caso": "COLISION al renombrar", "malo": malo, "bueno": bueno}); continue
    v = e["veredicto"]
    destino_nombre, contenido = bueno, None
    if v == "DIFIERE":
        contenido = fetch("https://raw.githubusercontent.com/%s/%s/%s"
                          % (e["repo"], e["rama_real"], e["fichero"]))
        if not contenido:
            problemas.append({"caso": "refetch vacio", "malo": malo}); continue
    elif v == "NO EXISTE EN LA RAMA REAL":
        # 138-D4: la ausencia de un NOMBRE no es la ausencia de una CONCESION.
        # `138-P3` encontro `LICENSE-MIT` en la rama real de novu. Se renombra AL NOMBRE REAL.
        alt = next((h["fichero"] for f2 in P3["filas"] if f2["slug"] == e["repo"]
                    for h in f2["ficheros_en_su_rama"]), None)
        if not alt:
            problemas.append({"caso": "sin fichero alternativo en la rama real", "malo": malo}); continue
        destino_nombre = "%s__%s__%s" % (orx, e["rama_real"], alt)
        contenido = fetch("https://raw.githubusercontent.com/%s/%s/%s" % (e["repo"], e["rama_real"], alt))
        if not contenido:
            problemas.append({"caso": "refetch alternativo vacio", "malo": malo}); continue
    origen = IDX[malo][0]
    destino = os.path.join(os.path.dirname(origen), destino_nombre)
    if contenido is None:
        os.rename(origen, destino)
        renombrados.append({"de": malo, "a": destino_nombre, "contenido": "identico, intacto"})
    else:
        os.remove(origen)
        open(destino, "wb").write(contenido)
        sustituidos.append({"de": malo, "a": destino_nombre, "motivo": v,
                            "bytes_nuevos": len(contenido), "sha_nuevo": sha(contenido)[:12]})
    for p in IDX[malo][1:]:
        os.remove(p)
    IDX[destino_nombre] = [destino]

# --- recuento DESPUES ---
IDX2 = {}
for d in CUERPOS:
    pd = os.path.join(ROOT, "compose", d)
    if not os.path.isdir(pd): continue
    for f in os.listdir(pd):
        IDX2.setdefault(f, []).append(os.path.join(pd, f))
despues = {sha(open(p, "rb").read()) for ps in IDX2.values() for p in ps}
perdidos = antes - despues

out = {"borrados": len(borrados), "renombrados_intactos": len(renombrados),
       "renombrados_con_contenido_sustituido": len(sustituidos),
       "problemas": problemas,
       "nombres_antes": 405, "nombres_despues": len(IDX2),
       "ficheros_en_disco_despues": sum(len(v) for v in IDX2.values()),
       "contenidos_distintos_antes": len(antes), "contenidos_distintos_despues": len(despues),
       "contenidos_perdidos": len(perdidos),
       "detalle": {"borrados": borrados, "renombrados": renombrados, "sustituidos": sustituidos}}
json.dump(out, open(os.path.join(ROOT, "compose", "pasada138_reparacion.json"), "w"),
          ensure_ascii=False, indent=1)
for k in ("borrados","renombrados_intactos","renombrados_con_contenido_sustituido",
          "nombres_antes","nombres_despues","ficheros_en_disco_despues",
          "contenidos_distintos_antes","contenidos_distintos_despues","contenidos_perdidos"):
    print("%-42s %s" % (k, out[k]))
print("problemas:", len(problemas))
for p in problemas: print("  ", p)
print()
print("=== los que cambiaron de contenido al renombrar ===")
for s in sustituidos: print("  %-52s -> %-52s %s" % (s["de"][:52], s["a"][:52], s["motivo"]))
