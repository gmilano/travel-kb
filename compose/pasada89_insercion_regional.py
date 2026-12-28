#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 89 (travel).

OBLIGACION 85 (nueva de la 88, `88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO
DEL INSERTADOR, EN EL FICHERO VIVO, Y JUSTO ANTES DE ESCRIBIR. No se hereda de un
puntero, ni siquiera del que una misma escribio: la 88 declaro fronteras "al
cerrar" y luego siguio escribiendo ~20 lineas dentro de EMEA, dejando APAC y
LATAM desfasadas +20.

CONTROL DEL PUNTERO HEREDADO (se imprime, no se supone): la 88 declaro
562 / 3645 / 7490 / 10985. Esta pasada mide y COMPARA antes de tocar nada.

OBLIGACION 59: no se sella un orden regional sobre un plano sin atribucion
regional. Las cuatro regiones llevan su propia celda y los huecos se DECLARAN.

OBLIGACION 12: la guarda de idempotencia busca LA CABECERA QUE SE ESCRIBE, nunca
el nombre de la pasada -- medido en el sello: `pasada 89` aparecia YA 7 veces
antes de insertar un byte, y CUATRO eran de la pasada 89 de `retail`.

Insercion de ABAJO ARRIBA para que los numeros de linea de las regiones de
arriba sigan siendo validos mientras se escribe.
"""
import re, sys

RUTA = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
DECLARADO_88 = {"North America": 562, "EMEA": 3645, "APAC": 7490, "LATAM": 10985}

BLOQUES = {
"North America": """
### Añadido pasada 89 (2026-12-28) — North America: 🥇 **la región sin emisor nacional es la que PARIÓ la especificación de viaje más adoptada del mundo**, y no la parió un emisor

**`89-P4` acierta aquí, y es el acierto más barato de comprobar de la pasada.** La región lleva **CINCO
pasadas sin cifra nacional de obligados** (`G89-1`, de `G88-1`/`G87-1`) **porque no hay emisor nacional que
la emita** — y resulta ser **la región donde nació GTFS**: una colaboración de **2005 entre TriMet, la
agencia de tránsito de Portland, y un buscador**, adoptada después **porque Google ofrecía su planificador
gratis a cualquier agencia que publicara el formato.**

🔑 **La ausencia de emisor nacional no impidió la interfaz: impidió el MANDATO, y la interfaz salió
igual.** ⇒ **El contrafáctico europeo de la 88 —una interfaz publicada una vez y reutilizada— aquí se
consiguió SIN regulador, por la vía del incentivo.** 📌 **Es la refutación más limpia de la idea de que hace
falta una obligación, y lleva veinte años a la vista.**

**Dónde está la oportunidad, por tamaño medido:** el ecosistema `gtfs` da **421 repositorios con ≥10★ y 61
con ≥100★**, y **cero agentes AI en los 20 primeros.** ⇒ **No se vende cimiento aquí: se vende la capa
agentic sobre `motis` (MIT, 666★) y la integración de un ecosistema que el cliente ya tiene y no explota.**

**Adopción, con el programa que emite cada cifra:** el uso de IA generativa para planificar viaje **se
triplicó entre 2023 y 2025** (*Deloitte, Travel Outlook*); **Google pasó la reserva hotelera agentic a
pruebas en vivo en EE. UU. en agosto de 2026**; y **las reservas referidas por IA siguen por debajo del
1–2 % del volumen en los mayores actores** (*Skift, que además advierte de que no hay porcentaje fiable de
industria y quien cite uno está adivinando*). ⚠️ **Esa última es la cifra que importa para una propuesta:
la adopción del VIAJERO es alta y la CONVERSIÓN es marginal.**

**Regulación:** la Casa Blanca publicó **recomendaciones legislativas para un marco federal de IA en marzo
de 2026** (*fuente única*), que de cuajar **simplificaría el cumplimiento al unificar el estándar**; el foco
declarado de las autoridades es **la discriminación en precio, asignación de asiento y prioridad de
atención**. 🔴 **No hay norma de IA específica de viaje** (`G89-5`).
""",
"EMEA": """
### Añadido pasada 89 (2026-12-28) — EMEA: 🥇🥇🥇 **el experimento natural, y lo OBLIGATORIO pierde EN SU PROPIO TERRENO**

**Esta región es la única donde la comparación de la pasada se puede hacer limpia**, porque tiene **las dos
cosas en el MISMO dominio**: `NeTEx`/`SIRI`/`Transmodel`, **armonizadas Y EXIGIDAS** por el **Reglamento
Delegado (UE) 2017/1926** a través de los **Puntos de Acceso Nacionales** —con la obligación **extendida al
dato dinámico por su modificación de 2024**—, conviviendo con **GTFS, voluntario y americano**.
📌 **Misma región, mismo dominio, misma década: sólo cambia la obligatoriedad.**

| | norma OBLIGATORIA europea | norma VOLUNTARIA americana |
|---|---|---|
| tokens | `netex` · `transmodel` | `gtfs` |
| bruto | 881 · 39 | **7.836** |
| ≥100★ | 7 · **0** | **61** |
| **≥100★ del plano, leídas las filas** | 🔴 **UNO** (`TransmodelEcosystem/NeTEx`, **GPL-3.0**, 146★) | **~40** |

🔑 **`89-P4` acierta: el par europeo obligatorio tiene UN repositorio propio de ≥100★ frente a los ~40 del
voluntario DENTRO DE LA PROPIA EUROPA.** Y el detalle que lo agrava: **de los 7 repos de `netex` con ≥100★,
cinco son de `Pennyw0rth/NetExec`, una herramienta de pentest de 6.173★** — **el token de la norma europea
está colonizado por un homógrafo de seguridad informática** (`89-D2`).

🥇 **Y aquí está la refutación de `89-P6`, que es el hallazgo regional de la pasada:**
[`dbinfrago/openstation-docs`](https://github.com/dbinfrago/openstation-docs) — **Apache-2.0 leída al
cuerpo (11.041 B, huella `6fd8d5f09ee1`), 39★** — **la publica DB InfraGO, el gestor de infraestructura
ferroviaria del Estado alemán, y documenta su PROPIA API de estaciones.** A su lado,
[`napcore-tools/web-awesome_napcore_tools`](https://github.com/napcore-tools/web-awesome_napcore_tools)
(**MIT**, 8★), catálogo de herramientas de los PAN. ⇒ 🔑 **El Estado europeo SÍ publica artefacto permisivo
— cuando la interfaz mira hacia afuera.** **Ocho pasadas de «el emisor no publica» se acaban aquí.**

⚠️ **Lo que esto cuesta en una propuesta europea:** el estándar **obligatorio** se concede en **GPL-3.0**
(`NeTEx`) y **EUPL-1.2** (`Spillgebees/Transmodel`) — **las dos copyleft** — mientras el **voluntario** se
concede en **Apache-2.0** y **MIT**. 🔴 **La norma que la ley obliga a implementar es la que peor se deja
integrar en un entregable propietario.** **Se dice antes de firmar.**

**Adopción, con el programa que emite cada cifra:** **más de la mitad de los viajeros de EMEA ya ha usado IA
para planificar** y **más del 70 % de los de 18–24 la usa «todo el tiempo»** (*Marriott Bonvoy, 22.000
adultos en 11 mercados*); las barreras que declaran los hoteleros son **privacidad y seguridad del dato
46 %, coste 42 % e integración con sistemas heredados 40 %** (*ATM Yearbook 2026*); y **las startups
europeas de IA de viaje levantaron 158 M USD en los tres primeros trimestres de 2026** (*Skift*).

**Regulación:** el **Reglamento de IA** entra en plena aplicación, con **guidelines de transparencia de la
Comisión de julio de 2026**, y Skift señala el riesgo estructural de que **los hoteles independientes
europeos queden invisibles en las respuestas de IA antes de poder competir por una reserva.**
🔴 **No hay norma de IA específica de viaje** (`G89-5`).
""",
"APAC": """
### Añadido pasada 89 (2026-12-28) — APAC: **la región que más adopta y menos publica, y por QUINTA pasada sin cifra del emisor**

🔴 **`G89-4` — APAC SIGUE SIN CIFRA DEL EMISOR** *(quinta pasada; `G85-3`, `G86-3`, `G87-4`, `G88-4`)*. **La
región no entra en la serie de población obligada y se declara el hueco antes que inventar la celda.**

**Lo que sí se midió de este plano:** **ninguna de las consultas regionales del arnés devolvió repositorio
nuevo verificable** (`89-P9(a)`, **undécima saturación consecutiva**), y el artefacto más estrellado del
censo APAC sigue siendo **`alibaba-flyai/flyai-skill` (MIT, 1.320★)**. 🔴 **Y esta pasada añade un aviso
sobre su familia:** `yealexchen/flyai` —que un agregador describe como *«fully open source under the MIT
license»*— **sale SIN CONCESIÓN en 40 sondas** y **devuelve 422 en el índice de GitHub mientras `raw`
responde 200**. ⇒ **En esta región, la afirmación de licencia de un tercero y el cuerpo del repositorio
discrepan, y aquí sólo se publica lo leído.**

**Adopción — la más alta del mundo, y con los programas nombrados:** **64 % de los viajeros APAC usa IA**
para planificar o durante el viaje (*Booking.com*); **79 % de las empresas de viaje de APAC usa IA hoy y
97 % planea usarla** (*Expedia Group, Future of APAC Travel 2026*); por país, **China 81 %, Arabia Saudí
76 %, India 71 % y EAU 64 %** (*Simon-Kucher*); y **Trip.com declara un crecimiento interanual de ~400 % en
volumen de pedidos asistidos por IA.** 📌 **La adopción de APAC es «progresión natural» y no salto
(*Phocuswright*), porque la región ya era móvil-primero.**

**Oportunidad, dimensionada por INTERFACES y no por obligados** (obligación 80/8): la región **adopta sin
norma armonizada**, luego **no hay un componente único reutilizable: cada mercado paga su propio
conector.** ⇒ **El encargo rentable aquí es el AGREGADOR, no el conector.**

**Regulación:** lo único firme es **la multa antimonopolio de ~763 M USD a Trip.com Group** del regulador
chino, **que es de competencia y NO de IA**. Un directivo de HBX señala **diversidad regulatoria,
infraestructura desigual y adopción digital rápida** como las tres presiones. 🔴 **No se halló regulación
de IA específica de viaje** (`G89-5`), y **se buscó**.
""",
"LATAM": """
### Añadido pasada 89 (2026-12-28) — LATAM: **adopción real de la norma voluntaria y código de TERCEROS, nunca del emisor** — y el cliente tipado del censo cumple NUEVE pasadas sin concesión

**`89-P4` acierta en su mitad medible.** La región **adopta GTFS de verdad** —es el formato con que se
publican los horarios de las grandes capitales— **y el código que lo explota es de terceros cívicos, no del
emisor**: ninguna de las consultas regionales devolvió artefacto público de un ministerio o autoridad de
transporte latinoamericana sobre el plano.

🔴 **`G89-6` — `prhost/fnrh-sdk` CUMPLE NUEVE PASADAS SIN CONCESIÓN.** Sigue siendo **el único cliente
tipado del censo** de esta KB y sigue **sin un permiso leíble en 40 sondas**. **Ausencia afirmable, no
fallo de canal.** ⚠️ **No es adoptable para un encargo y lleva nueve pasadas sin serlo.**

**Dónde SÍ programa el Estado en esta región, y es la excepción que confirma la dirección:** **MINCETUR y
PROMPERÚ integraron un asistente de viaje con IA en el portal oficial `peru.travel`** y **Chile lanzó una
app de viaje con asistencia de IA** — **pero son PRODUCTOS DE CARA AL VIAJERO, no artefactos abiertos**:
ninguno publica repositorio. ⇒ 🔑 **La región confirma el `Patrón 106` por el lado débil: el Estado
latinoamericano programa hacia AFUERA, igual que DB InfraGO, pero NO CONCEDE lo que programa.** 📌 **Misma
dirección, distinta política de publicación ⇒ la dirección es necesaria y no suficiente.**

**Adopción, con el programa que emite cada cifra:** **LATAM lidera el mundo en familiaridad con IA, con un
89 % que declara conocerla y saber cómo funciona** (*estudio patrocinado por Booking.com* — **[parcialmente
verificado]**, es material de proveedor); Skift sostiene que **la fuerte dependencia del buscador crea las
condiciones para una adopción rápida del descubrimiento guiado por IA**; y **Rappi** empuja una vertical de
viaje apoyada en fidelización, personalización e IA (*PhocusWire*).

**Tamaño de mercado — con su fuente y su advertencia:** **93,7 M USD en 2024 → 372,6 M USD en 2029, CAGR
25,9 %** para IA en turismo en Latinoamérica (*MarketsandMarkets*). ⚠️ **[sin verificar — fuente única y
comercial]**: se publica como lo que es, **la única cifra regional disponible**, no como dato establecido.

**Regulación:** 🔴 **no se halló ninguna norma de IA específica de viaje en la región** (`G89-5`), **y se
buscó explícitamente.** **La ausencia se declara: un hueco informado es información, el silencio parece
cobertura.**
""",
}

L = open(RUTA).read().splitlines(keepends=True)
texto = "".join(L)

# --- OBLIGACION 12: guarda por LA CABECERA QUE SE ESCRIBE -------------------
for r, blk in BLOQUES.items():
    cab = [x for x in blk.splitlines() if x.startswith("### ")][0]
    if cab in texto:
        print(f"*** GUARDA: la cabecera de {r} YA esta en el fichero. No se inserta nada.")
        sys.exit(1)
print("GUARDA DE IDEMPOTENCIA: las 4 cabeceras que se escriben NO estan. "
      "(No se busco `pasada 89`: aparece 7 veces y 4 son de `retail`.)")

# --- OBLIGACION 85: FRONTERAS MEDIDAS EN EL FICHERO VIVO, AHORA -------------
inicio = {}
for i, l in enumerate(L, 1):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l.strip())
    if m:
        inicio[m.group(1)] = i
fin_global = next(i for i, l in enumerate(L, 1)
                  if l.strip().startswith("## Posicionamiento Globant"))

print("\nFRONTERAS MEDIDAS EN VIVO vs PUNTERO DECLARADO POR LA 88:")
desfase = 0
for r in REGIONES:
    d = inicio[r] - DECLARADO_88[r]
    desfase += abs(d)
    print(f"  ### {r:<14} vivo={inicio[r]:>6}  declarado_88={DECLARADO_88[r]:>6}  desfase={d:+d}")
print(f"  `## Posicionamiento Globant` en {fin_global} (la 88 declaro 14740)")
print(f"  => DESFASE TOTAL: {desfase}. "
      + ("EL PUNTERO HEREDADO ERA EXACTO (primera vez en tres pasadas)."
         if desfase == 0 else "*** EL PUNTERO HEREDADO ESTABA DESFASADO ***"))

# fin de cada bloque = inicio de la siguiente region, o el cierre global
fin = {}
for k, r in enumerate(REGIONES):
    fin[r] = (inicio[REGIONES[k + 1]] - 1) if k + 1 < len(REGIONES) else (fin_global - 1)

print("\nPUNTOS DE INSERCION (fin de cada bloque), de ABAJO ARRIBA:")
for r in reversed(REGIONES):
    print(f"  {r:<14} -> tras la linea {fin[r]}")

for r in reversed(REGIONES):            # abajo arriba: no invalida los de arriba
    L.insert(fin[r], BLOQUES[r])
open(RUTA, "w").write("".join(L))

# --- se vuelven a medir DESPUES de escribir, para el puntero de la 90 -------
L2 = open(RUTA).read().splitlines()
ini2 = {}
for i, l in enumerate(L2, 1):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l.strip())
    if m:
        ini2[m.group(1)] = i
cab2 = {}
for i, l in enumerate(L2, 1):
    m = re.match(r'^### Añadido pasada 89 \(2026-12-28\) — (North America|EMEA|APAC|LATAM)', l.strip())
    if m:
        cab2[m.group(1)] = i
fin2 = next(i for i, l in enumerate(L2, 1) if l.strip().startswith("## Posicionamiento Globant"))
print("\nTRAS INSERTAR (para el puntero de la pasada 90, medido por este insertador):")
print("  regiones ###:", " · ".join(f"{ini2[r]} ({r})" for r in REGIONES))
print("  cabeceras 89:", " · ".join(str(cab2[r]) for r in REGIONES))
print(f"  `## Posicionamiento Globant` en {fin2}; total {len(L2)} lineas")
print("  *** VUELVANSE A MEDIR DE TODOS MODOS: esta pasada todavia escribe al final del fichero. ***")
