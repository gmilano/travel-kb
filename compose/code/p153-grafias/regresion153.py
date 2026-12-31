import importlib.util, sys, os, glob
def carga(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

v4  = carga("v4",  "../p151-ambito/lector_v4_151.py")
v41 = carga("v41", "lector_v4_1_153.py")

DIRS = ["../p150-concesion/cuerpos", "../p152-fecha/cuerpos152", "../p152-fecha/cuerpos_nuevos"]
cuerpos = []
for d in DIRS:
    cuerpos += sorted(glob.glob(os.path.join(d, "*")))
cuerpos = [c for c in cuerpos if os.path.isfile(c)]
print(f"cuerpos en el corpus de regresion: {len(cuerpos)}")

# --- CONTROL DE INSTRUMENTO (152-D2): el lector tiene que DEVOLVER ALGO en un caso conocido.
otp = "../p152-fecha/cuerpos152/OpenTripPlanner_OpenTripPlanner__dev-2.x__LICENSE"
a_otp = v4.fam_of_v4(otp)[0]; b_otp = v41.fam_of_v4(otp)[0]
print(f"CONTROL OTP   v4={a_otp!r}  v4.1={b_otp!r}")
odoo = "cuerpos153/odoo_odoo__20.0__LICENSE"
if os.path.exists(odoo):
    print(f"CONTROL odoo  v4={v4.fam_of_v4(odoo)[0]!r}  v4.1={v41.fam_of_v4(odoo)[0]!r}")
no_vacio = sum(1 for c in cuerpos[:40] if v41.fam_of_v4(c)[0] not in ("NINGUNA","SIN_FAMILIA"))
print(f"CONTROL instrumento: v4.1 adjudica {no_vacio} de los primeros 40 (si fuese 0, el lector esta roto)")
print()

cambios = []
for c in cuerpos:
    try: a = v4.fam_of_v4(c)[0]
    except Exception as e: a = f"ERROR:{e}"
    try: b = v41.fam_of_v4(c)[0]
    except Exception as e: b = f"ERROR:{e}"
    if a != b:
        cambios.append((os.path.basename(c), a, b, c))

print(f"CUERPOS QUE CAMBIAN: {len(cambios)} de {len(cuerpos)}")
with open("regresion153.tsv","w") as f:
    f.write("cuerpo\tv4\tv4.1\truta\n")
    for n,a,b,r in cambios:
        f.write(f"{n}\t{a}\t{b}\t{r}\n")
        print(f"  {n}\n      v4   = {a}\n      v4.1 = {b}")
