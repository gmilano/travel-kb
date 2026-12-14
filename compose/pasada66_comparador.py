#!/usr/bin/env python3
"""Pasada 66 - comparador simetrico de dos serializaciones del mismo valor.
Lee bytes por stdin-free: recibe rutas ya extraidas por git cat-file.
NO ejecuta codigo de terceros: solo parsea datos."""
import json, sys, os, hashlib, collections

try:
    import yaml
    YAML_VER = yaml.__version__
except ImportError:
    print("FATAL: sin PyYAML"); sys.exit(2)

def canon(obj, strict):
    """strict=True conserva el TIPO de la clave; strict=False la pasa a texto."""
    if isinstance(obj, dict):
        return {(f"{type(k).__name__}:{k}" if strict else str(k)): canon(v, strict)
                for k, v in obj.items()}
    if isinstance(obj, list):
        return [canon(v, strict) for v in obj]
    return obj

def tree_hash(obj, strict=False):
    s = json.dumps(canon(obj, strict), sort_keys=True, separators=(',', ':'), ensure_ascii=False)
    return hashlib.sha256(s.encode('utf-8')).hexdigest()[:12], len(s)

def keytypes(obj, path="$", out=None):
    """Mapa camino -> multiconjunto de tipos de clave, para medir la inferencia de YAML."""
    if out is None: out = {}
    if isinstance(obj, dict):
        out[path] = collections.Counter(type(k).__name__ for k in obj)
        for k, v in obj.items(): keytypes(v, f"{path}.{k}", out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj): keytypes(v, f"{path}[{i}]", out)
    return out

def walk(obj, path="$"):
    """Produce {path: (type, scalar_or_None)} para todo nodo."""
    out = {}
    if isinstance(obj, dict):
        out[path] = ('dict', None)
        for k in obj:
            out.update(walk(obj[k], f"{path}.{k}"))  # clave a texto en el camino
    elif isinstance(obj, list):
        out[path] = ('list', len(obj))
        for i, v in enumerate(obj):
            out.update(walk(v, f"{path}[{i}]"))
    else:
        out[path] = (type(obj).__name__, obj)
    return out

def compare(a, b):
    """Simetrico: cuenta las DOS direcciones por separado."""
    wa, wb = walk(a), walk(b)
    ka, kb = set(wa), set(wb)
    only_a = sorted(ka - kb)
    only_b = sorted(kb - ka)
    type_diff, val_diff = [], []
    for p in sorted(ka & kb):
        ta, va = wa[p]; tb, vb = wb[p]
        if ta != tb:
            type_diff.append((p, ta, tb))
        elif va != vb:
            val_diff.append((p, va, vb))
    return dict(only_a=only_a, only_b=only_b, type_diff=type_diff,
                val_diff=val_diff, n_a=len(wa), n_b=len(wb))

# --- CONTROLES, asertados ANTES de tocar el corpus (leccion P56/pasada 55) ---
def _controls():
    assert compare({"a": 1}, {"a": 1})["only_a"] == [] , "C1 identidad"
    c2 = compare({"a": 1}, {"a": "1"})
    assert len(c2["type_diff"]) == 1, "C2 tipo int vs str debe verse"
    c3 = compare({"a": 1, "b": 2}, {"a": 1})
    assert c3["only_a"] == ["$.b"] and c3["only_b"] == [], "C3 direccion A"
    c4 = compare({"a": 1}, {"a": 1, "b": 2})
    assert c4["only_b"] == ["$.b"] and c4["only_a"] == [], "C4 direccion B (simetria)"
    assert len(c3["only_a"]) == len(c4["only_b"]), "C5 simetria de conteo"
    c6 = compare({"a": 1, "b": 2}, {"b": 2, "a": 1})
    assert c6["only_a"] == [] and c6["val_diff"] == [], "C6 orden NO es divergencia (rama e)"
    c7 = compare({"a": [1, 2]}, {"a": [2, 1]})
    assert len(c7["val_diff"]) == 2, "C7 orden en LISTA si es divergencia"
    assert tree_hash({"a": 1, "b": 2})[0] == tree_hash({"b": 2, "a": 1})[0], "C8 hash estable al orden"
    assert tree_hash({"a": 1})[0] != tree_hash({"a": "1"})[0], "C9 hash distingue tipo"
    assert tree_hash({200: "x"}, strict=False)[0] == tree_hash({"200": "x"}, strict=False)[0], "C10 laxa casa clave int con str"
    assert tree_hash({200: "x"}, strict=True)[0] != tree_hash({"200": "x"}, strict=True)[0], "C11 estricta NO casa clave int con str"
    kt = keytypes({"a": {200: 1, "201": 2}})
    assert kt["$.a"] == collections.Counter({"int": 1, "str": 1}), "C12 keytypes ve claves mixtas"
    return 12

n = _controls()
print(f"CONTROLES: {n}/12 asertados ANTES del corpus | PyYAML {YAML_VER} | CPython {sys.version.split()[0]}")

