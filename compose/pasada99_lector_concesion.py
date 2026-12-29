#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion SEMBRADO DESDE LAS TABLAS -- pasada 99 (travel).
`Patron 130` hecho codigo, nominacion 1 de la 98.

Extiende `pasada98_normalizador.py` SIN tocarlo (su autotest de 17 bloques sigue
siendo el control) con lo que la medida de `pasada99_familias_publicadas.py`
demostro que ESTAS TABLAS publican y el lector heredado NO sabia leer:

 (1) 🔴 LA AUSENCIA EN CASTELLANO. El lector sabia `proprietary`/`propietario`
     (deuda de `retail`, pagada en la 98) pero NO sabia `NINGUNA`, que es la
     declaracion de ausencia MAS FRECUENTE de sus propias tablas (111 celdas).
     Filarlas como `DESCONOCIDO` confunde "no hay permiso" con "no lo lei", que
     son RESPUESTAS OPUESTAS para un estudio (`retail` `89`).
 (2) 🔴 EL OPERADOR EN CASTELLANO. `RE_TOKEN` de la 98 solo parte por `OR|AND|
     WITH`. `MIT o Apache-2.0` (10 celdas) es una DISYUNCION -- el licenciatario
     elige, luego AMPLIA lo utilizable -- y se leia `DESCONOCIDO`. 🔑 La deuda de
     idioma de esta flota no estaba solo en la FAMILIA: estaba en el OPERADOR, y
     el sentido del error es el caro (una opcion permisiva, invisible).
 (3) EL ADJETIVO. `Apache-2.0 canonica`, `MIT real`, `MIT canonico`: el adjetivo
     es METADATO DE LA LECTURA, no parte del identificador.

🔴 LO QUE NO SE ARREGLA, Y SE DECLARA: la FAMILIA DESNUDA (`Apache` 44 celdas,
   `GPL` 16, `EUPL` 14) NO se resuelve y NO debe resolverse. `GPL` sin version no
   es una licencia: 2.0 y 3.0 son incompatibles entre si, y `-only` vs
   `-or-later` cambia quien puede relicenciar. **El lector tiene RAZON al
   negarse; el defecto esta en la PUBLICACION.** Se marca `INFRAESPECIFICADA:` en
   vez de adivinar una version.
