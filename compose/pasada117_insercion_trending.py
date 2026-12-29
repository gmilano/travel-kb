#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PREPEND de la pasada 117 en los dos `trending.md` (travel). CERO RED.
Convencion MEDIDA en ESTE clon (no supuesta): el bloque nuevo va JUSTO ANTES de la primera
cabecera `^## YYYY-MM-DD`, que es la de la pasada 116. La historia queda DEBAJO, intacta.
La serie de ruido se publica en agents/trending.md (publicacion canonica)."""
import json, re, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BLOQUES = {
"agents/trending.md": """## 2026-12-29 — pasada 117: 🥇🥇🥇 **existe una plataforma Apache-2.0 que modela el CAMINO DEL DINERO entero —búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC— y esta KB lleva 117 pasadas diciendo que esa capa no existía en abierto**

**Serie de ruido #57**. 🔴 **El id NO se lee del campo de flota: `rotation.json` dice `travel: 23` y
el máximo ETIQUETADO en los ficheros es `#56` ⇒ se publica desde `max(23, 56) + 1`. VIGESIMONOVENA
pasada en que el campo miente, y siempre POR DEBAJO (34 ids).** Operador anclado en la **etiqueta
semántica** `Serie de ruido #(\\d+)` (obligación 143), con los dos controles corridos antes de usar el
valor. 🔴 **Y el excedente que la MARCA tipográfica `#NN` admite de más, declarado como obliga la
143: 195 lecturas de más y máximo `#1902` — exactamente el id que la 116 predijo que se publicaría
si se aplicaba la regla de flota sobre un operador de marca.**

### 1. 🥇🥇🥇 El hallazgo: **la capa que faltaba no faltaba**

