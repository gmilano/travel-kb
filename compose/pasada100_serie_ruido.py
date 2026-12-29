#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido #40 -- pasada 100 (travel). Obligacion 114.

EL ID SE DERIVA EN CODIGO, NO SE LEE DEL CAMPO DE FLOTA. `rotation.json` dice
`travel: 23`; el maximo LEIDO EN LOS FICHEROS es #39. Se publica desde
max(23, 39) + 1 = #40. **Duodecima pasada de flota en que el campo miente, y
siempre POR DEBAJO.**

AGUJAS: continua la LEY DEL ACRONIMO (cuanto mas largo y propio el nombre, mas
limpio el canal) y la mide sobre el plano de ESTA pasada, que es la LECTURA DE
LA CONCESION EN CASTELLANO:
   `scancode-toolkit` -- nombre propio largo de herramienta, y es LA herramienta
                         canonica de lectura de concesiones: el plano de esta pasada
   `version`          -- palabra comun corta, y es literalmente lo que `100-P2`
                         intenta devolver a 95 celdas
🔑 Prediccion PROHIBIDA: la sonda heredada se EJECUTA, no se predice.

REGLA DE PERTENENCIA (`96-D5`, `Patron 126`): SLUG por SUBCADENA (es un
identificador compuesto), DESCRIPCION por PALABRA (es prosa).
"""
import subprocess, json, re, sys, os

AGUJAS = ["scancode-toolkit", "version"]
DOMINIO = ["travel","tourism","hotel","flight","airline","booking","itinerary","trip",
           "gtfs","transit","airport","hospitality","viaje","turismo","vuelo","reserva",
           "alojamiento","hoteler","aerolinea","pms","ota","gds","ndc","rail","ferry"]

# 🔴🔴 `99-D5`, DEFECTO MIO, Y REFINA UNA REGLA DE FLOTA MEDIDA SEIS VECES.
#    La regla dice "publicar desde max(campo, maximo LEIDO EN LOS FICHEROS)+1".
#    Aplicada literal, mi primera version leyo **#238** y habria saltado la serie
#    viva de #39 a #239. Dos razones, y las dos importan:
#      (1) ESTE CORPUS TIENE DOS NUMERACIONES: la VIVA (`Serie de ruido`, una por
#          pasada, hoy en #38) y una ABANDONADA en la pasada 77 (`Censo de ruido
#          #233-#238`, `#632-#646`).
#      (2) 🔑 EL #238 NO SALIO DE LA NUMERACION ABANDONADA: salio de una FRASE
#          QUE ADVIERTE SOBRE ELLA -- *"la serie de ruido salio `#238` y es de una
#          numeracion ABANDONADA"*. **Mi regex leyo la ADVERTENCIA como si fuera
#          el dato contra el que advierte.** Es `96-D10`/`95-D8`: un chequeo de
#          vocabulario NO distingue COMETER un error de DENUNCIARLO -- y la
#          puerta de la 98 ya lo tenia escrito.
# ⇒ Se ancla en la FORMA ESTRUCTURAL con que la serie viva se PUBLICA (rotulo en
#   cabecera `### ... Serie de ruido #NN` o en declaracion `> **Serie de ruido
#   #NN**`) y se acota por una cota con razon: **la serie emite UNA por pasada,
#   luego no puede exceder el numero de pasada.**
PASADA = 100
RE_VIVA = [re.compile(r'^#{2,4}[^\n]{0,80}?Serie de ruido\s*`?#(\d{1,3})', re.M),
           re.compile(r'^>\s*\*\*Serie de ruido\s*`?#(\d{1,3})', re.M)]

def maximo_leido(verboso=False):
    """El maximo de la serie VIVA, anclado por FORMA DE PUBLICACION y acotado."""
    mx, vistos = 0, []
    for r, d, fs in os.walk("."):
        if ".git" in r.split(os.sep): continue
        for x in sorted(fs):
            if not x.endswith(".md"): continue
            try: t = open(os.path.join(r, x), encoding="utf-8").read()
            except Exception: continue
            for rx in RE_VIVA:
                for m in rx.finditer(t):
                    n = int(m.group(1))
                    vistos.append((n, os.path.join(r, x)))
                    if n <= PASADA:          # cota: una por pasada
                        mx = max(mx, n)
                    elif verboso:
                        print(f"    ⚠️ descartado #{n} (> pasada {PASADA}) en {x}")
    if verboso:
        print(f"    rotulos VIVOS hallados: {sorted({n for n, _ in vistos})}")
    return mx

def busca(aguja, paginas=1):
    out = []
    for p in range(1, paginas+1):
        cmd = ["gh","api","-X","GET","search/repositories",
               "-f",f"q={aguja}","-f","per_page=30","-f",f"page={p}"]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            print(f"    🔴 fallo de la API en `{aguja}` p{p}: {r.stderr.strip()[:120]}")
            return out, None
        try: d = json.loads(r.stdout)
        except Exception: return out, None
        out.extend(d.get("items") or [])
        tc = d.get("total_count")
    return out, tc

def pertenece(slug, desc):
    """FUERTE: el dominio aparece en el SLUG (subcadena). DEBIL: solo en la
    descripcion, y ahi por PALABRA."""
    s = (slug or "").lower()
    if any(a in s for a in DOMINIO): return "FUERTE"
    pal = set(re.findall(r'[a-z]+', (desc or "").lower()))
    if any(a in pal for a in DOMINIO): return "DEBIL"
    return "NO"

if __name__ == "__main__":
    campo = 23
    mx = maximo_leido(verboso=True)
    serie = max(campo, mx) + 1
    print(f"SERIE DE RUIDO: campo de flota={campo} · maximo LEIDO en ficheros=#{mx}"
          f" ⇒ se publica #{serie}")
    if mx <= campo:
        print("  📌 el campo NO mintio esta vez")
    else:
        print(f"  🔴 el campo va {mx-campo} ids POR DEBAJO: leerlo solo habria "
              f"re-emitido ids ya usados (undecima pasada de flota)")
    res = {"serie": serie, "campo_flota": campo, "maximo_leido": mx, "agujas": {}}
    for a in AGUJAS:
        items, tc = busca(a)
        f = [(i["full_name"], i.get("description") or "") for i in items
             if pertenece(i["full_name"], i.get("description")) == "FUERTE"]
        d = [(i["full_name"], i.get("description") or "") for i in items
             if pertenece(i["full_name"], i.get("description")) == "DEBIL"]
        res["agujas"][a] = {"total_count": tc, "pagina": len(items),
                            "fuertes": f, "debiles": d}
        print(f"\n  aguja `{a}`: total_count={tc} · pagina={len(items)}"
              f" · FUERTES={len(f)} · DEBILES={len(d)}")
        for n, ds in f: print(f"     FUERTE {n} :: {ds[:90]}")
        for n, ds in d: print(f"     debil  {n} :: {ds[:90]}")
    json.dump(res, open("compose/pasada100_ruido_resultado.json","w"), indent=1, ensure_ascii=False)
    print("\n  escrito compose/pasada100_ruido_resultado.json")
