#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido #37 -- pasada 97 (travel). Obligacion 114.

EL ID SE DERIVA EN CODIGO, NO SE LEE DEL CAMPO DE FLOTA. `rotation.json` dice
`travel: 23`; el maximo LEIDO EN LOS FICHEROS es #36 (`agents/trending.md:77`).
Se publica desde max(23, 36) + 1 = #37. Decima pasada de flota en que el campo
miente.

AGUJAS: continua la LEY DEL ACRONIMO que esta KB lleva cinco mediciones
sosteniendo (cuanto mas largo el acronimo, mas limpio el canal), y la mide sobre
el plano de ESTA pasada: `reuse-tool` (nombre propio largo) contra `reuse`
(palabra comun corta). Prediccion PROHIBIDA: se EJECUTA (obligacion: "prohibido
predecir sondas heredadas").

🔑 `96-D5` HECHO CODIGO Y ES LA REGLA FINAL QUE LA 96 DEJO:
   **SLUG por SUBCADENA** (es un identificador compuesto: `mobilityfeed` vive
   dentro de `tilltnet/mobilityfeed`) y **DESCRIPCION por PALABRA** (es prosa:
   `bus` dentro de `githubusercontent`, `otp` dentro de un md5, `r5` dentro de un
   JWT y el guion de *Bee Movie* disparando once agujas de transporte).
   Aplicar subcadena a los dos dio precision de pagina 5/10 donde la real era
   0/10; aplicar palabra a los dos perdio el unico repo bueno de la pasada.
"""
import subprocess, json, re, sys

ID_CAMPO_FLOTA = 23          # lo que dice rotation.json
MAX_LOCAL_LEIDO = 36         # agents/trending.md:77, escrito por la 96
SERIE = max(ID_CAMPO_FLOTA, MAX_LOCAL_LEIDO) + 1
assert SERIE == 37, SERIE

AGUJAS = [
    ("reuse-tool", "nombre propio LARGO (herramienta de la FSFE)"),
    ("reuse",      "palabra comun CORTA -- el control sucio de la ley"),
]

# Agujas de dominio: `96-D5` -- SLUG por subcadena, DESCRIPCION por palabra.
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


def pertenece(slug, desc):
    """Devuelve (veredicto, evidencia). FUERTE si pega en el SLUG por subcadena;
    DEBIL si solo pega en la DESCRIPCION por palabra -- y lo debil SE IMPRIME
    PARA AUDITORIA, no se niega (`96-D5`/`Patron 124`)."""
    s = (slug or "").lower()
    for d in DOMINIO:
        if d in s:
            return "FUERTE", f"slug contiene `{d}` (subcadena)"
    d_ = (desc or "").lower()
    for d in DOMINIO:
        if re.search(r'(?<![a-z0-9])' + re.escape(d) + r'(?![a-z0-9])', d_):
            return "DEBIL", f"descripcion contiene `{d}` (palabra)"
    return "NO", ""


def autotest():
    """Fixturas de `96-D5` con los BYTES que lo destaparon."""
    # SLUG por subcadena: el repo bueno de la 96 solo se recupera asi.
    assert pertenece("tilltnet/mobilityfeed", "")[0] == "FUERTE"
    # DESCRIPCION por palabra: los falsos positivos medidos de la 96.
    assert pertenece("foo/bar", "raw.githubusercontent.com cache")[0] == "NO", \
        "`bus` dentro de `githubusercontent` NO debe disparar"
    assert pertenece("foo/bar", "eyJhbGciOiJIUzI1NiJ9r5x")[0] == "NO", \
        "`r5` dentro de un JWT NO debe disparar"
    assert pertenece("foo/bar", "state transitions in a parser")[0] == "NO", \
        "`transit` dentro de `transitions` NO debe disparar"
    # pero la palabra de verdad SI dispara, y como DEBIL
    assert pertenece("foo/bar", "a transit feed parser") == (
        "DEBIL", "descripcion contiene `transit` (palabra)")
    print("  autotest `96-D5`: 5 fixturas VERDES "
          "(slug=subcadena · descripcion=palabra)")


autotest()

if __name__ == "__main__":
    print("=" * 100)
    print(f"SERIE DE RUIDO #{SERIE} -- pasada 97 (travel)")
    print(f"  id derivado de max(campo={ID_CAMPO_FLOTA}, "
          f"max_local_leido={MAX_LOCAL_LEIDO}) + 1 = {SERIE}")
    print("=" * 100)
    todo = {}
    for aguja, nota in AGUJAS:
        d, err = api(aguja)
        if d is None:
            print(f"\n  🔴 `{aguja}`: CANAL CAIDO -- {err}")
            todo[aguja] = {"error": err}
            continue
        items = d.get("items", [])
        print(f"\n  `{aguja}` ({nota})")
        print(f"    total_count {d.get('total_count')} · pagina {len(items)}")
        clas = {"FUERTE": [], "DEBIL": [], "NO": []}
        for it in items:
            v, ev = pertenece(it["full_name"], it.get("description") or "")
            clas[v].append((it["full_name"], it.get("stargazers_count"),
                            (it.get("license") or {}).get("spdx_id"),
                            it.get("pushed_at", "")[:10], ev,
                            (it.get("description") or "")[:90]))
        n = len(items) or 1
        print(f"    FUERTE {len(clas['FUERTE'])}/{n}  "
              f"DEBIL {len(clas['DEBIL'])}/{n}  NO {len(clas['NO'])}/{n}  "
              f"=> precision de pagina (FUERTE) "
              f"{len(clas['FUERTE'])}/{n} = {100*len(clas['FUERTE'])/n:.1f} %")
        for v in ("FUERTE", "DEBIL"):
            for fn, st, lic, pa, ev, de in clas[v]:
                print(f"      [{v}] {fn}  {st}★  {lic}  push {pa}")
                print(f"             {ev} · {de}")
        todo[aguja] = {"total_count": d.get("total_count"),
                       "pagina": len(items),
                       "fuerte": [c[0] for c in clas["FUERTE"]],
                       "debil": [c[0] for c in clas["DEBIL"]],
                       "detalle": clas}
    json.dump(todo, open("compose/pasada97_ruido_resultado.json", "w"),
              ensure_ascii=False, indent=1)
    print(f"\n  escrito compose/pasada97_ruido_resultado.json")
