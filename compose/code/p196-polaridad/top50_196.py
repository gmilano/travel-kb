#!/usr/bin/env python3
# pasada 196 -- 196-P3. Los 50 SLUG mas citados + evidencia para adjudicar A MANO (190-P1).
# CERO RED. No decide: reune evidencia.  Usa el NOMBRE de la entidad, no su locus (roto en trending).
import subprocess, os, re, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
CONT=['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
      'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
filas=[l.split('\t') for l in open('compose/code/p195-indice/entidades195.tsv',encoding='utf-8').read().splitlines()[1:]]
slugs=sorted([f for f in filas if f[0]=='SLUG'], key=lambda f:-int(f[2]))[:50]
texto={f:open(f,encoding='utf-8').read() for f in CONT}
# senyales que AYUDAN a adjudicar (no deciden)
SEN=[('NO_EXISTE',r'NO EXISTE|no existe'),('422',r'\b422\b'),('FUERA_DOMINIO',r'fuera del dominio|no es del dominio'),
     ('ALUCINA',r'alucinad|inventad|no lo devuelve ninguna'),('CONTROL_NEG',r'control negativo')]
out=[]
for clase,ent,ap,primero,ultimo in slugs:
    ctx=[]
    for f in CONT:
        for m in re.finditer(re.escape(ent), texto[f], re.I):
            ini=max(0,m.start()-260); fin=m.end()+260
            ctx.append(texto[f][ini:fin])
            if len(ctx)>=40: break
        if len(ctx)>=40: break
    blob=' '.join(ctx)
    hits=[k for k,p in SEN if re.search(p,blob,re.I)]
    out.append(dict(slug=ent,apariciones=int(ap),senyales=hits))
json.dump(out,open('compose/code/p196-polaridad/top50_196.json','w'),ensure_ascii=False,indent=1)
print(f"{'#':>3} {'apar':>5}  {'slug':48s} senyales en su contexto")
for i,o in enumerate(out,1):
    print(f"{i:3d} {o['apariciones']:5d}  {o['slug'][:48]:48s} {','.join(o['senyales'])}")
print("FIN 50")
