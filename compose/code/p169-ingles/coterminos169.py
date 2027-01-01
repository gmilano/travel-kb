#!/usr/bin/env python3
# Paso 1: co-terminos POR NUMERO DE REPOSITORIOS (contar ocurrencias de token infla).
import json,re,sys,glob
PARA=set('the a an of for and to in with on your you this that it is are be by from as at or my our their i we using use used build built simple easy free open source project repository repo library app application tool kit based data api server client web site website code python javascript typescript go rust java php ruby html css framework platform system service management manager list awesome example examples demo test tests new all not no can how what when all'.split())
for f in sorted(glob.glob('res_*.json')):
    t=f[4:-5].replace('_',' ')
    d=json.load(open(f)); items=d.get('items',[])
    conteo={}
    for r in items:
        txt=f"{r['full_name']} {r.get('description') or ''}".lower()
        toks=set(w for w in re.findall(r'[a-z\u4e00-\u9fff]{3,}',txt) if w not in PARA)
        for w in toks: conteo[w]=conteo.get(w,0)+1
    top=sorted(conteo.items(),key=lambda x:-x[1])[:18]
    print(f"=== {t} (n={len(items)}) ===")
    print('  '.join(f'{w}:{c}' for w,c in top))
    print()
