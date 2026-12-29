#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ETIQUETAS de la pasada 112, escritas LEYENDO las 330 fichas (obligacion 135: NO las escribe
el instrumento que luego se juzga). CERO RED: solo lee el crudo ya descargado.

REGLA DE ETIQUETADO, declarada ANTES de aplicarla (y no al reves):
 - POSITIVO de dominio = el repositorio trata un artefacto, norma o proceso de VIAJE
   (documento de viaje, tarjeta de embarque, reserva, itinerario, alojamiento, transporte).
 - 🔴 Para `pkpass` se declara la frontera explicitamente: POSITIVO = crea, firma, analiza o
   muestra un pase `.pkpass`/PassKit, que es el CONTENEDOR en que viaja una tarjeta de embarque
   o un billete. NEGATIVO = cualquier otra cosa (gestor de contrasenas PKI, notificaciones push,
   boveda documental generica).
 - ADYACENTE = infraestructura que la capa base usa pero que no es de viaje (geo, pago, cripto).
   Se cuenta aparte y NO suma como positivo (criterio de la 111 con `uber/h3`).
 - DIFICIL = negativo que comparte el token con el dominio (homonimia), no basura trivial.
"""
import json, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
cru = json.load(open("compose/pasada112_agujas8_crudo.json", encoding="utf-8"))

# ---------- las 8 agujas-PALABRA de `112-P3` -------------------------------------------
# Leidas una por una: NINGUNA ficha de las 240 trata de viaje. Se anotan las ADYACENTES.
P3_POS = {}            # vacio a proposito: no hay positivos de dominio
P3_ADY = {
 "credential": ["WeBankBlockchain/WeIdentity"],
 "wallet":     ["Mak5er/AirCard", "Mak5er/AirCard-iOS"],
 "ledger":     ["formancehq/ledger", "ledger/ledger"],
 "refund":     ["circlefin/refund-protocol", "Sylius/RefundPlugin"],
 "tile":       ["maplibre/maplibre-gl-js", "mapbox/mapbox-gl-js", "maplibre/martin", "tidwall/tile38"],
 "spatial":    ["gboeing/osmnx", "geopandas/geopandas", "postgis/postgis", "google/s2geometry",
                "mapbox/geojson.io"],
 "availability": [],
 "inventory distribution": [],
}
P3_DIFICIL = {   # homonimos que comparten token con el dominio
 "availability": ["hashicorp/consul", "cockroachdb/cockroach", "thanos-io/thanos"],
 "inventory distribution": ["elle-Bee/ScaleSync", "RadmanBZ/erp-inventory-platform",
                            "repository-preservation/lcmap-landsat", "xavierpjb/disasterAid"],
 "credential": ["git-ecosystem/git-credential-manager", "WeBankBlockchain/WeIdentity",
                "docker/docker-credential-helpers"],
 "wallet": ["Mak5er/AirCard", "Mak5er/AirCard-iOS", "trustwallet/wallet-core"],
 "ledger": ["ledger/ledger", "formancehq/ledger", "hledgerorg/hledger", "beancount/fava"],
 "refund": ["circlefin/refund-protocol", "Sylius/RefundPlugin", "chantelle-lingerie/sales",
            "argus-sight/refund-swatter-lite"],
 "tile": ["maplibre/maplibre-gl-js", "mapbox/mapbox-gl-js", "maplibre/martin", "tidwall/tile38",
          "mapeditor/tiled"],
 "spatial": ["gboeing/osmnx", "geopandas/geopandas", "postgis/postgis", "google/s2geometry",
             "mapbox/geojson.io", "SciTools/cartopy", "pysal/pysal"],
}

# ---------- la aguja TERCERA de `112-P2c`: estrato de documento --------------------------
BCBP_POS = ["georgesmith46/bcbp","cluny85/bcbp-parser","ThatDesert/bcbp",
 "mlfunston/node-red-contrib-iata-bcbp","martinmroz/iata_bcbp","jandauz/boarding-pass",
 "johny-c/bcbp_parser","amandeep-oss/BoardingPassScanner","cornjosh/one-boarding",
 "BB-Computerteknikk-AS/BCBPSharp","jqssun/iata-api","jiegec/decode-bcbp",
 "ahmethasmerdogan/bcbp","YusukeMeg/bcbp-reader","bcraig83/bcbp-parser","nielstron/BCBPParser",
 "sfomuseum/rs-sfomuseum-bcbp","carey-bk/boarding-pass-generator","jqssun/iata-web",
 "greyllmmoder/python-aztec","sfomuseum/www-sfomuseum-boardingpass"]
BCBP_DIF = ["KixDrei/Song-Leaf-V3","jezreelluke/Song-Leaf-v3","jezreelluke/Song-Leaf-v2.0",
 "sywung/bcbp","bcbp-maasin/bcbp-maasin-attendance","BCBPauloCacella/BCBPauloCacella"]

EMRTD_POS = ["ZeroPass/dmrtd","zkpassport/circuits","ZeroPass/pymrtd","Fethbita/eMRTD_face_access",
 "aveao/passauf","mgdx/Sceau","ICAO-TRIP-ISO-WG3/39794-5-AP","Fethbita/emrtd","li0ard/tsemrtd",
 "masadchattha/IDVKit","filipsedivy/emrtd-flipperzero","acs-unitartucs/idcard_face_match",
 "daniqed/flipper-identity","Eginn-33/csca-masterlist-tools","gmrtd/gmrtd-ios",
 "wearekesk/identity-crates","li0ard/vds","spallaro/nMRTD",
 "OVD-Kinegram-AG/emrtd-connector-sdk-android","chamnan/emrtd-dotnet","juncaffe/android-emrtd-reader",
 "slimani-dev/eid-nfc-bridge","ismoilovdevml/chipid","MrAdkhambek/Reader","Eginn-33/epassport-web",
 "hddotdev/passport-emu"]
EMRTD_DIF = ["VANsMAN-BBS/Proxmark3-GUI-NEW","strexp/card42"]

PKPASS_POS = ["tschoffelen/php-pkpass","SeineEloquenz/fosswallet","devartis/passbook",
 "frozon/passbook","tutu-wallet/passes-android","alvinbaena/passkit","pablo-s/passes",
 "tomasmcguinness/dotnet-passbook-validator","ryantenney/passkit4j","HsiangHo/WWDC-Ticket-Pass",
 "twopointone/applepassgenerator","TranzerDev/PKPassCreator","bkonetzny/pkpass-html-viewer",
 "huttotw/pkpass-go","maater/TCSH-PKPass","Develatio/django-walletpass","hiouttime/php-passkit",
 "ueman/passkit","pcperini-historic/PyPKPass","armcknight/pkpassgenerator",
 "NitnelavAH/capacitor-pass-to-wallet","Bounceapp/ex_passbook","oscartrevio/passlet",
 "jimmya/wallet-kit","jacmGlobant/pkpass-generator","fmanso/android-pkpass-viewer",
 "edutap-eu/edutap.wallet_apple"]
PKPASS_DIF = ["olcf/pkpass","alexandercerutti/hapns","DavidNeurieder/LibreCrate"]

POS = {"bcbp": BCBP_POS, "emrtd": EMRTD_POS, "pkpass": PKPASS_POS}
DIF = {"bcbp": BCBP_DIF, "emrtd": EMRTD_DIF, "pkpass": PKPASS_DIF}
for a in POS:
    POS[a] = [s for s in POS[a]]
    DIF[a] = [s for s in DIF[a]]
for a, v in P3_POS.items(): POS.setdefault(a, v)
for a in cru["agujas_112-P3"]:
    POS.setdefault(a, []); DIF.setdefault(a, P3_DIFICIL.get(a, []))

# ---------- CONTROL: toda etiqueta tiene que existir en el crudo (no inventar slugs) -----
malos = []
for a, lst in list(POS.items()) + list(DIF.items()) + list(P3_ADY.items()):
    disp = {f["slug"] for f in cru["por_termino"][a]["fichas"]}
    for s in lst:
        if s not in disp: malos.append((a, s))
if malos:
    raise SystemExit(f"🔴 ABORTA: etiquetas que no estan en el crudo: {malos}")
print(f"✅ CONTROL: las {sum(len(v) for v in POS.values()) + sum(len(v) for v in DIF.values())} "
      f"etiquetas existen todas en el crudo")

# ---------- ya en la KB: re-derivado de los 8 ficheros de contenido (ob. 116) -------------
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solidarity.md","verticals/solutions.md","intel/market.md","intel/trends.md",
        "compose/patterns.md"]
ya = set()
for f in CONT:
    if not os.path.exists(f): continue
    ya |= {m.group(1).rstrip('.,);:') for m in
           re.finditer(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', open(f, encoding="utf-8").read())}
print(f"=== slugs ya en la KB, re-derivados: {len(ya)}")

res = {"regla_de_etiquetado": "ver docstring; la frontera de `pkpass` se declara ANTES de aplicarla",
       "ya_en_la_kb": len(ya), "por_aguja": {}}
for a in cru["agujas_112-P3"] + cru["agujas_112-P2c"]:
    fichas = cru["por_termino"][a]["fichas"]
    p, d = POS.get(a, []), DIF.get(a, [])
    nuevos = [s for s in p if s not in ya]
    res["por_aguja"][a] = {
        "devueltos": len(fichas), "total_count": cru["por_termino"][a]["total_count"],
        "positivos": p, "n_positivos": len(p), "adyacentes": P3_ADY.get(a, []),
        "dificiles": d, "n_dificiles": len(d),
        "nuevos_para_la_kb": nuevos, "n_nuevos": len(nuevos),
        "precision": round(len(p) / len(fichas), 4) if fichas else None}
    print(f"  {a:<24} dev={len(fichas):>3} pos={len(p):>3} ady={len(P3_ADY.get(a,[])):>2} "
          f"dif={len(d):>2} nuevos={len(nuevos):>3} precision={res['por_aguja'][a]['precision']}")
res["positivos_declarados_total"] = sum(len(v) for v in POS.values())
json.dump(res, open("compose/pasada112_etiquetas.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n=== escrito compose/pasada112_etiquetas.json")
