#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 93 (travel).

Escribe UNA subseccion `### Anyadido pasada 93 (2026-12-28) -- <Region>:` AL FINAL
de cada uno de los CUATRO bloques `### <Region>` que viven DENTRO del bloque unico
`## Opportunities by region` de `intel/market.md`.

OBLIGACION 85 (`88-D4`) HECHA CODIGO: LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL
INSERTADOR, EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. El puntero de la pasada
anterior se usa SOLO para comparar y declarar el desfase. (Sexta pasada
consecutiva con desfase cero en las cuatro, segunda tambien en `## Posicionamiento
Globant`.)

Se inserta DE ABAJO HACIA ARRIBA para que una insercion no desplace las fronteras
de las que quedan por hacer.

Obligacion  59: vocabulario CERRADO, las cuatro regiones y ninguna mas.
Obligacion 104: toda proporcion de este texto lleva su denominador PEGADO.
Obligacion 106 (NUEVA, `92-D3`): un extremo de serie por debajo de `n_min = 100`
  se publica como INPUNTUABLE, no como porcentaje. APAC cae aqui: 3 fuentes.
Obligacion 105: la conclusion regional se confirma en un SEGUNDO ARTEFACTO de
  OTRO DUENYO -- el reparto de `Traewelling/transitous-licenses` frente al del
  catalogo mundial que midio la 92.
Las mecanicas (medida de fronteras, guarda de idempotencia e insercion) se
heredan AL BYTE de `compose/pasada92_insercion_regional.py`, spliceadas por
codigo y no reescritas a mano.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
DECLARADO_POR_LA_91 = {"North America": 562, "EMEA": 3787, "APAC": 7817,
                       "LATAM": 11436, "## Posicionamiento Globant": 15333}

