#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Appends a EOF de la pasada 119: agents/top.md, repos/foundations.md, verticals/solutions.md.
Convencion MEDIDA: estos tres APPENDEAN al final del fichero. CERO RED.
118-D5: aqui NO rige «cero borrados» como criterio ciego -- esta pasada no reescribe filas, asi
        que el criterio SI aplica y se comprueba.
118-D7: el compilador lee FILAS DE TABLA; ningun slug de ejemplo entra como dato."""
import json, re, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOP = """

## Pasada 119 (2026-12-29) — 🥇🥇🥇 la tabla adaptador × cobertura de `otaip`, y la corrección de una cifra que esta KB mandaba citar

> **Serie de ruido #59.** Medido sobre el clon `1be0d6f` de
> [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) (Apache-2.0, 50★).
> 🔴 **CERO TESTS EJECUTADOS: todos los recuentos de casos son ESTÁTICOS.**

`Receta P118-2` manda poner en una propuesta *«entregamos los **17 adaptadores que existen pero no
están probados**»*. **Esta pasada abrió los 228 ficheros de test del árbol y la frase no se sostiene.**

| Adaptador | Familia | ¿en los 10 del scorecard? | Test propio | Invoca el TCK | `money-path` propio |
|---|---|---|---|---|---|
| `sabre` | Connect (GDS) | ✅ | ✅ | — | ✅ |
| `amadeus` | Connect | ✅ | ✅ | — | ✅ (×2: `create-booking`, `cancel`) |
| `travelport` | Connect (GDS) | ✅ | ✅ | ✅ | — |
| `navitaire` | Connect (LCC) | ✅ | ✅ | — | ✅ |
| `trippro` | Connect (Mondee) | ✅ | ✅ | — | ✅ |
| `verteil` | Connect (NDC) | ✅ | ✅ | ✅ | — |
| `accelya` | Connect (FLX NDC) | ✅ | ✅ | ✅ | — |
| `haip` | Connect | ✅ | ✅ | — | ✅ |
| `duffel` | standalone | ✅ | ✅ | — | ✅ |
| `hotelbeds` | standalone | ✅ | ✅ | — | ✅ |
| `airgateway` | Connect (NDC v1.2) | ❌ | ✅ | ✅ | — |
| `mystifly` | Connect (OnePoint) | ❌ | ✅ | ✅ | — |
| `pkfare` | Connect (Buyer API) | ❌ | ✅ | ✅ | — |
| `kyte` | Connect | ❌ | ✅ | ✅ | — |
| `apaleo` | standalone (PMS) | ❌ | ✅ | ✅ | — |
| `beds24` | standalone (PMS/VR) | ❌ | ✅ | ✅ | — |
| `booking-demand` | standalone | ❌ | ✅ | ✅ | — |
| `channex` | standalone (channel mgr) | ❌ | ✅ | ✅ | — |
| `cloudbeds` | standalone (PMS) | ❌ | ✅ | ✅ | — |
| `expedia-rapid` | standalone | ❌ | ✅ | ✅ | — |
| `hostaway` | standalone (VR) | ❌ | ✅ | ✅ | — |
| `mews` | standalone (PMS) | ❌ | ✅ | ✅ | — |
| `nuitee-liteapi` | standalone | ❌ | ✅ | ✅ | — |
| `opera-cloud` | standalone (Oracle) | ❌ | ✅ | ✅ | — |
| `priceline` | standalone (PPN) | ❌ | ✅ | ✅ | — |
| `ratehawk` | standalone (ETG) | ❌ | ✅ | ✅ | — |
| `siteminder` | standalone (channel mgr) | ❌ | ✅ | ✅ | — |

**Los recuentos, para que nadie tenga que contar la tabla:** **27 de 27 con test propio** · **20
invocan el kit de conformidad** · **7 tienen ensayo `money-path` propio** · **unión = 27 de 27** ·
**0 con sólo un test genérico**.

