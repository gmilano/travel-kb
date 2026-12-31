#!/usr/bin/env python3
# 148-P4. Vocabularios SELLADOS en compose/predictions_pasada148.md. No se amplian aqui.
import re
CONF = ["conform","cumplimiento","compliance","regulat","normativ","conforme"]
REG  = ["AI Act","GDPR","RGPD","IDD","EAA","NDC","PSD2","DMA","DSA","CCPA",
        "Reglamento (UE)","Directiva","Ley ","DGCA","EASA","FAA","CASA","TICO",
        "Cadastur","CIN","Local Law","STRA","antimonopolio","competencia","SERNAC","Profeco"]
txt = open("/home/user/travel-kb/compose/patterns.md", encoding="utf-8").read()
blocks = re.split(r'^## (?=Patrón \d+|Receta P\d+-\d+)', txt, flags=re.M)
tot = sin = 0; sinl = []; conl = []
for b in blocks[1:]:
    title = b.split("\n")[0].strip()[:70]
    low = b.lower()
    if not any(c in low for c in CONF): continue
    tot += 1
    if any(r.lower() in low for r in REG): conl.append(title)
    else: sin += 1; sinl.append(title)
print(f"bloques con palabra de conformidad: {tot}")
print(f"SIN regimen nombrado: {sin}  ({100*sin/tot:.1f} %)")
print(f"CON regimen nombrado: {tot-sin}")
print("\n-- SIN regimen (hasta 14):")
for t in sinl[:14]: print("  *", t)
print("\n-- CON regimen (control, hasta 5):")
for t in conl[:5]: print("  *", t)