TEXTO = {
"North America": """
### Añadido pasada 93 (2026-12-28) — North America:

🥇🥇🥇 **EL SUELO NO LO EXPLICA EL ESQUEMA: LO EXPLICA QUE LAS LICENCIAS NO SON ABIERTAS.** La 91 midió el
suelo (**10/1.381 = 0,72 %**), la 92 midió que es **una línea plana de cinco años** (**+0,15 pp en 58 meses**)
y esta pasada midió **por qué**, en un **segundo artefacto de otro dueño** (obligación 105):

| artefacto | fuentes norteamericanas | con identificador SPDX | con licencia PROPIETARIA nombrada |
|---|---:|---|---|
| `Traewelling/transitous-licenses` (CC0-1.0) | **78** | 🔴 **1/78 = 1,28 %** | 🔴🔴 **77/78 = 98,72 %** |

🔑 **NOVENTA Y OCHO DE CADA CIEN FEEDS NORTEAMERICANOS ESTÁN BAJO UN ACUERDO DE DESARROLLADOR CON NOMBRE
PROPIO, NO BAJO UNA LICENCIA ABIERTA.** *(«Developer licence agreement» de la CTA de Chicago, los términos de
Southwest Ohio RTA, y 75 más, todos resueltos a mano por un tercero.)*
📌 **⇒ CONSECUENCIA DIRECTA PARA EL PRESUPUESTO, Y CORRIGE LO QUE ESTA MISMA PASADA IBA A RECOMENDAR:** el PR
al esquema del catálogo mundial —el entregable barato del `Patrón 112`— **apenas movería North America.**
Aunque el campo admitiera SPDX mañana, **el 98,72 % de estas fuentes seguiría sin tener un identificador que
escribir.** ⇒ **Aquí la diligencia es POR PROVEEDOR y es una línea FIJA del presupuesto, no un proyecto con
final.**

🔴 **Y el campo que sí existe está relleno y no sirve:** de las fichas norteamericanas con `urls.license`, el
valor es la URL del portal del proveedor (`bctransit.com` ×165, `goswiftly.com` ×144, `soundtransit.org` ×21),
**es decir una DIRECCIÓN donde leer los términos, no los términos**. **Las 327 páginas de `G91-6`/`G92-2`
siguen sin leerse y ahora se sabe que es ahí donde vive el permiso de casi toda la región.**

**Contexto de mercado de esta pasada, de fuente secundaria y marcado como tal:** la Casa Blanca publicó en
**marzo de 2026** recomendaciones legislativas para un marco federal único de IA [sin verificar: prensa
sectorial]; el foco regulatorio declarado está en **no discriminar en precio, asignación de asiento y
prioridad de atención**, lo que obligaría a las empresas de viaje a **demostrar** que sus sistemas no
discriminan. **Google** pasó la reserva hotelera agéntica a **pruebas en vivo en EE. UU. en agosto de 2026**.
⚠️ **Y el dato que enfría el titular: las reservas referidas por IA siguen por debajo del 1–2 % del volumen
en los mayores operadores** (Skift) — **la adopción es de PLANIFICACIÓN, no de COMPRA**, que es exactamente lo
que esta KB mide desde su tendencia 1.
""",
"EMEA": """
### Añadido pasada 93 (2026-12-28) — EMEA:

🥇🥇 **ES LA ÚNICA REGIÓN DONDE EL PR AL ESQUEMA SE PAGA SOLO, Y AHORA HAY DOS MEDICIONES QUE LO DICEN.**
Confirmación en un **segundo artefacto de otro dueño** (obligación 105):

| artefacto | fuentes EMEA | con identificador SPDX | con licencia PROPIETARIA nombrada |
|---|---:|---|---|
| `Traewelling/transitous-licenses` (CC0-1.0) | **135** | **20/135 = 14,81 %** | **118/135 = 87,41 %** |
| `public-transport/transitous`, Francia (medido por la 92) | 1.080 | 🥇 **985/1.080 = 91,20 %** | — |

🔑 **EMEA concede once veces más que North America en el mismo artefacto y con el mismo método
(14,81 % frente a 1,28 %), y eso ya no depende de la interpretación de nadie: son dos dueños, dos métodos y
el mismo orden.**
🔴 **Pero el 87,41 % propietario dice lo que la proporción esconde: también aquí la mayoría son licencias
ADMINISTRATIVAS NACIONALES Y REGIONALES fuera de la lista SPDX** — `CRTM Madrid` (*«Powered by CRTM»*),
*Otvorena dozvola* de `data.gov.hr`, y 116 más. ⇒ **El `Patrón 113` se escribió midiendo esto: el campo de
escape (`custom_license`) importa más que el `enum` de SPDX, y en EMEA importa nueve de cada diez veces.**

🔴 **HUECO DECLARADO DE ESTA MEDICIÓN (`G93-3`): 16 de las 232 fuentes no tienen región atribuible por el
nombre de fichero** (`bus-dft`, `great-britain`, `northern-ireland`, `rejseplanen`, `ovapi`,
`opentransportdataswiss25`, `Linz-AG-2025`…). **Todas parecen europeas, así que EMEA está INFRACONTADA aquí
y su 14,81 % es un SUELO, no una medida.** **Se dice en vez de repartirlas a ojo.**

**Contexto de mercado de esta pasada, con su fuente:** las startups europeas de IA de viajes levantaron
**158 millones de dólares en los tres primeros trimestres de 2026, más del 20 % de la financiación de
riesgo europea revelada del año** [fuente secundaria: prensa sectorial]. Marriott Bonvoy, sobre **más de
22.000 adultos en 11 mercados**, reporta que **más de la mitad** de los viajeros EMEA ya ha usado IA para
planificar y que el tramo de **55–64 años pasa del 18 % en 2024 al 29 % en 2026** [patrocinado por el
anunciante: **[sin verificar]**]. Los frenos declarados por los hoteleros son **privacidad y seguridad del
dato (46 %), coste (42 %) e integración con sistemas heredados (40 %)**.
🔴 **El `EU AI Act` entra en aplicación plena y la pregunta que los propios ejecutivos del sector se hacen,
citada por Skift, es *«¿cuánto cuesta cambiar si construimos sobre un proveedor de modelo no europeo y la
regulación se endurece?»*** ⚠️ **Y la deuda de fuente primaria sigue: ninguno de los cinco dominios del
plano responde desde este entorno (vigésima pasada). Antes de comprometer una fecha del AI Act con un
cliente hay que confirmarla en la fuente oficial.**
""",
"APAC": """
### Añadido pasada 93 (2026-12-28) — APAC:

🔴 **LA MEDICIÓN DE ESTA PASADA EN APAC ES *INPUNTUABLE*, Y ESO ES UN RESULTADO, NO UNA OMISIÓN.**
En `Traewelling/transitous-licenses` sólo hay **3 fuentes** de la región. Por la **obligación 106 —sellada
en el sobre de esta pasada ANTES de ver un solo fichero, con `n_min = 100`—** el instrumento **no publica una
proporción**: devuelve **`INPUNTUABLE (2/3: denominador < n_min=100 sellado en el sobre)`**.
🔑 **Es exactamente la trampa que tumbó dos predicciones de la pasada 92 (`92-D3`: un primer punto de DOS
fichas donde `1/2 = 50,00 %`), y esta vez el instrumento la caza sola.** 📌 **`2/3 = 66,67 %` habría sido el
titular «APAC lidera el mundo en declaración de licencias», sobre TRES ficheros.**

**Lo que SÍ está medido de APAC y sigue vigente** (de la 92, no se reabre): **20/158 = 12,66 %** de fichas
resolubles en el catálogo mundial, **la única mejora real del planeta (+9,25 pp en 58 meses)** y **el menor
denominador de las cuatro regiones**. Y dentro de ella, **Australia `au-nsw` 131/131 = 100,00 % frente a
Japón `jp` 3/670 = 0,45 %**.
🔑 **LO NUEVO DE ESTA PASADA SOBRE `G92-1`: la forma de esa diferencia NO es un interruptor.** `93-P4` selló
que la cobertura por fichero sería todo-o-nada y salió **REFUTADA**: entre los 7 ficheros con ≥ 100 fuentes y
≥ 1 declaración, **sólo 2/7 = 28,57 % superan el 80 %**, y el resto forma **un gradiente continuo**
(Polonia 115/223 = 51,57 %, España 38/185 = 20,54 %, Italia 15/114 = 13,16 %, Hungría 18/298 = 6,04 %,
Japón 3/670 = 0,45 %). ⇒ **Australia no es «el país que lo hizo bien» frente a un bloque que no lo hizo:
es el extremo de una rampa.** 📌 **Y eso cambia el encargo: no hay UN proceso que copiar, hay un trabajo
gradual de curación país por país — y por eso `G92-1` sigue ABIERTO en su causa.**

**Contexto de mercado de esta pasada, con sus fuentes y sus sesgos:** Expedia Group reporta **79 % de
empresas de viaje de APAC usando IA hoy y 97 % con intención de usarla** [patrocinado por el anunciante:
**[sin verificar]**]; Booking.com, **64 % de viajeros** usando IA al planificar o durante el viaje
[patrocinado: **[sin verificar]**]; Agoda, **cerca del 63 %** con intención de usarla en el próximo viaje
[patrocinado: **[sin verificar]**]. 🔑 **Las tres cifras vienen de empresas que venden el canal que miden, y
las tres apuntan arriba: se citan por eso, con la marca puesta.**
🔴 **El único dato REGULATORIO duro que devolvió la consulta de la región es sancionador:** el regulador
chino habría multado a **Trip.com Group con 763 millones de dólares por infracción de la ley antimonopolio
(julio de 2026)** [fuente secundaria]. **Cero normas APAC que obliguen a CONCEDER datos: `G91-3` sigue
abierto y se re-buscó esta pasada sin resultado.**
""",
"LATAM": """
### Añadido pasada 93 (2026-12-28) — LATAM:

🔴🔴 **LATAM ES UN *HUECO* EN EL ARTEFACTO QUE RESUELVE EL 100 % DEL MUNDO, Y EL HUECO ES LITERAL: CERO
FUENTES.** `Traewelling/transitous-licenses` mapea **232 fuentes** a su concesión y resuelve
**232/232 = 100,00 %**. De esas 232, las de LATAM son **0**.
⇒ Por `proporcion()` (obligación 104, rama de denominador cero) el instrumento devuelve
**`HUECO (0 fuentes: sin denominador no hay proporcion)`** — **y HUECO no es 0 %: es la ausencia del
denominador.** 🔑 **La región no «declara mal»: no está en la mesa donde se declara.**

📌 **Y eso CONFIRMA EN EL TIEMPO Y EN UN SEGUNDO ARTEFACTO lo que la 91 llamó `G91-4` y la 92 confirmó: el
problema de LATAM no es el PERMISO, es la COBERTURA.** La 92 midió **2/70 = 2,86 %** de fichas resolubles —
por encima de North America **por tener un denominador veinte veces menor, no por conceder más**. Esta pasada
añade que **en la capa de terceros que soluciona el problema aguas abajo, LATAM no aparece en absoluto.**

🥇 **LA OPORTUNIDAD, Y ES LA MÁS CONCRETA QUE ESTA KB HA PODIDO ESCRIBIR PARA LA REGIÓN EN 93 PASADAS:**
`Traewelling/transitous-licenses` es **CC0-1.0** (7.048 B leídos al cuerpo), **acepta aportaciones por una
plantilla de PR dedicada a licencias**, **valida en CI** y **admite licencias propietarias nombradas** —que
es la forma en que está el 90,95 % del dato del mundo y, con casi total seguridad, el de la región.
⇒ **Aportar las fuentes de LATAM a esa capa es un entregable de días, sin negociar con nadie, y el resultado
queda bajo dominio público y reutilizable por cualquier cliente posterior.** 🔴 **Es, además, el único punto
de todo el plano donde LATAM puede pasar de ausente a presente sin depender de un regulador.**

**Contexto de mercado de esta pasada, con sus fuentes y sus sesgos:** un informe de mercado proyecta la IA
en turismo de Latinoamérica de **unos 93,7 millones de dólares en 2024 a unos 372,6 millones en 2029
(CAGR 25,9 %)** [estimación de proveedor: **[sin verificar]**]. Casos públicos reales y nombrados: **Perú**
—MINCETUR y PROMPERÚ integraron un asistente de viaje con IA en la plataforma oficial `Peru.travel`— y
**Chile**, con una app de viaje con asistente. **Rappi** construye oferta de viaje sobre su superapp. Un
estudio patrocinado por Booking.com sitúa a la región **primera del mundo en familiaridad con IA (89 %)**
[patrocinado: **[sin verificar]**]. **Phocuswright** advierte que el récord de reservas de 2025 vino
**aproximadamente la mitad del tipo de cambio y no de más viajeros**.
🔴 **HUECO REGULATORIO DECLARADO, NO SILENCIO (`G93-6`): la consulta regional NO devolvió NI UNA norma
latinoamericana específica sobre IA en viajes.** La única referencia regulatoria que aparece en los
resultados de la región es **el `EU AI Act`, que no aplica aquí**. **`G91-5` sigue abierto por quinta pasada
y esta vez se midió y se escribió el cero, que es lo que lo distingue de no haber mirado.**
""",
}

