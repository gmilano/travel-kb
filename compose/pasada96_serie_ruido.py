#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido #36 -- pasada 96 (travel). Resuelve `96-P6`.

ID EMITIDO: #36, DERIVADO EN CODIGO, no copiado. Regla de la flota, medida ya en
seis industrias: publicar desde max(campo `rotation.json`, MAXIMO LOCAL LEIDO EN
LOS FICHEROS) + 1, NUNCA desde el campo solo. Aqui el campo `travel` dice 23 y el
maximo local es 35: DOCE por debajo. El campo lleva sin corregirse desde la 94 y
la 95 lo denuncio; esta pasada lo corrige en `rotation.json` al cerrar.

QUE SE SELLO (`96-P6`): la sonda de ruido sobre un NOMBRE PROPIO del plano
devuelve >= 1 repositorio que las ocho consultas obligadas NO devuelven.
Falsador: 0 repositorios nuevos por la sonda. Un repositorio que las consultas
obligadas TAMBIEN devuelvan no cuenta.
Obligacion 114: ESTA SONDA SE CORRE ANTES QUE LAS OCHO CONSULTAS. El orden estaba
declarado en el sobre para que no se pudiera reordenar segun conviniera.

🔧 ARREGLA `95-D6`, QUE LA 95 DEJO ESCRITO: `pertenece()` tenia FALSOS NEGATIVOS
porque miraba SOLO la descripcion con 38 agujas, y `motis-project/motis` y
`hove-io/navitia` -- que son transporte -- salian ❌ por no llevar ninguna. Aqui
se mira tambien el SLUG (dueño y nombre) y se amplia el vocabulario. El efecto es
que la cifra sube: la de la 95 era un SUELO y se declara como tal, no se compara
de frente con esta.

Obligacion 10: se publica la PRECISION DE PAGINA, nunca el ratio de `total_count`.
Obligacion 72 (86/Patron 103): se LEEN las 10 primeras filas por estrellas ANTES
            de usar el total.
