#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido #38 -- pasada 98 (travel). Obligacion 114.

EL ID SE DERIVA EN CODIGO, NO SE LEE DEL CAMPO DE FLOTA. `rotation.json` dice
`travel: 23`; el maximo LEIDO EN LOS FICHEROS es #37. Se publica desde
max(23, 37) + 1 = #38. Undecima pasada de flota en que el campo miente.

🔑 `Patron 126` HECHO CODIGO -- es lo UNICO nuevo de esta sonda:
   la 96 cerro "SLUG por SUBCADENA, DESCRIPCION por PALABRA" y la 97 la refuto
   con `transitive-bullshit/create-react-library`: `transit` esta dentro de
   `transitive`. La causa es que un slug tiene DOS MITADES DE NATURALEZA
   DISTINTA:
     mitad `repo`  -> identificador compuesto -> SUBCADENA
     mitad `owner` -> handle escrito por una persona = PROSA -> PALABRA
     descripcion   -> PROSA -> PALABRA
   Y lo que entra SOLO por `owner` o por descripcion se marca DEBIL y SE IMPRIME
   PARA AUDITORIA, nunca se niega (`Patron 124`).

AGUJAS: la LEY DEL ACRONIMO se INVIRTIO por primera vez en la 97 (seis
mediciones). Se vuelve a medir sobre el plano de ESTA pasada: `spdx-tools`
(nombre propio largo) contra `spdx` (acronimo corto). Prediccion PROHIBIDA
sobre el resultado: la sonda se EJECUTA.
"""
import subprocess, json, re, sys

ID_CAMPO_FLOTA = 23
MAX_LOCAL_LEIDO = 37
SERIE = max(ID_CAMPO_FLOTA, MAX_LOCAL_LEIDO) + 1
assert SERIE == 38, SERIE

AGUJAS = [
    ("spdx-tools", "nombre propio LARGO (herramienta de la Linux Foundation)"),
    ("spdx",       "acronimo CORTO -- el control sucio de la ley"),
]

DOMINIO = ["gtfs", "transit", "travel", "hotel", "flight", "airline", "booking",
           "itinerary", "tourism", "railway", "mobility", "airport", "lodging"]


def api(q, n=30):
    r = subprocess.run(
        ["gh", "api", "-X", "GET", "search/repositories",
         "-f", f"q={q}", "-f", "sort=stars", "-f", "order=desc",
         "-f", f"per_page={n}"],
        capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        return None, r.stderr.strip()[:200]
    try:
        return json.loads(r.stdout), None
    except json.JSONDecodeError as e:
        return None, f"json: {e}"


def palabra(aguja, texto):
    return re.search(r'(?<![a-z0-9])' + re.escape(aguja) + r'(?![a-z0-9])',
                     (texto or "").lower()) is not None


def pertenece(slug, desc):
    """🔴 `Patron 126`: la mitad `repo` por SUBCADENA, la mitad `owner` por
    PALABRA, la descripcion por PALABRA."""
    owner, _, repo = (slug or "").lower().partition("/")
    for d in DOMINIO:
        if d in repo:                       # mitad repo: SUBCADENA
            return "FUERTE", f"mitad `repo` contiene `{d}` (subcadena)"
    for d in DOMINIO:
        if palabra(d, owner):               # mitad owner: PALABRA
            return "DEBIL", f"mitad `owner` contiene `{d}` (palabra)"
    for d in DOMINIO:
        if palabra(d, desc):
            return "DEBIL", f"descripcion contiene `{d}` (palabra)"
    return "NO", ""


def autotest():
    n = 0
    # 🔴 EL CASO QUE REFUTO A LA 96, Y QUE ESTA SONDA EXISTE PARA NO REPETIR
    v, e = pertenece("transitive-bullshit/create-react-library", "React library")
    assert v == "NO", f"`transit` dentro de `transitive` (owner) NO es FUERTE: {v} {e}"
    n += 1
    # el caso que justifico la regla de la 96: vive en la mitad `repo`
    v, e = pertenece("tilltnet/mobilityfeed", "")
    assert v == "FUERTE" and "mobility" in e, (v, e)
    n += 1
    # 🔴 FIXTURA CORREGIDA POR EL PROPIO AUTOTEST (`98-D1`): mi primer intento
    #    fue `public-transport/transitous` esperando DEBIL, y el codigo devolvio
    #    FUERTE con razon -- `transitous` CONTIENE `transit` en la mitad `repo`,
    #    que es exactamente donde la subcadena es correcta. La fixtura estaba
    #    mal, no el codigo. Se conserva como caso POSITIVO de la mitad `repo`
    #    con un owner que tambien pegaria, para fijar la PRECEDENCIA.
    v, e = pertenece("public-transport/transitous", "")
    assert v == "FUERTE" and "repo" in e, (v, e)
    n += 1
    # el caso DEBIL de verdad: pega SOLO por la mitad `owner`
    v, e = pertenece("travel-cli/zzqq", "")
    assert v == "DEBIL" and "owner" in e, (v, e)
    n += 1
    # descripcion por palabra, no por subcadena (`96-D5`)
    # 🔴 `bus` NO esta en DOMINIO (ni lo estaba en la 97): la fixtura del
    #    `githubusercontent` que la 96 hizo famosa NO es reproducible con esta
    #    lista de agujas, y escribirla habria sido un VERDE QUE NO MIDE NADA
    #    -- pasa por la razon equivocada. Se usa una aguja que SI esta.
    assert pertenece("foo/bar", "the booking-engine of a hotelier")[0] == "DEBIL"
    assert pertenece("foo/bar", "unrelated numerical solver")[0] == "NO"
    # y la direccion que `96-D5` compro: palabra, no subcadena, en la prosa
    assert pertenece("foo/bar", "flights")[0] == "NO", \
        "`flight` dentro de `flights` NO debe pegar por PALABRA en prosa"
    n += 1
    assert n == 5, n
    print(f"  autotest sonda de ruido #{SERIE}: {n} bloques VERDES "
          f"(`Patron 126` en las dos mitades · `96-D5` en la descripcion)")


autotest()

if __name__ == "__main__":
    corpus = ""
    for f in ["agents/top.md", "agents/trending.md", "repos/foundations.md",
              "repos/trending.md", "verticals/solutions.md", "intel/market.md",
              "intel/trends.md", "compose/patterns.md"]:
        corpus += open(f, encoding="utf-8").read()
    print(f"\n  SERIE DE RUIDO #{SERIE}  (derivada: max({ID_CAMPO_FLOTA}, "
          f"{MAX_LOCAL_LEIDO}) + 1)\n")
    salida = {"serie": SERIE, "agujas": {}}
    for aguja, nota in AGUJAS:
        d, err = api(aguja)
        if d is None:
            print(f"  🔴 `{aguja}`: ERROR {err}")
            salida["agujas"][aguja] = {"error": err}
            continue
        items = d.get("items", [])
        fuertes, debiles = [], []
        for it in items:
            slug = it.get("full_name", "")
            v, ev = pertenece(slug, it.get("description", ""))
            if v == "FUERTE":
                fuertes.append((slug, it.get("stargazers_count", 0), ev,
                                slug in corpus))
            elif v == "DEBIL":
                debiles.append((slug, it.get("stargazers_count", 0), ev))
        print(f"  aguja `{aguja}` ({nota})")
        print(f"    total_count {d.get('total_count', 0)} · pagina "
              f"{len(items)} · FUERTE {len(fuertes)} · DEBIL {len(debiles)}")
        for s, st, ev, ya in fuertes:
            print(f"      🥇 FUERTE {s} ({st}*) — {ev}"
                  f"{'  [YA EN EL CORPUS]' if ya else '  🆕 NUEVO'}")
        for s, st, ev in debiles:
            print(f"      ⬜ DEBIL  {s} ({st}*) — {ev}  [auditoria]")
        salida["agujas"][aguja] = {
            "total_count": d.get("total_count", 0), "pagina": len(items),
            "fuertes": [{"slug": s, "stars": st, "evidencia": ev,
                         "ya_en_corpus": ya} for s, st, ev, ya in fuertes],
            "debiles": [{"slug": s, "stars": st, "evidencia": ev}
                        for s, st, ev in debiles]}
    json.dump(salida, open("compose/pasada98_ruido_resultado.json", "w"),
              ensure_ascii=False, indent=1)
    print("\n  escrito compose/pasada98_ruido_resultado.json")
