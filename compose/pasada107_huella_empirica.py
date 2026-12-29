#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`107-M2` -- LA HUELLA EMPIRICA por familia, derivada del propio corpus. CERO RED.
Es el entregable real de la nominacion 2, y es lo que explica por que `107-P2b` se refuto por el
lado bajo: **el falsador que selle NO PODIA DISPARAR.**
   (a) las familias estan separadas por KILOBYTES, asi que una coincidencia EXACTA con la huella
       de otra familia es estructuralmente casi imposible;
   (b) y dentro de UNA familia el tamanyo varia +-2 B (salto de linea final), de modo que la
       igualdad exacta ni siquiera identifica a la propia familia.
🔑 Es la familia de `89-P1` de `retail`: una cota que se cumple (o se refuta) sin medir nada.
🔴 Y de paso: la huella «canonica» que selle para GPL-3.0 (32.607 B) sale de UN SOLO fichero que
   la 106 cito, y el propio corpus la contradice con 103 celdas cuya moda es 35.149 B.
"""
import re, json, collections, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEP = '.,\u00a0\u202f\u2009 '
RX = re.compile(r'(\d{1,3}(?:[' + SEP + r']\d{3})+|\d{3,6})\s*B\b')
FAM = {"CC0-1.0":[r'CC0(?:-1\.0)?'],"CC-BY-4.0":[r'CC[\s\-]?BY[\s\-]?4\.0'],
       "Apache-2.0":[r'Apache[\s\-]?2\.0'],"AGPL-3.0":[r'AGPL[\s\-]?3\.0'],
       "GPL-3.0":[r'(?<![A-Z])GPL[\s\-]?3\.0']}
CANON_SELLADA = {"CC0-1.0":7048,"CC-BY-4.0":18657,"Apache-2.0":11357,"AGPL-3.0":34523,"GPL-3.0":32607}
CONT=["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
      "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
h = collections.defaultdict(collections.Counter)
for f in CONT:
    for l in open(f, encoding='utf-8'):
        if not l.startswith('|'): continue
        for c in [x.strip() for x in l.strip().strip('|').split('|')]:
            fams=[k for k,ps in FAM.items() if any(re.search(p,c,re.I) for p in ps)]
            if "AGPL-3.0" in fams and "GPL-3.0" in fams and not re.search(r'(?<![A-Z])GPL[\s\-]?3\.0',c):
                fams.remove("GPL-3.0")
            bs=RX.findall(c)
            if len(fams)!=1 or len(bs)!=1: continue     # UNA familia y UN recuento: 107-D3
            h[fams[0]][int(re.sub('['+SEP+']','',bs[0]))]+=1
out={}
print("=== `107-M2` HUELLA EMPIRICA (solo celdas con UNA familia y UN recuento)")
for fam in FAM:
    tot=sum(h[fam].values()); moda,nmoda=h[fam].most_common(1)[0] if tot else (None,0)
    sellada=CANON_SELLADA[fam]
    # cluster +-3 B alrededor de la moda: el salto de linea final
    cluster=sum(n for b,n in h[fam].items() if moda is not None and abs(b-moda)<=3)
    print(f"\n--- {fam}: {tot} celdas, {len(h[fam])} tamanyos distintos")
    print(f"      MODA {moda} B (x{nmoda})  ·  cluster +-3 B = {cluster} ({cluster/tot:.2%})")
    print(f"      huella SELLADA en el sobre: {sellada} B  ->  "
          f"{'✅ coincide' if moda==sellada else f'🔴 DISCREPA en {abs(moda-sellada)} B'}")
    for b,n in h[fam].most_common(6): print(f"        {b:>7} B x{n}")
    out[fam]={"celdas":tot,"tamanyos_distintos":len(h[fam]),"moda":moda,"n_moda":nmoda,
              "cluster_mas_menos_3":cluster,"huella_sellada":sellada,
              "coincide_con_la_sellada":moda==sellada,
              "top":[[b,n] for b,n in h[fam].most_common(10)]}
sep=sorted((f,out[f]["moda"]) for f in out if out[f]["moda"])
print("\n=== separacion entre familias (por que la igualdad EXACTA no puede disparar)")
for i in range(len(sep)-1):
    print(f"    {sep[i][0]} {sep[i][1]} B  ->  {sep[i+1][0]} {sep[i+1][1]} B   "
          f"distancia {sep[i+1][1]-sep[i][1]} B")
json.dump({"107-M2_huella_empirica": out,
           "leccion": ("el falsador DURO de 107-P2b (igualdad exacta con la huella de otra familia) "
                       "no podia disparar: las familias distan kilobytes y dentro de una familia el "
                       "tamanyo varia +-2 B por el salto de linea final. Familia de 89-P1 de retail."),
           "gpl_discrepancia": {"sellada":32607,"moda_del_corpus":out["GPL-3.0"]["moda"],
                                "celdas":out["GPL-3.0"]["celdas"],
                                "nota":"la huella sellada sale de UN fichero citado por la 106; el corpus la contradice"}},
          open("compose/pasada107_huella_empirica.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada107_huella_empirica.json")
