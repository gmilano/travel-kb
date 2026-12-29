#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido #42 -- pasada 102 (travel). Obligacion 114.

EL ID SE DERIVA EN CODIGO, NO SE LEE DEL CAMPO DE FLOTA. `rotation.json` dice
`travel: 23`; el maximo LEIDO EN LOS FICHEROS es #41. Se publica desde
max(23, 41) + 1 = #42. **Decimocuarta pasada de flota en que el campo miente, y
siempre POR DEBAJO.**

AGUJAS (obligacion 114: el canal que produce es el nombre acunyado de un artefacto
que YA SE TIENE). Esta pasada mide la LEY DEL ACRONIMO **en castellano**, que es
exactamente donde la nominacion 2 va a buscar:
   `valor_declarado`  -- nombre propio largo y compuesto, y es LITERALMENTE la
                         funcion que esta pasada arregla (`102-M1`)
   `reservas`         -- palabra comun corta y castellana, y es LITERALMENTE una
                         de las seis consultas de la nominacion 2
🔑 La segunda aguja no es decorativa: **mide el ruido de la nominacion 2 ANTES de
   correrla**, que es lo que permite leer su resultado sin confundir vacio con ruido.
🔴 Prediccion PROHIBIDA: la sonda se EJECUTA, no se predice.

🔴 `100-D5` / `Patron 136` APLICADO: se imprimen tambien los NO, con su descripcion,
   para que el descarte sea auditable en vez de silencioso.
"""
import subprocess, json, re, os, sys

AGUJAS = ["valor_declarado", "reservas"]
DOMINIO = ["travel","tourism","hotel","flight","airline","booking","itinerary","trip",
           "gtfs","transit","airport","hospitality","viaje","turismo","vuelo","reserva",
           "alojamiento","hoteler","aerolinea","pms","ota","gds","ndc","rail","ferry"]
PASADA = 102
RE_VIVA = [re.compile(r'^#{2,4}[^\n]{0,80}?Serie de ruido\s*`?#(\d{1,3})', re.M),
           re.compile(r'^>\s*\*\*Serie de ruido\s*`?#(\d{1,3})', re.M)]

def maximo_leido(verboso=False):
    mx, vistos = 0, []
    for r, d, fs in os.walk("."):
        if ".git" in r.split(os.sep): continue
        for x in sorted(fs):
            if not x.endswith(".md"): continue
            try: t = open(os.path.join(r, x), encoding="utf-8").read()
            except Exception: continue
            for rx in RE_VIVA:
                for m in rx.finditer(t):
                    n = int(m.group(1)); vistos.append(n)
                    if n <= PASADA: mx = max(mx, n)
                    elif verboso: print(f"    descartado #{n} (> pasada {PASADA}) en {x}")
    if verboso: print(f"    rotulos VIVOS hallados: {sorted(set(vistos))}")
    return mx

def busca(aguja):
    cmd = ["gh","api","-X","GET","search/repositories",
           "-f",f"q={aguja}","-f","per_page=30","-f","page=1"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"    🔴 fallo de la API en `{aguja}`: {r.stderr.strip()[:140]}")
        return [], None
    try: d = json.loads(r.stdout)
    except Exception: return [], None
    if not isinstance(d, dict) or "items" not in d:     # `89-D8`: chequeo de FORMA
        print(f"    🔴 respuesta sin `items` en `{aguja}`: {str(d)[:120]}")
        return [], None
    return (d.get("items") or []), d.get("total_count")

def pertenece(slug, desc):
    s = (slug or "").lower()
    if any(a in s for a in DOMINIO): return "FUERTE"
    pal = set(re.findall(r'[a-z]+', (desc or "").lower()))
    if any(a in pal for a in DOMINIO): return "DEBIL"
    return "NO"

if __name__ == "__main__":
    campo = 23
    mx = maximo_leido(verboso=True)
    serie = max(campo, mx) + 1
    print(f"SERIE DE RUIDO: campo de flota={campo} · maximo LEIDO=#{mx} ⇒ se publica #{serie}")
    print(f"  🔴 el campo va {mx-campo} ids POR DEBAJO (decimocuarta pasada de flota)"
          if mx > campo else "  📌 el campo NO mintio esta vez")
    res = {"serie": serie, "campo_flota": campo, "maximo_leido": mx, "agujas": {}}
    for a in AGUJAS:
        items, tc = busca(a)
        cl = {"FUERTE": [], "DEBIL": [], "NO": []}
        for i in items:
            cl[pertenece(i["full_name"], i.get("description"))].append(
                (i["full_name"], (i.get("description") or "")[:100],
                 i.get("stargazers_count"), (i.get("license") or {}).get("spdx_id")))
        res["agujas"][a] = {"total_count": tc, "pagina": len(items),
                            "fuertes": cl["FUERTE"], "debiles": cl["DEBIL"],
                            "descartados": cl["NO"]}
        print(f"\n  aguja `{a}`: total_count={tc} · pagina={len(items)}"
              f" · FUERTES={len(cl['FUERTE'])} · DEBILES={len(cl['DEBIL'])}"
              f" · descartados={len(cl['NO'])}")
        for n, ds, st, lic in cl["FUERTE"]: print(f"     FUERTE {n} [{st}*, {lic}] :: {ds}")
        for n, ds, st, lic in cl["DEBIL"]:  print(f"     debil  {n} [{st}*, {lic}] :: {ds}")
        print(f"     --- descartados (auditable, `100-D5`): ---")
        for n, ds, st, lic in cl["NO"][:12]: print(f"     NO     {n} [{st}*] :: {ds[:70]}")
    json.dump(res, open("compose/pasada102_ruido_resultado.json","w"),
              indent=1, ensure_ascii=False)
    print("\n  escrito compose/pasada102_ruido_resultado.json")
