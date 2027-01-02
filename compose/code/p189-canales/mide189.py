import sys, json
try:
    d = json.load(sys.stdin)
    it = d.get("items") or []
    if not it:
        print("-\t-\t-\tSIN-ITEMS")
    else:
        i = it[0]
        lic = (i.get("license") or {}).get("spdx_id") or "NULO"
        print("\t".join([str(i.get("stargazers_count")),
                         (i.get("pushed_at") or "-")[:10],
                         lic,
                         str(i.get("full_name"))]))
except Exception as e:
    print("ERR\tERR\tERR\t%s" % type(e).__name__)
