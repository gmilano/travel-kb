#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion PREPEND en los dos `trending.md` -- pasada 104 (travel).
Obligacion 113: TODA EDICION DE TEXTO SE ANCLA CON UN CONTEO DE COINCIDENCIAS.
Obligacion 120: un numero de linea en un corpus con PREPEND caduca => se ancla por CONTENIDO.
"""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

AGENTES = """## 2026-12-29 — pasada 104: 🥇🥇🥇 **las ocho consultas obligadas devuelven CERO y cuatro agujas de ARTEFACTO devuelven 45, el mismo día — lo agotado eran LAS AGUJAS, no el canal**

> **Serie de ruido #44** (`compose/pasada104_serie_ruido.py`). 🔴 **El id se DERIVA en código por la
> obligación 124 que la 103 estrenó:** `compose/pasada103_ruido_resultado.json` campo `serie` = **43** ⇒ **#44**.
> **No se deriva del campo `travel: 23` de `rotation.json`** (21 ids por debajo) **ni del máximo tipográfico**
> (que mezcla la numeración abandonada de la 76–77). **Cuarta pasada consecutiva en que la regla de flota, leída
> literal, daría mal aquí.**
> 🔴 **Y el chequeo de colisión del id dio FALSO POSITIVO** (`104-M2`): `#44` casa por subcadena en
> `agents/trending.md`, y al imprimir el contexto las dos coincidencias son **`#443`** y **`#440`** —ids de otra
> serie cuyo prefijo coincide. **La obligación 115 no dice que un id NUMÉRICO colisiona por prefijo.**
> **Lo resolvió MIRAR QUÉ ERA EL ACIERTO, no el booleano** — tercera vez el mismo día que esa es la salida.
> **Agujas:** `anti_cjk` (`total_count` 8, dominio 0 de 8 — control de acrónimo limpio) · `语料`
> (**3.248**, dominio **0 de 30**, mediana **4.084★** — el canal de corpus en chino es enorme y **no es de
> viaje**: `语料` sola devuelve PNL general) · `NeTEx` (**883**, **19 de 30 YA en esta KB**, mediana **35★**).

### 🥇 El contraste que define la pasada: 0 contra 45, mismo día, mismo entorno, misma API

| canal | repos nuevos de la industria | veredicto sellado |
|---|---|---|
| 4 consultas obligadas **REGIONALES** | **0** | `104-P5a` **ACIERTO** (21.ª pasada) |
| 4 consultas obligadas **GLOBALES** | **0** | `104-P5b` **ACIERTO** — 🔴 **4.ª consecutiva, canal AGOTADO** |
| 4 agujas con **eje de ARTEFACTO** | **45** | `104-P5c` **ACIERTO** (bar ≥ 1) |

🔑 **Las ocho obligadas se corrieron IGUAL; las cuatro de artefacto se AÑADIERON, no sustituyeron** —la
nominación 5 proponía sustituirlas y eso cambia una consulta obligada del prompt de flota, **así que se propone,
se declara y la decisión queda en el dueño.** 🥇 **Pero el dato ya no es ambiguo: `travel agent skill` sola
tiene `total_count` = 379 y `MCP server hotel booking`, 69. Veinte pasadas llamaron "agotado" a un canal que
tenía 379 repositorios detrás de una aguja que nadie había escrito.**
🔴 **Una de las cuatro, `GDS NDC open source client`, devolvió `total_count` = 0**: una aguja que no devuelve
nada **no es inventario ausente, es una aguja mal formada** (obligación 82).
🔴 **Y la tasa de falso positivo de dominio de la aguja productiva, declarada: 3 de 20** —escenas 3D, scraping
genérico y montaje de vídeo pasaron `pertenece()` y **no se publicaron.**

**Lo publicado en `agents/top.md` de esta fecha:** 14 filas, **11 MIT leídas del fichero**, 1 **CC-BY sobre
código de agente** (primera vez en esta KB) y 2 **sin concesión legible en 36 sondas**. **Estrato nuevo:
*agent skill* de viaje** —Claude Code, Codex, OpenClaw— del que esta KB tenía **cero** filas.

