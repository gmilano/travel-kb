#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 92 (travel).

Escribe UNA subseccion `### Anyadido pasada 92 (2026-12-28) -- <Region>:` AL FINAL
de cada uno de los CUATRO bloques `### <Region>` que viven DENTRO del bloque unico
`## Opportunities by region` de `intel/market.md`.

OBLIGACION 85 (`88-D4`) HECHA CODIGO: LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL
INSERTADOR, EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. No se hereda del puntero
de la pasada anterior -- el puntero se usa SOLO para comparar y declarar el
desfase. (Cuarta pasada consecutiva con desfase cero en las cuatro fronteras, y
la primera que acierta tambien `## Posicionamiento Globant`.)

Se inserta DE ABAJO HACIA ARRIBA para que una insercion no desplace las fronteras
de las que quedan por hacer.

Obligacion 59 : vocabulario CERRADO, las cuatro regiones y ninguna mas.
Obligacion 104: toda proporcion de este texto lleva su denominador PEGADO.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
DECLARADO_POR_LA_91 = {"North America": 562, "EMEA": 3754, "APAC": 7747,
                       "LATAM": 11336, "## Posicionamiento Globant": 15195}

TEXTO = {
"North America": """
### Añadido pasada 92 (2026-12-28) — North America:

🥇🥇🥇 **EL SUELO MUNDIAL DE CONCESIÓN DE DATOS NO ES UNA FOTOGRAFÍA: ES UNA LÍNEA PLANA DE CINCO AÑOS.**
La pasada 91 midió **10 de 1.381 fichas (0,72 %)** y lo llamó el suelo del planeta. Esta pasada le pone el eje
del tiempo, con **57 puntos mensuales** del repositorio git del catálogo mundial:

| punto | fichas norteamericanas | con licencia RESOLUBLE | proporción |
|---|---:|---:|---|
| 2022-03 | 865 | 5 | **5/865 = 0,58 %** |
| 2024-08 | 964 | 6 | 6/964 = 0,62 % |
| 2026-12 | **1.381** | **10** | **10/1.381 = 0,72 %** |

🔴 **CINCO permisos legibles nuevos en CINCO AÑOS, mientras se añadían 516 fichas.** **+0,15 puntos
porcentuales en 58 meses.** ⇒ **No es desidia coyuntural ni un retraso que se vaya a corregir: es el estado
estacionario del plano.** 📌 **`G91-1` ya nombró la causa estructural y la serie la confirma: ninguna norma
de EE. UU. obliga a CONCEDER datos de transporte, sólo a reportarlos. Sin obligación de conceder, cinco años
no mueven la aguja.**

**CONSECUENCIA DIRECTA PARA UNA PROPUESTA NORTEAMERICANA, y es la más accionable de la región:** la
diligencia de permisos **es una línea FIJA del presupuesto, no un riesgo que se gestione**. **No se amortiza
esperando**, porque la serie dice que el campo no se va a llenar. 🔑 **Y eso, dicho con cinco años de datos
delante, es un argumento de venta: el cliente que lo presupuesta una vez deja de pagarlo cada trimestre.**

**Mercado y adopción de la región, con su salvedad:** Deloitte sitúa el uso de IA generativa en planificación
**triplicado 2023→2025**; Skift mantiene las reservas referidas por IA **por debajo del 1–2 %** del volumen en
los mayores actores; de The Phocuswright Conference 2026 sale la previsión de **15–50 % de billetes aéreos en
dos años** (**previsión, no medición**), y **Google pasó la reserva agéntica de hotel a pruebas en vivo en
EE. UU. en agosto de 2026**. **La Casa Blanca publicó recomendaciones legislativas para un marco federal de
IA en marzo de 2026**, que empujan hacia un estándar único. ⚠️ **No se encontró ninguna norma estadounidense
que obligue a conceder datos de transporte — `G91-1` sigue abierto y la serie de esta pasada es su mejor
evidencia.**
""",
"EMEA": """
### Añadido pasada 92 (2026-12-28) — EMEA:

🥇🥇 **LA REGIÓN QUE CONCEDE ESTÁ AÑADIENDO FICHAS MÁS DEPRISA QUE PERMISOS, Y EN PROPORCIÓN VA PEOR QUE HACE
DOS AÑOS.** Es el hallazgo que sólo aparece con el eje del tiempo **y con el denominador pegado**:

| punto | fichas EMEA | con licencia RESOLUBLE | proporción |
|---|---:|---:|---|
| 2022-03 | 329 | 26 | 26/329 = 7,90 % |
| **2024-08** | 503 | 70 | **70/503 = 13,92 % ← MÁXIMO de la serie** |
| 2026-12 | **1.041** | **115** | **115/1.041 = 11,05 %** |

🔴 **En veintiocho meses: +45 permisos legibles (+64 %) y +538 fichas (+107 %).** ⇒ **El recuento SUBE y la
proporción CAE.** 📌 **«EMEA concede más que nadie» es verdad —115 de las 147 concesiones legibles del
mundo— y OCULTA esto. La frase que un contrato necesita es la proporción, porque lo que se integra es el
catálogo entero, no los permisos sueltos.**

🥇 **Y EL MOTOR DE LA REGIÓN TIENE NOMBRE, COMMIT Y FECHA.** En el agregador `public-transport/transitous`
(794★, otro dueño y otro método — obligación 105), el commit ***«Add licenses + regenerate FR (#1064)»*** del
**2025-04-14** aportó **+591 fuentes con `spdx-identifier` de una sola vez**, el **39,0 %** de las **1.514**
que existen hoy. **Y `feeds/fr.json` trae hoy 985 de 1.080 fuentes declaradas (91,2 %)** ⇒ **985 de 1.514, el
65,1 % de todas las declaraciones legibles del agregador, son de UN SOLO PAÍS.**
🔑 **Esto cierra el círculo con §696: `etalab-2.0` es la familia más declarada del planeta (695 fuentes)
porque UN Estado rellenó SU fichero, y ahora se puede fechar el día en que lo hizo.**

**Corrección de registro de la región:** la adopción de REUSE del agregador es del **2024-02-10**
(`.reuse/dep5`), **no del 2025-02-07** (`REUSE.toml`, cuyo commit dice *«Fix reuse compliance»* y es una
MIGRACIÓN). **Fue conforme seis días después de su commit inicial.**

**Mercado y regulación, con su salvedad:** Marriott Bonvoy (**>22.000 adultos, 11 mercados**) da **más del
50 %** de viajeros EMEA que ya han usado IA para planificar y **>70 %** entre 18–24, con **29 % en 55–64
frente al 18 % de 2024**; las startups europeas del vertical levantaron **158 M$ en 9M-2026**; barreras
declaradas por hoteleros: **privacidad 46 %, coste 42 %, integración con sistemas heredados 40 %**. El
**Reglamento de IA europeo** sigue siendo el marco, con la aplicación plena citada como inminente. ⚠️
**`G91-2` SIGUE ABIERTO: no se encontró fuente primaria sobre cómo aplica ese Reglamento a la reserva de
viaje, y una obligación de cumplimiento no se compromete desde prensa sectorial.**
""",
"APAC": """
### Añadido pasada 92 (2026-12-28) — APAC:

✅ **LA ÚNICA REGIÓN DEL MUNDO QUE MEJORA DE VERDAD, Y SE PUEDE FECHAR — CON SU DENOMINADOR PEGADO.**

| punto | fichas APAC | con licencia RESOLUBLE | proporción |
|---|---:|---:|---|
| 2022-03 | 88 | 3 | 3/88 = 3,41 % |
| 2025-06 | 107 | 13 | 13/107 = 12,15 % |
| 2026-12 | **158** | **20** | **20/158 = 12,66 %** |

**+9,25 puntos porcentuales en 58 meses: el único movimiento real de las cuatro regiones**, contra +3,14 de
EMEA, +2,86 de LATAM y **+0,15 de North America**. ⚠️ **Y sobre el MENOR denominador de las cuatro: 158
fichas frente a 1.381 de North America. Un liderazgo sobre 158 no es un liderazgo sobre 1.381, y se dice en
vez de titularlo** (obligación 104).
🔑 **El motor sigue siendo el que localizó la 91 — Australia, `au-nsw` 131/131 = 100 % — y el contrapeso
también: Japón está a 3 de 670 en el agregador**, el mayor denominador regional con la menor declaración.
📌 **La lectura para un encargo APAC: la región no es homogénea NI DE LEJOS. Un alcance australiano hereda el
permiso hecho; un alcance japonés lo tiene todo por escribir, sobre 670 fuentes.**

**Mercado y adopción:** Booking.com sitúa en **64 %** los viajeros APAC que usan IA al planificar o durante el
viaje; Agoda (vía Web in Travel) en **casi 63 %** los que la usarían en su próximo viaje; **Expedia: 79 % de
empresas APAC ya la usan y 97 % planean hacerlo**. Phocuswright describe las OTA chinas exportando su modelo
—contenido, pagos, alianzas y reserva con IA— **a APAC primero**, y **Fliggy lanzó una skill `flyai`** para
que los desarrolladores empotren reserva en agentes: **esta pasada la encontró, la verificó MIT al cuerpo
(1.070 B, `f455e1c24f7d`) y la publicó con 1.320★**.
⚠️ **El único elemento regulatorio localizable es que el regulador chino halló a Trip.com Group en
infracción antimonopolio. `G91-3` SIGUE ABIERTO: cero normas APAC de IA aplicadas específicamente al viaje —
se buscó en las cuatro consultas y no apareció.**
""",
"LATAM": """
### Añadido pasada 92 (2026-12-28) — LATAM:

**TERCERA DE CUATRO, NO ÚLTIMA — Y LA SERIE CONFIRMA QUE EL PROBLEMA ES LA COBERTURA, NO EL PERMISO.**

| punto | fichas LATAM | con licencia RESOLUBLE | proporción |
|---|---:|---:|---|
| 2022-03 | 15 | **0** | **0/15 = 0,00 %** |
| 2024-11 | 36 | 1 | 1/36 = 2,78 % |
| 2026-12 | **70** | **2** | **2/70 = 2,86 %** |

🔑 **La región pasó de CERO a DOS permisos legibles en cinco años, y de 15 a 70 fichas.** ⇒ **`G91-4` queda
confirmado en el tiempo y no sólo en la fotografía: con 70 fichas de 3.795 (1,8 % del catálogo mundial), el
cuello de botella de LATAM es que SUS FEEDS NO ESTÁN EN EL PADRÓN, no que estén sin conceder.**
📌 **Y por eso LATAM (2,86 %) está POR ENCIMA de North America (0,72 %): no porque conceda más, sino porque
su denominador es veinte veces menor.** ⚠️ **Dos proporciones no se comparan sin sus denominadores, y ésta es
la fila donde más se nota: 2 de 70 contra 10 de 1.381.**

🔴 **Y una advertencia de método que esta KB se debe a sí misma desde hace diez pasadas: con denominadores de
15, 36 y 70, NINGUNA conclusión fina sobre LATAM se sostiene.** El primer punto de la serie regional LATAM
—como el de EMEA y el de APAC— **es un HUECO, no un cero**: el commit semilla del catálogo tiene **dos
fichas en total**. **Esto rompió dos predicciones selladas de esta pasada y se declara aquí porque es la
región donde más daño haría repetirlo.**

**Oportunidad, y es la misma de siempre con una cifra nueva encima:** **aportar fichas al padrón es un PR, no
una negociación.** El subcatálogo de tiempo real **no ha llevado nunca el campo `location`** (54 de 54 puntos),
así que **tampoco hay una deuda regional que saldar ahí: hay un campo que aportar**.

**Mercado, con su salvedad declarada:** **~93,7 M$ → ~372,6 M$ (2024→2029)** para IA en turismo LATAM
(MarketsandMarkets, **un solo proveedor, [sin verificar]**); **89 % de familiaridad con IA**, la mayor del
mundo (**estudio patrocinado por Booking.com, el patrocinio se declara**); Skift describe la fuerte
dependencia de la búsqueda como el terreno para una adopción rápida del descubrimiento con IA. **Actores
públicos:** el ministerio de turismo de **Perú** integró un asistente de viaje con IA en `peru.travel`, y se
cita una app estatal de **Chile** con asistente (**fecha de lanzamiento inconsistente entre fuentes, se
declara**). **Rappi** empuja viaje con fidelización y personalización. ⚠️ **`G91-5` SIGUE ABIERTO: cero
normas LATAM de IA aplicadas al viaje; la única referencia regulatoria que devuelven las consultas es el
Reglamento europeo.**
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
print(f"  {'frontera':<34}{'declarado por la 91':>21}{'medido ahora':>15}{'desfase':>10}")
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
    cab = f"### Añadido pasada 92 (2026-12-28) — {reg}:"
    n = sum(1 for l in lines if cab in l)
    if n:
        print(f"  🔴 YA EXISTE la cabecera de la 92 para {reg} ({n} vez/veces). NO se escribe nada.")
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
