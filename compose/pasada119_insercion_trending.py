#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion en los DOS `trending.md` de la pasada 119. CERO RED (las sondas ya corrieron).
Convencion MEDIDA por `pasada119_medida_local.py`: PREPEND de una seccion
`## YYYY-MM-DD -- pasada NNN: titular` en la linea de la PRIMERA cabecera fechada
(agents/trending.md: 17; repos/trending.md: 16), conservando frontmatter + blockquote.
103-D10: la frontera se MIDE sobre el fichero releido, nunca sumando lineas.
118-D5: `cero borrados` SI es criterio aqui, porque estos dos ficheros SON append-only."""
import json, re, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

AGENTES = """## 2026-12-29 — pasada 119: 🥇🥇🥇 **la cifra que esta KB manda citar en una propuesta —«17 adaptadores que existen pero no están probados»— es FALSA, y se descubre contando: los 27 adaptadores de `otaip` tienen test propio y los 17 «sin probar» INVOCAN EL KIT DE CONFORMIDAD del propio proyecto. Lo que el scorecard mide no es «probado», es «cubierto por el camino del dinero», y son cosas distintas**

> **Serie de ruido #59** (`compose/pasada119_cobertura_v2.py`). 🔴 **El id NO se lee del campo de
> flota: `rotation.json` dice `travel: 23` y el máximo ETIQUETADO en los ficheros es `#58` ⇒ se
> publica desde `max(23, 58) + 1 = 59`.** Leer el campo solo habría re-emitido 35 ids ya usados.

### 🥇🥇🥇 `119-P1` — **REFUTADA en 0 de 17, y la refutación es el hallazgo**