🔑 **La partición que el scorecard sugiere —10 cubiertos, 17 sin probar— NO EXISTE en el árbol.** Lo
que separa a los 10 de los 17 **no es tener test**: es tener **ensayo del camino del dinero**, y de
los 10 sólo **7** lo tienen —`travelport`, `verteil` y `accelya` entran por el TCK, no por un
`money-path`—. ⇒ **la cifra correcta para una propuesta es «20 adaptadores sin ensayo de camino del
dinero propio», no «17 sin probar».** ⇒ `Receta P119-1`.

🔴 **Y la frase que de verdad hay que citar la da el cuarto canal, `docs/architecture/ADAPTER_STATUS.md`:**
*«Maturity: library / sandbox-tested with mocks — **not supplier-certified in CI**»*, con **12 celdas
`TCK verified`** y **2 `Pending`** (el `Book` de `siteminder`). **Ninguno de los 27 está certificado
contra el proveedor real.**

### 🔧 Dos filas de esta KB, re-medidas (no reescritas: anotadas aquí con su fecha)

| Repo | Lo que decía la KB | Medido el 2026-12-29 |
|---|---|---|
| [skhrvg/iata-ssim](https://github.com/skhrvg/iata-ssim) | MIT (1.063 B), **2★**, *«sólo cap. 7»* | **MIT** confirmado en `master/LICENSE`; **3★**; `pushed_at` **2026-05-14**. **Su módulo `ASM` sigue declarado «planned», no implementado** |
| [adamf/jetway](https://github.com/adamf/jetway) | 72.163 líneas de Go | **MIT** leído de `main/LICENSE` (*«Copyright (c) 2026 Adam Fletcher»*); **21★**; `pushed_at` **2026-12-27** |

"""

FOUND = """

## Pasada 119 (2026-12-29) — `ASM` deja de ser un hueco de código y pasa a tener PRECIO: USD 1.256

`Patrón 213` (pasada 118) concluyó que el hueco de `ASM` es de **acceso a la norma**. `119-P6` lo
convirtió en una pregunta de compra y la respuesta tiene cifra.

| Qué | Dato | Fuente |
|---|---|---|
| Manual SSIM, **36.ª edición**, impreso | **USD 1.256,00** (código `IATA9179-36`) | catálogo de distribuidor |
| Manual SSIM, 36.ª edición, **digital** | **USD 1.055,00** (código `IATA6179-36`) | catálogo de distribuidor **y** IATA Store (1.055,00 USD) |
| Vigencia de la 36.ª edición | **1 de marzo de 2026 → 28 de febrero de 2027** | ídem |

🔴 **`119-P6` ACIERTO: no existe publicación abierta y autoritativa del subconjunto `ASM`.** Y los
dos únicos repositorios que lo tocan **lo declaran ellos mismos**:

| Repo | Licencia (LEÍDA) | ★ | Qué dice de `ASM` |
|---|---|---|---|
| [skhrvg/iata-ssim](https://github.com/skhrvg/iata-ssim) | **MIT** (`master/LICENSE`) | 3 | cubre el **capítulo 7** (Schedule Data Set, ficheros `.ssim`); **el módulo `ASM` figura como «planned»** |
| [adamf/jetway](https://github.com/adamf/jetway) | **MIT** (`main/LICENSE`) | 21 | `pkg/ssim` cubre SSM y ASM **como perfil extensible**, y su documentación dice que **las especificaciones son de pago y no se compraron**: está construido sobre el vocabulario público |

🥇 **El hallazgo concreto, y es más barato de contar que de creer: las fuentes públicas ni siquiera
coinciden en QUÉ CAPÍTULO define `ASM`.** La página oficial de IATA sitúa la mensajería en el
**capítulo 4** (*Standard Schedules Message Procedure*); OAG escribe que el **capítulo 7** cubre
SSM/ASM; y la documentación de los parsers lo sitúa en el **capítulo 5**. 🔑 **Tres números para la
misma pregunta en fuentes públicas: no se puede ni localizar la especificación sin comprar el manual.
Eso es, con precio y con edición, la partida de compra que `Patrón 213` pedía nombrar.**

📌 **Para una propuesta:** la línea de `ASM` se presupuesta como **USD 1.055 de norma + el trabajo**,
y el trabajo es pequeño —la 118 midió que una gramática equivalente (`ssm.hcl`) son ~40 líneas de
HCL—. **Lo caro no es programarlo: es tener derecho a leer el formato.**

"""

VERT = """

### 🔧 Pasada 119 (2026-12-29) — la capa que le falta al vertical no es un PMS: es el medidor de visibilidad, y existe en MIT

`119-P4` buscaba un repositorio abierto que midiera **lo que un asistente RESPONDE** (y no la
adherencia a una lista de entidades `schema.org`, que es lo que la 118 midió con Ospivia). **Existe,
y son tres** — ver `repos/trending.md` de esta misma pasada para las filas con licencia leída:
[`oneglanse/oneglanse`](https://github.com/oneglanse/oneglanse) (MIT, 287★),
[`ansvisor/ansvisor`](https://github.com/ansvisor/ansvisor) (MIT, 288★) y
[`nibzard/llm-answer-watcher`](https://github.com/nibzard/llm-answer-watcher) (MIT, 10★).

🔴 **Ninguno es una plataforma vertical y por eso no entran en la tabla de arriba.** Se dejan aquí
porque cambian el ALCANCE de un encargo hotelero: hasta la 118, «descubribilidad» en esta KB era
*auditar el marcado de la ficha*; desde la 119 hay sustrato MIT para **medir el resultado** —si el
asistente nombra al hotel, cómo lo describe y qué dominios cita— sin construir el medidor.

**Lo que sigue sin existir, y es la mitad de la cota que sobrevivió:** **ninguno mide REFERRALS**
—tráfico efectivamente llegado desde el asistente—. ⇒ `Receta P119-2` cablea las dos mitades y dice
cuál hay que construir.

### 🔴 Nota de madurez que afecta a toda recomendación de esta KB que cite `otaip`

`docs/architecture/ADAPTER_STATUS.md` del propio proyecto declara sus 27 adaptadores como
***library / sandbox-tested with mocks — not supplier-certified in CI***. **Ninguna de las
plataformas de la tabla de arriba se recomienda como «certificada contra el proveedor»**, y en el
caso de `otaip` **el propio repositorio lo dice antes que nosotros**. 📌 **En una propuesta eso no es
un pero: es el alcance.**

"""

def append(rel, bloque):
    ruta = os.path.join(RAIZ, rel)
    previo = open(ruta, encoding='utf-8').read()
    assert bloque not in previo, f"ABORTA: el bloque de {rel} ya esta"
    nuevo = previo.rstrip("\n") + "\n" + bloque
    open(ruta, 'w', encoding='utf-8').write(nuevo)
    rel_txt = open(ruta, encoding='utf-8').read()
    assert rel_txt.count(bloque) == 1
    faltan = [l for l in previo.splitlines() if l not in rel_txt.splitlines()]
    assert not faltan, f"ABORTA: {len(faltan)} lineas previas desaparecieron en {rel}"
    # 118-D7: ninguna fila de PLANTILLA publicada como dato
    plantilla = re.findall(r'^\|\s*(?:Nombre|Repo|Licencia|owner/repo|OWNER/REPO)\s*\|\s*(?:Repo|Licencia|License)\s*\|',
                           bloque, re.M)
    assert not plantilla, f"ABORTA: fila de plantilla en {rel}"
    return {"fichero": rel, "lineas_antes": len(previo.splitlines()),
            "lineas_despues": len(rel_txt.splitlines()), "borradas": 0,
            "filas_de_plantilla": 0}

res = [append("agents/top.md", TOP),
       append("repos/foundations.md", FOUND),
       append("verticals/solutions.md", VERT)]
json.dump(res, open(os.path.join(RAIZ, "compose/pasada119_insercion_eof.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