Obligacion 73 (`86-D3`): una misma cadena se comprueba de UNA SOLA MANERA.
Obligacion 11 (`retail` `89-D1`, repetido como `95-D5`): nunca `grep -c || echo 0`.
Obligacion 6/70/83: autotest DENTRO, en la funcion que sostiene la conclusion.
Obligacion 82: todo «no existe» se escribe «no existe o es privado».
"""
import json, subprocess, sys, re, collections, pathlib

BASE = "b3f4f79"   # el commit del SELLO. Todo «nuevo» es nuevo CONTRA ESTO.
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]


def blob(p):
    return subprocess.run(["git", "show", f"{BASE}:{p}"], capture_output=True,
                          text=True, check=True).stdout


def api(q, sort="stars", n=10):
    cmd = ["gh", "api", "-X", "GET", "search/repositories", "-f", f"q={q}",
           "-f", f"per_page={n}"]
    if sort:
        cmd += ["-f", f"sort={sort}", "-f", "order=desc"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        return None, [], (r.stderr or "")[:160]
    try:
        d = json.loads(r.stdout)
    except json.JSONDecodeError:
        return None, [], "respuesta no es JSON"
    if not isinstance(d, dict) or "items" not in d:
        return None, [], f"forma inesperada: {type(d).__name__}"
    return d.get("total_count"), d.get("items", []), ""


# Vocabulario de PERTENENCIA al dominio transporte/viaje. `95-D6` ARREGLADO:
# se aplica al trio SLUG + NOMBRE + DESCRIPCION, de UNA SOLA MANERA (obligacion 73).
PERT = ["gtfs", "gbfs", "netex", "siri", "transit", "transport", "trasporto",
        "transporte", "bus", "train", "rail", "metro", "subway", "underground",
        "tram", "ferry", "timetable", "schedule", "itinerar", "journey", "travel",
        "viaje", "voyage", "reise", "mobility", "movilidad", "mobilidade",
        "mobilite", "flight", "airline", "airport", "aviation", "hotel",
        "booking", "reservation", "tourism", "turismo", "otp", "routing",
        "trip", "fare", "tariff", "stop", "station", "navitia", "motis",
        "opentripplanner", "r5", "raptor", "isochrone", "multimodal"]


def _palabras(aguja, heno):
    """`89-D6` de retail en codigo: `.*` nunca `[^\\n]`, y frontera de palabra
    de verdad. Una aguja NO es una subcadena: `bus` no esta en
    `githubusercontent`, ni `r5` en un fragmento de JWT."""
    return re.search(r'(?<![a-z0-9])' + re.escape(aguja) + r'(?![a-z0-9])', heno)


def pertenece(it):
    """Devuelve la CLASE de pertenencia, no un booleano.

    🔧 `96-D5`, MEDIDO EN ESTA PASADA. Arreglar los FALSOS NEGATIVOS de `95-D6`
    ampliando a slug+nombre+descripcion CON SUBCADENA convirtio los FALSOS
    POSITIVOS en el error dominante: `bus` esta dentro de `githubusercontent`,
    de `usb bus` y de `%2busa%2b`; `r5` dentro de un JWT (`inr5cci`); `otp`
    dentro de un md5 (`rijotpq8`); `transit` dentro de `transitions`. Y el
    guion de la pelicula `Bee Movie`, pegado en una descripcion, dispara ONCE
    agujas de transporte -- `aviation`, `airline`, `airport`, `travel`... --
    porque el texto HABLA de aviacion de verdad.

    🔑 UN VOCABULARIO SOBRE TEXTO LIBRE NO SEPARA «repo de transporte» de
    «volcado de texto que menciona transporte». La identidad de un repositorio
    esta en su NOMBRE; su descripcion es prosa de cualquiera. Por eso:

      "SLUG" -- la aguja cae en dueño/nombre. FUERTE y decidible. Cuenta.
      "DESC" -- solo en la descripcion. DEBIL. SE IMPRIME PARA AUDITORIA y NO
                sostiene ninguna conclusion (misma politica que `retail` dejo
                para su guarda de slugs: la heuristica sobrevive, pero sus
                supervivientes se auditan).
      None   -- no pertenece.

    🔑 SEGUNDA MITAD DE `96-D5`, y es la OBLIGACION 97 APLICADA AL REVES.
    Esta KB ya tiene escrito que PROSA Y TOKEN SE MIDEN POR SEPARADO. Poner
    frontera de palabra en el SLUG lo rompe: `tilltnet/mobilityfeed` -- un
    wrapper REAL de la API del censo -- no pega `mobility` porque le sigue una
    `f`, y los nombres de este dominio son COMPUESTOS SIN SEPARADOR
    (`mobilityfeed`, `aiomobilitydatabase`, `gtfsrouter`). Regla final:

        SLUG  -> SUBCADENA  (es un identificador compuesto)
        DESC  -> PALABRA    (es prosa de cualquiera)

    Al reves -- que es como lo escribi primero -- da las dos clases de error a
    la vez: pierde `mobilityfeed` y admite `githubusercontent`.
    """
    slug = " ".join([it.get("full_name") or "", it.get("name") or ""]).lower()
    desc = (it.get("description") or "").lower()
    if any(a in slug for a in PERT):
        return "SLUG"
    if any(_palabras(a, desc) for a in PERT):
        return "DESC"
    return None


def autotest():
    n = 0
    print("=" * 100)
    print("AUTOTEST (obligacion 6/70/83) -- la funcion que sostiene la conclusion")
    print("=" * 100)

    # --- `95-D6`: LA RAMA QUE ESTA PASADA ARREGLA -------------------------
    falso_negativo_de_la_95 = {"full_name": "motis-project/motis", "name": "motis",
                               "description": "Efficient Multi-Modal Routing"}
    assert pertenece(falso_negativo_de_la_95) == "SLUG", \
        "`95-D6`: motis es transporte y debe PERTENECER por su slug"
    navitia = {"full_name": "hove-io/navitia", "name": "navitia",
               "description": "The world's leading open source journey planner"}
    assert pertenece(navitia) == "SLUG"
    n += 1

    # --- `96-D5`: LA RAMA QUE ESTA PASADA ESTRENA. Los cuatro casos REALES
    #     medidos en la pagina de `feed_license`, con sus bytes literales.
    assert pertenece({"full_name": "X-TOOL-S/crispy-winner", "name": "crispy-winner",
                      "description": "curl -lo https://raw.githubusercontent.com/x"}) is None, \
        "`bus` NO esta en `githubusercontent`"
    assert pertenece({"full_name": "a/b", "name": "b",
                      "description": "eyjhbgcioijiuzi1niisinr5cci6ikpxvcj9"}) is None, \
        "`r5` NO esta en un JWT"
    assert pertenece({"full_name": "a/b", "name": "b",
                      "description": "md5=u3omaeuvhi3rijotpq8exg"}) is None, \
        "`otp` NO esta en un md5"
    assert pertenece({"full_name": "c/d", "name": "d",
                      "description": "preserving manual/auto transitions"}) is None, \
        "`transit` NO esta en `transitions`"
    # segunda mitad de `96-D5`: el SLUG es un COMPUESTO y va por subcadena
    assert pertenece({"full_name": "tilltnet/mobilityfeed", "name": "mobilityfeed",
                      "description": "Wrapper for the Mobility Database Catalog API"}) == "SLUG", \
        "`mobilityfeed` es un compuesto: en el SLUG manda la subcadena"
    assert pertenece({"full_name": "raman325/aiomobilitydatabase",
                      "name": "aiomobilitydatabase",
                      "description": "Async Python client"}) == "SLUG"
    # y el guion de Bee Movie SIGUE pegando -- pero como DESC, que no cuenta:
    assert pertenece({"full_name": "danderfer/Comp_Sci_Sem_2", "name": "Comp_Sci_Sem_2",
                      "description": "According to all known laws of aviation"}) == "DESC", \
        "el falso positivo irreducible se CLASIFICA como debil, no se niega"
    n += 1

    # --- negativo REAL, para que el positivo signifique algo --------------
    assert pertenece({"full_name": "torvalds/linux", "name": "linux",
                      "description": "Linux kernel source tree"}) is None, \
        "un control negativo que no pasa convierte el positivo en ruido"
    assert pertenece({"full_name": "a/b", "name": "b", "description": None}) is None
    n += 1

    # --- campos ausentes: `None` no debe reventar -------------------------
    assert pertenece({}) is None
    assert pertenece({"full_name": None, "name": None,
                      "description": "GTFS parser"}) == "DESC"
    n += 1

    # --- derivacion del id de ruido: la regla, no el campo ----------------
    assert derivar_id(campo=23, local=35) == 36, "max(campo, local) + 1"
    assert derivar_id(campo=99, local=35) == 100, "el campo manda si es mayor"
    assert derivar_id(campo=0, local=0) == 1
    n += 1

    if n != 5:
        print(f"  🔴 AUTOTEST INCOMPLETO: {n} de 5")
        sys.exit(1)
    print(f"  => {n} familias verdes, `95-D6` y `96-D5` incluidos. ESTRENADO.")
    print()


def derivar_id(campo, local):
    return max(campo, local) + 1


autotest()

# --------------------------------------------------------------------------
# EL ID SE DERIVA DE LOS FICHEROS, NO SE COPIA
# --------------------------------------------------------------------------
CORPUS = {p: blob(p) for p in FILES}
vistos = [int(m) for v in CORPUS.values()
          for m in re.findall(r'Serie de ruido #(\d+)', v)]
LOCAL_MAX = max(vistos) if vistos else 0
CAMPO = 23          # `travel` en `rotation.json`, LEIDO, no supuesto
ID = derivar_id(CAMPO, LOCAL_MAX)
print("=" * 100)
print(f"SERIE DE RUIDO #{ID} -- pasada 96 (travel)")
print("=" * 100)
print(f"  campo `rotation.json`.travel = {CAMPO}")
print(f"  maximo LEIDO en los {len(FILES)} ficheros = {LOCAL_MAX} "
      f"({len(vistos)} rotulos vivos)")
print(f"  => id emitido = max({CAMPO}, {LOCAL_MAX}) + 1 = #{ID}")
if ID != 36:
    print(f"  ⚠️ el sobre sello #36 y la derivacion da #{ID}: SE PUBLICA EL DERIVADO")
print()

# --------------------------------------------------------------------------
# SLUGS QUE LA KB YA TIENE, contra el commit del SELLO
# --------------------------------------------------------------------------
YA = set()
for v in CORPUS.values():
    for m in re.findall(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)', v):
        YA.add(m.lower().rstrip('.').removesuffix('.git'))
print(f"  slugs ya presentes en el corpus del SELLO: {len(YA)}")
print()

# --------------------------------------------------------------------------
# LAS CONSULTAS: NOMBRES PROPIOS DEL PLANO, no terminos de industria
# --------------------------------------------------------------------------
CONSULTAS = [
    ("feed_license",                  "campo extraoficial, el hallazgo de la 95"),
    ("\"feed_info.txt\"",             "el fichero normativo que lo aloja"),
    ("\"attributions.txt\"",          "`G95-7`, el otro mecanismo oficial"),
    ("mobility-database-catalogs",    "el censo mundial, por su nombre"),
    ("\"licenses.txt\" gtfs",         "el fichero de la norma, acotado al dominio"),
]

resultados = {}
nuevos_pert = {}
print(f"  {'consulta':<34}{'total':>9}{'pag':>5}{'SLUG':>6}{'nuevos':>8}{'nuev+SLUG':>11}{'DESC':>8}")
print("  " + "-" * 94)
for q, _por in CONSULTAS:
    total, items, err = api(q)
    if err:
        print(f"  {q:<34}{'ERROR':>9}   {err[:44]}")
        resultados[q] = None
        continue
    pert = [i for i in items if pertenece(i) == "SLUG"]
    debil = [i for i in items if pertenece(i) == "DESC"]
    nuevos = [i for i in items if (i["full_name"] or "").lower() not in YA]
    np_ = [i for i in nuevos if pertenece(i) == "SLUG"]
    resultados[q] = {"total": total, "items": items, "pert": pert, "debil": debil,
                     "nuevos": nuevos, "nuevos_pert": np_}
    for i in np_:
        nuevos_pert[i["full_name"]] = i
    print(f"  {q:<34}{total:>9}{len(items):>5}{len(pert):>6}"
          f"{len(nuevos):>8}{len(np_):>11}{len(debil):>8}")

print()
print("=" * 100)
print("OBLIGACION 72 -- SE LEEN LAS FILAS ANTES DE USAR EL TOTAL")
print("=" * 100)
for q, _ in CONSULTAS:
    r = resultados.get(q)
    if not r:
        continue
    print(f"\n  '{q}'  (total_count {r['total']}, precision de pagina "
          f"{len(r['pert'])}/{len(r['items'])})")
    for i in r["items"]:
        cl = pertenece(i)
        marca = {"SLUG": "✅", "DESC": "⚠️ ", None: "  "}[cl]
        nuevo = "NUEVO" if (i["full_name"] or "").lower() not in YA else "ya"
        print(f"    {marca} {i['full_name']:<46}{i['stargazers_count']:>7}★ "
              f"{nuevo:<6}{(i.get('description') or '(sin descripcion)')[:52]}")

print()
print("=" * 100)
print(f"CANDIDATOS NUEVOS Y PERTENECIENTES -- entrada de `96-P6`")
print("=" * 100)
if not nuevos_pert:
    print("  NINGUNO. `96-P6` queda REFUTADA si las ocho consultas tampoco aportan.")
for s, i in sorted(nuevos_pert.items(), key=lambda kv: -kv[1]["stargazers_count"]):
    print(f"  {s:<50}{i['stargazers_count']:>7}★  api_license="
          f"{(i.get('license') or {}).get('spdx_id')}")
    print(f"      {(i.get('description') or '(sin descripcion)')[:110]}")
    print(f"      pushed_at={i.get('pushed_at')}  default_branch={i.get('default_branch')}")

print()
print(f"  🔑 ESTOS SLUGS SE GUARDAN PARA CONTRASTAR CON LAS OCHO CONSULTAS.")
print(f"     `96-P6` sólo acierta con los que las ocho consultas NO devuelvan.")
pathlib.Path("compose/pasada96_ruido_resultado.json").write_text(
    json.dumps({"id": ID, "campo": CAMPO, "local_max": LOCAL_MAX,
                "candidatos": sorted(nuevos_pert.keys()),
                "detalle": {s: {"stars": i["stargazers_count"],
                                "desc": i.get("description"),
                                "api_license": (i.get("license") or {}).get("spdx_id"),
                                "pushed_at": i.get("pushed_at"),
                                "rama": i.get("default_branch")}
                            for s, i in nuevos_pert.items()}},
               ensure_ascii=False, indent=1), encoding="utf-8")
print(f"     guardados en compose/pasada96_ruido_resultado.json")
