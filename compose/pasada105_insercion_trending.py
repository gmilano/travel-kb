#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion PREPEND en los dos `trending.md` -- pasada 105 (travel).
Obligacion 113: TODA EDICION DE TEXTO SE ANCLA CON UN CONTEO DE COINCIDENCIAS.
Obligacion 120: un numero de linea en un corpus con PREPEND caduca => se ancla por CONTENIDO.
"""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

AGENTES = """## 2026-12-29 — pasada 105: 🥇🥇🥇 **una licencia NO COMERCIAL llevaba publicada como `CC-BY` — con huella, con bytes y con un párrafo de análisis encima**

> **Serie de ruido #45** (`compose/pasada105_serie_ruido.py`), derivada por **obligación 124**:
> `compose/pasada104_ruido_resultado.json` campo `serie` = **44** ⇒ **#45**. **No del campo `travel: 23`**
> (22 ids por debajo) **ni del máximo tipográfico. Quinta pasada consecutiva en que la regla de flota, leída
> literal, daría mal aquí.**
> 📌 **Aciertos crudos de colisión: 0**, contra los 2 falsos positivos por prefijo de la 104. 🔑 **Y eso no
> valida el chequeo: `#45` ES prefijo de `#450`–`#459`; esos ids simplemente aún no existen.**
> **Agujas rotadas:** `PolyForm Noncommercial` (**848**, dominio 0/30) · `GBFS` (**1.318**, **8 de 30 ya en la
> KB**, mediana 28★) · `Commons Clause` (**62**, dominio 0/30).

### ⛔ `apljacob/travel-agent` no es `CC-BY`: es `CC-BY-NC-4.0`

`105-P3b` selló **0** filas cambiando a una familia no comercial al re-leerlas. **Midió 1**, y es la dirección
cara. `agents/top.md:7476` publicaba ese repo (18★) como **`CC-BY`** con huella `e21da67392f1` y **1.607 B**.
Los bytes abren con `Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)`.

🔑 **No fue falta de mirar: fue el ORDEN del lector.** `FAMILIAS` prueba `CC-BY` → `Creative Commons
Attribution` en la **posición 12 de 19**, y esa cadena es **PREFIJO** del título real. **Tercera familia de
defecto por prefijo en esta KB** (título como concesión en `retail`; id numérico en `104-D4`).
🔴 **La guardia estaba en la misma tabla:** un `CC-BY-4.0` de verdad mide **18.657 B** (`9ba9550ad484`,
re-medido dos veces esta pasada). **Nadie comparó 1.607 con 18.657.**
⛔ **Corregido DENTRO del artefacto** (obligación 126), párrafo antiguo **tachado y no borrado**. ⇒ `Patrón 153`.

### Lo publicado hoy: 6 filas de agente, y una familia de licencia nueva en el corpus

