#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🥇🥇 `102-P1`: EL BARRIDO EN CASTELLANO Y PORTUGUES -- pasada 102. Nominacion 2 de la 101.

La 101 midio que el canal `gh api search/repositories` + `pushed:>` SI alcanza inventario
regional que 18 pasadas de consulta obligada no vieron (destapo Iran y China), **pero se
corrio SOLO EN INGLES**. La nominacion 2 pide repetirlo con las seis consultas literales:
   reservas · agencia de viajes · facturacion · turismo · passagens · hospedagem

🔴 LO QUE LA SONDA DE RUIDO #42 YA MIDIO, ANTES DE ESTE BARRIDO (obligacion 114, y es la
   razon de ser de correr la sonda primero): la aguja `reservas` devuelve `total_count`
   **37.184** y `pertenece()` la clasifica **FUERTE 26 de 30** -- y casi todas son
   RESERVA DE AULAS, DE LABORATORIOS Y DE SALAS DE REUNION, no de viaje.
   🔑 **En castellano `reserva` es la palabra generica de reservar CUALQUIER recurso.**
   Por eso este barrido no puede leerse con `pertenece()` a secas: se exige **ademas** una
   palabra de viaje PROPIAMENTE DICHA, y se publica la tasa de colision.

ATRIBUCION REGIONAL: por el ARTEFACTO (idioma y marca de pais en descripcion/README o
servicio regional integrado), **NUNCA por antroponimo** -- regla heredada de la 101.
"""
import subprocess, json, re, sys, collections

CONSULTAS = ["reservas", "agencia de viajes", "facturacion", "turismo", "passagens", "hospedagem"]
DESDE = "2026-06-01"

# palabra de VIAJE propiamente dicha (no "reservar un recurso cualquiera")
VIAJE = ["viaje","viagem","turismo","turistic","tourism","travel","hotel","hoteler","hospedagem",
         "hospedaje","vuelo","voo","flight","aerolinea","airline","passagens","pasajes","itinerario",
         "itinerary","crucero","cruzeiro","agencia de viajes","tour","booking.com","airbnb","gds",
         "amadeus","sabre","despegar","latam airlines","aviancas","avianca","gol linhas","azul linhas"]
# lo que en castellano/portugues se "reserva" y NO es viaje -- el falso positivo medido por #42
NO_VIAJE = ["aula","aulas","laboratorio","laboratorios","sala","salas","cancha","consultorio",
            "restaurante","barberia","peluqueria","turno","turnos","cita","citas","pista",
            "equipamento","equipamentos","biblioteca","coworking","quadra","espaco","espacio"]
PAIS = {"LATAM": ["argentina","brasil","brazil","chile","colombia","mexico","méxico","peru","perú",
                  "uruguay","paraguay","bolivia","ecuador","venezuela","costa rica","panama","panamá",
                  "guatemala","honduras","nicaragua","salvador","republica dominicana","cuba",
                  "utfpr","unam","udea","sena","senac","usp","unicamp","itba","utn","puc"],
        "EMEA":  ["españa","espana","spain","portugal","madrid","barcelona","lisboa","france",
                  "deutschland","italia","iran","irán","turkey","türkiye","egypt","nigeria","kenya",
                  "south africa","morocco","maroc","uae","dubai","saudi"],
        "APAC":  ["china","中国","japan","日本","india","indonesia","vietnam","thailand","malaysia",
                  "philippines","korea","singapore","australia","taiwan","amap","高德"]}

def busca(q, desde=DESDE, per_page=30):
    cmd = ["gh","api","-X","GET","search/repositories",
           "-f", f"q={q} pushed:>{desde}", "-f","per_page="+str(per_page), "-f","page=1",
           "-f","sort=stars","-f","order=desc"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  🔴 fallo de la API en `{q}`: {r.stderr.strip()[:160]}"); return [], None
    try: d = json.loads(r.stdout)
    except Exception: return [], None
    if not isinstance(d, dict) or "items" not in d:          # `89-D8`: chequeo de FORMA
        print(f"  🔴 respuesta sin `items` en `{q}`"); return [], None
    return d.get("items") or [], d.get("total_count")

def es_viaje(slug, desc, topics):
    t = f"{slug} {desc or ''} {' '.join(topics or [])}".lower()
    hay = [w for w in VIAJE if w in t]
    estorbo = [w for w in NO_VIAJE if re.search(rf'\b{re.escape(w)}\b', t)]
    return hay, estorbo

def region_por_artefacto(slug, desc, topics):
    t = f"{desc or ''} {' '.join(topics or [])}".lower()
    marcas = {}
    for reg, ws in PAIS.items():
        g = [w for w in ws if w in t]
        if g: marcas[reg] = g
    return marcas

if __name__ == "__main__":
    corpus = "".join(open(f, encoding="utf-8").read() for f in
        ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"])
    vistos, res = {}, {"consultas": {}, "desde": DESDE}
    for q in CONSULTAS:
        items, tc = busca(q)
        nuevos, colision, ya = [], [], []
        for i in items:
            slug = i["full_name"]; desc = i.get("description") or ""
            topics = i.get("topics") or []
            hay, estorbo = es_viaje(slug, desc, topics)
            fila = {"slug": slug, "stars": i.get("stargazers_count"),
                    "lic_api": (i.get("license") or {}).get("spdx_id"),
                    "desc": desc[:160], "pushed": (i.get("pushed_at") or "")[:10],
                    "viaje": hay, "estorbo": estorbo,
                    "region": region_por_artefacto(slug, desc, topics)}
            if slug in corpus: ya.append(fila)
            elif hay and not estorbo: nuevos.append(fila); vistos[slug] = fila
            else: colision.append(fila)
        res["consultas"][q] = {"total_count": tc, "pagina": len(items),
                               "nuevos_de_viaje": nuevos, "colision": colision, "ya_publicados": ya}
        print(f"\n=== `{q}` pushed:>{DESDE} · total_count={tc} · pagina={len(items)}")
        print(f"    NUEVOS de viaje={len(nuevos)} · COLISION de dominio={len(colision)} · ya en la KB={len(ya)}")
        for f in nuevos:
            print(f"    🆕 {f['slug']} [{f['stars']}*, api={f['lic_api']}, push {f['pushed']}]")
            print(f"        viaje={f['viaje']} region={f['region']}")
            print(f"        {f['desc'][:120]}")
        for f in colision[:5]:
            print(f"    ❌ {f['slug']} [{f['stars']}*] estorbo={f['estorbo'] or 'sin palabra de viaje'} :: {f['desc'][:70]}")
    res["distintos_nuevos"] = sorted(vistos)
    reg = collections.Counter()
    for s, f in vistos.items():
        if f["region"]: 
            for r in f["region"]: reg[r] += 1
        else: reg["SIN ATRIBUIR"] += 1
    print(f"\n{'='*80}\n  `102-P1a` REPOSITORIOS DE VIAJE NUEVOS Y DISTINTOS: {len(vistos)}")
    for s in sorted(vistos): print(f"     {s}  region={vistos[s]['region'] or 'SIN ATRIBUIR'}")
    print(f"  reparto regional POR ARTEFACTO: {dict(reg)}")
    res["reparto_regional"] = dict(reg)
    json.dump(res, open("compose/pasada102_barrido_resultado.json","w"), indent=1, ensure_ascii=False)
    print("\n  escrito compose/pasada102_barrido_resultado.json")
