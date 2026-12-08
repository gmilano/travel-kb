#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pass46_icvp_dual_model_router.py  —  travel-kb, 46.a pasada (2026-12-08)

QUE RESUELVE
------------
Las enmiendas al RSI (2005) adoptadas por la WHA77.17 (junio 2024) entraron en vigor el
2025-09-19. Desde esa fecha, un ICVP emitido por un Estado Parte VINCULADO debe ajustarse al
Modelo ICVP enmendado del ANEXO 6. Pero ONCE Estados notificaron su RECHAZO, y siguen
vinculados por el RSI (2005) SIN enmendar.

=> COEXISTEN DOS MODELOS DE CERTIFICADO. Un verificador que solo valide el Anexo 6 enmendado
   RECHAZARIA certificados legitimos, y eso no es un defecto de UX: es incumplimiento, porque
   el deber de ACEPTACION recae en el Estado de ENTRADA, no en el de emision.

Este modulo es la tabla de enrutamiento que ese hecho obliga a tener. Stdlib puro, sin red,
sin dato personal, sin credencial.

    python3 -I compose/pass46_icvp_dual_model_router.py

LIMITE DECLARADO: la lista de rechazantes es SECUNDARIA (ver intel/market.md, Gap register
pasada 46). El MECANISMO es verificable; cada nombre debe reconfirmarse contra las
notificaciones oficiales del depositario antes de una propuesta firmada.
"""

TOTAL_STATES_PARTIES = 196
BOUND_PER_SOURCE = 182          # cifra publicada para 2025-09-19
ENTRY_INTO_FORCE = "2025-09-19"

# Los once rechazantes, con region en el vocabulario CERRADO de esta KB.
REJECTORS = {
    "United States":  ("North America", False),
    "Canada":         ("North America", False),
    "Argentina":      ("LATAM",         False),
    "Brazil":         ("LATAM",         True),   # provisional: Art. 61, reversible por Art. 63
    "Austria":        ("EMEA",          False),
    "Czech Republic": ("EMEA",          False),
    "Germany":        ("EMEA",          False),
    "Israel":         ("EMEA",          False),
    "Italy":          ("EMEA",          False),
    "Netherlands":    ("EMEA",          False),
    "Philippines":    ("APAC",          False),
}

MODEL_AMENDED = "Anexo 6 ENMENDADO (WHA77.17)"
MODEL_2005    = "Anexo 6 del RSI (2005) SIN enmendar"


def issuing_model(state):
    """Que modelo gobierna un ICVP EMITIDO por `state`."""
    if state in REJECTORS:
        return MODEL_2005
    return MODEL_AMENDED


def verifier_must_accept(entry_state):
    """
    Que modelos debe aceptar un verificador operado por `entry_state`.
    LA RESPUESTA ES LA MISMA PARA TODOS, Y ESE ES EL HALLAZGO: ambos, siempre.
    """
    return [MODEL_AMENDED, MODEL_2005]


def validation_profile(entry_state):
    return {
        "entry_state": entry_state,
        "entry_state_bound": entry_state not in REJECTORS,
        "accepts": verifier_must_accept(entry_state),
        "amended_only_is_lawful": False,
        "why": ("El deber de aceptacion es del Estado de ENTRADA y alcanza a certificados "
                "emitidos bajo cualquiera de los dos modelos vigentes."),
    }


def region_census():
    out = {}
    for st, (reg, _prov) in REJECTORS.items():
        out.setdefault(reg, []).append(st)
    for reg in ("North America", "EMEA", "APAC", "LATAM"):
        out.setdefault(reg, [])
    return out


# Estados de NA considerados Partes del RSI para el calculo de cobertura regional.
NA_STATES_PARTIES = ["United States", "Canada", "Mexico"]


def main():
    print("=" * 78)
    print("ICVP — ENRUTADOR DE MODELO DUAL  (travel-kb, 46.a pasada, 2026-12-08)")
    print("=" * 78)
    print(f"Entrada en vigor de las enmiendas : {ENTRY_INTO_FORCE}")
    print(f"Estados Parte                     : {TOTAL_STATES_PARTIES}")
    print(f"Vinculados (cifra publicada)      : {BOUND_PER_SOURCE}")
    print(f"Rechazos notificados              : {len(REJECTORS)}")
    resid = TOTAL_STATES_PARTIES - BOUND_PER_SOURCE
    print(f"No vinculados por aritmetica      : {resid}"
          f"   <-- {resid} - {len(REJECTORS)} = {resid - len(REJECTORS)} SIN EXPLICAR por la lista de rechazos")
    print()

    print("-" * 78)
    print("1. CENSO DE RECHAZANTES POR REGION")
    print("-" * 78)
    cens = region_census()
    for reg in ("North America", "EMEA", "APAC", "LATAM"):
        sts = sorted(cens[reg])
        print(f"  {reg:<15} {len(sts):>2}  {', '.join(sts) if sts else '(ninguno)'}")
    print()

    na_rej = [s for s in NA_STATES_PARTIES if s in REJECTORS]
    print(f"  >>> North America: {len(na_rej)} de {len(NA_STATES_PARTIES)} Estados Parte rechazaron")
    print(f"      ({', '.join(na_rej)}). Mexico NO figura entre los rechazantes.")
    print("      => Los DOS mayores mercados emisores de la region estan FUERA del modelo enmendado.")
    print()

    print("-" * 78)
    print("2. MODELO QUE GOBIERNA EL CERTIFICADO, SEGUN ESTADO EMISOR")
    print("-" * 78)
    for st in ["United States", "Brazil", "Italy", "Philippines", "Mexico", "Thailand", "Costa Rica"]:
        prov = ""
        if st in REJECTORS and REJECTORS[st][1]:
            prov = "   [PROVISIONAL: Art. 61, reversible por Art. 63]"
        print(f"  {st:<16} -> {issuing_model(st)}{prov}")
    print()

    print("-" * 78)
    print("3. LO QUE UN VERIFICADOR DEBE ACEPTAR (la consecuencia de ingenieria)")
    print("-" * 78)
    for st in ["Costa Rica", "United States", "Thailand"]:
        p = validation_profile(st)
        print(f"  Verificador en {st} (vinculado={p['entry_state_bound']}):")
        for m in p["accepts"]:
            print(f"      ACEPTA  {m}")
        print(f"      Validar SOLO el modelo enmendado es licito? {p['amended_only_is_lawful']}")
    print()

    print("-" * 78)
    print("4. LA ASIMETRIA, EN UN CASO CONCRETO")
    print("-" * 78)
    print("  Viajero vacunado en EE. UU. que entra en Costa Rica:")
    print(f"      certificado emitido bajo : {issuing_model('United States')}")
    print(f"      Costa Rica debe aceptarlo: SI")
    print("  Viajero vacunado en Costa Rica que entra en EE. UU.:")
    print(f"      certificado emitido bajo : {issuing_model('Costa Rica')}")
    print(f"      EE. UU. debe aceptarlo   : SI")
    print()
    print("  => NINGUNA direccion permite un verificador de modelo unico.")
    print("     La implementacion de modelo unico NO es un atajo barato: es el defecto.")
    print()

    print("=" * 78)
    print("CONCLUSION OPERATIVA")
    print("=" * 78)
    print("  Un verificador de ICVP necesita DOS perfiles de validacion y una ruta que elija")
    print("  por ESTADO EMISOR, no por region ni por formato. El numero de perfiles no baja")
    print("  a uno cuando el rechazo de Brasil se revierta: quedarian diez.")
    print("=" * 78)


if __name__ == "__main__":
    main()
