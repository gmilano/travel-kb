#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUERTA de la pasada 106 (travel). SE CORRE ANTES DEL COMMIT DE CONTENIDO.

🔴 `104-D7`: `github.com/<slug>` devuelve **403 A TODO** => un 403 uniforme es firma de CANAL,
   no de repositorio. La existencia se comprueba por `raw.githubusercontent.com` y
   `gh api search/repositories`, que son por donde se leyo cada licencia publicada.
🔴 `104-D8`/`104-D9`: un chequeo que no distingue COMETER de DENUNCIAR marca cabeceras de
   tablas REALES y descripciones de formato dentro de `code spans`. Una cabecera solo es
   defecto si NO la siguen un separador `|---|` y al menos una fila de datos.
🔴 TODO CHEQUEO LLEVA CONTROL POSITIVO Y NEGATIVO, y los dos se leen ANTES de ningun veredicto
   (`104-D2`: tres aserciones negativas pasaron mientras el instrumento no leia NINGUN fichero).
"""
import re, os, sys, json, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
REGIONES = {"North America","EMEA","APAC","LATAM","Global"}
fallos, avisos = [], []

# ---------- 1. FRONTMATTER: existe, y `region` es del vocabulario CERRADO ----------
print("=== 1. FRONTMATTER (vocabulario CERRADO de 5 valores)")
for f in CONT:
    t = open(f, encoding="utf-8").read()
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m: fallos.append(f"{f}: SIN frontmatter"); print(f"  🔴 {f}: SIN frontmatter"); continue
    fm = dict(re.findall(r'^(\w+):\s*(.+)$', m.group(1), re.M))
    ok_r = fm.get("region") in REGIONES
    ok_i = fm.get("industry") == "travel"
    ok_u = bool(re.match(r'^\d{4}-\d{2}-\d{2}$', fm.get("updated","")))
    if not (ok_r and ok_i and ok_u): fallos.append(f"{f}: frontmatter {fm}")
    print(f"  {'✅' if ok_r and ok_i and ok_u else '🔴'} {f}: industry={fm.get('industry')} "
          f"region={fm.get('region')} updated={fm.get('updated')}")

# ---------- 2. CABECERA PUBLICADA COMO DATO (104-D8/D9, con sus dos controles) ------
print("\n=== 2. CABECERA PUBLICADA COMO DATO")
GENERICAS = r'^\|\s*(Nombre|Name|Repo|Repositorio|Licencia|License|Descripcion|Descripción|Agente|Plataforma)\s*\|'
def cabeceras_huerfanas(lineas):
    """Una cabecera generica SOLO es defecto si NO la siguen separador y >= 1 fila de datos."""
    out = []
    for i, l in enumerate(lineas):
        if not re.match(GENERICAS, l, re.I): continue
        sig  = lineas[i+1] if i+1 < len(lineas) else ""
        sig2 = lineas[i+2] if i+2 < len(lineas) else ""
        tiene_sep  = bool(re.match(r'^\|[\s:\-|]+\|\s*$', sig))
        tiene_fila = sig2.startswith("|") and not re.match(r'^\|[\s:\-|]+\|\s*$', sig2)
        if not (tiene_sep and tiene_fila): out.append((i+1, l[:70]))
    return out
# CONTROLES, leidos ANTES de cualquier veredicto sobre el contenido real
ctrl_pos = cabeceras_huerfanas(["| Nombre | Repo | Licencia |", "texto cualquiera"])
ctrl_neg = cabeceras_huerfanas(["| Nombre | Repo | Licencia |", "|---|---|---|",
                                "| x/y | https://github.com/x/y | MIT |"])
print(f"  CONTROL POSITIVO (cabecera suelta, DEBE dar 1): {len(ctrl_pos)} "
      f"{'✅' if len(ctrl_pos)==1 else '🔴'}")
print(f"  CONTROL NEGATIVO (tabla legitima, DEBE dar 0):  {len(ctrl_neg)} "
      f"{'✅' if len(ctrl_neg)==0 else '🔴'}")
if len(ctrl_pos) != 1 or len(ctrl_neg) != 0:
    sys.exit("🔴 ABORTA: los controles del chequeo 2 no pasan; su veredicto no es legible")
for f in CONT:
    h = cabeceras_huerfanas(open(f, encoding="utf-8").read().split("\n"))
    if h:
        for ln, txt in h: avisos.append(f"{f}:{ln} cabecera huerfana: {txt}")
        print(f"  ⚠️ {f}: {len(h)} cabecera(s) sin separador+fila")
    else: print(f"  ✅ {f}: 0")

# ---------- 3. EXISTENCIA de los slugs NUEVOS, por los canales que SI funcionan -----
print("\n=== 3. EXISTENCIA de los slugs publicados HOY por esta pasada")
base = subprocess.run(["git","show","HEAD:agents/top.md"], capture_output=True, text=True).stdout
nuevos = set()
for f in CONT:
    antes = subprocess.run(["git","show",f"HEAD:{f}"], capture_output=True, text=True).stdout
    ahora = open(f, encoding="utf-8").read()
    s_antes = set(re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', antes))
    s_ahora = set(re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', ahora))
    nuevos |= {s.rstrip('.,);:') for s in (s_ahora - s_antes)}
print(f"  slugs NUEVOS respecto de HEAD: {len(nuevos)}")
def existe(slug):
    """🔴 `105-D7`, cazado por el CONTROL NEGATIVO de esta misma puerta: `gh api
    search/repositories` con `q=repo:<inexistente>` sale con rc!=0, NO con una lista vacia.
    Tratar rc!=0 como `None` hacia que el control negativo devolviera `None` en vez de
    `False`, es decir: la puerta NO PODIA DECIR QUE ALGO NO EXISTE. Familia de `104-D3` y
    `89-D8` (la forma se comprueba, no se supone). ⇒ error y vacio caen los dos al
    FALLBACK de `raw`, que es el canal que de verdad decide."""
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True, timeout=90)
    if p.returncode == 0:
        try:
            d = json.loads(p.stdout)
            if d.get("items"): return True, f"{d['items'][0].get('stargazers_count')}★ (API)"
        except Exception: pass
    for rama in ("main","master"):
        c = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","--max-time","25",
                            f"https://raw.githubusercontent.com/{slug}/{rama}/README.md"],
                           capture_output=True, text=True).stdout.strip()
        if c == "200": return True, f"raw {rama} 200"
    return False, "API sin items y raw != 200 en main y master"
# CONTROLES del chequeo 3, antes de leer ningun veredicto (104-D7)
cp, dp = existe("motis-project/motis")              # positivo: esta KB lo publica desde pasadas
cn, dn = existe("gmilano/no-existe-ni-existira-106") # negativo: no debe existir
print(f"  CONTROL POSITIVO motis-project/motis -> {cp} ({dp}) {'✅' if cp else '🔴'}")
print(f"  CONTROL NEGATIVO inexistente        -> {cn} ({dn}) {'✅' if cn is False else '🔴'}")
if not cp or cn is not False:
    sys.exit("🔴 ABORTA: los controles del chequeo 3 no pasan (104-D7: un canal uniforme no mide)")
for s in sorted(nuevos):
    e, d = existe(s)
    if e is True: print(f"  ✅ {s} ({d})")
    elif e is None: avisos.append(f"{s}: canal no concluyente ({d})"); print(f"  ⚠️ {s}: {d}")
    else: fallos.append(f"{s}: NO EXISTE O ES PRIVADO ({d})"); print(f"  🔴 {s}: {d}")

# ---------- 4. que las cifras clave publicadas esten en los artefactos --------------
print("\n=== 4. TRAZABILIDAD: toda cifra de titular tiene artefacto que la respalda")
A = {"0,9412": "compose/pasada106_owner_auditado.json",
     "0,0299": "compose/pasada106_cc_filas.json",
     "11.357 B": "compose/pasada106_canal_resultado.json",
     "7.048 B": "compose/pasada106_cc.json",
     "c71d239df917": "compose/pasada106_canal_resultado.json",
     "58d1e17ffe51": "compose/pasada106_cc.json",
     "a2010f343487": "compose/pasada106_cc.json"}
for cifra, art in A.items():
    hay_art = os.path.exists(art)
    n = sum(open(f, encoding="utf-8").read().count(cifra) for f in CONT)
    print(f"  {'✅' if hay_art and n else '🔴'} «{cifra}»: {n} apariciones · artefacto {art} "
          f"{'presente' if hay_art else 'AUSENTE'}")
    if not (hay_art and n): fallos.append(f"cifra {cifra} sin respaldo")

print("\n" + "="*64)
print(f"FALLOS: {len(fallos)}")
for x in fallos: print(f"  🔴 {x}")
print(f"AVISOS: {len(avisos)}")
for x in avisos[:12]: print(f"  ⚠️ {x}")
json.dump({"fallos": fallos, "avisos": avisos, "slugs_nuevos": sorted(nuevos)},
          open("compose/pasada106_puerta.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n🔑 La puerta PASO, que no es lo mismo que DESCUBRIO (104-D9)." if not fallos
      else "\n🔴 LA PUERTA NO PASA: no se commitea contenido.")
sys.exit(1 if fallos else 0)
