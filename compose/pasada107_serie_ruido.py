#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido de la pasada 107 (travel). Obligacion 114: SE EJECUTA, NO SE PREDICE,
y se corre ANTES que las ocho consultas obligadas.

EL ID SE DERIVA EN CODIGO por OBLIGACION 124:
   `compose/pasada106_ruido_resultado.json` campo `serie` = 46  =>  ID = 47
NO se deriva de `rotation.json` (campo `travel`) NI del maximo tipografico leido en la prosa.
`106-M4` midio por que: el "maximo local LEIDO EN LOS FICHEROS" de la regla de flota da 239 aqui,
y el 238 del que sale es una CITA en prosa de una numeracion que esta KB ABANDONO a proposito.
🔴 `106-D4`, sobre ESTE MISMO fichero una pasada atras: la docstring decia una derivacion y el
   codigo hacia otra, y el `print` nombraba el fichero de la pasada anterior mientras `json.dump`
   escribia el de la actual. Aqui la cadena de arriba, el `print` y el `json.dump` se comprueban
   a mano uno contra otro antes de correr: los tres dicen 106 -> 47 -> pasada107.

🔴 OBLIGACION 115 + `104-M2`/`104-D4`: la colision se comprueba IMPRIMIENDO Y CLASIFICANDO
   EL CONTEXTO del acierto. `#47` es PREFIJO de `#470`-`#479`: un positivo crudo es
   esperable y probablemente FALSO.

AGUJAS (obligacion 114: el nombre acunyado de un artefacto que YA SE TIENE), ROTADAS:
   `Business Source License`  -- ROTA desde `Elastic License 2.0` (104-106). Mide si el estrato
                                 SOURCE-AVAILABLE tiene mas de un miembro en este corpus, que es
                                 lo que la 106 dejo abierto (Elastic: 0 de 30 en dominio).
                                 🔑 Sirve ADEMAS como material de `N_107`: no comparte ningun
                                 token con `VOCAB_PLANO` (se verifica en `pasada107_retencion.py`).
   `TransXChange`             -- norma britanica de datos de transporte. NUNCA sondeada: la KB ha
                                 agotado `GTFS`, `NeTEx` y `GBFS` pero no esta. ROTA desde `NeTEx`.
   `IATA NDC`                 -- el plano de distribucion aerea que esta KB documenta desde la 50.
                                 ROTA desde `Digital Travel Credential`, que la 106 midio en
                                 `total_count = 1` y queda agotada.
