#!/usr/bin/env python3
"""pasada 124 (travel) -- nominacion 1: MARCA los 4 bloques de la clase
A_RECOMIENDA_MODULO_SIN_AVISO localizados por 124-M1.
Inserta de ABAJO ARRIBA para no mover las lineas aun no escritas, y VERIFICA la
cabecera esperada antes de escribir un solo byte; ABORTA si alguna no coincide.
"""
import os, sys

OBJETIVO = [
    (2918, "## Pasada 60 (2026-12-14) — dónde se enchufa la procedencia"),
    (3255, "## Plataformas verticales — addendum de la pasada 70"),
    (3516, "## Añadido pasada 78 (2026-12-19) — plataformas reales"),
    (4563, "## 2026-12-29 — pasada 105: el estrato de **CHANNEL MANAGER**"),
]

MARCA = (
    "\n"
    "> 🔴 **MARCA DE RETRACTACIÓN — pasada 124 (`124-P1`).** Este bloque recomienda **el módulo**\n"
    "> como sitio de la extensión de QloApps. **`Patrón 233` invalidó la premisa y `Receta P123-1`\n"
    "> la reemplaza:** el motor de reserva (`modules/hotelreservationsystem`) se entrega bajo un\n"
    "> **EULA comercial de Webkul Software Pvt. Ltd. que prohíbe las obras derivadas**, no bajo la\n"
    "> AFL-3.0 que este fichero publica. **Léase con `Receta P123-1` al lado.**\n"
)

def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    p = os.path.join(raiz, "verticals", "solutions.md")
    with open(p, encoding="utf-8") as fh:
        lineas = fh.read().split("\n")

    # --- VERIFICACION PREVIA: las cuatro cabeceras, ANTES de tocar nada ---
    fallos = []
    for n, prefijo in OBJETIVO:
        real = lineas[n - 1] if n - 1 < len(lineas) else "<FUERA DE RANGO>"
        if not real.startswith(prefijo):
            fallos.append((n, prefijo, real[:90]))
    if fallos:
        print("ABORTADO: cabecera(s) que no coinciden:")
        for n, esp, real in fallos:
            print(f"  linea {n}\n    esperado: {esp}\n    real:     {real}")
        sys.exit(1)
    print("VERIFICACION: las 4 cabeceras coinciden. Insertando de abajo arriba.")

    # --- INSERCION de ABAJO ARRIBA ---
    for n, _ in sorted(OBJETIVO, reverse=True):
        lineas.insert(n, MARCA.rstrip("\n"))
        print(f"  marcado bloque en linea {n}")

    with open(p, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lineas))
    print(f"ESCRITO: {p}")

if __name__ == "__main__":
    main()
