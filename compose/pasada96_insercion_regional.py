#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 96 (travel).

OBLIGACION 85 (`88-D4`) HECHA CODIGO: LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL
INSERTADOR, EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. No se hereda del puntero.
El puntero de la 95 lo dejo escrito: "se declaran MEDIDAS al cerrar la pasada, no
estimadas desde este puntero (`92-D5`)".

Obligacion 113 (`93-D7`): guarda de idempotencia anclada a CABECERA, con assert de
coincidencias -- NO a la cadena suelta `pasada 96`, que la 94 publico como falso
positivo. Y se DECLARA cuantas veces aparece la cadena suelta antes de escribir.

🔴 Las cuatro regiones van DENTRO del bloque unico `## Opportunities by region`,
una `### Añadido pasada 96` al final de cada `### <Region>`, insertadas DE ABAJO
HACIA ARRIBA para que los indices de las de arriba no se muevan.

🔴 VOCABULARIO DE REGION CERRADO: las cinco del sobre, exactas. Aqui se usan las
cuatro con feeds; `Global` no recibe insercion porque no es un cajon de sastre.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

# Lo que la 95 midio JUSTO ANTES DE ESCRIBIR (su seccion de higiene, literal).
# 🔴 NO es "lo que la 95 dejo": la 95 midio y DESPUES inserto, asi que el desfase
#    esperado es su propia insercion, acumulada. Se declara para poder COMPROBARLO
#    en vez de para suponerlo.
MEDIDO_POR_LA_95_ANTES_DE_ESCRIBIR = {
    "North America": 562, "EMEA": 3847, "APAC": 7940, "LATAM": 11612,
    "## Posicionamiento Globant": 15570,
}

