#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido de la pasada 104 (travel). Obligacion 114: SE EJECUTA, NO SE PREDICE,
y se corre ANTES que las ocho consultas obligadas.

EL ID SE DERIVA EN CODIGO, por OBLIGACION 124 (nueva de la 103): una forma tipografica NO
identifica una serie; solo la CONTINUIDAD con el ARTEFACTO de la pasada N-1 lo hace.
   `compose/pasada103_ruido_resultado.json` campo `serie` = 43  =>  ID = 44
NO se deriva de `rotation.json` (`travel: 23`, 21 ids por debajo) NI del maximo tipografico
(que la 103 midio en #241 y que mezcla la numeracion ABANDONADA de la 76-77).

🔴 Y SE COMPRUEBA LA COLISION IMPRIMIENDO EL CONTEXTO DEL ACIERTO, no solo su booleano
   (`104-M2`): `#44` da POSITIVO por subcadena y el positivo es FALSO -- la coincidencia
   es `#443`, id de otra serie cuyo prefijo coincide. La obligacion 115 no dice que un id
   NUMERICO produce falsos positivos por prefijo; esta pasada lo deja escrito.

AGUJAS (obligacion 114: el nombre acunyado de un artefacto que YA SE TIENE):
   `anti_cjk`   -- nombre propio del artefacto que la nominacion 2 manda integrar
   `语料`        -- "corpus" en chino: mide si el canal de DATASET indexa CJK, que es el
                    riesgo declarado de antemano de la nominacion 4
   `NeTEx`      -- la norma INSTITUCIONAL de transporte de EMEA: mide si el canal ve el
                    inventario que la nominacion 3 supone invisible
🔴 Se imprimen tambien los NO, con su descripcion (`100-D5` / `Patron 136`).
"""
import subprocess, json, re, os, sys, statistics

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece

# ---- 1. EL ID, por continuidad con el ARTEFACTO de la pasada anterior ----------
prev = json.load(open("compose/pasada103_ruido_resultado.json"))
serie_anterior = prev["serie"]
ID = serie_anterior + 1
campo = json.load(open("/home/user/globant-kb/rotation.json"))["noise_series_by_industry"]["travel"]

# ---- 2. COLISION, imprimiendo el CONTEXTO del acierto (104-M2) -----------------
texto = {f: open(f, encoding="utf-8").read() for f in CONTENIDO}
crudos, reales = [], []
for f, t in texto.items():
    for m in re.finditer(re.escape(f"#{ID}"), t):
        ctx = t[max(0, m.start()-60):m.end()+25].replace("\n", " ")
        siguiente = t[m.end():m.end()+1]
        crudos.append({"fichero": f, "contexto": ctx, "caracter_siguiente": siguiente,
                       "ES_PREFIJO_DE_OTRO_ID": siguiente.isdigit()})
    for m in re.finditer(r'[Ss]erie de ruido[^\n]{0,40}?#(\d{1,4})', t):
        if m.group(1) == str(ID): reales.append({"fichero": f, "contexto": m.group(0)})
print(f"=== SERIE DE RUIDO #{ID} (serie(103)={serie_anterior} + 1, obligacion 124)")
print(f"    campo `travel` de rotation.json = {campo}  ({ID - campo} ids por debajo: NO se usa)")
print(f"    aciertos CRUDOS por subcadena `#{ID}`: {len(crudos)}")
for c in crudos:
    print(f"      {'🔴 FALSO POSITIVO (prefijo)' if c['ES_PREFIJO_DE_OTRO_ID'] else '⚠️ USO REAL'} "
          f"en {c['fichero']}: ...{c['contexto']}...")
print(f"    aciertos como SERIE DE RUIDO: {len(reales)} => {'LIBRE' if not reales else '🔴 YA USADO'}")
if reales: sys.exit("🔴 ABORTA: el id esta realmente usado")

# ---- 3. LAS SONDAS -------------------------------------------------------------
def busca(q, per_page=30):
    cmd = ["gh","api","-X","GET","search/repositories","-f",f"q={q}","-f",f"per_page={per_page}",
           "-f","page=1","-f","sort=stars","-f","order=desc"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  🔴 fallo de la API en `{q}`: {r.stderr.strip()[:200]}"); return None, None
    try: d = json.loads(r.stdout)
    except Exception: print(f"  🔴 JSON ilegible en `{q}`"); return None, None
    if not isinstance(d, dict) or "items" not in d:      # `89-D8`: chequeo de FORMA
        print(f"  🔴 respuesta sin `items` en `{q}`"); return None, None
    return d.get("items") or [], d.get("total_count")

corpus = "".join(texto.values())
sondas = []
for aguja in ["anti_cjk", "语料", "NeTEx"]:
    items, tc = busca(aguja)
    if items is None:
        sondas.append({"aguja": aguja, "ERROR_DE_API": True}); continue
    si, no = [], []
    for i in items:
        slug = i["full_name"]; desc = (i.get("description") or "")
        ok, motivo = pertenece(slug, desc)
        fila = {"slug": slug, "estrellas": i.get("stargazers_count"), "desc": desc[:110],
                "ya_en_la_kb": slug in corpus, "motivo": motivo}
        (si if ok else no).append(fila)
    estrellas = [i.get("stargazers_count") or 0 for i in items]
    s = {"aguja": aguja, "total_count": tc, "devueltos": len(items),
         "DOMINIO_si": len(si), "DOMINIO_no": len(no),
         "ya_en_la_kb": sum(1 for i in items if i["full_name"] in corpus),
         "mediana_estrellas": statistics.median(estrellas) if estrellas else None,
         "si": si, "no": no[:12]}
    sondas.append(s)
    print(f"\n=== aguja `{aguja}` · total_count={tc} · pagina={len(items)}")
    print(f"    DOMINIO si={len(si)} · no={len(no)} · ya en la KB={s['ya_en_la_kb']} "
          f"· mediana ★={s['mediana_estrellas']}")
    for f in si:  print(f"    ✅ {f['slug']} [{f['estrellas']}★] {'(YA)' if f['ya_en_la_kb'] else '🆕'} :: {f['desc'][:80]}")
    for f in no[:6]: print(f"    ❌ {f['slug']} [{f['estrellas']}★] anti={f['motivo']['clase_anti']} :: {f['desc'][:70]}")

res = {"serie": ID, "id_publicado": ID, "serie_pasada_anterior": serie_anterior,
       "campo_rotation_json": campo, "ids_por_debajo_del_campo": ID - campo,
       "regla": "obligacion 124: serie(N-1) del ARTEFACTO + 1, nunca la forma tipografica ni el campo",
       "colision_cruda": crudos, "colision_real": reales, "sondas": sondas}
json.dump(res, open("compose/pasada104_ruido_resultado.json","w"), indent=1, ensure_ascii=False)
print(f"\n  escrito compose/pasada104_ruido_resultado.json")
