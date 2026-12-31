# -*- coding: utf-8 -*-
# lector v4.2 -- 155-P2. ENVOLTORIO FINO sobre v4.1 (p153-grafias/lector_v4_1_153.py), para que
# el DELTA sea auditable de un vistazo y no haya que diffear 15 KB.
#
# EL PROBLEMA (154, `Patron 363`): `Patron 355` -- la ventana que la 153 introdujo para matar 50
# falsos `-or-later` de 54 -- CIEGA al lector ante la cabecera donde la version SI esta.
# En `nvaccess/nvda` (53.407 B) la concesion propia vive en el offset 71:
#     "NVDA is available under the GNU General Public License version 2 or later"
# y el apendice "How to Apply These Terms" del texto GPL verbatim dice "any later version" en el
# 48.857. v4.1 devuelve `GPL-2.0`: pierde el "or later" que el PROPIO PROYECTO declara.
#
# LA REGLA, con las TRES condiciones a la vez (y las tres hacen falta):
#   (1) TAMANO   la cabecera son los primeros <= 2.000 B del fichero.
#   (2) AUTORIDAD la cabecera se declara autoritativa EN PALABRAS ("authoritative licensing
#       information", "take(s) precedence"). ESTA es la condicion que impide que la regla
#       dispare sobre un texto GPL verbatim: un fichero verbatim NO contiene esa frase.
#   (3) VERSION  la cabecera nombra familia + version + "or later" en la MISMA frase.
# Sin (2) esto seria `Patron 355` otra vez, al reves: resucitaria los 50 falsos que la 153 mato.
import re, os, importlib.util

_AQUI = os.path.dirname(os.path.abspath(__file__))
_V41 = os.path.join(_AQUI, "..", "p153-grafias", "lector_v4_1_153.py")
_spec = importlib.util.spec_from_file_location("lector_v4_1_153", _V41)
v41 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(v41)

CAB_MAX = 2000

# (2) AUTORIDAD declarada en palabras.
CAB_AUTORIDAD = re.compile(
    r"authoritative\s+licens(?:ing|e)\s+information"
    r"|contains\s+the\s+authoritative"
    r"|terms\s+outlined\s+in\s+this\s+document\s+take\s+precedence"
    r"|takes?\s+precedence\s+over"
    r"|this\s+(?:file|document)\s+governs",
    re.I)

# (3) FAMILIA + VERSION + "or later" en la MISMA frase.
CAB_VERSION = re.compile(
    r"(GNU\s+)?(Affero\s+|Lesser\s+)?General\s+Public\s+Licen[cs]e"
    r"[^.\n]{0,40}?version\s*(\d)(?:\.0)?"
    r"[^.\n]{0,60}?or\s+(?:\(?at\s+your\s+option\)?\s+)?(?:any\s+)?later",
    re.I)

FAM_DE = {("", ""): "GPL", ("affero", ""): "AGPL", ("", "affero"): "AGPL",
          ("lesser", ""): "LGPL", ("", "lesser"): "LGPL"}

def cabecera_autoritativa(path):
    """Devuelve (familia, version) si las TRES condiciones se cumplen; si no, None."""
    try:
        raw = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return None
    cab = raw[:CAB_MAX]                                   # (1)
    if not CAB_AUTORIDAD.search(cab):                     # (2)  <-- el guardia
        return None
    m = CAB_VERSION.search(cab)                           # (3)
    if not m:
        return None
    mod = (m.group(2) or "").strip().lower()
    fam = {"affero": "AGPL", "lesser": "LGPL", "": "GPL"}[mod]
    return (fam, m.group(3))

def fam_of_v4_2(path):
    """Igual que v4.1, salvo que una CABECERA AUTORITATIVA manda sobre el apendice."""
    fam, pos, ev = v41.fam_of_v4(path)
    cab = cabecera_autoritativa(path)
    if cab is None:
        return (fam, pos, ev, "v4.1")
    f_cab, v_cab = cab
    # Solo manda si la familia coincide con la que el cuerpo resuelve: una cabecera que
    # nombre OTRA familia es una contradiccion que hay que ver, no resolver en silencio.
    if not fam.startswith(f_cab):
        return (fam, pos, ev, "CONTRADICE_CABECERA(%s-%s)" % (f_cab, v_cab))
    return ("%s-%s.0-or-later" % (f_cab, v_cab), pos, ev, "CABECERA_AUTORITATIVA")