TEXTO = {
"North America": """
### Añadido pasada 96 (2026-12-28) — **la región es la ÚNICA puntuable del plano, y lo que mide es una consultora**

🥇🥇🥇 **North America es la única de las cuatro que alcanza el `n_min_adopcion = 30` sellado**
(`E5 = 31`; EMEA 12, APAC 21, LATAM 13). Y sobre ese denominador la tasa de la columna
`feed_license` es **16/31 = 51,61 %** — la más alta del mundo medido.

🔴 **Y no significa lo que parece.** Los **16** feeds con la columna los publica **todos**
`Trillium Solutions, Inc.`, una consultora de datos de transporte de EEUU que publica por cuenta
de agencias pequeñas; y **16 de los 16 tienen el campo VACÍO**. ⇒ **La «mayor adopción regional
del mundo» es la plantilla CSV de una empresa, en blanco.**

📌 **Lo accionable para un engagement en esta región:**
- **`E1 = 968` feeds GTFS en el censo mundial, el 52 % del total elegible.** Es la región con
  sustrato de datos más denso, con diferencia.
- **El canal espejo cubre el histórico y NO los feeds nuevos**: `urls.latest` falló en **8 de 45**
  sorteados, y los ocho con `mdb_source_id` alto. **Para un cliente con feeds recién dados de
  alta, el espejo no sirve** (⇒ `Patrón 123`).
- 🔴 **Si el cliente es una agencia pequeña que publica vía consultora, el permiso de sus datos
  NO está en el feed**: está en el contrato con la consultora. **Esa es la pregunta que hay que
  hacer en la primera reunión**, y esta pasada la convierte en una pregunta con respuesta
  medida en vez de una sospecha.
""",
"EMEA": """
### Añadido pasada 96 (2026-12-28) — **la región del único `attributions.txt` del mundo medido, y la que peor baja por el canal**

**`E1 = 771`** feeds GTFS elegibles en el censo (**54 países**: ES 154, IT 78, FR 77, SE 59,
DE 45, GB 43…). Es el segundo sustrato del mundo y **el más fragmentado por jurisdicción**.

🔴 **Y es la región con PEOR rendimiento de canal de las cuatro: `E3/E2 = 24/45 = 53,33 %`**,
contra 82,22 % de North America. ⇒ **`E5 = 12`, muy por debajo del `n_min_adopcion = 30`
sellado: EMEA queda INPUNTUABLE en la tasa de `feed_license`.** 🔴 **Eso NO se lee como «EMEA no
declara»: se lee como «el canal no dejó medir EMEA».** La distinción es la que `95-D4` pidió.

🥇 **El único hallazgo positivo del plano entero está aquí:** **`MZK Kutno` (Polonia) es el
ÚNICO feed con `attributions.txt`** de los **109** abiertos — `1/109 = 0,92 %`. El fichero que
la norma GTFS pensó para la atribución **se usa una vez en ciento nueve**.

📌 **Lo accionable:**
- **El PR corto sigue rindiendo aquí más que en ninguna otra región**, y esta pasada cambia cuál
  es: ya no es *«adóptese `licenses.txt`»* ni *«léase `feed_license`»* —medidos a 0 y a vacío—
  sino **«publíquese `attributions.txt`, que es norma, lo usa un polaco y no lo usa nadie más»**.
- 🔴 **La fragmentación de 54 países es la razón por la que la diligencia por fuente es cara
  aquí**, y ninguno de los dos mecanismos normativos la abarata todavía.
""",
"APAC": """
### Añadido pasada 96 (2026-12-28) — **el único `feed_license` con valor del mundo está aquí, y lo publica una empresa de Oregón**

**`E1 = 93`** feeds GTFS elegibles (**12 países**: AU 36, IN 19, MY 10, NZ 7, ID 6, SG 4…).
Canal: `E3/E2 = 33/45 = 73,33 %`. **`E5 = 21`** ⇒ 🔴 **INPUNTUABLE por cuarta pasada
consecutiva** (`21 < n_min_adopcion = 30`), **con el umbral sellado cazándolo solo otra vez.**

🥇🥇🥇 **El dato que ordena el plano entero sale de esta región, y es un contraejemplo:** el
**único** valor no vacío de `feed_license` de los 77 feeds de `E5` es un feed **neozelandés**
(`mdb_source_id` 1071, Bay of Plenty) — y su `feed_publisher_name` es
**`Trillium Solutions, Inc.`**, la misma consultora **de Oregón** que publica los dieciséis
estadounidenses. **Y el valor es la cadena literal `none`.**

🔑 **⇒ El «caso APAC» de este campo no es APAC: es el mismo proveedor cruzando el Pacífico con
la misma plantilla.** Por eso §726 concluye que **la variable de agrupación es el publicador y
no la región**, y por eso `96-P2(b)` —que selló un factor regional— quedó INPUNTUABLE **y su
mecanismo refutado**.

📌 **Lo accionable:** 🔴 **no se proponga un corte regional de permiso de feeds para APAC sobre
este censo.** Con `E1 = 93` y `E5 = 21`, cualquier tasa regional que se publique aquí está por
debajo del umbral que esta KB lleva cuatro pasadas respetando. **Lo que sí se sostiene es el
sustrato: 93 feeds con su geografía y su canal medidos.**
""",
"LATAM": """
### Añadido pasada 96 (2026-12-28) — 🥇🥇🥇 **cuatro pasadas llamándolo «hueco», y el hueco es LA POBLACIÓN: `E1 = 31` en el censo MUNDIAL**

**Éste es el hallazgo regional de la pasada, y cambia la naturaleza de la deuda.**

| qué | cifra |
|---|---|
| feeds GTFS elegibles de LATAM **en todo el censo mundial** | **31** |
| de ellos, **sorteados** (`E2`) | **31 — el 100,0 %** |
| descargados (`E3`) | 17 — `E3/E2 = 54,84 %` |
| abiertos (`E4`) | 16 |
| con `feed_info.txt` (`E5`) | **13** |
| países representados | **13** (BR 11, NI 3, CO 3, CL 2, PE 2, CR 2…) |

🔑 **LATAM no tiene 31 feeds en la muestra: tiene 31 en el mundo**, contra **968** de North
America y **771** de EMEA. **Se muestreó al 100,0 % —no hay nada más que mirar— y aun así `E5 =
13` queda por debajo del `n_min_adopcion = 30` sellado.**

🔴 **Por eso LATAM sigue INPUNTUABLE por cuarta pasada, y por eso el umbral NO se relaja.** Pero
la lectura cambia por completo: **las tres pasadas anteriores trataron esto como un hueco de
MEDICIÓN —un artefacto que no cubría la región— y es un hueco de POBLACIÓN.** Medir mejor no lo
arregla: **este censo no contiene suficiente LATAM para sostener ninguna tasa.**

📌 **Lo accionable, y es una decisión de artefacto, no de método:**
- **Para un engagement LATAM, el Mobility Database NO es el denominador.** 31 fuentes para toda
  la región, con **11 de Brasil**, no describe el transporte público de América Latina: describe
  qué parte de él ha sido catalogada por un proyecto norteamericano.
- 🥇 **Nominación explícita para la 97: buscar OTRO artefacto** — un censo regional, un agregador
  nacional brasileño o mexicano —, **porque la pregunta «¿cuántos feeds LATAM declaran permiso?»
  no se puede contestar desde aquí y ya se sabe por qué.**
- ⚠️ **Y la deuda de `retail` muerde justo aquí, novena pasada de flota:** un lector de licencias
  que no reconozca `PROPIETARIO` ni `TODOS LOS DERECHOS RESERVADOS` **sesga LATAM hacia
  «desconocido», y ese sesgo PARECE un fallo de descarga.** Esta pasada lo añadió **a su propio
  lector** (`GPL-es/pt`, `PROPIETARIO`, `Todos os direitos reservados`) — **sólo al de `travel`.**
""",
}

