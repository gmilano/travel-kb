#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 88 (travel).

Escribe UNA seccion `### Anadido pasada 88` al final de CADA bloque regional,
dentro del bloque unico `## Opportunities by region`.

OBLIGACION 79 (nueva de la 87, `87-D2`): EL LIMITE DE UN BLOQUE REGIONAL ES LA
  SIGUIENTE CABECERA DE REGION, NO LA SIGUIENTE DE NIVEL <= 3. Cada bloque
  CONTIENE una `### Anadido pasada NN` por pasada, como HERMANA.
OBLIGACION 14: UNA GUARDA DE IDEMPOTENCIA BUSCA LA CABECERA QUE SE ESCRIBE,
  NUNCA EL NOMBRE DE LA PASADA. Medido en esta pasada: la cadena `pasada 88`
  YA aparece 3 veces antes de insertar nada (market.md:7402, market.md:19161,
  trends.md:17932) -- el TRIPLE que en la 87. Una guarda por nombre de pasada
  daria falso positivo TRES veces.
OBLIGACION 16 / 79 (segunda mitad): LAS FRONTERAS SE MIDEN AL CERRAR. Y esta
  pasada anade: 🔴 "al cerrar" NO BASTA SI DESPUES SE SIGUE ESCRIBIENDO. El
  puntero de la 87 declaro 562 / 3622 / 7395 / 10864 y el fichero vivo dice
  562 / 3622 / 7415 / 10884: DOS de cuatro desfasadas +20 porque la 87 siguio
  editando EMEA despues de medir. Por eso aqui se mide SIEMPRE en el fichero
  vivo, justo antes de escribir, y se vuelve a medir despues.
"""
import re, sys

RUTA = "intel/market.md"
CABECERA = "### Añadido pasada 88 (2026-12-28)"

SECCIONES = {}

SECCIONES["North America"] = """
### Añadido pasada 88 (2026-12-28) — North America: la región **no tiene interfaz publicada que medir**, y por CUARTA pasada no hay cifra nacional

**Lo que esta pasada le preguntó, y es una pregunta nueva:** *¿existe un punto de entrada con
especificación técnica publicada?* **Respuesta: no hay a quién preguntárselo.** La obligación sigue
**fragmentada por provincia y estado** y **no existe emisor nacional** que pudiera publicar ni una cifra ni
una interfaz ⇒ **`G88-1` repite `G87-1` por CUARTA pasada consecutiva: se declara, no se estima.**

📌 **Y esta pasada puede decir por primera vez QUÉ SE PIERDE la región por no tener emisor único.** El
plano medido en EMEA —una interfaz **armonizada** publicada una sola vez y reutilizada por todos los
Estados miembros— **es exactamente lo que una obligación fragmentada no puede producir**: sin emisor
nacional no hay componente armonizado, y sin componente armonizado cada jurisdicción paga su propio
conector. ⇒ **Se cotiza como N conectores, y ahora se sabe cuál es el contrafáctico: UNO.**

**Lo demás de la región, con el aviso de quién lo mide:** el uso de IA generativa en planificación **se
triplicó entre 2023 y 2025** (**Deloitte**, *outlook de consultora*); se cita que los agentes podrían
reservar **15–50 % de los billetes aéreos en dos años** (**estimaciones recogidas en la Phocuswright
Conference 2026**, *pronóstico, no medición*); y **las reservas referidas por IA siguen por debajo del
1–2 % del volumen en los mayores actores** (**Skift**). 🔴 **La distancia entre el 15–50 % pronosticado y
el 1–2 % medido es el dato honesto de la región, y conviene llevarlo a cualquier propuesta.** En política,
**recomendaciones legislativas de la Casa Blanca para un marco federal de IA** (marzo de 2026, *fuente
única*) y **escrutinio sobre fijación algorítmica de precios**, que es donde el regulador norteamericano
mira: **no hay norma sectorial de IA de viaje** (`G88-5`).
"""

SECCIONES["EMEA"] = """
### Añadido pasada 88 (2026-12-28) — EMEA: 🥇🥇🥇 **la interfaz del deber de transmisión SÍ está publicada —y es de la propia Comisión Europea, con implementación de referencia en producción**

🔑 **Éste es el hallazgo de la pasada y rompe ocho pasadas de doctrina de esta KB.** La pregunta heredada
era si en siete meses había aparecido código abierto sobre el deber de transmisión del **Reglamento (UE)
2024/1028** (aplicable desde el **2026-05-20**, transmisión **mensual**, **trimestral** para plataformas
pequeñas). **Lo hay, y no es marginal:**

