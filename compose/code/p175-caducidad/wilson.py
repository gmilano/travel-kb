import csv, datetime, math
hoy = datetime.date(2027,1,1)
n=0; k=0; meses=[]
with open('caducidad175_dedup.tsv') as f:
    for row in csv.reader(f, delimiter='\t'):
        if len(row) < 3 or row[1] != 'OK': continue
        try: d = datetime.datetime.strptime(row[2][:10], '%Y-%m-%d').date()
        except Exception: continue
        m = (hoy - d).days / 30.44
        meses.append((m, row[0]))
        n += 1
        if m > 12: k += 1
p = k/n
z = 1.959963985
den = 1 + z*z/n
centro = (p + z*z/(2*n))/den
semi = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
lo, hi = centro-semi, centro+semi
print(f"n resueltos (forma valida) = {n}")
print(f"> 12 meses: k = {k}  =>  p = {p*100:.1f} %")
print(f"Wilson 95 % = [{lo*100:.1f} %, {hi*100:.1f} %]  semiamplitud = {semi*100:.1f} pp")
print(f"contiene el 26,9 %? {'SI' if lo <= 0.269 <= hi else 'NO'}")
print()
meses.sort(reverse=True)
print("los 8 mas rancios:")
for m,s in meses[:8]: print(f"  {m:6.1f} meses  {s}")
print(f"\nmediana: {sorted(x[0] for x in meses)[n//2]:.1f} meses")
print(f"empujados en los ultimos 30 dias: {sum(1 for m,_ in meses if m <= 1)}")