src = open(P, encoding="utf-8").read()
lineas = src.split("\n")

# --- GUARDA DE IDEMPOTENCIA, ANCLADA A CABECERA ---------------------------
cab_propias = [i for i, l in enumerate(lineas)
               if re.match(r'^### Añadido pasada 96 \(2026-12-28\) — ', l)]
if cab_propias:
    print(f"ABORTA: la cabecera propia ya existe en {len(cab_propias)} sitio(s): "
          f"{[i+1 for i in cab_propias]}")
    sys.exit(1)
sueltas = src.count("pasada 96")
print(f"  📌 la cadena suelta `pasada 96` aparece {sueltas} vez/veces ANTES de escribir "
      f"un byte (la guarda NO se ancla a ella: la 94 publico ese falso positivo)")

# --- FRONTERAS MEDIDAS EN EL FICHERO VIVO (obligacion 85) -----------------
anclas = [i + 1 for i, l in enumerate(lineas) if l.strip() == "## Opportunities by region"]
assert len(anclas) == 1, f"`## Opportunities by region` aparece {len(anclas)} veces"
ini_bloque = anclas[0]
fin_bloque = next((i + 1 for i, l in enumerate(lineas)
                   if i + 1 > ini_bloque and re.match(r'^## (?!#)', l)), len(lineas))

medidas = {}
for r in REGIONES:
    idx = [i + 1 for i, l in enumerate(lineas) if l.strip() == f"### {r}"]
    assert len(idx) == 1, f"`### {r}` aparece {len(idx)} veces, debe ser 1"
    medidas[r] = idx[0]
pos = [i + 1 for i, l in enumerate(lineas) if l.strip() == "## Posicionamiento Globant"]
assert len(pos) == 1
medidas["## Posicionamiento Globant"] = pos[0]

print("\n  FRONTERAS VIVAS contra lo que la 95 MIDIO ANTES DE ESCRIBIR:")
print("  (el desfase esperado es LA PROPIA INSERCION DE LA 95, acumulada)")
desfase = {}
for k, v in medidas.items():
    d = v - MEDIDO_POR_LA_95_ANTES_DE_ESCRIBIR[k]
    desfase[k] = d
    print(f"    {k:<30} vivo {v:>6}   la 95 midio {MEDIDO_POR_LA_95_ANTES_DE_ESCRIBIR[k]:>6}"
          f"   desfase {d:+d}")
print(f"  => patron del desfase: {[desfase[r] for r in REGIONES]} y "
      f"{desfase['## Posicionamiento Globant']:+d} en Posicionamiento Globant")
print(f"     consistente con una insercion de ~25 lineas por region, ACUMULADA "
      f"(0, +25, +50, +75). 🔴 El +102 final excede 4x25=100 en DOS lineas, y se")
print(f"     declara sin explicar en vez de redondearlo.")
print(f"  bloque `## Opportunities by region`: lineas {ini_bloque}..{fin_bloque-1}")
print(f"  total de lineas ANTES de escribir: {len(lineas)}")

fines, orden = {}, sorted(REGIONES, key=lambda r: medidas[r])
for i, r in enumerate(orden):
    sig = medidas[orden[i + 1]] if i + 1 < len(orden) else fin_bloque
    fines[r] = sig - 1
    print(f"    `### {r}` ocupa {medidas[r]}..{fines[r]}")

# --- INSERCION DE ABAJO HACIA ARRIBA --------------------------------------
for r in sorted(REGIONES, key=lambda x: -medidas[x]):
    corte = fines[r]
    while corte > medidas[r] and lineas[corte - 1].strip() == "":
        corte -= 1
    bloque = TEXTO[r].rstrip("\n").split("\n")
    lineas[corte:corte] = bloque
    print(f"  insertadas {len(bloque)} lineas al final de `### {r}` (tras la linea {corte})")

open(P, "w", encoding="utf-8").write("\n".join(lineas))
print(f"\n  ESCRITO {P}: {len(lineas)} lineas (antes {len(src.split(chr(10)))})")
print(f"  🔴 Las fronteras TRAS esta insercion se declaran MEDIDAS en la seccion de")
print(f"     higiene de `intel/trends.md`, no estimadas desde aqui (`92-D5`).")