| artefacto | concesión (leída al cuerpo) | ★ | qué es |
|---|---|---:|---|
| [`SEMICeu/sdep`](https://github.com/SEMICeu/sdep) | 🔶 **EUPL-1.2** (cuerpo 13.676 B, huella `6dbd2484fc11`) | **7** | **Las especificaciones de API del Punto de Entrada Digital Único Y UNA IMPLEMENTACIÓN DE REFERENCIA**, de la **Comisión Europea** (SEMIC). API **v1.11.0**; 13,9 MB; `pushed_at` **2026-12-17** |
| [`SEMICeu/STR-AP`](https://github.com/SEMICeu/STR-AP) | 🔴 **SIN CONCESIÓN** (40×404 en 20 grafías × 2 ramas) | 4 | El **Application Profile** semántico del alquiler de corta duración: el modelo de datos que todo Estado miembro y toda plataforma debe implementar |
| [`Benjamin-de-Pourquery/glint-host-registry`](https://github.com/Benjamin-de-Pourquery/glint-host-registry) | 🔴 **SIN CONCESIÓN** (40×404) | 0 | SaaS de cumplimiento para anfitriones, *«under Regulation (EU) 2024/1028»*. Next.js 16 + Prisma 7 + Stripe. **Producto, no infraestructura** |
| [`Reciproker/sdep.gov.nl`](https://github.com/Reciproker/sdep.gov.nl) | — | 0 | 🔴 **EXISTE Y ESTÁ VACÍO: 0 KB, 0 refs**, `created_at` = `pushed_at` = **2025-11-27**. Lleva el nombre del dominio de PRODUCCIÓN neerlandés y no tiene una sola línea |

**Qué cubre la implementación de referencia, en palabras del propio repositorio:** ingesta de **áreas
reguladas** desde las autoridades competentes, entrega de esas áreas a las plataformas, ingesta de
**anuncios** (controles aleatorios), ingesta de **actividades de alquiler**, y **reporte estadístico** a
las autoridades de estadística. Trae pruebas **unitarias, de integración fullstack, de migración, de
rendimiento y de seguridad**, política de **deprecación de al menos tres meses** acordada por su grupo de
trabajo técnico el **2026-11-24**, autenticación **OAuth con `client_secret` o `client_signed_jwt`**, y
**ClamAV** para el escaneo de los ZIP de áreas.

🥇 **Y está EN PRODUCCIÓN, en un Estado miembro:** **SDEP-NL**, con documentación de API viva en
`sdep.gov.nl/api/docs` y un entorno de **pre-producción** para socios de integración en
`pre-sdep.minvro.nl/api/docs` (*Ministerie van Volkshuisvesting en Ruimtelijke Ordening*). ⚠️ **Los dos
dominios están en deuda de fuente primaria (`G88-3`): lo anterior se lee del README y del CHANGELOG del
repositorio vía `raw.githubusercontent.com`, que SÍ responde 200.** 📌 **Es la primera vez en esta KB que
la deuda de fuente primaria NO impide medir el plano, porque el emisor publica su especificación en un
repositorio git y no sólo en su portal.**

🔴 **PERO LA CONCESIÓN NO ES PERMISIVA Y ESO DECIDE EL ENCARGO.** `EUPL-1.2` es **copyleft** (compatible
con AGPL/GPL): se puede estudiar, desplegar y adaptar, **y lo derivado se redistribuye bajo la misma
licencia**. ⇒ **Sirve como base de una entrega al sector público y como blueprint; NO sirve de cimiento de
un producto cerrado.** Y **el Application Profile —el modelo de datos— no tiene concesión alguna**, que es
la situación que esta KB ya ha nombrado seis veces: *el permiso del DATO y el permiso del CÓDIGO se
conceden por separado, y el del dato suele no concederse.*

**España, la otra cara: la obligación existe y la interfaz se DELEGA.** El **Real Decreto 1312/2024** crea
el **Registro Único de Arrendamientos** y la **Ventanilla Única Digital de Arrendamientos** *«como pasarela
digital única nacional para la transmisión electrónica de datos»* (art. 2.e), con transmisión **mensual**
(art. 6.f); efectos desde el **2025-07-01**, y la **Orden VAU/1560/2025** aprueba el modelo informativo.
🔑 **Pero la norma remite la interoperabilidad técnica a «lo que defina y disponga la Comisión Europea»** ⇒
**España NO publica especificación propia: la hereda.** **Y eso explica, sin necesidad de más búsquedas,
por qué no hay código español del plano y sí lo hay europeo.** *(Un recurso de la Abogacía de la
Generalitat Valenciana contra el Real Decreto aparece en el BOE de 2026; **estado no confirmado**.)*

**Italia sigue siendo el contraste interno de la región, y ahora se entiende:** el **BDSR** publica
**recuentos** (**694.287 estructuras**, 621.262 con CIN al 2026-01-14) y produce **un mapa**
([`nicolarigolli/affitti-brevi-italia`](https://github.com/nicolarigolli/affitti-brevi-italia), **MIT**,
huella `69539425723b`); **Alloggiati** publica un canal de transmisión y produce **28 repositorios**.
⇒ **misma región, mismo sector, misma población obligada: lo que cambia es si hay interfaz y de qué tipo.**
"""

SECCIONES["APAC"] = """
### Añadido pasada 88 (2026-12-28) — APAC: **cifra del emisor ausente por CUARTA vez**, y la región es la que más adopta y la que menos publica

**`G88-4` repite `G85-3`/`G86-3`/`G87-4`: hay presencia de obligación y NO hay número atribuible a quien
la impone.** **La región no entra en la serie de población obligada, y se dice en vez de estimarla.**

**Lo que sí trae la región es ADOPCIÓN, y es la más alta medida en las cuatro:** **64 %** de los viajeros
usa IA al planificar o durante el viaje (**Booking.com**, *investigación de proveedor*); **79 % de las
empresas de viaje de APAC usa IA hoy y 97 % prevé usarla** (**Expedia Group**, *informe de proveedor*);
**~63 %** declara que probablemente la use en su próximo viaje (**Agoda**). 🔴 **Las cuatro cifras son de
proveedor y ninguna tiene fuente primaria: se publican con el emisor pegado, no promediadas.**

**Y trae código: el artefacto de viaje con más estrellas del censo sigue siendo de aquí** —
[`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill), **MIT leído al cuerpo**,
**1.320★**, `pushed_at` 2026-11-30 — capa de búsqueda y reserva de vuelo, hotel y atracción empaquetada
como *skill*. ⚠️ **`G88-6`: no se puede afirmar que el propietario sea Alibaba** (`gh api users/{login}`
da 403, heredado de `G87-6`/`G86-4`).

🔴 **Y esta pasada añade un hallazgo de canal que afecta a la región:** un agregador y el propio resumen de
búsqueda sirven **`yealexchen/flyai`** como *«fully open source under the MIT license»*. **Leído el cuerpo:
NO TIENE CONCESIÓN** — 40×404 en 20 grafías × 2 ramas. **Es un repositorio distinto de `flyai-skill` y la
aserción de licencia es de un tercero, no del repositorio.** ⇒ **Tercera pasada consecutiva en que un
índice de terceros afirma de un repositorio de viaje algo que su cuerpo no sostiene.**

**Regulación:** no se halló norma sectorial de IA de viaje. Lo que hay es **competencia**: la multa
antimonopolio a **Trip.com Group** (SAMR de China) **no es de IA**. **Se declara en `G88-5`.**
"""

SECCIONES["LATAM"] = """
### Añadido pasada 88 (2026-12-28) — LATAM: **la región donde la interfaz del padrón SÍ está publicada, versionada y con entorno de homologación — y el mecanismo de esta pasada se cumple aquí también**

🥇 **Brasil es la segunda confirmación del mecanismo, y es independiente de la europea.** La **FNRH**
(*Ficha Nacional de Registro de Hóspedes*) del **Ministério do Turismo**, construida con **Serpro**, de uso
nacional obligatorio desde el **2026-04-20**, **publica documentación de API versionada**: **v2.3**
(2026-04-07) y **v2.4 de producción**, con **entorno de homologación**, **HTTPS TLS 1.2+**, **JSON UTF-8**,
**versionado en la URL (`/v2`)**, **changelogs por versión** y un **manual paso a paso para generar la clave
de API del PMS**. ⇒ **Interfaz publicada, concreta y contra la que se puede programar.**

🔑 **Y hay exactamente lo que el mecanismo predice que haya: un cliente tipado.**
[`prhost/fnrh-sdk`](https://github.com/prhost/fnrh-sdk) **sigue siendo el único consumidor tipado de una API
oficial de padrón de todo el censo** — y **sigue SIN CONCESIÓN** (40×404, **vivo**): **OCTAVA pasada que se
dice.** 🔴 **La pieza existe, la interfaz existe, y lo que bloquea el encargo es un fichero de licencia que
nadie ha escrito.**

**Cifra nueva del emisor, con el programa pegado (obligación 10):** **Serpro informa que la adhesión a la
ficha digital alcanza cerca del 20 % del sector** pese a ser obligatoria. ⇒ **Sobre los 21.541 meios de
hospedagem obligados que la 87 midió, son del orden de 4.300 adheridos.** 📌 **Es la PRIMERA cifra de
CUMPLIMIENTO —no de población— de toda la serie de esta KB, y abre un eje que las 87 pasadas anteriores no
tenían: obligados, adheridos y la distancia entre ambos.** ⚠️ **Se publica como CLASE y con su emisor: ~20 %
es un redondeo de Serpro, no una medición propia.**

**El resto de la región, con el emisor pegado:** **Cadastur >200.000** inscritos (oct-2026, +7 % interanual)
con endpoint nominativo; **Perú** puso en marcha lo que su gobierno llama el **primer asistente de viaje
conversacional oficial de Sudamérica**, integrado en `Peru.travel` (abril de 2026, *fuente gubernamental
secundaria*); **Chile** incorpora asistente de IA en su app nacional; **Rappi** construye oferta de viaje
regional (**PhocusWire**, enero de 2026). **Mercado:** **93,7 M USD (2024) → 372,6 M USD (2029)**, **25,9 %
CAGR** (**MarketsandMarkets**, *pronóstico de proveedor*) y **89 % de familiaridad con IA**, la más alta del
mundo (**estudio patrocinado por Booking.com**, *patrocinado*). 🔴 **No se halló regulación de IA específica
de viaje en la región (`G88-5`).**
"""

def main():
    txt = open(RUTA, encoding="utf-8").read()
    lineas = txt.splitlines(keepends=True)

    # --- obligacion 14: la guarda busca LA CABECERA QUE SE ESCRIBE -----------
    ya = [i for i, l in enumerate(lineas) if l.startswith(CABECERA)]
    if ya:
        print(f"GUARDA: la cabecera {CABECERA!r} ya existe en {len(ya)} sitio/s "
              f"(lineas {[i+1 for i in ya]}). No se inserta nada.")
        return 0
    # control: cuantas veces aparece el NOMBRE de la pasada (lo que NO se mira)
    nombre = sum(1 for l in lineas if "pasada 88" in l)
    print(f"CONTROL obligacion 14: la cadena 'pasada 88' aparece {nombre} vez/veces "
          f"ANTES de insertar; una guarda por nombre habria dado falso positivo.")

    # --- fronteras MEDIDAS EN EL FICHERO VIVO, justo antes de escribir ------
    REG = ["North America", "EMEA", "APAC", "LATAM"]
    pos = {}
    for i, l in enumerate(lineas):
        s = l.rstrip("\n")
        if s == "## Opportunities by region":
            pos["BLOQUE"] = i
        for r in REG:
            if s == f"### {r}":
                pos[r] = i
        if s.startswith("## Posicionamiento Globant"):
            pos["FIN"] = i
    faltan = [k for k in REG + ["BLOQUE", "FIN"] if k not in pos]
    if faltan:
        print(f"*** ROJO: no se hallaron {faltan}. No se escribe nada.")
        return 1

    print("FRONTERAS MEDIDAS EN VIVO (1-indexadas):")
    print(f"  ## Opportunities by region : {pos['BLOQUE']+1}")
    for r in REG:
        print(f"  ### {r:<14} : {pos[r]+1}")
    print(f"  ## Posicionamiento Globant : {pos['FIN']+1}")

    # obligacion 79: el limite de un bloque es la SIGUIENTE CABECERA DE REGION
    limite = {"North America": pos["EMEA"], "EMEA": pos["APAC"],
              "APAC": pos["LATAM"], "LATAM": pos["FIN"]}

    # --- se inserta DE ABAJO HACIA ARRIBA para no invalidar los indices -----
    for r in reversed(REG):
        corte = limite[r]
        lineas.insert(corte, SECCIONES[r].lstrip("\n") + "\n")
        print(f"  insertado {r:<14} antes de la linea {corte+1}")

    open(RUTA, "w", encoding="utf-8").write("".join(lineas))

    # --- y se VUELVE A MEDIR despues de escribir ----------------------------
    txt2 = open(RUTA, encoding="utf-8").read().splitlines()
    print("\nFRONTERAS TRAS LA INSERCION (para el puntero de la 89):")
    for i, s in enumerate(txt2, 1):
        if s in ["## Opportunities by region", "## Posicionamiento Globant"] or \
           s in [f"### {r}" for r in REG] or s.startswith(CABECERA):
            print(f"  {i:>6}  {s[:96]}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
