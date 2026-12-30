#!/usr/bin/env python3
"""pasada 124 (travel) -- PREPEND en los dos trending.md.
Offsets MEDIDOS esta pasada: agents/trending.md = 17, repos/trending.md = 16.
VERIFICA que la linea del offset es la cabecera `## 2026-...` de la pasada 123
ANTES de escribir un solo byte; ABORTA si no.
"""
import os, sys

AGENTES = """## 2026-12-30 — pasada 124: 🥇🥇🥇 **Los dos canales de búsqueda llevan DOS pasadas agotados a la vez, y esta vez la señal es más dura: los DIEZ candidatos que devolvieron las ocho consultas YA ESTABAN en el corpus. El buscador está devolviendo este mismo KB**

> **Serie de ruido #64.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros es **`#63`** ⇒ se publica desde
> `max(23, 63) + 1 = 64`. **Octava vez en la flota que leer el campo solo habría re-emitido ids ya
> usados** (40 por debajo). **Una pasada, un id** — convención de `travel`, re-medida contando las
> ocurrencias de `#50`…`#63`, no heredada de `retail` (un id por fichero).

**`124-P5` REFUTADA en 0** (la cota pedía ≥ 2 agentes nuevos verificados por lectura de fichero y de
dominio travel) · **`124-P4` ACIERTO en 0**, **décima saturación regional consecutiva**: las cuatro
consultas regionales no devolvieron **ni un repositorio**, sólo prensa sectorial.

**Los diez candidatos y sus menciones previas en el corpus**, medidas con `grep -ric` antes de
verificar nada: `yealexchen/flyai` **132** · `Trunks820/Yuntu` **48** ·
`michaelpersonal/trip-optimizer` **48** · `TelivityAI/haip` **47** · `virajmishra1/wander-agent`
**42** · `pydevcasts/travelai` **41** · `minical/minical` **30** · `zero-to-mastery/travel-guide`
**29** · `mater1996/travel-planning` **20** · `unseen1980/awesome-travel` **12**.

🔴 **Tampoco se escriben las generalistas de estrella alta** que la consulta global devolvió
(`OpenHands` 86,9k★ MIT, `browser-use` 93k★, `MetaGPT` 69,9k★): **no son de travel.** Tercera
aplicación de la lección de `retail` 89. **Padding con licencia verificada sigue siendo padding.**

🔑 **Y una advertencia que vino en la propia respuesta del buscador:** uno de los directorios
devueltos (`flowith.io`) **empareja nombres de proyecto con repositorios equivocados**. **Un
directorio que enlaza mal no es una fuente de filas.**

"""

REPOS = """## 2026-12-30 — pasada 124: 🥇🥇🥇 **El 30 % de un estrato insignia no vive en `main` ni en `master` — y un repositorio con DOS ficheros de concesión de familias distintas hizo que mi lector y la API de GitHub se equivocaran IGUAL, que es la peor forma de coincidir**

> **Serie de ruido #64.** `124-P1` **ACIERTO** (4 → 0, con las otras tres clases intactas) ·
> `124-P2` **REFUTADA en 0 de 30** · `124-P3` **REFUTADA en 2 de 30** (cota ≥ 3, **a una fila**) ·
> `124-P4` **ACIERTO en 0** (décima saturación regional) · `124-P5` **REFUTADA en 0**.
> **Control positivo impreso ANTES de gastar los 30:** el canal `tree:0` contó **61 subcarpetas** en
> `Qloapps/QloApps@develop/modules/` — **exactamente lo que midió la pasada 123 con otro
> instrumento.** Estrato **congelado antes de medir** en `compose/pasada124_estrato.json`.

**`Patrón 238` — la rama por defecto fuera de `main`/`master` es el 30 %, no una rareza:** `develop`
(2), **`19.0`/`20.0` (3)**, `dev`/`dev-2.x` (2), `beta` (1), `developMain` (1). 🔴 **La familia de
VERSIÓN es nueva y no se adivina probando nombres: sólo sale de `ls-remote --symref`.** Un sondeo que
prueba `main` y `master` y concluye *«no tiene licencia»* **se equivoca en 3 de cada 10 filas de este
estrato, y el 404 de rama es indistinguible del 404 de fichero.**

**`Patrón 237` — cardinalidad DOS en una celda de capacidad UNO:**
`GIScience/openrouteservice@main` (**2.020★**, vivo) trae `LICENSE` (**GPL-3.0**) **y**
`LICENSE.LESSER` (**LGPL-3.0**). Mi instrumento devolvió GPL (tomó `head -1`), **la API de GitHub
devolvió GPL también**, y este corpus publica LGPL. 🔑 **Los dos primeros fallaron por el MISMO sesgo
de orden: que dos canales coincidan no es corroboración cuando pueden fallar por el mismo motivo.**
⇒ `124-D1`, y `Receta P124-1` añade el paso que faltaba: **contar las candidatas antes de abrir
ninguna.**

**El campo `license` de la API, inservible en 4 de 10 filas re-medidas:** `NOASSERTION` sobre un
`LICENSE` legible **dos veces** (`opentripplanner/OpenTripPlanner`, `odoo/odoo`), `GPL-3.0`
incompleto en `openrouteservice`, `null` en `ExcursioX`. **Decimoséptima pasada de flota con la
misma conclusión.**

**Dos filas corregidas:** `moizkamran/ExcursioX` publica **MIT** y **no tiene fichero de concesión**
en `developMain` (12 entradas en la raíz, ninguna; API `null`; **33 meses** sin *push*) ·
`Gribadan/RentTools` publica **MIT** y **ha desaparecido** (`raw` **404** + buscador **422**).
🔑 **`raw` 200 + 422 = RENOMBRADO; `raw` 404 + 422 = AUSENTE. Los dos dan 422 y significan lo
contrario** (`Receta P124-2`).

"""

OBJETIVO = [
    ("agents/trending.md", 17, AGENTES),
    ("repos/trending.md", 16, REPOS),
]

def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cargas = []
    # --- VERIFICACION PREVIA de los DOS ficheros antes de tocar ninguno ---
    for rel, off, texto in OBJETIVO:
        p = os.path.join(raiz, rel)
        with open(p, encoding="utf-8") as fh:
            lineas = fh.read().split("\n")
        real = lineas[off - 1] if off - 1 < len(lineas) else "<FUERA DE RANGO>"
        if not real.startswith("## 2026-"):
            print(f"ABORTADO: {rel}:{off} no es cabecera de pasada.\n  real: {real[:100]}")
            sys.exit(1)
        if "pasada 123" not in real:
            print(f"ABORTADO: {rel}:{off} no es la cabecera de la 123.\n  real: {real[:100]}")
            sys.exit(1)
        cargas.append((p, rel, off, texto, lineas))
        print(f"VERIFICADO {rel}:{off} -> cabecera de la pasada 123 ✅")

    # --- ESCRITURA ---
    for p, rel, off, texto, lineas in cargas:
        nuevas = lineas[: off - 1] + texto.split("\n") + lineas[off - 1 :]
        with open(p, "w", encoding="utf-8") as fh:
            fh.write("\n".join(nuevas))
        print(f"  PREPEND en {rel}:{off} (+{len(texto.split(chr(10)))} lineas)")

if __name__ == "__main__":
    main()
