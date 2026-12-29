#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`105-P2a`/`105-P2b` RE-DERIVADAS CON LIGADURA POR ADYACENCIA -- pasada 105 (travel).

🔴 `105-D3`, MI DEFECTO: ligar `bs[0]` con `hs[0]` es ligar POR POSICION EN LA LINEA, y eso
   NO ES UNA LIGADURA. Casos medidos, los tres en el corpus y los tres MIOS, no de la KB:
     · `agents/top.md:5122` dice «142 B de README.md Y 1.070 B de LICENSE (MIT, 21e72a1444df)»
       => ligue el tamanyo del README a la huella de la LICENCIA.
     · `agents/top.md:6295` dice «MIT + AVISO DE TERCERO de 254 B · 1.338 B · huella de cuerpo»
       => ligue el aviso de tercero al cuerpo.
   Familia de `89-D7` de retail (un valor de la MISMA FORMA admitido como clave) y de `104-D2`.
   ⇒ AQUI la ligadura es POR ADYACENCIA: los bytes y la huella deben estar a <= VENTANA
     caracteres y SIN otra cifra de bytes entre medias. Se publican LAS DOS mediciones.
"""
import re, json, os, collections, statistics, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "compose"))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
PERMISIVAS = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","ISC","Unlicense"}
GUARDIA_B, VENTANA = 900, 40
RX_B = re.compile(r'(?<![\d.])(\d{1,3}(?:[. ]\d{3})+|\d+)\s*B\b')
RX_H = re.compile(r'`(?:sha256₂₄\s*)?([0-9a-f]{12})[0-9a-f]*`')
FAM = re.compile(r'\b(MIT|Apache-2\.0|BSD-3-Clause|BSD-2-Clause|ISC|Unlicense)\b')
def num(s): return int(s.replace(".","").replace(",","").replace(" ",""))

ligados, huerfanos = [], 0
for f in CONT:
    for ln, linea in enumerate(open(f, encoding="utf-8").read().splitlines(), 1):
        bs = [(m.start(), m.end(), num(m.group(1))) for m in RX_B.finditer(linea)]
        hs = [(m.start(), m.end(), m.group(1)) for m in RX_H.finditer(linea)]
        if not bs or not hs: continue
        fams = FAM.findall(linea)
        if not fams: continue
        slug = re.search(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', linea)
        for hi, hf, h in hs:
            # la cifra de bytes ADYACENTE: la mas cercana, y sin otra cifra de bytes entre medias
            cand = sorted(bs, key=lambda b: min(abs(b[0]-hf), abs(hi-b[1])))
            if not cand: continue
            bi, bf, val = cand[0]
            dist = min(abs(bi-hf), abs(hi-bf))
            interpuesta = any(b is not cand[0] and min(bi,hi) < b[0] < max(bf,hf) for b in bs)
            if dist > VENTANA or interpuesta:
                huerfanos += 1; continue
            ligados.append({"f": f, "linea": ln, "familia": fams[0], "bytes": val, "huella": h,
                            "slug": slug.group(1) if slug else None, "distancia": dist,
                            "texto": linea.strip()[:150]})

print("=== LIGADURA POR ADYACENCIA (`105-D3` arreglado en el artefacto, obligacion 126)")
print(f"    pares (bytes, huella) LIGADOS ....... {len(ligados)}")
print(f"    huellas DESCARTADAS por distancia o cifra interpuesta: {huerfanos}")
print(f"    suma = {len(ligados)+huerfanos} (obligacion 118)")

perm = [x for x in ligados if x["familia"] in PERMISIVAS]
por_h = {}
for x in perm: por_h.setdefault(x["huella"], x)
bajo_filas = [x for x in perm if x["bytes"] < GUARDIA_B]
bajo_fich  = {x["huella"]: x for x in bajo_filas}
p_filas = len(bajo_filas)/len(perm) if perm else 0.0
p_fich  = len(bajo_fich)/len(por_h) if por_h else 0.0
print(f"\n=== `105-P2a` RE-DERIVADA (bar <= 0,043 = 1 de 23 de la 104)")
print(f"    EN FILAS:    {len(bajo_filas)} de {len(perm)} = {p_filas:.4f}  ⇒ "
      f"{'ACIERTO' if p_filas <= 0.043 else 'REFUTADA'}")
print(f"    EN FICHEROS: {len(bajo_fich)} de {len(por_h)} = {p_fich:.4f}  ⇒ "
      f"{'ACIERTO' if p_fich <= 0.043 else 'REFUTADA'}")
print(f"    🔑 la unidad de la nominacion es CONCESIONES => la cifra que vale es la de FICHEROS")
for h, x in sorted(bajo_fich.items(), key=lambda kv: kv[1]["bytes"]):
    print(f"      ⚠️ {x['bytes']} B · `{h}` · {x['familia']} · {x['slug']}  ({x['f']}:{x['linea']}, d={x['distancia']})")
    print(f"         :: {x['texto'][:120]}")
print(f"\n=== FIRMA DE TAMANYO del permisivo LIGADO (n ficheros = {len(por_h)})")
bb = sorted(x["bytes"] for x in por_h.values())
print(f"    min {bb[0]} · p10 {bb[len(bb)//10]} · mediana {statistics.median(bb)} · max {bb[-1]}")
P2a = "ACIERTO" if p_fich <= 0.043 else "REFUTADA"

json.dump({"ligados": len(ligados), "huerfanos": huerfanos, "ventana": VENTANA,
           "105-P2a_REDERIVADA": {"bar": "<= 0.043", "en_filas": round(p_filas,4),
                                  "en_ficheros": round(p_fich,4), "unidad_valida": "ficheros",
                                  "n_ficheros": len(por_h), "marcados": len(bajo_fich),
                                  "estado": P2a, "detalle": list(bajo_fich.values())},
           "firma": {"min": bb[0], "mediana": statistics.median(bb), "max": bb[-1]}},
          open("compose/pasada105_guardia_ligada.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada105_guardia_ligada.json")