txt = open(P, encoding="utf-8").read()
lines = txt.split("\n")

# --- obligacion 85: medir las fronteras EN EL FICHERO VIVO -------------------
ini = {}
for i, l in enumerate(lines):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
    if m and m.group(1) not in ini:
        ini[m.group(1)] = i
glob = next((i for i, l in enumerate(lines)
             if l.startswith("## Posicionamiento Globant")), None)

print("=" * 92)
print("OBLIGACION 85 -- FRONTERAS MEDIDAS EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR")
print("=" * 92)
print(f"  {'frontera':<34}{'declarado por la 92':>21}{'medido ahora':>15}{'desfase':>10}")
desf = 0
for r in REGIONES:
    d = DECLARADO_POR_LA_91[r]; v = ini[r] + 1
    desf += abs(v - d)
    print(f"  ### {r:<30}{d:>21}{v:>15}{v-d:>+10}")
d = DECLARADO_POR_LA_91["## Posicionamiento Globant"]; v = glob + 1
desf += abs(v - d)
print(f"  {'## Posicionamiento Globant':<34}{d:>21}{v:>15}{v-d:>+10}")
print(f"  TOTAL de lineas del fichero vivo: {len(lines):,}")
if desf == 0:
    print("  ✅ DESFASE CERO EN LAS CINCO. Las fronteras se heredan; el TOTAL no se hereda (§694).")