"""

REPOS = """## 2026-12-29 — pasada 104: **el estrato de DATOS existe, son 103 corpus, y 74 de ellos no conceden nada**

> **Serie de ruido #44.** Ver `agents/trending.md` de esta misma fecha para las agujas, para la
> **obligación 124** y para el **falso positivo por prefijo numérico** del chequeo de colisión (`104-M2`).

🥇🥇🥇 **La nominación 4 de la 103 —*la consulta de dataset, que nunca se ha corrido*— se corrió.** `104-P4a`
selló **≥ 5** y midió **103** corpus nuevos. **El riesgo declarado de antemano (*«los datasets viven en Hugging
Face y Kaggle»*) NO se materializó:** seis agujas de dato dieron `total_count` **1.474 · 407 · 219 · 620 · 2 · 2**.

| familia leída del fichero | n | lectura |
|---|---|---|
| 🔴 **SIN CONCESIÓN LEGIBLE** (18 grafías × 2 ramas) | **74 (71,8 %)** | **la clase dominante del estrato** |
| MIT | 20 | **1 de ellas sin párrafo operativo** |
| CC0 · CC-BY-4.0 | 2 · 1 | ✅ la familia que `104-P4b` predijo |
| Apache-2.0 · BSD-3 · GPL-3.0 · MPL-2.0 · sin familia | 2 · 1 · 1 · 1 · 1 | |
| **suma comprobada** | **103** | obligación 118 |

`104-P4b` selló **< 0,50** de permisivas de CÓDIGO y midió **23 de 103 = 0,2233**. **ACIERTO**, y en dirección
contraria al hábito de esta KB: **las 1.012 filas fundacionales se filtraron por MIT/Apache/BSD, y un DATO no
se licencia como un CÓDIGO.**

🥇 **Y el estrato de datos destapa lo que tres idiomas de búsqueda de CÓDIGO no destaparon: EMEA.** Los corpus
nuevos incluyen **árabe** (`AFRD`, reseñas falsas, tres dominios — **sin concesión**), **indonesio**
(`IndoHotelABSA`, primer ABSA hotelero a gran escala — **MIT**) y **chino** (`Chinese-Muslim-Travel` — ver
abajo). 🔑 **La pasada 103 midió que la cobertura es función del IDIOMA del canal; esta mide que también es
función del ESTRATO. EMEA no estaba ausente: estaba en los datos, no en el código.**

🔴 **El hallazgo que ninguna predicción pedía: una concesión puede NO CONCEDER NADA.**
`salaamalykum/Chinese-Muslim-Travel` publica un `LICENSE` de **45 B** con el **título** `MIT License` y una línea
de copyright, **sin el párrafo que concede**. Todos los instrumentos de esta KB lo leen `MIT` porque `FAMILIAS`
casa el **título**. **De las 23 permisivas de este estrato, 22 tienen párrafo operativo y 1 no (4,3 %).** La
firma de tamaño es la guardia: las que conceden miden **1.062–11.357 B**; la vacía, **45 B**. ⇒ `Patrón 148`.

"""

def inserta(fichero, ancla, bloque):
    t = open(fichero, encoding="utf-8").read()
    n = t.count(ancla)
    print(f"  {fichero}: ancla «{ancla[:48]}…» -> {n} coincidencia(s) (se espera 1)")
    if n != 1: sys.exit(f"🔴 ABORTA: {n} coincidencias, obligacion 113")
    open(fichero, "w", encoding="utf-8").write(t.replace(ancla, bloque + ancla, 1))
    print(f"  ✅ insertado; {fichero} pasa a {len(open(fichero,encoding='utf-8').read().splitlines())} lineas")

print("=== PREPEND en los dos trending.md (obligacion 113 + 120)")
inserta("agents/trending.md", "## 2026-12-29 — pasada 103: **el canal de búsqueda era MONOLINGÜE", AGENTES)
inserta("repos/trending.md",  "## 2026-12-29 — pasada 103: **la nominación mejor puntuada de la 102", REPOS)