🔴 Se imprimen tambien los NO, con su descripcion (`100-D5` / `Patron 136`).
"""
import subprocess, json, re, os, sys, statistics
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

# ---- 1. EL ID, por continuidad con el ARTEFACTO de la pasada anterior ----------
prev = json.load(open("compose/pasada106_ruido_resultado.json", encoding="utf-8"))
serie_anterior = prev["serie"]; ID = serie_anterior + 1
campo = json.load(open("/home/user/globant-kb/rotation.json"))["noise_series_by_industry"]["travel"]

# ---- 2. COLISION, CLASIFICANDO el acierto (104-M2) -----------------------------
texto = {f: open(f, encoding="utf-8").read() for f in CONTENIDO}
crudos, reales = [], []
for f, t in texto.items():
    for m in re.finditer(re.escape(f"#{ID}"), t):
        sig = t[m.end():m.end()+1]
        crudos.append({"fichero": f, "contexto": t[max(0,m.start()-60):m.end()+25].replace("\n"," "),
                       "caracter_siguiente": sig, "ES_PREFIJO_DE_OTRO_ID": sig.isdigit()})
    for m in re.finditer(r'[Ss]erie de ruido[^\n]{0,40}?#(\d{1,4})', t):
        if m.group(1) == str(ID): reales.append({"fichero": f, "contexto": m.group(0)})
print(f"=== SERIE DE RUIDO #{ID} (serie(106)={serie_anterior} + 1, obligacion 124)")
print(f"    campo `travel` de rotation.json = {campo}  ({ID-campo} ids por debajo: NO se usa)")
print(f"    aciertos CRUDOS por subcadena `#{ID}`: {len(crudos)}")
for c in crudos:
    print(f"      {'🔴 FALSO POSITIVO (prefijo)' if c['ES_PREFIJO_DE_OTRO_ID'] else '⚠️ USO REAL'}"
          f" en {c['fichero']}: ...{c['contexto']}...")
print(f"    aciertos como SERIE DE RUIDO: {len(reales)} => {'LIBRE' if not reales else '🔴 YA USADO'}")
if reales: sys.exit("🔴 ABORTA: el id esta realmente usado")

# ---- 3. LAS SONDAS -------------------------------------------------------------
ya = set()
for t in texto.values():
    ya |= {s.rstrip('.,);:') for s in re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', t)}
print(f"    slugs ya en la KB (los 8 ficheros): {len(ya)}")

def busca(q, n=30):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f",f"per_page={n}"],
                       capture_output=True, text=True, timeout=120)
    if p.returncode != 0: return None, f"ERROR rc={p.returncode}: {p.stderr[:160]}"
    try: return json.loads(p.stdout), None
    except Exception as e: return None, f"JSON invalido: {e}"

AGUJAS = ["Business Source License", "TransXChange", "IATA NDC"]
sondas = []
for a in AGUJAS:
    d, err = busca(a)
    if err:
        print(f"\n--- aguja `{a}`: 🔴 {err}"); sondas.append({"aguja": a, "error": err}); continue
    items = d.get("items", [])
    si, no = [], []
    for it in items:
        slug = it["full_name"]; desc = it.get("description") or ""
        ok, motivo = pertenece(slug, desc)
        reg = {"slug": slug, "estrellas": it.get("stargazers_count"), "desc": desc[:105],
               "lic_api": (it.get("license") or {}).get("spdx_id"),
               "ya_en_la_kb": slug in ya, "motivo": motivo}
        (si if ok else no).append(reg)
    med = statistics.median([i.get("stargazers_count") or 0 for i in items]) if items else 0.0
    s = {"aguja": a, "total_count": d.get("total_count"), "devueltos": len(items),
         "DOMINIO_si": len(si), "DOMINIO_no": len(no),
         "ya_en_la_kb": sum(1 for i in items if i["full_name"] in ya),
         "mediana_estrellas": med, "si": si, "no": no}
    sondas.append(s)
    print(f"\n--- aguja `{a}`: total_count={s['total_count']} devueltos={s['devueltos']} "
          f"DOMINIO si/no={s['DOMINIO_si']}/{s['DOMINIO_no']} ya_en_la_kb={s['ya_en_la_kb']} "
          f"mediana★={med}")
    if s["total_count"] == 0:
        print("    🔴 `total_count` = 0: AGUJA MAL FORMADA, no inventario ausente (obligacion 82)")
    for r in si[:8]:
        print(f"    ✅ {r['slug']} [{r['estrellas']}★] lic_api={r['lic_api']} ya={r['ya_en_la_kb']}")
        print(f"       :: {r['desc']}")
    for r in no[:5]:
        print(f"    ❌ {r['slug']} [{r['estrellas']}★] motivo={r['motivo']}")
        print(f"       :: {r['desc']}")

json.dump({"serie": ID, "id_publicado": ID, "serie_pasada_anterior": serie_anterior,
           "campo_rotation_json": campo, "ids_por_debajo_del_campo": ID - campo,
           "regla": "obligacion 124: serie(N-1) del ARTEFACTO + 1, nunca la forma tipografica ni el campo",
           "colision_cruda": crudos, "colision_real": reales,
           "slugs_ya_en_la_kb": len(ya), "sondas": sondas},
          open("compose/pasada107_ruido_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada107_ruido_resultado.json")
