#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion PREPEND en los dos `trending.md` -- pasada 106 (travel).
Obligacion 113: TODA EDICION DE TEXTO SE ANCLA CON UN CONTEO DE COINCIDENCIAS.
Obligacion 120: un numero de linea en un corpus con PREPEND caduca => se ancla por CONTENIDO.
"""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

AGENTES = """## 2026-12-29 — pasada 106: 🥇🥇🥇 **la nominación de tres pasadas midió 2 de 67, y 14 de las 17 filas que acusé ya estaban bien**

> **Serie de ruido #46** (`compose/pasada106_serie_ruido.py`), **obligación 124**:
> `compose/pasada105_ruido_resultado.json` campo `serie` = **45** ⇒ **#46**. **No del campo `travel: 23`**
> (**23 ids por debajo**; sexta pasada consecutiva en que la regla de flota leída literal daría mal aquí).
> **Aciertos crudos de colisión: 0.** 🔑 **Y eso no valida el chequeo: `#46` ES prefijo de `#460`–`#469`.**
> **Agujas rotadas:** `Elastic License 2.0` (**70**, dominio **0/30**) · `NeTEx` (**883**, **13 de 30 ya en la
> KB**, mediana **35★**) · `Digital Travel Credential` (**total_count = 1**).

### Seis agentes verificados, y el más estrellado lo rechaza el filtro de ADMISIÓN