| pieza | licencia leída | ★ | push |
|---|---|---|---|
| [cotletdev/omio-api-mcp-server](https://github.com/cotletdev/omio-api-mcp-server) | ⛔ **Elastic License 2.0** · 3.860 B · `48255018b41f` | 5 | 2026-11-23 |
| [EBOLABOY/flight-scout-mcp](https://github.com/EBOLABOY/flight-scout-mcp) | ✅ MIT · 1.069 B · `9147bff1f046` | 3 | **2026-12-25** |
| [MissiaL/travel-search-ru-mcp](https://github.com/MissiaL/travel-search-ru-mcp) | ✅ MIT · 1.064 B · `66e175874a69` | 2 | 2026-11-29 |
| [alivnavc/Gen-AI-Travel-Agent](https://github.com/alivnavc/Gen-AI-Travel-Agent) | ✅ MIT · 1.072 B · `f4e9c3f25bf9` | 4 | 2025-09-01 |
| [Lahdhirim/GENAI-travel-agent-gradio](https://github.com/Lahdhirim/GENAI-travel-agent-gradio) | ✅ MIT · 1.072 B · `05925a746d2f` | 2 | 2026-03-10 |
| [arjunprabhulal/adk-python-mcp-client](https://github.com/arjunprabhulal/adk-python-mcp-client) | 🔴 SIN CONCESIÓN LEGIBLE (36 sondas) | **36** | 2025-06-01 |

🥇 **`Elastic License 2.0` es la PRIMERA de su familia en este corpus**, y la encontró el lector extendido que
la nominación 4 mandaba escribir: la API decía `NOASSERTION` y el lector heredado habría dicho `SIN FAMILIA
RECONOCIDA`. **Prohíbe ofrecer el software como servicio alojado** ⇒ **PoC e interno sí, SaaS a cliente no.**
**Y es justo el primer eslabón de inventario de RESERVA multimodal europeo que esta KB consigue nombrar.**

### 🔴 Y lo que no se publicó, que son 80 de 86

El eje de artefacto devolvió **86** repositorios nuevos que `pertenece()` aceptó. **Mediana 1,0★ · 63 de 86 con
0–1★ · 3 con ≥ 10★ · 28 con último push en 2022.** Tres *owners* (`jack0kk` 13, `ssrm9055` 9, `nickb4924` 7)
aportan **29**; los cinco mayores, **34 de 86 = 0,395** — fichas de SEO de agencias de desarrollo con README y
poco más. **Tres falsos positivos de dominio entre los 16 más estrellados, nombrados:**
`ManojKumarPatnaik/Major-project-list` (**272★**), `SwedbankAB/Swedbank` (20★) y `mhnramesh/mhngroups` (3★)
⇒ **3 de 16 = 0,1875**, comparable al 3 de 20 = 0,15 de la 104.
🔑 **`105-P4c` selló ≥ 11 y midió 86: un bar cumplido 7,8 veces que no midió nada —`104-D5` por tercera pasada
seguida, y esta vez en mi propio sobre.** **Lo que sí mide es la composición: 6 publicables de 86 = 0,070.**

"""

REPOS = """## 2026-12-29 — pasada 105: 🥇🥇🥇 **el filtro de dominio de esta KB rechaza el 81 % de `repos/foundations.md`**

> **Serie de ruido #45.** Ver `agents/trending.md` de esta misma fecha para las agujas y para la corrección de
> licencia que abre la pasada.

Nominación 1 de la 104, **cerrada, cero red** (`compose/pasada105_falso_negativo.json`).

| conjunto | n | rechazados por `pertenece()` | proporción |
|---|---|---|---|
| **lo que esta KB PUBLICA como fundacional** | 824 | **670** | **0,8131** |
| lo mismo, canal `slug` solo | 824 | 745 | 0,9041 |
| **lo que una AGUJA devuelve** (los 45 de artefacto) | 45 | **1** | **0,0222** |

Reparto: `sin_DOMINIO` **653** · `ANTI` **9** · `sin_VIAJE_PROPIO` **8** · aceptados **154** — **suma 824**.

🥇🥇🥇 **81 % de lo propio contra 2 % de lo ajeno. El filtro no mide pertenencia al vertical: mide si la palabra
de la consulta sobrevivió al nombre del repositorio.** Lo devuelto por `travel agent skill` lleva «travel» en el
slug **por construcción**; `graphhopper`, `valhalla`, `motis`, `photon`, `iata-parser`, `osm-to-netex` y
**`MobilityData/gbfs` (933★)** no llevan ninguna palabra del vertical **porque son infraestructura**.
🔴 **`105-P1b` REFUTADA:** quitar la descripción sólo sube el rechazo **9,1 puntos**, no los 20 sellados ⇒ **lo
decide el SLUG**. ⇒ **`Patrón 154`: no usar un filtro de PALABRA como filtro de DOMINIO cuando la capa base no
se nombra con las palabras del vertical.**

### 🔧 La guardia de concesión vacía, al corpus entero — y dos defectos míos que hubo que arreglar antes

**`105-P2a`: 2 de 414 ficheros distintos = 0,0048** contra el bar **0,043**. ✅ **ACIERTO.** 🔑 **El 4,3 % de la
104 era propiedad de SU estrato, no del corpus, y la diferencia va en dirección SEGURA.**

| concesión vacía | bytes | huella | qué le falta |
|---|---|---|---|
| [salaamalykum/Chinese-Muslim-Travel](https://github.com/salaamalykum/Chinese-Muslim-Travel) | **45 B** | `3c55a9a28a9f` | título + copyright, **sin párrafo que conceda**. Consta ya como **la única de su clase en todo el corpus** |
| [bis-med-it/pysdmx](https://github.com/bis-med-it/pysdmx) | **649 B** | `dd74cd0cfb6f` | **concede POR REFERENCIA** (*«licensed under Apache-2.0»*) sin el texto. **Clase distinta: hay que separarlas** |

🔴 **La primera medición dijo `REFUTADA 0,0626` y era MÍA.** `105-D2`: mi extractor de bytes **no admitía el
ESPACIO como separador de millares** y el corpus usa **dos** (`.` **2.915** veces, ` ` **120**) ⇒ `11 351 B`
casaba como `351`, **65 filas inventadas**. `105-D3`: ligué bytes y huella **por posición en la línea**, lo que
no es una ligadura ⇒ **3 falsos positivos**; y el arreglo por adyacencia **perdió el único verdadero positivo**.
⇒ **Tres ligaduras, tres resultados, ninguna fiable; se fue a los bytes.** ⇒ **`Patrón 155`: una fila de esta KB
NO es un registro** —publica varias cifras de bytes y varias huellas por fila—.

"""

def inserta(fichero, ancla, bloque):
    t = open(fichero, encoding="utf-8").read()
    n = t.count(ancla)
    print(f"  {fichero}: ancla «{ancla[:52]}…» -> {n} coincidencia(s) (se espera 1)")
    if n != 1: sys.exit(f"🔴 ABORTA: {n} coincidencias, obligacion 113")
    open(fichero, "w", encoding="utf-8").write(t.replace(ancla, bloque + ancla, 1))
    print(f"  ✅ insertado; {fichero} pasa a {len(open(fichero,encoding='utf-8').read().splitlines())} lineas")

print("=== PREPEND en los dos trending.md (obligacion 113 + 120)")
inserta("agents/trending.md", "## 2026-12-29 — pasada 104: 🥇🥇🥇 **las ocho consultas obligadas", AGENTES)
inserta("repos/trending.md",  "## 2026-12-29 — pasada 104: **el estrato de DATOS existe", REPOS)
