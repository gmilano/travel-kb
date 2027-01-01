import sys, os, re
cdir, lista = sys.argv[1], sys.argv[2]
slugs = [l.strip() for l in open(lista) if l.strip()]
# senales: familia declarada, y marcadores de MULTI / alcance / no-comercial
SIG = [
 ("SPDX", r"SPDX-License-Identifier:\s*([A-Za-z0-9referencias.\-+ ()]+)"),
 ("NC",   r"NonCommercial|Non-Commercial|NON-COMMERCIAL|\bNC\b"),
 ("CC0",  r"CC0|Creative Commons Zero|public domain dedication"),
 ("CCBY", r"Creative Commons Attribution"),
 ("APACHE", r"Apache License"),
 ("MIT",  r"Permission is hereby granted, free of charge"),
 ("BSDBODY", r"Redistribution and use in source and binary forms"),
 ("GPL",  r"GNU GENERAL PUBLIC LICENSE|GNU General Public License"),
 ("LGPL", r"GNU LESSER GENERAL PUBLIC|GNU Lesser General Public|LESSER GENERAL PUBLIC"),
 ("AGPL", r"GNU AFFERO|GNU Affero"),
 ("MPL",  r"Mozilla Public License"),
 ("EULA", r"End User Licen[cs]e|portfolio purposes only|All rights reserved"),
 ("MULTIHINT", r"dual licen|two licen|due licenze|except|portions of|third[- ]party|subject to the following additional"),
]
for s in slugs:
    matches = [f for f in os.listdir(cdir) if f.startswith(s.replace('/','_')+'__')]
    if not matches:
        print(f"### {s}\n  (SIN CUERPO)\n"); continue
    p = os.path.join(cdir, matches[0])
    t = open(p, encoding='utf-8', errors='replace').read()
    hits = [n for n,rx in SIG if re.search(rx, t)]
    head = [l.strip() for l in t.split('\n') if l.strip()][:3]
    print(f"### {s}  [{len(t)}B]")
    print(f"  CABECERA: {' | '.join(head)[:200]}")
    print(f"  SENALES : {','.join(hits)}")
    print()
