#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido de la pasada 103 (travel). Obligacion 114: SE EJECUTA, NO SE PREDICE,
y se corre ANTES que las ocho consultas obligadas.

EL ID SE DERIVA EN CODIGO. 🔴 Y la regla de FLOTA, aplicada literal, DA MAL AQUI:
`rotation.json` dice `travel: 23`; el maximo de CUALQUIER "#NNN" leido en los .md es
**#238**, con lo que max(23, 238)+1 daria **#239**. **#238 es de la numeracion
ABANDONADA de la pasada 77** (`compose/predictions_pasada77.md`: *"Cabeza medida #238
(la 76 uso #232 y #233-#238)"*). La 99 ya se tropezo con esto (`99-D5`) y dejo el
refinamiento: **el maximo se toma de la SERIE VIVA.**
🔴 **Y ESTA PASADA MIDE QUE EL ANCLA DE LA 99 -- "LA FORMA DE PUBLICACION DEL ROTULO" --
   NO BASTA** (`103-D1`): anclando en la forma, la serie viva sale
   `[10..24, 29..42, 232, 233, 239, 241]` y el maximo da **#241 => #242**. **La
   numeracion abandonada se publico EXACTAMENTE EN LA MISMA FORMA**
   (`**Censo de ruido #239-#240.**` en `agents/trending.md`,
   `**Censo de ruido #233-#238...**` en `repos/trending.md`). 🔑 **Una forma
   tipografica no distingue dos series: lo unico que las distingue es la
   CONTINUIDAD con la pasada anterior**, y esa no se lee de la prosa sino del
   ARTEFACTO DE RESULTADO de la pasada N-1 (`pasada102_ruido_resultado.json`,
   campo `serie` = 42). ⇒ **ID = serie(N-1) + 1 = #43**, y se COMPRUEBA que no
   este usado en ningun .md antes de publicarlo.
🔑 Tercera vez que la regla de flota falla aqui, y cada vez por un mecanismo
   distinto: el campo va por debajo (99), la prosa que ADVIERTE se lee como dato
   (99-D5), y ahora la FORMA no separa dos series (103-D1).

AGUJAS (obligacion 114: el canal que produce es el nombre acunyado de un artefacto que
YA SE TIENE). Esta pasada mide el ruido de la NOMINACION 2 -- el barrido CJK -- antes
de correrla, mas la palabra que el diccionario de anti-dominio tiene que separar:
   `pertenece`   -- nombre propio de funcion, largo: control de ACRONIMO
   `旅游`         -- "turismo" en chino: mide si `gh api` indexa CJK EN ABSOLUTO,
                     que es el riesgo declarado de antemano de la nominacion 2
   `Gran Turismo` -- el homonimo medido de `102-D2`: cuantifica la colision que el
                     diccionario de anti-dominio debe cazar
🔴 Se imprimen tambien los NO, con su descripcion (`100-D5` / `Patron 136`).
"""
import subprocess, json, re, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
# FORMA DE PUBLICACION del rotulo vivo: encabezado o blockquote, no prosa que lo cita
RE_VIVA = [re.compile(r'^#{2,4}[^\n]{0,80}?Serie de ruido\s*`?#(\d{1,4})', re.M),
           re.compile(r'^>\s*\*\*Serie de ruido\s*`?#(\d{1,4})', re.M),
           re.compile(r'^\*\*Censo de ruido\s*#(\d{1,4})', re.M)]
RE_CUALQUIERA = re.compile(r'[Ss]erie de ruido[^\n]{0,40}?#(\d{1,4})')

vivos, cualquiera = set(), set()
for f in CONTENIDO:
    t = open(f, encoding='utf-8').read()
    for r in RE_VIVA: vivos.update(int(x) for x in r.findall(t))
for r, d, fs in os.walk("."):
    if ".git" in r.split(os.sep): continue
    for x in fs:
        if x.endswith(".md"):
            cualquiera.update(int(m) for m in RE_CUALQUIERA.findall(
                open(os.path.join(r, x), encoding='utf-8').read()))

CAMPO = 23
mx_vivo = max(vivos) if vivos else 0           # <- VARIANTE DESCARTADA (103-D1): da #242
PREV = json.load(open("compose/pasada102_ruido_resultado.json", encoding='utf-8'))["serie"]
ID = PREV + 1                                   # <- ADOPTADA: continuidad con la 102
# obligacion 115 / comprobacion de colision: el id no puede estar ya usado.
# 🔴 `103-D2`, MIO, CAZADO POR EL PROPIO CONTROL: la primera version marco #43 como
#    "YA USADO" senyalando `compose/predictions_pasada103.md` -- EL SOBRE DE ESTA MISMA
#    PASADA, que ANUNCIA el id. **Un chequeo de unicidad no distingue USAR un id de
#    ANUNCIARLO**, exactamente como `99-D5` no distinguia cometer un error de
#    denunciarlo y `96-D10`/`95-D8` antes. Se excluye el sello propio, por NOMBRE.
SELLO_PROPIO = "predictions_pasada103.md"
_usado = [os.path.join(r, x)
          for r, d, fs in os.walk(".") if ".git" not in r.split(os.sep)
          for x in fs if x.endswith(".md") and x != SELLO_PROPIO
          and re.search(r'#%d(?![0-9])' % ID, open(os.path.join(r, x), encoding='utf-8').read())]
assert not _usado, "id #%d YA USADO en %s" % (ID, _usado[:3])

AGUJAS = [("pertenece", "acronimo/nombre propio de funcion"),
          ("旅游", "turismo en chino: indexa gh api CJK?"),
          ("Gran Turismo", "homonimo medido de 102-D2")]
DOMINIO = ["travel","tourism","hotel","flight","airline","booking","itinerary","trip",
           "gtfs","transit","airport","hospitality","viaje","turismo","vuelo","reserva",
           "alojamiento","hoteler","aerolinea","pms","ota","gds","ndc","rail","ferry",
           "旅游","酒店","机票","旅行","hotel","旅館","航空","予約","여행","호텔","항공"]

def sonda(q):
    p = subprocess.run(["gh","api","-X","GET","search/repositories",
                        "-f", "q=" + q, "-f", "per_page=30"],
                       capture_output=True, text=True, timeout=120)
    if p.returncode != 0:
        return {"aguja": q, "error": (p.stderr or "")[:300]}
    d = json.loads(p.stdout or "{}")
    items = d.get("items", []) or []
    si, no = [], []
    for it in items:
        txt = ((it.get("full_name") or "") + " " + (it.get("description") or "")).lower()
        (si if any(w.lower() in txt for w in DOMINIO) else no).append(
            {"slug": it.get("full_name"), "estrellas": it.get("stargazers_count"),
             "desc": (it.get("description") or "")[:110]})
    return {"aguja": q, "total_count": d.get("total_count"),
            "devueltos": len(items), "DOMINIO_si": len(si), "DOMINIO_no": len(no),
            "si": si[:12], "no": no[:12]}

res = {"serie": ID, "id_publicado": ID, "campo_rotation_json": CAMPO,
       "serie_pasada_anterior": PREV,
       "VARIANTE_DESCARTADA_por_forma_daria": mx_vivo + 1,
       "maximo_SERIE_VIVA_en_contenido": mx_vivo,
       "ids_serie_viva": sorted(vivos),
       "maximo_de_CUALQUIER_mencion_en_todo_md": max(cualquiera) if cualquiera else 0,
       "ids_fuera_de_la_serie_viva": sorted(cualquiera - vivos),
       "regla": "max(campo, maximo de la SERIE VIVA en los 8 ficheros de contenido) + 1",
       "sondas": [sonda(a) for a, _ in AGUJAS],
       "proposito_agujas": {a: p for a, p in AGUJAS}}
print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open("compose/pasada103_ruido_resultado.json", "w", encoding='utf-8'),
          ensure_ascii=False, indent=1)
