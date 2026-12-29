#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DICCIONARIO DE ANTI-DOMINIO -- nominacion 1 de la 102. pasada 103 (travel). CERO RED.

🔴 ESTE FICHERO SE SELLA Y SE COMMITEA **ANTES** DE ABRIR
   `compose/pasada102_barrido_clasificado.json`. Las listas salen de `Patron 143`
   (prosa ya publicada) y de los mecanismos de `102-D2`/`D3`/`D4`, **no** de las
   etiquetas contra las que se va a medir. Lo unico que se miro de ese JSON antes
   de sellar fueron los NOMBRES de sus claves de primer nivel y sus longitudes
   (`industria` 56, `latam` 2, `sin_palabra_dominio` 48, `estrellas` 3,
   `descartes` 2) -- cifras **ya publicadas** en `intel/trends.md` de la 102.
   **Ningun slug y ninguna etiqueta por item se leyeron antes del sello.**

🔴 FRONTERA DE PALABRA OBLIGATORIA (`102-D1`: `usp` caso por subcadena y atribuyo
   LATAM a un repo que no lo es). Para los marcadores CJK, que no tienen frontera
   de palabra en el sentido latino, se usa subcadena DECLARADA como tal.
"""
import re, unicodedata

# ---- DOMINIO: la cosa existe en el vertical -------------------------------
DOMINIO = [
    "travel","tourism","tourist","hotel","hostel","flight","airline","airport","booking",
    "itinerary","itinerario","trip","journey","cruise","resort","hospitality","lodging",
    "gtfs","transit","rail","railway","ferry","pms","ota","gds","ndc","amadeus","sabre",
    "viaje","viajes","viagem","viagens","turismo","turistico","vuelo","voo","voos",
    "reserva","reservas","reserva de vuelo","alojamiento","hospedaje","pousada",
    "hoteler","hotelaria","aerolinea","aeroporto","aeropuerto","passagem","passagens",
    "bilhete","milhas","millas","crucero","excursion","tour operator","turoperador",
    "check-in","checkin","roomnight","rateplan","tarifa aerea",
]
# ---- VIAJE PROPIAMENTE DICHO (paso 3 de `Patron 143`) ---------------------
# `reserva` sola NO es viaje: hace falta una palabra del vertical de verdad.
VIAJE_PROPIO = [
    "travel","tourism","tourist","hotel","hostel","flight","airline","airport",
    "itinerary","itinerario","cruise","resort","lodging","gtfs","transit","rail",
    "ferry","pms","gds","ndc","amadeus","sabre","viaje","viajes","viagem","viagens",
    "turismo","turistico","vuelo","voo","voos","alojamiento","hospedaje","pousada",
    "hoteler","hotelaria","aerolinea","aeroporto","aeropuerto","passagem","passagens",
    "bilhete","milhas","millas","crucero","excursion","turoperador","booking","trip",
]
# ---- ANTI-DOMINIO: el homonimo. UNA ENTRADA POR MECANISMO MEDIDO ---------
ANTI = {
    # `102-D2` -- `turismo` subset de `Gran Turismo` (videojuego de coches)
    "videojuego_de_coches": ["gran turismo","granturismo","gt1","gt2","gt3","gt4","gt5",
        "gt6","gt7","gtsport","playstation","psx","ps2","ps3","decomp","decompilation",
        "racing","race game","forza","assetto","simracing","sim racing","telemetry mod",
        "datalogger","regpu","gt2tools"],
    # `102-D4` -- `hospedagem` = alojamiento Y hosting web
    "hosting_web": ["hospedagem de sites","hospedagem de site","web hosting","hosting",
        "vps","cpanel","whm","shared hosting","servidor dedicado","dominio e hospedagem",
        "datacenter","cloud hosting","plesk"],
    # `102-D3` -- `passagens` = billete Y versiculo biblico
    "religioso": ["biblia","bíblia","biblico","bíblico","liturg","arcanjo","evangel",
        "versicul","versícul","ensinamento","igreja","iglesia","catequ","salmo",
        "espirita","espírita","devocional","santo","oracao","oração"],
    # `Patron 143` -- `reservas` = reservar CUALQUIER recurso
    "reserva_de_otro_recurso": ["aula","laboratorio","laboratório","sala de reunio",
        "sala de reuni","meeting room","cancha","turno medico","turno médico","consultorio",
        "consultório","peluqueria","peluquería","barberia","barbería","restaurante",
        "mesa","pista","cowork","coworking","gimnasio","gym","biblioteca","prestamo de",
        "empréstimo de","parking","estacionamiento","quadra"],
    # `102-D4` -- alojamiento de MASCOTAS, no de personas
    "mascotas": ["veterinar","pets","pet shop","petshop","mascota","animal hotel",
        "pet hotel","hospedagem de pets","canil","guarderia canina"],
    # colision generica medida: "trip"/"travel" en sentido no-vertical
    "sentido_figurado": ["time travel","space travel","travelling salesman",
        "traveling salesman","travel of light","light travel","ray travel",
        "trip report","acid trip","road trip game"],
}
ANTI_PLANA = [w for v in ANTI.values() for w in v]

def _norm(s):
    s = (s or "").lower()
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))

def _hay(palabras, txt):
    """Frontera de palabra OBLIGATORIA (`102-D1`). Devuelve la lista de aciertos."""
    t = _norm(txt); out = []
    for w in palabras:
        wn = _norm(w)
        if re.search(r'(?<![a-z0-9])' + re.escape(wn) + r'(?![a-z0-9])', t):
            out.append(w)
    return out

def pertenece(slug, desc="", exigir_viaje_propio=True):
    """DOMINIO AND NOT ANTI. Devuelve (bool, motivo_dict) -- el descarte es auditable."""
    txt = (slug or "").replace("-", " ").replace("_", " ").replace("/", " ") + " " + (desc or "")
    dom  = _hay(DOMINIO, txt)
    anti = _hay(ANTI_PLANA, txt)
    vp   = _hay(VIAJE_PROPIO, txt)
    ok = bool(dom) and not anti
    if ok and exigir_viaje_propio and not vp:
        ok = False
    motivo = {"dominio": dom[:6], "anti": anti[:6], "viaje_propio": vp[:6]}
    motivo["clase_anti"] = sorted({k for k, v in ANTI.items()
                                   if set(_hay(v, txt))}) if anti else []
    return ok, motivo