base = sys.argv[1]
jdir, ydir = os.path.join(base, 'json'), os.path.join(base, 'yaml')
jfiles = sorted(os.listdir(jdir))
yfiles = sorted(os.listdir(ydir))
ymap = {f.lower(): f for f in yfiles}

rows, unclass = [], []
for jf in jfiles:
    stem = jf[:-5] if jf.endswith('.json') else jf
    want = stem + '.yaml'
    yf = ymap.get(want.lower())
    if yf is None:
        unclass.append((jf, 'gemelo ausente', '')); continue
    exact = (yf == want)
    jp, yp = os.path.join(jdir, jf), os.path.join(ydir, yf)
    jb, yb = open(jp, 'rb').read(), open(yp, 'rb').read()
    try:
        ja = json.loads(jb.decode('utf-8'))
    except Exception as e:
        unclass.append((jf, 'no parsea JSON', f"{type(e).__name__}: {str(e)[:70]}")); continue
    try:
        ya = yaml.safe_load(yb.decode('utf-8'))
    except Exception as e:
        unclass.append((yf, 'no parsea YAML', f"{type(e).__name__}: {str(e)[:70]}")); continue
    hj, sj = tree_hash(ja, strict=False); hy, sy = tree_hash(ya, strict=False)
    hjs, _ = tree_hash(ja, strict=True);   hys, _ = tree_hash(ya, strict=True)
    d = compare(ja, ya)
    ktj, kty = keytypes(ja), keytypes(ya)
    kt_paths = sorted(p for p in set(ktj) & set(kty) if ktj[p] != kty[p])
    rows.append(dict(stem=stem, exact_name=exact, jb=len(jb), yb=len(yb),
                     hj=hj, hy=hy, sj=sj, sy=sy, d=d, hjs=hjs, hys=hys,
                     kt_paths=kt_paths,
                     text_equal=(jb == yb), tree_equal=(hj == hy),
                     tree_equal_strict=(hjs == hys)))

print(f"\nPARES CLASIFICADOS: {len(rows)}   NO CLASIFICABLES: {len(unclass)}")
for u in unclass:
    print(f"  [NO CLASIFICABLE] {u[0]} :: {u[1]} :: {u[2]}")

div = [r for r in rows if not r['tree_equal']]
print(f"\nARBOL IDENTICO: {len(rows)-len(div)}/{len(rows)}   ARBOL DIVERGENTE: {len(div)}/{len(rows)}")
print(f"TEXTO IDENTICO: {sum(1 for r in rows if r['text_equal'])}/{len(rows)}")
print(f"NOMBRE EXACTO:  {sum(1 for r in rows if r['exact_name'])}/{len(rows)}")
ds = [r for r in rows if not r['tree_equal_strict']]
print(f"\n>>> NORMALIZACION ESTRICTA (tipo de clave conservado): divergen {len(ds)}/{len(rows)}")
print(f">>> NORMALIZACION LAXA   (clave a texto):              divergen {len(div)}/{len(rows)}")
nkt = [r for r in rows if r['kt_paths']]
print(f">>> PARES CON TIPO DE CLAVE DISCREPANTE: {len(nkt)}/{len(rows)}")
tot_kt = sum(len(r['kt_paths']) for r in rows)
print(f">>> CAMINOS CON TIPO DE CLAVE DISCREPANTE (total): {tot_kt}")
for r in nkt[:4]:
    print(f"    {r['stem']}: {len(r['kt_paths'])} caminos, p.ej. {r['kt_paths'][:3]}")

bigger = collections.Counter()
for r in rows:
    bigger['json' if r['d']['n_a'] > r['d']['n_b'] else ('yaml' if r['d']['n_b'] > r['d']['n_a'] else 'igual')] += 1
print(f"NODOS: json>yaml={bigger['json']}  yaml>json={bigger['yaml']}  igual={bigger['igual']}")

if div:
    print("\n=== PARES DIVERGENTES, detalle crudo ===")
    for r in div:
        d = r['d']
        print(f"\n--- {r['stem']}  (json {r['jb']}B arbol {r['hj']} | yaml {r['yb']}B arbol {r['hy']})")
        print(f"    nodos json={d['n_a']} yaml={d['n_b']} | solo_json={len(d['only_a'])} solo_yaml={len(d['only_b'])} tipo={len(d['type_diff'])} valor={len(d['val_diff'])}")
        for p in d['only_a'][:6]: print(f"      SOLO EN JSON: {p}")
        for p in d['only_b'][:6]: print(f"      SOLO EN YAML: {p}")
        for p, ta, tb in d['type_diff'][:6]: print(f"      TIPO: {p}  json={ta} yaml={tb}")
        for p, va, vb in d['val_diff'][:6]:
            print(f"      VALOR: {p}\n         json={repr(va)[:110]}\n         yaml={repr(vb)[:110]}")