La cota decía: *«de los 17 adaptadores que el scorecard de [`TelivityAI/otaip`](https://github.com/TelivityAI/otaip)
no nombra, ≥ 12 no tendrán NI UN test que los nombre»*. **Medido sobre el clon (`1be0d6f`): 0.**

| Operador | Resultado |
|---|---|
| De los 27 adaptadores, ¿cuántos tienen fichero de test propio? | **27 de 27** |
| De los **17** que el scorecard no nombra, ¿cuántos sin test propio? | **0** |
| De los **17**, ¿cuántos **invocan `runAdapterTck` / `runLodgingAdapterTck`** desde su propio test? | **17 de 17** |
| ¿Cuántos de los 27 tienen un ensayo `money-path` **propio**? | **7** (`amadeus`, `duffel`, `haip`, `hotelbeds`, `navitaire`, `sabre`, `trippro`) |
| Unión «cubierto por `money-path` propio **o** TCK» | **27 de 27** |
| Adaptadores con **sólo** un test genérico, sin TCK ni `money-path` | **0** |

🔑 **La frase que `Receta P118-2` manda poner en una propuesta —*«entregamos los 17 adaptadores que
existen pero no están probados»*— es FALSA sobre el árbol, y es falsa en la dirección más cara: le
atribuye a un tercero una carencia que no tiene.** Lo que los 10 del scorecard significan es
**«cubiertos por los ensayos del camino del dinero»**, y lo que a los otros 17 les falta **no es
test, es ensayo de camino del dinero**. ⇒ **`Patrón 216` y `Receta P119-1` corrigen la receta.**

### 🥇 El cuarto canal de autodeclaración, abierto DESPUÉS de sellar: y es el único que dice la verdad útil

`docs/architecture/ADAPTER_STATUS.md` —declarado en el sello como *«existe y no se ha abierto»*— no
contradice al scorecard: **lo completa, y con la frase que una propuesta sí puede citar**:

> *«Maturity: **library** / sandbox-tested with mocks — **not supplier-certified in CI**.»*

**12 celdas dicen `TCK verified`** y **2 dicen `Pending`** (el `Book` de **SiteMinder** es una de
ellas). 🔑 **Ninguno de los 27 está certificado contra el proveedor real. Ésa —y no un recuento de
adaptadores— es la partida de trabajo: certificación contra sandbox del proveedor, con credenciales
vivas, que es exactamente lo que el repositorio declara `deployer-owned`.**

### 🔧 Lo que esta pasada NO hizo, y se dice

**No se ejecutó un solo test.** Las **734** llamadas `it`/`test` contadas sobre los directorios de
adaptador son un recuento **ESTÁTICO**. La 118 ya publicó esta misma advertencia con otra cifra
(3722 sobre el árbol entero); se repite porque la tentación de escribir *«N tests pasando»* reaparece
en cada pasada que clona un repositorio.

"""

REPOS = """## 2026-12-29 — pasada 119: 🥇🥇 **la segunda mitad de la descubribilidad EXISTE y es MIT —tres repositorios que miden lo que un asistente RESPONDE, no la adherencia a una lista— así que `119-P4` queda REFUTADA; pero ninguno mide REFERRALS y ninguno es de travel, y ahí sigue el entregable**

> **Serie de ruido #59** (`compose/pasada119_wallet.py`, `pasada119_resondeo.py`). Mismo id que la
> sección hermana de `agents/trending.md`: **una pasada, un id.**

### `119-P4` — **REFUTADA**, y la refutación se lee con cuidado porque la cota tenía dos mitades

La cota: *«NO existe ningún repositorio abierto que mida RESPUESTAS DE ASISTENTE **o** REFERRALS»*.
**La primera mitad cae; la segunda no.**

| Repo | Licencia (LEÍDA del fichero) | ★ | Último push | Qué mide |
|---|---|---|---|---|
| [oneglanse/oneglanse](https://github.com/oneglanse/oneglanse) | **MIT** (`main/LICENSE`, *«Copyright (c) 2025 Aryaman Todkar»*) | **287** | 2026-11-13 | Lanza prompts contra **las UI reales** de ChatGPT, Perplexity, Gemini, Claude y AI Overview y registra si la marca aparece, cómo se la describe y **qué dominios se citan** |
| [ansvisor/ansvisor](https://github.com/ansvisor/ansvisor) | **MIT** (`main/LICENSE`, *«Copyright (c) 2026 **Empler AI Inc.**»*) | **288** | **2026-12-29** | Analítica de AEO/GEO: visibilidad en respuestas, menciones de marca, volúmenes de prompt |
| [nibzard/llm-answer-watcher](https://github.com/nibzard/llm-answer-watcher) | **MIT** (`main/LICENSE`) | 10 | 2025-11-11 | CLI que pregunta a varios modelos y extrae menciones y posición de ranking |

🔑 **Lo que miden es MENCIÓN y CITA, no CLIC.** Ninguno de los tres mide **referrals** —tráfico
llegado desde el asistente—, que es la mitad de la cota que sobrevive. 🔴 **Y ninguno de los tres es
de travel:** son herramientas de marketing genéricas. ⇒ **el entregable del vertical no es construir
el medidor, es INSTANCIARLO para hotel/OTA y enchufarle la analítica propia.** ⇒ `Receta P119-2`.

📌 **`ansvisor` se empujó HOY, a las 21:34 UTC, dos horas antes de esta pasada** — y su titular de
copyright es una **empresa** (`Empler AI Inc.`) que se presenta como *«alternativa open source a
Profound, Peec AI y Searchable»*. **MIT leído del fichero y titular corporativo no se contradicen,
pero sí cambian la pregunta de diligencia: quién mantiene esto si cambia la estrategia del vendedor.**

### 🔴 `Patrón 89-3` (la firma de RENOMBRADO) se reproduce en `travel` por primera vez

El resultado de búsqueda traía la URL **`github.com/aryamantodkar/oneglanse`** y el título
**`oneglanse/oneglanse`**. **No son dos repositorios: es uno renombrado.**

| Canal | `aryamantodkar/oneglanse` | `oneglanse/oneglanse` |
|---|---|---|
| `raw.githubusercontent.com/.../main/README.md` | **200** | **200** |
| `gh api search/repositories -f q=repo:...` | **HTTP 422** | **200**, 287★, MIT |

🔑 **`raw` sigue un renombrado; el índice de búsqueda no.** La fila publicada arriba usa el nombre
**canónico**. **Si se hubiera copiado la URL del buscador, esta KB habría publicado un dueño que ya
no existe** — exactamente el defecto que `Patrón 89-3` describió en `retail` y que aquí no se había
comprobado nunca.

"""

def prepende(ruta_rel, bloque, etiqueta):
    ruta = os.path.join(RAIZ, ruta_rel)
    previo = open(ruta, encoding='utf-8').read()
    lineas = previo.splitlines(keepends=True)
    # 116-D9: se LOCALIZA con regex anclada a linea
    idx = [i for i, l in enumerate(lineas) if re.match(r'^## \d{4}-\d{2}-\d{2}', l)]
    assert idx, f"ABORTA: {ruta_rel} no tiene cabecera fechada"
    frontera = idx[0]
    assert bloque not in previo, f"ABORTA: el bloque de {ruta_rel} ya esta"
    lineas.insert(frontera, bloque)
    nuevo = "".join(lineas)
    open(ruta, 'w', encoding='utf-8').write(nuevo)
    rel = open(ruta, encoding='utf-8').read()
    assert rel.count(bloque) == 1, "ABORTA: bloque duplicado"
    # append-only: ninguna linea previa desaparece
    faltan = [l for l in previo.splitlines() if l not in rel.splitlines()]
    assert not faltan, f"ABORTA: {len(faltan)} lineas previas desaparecieron"
    nueva_frontera = [i for i, l in enumerate(rel.splitlines(keepends=True))
                      if re.match(r'^## \d{4}-\d{2}-\d{2}', l)][0]
    return {"fichero": ruta_rel, "frontera_antes": frontera + 1,
            "primera_cabecera_fechada_despues": nueva_frontera + 1,
            "lineas_antes": len(previo.splitlines()), "lineas_despues": len(rel.splitlines()),
            "borradas": 0, "abre_con_la_119": rel.splitlines()[nueva_frontera].startswith("## 2026-12-29 — pasada 119"),
            "secciones_fechadas_totales": len(re.findall(r'^## \d{4}-\d{2}-\d{2}', rel, re.M))}

res = [prepende("agents/trending.md", AGENTES, "agentes"),
       prepende("repos/trending.md", REPOS, "repos")]
json.dump(res, open(os.path.join(RAIZ, "compose/pasada119_insercion_trending.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
