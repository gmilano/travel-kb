# 154-P5 -- CERO RED. Agrupa los cuerpos por sha256 y SEPARA los dos tipos de grupo:
#  (i) texto ESTANDAR VERBATIM  -> no es evidencia de nada (retail 89-D4: 45 repos comparten la GPL)
# (ii) cuerpo con NOMBRE PROPIO -> candidato a duplicado/renombrado real
import os, glob, hashlib, re
from collections import defaultdict
DIRS = ['p150-concesion/cuerpos','p151-ambito/cuerpos151','p152-fecha/cuerpos152',
        'p152-fecha/cuerpos_nuevos','p153-grafias/cuerpos153','p154-dos-canales/cuerpos154']
def slug_de(fn):
    b = os.path.basename(fn)
    b = re.sub(r'__[^_]*__[^_]*$', '', b)          # owner_repo__rama__GRAFIA
    return b
grupos = defaultdict(set); fich = defaultdict(list)
n = 0
for d in DIRS:
    for p in sorted(glob.glob(os.path.join(d, '*'))):
        if not os.path.isfile(p): continue
        n += 1
        h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        grupos[h].add(slug_de(p)); fich[h].append(p)
print("cuerpos: %d   sha256 distintos: %d" % (n, len(grupos)))

multi = {h: s for h, s in grupos.items() if len(s) > 1}
print("grupos con > 1 SLUG: %d" % len(multi))

# marcador de texto estandar verbatim
ESTANDAR = [r'GNU GENERAL PUBLIC LICENSE', r'GNU AFFERO GENERAL PUBLIC LICENSE',
            r'GNU LESSER GENERAL PUBLIC LICENSE', r'Apache License\s*\n?\s*Version 2\.0',
            r'Mozilla Public License Version 2\.0', r'CC0 1\.0', r'Creative Commons',
            r'Eclipse Public License', r'European Union Public Licence']
def es_verbatim(p):
    t = open(p, encoding='utf-8', errors='replace').read()
    # un texto estandar verbatim NO lleva titular propio en las primeras lineas
    cab = t[:400]
    tiene_titular = re.search(r'Copyright\s*(\(c\)|©)?\s*\d{4}', cab) or re.search(r'Copyright\s*(\(c\)|©)\s*\w', cab)
    for pat in ESTANDAR:
        if re.search(pat, t[:3000], re.I) and not tiene_titular:
            return True
    return False
tipo_i, tipo_ii = [], []
for h, slugs in sorted(multi.items(), key=lambda kv: -len(kv[1])):
    if es_verbatim(fich[h][0]): tipo_i.append((h, slugs))
    else: tipo_ii.append((h, slugs))
print("\n(i)  grupos de TEXTO ESTANDAR VERBATIM (no son evidencia): %d  -- cubren %d slugs"
      % (len(tipo_i), sum(len(s) for _, s in tipo_i)))
for h, s in tipo_i[:6]:
    print("     %s  %2d slugs  ej: %s" % (h[:12], len(s), sorted(s)[0]))
print("\n(ii) grupos con NOMBRE PROPIO (candidatos a duplicado/renombrado REAL): %d" % len(tipo_ii))
for h, s in tipo_ii:
    print("     %s  %2d slugs: %s" % (h[:12], len(s), ", ".join(sorted(s))))