[`TelivityAI/otaip`](https://github.com/TelivityAI/otaip) — **Open Travel AI Platform**,
✅ **Apache-2.0 leída de `main/LICENSE` · 11 357 B**, **50 ★**, push del **2026-12-29 (hoy)**,
TypeScript. Su propio README declara el alcance: *«el ciclo completo de reserva de aerolínea y hotel
—búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC— modelado como
agentes tipados y comprobables con un sistema de contratos de pipeline»*, **77 agentes y 27
adaptadores de distribución**.

🔑 **Por qué esto es el titular y no una fila más: la tesis central de esta KB desde la pasada 1 es
«el agente planifica; el humano todavía paga», y la razón que se daba era que la capa de RESERVA Y
LIQUIDACIÓN no existe en abierto.** 📌 **Existe, es Apache-2.0 —con concesión de patente— y se
publica como paquetes (`@otaip/core`, `@otaip/agents-booking`, `@otaip/connect`).**

🔴 **Las reservas que hay que leerle al cliente en la misma frase, y son del propio repositorio:**
- **Todo el alcance es AUTODECLARADO en su README**: «77 agentes», «3643 tests passing», un
  `PRODUCTION_DOD.md` con criterios de *money-path readiness*. **Esta pasada verificó la EXISTENCIA
  y la CONCESIÓN leyendo el fichero; NO auditó los 77 agentes ni ejecutó un solo test.**
- **50 ★ y creado el 2026-03-30**: es joven. **Un camino de dinero con nueve meses de vida no es un
  camino de dinero probado**, y el propio repositorio lo admite al publicar criterios de aptitud en
  vez de declararse apto.
- 📌 **Cómo se dice en una propuesta:** *«el sustrato del camino de dinero existe y es Apache-2.0; lo
  que el estudio entrega es la auditoría de sus 27 adaptadores contra el GDS del cliente y la
  certificación BSP/ARC, que ningún repositorio puede entregar por ti.»*

### 2. 🥇🥇 **`117-P4` ACIERTO: el capítulo 4/5 de SSIM ya está implementado — y no por un parser de SSIM**

La 116 cerró con *«los capítulos 4 y 5 —`SSM` y `ASM`, los mensajes de CAMBIO— no están
implementados en NINGUNO de los cinco parsers»* (`Patrón 208`) y lo nominó como entregable.
**Aplicando `Patrón 203` —mínimo dos nombres, y el nombre del MENSAJE antes que el de la norma— la
aguja `IATA SSM message` devuelve dos repositorios del mismo autor:**

| Repo | Licencia (**LEÍDA**) | Ruta · bytes | ★ | Creado | Push | Lenguaje | Qué lee |
|---|---|---|---|---|---|---|---|
| [felixsastre/typeb-reader](https://github.com/felixsastre/typeb-reader) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-11-05 | 2026-11-11 | Go | Mensajes **Type B** de IATA: envelope, **`SSM`**, `MVT`, con ficheros de gramática HCL |
| [felixsastre/typeb-reader-ex](https://github.com/felixsastre/typeb-reader-ex) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-12-13 | 2026-12-13 | Elixir | El mismo alcance, reimplementado |

🔑 **Y el hallazgo que no estaba en la cota: el artefacto estaba mal nombrado, no sólo la consulta.**
`SSM` no vive en «un parser de SSIM»: vive en **un lector de mensajes Type B de teletipo**, que es
otra clase de artefacto. **Cinco pasadas buscaron en la clase equivocada.** ⇒ `Patrón 212`.

🔴 **Y la reserva, del propio README y en sus palabras:** *«es una prueba de concepto… no está
preparada para uso en producción, y no debería usarse con reservas, tarifas o tráfico reales»*,
**probada sólo con mensajes inventados**. 📌 **El hueco de la 116 pasa de «no existe» a «existe como
prueba de concepto de un individuo, 0 ★, con gramáticas en ficheros»: eso NO cierra el entregable,
lo ABARATA, porque la gramática ya está escrita y es MIT.**

### 3. 🔴 **`117-P1` REFUTADA, 8 de 65 = 12,3 % (cota `≥ 20 %`) — y el valor está en lo que refuta**

La nominación 1 de la 116 pedía re-clasificar el corpus con el lector corregido y **sellar la cota
por encima de los 17,6 puntos**. Se selló en **≥ 20 %** y **se midió 12,3 %**: el conjunto CERRADO de
los **65 slugs** que esta KB tiene escritos como ausencia, sondeados en **62 rutas cada uno (4030
rutas, 0 errores de transporte)**.

🔑 **La conclusión, que es la contraria de la que la 116 invitaba a esperar: `116-D2` y `116-D3` no
eran un sesgo del CORPUS, eran un sesgo de UNA MUESTRA.** Sobre los `NOASSERTION` el arreglo valía
17,6 puntos; sobre las ausencias declaradas vale **12,3 %**, y **56 de los 65 no tienen NINGÚN
fichero en 62 rutas**. 📌 **Las ausencias de esta KB son, en su gran mayoría, ausencias de verdad.**

🔴 **Y lo que la 116 hizo titular aquí no aparece: CERO ficheros de PARÁMETROS DE PLANTILLA en los
65.** El `canal 5` (`DESCRIPTION`) que la 116 estrenó **recuperó 0**, y `pom.xml` también **0**.
**Los dos canales que sí recuperan son `package.json` (3) y `pyproject.toml` (2).** ⇒ `Patrón 210`.

### 4. 🥇🥇 **La fila que la pasada 116 publicó como «NO USABLE» declara MIT en su `package.json`**

[`michaelpersonal/trip-optimizer`](https://github.com/michaelpersonal/trip-optimizer) está escrito en
**cuatro filas de esta KB** como *«sin licencia»*, *«🔴 SIN LICENCIA ⇒ NO IMPORTAR»*, *«sin concesión:
no incorporable»* y *«SIN CONCESIÓN (33×404 en 17 grafías × 2 ramas; repo VIVO)»* — **una de ellas
publicada por la 116 anteayer**. **Su `master/package.json` (1116 B) dice `"license": "MIT"`.**

🔑 **Es la respuesta operativa a la nominación 1: sí, esta KB ha estado descartando software usable —
pero el cardinal es 8 de 65, no la mitad del corpus.** 📌 **Y el que más duele es el que la propia
pasada anterior acababa de archivar.**

### 5. 🔴 **`117-P2` REFUTADA: 116 menciones de `PolyForm` son 10 repositorios, no 3 — hay un estrato no comercial que esta KB nombra sin haber contado**

Cota sellada **`≤ 3` slugs distintos**; medido: **10** (`11,6` menciones por slug), y la unión con
`Elastic License` sube a **12**. **CERO RED: la medida sale de los propios ficheros.**

✅ **Pero `117-P2a` sale limpio y en la dirección buena: de los 12, los 12 están escritos
CORRECTAMENTE como no comerciales. CERO escritos como permisivos. CERO escritos como ausencia.**
🔑 **La nominación 6 preguntaba «¿cuántos están hoy escritos como permisivos o desconocidos?» y la
respuesta medida es NINGUNO.** 📌 **El miedo de `116-D6` —«no comercial archivado como permisivo»—
era un defecto de MI LECTOR, no una deuda del corpus. Queda CERRADA.**

### 6. 🔧 **Seis defectos, los seis míos, y dos cambiaron un número que ya estaba escrito**

**`117-D1`** 🔴 **el peor, y va en dirección PERMISIVA:** mi `a_familia()` resolvía **`UNLICENSED`** a
**`Unlicense`** porque la regex casaba la subcadena. **En la convención de npm y Cargo `UNLICENSED`
significa NINGUNA CONCESIÓN; `Unlicense` es dedicación al dominio público: son respuestas
OPUESTAS.** Verificado leyendo `contextsprite/plugin-transitous` `main/Cargo.toml:5` ⇒
`license = "UNLICENSED"`. **Corregido: 9 → 8 recuperados, 13,8 % → 12,3 %. El veredicto NO cambia
(sigue REFUTADA) y se declara que no cambia.** ⇒ `Patrón 209`. · **`117-D2`** **el barrido de 2
ramas DUPLICA el 28,6 % de los hallazgos**: `main` y `master` existen las dos y apuntan al mismo
commit en 4 de los 8 recuperados, con **bytes idénticos** (`package.json` 888 B, `license.txt`
1114 B, `Cargo.toml` 668 B, `LICENSE` 1073 B). **Control corrido: una rama inexistente da `404`, así
que `raw` NO resuelve a la rama por defecto — las dos ramas existen de verdad.** Familia de
`115-D3`, un nivel más abajo. · **`117-D3`** mi detector de familia permisiva corría sobre la FILA
ENTERA y casó **prosa**: `MikkoParkkola/trvl` dice *«aparece junto a los MIT en toda búsqueda»* en su
celda de descripción. **Habría archivado como ESCRITO_COMO_PERMISIVO una fila que dice PolyForm
Noncommercial en la celda de licencia — una acusación FALSA contra la KB.** Sólo no ocurrió porque la
misma fila casaba también el patrón no comercial. **Familia exacta de `116-D9`.** · **`117-D4`** mi
lista de familias no comerciales **no conoce `Source-Available`**: `Jxck-S/plane-notify` publica una
**licencia A MEDIDA**, *«Plane Notify Source-Available License 1.0»* (12 453 B), **adaptada de
PolyForm Shield 1.0.0 y Elastic License 2.0**. 🔑 **Ninguna lista cerrada de familias puede nombrar
una licencia que su autor escribió.** · **`117-D5`** ver §7. · **`117-D6`** `wander-agent` declara
**66 herramientas** en su descripción de GitHub y **75** en su README: **el repositorio se contradice
a sí mismo, y los dos números son autodeclarados.**

### 7. 🔴 **`117-D5` — tres canales, tres respuestas a «¿existe este repositorio?»**

| Slug | `search/repositories` | `git ls-remote` | `raw.githubusercontent.com` | Veredicto |
|---|---|---|---|---|
| [`yealexchen/flyai`](https://github.com/yealexchen/flyai) | 🔴 **HTTP 422** *«the resources do not exist»* | ✅ **vivo** | ✅ **200** (`main` y `master`) | **EXISTE** |
| [`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite) | 🔴 **HTTP 422** *«do not exist»* | ✅ **vivo** | ✅ **200** (`main` y `master`) | **EXISTE** |
| `pydevcasts/travelai` | 🔴 **HTTP 422** | 🔴 **falla** | — | **NO existe** (y una búsqueda web lo devolvió como enlace) |

🔑 **El 422 dice literalmente «no existen» y en dos de los tres casos es FALSO.** 📌 **Un `422` de
`search/repositories` NO es evidencia de inexistencia: es la respuesta del ÍNDICE, y el índice no
sigue todos los repositorios.** **Control del operador corrido antes del juicio: un slug fabricado
falla en `ls-remote` y uno conocido pasa.** ⇒ `Patrón 211`, y es la familia del *rename signature*
que `retail` midió en su pasada 89. 🔴 **Los dos vivos NO conceden nada en 52 rutas, así que se
publican con su ausencia al lado y no se pueden usar.**

### 8. ⬜ **`117-P3` — el canal obligado, DECIMOSÉPTIMA pasada: las cuatro consultas regionales siguen dando 0**

**NO PUNTUABLE y así se selló** (tasa base 16 de 16 ⇒ margen cero). **Se midió igual, porque un hueco
declarado es información y el silencio se parece demasiado a la cobertura.**
✅ **`117-P3a`, la mitad puntuable: ACIERTO.** Las consultas **GLOBALES** devolvieron **cinco**
repositorios nuevos verificados del vertical con la concesión **leída del fichero**: `TelivityAI/otaip`
(Apache-2.0), [`VirajMishra1/wander-agent`](https://github.com/VirajMishra1/wander-agent) (MIT,
`main/LICENSE` · 1069 B, 11 ★),
[`carlyrichmond/context-engineering-ai-agent`](https://github.com/carlyrichmond/context-engineering-ai-agent)
(Apache-2.0, 11 357 B, 26 ★) y los dos `typeb-reader`. **Segunda pasada consecutiva en que la mitad
regional está agotada y la global NO.**

""",

"repos/trending.md": """## 2026-12-29 — pasada 117: 🥇🥇🥇 **el camino del dinero completo (reserva → emisión → liquidación BSP/ARC) tiene por primera vez un sustrato Apache-2.0, y el `SSM` que la 116 declaró no implementado está implementado en MIT — en otra clase de artefacto**

**Serie de ruido #57** (ver `agents/trending.md` para su derivación y el excedente declarado).

### 1. 🥇🥇🥇 `TelivityAI/otaip` — la capa de infraestructura que esta KB daba por inexistente

| Repo | Licencia (**LEÍDA del fichero**) | Ruta · bytes | ★ | Creado | Push | Lenguaje | Alcance AUTODECLARADO |
|---|---|---|---|---|---|---|---|
| [TelivityAI/otaip](https://github.com/TelivityAI/otaip) | ✅ **Apache-2.0** *(con concesión de patente)* | `main/LICENSE` · **11 357 B** | **50** | 2026-03-30 | **2026-12-29** | TypeScript | *«búsqueda, tarificación, reserva, emisión, cambio, reembolso y liquidación BSP/ARC»*, **77 agentes con contrato de pipeline, 27 adaptadores de distribución** |

🔴 **Lo verificado y lo NO verificado, separado:** verificado **existencia** (`ls-remote`),
**estrellas/push/lenguaje** (`search/repositories`) y **concesión leyendo `main/LICENSE`**;
**NO verificado** ninguno de los 77 agentes, ninguno de los 27 adaptadores y ninguno de los «3643
tests passing» — **son autodeclaración del README y se publican como tal**.
📌 **Para un encargo: el `pnpm add @otaip/core @otaip/agents-booking @otaip/connect` existe. Lo que
no existe es la certificación BSP/ARC, y ésa no la entrega un repositorio.**

### 2. 🥇🥇 El capítulo 4/5 de SSIM, cubierto por un lector de **Type B** y no por un parser de SSIM

| Repo | Licencia (**LEÍDA**) | Ruta · bytes | ★ | Push | Qué cubre | 🔴 Reserva del propio autor |
|---|---|---|---|---|---|---|
| [felixsastre/typeb-reader](https://github.com/felixsastre/typeb-reader) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-11-11 | Go. Envelope + **`SSM`** + `MVT`, gramáticas en ficheros HCL | *«prueba de concepto… no preparada para producción… no usar con reservas, tarifas o tráfico reales»*; **sólo datos sintéticos** |
| [felixsastre/typeb-reader-ex](https://github.com/felixsastre/typeb-reader-ex) | ✅ **MIT** | `main/LICENSE` · 1069 B | 0 | 2026-12-13 | Elixir. Mismo alcance | ídem |

🔑 **`Patrón 208` (la 116) decía «ningún parser de SSIM implementa el capítulo 4/5». Sigue siendo
cierto y es irrelevante: `SSM` se implementa en un LECTOR DE TELETIPO, que es otra clase de
artefacto.** ⇒ `Patrón 212`. 📌 **La gramática del mensaje de cambio ya está escrita y es MIT:
el entregable deja de ser «implementar SSM» y pasa a ser «endurecer y certificar una gramática que
ya existe».**

### 3. 🔴 Dos repositorios **VIVOS** que `search/repositories` declara inexistentes

[`yealexchen/flyai`](https://github.com/yealexchen/flyai) y
[`danatoku/travelcrm-suite`](https://github.com/danatoku/travelcrm-suite): **HTTP 422 «the resources
do not exist»** en el índice de búsqueda, **`git ls-remote` OK** y **`raw` 200 en las dos ramas**.
🔴 **Los dos SIN concesión en 52 rutas ⇒ no incorporables.** Se publican para que nadie los vuelva a
buscar, con el motivo al lado. ⇒ `Patrón 211`.
📌 **Y el contraste que lo convierte en regla:** `pydevcasts/travelai`, devuelto como enlace por una
búsqueda web, **falla también en `ls-remote`: ése sí no existe.** **El 422 no distingue los dos
casos; `ls-remote` sí.**

### 4. 🔧 El barrido de dos ramas duplica el 28,6 % de sus propios hallazgos (`117-D2`)

En **4 de los 8** slugs recuperados, el MISMO fichero aparece bajo `main` **y** bajo `master` con
**bytes idénticos**: `amith-vp/indian-railway-mcp` (`package.json`, 888 B),
`bgyuds72/haji-umroh` (`license.txt`, 1114 B), `contextsprite/plugin-transitous` (`Cargo.toml`,
668 B) e `iUltimateLP/ArduinoIBIS` (`LICENSE`, 1073 B).
**Control: una rama inexistente (`rama-que-no-existe-117`, `zzz`) devuelve `404`**, así que **`raw`
NO resuelve a la rama por defecto y las dos ramas existen de verdad.**
🔑 **No infla el recuento de SLUGS —que se deduplica por nombre (`115-D3`)— pero infla cualquier
recuento de FICHEROS HALLADOS, y esta KB publica recuentos de ficheros hallados.**

""",
}

res = {}
for ruta, bloque in BLOQUES.items():
    p = os.path.join(RAIZ, ruta)
    previo = open(p, encoding="utf-8").read()
    lineas = previo.splitlines(keepends=True)
    # localizar la PRIMERA cabecera fechada con regex anclada a linea (116-D9)
    idx = None
    for i, l in enumerate(lineas):
        if re.match(r'^## \d{4}-\d{2}-\d{2}', l):
            idx = i; break
    assert idx is not None, f"ABORTA: {ruta} no tiene cabecera fechada"
    cab_previa = lineas[idx].strip()[:60]
    assert bloque not in previo, f"ABORTA: el bloque de {ruta} ya está"
    lineas.insert(idx, bloque)
    nuevo = "".join(lineas)
    open(p, "w", encoding="utf-8").write(nuevo)

    rel = open(p, encoding="utf-8").read()
    cabs = [(i, l) for i, l in enumerate(rel.splitlines(), 1)
            if re.match(r'^## \d{4}-\d{2}-\d{2}', l)]
    assert rel.count(bloque) == 1, f"ABORTA: {ruta} duplicado"
    assert "pasada 117" in cabs[0][1], f"ABORTA: {ruta} no abre con la 117: {cabs[0][1][:60]}"
    assert cab_previa in cabs[1][1], f"ABORTA: {ruta} perdió la cabecera previa"
    assert len(rel.splitlines()) > len(previo.splitlines()), "ABORTA: no creció"
    res[ruta] = {"linea_de_insercion_MEDIDA": idx + 1,
                 "cabecera_previa_conservada": cab_previa,
                 "cabeceras_fechadas_antes": len([1 for l in previo.splitlines()
                                                  if re.match(r'^## \d{4}-\d{2}-\d{2}', l)]),
                 "cabeceras_fechadas_despues": len(cabs),
                 "primera_cabecera_ahora": cabs[0][1][:70],
                 "segunda_cabecera_ahora": cabs[1][1][:70],
                 "lineas_antes": len(previo.splitlines()),
                 "lineas_despues": len(rel.splitlines())}
    print(f"✅ {ruta}: insertado en línea {idx+1}, "
          f"{res[ruta]['lineas_antes']} → {res[ruta]['lineas_despues']} líneas, "
          f"cabeceras {res[ruta]['cabeceras_fechadas_antes']} → {res[ruta]['cabeceras_fechadas_despues']}")
json.dump(res, open(os.path.join(RAIZ,"compose/pasada117_insercion_trending.json"),"w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
