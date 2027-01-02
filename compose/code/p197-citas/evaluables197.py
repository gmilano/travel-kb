#!/usr/bin/env python3
# pasada 197 -- PRE-SELLO. De las 937 citas de prosa, cuantas son EVALUABLES:
# la linea que cita nombra ademas >=1 token (slug en backticks o fragmento en comillas)
# que se puede buscar en la linea citada.  CERO RED.
import subprocess, os, re, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
CONT = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
PREP = {'agents/trending.md','repos/trending.md'}
cita = re.compile(r'((?:agents|repos|verticals|intel|compose)/[A-Za-z0-9_./-]+\.md):(\d+)')
# tokens: `algo/algo` (slug), `algo` con punto o barra, y <<fragmento>>
tok_bt = re.compile(r'`([^`]{3,60})`')
tok_gu = re.compile(r'\u00ab([^\u00bb]{3,80})\u00bb')
def tokens(ln):
    out = []
    for t in tok_bt.findall(ln) + tok_gu.findall(ln):
        t = t.strip()
        # descartar el propio fichero:linea y los ids de cota/defecto/patron
        if cita.search(t): continue
        if re.fullmatch(r'\d{2,3}-[PDGFR]\d+', t): continue
        if re.fullmatch(r'Patr\u00f3n \d+|Receta [\w-]+', t): continue
        if len(t) >= 3: out.append(t)
    return out
ev = collections.Counter(); noev = collections.Counter()
for f in CONT:
    for i, ln in enumerate(open(f, encoding='utf-8').read().splitlines(), 1):
        for dest, n in cita.findall(ln):
            if not dest in CONT: continue
            grupo = 'PREPENDE' if dest in PREP else 'APENDA'
            (ev if tokens(ln) else noev)[grupo] += 1
print(f"{'grupo':10s} {'EVALUABLES':>11s} {'no evaluables':>14s} {'total':>7s}")
for g in ('PREPENDE','APENDA'):
    print(f"{g:10s} {ev[g]:11d} {noev[g]:14d} {ev[g]+noev[g]:7d}")
print(f"{'TOTAL':10s} {sum(ev.values()):11d} {sum(noev.values()):14d} {sum(ev.values())+sum(noev.values()):7d}")
print("\nFIN")