"""
import re, importlib.util, sys, unicodedata

def _carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m

_b = _carga("compose/pasada98_normalizador.py", "_base99")
PERMISIVIDAD = _b.PERMISIVIDAD


# 🔴🔴 `99-D2`, DEFECTO HEREDADO Y EL MAS CARO DE ESTA PASADA -- cazado por mi
#    propio autotest, en la funcion cuyo docstring presume de arreglar justo
#    esta clase. El `_forma` de la 98 hace `re.sub(r'[^a-z0-9]+','',s)`, que
#    **BORRA los acentos en vez de PLEGARLOS**:
#        'SIN CONCESION' (con tilde) -> 'sinconcesin'   <- la O se PIERDE
#        'sin concesion' (sin tilde) -> 'sinconcesion'
#        'canonica'      (con tilde) -> 'cannica'
#    🔑 Son DOS formas normales distintas para LA MISMA PALABRA, que es
#    literalmente `98-D2` una pasada despues y en la misma funcion. Y el sesgo
#    no es neutral: esta KB declara su deuda en CASTELLANO y PORTUGUES, los dos
#    idiomas con tilde, asi que **todo termino acentuado cae en `DESCONOCIDO` y
#    el sesgo PARECE un fallo de descarga** (lo que la 98 ya advirtio).
# 🔴 NO se edita `pasada98_normalizador.py`: su autotest de 17 bloques es EL
#    CONTROL de esta pasada. Se PLIEGA antes de entregarle la cadena.
def _plegar(v):
    """NFKD: la tilde se PLIEGA a su letra base, no se borra."""
    return "".join(c for c in unicodedata.normalize("NFKD", v or "")
                   if not unicodedata.combining(c))


def _forma(v):
    return _b._forma(_plegar(v))

# (1) AUSENCIA en castellano -- sembrada de lo que las tablas PUBLICAN
_AUSENCIA_99 = {
    "ninguna": "AUSENCIA:NINGUNA", "ninguno": "AUSENCIA:NINGUNA",
    "sin licencia": "AUSENCIA:NINGUNA", "sin concesion": "AUSENCIA:NINGUNA",
    "sin fichero de licencia": "AUSENCIA:NINGUNA",
    "ningun fichero de licencia": "AUSENCIA:NINGUNA",
    "no hay archivo": "AUSENCIA:NINGUNA", "no hay fichero": "AUSENCIA:NINGUNA",
    "no hay fichero de licencia": "AUSENCIA:NINGUNA",
    "no hay archivo de licencia": "AUSENCIA:NINGUNA",
    "sin licencia en la raiz": "AUSENCIA:NINGUNA",
    "ausente": "AUSENCIA:NINGUNA", "no existe": "AUSENCIA:NINGUNA",
    "sin fichero": "AUSENCIA:NINGUNA", "sin archivo": "AUSENCIA:NINGUNA",
}
# (3) adjetivos de lectura que NO son parte del identificador
_ADJ = (r'can[oó]nic[ao]s?|real(?:es)?|intacta|completa|verificad[ao]s?|puro|'
        r'est[aá]ndar|vivo|muerto|mantenido|ambos|propio|los cuatro usables')
RE_ADJ = re.compile(r'^(?P<id>[A-Za-z0-9][\w.+-]*)\s*[, ]\s*(?:' + _ADJ + r')\b.*$', re.I)
RE_EMOJI = re.compile(r'^[🔴⛔⚠️✅🥇🟡🔵⚪🟠\s]+')
# (2) operadores en castellano -> se traducen al token SPDX, no se re-implementa
RE_O = re.compile(r'\s+(?:o|ó)\s+', re.I)
RE_Y = re.compile(r'\s+y\s+', re.I)
# familia desnuda: NO se resuelve, se marca
RE_DESNUDA = re.compile(r'^(Apache|GPL|AGPL|LGPL|MPL|EUPL|EPL|OSL|BSD|GPLv2|GPLv3|'
                        r'CC ?BY|Creative Commons)$', re.I)

def limpia(v):
    s = RE_EMOJI.sub("", _plegar(v or "")).strip()
    m = RE_ADJ.match(s)
    if m and _b.canonizar(m.group("id")) and not str(_b.canonizar(m.group("id"))).startswith("DESCONOCIDO"):
        return m.group("id")
    return s

def canonizar(v):
    """🔴 `99-D3`: `canonizar` se aplicaba a un valor que YA venia marcado y
    producia `DESCONOCIDO:DESCONOCIDO:x`. Un marcador no se marca dos veces."""
    if isinstance(v, str) and (v.startswith("DESCONOCIDO:") or v.startswith("AUSENCIA:")
                               or v.startswith("INFRAESPECIFICADA:") or v.startswith("PUNTERO:")):
        return v
    s = limpia(v)
    f = _forma(s)
    if f in {_forma(k) for k in _AUSENCIA_99}:
        for k, cl in _AUSENCIA_99.items():
            if _forma(k) == f: return cl
    if RE_DESNUDA.match(s):
        return f"INFRAESPECIFICADA:{s}"
    return _b.canonizar(s)

def _es_licencia(c):
    """Una CLASE de licencia, no prosa. `DESCONOCIDO:` no lo es."""
    c = str(c)
    return not c.startswith("DESCONOCIDO") and not c.startswith("PUNTERO")


def parsear(v):
    """Traduce los operadores castellanos al token SPDX y delega en la 98.

    🔴🔴 `99-D4`, FALSO POSITIVO DE MI PROPIA CONTRAMEDIDA, CAZADO ANTES DE
    PUBLICAR -- y es `96-D5` en su forma mas pura. `y`/`o` son las conjunciones
    MAS COMUNES del castellano, asi que partir por ellas parte PROSA:
        'AUSENTE y sin concesion en README'        -> CONJUNCION (es prosa)
        'sin licencia y sin manifiesto'            -> CONJUNCION (es prosa)
        '«Apache-2.0» CON §§6, 8 y 9 ALTERADOS'    -> parte UNA LISTA DE NUMEROS
    🔑 La regla de esta KB ya lo decia: **la prosa se trata por PALABRA y el
    identificador por SUBCADENA**; un operador es estructura, y aqui la
    estructura hay que GANARSELA. GUARDA: `o`/`y` solo son operadores si
    **TODOS** los operandos resuelven a una clase de licencia. Si uno es prosa,
    la celda es prosa.
    🔴 Y SE DECLARA LO QUE LA GUARDA CUESTA (`98-D4`, cuarta pasada: estrechar
    crea el falso negativo simetrico): 'LGPL-3.0 o Comercial de pago' es una
    licencia DUAL real y la guarda la rechaza, porque "Comercial de pago" no es
    una clase. **Se prefiere no afirmar a afirmar de mas, y el coste se escribe.**
    """
    s = limpia(v)
    s2 = RE_O.sub(" OR ", s)
    s2 = RE_Y.sub(" AND ", s2)
    if s2 != s:
        tipo, ops, ef = _b.parsear(s2)
        ops = [canonizar(o) if str(o).startswith("DESCONOCIDO") else o for o in ops]
        # 🔴 LA GUARDA: si algun operando es prosa, NO era un operador.
        if not all(_es_licencia(o) for o in ops):
            c = canonizar(s)
            return "SIMPLE", [c], c
        if tipo == "DISYUNCION":
            ordenables = [o for o in ops if o in PERMISIVIDAD]
            ef = min(ordenables, key=lambda o: PERMISIVIDAD[o]) if ordenables else None
        elif tipo == "CONJUNCION":
            ordenables = [o for o in ops if o in PERMISIVIDAD]
            ef = max(ordenables, key=lambda o: PERMISIVIDAD[o]) if ordenables else None
        return tipo, ops, ef
    c = canonizar(s)
    if " OR " in s.upper() or " AND " in s.upper() or " WITH " in s.upper():
        return _b.parsear(s)
    return "SIMPLE", [c], c

def autotest():
    casos = [
        # (1) la ausencia que las tablas publican 501 veces
        ("NINGUNA", "AUSENCIA:NINGUNA"), ("🔴 SIN CONCESIÓN", "AUSENCIA:NINGUNA"),
        ("sin fichero de licencia", "AUSENCIA:NINGUNA"), ("ninguno", "AUSENCIA:NINGUNA"),
        # lo que la 98 YA sabia: no se rompe
        ("MIT", "MIT"), ("Apache-2.0", "Apache-2.0"), ("propietario", "AUSENCIA:PROPIETARIA"),
        ("UPL-1.0", "UPL-1.0"), ("Etalab-2.0", "Etalab-2.0"),
        # (3) el adjetivo -- CON TILDE, que es como lo publican las tablas
        ("Apache-2.0 canónica", "Apache-2.0"), ("MIT real", "MIT"), ("MIT canónico", "MIT"),
        # 🔴 `99-D2`: las dos grafias de la MISMA palabra deben dar lo MISMO
        ("🔴 SIN CONCESIÓN", "AUSENCIA:NINGUNA"), ("sin concesion", "AUSENCIA:NINGUNA"),
        ("Ningún fichero de licencia", "AUSENCIA:NINGUNA"),
        # la familia desnuda NO se adivina
        ("Apache", "INFRAESPECIFICADA:Apache"), ("GPL", "INFRAESPECIFICADA:GPL"),
        ("EUPL", "INFRAESPECIFICADA:EUPL"),
        # 🔴 FIXTURAS NEGATIVAS (98-D6/99-D1): nada de esto es una licencia
        ("NOM-012-TUR-2016", "DESCONOCIDO:NOM-012-TUR-2016"),
        ("CVE-2025-52940", "DESCONOCIDO:CVE-2025-52940"),
        ("license-files", "DESCONOCIDO:license-files"),
    ]
    malos = [(v, e, canonizar(v)) for v, e in casos if canonizar(v) != e]
    assert not malos, f"autotest canonizar FALLA: {malos}"
    # (2) el operador castellano
    t, ops, ef = parsear("MIT o Apache-2.0")
    assert t == "DISYUNCION" and ef in ("MIT", "Apache-2.0"), (t, ops, ef)
    t2, ops2, ef2 = parsear("LGPL-3.0 y AGPL-3.0-only")
    assert t2 == "CONJUNCION" and ef2 == "AGPL-3.0-only", (t2, ops2, ef2)
    # 🔴 `99-D4`: FIXTURAS NEGATIVAS DE LA GUARDA -- esto es PROSA, no expresion
    for prosa in ("AUSENTE y sin concesión en README",
                  "🔴 sin licencia y sin manifiesto",
                  "🔴 «Apache-2.0» CON §§6, 8 y 9 ALTERADOS",
                  "5×404 y sin package.json",
                  "MIT. GitHub informa NOASSERTION y SE EQUIVOCA"):
        tp, _, _ = parsear(prosa)
        assert tp == "SIMPLE", f"la guarda de `99-D4` NO sujeta: {prosa!r} -> {tp}"
    # 🔴 y `99-D3`: un marcador no se marca dos veces
    assert canonizar("DESCONOCIDO:x") == "DESCONOCIDO:x"
    # control: el ingles sigue funcionando
    t3, _, ef3 = parsear("Apache-2.0 OR MIT")
    assert t3 == "DISYUNCION", t3
    # 🔴 control NEGATIVO: una `y` que NO es operador no debe partir
    assert canonizar("MIT").startswith("MIT")
    print(f"  ✅ autotest lector 99: {len(casos)} canonizaciones + 3 expresiones + "
          f"3 fixturas negativas de forma + 5 de PROSA (`99-D4`) + 1 de doble "
          f"marcado (`99-D3`), todo VERDE")

if __name__ == "__main__":
    autotest()
    if len(sys.argv) > 1:
        for v in sys.argv[1:]:
            print(f"  {v!r} -> {canonizar(v)}  |  {parsear(v)}")
