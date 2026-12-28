# -*- coding: utf-8 -*-
"""Inserta las cuatro Anadido-pasada-87 al FINAL de cada bloque ### <Region>.
86-D4: el puntero regional heredado estaba desfasado 130 lineas porque la 85
escribio el numero de ANTES de insertar. Aqui se MIDE sobre el fichero vivo y se
inserta en orden DESCENDENTE para que una insercion no desplace a la siguiente.
Obligacion 13: la guarda de idempotencia busca LA CABECERA QUE SE ESCRIBE,
nunca el nombre de la pasada (la cadena `pasada 87` ya existe en el fichero,
puesta por la 86 al nombrar a su sucesora => daria falso positivo)."""
import re, sys

p = 'intel/market.md'
txt = open(p, encoding='utf-8').read()
lines = txt.split('\n')

REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
# 1. medir los limites SOBRE EL FICHERO VIVO
ini = {}
for i, l in enumerate(lines):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
    if m and m.group(1) not in ini:
        ini[m.group(1)] = i
assert set(ini) == set(REGIONES), f"faltan regiones: {set(REGIONES)-set(ini)}"

# DEFECTO PROPIO DE ESTA PASADA (87-D2), corregido antes de publicar: la primera
# version buscaba "la siguiente cabecera de nivel <= 3" y los bloques regionales
# CONTIENEN cabeceras `### Anadido pasada NN -- <Region>` como HERMANAS, una por
# pasada. El limite cayo 500 lineas dentro del bloque y las cuatro inserciones
# fueron a mitad de region. => El bloque de una region acaba donde empieza la
# SIGUIENTE CABECERA DE REGION, o, para la ultima, en la siguiente de nivel 2.
fin = {}
orden = sorted(ini.items(), key=lambda kv: kv[1])
for k, (reg, start) in enumerate(orden):
    if k + 1 < len(orden):
        fin[reg] = orden[k + 1][1]
    else:
        end = len(lines)
        for j in range(start + 1, len(lines)):
            if re.match(r'^## ', lines[j]):
                end = j
                break
        fin[reg] = end
print("LIMITES MEDIDOS sobre el fichero vivo (no heredados):")
for reg, _ in orden:
    print(f"  ### {reg:<14} linea {ini[reg]+1:>6} .. {fin[reg]:>6}")

CAB = {r: f"### Añadido pasada 87 (2026-12-28) — {r}:" for r in REGIONES}
# 2. guarda de idempotencia: la CABECERA que se escribe, no el nombre de la pasada
ya = [r for r in REGIONES if CAB[r] in txt]
if ya:
    print(f"*** YA INSERTADO en {ya} -- no se toca nada."); sys.exit(1)
print(f"  guarda de idempotencia: la cadena 'pasada 87' aparece {txt.count('pasada 87')} "
      f"vez/veces ANTES de insertar (la 86 nombro a su sucesora) => buscar el NOMBRE "
      f"habria dado FALSO POSITIVO. Se busca la CABECERA: 0 de 4 presentes. OK")