else:
    print(f"  🔴 DESFASE ACUMULADO: {desf} lineas. Se usa LO MEDIDO, nunca lo declarado.")

# fin de cada bloque = inicio del siguiente, o la siguiente cabecera de nivel 2
orden = sorted(ini.items(), key=lambda kv: kv[1])
fin = {}
for k, (reg, st) in enumerate(orden):
    if k + 1 < len(orden):
        fin[reg] = orden[k + 1][1]
    else:
        e = len(lines)
        for j in range(st + 1, len(lines)):
            if re.match(r'^## ', lines[j]):
                e = j; break
        fin[reg] = e

# --- guarda de idempotencia (obligacion 12): la cabecera QUE SE ESCRIBE ------
for reg in REGIONES:
    cab = f"### Añadido pasada 93 (2026-12-28) — {reg}:"
    n = sum(1 for l in lines if cab in l)
    if n:
        print(f"  🔴 YA EXISTE la cabecera de la 93 para {reg} ({n} vez/veces). NO se escribe nada.")
        sys.exit(1)

# --- insercion DE ABAJO HACIA ARRIBA ----------------------------------------
print()
print("=" * 92)
print("INSERCION DE ABAJO HACIA ARRIBA (para no desplazar las fronteras pendientes)")
print("=" * 92)
for reg, st in sorted(orden, key=lambda kv: -kv[1]):
    e = fin[reg]
    bloque = TEXTO[reg].rstrip("\n").split("\n")
    lines[e:e] = bloque + [""]
    print(f"  {reg:<16} bloque {st+1:>6}..{e:>6}  insertadas {len(bloque)+1:>3} lineas en la {e+1}")

open(P, "w", encoding="utf-8").write("\n".join(lines))
print(f"\n  {P} escrito. Lineas ahora: {len(lines):,}")
