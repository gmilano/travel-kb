#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPEND en los dos `trending.md` -- pasada 109 (travel).
🔴 Obligacion 113: toda edicion se ancla con un CONTEO de coincidencias.
🔴 `108-D8`: APPEND-ONLY no significa "subcadena contigua": un PREPEND parte el cuerpo por
   disenyo. Lo que debe quedar intacto es LA HISTORIA DESDE LA SECCION FECHADA ANTERIOR A EOF.
"""
import os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

AGENTES = """## 2026-12-29 — pasada 109: 🥇🥇🥇 **la aguja que la 108 tiró por «mal formada» era la MEJOR CLASE NEGATIVA que esta KB ha tenido, y con ella el filtro recomendado falla en 11 de 11**

> **Serie de ruido #49** (`compose/pasada109_serie_ruido.py`), **obligación 124**:
> `compose/pasada108_ruido_resultado.json` campo `serie` = **48** ⇒ **#49**. **No del campo `travel: 23`**
> (26 ids por debajo). Agujas de esta pasada: las **tres variantes de `SIRI`** de la nominación 4.

### 🥇🥇🥇 `109-M1` — La clase negativa difícil no había que construirla: estaba en la basura de la pasada anterior

La **nominación 3** pedía construir una clase negativa difícil con *«las 32 fichas de marketing que la 106
auditó»*. **No hizo falta.** La pasada 108 sondeó la aguja `SIRI`, obtuvo `total_count` = 25.597 con
`DOMINIO_sí` = 0, la declaró **homónimo mal formado** (`Patrón 164`) y **descartó las 30 filas**.

🔑 **Esas 30 filas son una clase negativa casi perfecta.** Etiquetadas a mano esta pasada: **1 artefacto de
viaje** (`motis-project/motis`) **y 29 que no lo son** — Apple Siri, HomeKit, `sirix`/`sirius` (bases de
datos), `sirikali` (GUI de cifrado), SiriusXM. **Cumple las tres obligaciones y se verificó en código:**

| Obligación | Qué exige | Cómo lo cumple |
|---|---|---|
| **132** independencia | la clase no la produce el instrumento juzgado | las filas vienen de `search/repositories`; **las etiquetas las escribe esta pasada leyendo descripciones** |
| **134** dificultad | compartir vocabulario con el instrumento | **`siri` está LITERALMENTE en `CAPAS["normas_transporte"]`** |
| **135** autoría | las etiquetas no las escribió el filtro | ✅ el reparto `sí`/`no` de la 108 (0/30) **no se usa** |

### 🔴 Y el resultado invierte la recomendación de `Patrón 163`

`Patrón 163` recomendó `capa_de()` sobre `pertenece()` porque medía **FP 0/3**. Sobre esta clase:

| Filtro | FP sobre los 29 | **FP estrato DIFÍCIL (11)** | FP estrato FÁCIL (18) | ¿recupera `motis`? |
|---|---|---|---|---|
| `pertenece()` (la de la 108) | **0/29** = 0,0000 | **0/11** = 0,0000 | 0/18 | 🔴 no |
| `pertenece_v2` (17 términos) | 11/29 = 0,3793 | **11/11 = 1,0000** | 0/18 | 🔴 no |
| **`pertenece_v2` (11 descontaminados)** | **0/29** = 0,0000 | **0/11** = 0,0000 | 0/18 | 🔴 no |
| `capa_de()` **sola** | 11/29 = 0,3793 | **11/11 = 1,0000** | 0/18 | ✅ sí |
| **COMPUESTO `v2(11) OR capa`** | 11/29 = 0,3793 | **11/11 = 1,0000** | 0/18 | ✅ sí |

🔑 **`capa_de()` falla en el 100 % del estrato difícil y en el 0 % del fácil.** El `FP 0/3` que lo recomendó
**no medía nada**: sus tres negativos eran fichas de aerolínea, que no comparten vocabulario con la capa.
📌 **El precio exacto del `OR`: recupera `motis` (1 positivo) y mete 11 falsos positivos. 1 a 11.**

### 🔴 El gate de la obligación 134 declaró «fácil» una clase cuyo estrato difícil tiene el 100 % del error

El gate mide *«negativos que comparten ≥ 1 token con el vocabulario, bar ≥ 0,50»* y dio **11/29 = 0,3793 ⇒
clase FÁCIL**. 🔑 **Pero los 11 que comparten token SON EXACTAMENTE los 11 falsos positivos.** La clase no es
fácil: **es BIMODAL, y el gate la promedió hasta hacerla parecer fácil.**
⇒ **se estratifica en vez de aflojar el bar** — `Patrón 167`.
"""

REPOS = """## 2026-12-29 — pasada 109: **una aguja desambiguada devuelve 7 repositorios nuevos verificados el mismo día en que las OCHO consultas obligadas devuelven CERO por décima vez**

### `109-P4` — `SIRI` desambiguada: de 25.597 resultados a 20, 8 y 2

`Patrón 164` dejó la firma de homonimia: *`total_count` alto con `DOMINIO_sí` = 0 en la primera página*.
La nominación 4 pidió probar tres variantes. **Las tres bajan de 5.000, y las tres devuelven dominio:**

| Variante | `total_count` | devueltos | admite `v2` | admitía `pertenece()` | ya en la KB | **NUEVOS** |
|---|---|---|---|---|---|---|
| `SIRI` (desnuda, pasada 108) | **25.597** | 30 | — | **0** | 0 | **0** |
| **`SIRI NeTEx`** | **20** | 20 | 16 | 3 | 7 | **9** |
| **`SIRI-SX`** | **8** | 8 | 7 | 1 | 1 | **6** |
| **`SIRI realtime transport`** | **2** | 2 | 2 | 1 | 1 | **1** |

