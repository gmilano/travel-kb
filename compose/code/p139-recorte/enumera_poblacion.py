import re, json
DELIV = ["agents/top.md","repos/foundations.md","verticals/solutions.md"]
ALL   = DELIV + ["agents/trending.md","repos/trending.md","intel/market.md","intel/trends.md","compose/patterns.md"]
pat = re.compile(r'https://github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
BAD = {"apps","sponsors","features","topics","orgs","about","settings","marketplace"}
def slugs_of(line):
    out=set()
    for m in pat.finditer(line):
        o,r=m.group(1),m.group(2).rstrip(".,);:")
        if o.lower() in BAD: continue
        if r.endswith(".git"): r=r[:-4]
        out.add(f"{o}/{r}")
    return out
rows={}; prose={}
for f in ALL:
    for i,line in enumerate(open(f,encoding="utf-8"),1):
        st=line.lstrip()
        tgt = rows if st.startswith("|") else prose
        for s in slugs_of(line):
            tgt.setdefault(s,[]).append(f"{f}:{i}")
deliv_rows={}
for f in DELIV:
    for i,line in enumerate(open(f,encoding="utf-8"),1):
        if line.lstrip().startswith("|"):
            for s in slugs_of(line):
                deliv_rows.setdefault(s,[]).append(f"{f}:{i}")
print("slugs in ANY table row (8 files):", len(rows))
print("slugs ONLY in prose, never a row :", len(set(prose)-set(rows)))
print("slugs in a row of the 3 DELIVERABLE files:", len(deliv_rows))
json.dump({"filas_entregables": {k:v for k,v in sorted(deliv_rows.items())},
           "filas_todas": sorted(rows)},
          open("/tmp/claude-0/-home-user-globant-kb/f2c66343-83ac-5989-97b8-d7fe640abbea/scratchpad/filas.json","w"),indent=1)
