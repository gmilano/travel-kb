#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido #41 -- pasada 101 (travel). Obligacion 114.

EL ID SE DERIVA EN CODIGO, NO SE LEE DEL CAMPO DE FLOTA. `rotation.json` dice
`travel: 23`; el maximo LEIDO EN LOS FICHEROS es #40. Se publica desde
max(23, 40) + 1 = #41. **Decimotercera pasada de flota en que el campo miente,
y siempre POR DEBAJO.**

AGUJAS: continua la LEY DEL ACRONIMO y la mide sobre el plano de ESTA pasada,
que es la EDICION DE CELDAS POR CONTENIDO:
   `license-expression`  -- nombre propio largo y compuesto, y es exactamente el
                            objeto que esta pasada escribe en 78 celdas
   `cell`                -- palabra comun corta, y es literalmente la UNIDAD de
                            conteo que el sobre declara (obligacion 119)
🔑 Prediccion PROHIBIDA: la sonda heredada se EJECUTA, no se predice.

🔴 `100-D5` / `Patron 136` APLICADO: la 100 midio que `pertenece()` descarta
   back-offices de agencia reales porque no llevan palabra de dominio en el slug.
   Esta pasada **imprime tambien los NO**, con su descripcion, para que el
   descarte sea auditable en vez de silencioso.
"""
import subprocess, json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

AGUJAS = ["license-expression", "cell"]
DOMINIO = ["travel","tourism","hotel","flight","airline","booking","itinerary","trip",
           "gtfs","transit","airport","hospitality","viaje","turismo","vuelo","reserva",
           "alojamiento","hoteler","aerolinea","pms","ota","gds","ndc","rail","ferry"]
PASADA = 101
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
    print(f"  🔴 el campo va {mx-campo} ids POR DEBAJO (decimotercera pasada de flota)"
          if mx > campo else "  📌 el campo NO mintio esta vez")
    res = {"serie": serie, "campo_flota": campo, "maximo_leido": mx, "agujas": {}}
    for a in AGUJAS:
        items, tc = busca(a)
        cl = {"FUERTE": [], "DEBIL": [], "NO": []}
        for i in items:
            cl[pertenece(i["full_name"], i.get("description"))].append(
                (i["full_name"], (i.get("description") or "")[:100]))
        res["agujas"][a] = {"total_count": tc, "pagina": len(items),
                            "fuertes": cl["FUERTE"], "debiles": cl["DEBIL"],
                            "descartados": cl["NO"]}
        print(f"\n  aguja `{a}`: total_count={tc} · pagina={len(items)}"
              f" · FUERTES={len(cl['FUERTE'])} · DEBILES={len(cl['DEBIL'])}"
              f" · descartados={len(cl['NO'])}")
        for n, ds in cl["FUERTE"]: print(f"     FUERTE {n} :: {ds}")
        for n, ds in cl["DEBIL"]:  print(f"     debil  {n} :: {ds}")
    json.dump(res, open("compose/pasada101_ruido_resultado.json","w"),
              indent=1, ensure_ascii=False)
    print("\n  escrito compose/pasada101_ruido_resultado.json")