| Agente | Licencia leída de los bytes | ★ | push |
|---|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** · 11.357 B · `c71d239df917` | 50 | 2026‑12 |
| [zero-to-mastery/travel-guide](https://github.com/zero-to-mastery/travel-guide) | ✅ **MIT** · 1.072 B · `master/LICENSE`, **19 sondas** | 120 | **2026‑12‑24** |
| [Trunks820/Yuntu](https://github.com/Trunks820/Yuntu) | ✅ **MIT** · 1.066 B | 54 | 2026‑11‑23 |
| [VirajMishra1/wander-agent](https://github.com/VirajMishra1/wander-agent) | ✅ **MIT** · 1.069 B | 11 | 2026‑10‑04 |
| [RajveerSingh-24/ai_travel_agent](https://github.com/RajveerSingh-24/ai_travel_agent) | ✅ **MIT** · 1.070 B | 7 | 2026‑09‑01 |
| [alibaba-flyai/flyai-skill](https://github.com/alibaba-flyai/flyai-skill) | ✅ **MIT** · 1.070 B — 🔴 **`pertenece()` LO RECHAZA** | **1.322** | 2026‑11‑30 |

🔑 **La *skill* de viaje de Fliggy/Alibaba, el repositorio más estrellado del barrido, cae por tener como
descripción entera `fly ai agent skill` — ni una palabra del vertical.** `Patrón 154` concedía que `pertenece()`
sirve al menos como filtro de **ADMISIÓN**; **aquí falla en la admisión.** ⇒ `Patrón 156`.

### 🔴 El bar se cumplió por un defecto MÍO, y tardó dos auditorías en caer

`106-P1b` se selló en **≥ 0,33** (= 1 de 3, la única tasa que la 105 midió) y el instrumento imprimió
**23/67 = 0,3433 → ACIERTO**. **Era falso dos veces:**

- **`106-D5`** — `norm_fam` aplicaba `.replace("CC-BY-","CC-BY")` **antes** de `.replace("CCBY","CC-BY")`: el
  lado ya guionado perdía el guion (`CC-BY-NC` → `CC-BYNC`) y el otro no ⇒ **6 filas donde publicado y leído son
  LA MISMA FAMILIA salieron marcadas «cambia»**. 🔑 **El ORDEN de los reemplazos: `105-P3a` (prefijo) y
  `105-D8` (palabras separadas) son este mismo animal, y la 105 los cerró LOS DOS. Lo volví a cometer una
  pasada después.** ⇒ **0,1343, REFUTADA.**
- **`106-D6`** 🥇🥇 — **ligué la etiqueta CC al slug por CO-OCURRENCIA EN LA LÍNEA, y eso no es una ligadura.**
  **14 de las 17 filas acusadas ya eran correctas y más precisas que mi lector**, porque publican **dos
  licencias en una línea — código Y datos**. ⇒ **0,0299, REFUTADA POR UN ORDEN DE MAGNITUD.**

**Los 2 errores reales:** `MobilityData/mobility-database-catalogs` (`CC0-1.0` publicado → **Apache-2.0** en
bytes) y `mak4lab/aphis-pet-travel-data` (`CC-BY` publicado → **CC0**). **Ambos corregidos en su propia fila,
tachados y no borrados.**

---

"""

REPOS = """## 2026-12-29 — pasada 106: **la clase negativa estaba construida con el vocabulario del instrumento, y la obligación que debía verlo no puede**

### 🔴 `106-D3` / obligación 132 — tres de las cuatro agujas eran vocabulario de la capa que se probaba

`106-P3b` selló *«falsos positivos del clasificador por capa sobre `C_86` ≤ 16»* y midió **39 de 86**:

| Aguja que construyó `C_86` | Comparte con la capa `pms_ota_gds` | FP que aporta |
|---|---|---|
| `hotel channel manager` | 🔴 `channel manager` | 21 |
| `tour operator booking engine` | 🔴 `booking engine` | 12 |
| `revenue management hotel airline` | 🔴 `revenue management` | 5 |
| `flight search agent MCP` | ✅ **nada** | **1** |

**Sobre la única aguja limpia: 1 de 22 = 0,0455, y 0 de 22 quitando los dos artefactos reales — POR DEBAJO del
bar sellado.** 🔑 **Lo refutado fue el CANAL, no el instrumento.**
🔴 **El sello eligió `C_86` porque la obligación 130 la midió DISJUNTA del oro, y la obligación 130 es
estructuralmente incapaz de ver la diferencia: mide intersección de SLUGS, y esto es dependencia de
VOCABULARIO.** ⇒ **Obligación 132: disjunto del oro ≠ independiente del instrumento.** ⇒ `Patrón 157`.

### 🥇 El corte por OWNER caza el 94,1 % del filler; `pertenece()` caza 0 de 32

| Filtro | Descarta | «Real» tirado según `pertenece()` | Ruido cazado según `pertenece()` |
|---|---|---|---|
| **owner ≥ 2 repos** | **34 de 86** | 34 | **0** |
| estrellas < 1 | 41 | 41 | 0 |
| estrellas < 2 | 63 | 62 | 1 |
| estrellas < 5 | 82 | 80 | 2 |

**Al LEER los 34 descartes: 32 son fichas de marketing** (*BookingXML*, *Travelopro*, *FlightsLogic*, *Groupy*)
**y 2 son artefactos reales** ([alivnavc/Gen-AI-Travel-Agent](https://github.com/alivnavc/Gen-AI-Travel-Agent),
[alivnavc/Fligh-Search-MCP-Server](https://github.com/alivnavc/Fligh-Search-MCP-Server)).
**Precisión contra el filler: 32/34 = 0,9412.**
🔴 **`pertenece()` da por buenas las 34 de 34: detección 0 de 32 sobre la clase de ruido DOMINANTE.**
🔑 **No es imprecisión, es ceguera estructural: la copia de marketing SOBRE software de viaje es el vocabulario
de viaje más denso que existe, así que un filtro léxico puntúa el filler POR ENCIMA de la capa base.**

### El reparto por capa de las 670 rechazadas, que es lo utilizable de `106-P3a`

**106 recuperadas de 670 (0,1582):** `documento` **29** · `normas_transporte` **28** · `pago` **21** ·
`geo` **12** · `ruteo` **11** · `pms_ota_gds` **5**.
🔴 **`106-P3a` se REFUTÓ por el lado alto (bar: clase DECENAS, 10–99) y la refutación es de FRONTERA, no de
fenómeno: 7 unidades sobre un borde de 99 con denominador 670. La interpretación que até al lado alto —«recuperar
cientos es un pase libre»— era falsa y se retira; el veredicto se respeta tal como se selló.**

### `MobilityData/gbfs` re-confirmada, y una colisión de acrónimo nueva

**`CC-BY (3.0)` · 19.467 B · `e6bc9e9c4747` · `master/LICENSE` · 19 sondas** — el arreglo de `105-D8` aguanta.
📌 **Para la colección de colisiones de esta KB (`GBFS`/`GBF`/*Greedy Best-First Search*): `NeTEx` ≠
[`Pennyw0rth/NetExec`](https://github.com/Pennyw0rth/NetExec) (**6.174★**, *The Network Execution Tool*), que
domina el ranking de la aguja por estrellas.**
🔴 **Y el repositorio insignia: [motis-project/motis](https://github.com/motis-project/motis) (666★) sale
RECHAZADO por `pertenece()` — y es a la vez el control POSITIVO de la puerta de esta KB.**

---

"""

def inserta(fichero, ancla, bloque):
    t = open(fichero, encoding="utf-8").read()
    n = t.count(ancla)
    print(f"  {fichero}: ancla «{ancla[:52]}…» -> {n} coincidencia(s) (se espera 1)")
    if n != 1: sys.exit(f"🔴 ABORTA: {n} coincidencias, obligacion 113")
    open(fichero, "w", encoding="utf-8").write(t.replace(ancla, bloque + ancla, 1))
    print(f"  ✅ insertado; {fichero} pasa a "
          f"{len(open(fichero,encoding='utf-8').read().splitlines())} lineas")

print("=== PREPEND en los dos trending.md (obligacion 113 + 120)")
inserta("agents/trending.md", "## 2026-12-29 — pasada 105: 🥇🥇🥇 **una licencia NO COMERCIAL", AGENTES)
inserta("repos/trending.md",  "## 2026-12-29 — pasada 105: 🥇🥇🥇 **el filtro de dominio de esta KB", REPOS)
