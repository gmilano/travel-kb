#!/usr/bin/env python3
# -I safe, STDLIB ONLY (pasada 52). Motor del umbral 80/20 de uso de series de franjas
# (use-it-or-lose-it) + la variante de devolucion del 10% del SI 2026/657 del Reino Unido.
# Autoridades (SECUNDARIAS, ver G52-*): WASG Ed.4 (vig. 2025-08-01); Reg. (CEE) 95/93 art.10;
# SI 2026/657 (RU, vig. 2026-06-19); reglas AFAC/AICM nivel 3 (MX, 2026).
import sys

def usage_ratio(planned, operated):
    """Cociente de uso de una serie. operated <= planned por construccion del dato."""
    if planned <= 0:
        raise ValueError("una serie sin operaciones planificadas no es una serie")
    if operated < 0 or operated > planned:
        raise ValueError("operadas fuera de rango [0, planificadas]")
    return operated / planned

def retains_historic(planned, operated, threshold=0.80, returned=0, allowance=0.0):
    """Devuelve (retiene: bool, ratio_efectivo: float).
    `returned` = franjas devueltas al coordinador dentro del plazo; `allowance` = fraccion
    de la serie que puede devolverse sin contar como no-uso (RU 2026: 0.10; base 95/93: 0.0).
    Las devueltas amparadas por la franquicia salen del DENOMINADOR, no cuentan como usadas."""
    if returned < 0 or returned > planned:
        raise ValueError("devueltas fuera de rango")
    covered = min(returned, int(planned * allowance + 1e-9))
    denom = planned - covered
    if denom <= 0:
        return True, 1.0           # serie integramente devuelta bajo franquicia
    ratio = operated / denom
    return ratio >= threshold - 1e-9, ratio

def main():
    T = [
        # (nombre, planned, operated, threshold, returned, allowance, espera_retiene)
        ("95/93 base: justo en el umbral",        100, 80, 0.80, 0,  0.00, True),
        ("95/93 base: un vuelo por debajo",       100, 79, 0.80, 0,  0.00, False),
        ("95/93 base: uso pleno",                 100,100, 0.80, 0,  0.00, True),
        ("RU 2026/657: 10% devuelto, 72 operadas",100, 72, 0.80, 10, 0.10, True),
        ("RU 2026/657: 10% devuelto, 71 operadas",100, 71, 0.80, 10, 0.10, False),
        ("RU 2026/657: devuelve 20, solo 10 ampar",100,72, 0.80, 20, 0.10, True),
        ("MX AFAC nivel 3: 80% exacto",           600,480, 0.80, 0,  0.00, True),
        ("MX AFAC nivel 3: 79.83%",               600,479, 0.80, 0,  0.00, False),
        ("serie corta impar",                       7,  6, 0.80, 0,  0.00, True),
        ("serie corta impar, limite",                7,  5, 0.80, 0,  0.00, False),
        ("serie integramente devuelta",           100,  0, 0.80,100, 1.00, True),
    ]
    ok = fail = 0
    for name, p, o, th, r, al, exp in T:
        got, ratio = retains_historic(p, o, th, r, al)
        good = (got == exp)
        ok += good; fail += (not good)
        print(f"  [{'OK ' if good else 'FAIL'}] {name:40} ratio={ratio:.4f} retiene={got} esperado={exp}")
    print(f"  --> {ok} aserciones en verde, {fail} en rojo")

    print("\n  CONTROLES NEGATIVOS (tienen que fallar):")
    neg = 0
    for args, why in [((0, 0), "serie vacia"), ((100, 101), "operadas > planificadas"),
                      ((100, -1), "operadas negativas")]:
        try:
            usage_ratio(*args); print(f"  [FAIL] {why}: NO lanzo excepcion")
        except ValueError:
            print(f"  [OK ] {why}: rechazado correctamente"); neg += 1
    try:
        retains_historic(100, 50, 0.80, 200, 0.10); print("  [FAIL] devueltas > planificadas: NO lanzo")
    except ValueError:
        print("  [OK ] devueltas > planificadas: rechazado correctamente"); neg += 1
    print(f"  --> {neg}/4 controles negativos fallan como deben")
    return 0 if fail == 0 and neg == 4 else 1

if __name__ == "__main__":
    sys.exit(main())