BLOQUES = {
"North America": '''
### Añadido pasada 87 (2026-12-28) — North America: el padrón fragmentado **no tiene endpoint de ninguno de los dos granos**, y por tercera pasada no hay cifra nacional

La región **no aporta celda nueva a la separación de esta pasada** y se dice en vez de rellenarla. Lo ya
medido por la 85 y la 86 sigue en pie: **la obligación existe y está FRAGMENTADA por provincia y estado**
(**TICO** en Ontario, *seller of travel* en California, Florida, Washington e Iowa), **no hay padrón
nacional, no hay cifra nacional de obligados y no hay canal legible por máquina.**

🔑 **Lo que esta pasada sí añade es dónde encaja North America en el `Patrón 104`:** la región **no tiene
ni endpoint nominativo ni endpoint agregado**. No es que sirva estadística en lugar del padrón —es que
**no sirve nada**, porque **no hay un emisor único que pudiera servirlo.** ⇒ **Para un encargo
norteamericano, la capa de padrón no se integra: se construye, jurisdicción a jurisdicción, y se cotiza
como N conectores y no como uno.**

**La cifra que sí es de la región, y es de demanda, no de padrón:** el uso de AI generativa en
planificación **se triplicó entre 2023 y 2025** (**Deloitte**, *Travel & Hospitality Industry Outlook
2026*, **[consultora]**), contra **reservas referidas por AI por debajo del 1–2 %** en los mayores actores
(**Skift**). 🔴 **Y en Phocuswright 2026 se dijo que los agentes podrían reservar entre el 15 % y el 50 %
de los billetes aéreos en dos años: es un PRONÓSTICO de conferencia, no una medición, y se marca así.**

⚠️ **Hueco `G87-1` (tercera pasada consecutiva): NO HAY CIFRA NACIONAL DE OBLIGADOS en North America.**
Se declara, no se estima.
''',
"EMEA": '''
### Añadido pasada 87 (2026-12-28) — EMEA: 🥇🥇🥇 **la población obligada más grande que esta KB ha medido — 694.287 — y CERO código, con dato abierto publicado al lado**

**Aquí cae el hallazgo principal de la pasada.** La región aporta **las dos celdas que separan el endpoint
de la población**, y las dos están **en el mismo país**.

**La cifra, con el programa emisor pegado** (obligación 9): la **Banca Dati Strutture Ricettive (BDSR)**
del **Ministero del Turismo** italiano registra **694.287 estructuras** y ha emitido **621.262 CIN**
(*Codice Identificativo Nazionale*), con **11.173 posiciones en verificación administrativa** —
**actualización del 2026-01-14**, es decir **89,48 % de cobertura**. Serie del propio emisor: **>370.000
CIN** (dic-2024) → **578.606 sobre 660.469 estructuras, 87,61 %** (2025-06-13) → **621.262 sobre 694.287**
(2026-01-14). **Es la mayor población de obligados medida por esta KB en 87 pasadas**, y **supera a las
agencias de Cadastur (50.494) por un factor de 14.**

**Y tiene CERO código abierto:** `codice identificativo nazionale` **0** · `banca dati strutture
ricettive` **0** · `bdsr ministero turismo` **0** · `CIN affitti brevi` **1**.
🔧 **Control positivo PEGADO a ese cero, en el MISMO país y sobre las MISMAS estructuras obligadas**
(obligación 7): **`alloggiati web` = 15 y `alloggiati` = 28.**

🥇 **LA COMPARACIÓN QUE SEPARA LAS VARIABLES, y es más limpia que la que esta pasada había sellado:**

| obligación italiana | emisor | población obligada | grano del canal | repos |
|---|---|---|---|---:|
| **Alloggiati Web** — transmitir los datos de cada huésped | Polizia di Stato | **las mismas estructuras ricettive** | **fichero descargable + envío programático** | **28** |
| **CIN / BDSR** — estar inscrito y exhibir el código | Ministero del Turismo | **las mismas estructuras ricettive** | **sólo recuentos agregados** | **0** |

**Mismo país, misma región, misma población obligada, mismo sector — y todo el código de un solo lado.**
⇒ **La población queda descartada como causa y el endpoint queda CONFIRMADO, pero con una corrección que
ningún checklist de esta KB tenía: lo que importa no es que haya endpoint, sino QUÉ SIRVE** (`Patrón 104`).

🔴 **EL ENGAÑO, Y ES EL QUE UN ENCARGO PAGA:** el BDSR **sí publica dato abierto** —cuatro conjuntos del
Ministero (*en Italia*, *por Región*, *por Provincia*, *por Área Territorial*) con distribuciones
**CSV/ZIP** en el portal nacional y en el europeo— **pero lo que publica son RECUENTOS: cuántas
estructuras hay y cuántos CIN se emitieron por territorio. No publica la lista nominativa ni expone API.**
⇒ **Un dataset agregado aprueba cualquier casilla de «¿tiene datos abiertos?» y no sostiene una sola
integración.** ⚠️ **Esta caracterización se apoya en los metadatos del portal leídos VÍA BUSCADOR: los dos
dominios están en deuda de fuente primaria (`G87-3`) y la lista de campos NO se ha podido verificar en el
origen. Se marca como [fuente única vía snippet].**

**El marco regulatorio de la región, que es lo durable:** el **Reglamento (UE) 2024/1028** sobre
recopilación e intercambio de datos de alquiler de corta duración **es aplicable desde el 2026-05-20** y
obliga a **transmisión mensual** a la autoridad (**trimestral** para plataformas pequeñas). 🔑 **Por el
`Patrón 104`, eso es una obligación de FLUJO, y es donde esta región debería empezar a producir código:
la predicción queda escrita para que la pasada 88 la mida.**

**Lo demás de la región, con el aviso de quién lo mide:** **más de la mitad** de los viajeros EMEA ya usó
AI para planificar (**Marriott Bonvoy**, informe EMEA 2026, ~22.000 adultos en 11 mercados —
**[proveedor]**); **158 M USD** captados por startups de AI de viaje europeas en los tres primeros
trimestres de 2026 (**Skift**, **[sin verificar en fuente primaria]**); **sólo el 2 % de los directivos**
declara uso generalizado de AI agéntica, con **privacidad (46 %)**, **coste (42 %)** e **integración con
sistemas heredados (40 %)** como frenos. 🔴 **El contraste entre «más de la mitad de los viajeros» y «2 %
de las empresas» es la misma tensión que la tendencia 1 de `intel/trends.md`: la AI planifica y la empresa
todavía no opera.**

⚠️ **Y la undécima pasada en que se declara: África y Oriente Medio, dentro de «EMEA», siguen sin censar.**
''',
"APAC": '''
### Añadido pasada 87 (2026-12-28) — APAC: el hueco de cifra del emisor **se declara por TERCERA vez** — y la región aporta el artefacto de viaje con más estrellas del censo

**El hueco primero, antes que la celda:** ⚠️ **`G87-4` (tercera pasada consecutiva, heredado de `G85-3` y
`G86-3`): ningún padrón de obligados del viaje de APAC publica una cifra de inscritos atribuible a su
emisor.** Hay presencia de obligación en varias jurisdicciones; **no hay número del emisor.** **Se declara
en lugar de rellenarlo con una estimación de proveedor** — la lección de `G84-1`. ⇒ **La región NO entra
en la serie de población obligada, y por tanto NO participa en la separación de esta pasada.**

**Lo que la región sí aporta, y es de código:** [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill),
**MIT verificado leyendo el cuerpo** (1.032 B, huella `69539425723b`), **1.320★**, push 2026-11-30 — una
**skill de búsqueda y reserva de vuelos, hoteles, atracciones y espectáculos sobre la plataforma Fliggy**,
instalable en agentes compatibles. **Es el artefacto de viaje con más estrellas hallado por las consultas
globales mandadas en seis pasadas.** Concuerda con lo reportado por PhocusWire: *Fliggy lanzó una «skill»
de viaje que permite a desarrolladores añadir reserva a agentes de AI*. 🔴 **El propietario se llama
`alibaba-flyai`, pero el TIPO DE PROPIETARIO NO ES LEGIBLE en este entorno** (`G86-4`: `gh api
users/{login}` da **403**) ⇒ **no se afirma que sea Alibaba; se afirma que el repositorio lo dice de sí
mismo.**

**Adopción, con el rango y no con un número** (obligación de la 86, §658): **64 %** de viajeros APAC usa
AI al planificar (**Booking.com** vía Skift, 27-abr-2026, **[proveedor]**); **79 %** de empresas ya la usa
y **97 %** planea hacerlo (**Expedia Group**, *Future of APAC Travel 2026*, **[proveedor]**);
**≈63 %** de viajeros asiáticos probablemente la use en su próximo viaje (**Agoda** vía Web in Travel,
**[proveedor]**); **39 %** la usa para investigación (**Phocuswright** vía Web in Travel). 🔴 **Cítese el
rango 39–79 % según quién mida, nunca un número: las tres cifras altas las publican tres actores midiendo
su propio mercado y la cuarta los contradice.**

**Regulación, el dato duro de la región:** el regulador chino **multó a Trip.com Group con 763 M USD** por
infracción antimonopolio (reportado a finales de julio de 2026). 🔑 **Es el único hecho regulatorio
verificable de la región en esta pasada, y no es de AI: es de competencia.** ⚠️ **No se halló regulación
de AI específica de viaje en APAC; se declara el hueco.**
''',
"LATAM": '''
### Añadido pasada 87 (2026-12-28) — LATAM: el padrón con endpoint NOMINATIVO crece a **200.000** — y el candidato de huéspedes resulta ser **el mismo oficio contado de otra manera**

**La región sigue siendo la única con endpoint nominativo**, y esta pasada le pone cifra nueva y le quita
una confusión.

**Cadastur crece, con el emisor pegado** (obligación 9): el **Ministério do Turismo** brasileño declara
**más de 200.000 registros activos** en **octubre de 2026**, contra **187,6 mil en octubre de 2025**
(**+7 %**), y **+17 % desde 2023**. **Reparto por categoría obligada:** agencias de turismo **50.494** ·
guías de turismo **47.819** · restaurantes, cafeterías, bares y similares **23.624** · **meios de
hospedagem 21.541** · transportadoras turísticas **16.200**.

🥇 **EL CANDIDATO (d) DE LA 86 SE RESUELVE, Y LA NOMINACIÓN TRAÍA UNA CONFUSIÓN DENTRO.** La 86 nominó
`prhost/fnrh-sdk` como *«un padrón de HUÉSPEDES, no de prestadores: población de clase ≥10⁶ con
endpoint»*. **Esa frase mezcla dos poblaciones distintas.** La **FNRH** (*Ficha Nacional de Registro de
Hóspedes*) **no obliga al huésped: obliga al MEIO DE HOSPEDAGEM a cumplimentar la ficha.** ⇒ **la
población OBLIGADA de la FNRH son los 21.541 meios de hospedagem inscritos en Cadastur — clase 10⁴, el
mismo orden que las agencias y los guías — y NO una clase 10⁶.** La cifra de clase ≥10⁶ que la nominación
esperaba sería **el número de FICHAS**, que es **volumen de REGISTROS**, no de obligados.
🔑 **«Población obligada» y «volumen de registros» son dos ejes, y esta KB los tenía pegados en uno.**
⇒ **La FNRH no mueve la tabla dos órdenes de magnitud: la deja donde estaba.**

**La comparación de la obligación 68 —endpoint CONSTANTE, población VARIABLE— se hizo aquí y dio cero
diferencial:** sobre el mismo padrón, con la misma API y el mismo emisor, las categorías obligadas
devuelven **0–1 repositorios cada una** (`acampamento turistico` **0**, `organizadora de eventos turismo`
**0**, `parque tematico cadastro` **1**, `transportadora turistica` **1**, `casa de espetaculos` **1**)
**mientras el padrón entero, `cadastur`, devuelve 14.** ⇒ **Segunda confirmación de `86-P2`: la unidad de
producción de código es el PADRÓN, no la CATEGORÍA — y por tanto la población de la CELDA no explica
nada.**

⚠️ **Hueco `G87-2`: el emisor NO publica cifra nacional por categoría pequeña.** El único desglose hallado
para parques temáticos y acampamentos turísticos es un **boletín ESTATAL de Goiás (ene–feb 2025)** con
**0 y 0**; es regional y viejo, **no se usa como cifra nacional y no se infiere de él.** ⇒ **la celda
«endpoint presente + población ≤10³» NO pudo construirse con cifra del emisor.**

**Lo demás de la región:** **89 %** de familiaridad con AI, **la más alta del mundo** (estudio patrocinado
por **Booking.com**, **[proveedor]**); mercado de AI en turismo de **93,7 M USD (2024) → 372,6 M USD
(2029)**, **25,9 % CAGR** (**MarketsandMarkets**, **[pronóstico de proveedor]**); **Perú** integró un
asistente AI en su plataforma OFICIAL de turismo (**MINCETUR/PROMPERÚ**, 7-abr-2026) — **hecho
verificable**, y **el único caso de la serie en que un Estado de la región pone AI sobre su propio
canal**. 🔴 **El récord de reservas de 2025 fue en parte cambiario: aproximadamente la mitad vino del tipo
de cambio, no de más viajeros** (PhocusWire). ⚠️ **No se halló regulación de AI específica de viaje en la
región; se declara el hueco.**
''',
}

# 3. insertar en orden DESCENDENTE de linea
for reg, _ in sorted(orden, key=lambda kv: -kv[1]):
    at = fin[reg]
    lines[at:at] = BLOQUES[reg].rstrip('\n').split('\n') + ['']
    print(f"  insertado en ### {reg} -> antes de la linea {at+1}")

open(p, 'w', encoding='utf-8').write('\n'.join(lines))
print("OK intel/market.md")