🔑 **La norma existía y el inventario también; lo que no servía era el nombre de la aguja.** Tres palabras de
contexto convierten 25.597 resultados inútiles en 30 con 16 de dominio. ⇒ `Patrón 168`.

### Las 7 filas nuevas, con la licencia LEÍDA DEL FICHERO y no del badge

| Repo | Licencia (leída) | ★ | Último push | Qué es |
|------|-----------------|---|-------------|--------|
| [openTdataCH/siri-sx-situation-monitor](https://github.com/openTdataCH/siri-sx-situation-monitor) | **MIT** (`LICENSE`@main, 1.068 B) | 7 | 2026-12-21 | Monitor de *situations* SIRI-SX del open-data suizo |
| [openTdataCH/siri-sx-map](https://github.com/openTdataCH/siri-sx-map) | **MIT** (`LICENSE`@main, 1.068 B) | 2 | 2026-05-12 | Cliente/servidor de mapa SIRI-SX |
| [bozsikarmand/budapest-transit-delays-siri-netex](https://github.com/bozsikarmand/budapest-transit-delays-siri-netex) | **MIT** (`LICENSE`@main, 1.077 B) | 0 | 2026-12-17 | **Convierte GTFS y GTFS-RT a NeTEx y SIRI ET/SX, validado contra los XSD oficiales** |
| [hupe1980/siri-transit](https://github.com/hupe1980/siri-transit) | 🥇 **MIT *Y* Apache-2.0** (reparto DOBLE: `LICENSE-MIT` 1.069 B + `LICENSE-APACHE`) | 0 | **2026-12-29** | SIRI (EN 15531) para **Rust y Python**: llegadas, trayectos, posición de vehículo, incidencias |
| [Henningzen/clj-transmodel](https://github.com/Henningzen/clj-transmodel) | **EPL-1.0** (`LICENSE`@main, 11.219 B) | 0 | 2026-08-25 | NeTEx, SIRI (ET/SX/VM) y Transmodel (EN 12896) en Clojure |
| [gatemezing/netex-siri2lc](https://github.com/gatemezing/netex-siri2lc) | **MIT** (`LICENSE`@main, 1.066 B) | 0 | 2026-02-08 | NeTEx/SIRI a *linked connections* |
| [jasperro/dris_rs](https://github.com/jasperro/dris_rs) | **MIT** (`LICENSE`@main, 1.072 B) | 0 | 2026-03-26 | DRIS (panel de información al viajero) desde NeTEx y SIRI |

⚠️ **Cinco de las siete tienen 0 estrellas y se publican igual, con el dato delante:** son
**implementaciones de norma**, no productos. `bozsikarmand/...` y `hupe1980/...` tienen **push de diciembre de
2026** — `hupe1980/siri-transit`, **del día de esta pasada**.

### 🔴 Tres defectos del lector de concesión, los tres arreglados antes de publicar fila alguna

1. 🥇 **`109-D3` — un reparto DOBLE era invisible por construcción.** El lector paraba en el PRIMER fichero
   hallado. `hupe1980/siri-transit` envía `LICENSE-MIT` **y** `LICENSE-APACHE`: **se habría publicado «MIT»,
   que es la MITAD del permiso.** La API, por su parte, decía `Apache-2.0` — **la otra mitad** (`Patrón 166`).
   ✅ Ahora se barren **todos** los nombres y se publica `REPARTO_DOBLE` con la lista.
2. 🔴 **`109-D4` — rama `EPL` mal especificada, calcada de `108-D4`.** El cuerpo de EPL-1.0 **no empieza por su
   título**: empieza por *«THE ACCOMPANYING PROGRAM IS PROVIDED UNDER THE TERMS OF THIS ECLIPSE PUBLIC
   LICENSE»*. El lector devolvía `None` sobre **11.219 B de EPL-1.0 limpia**, y `None` se lee como *sin
   concesión*. **Es exactamente el defecto que la 108 ya había pagado con `EUPL`, en otra familia.**
3. 📌 **`yealexchen/flyai`: la búsqueda web lo da como MIT; `search/repositories` lo da AUSENTE y `raw` no
   encuentra concesión en 20 nombres × 2 ramas.** **No se publica.** Una aserción de un roundup no es un
   hallazgo, y **un 404 tampoco.**
"""

def prepend(fichero, bloque, ancla):
    t = open(fichero, encoding="utf-8").read()
    n = len(re.findall(ancla, t, re.M))
    print(f"=== {fichero}: ancla `{ancla}` -> {n} coincidencia(s)")
    if n != 1: sys.exit(f"🔴 ABORTA: se esperaba 1 coincidencia, hay {n} (obligacion 113)")
    hist_antes = t[re.search(ancla, t, re.M).start():]
    lineas_antes = len(t.split("\n"))
    nuevo = re.sub(ancla, bloque.rstrip() + "\n\n" + r"\g<0>", t, count=1, flags=re.M)
    # `108-D8`: la comprobacion correcta es que la HISTORIA DESDE LA SECCION ANTERIOR siga intacta
    if hist_antes not in nuevo: sys.exit("🔴 ABORTA: la historia previa no sobrevive intacta")
    open(fichero, "w", encoding="utf-8").write(nuevo)
    print(f"    ✅ {lineas_antes} -> {len(nuevo.split(chr(10)))} lineas; historia previa INTACTA "
          f"({len(hist_antes.split(chr(10)))} lineas desde la seccion de la 108 a EOF)")

prepend("agents/trending.md", AGENTES, r'^## 2026-12-29 — pasada 108: 🥇')
prepend("repos/trending.md",  REPOS,   r'^## 2026-12-29 — pasada 108: \*\*seis agujas')
