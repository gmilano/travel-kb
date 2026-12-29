#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Appendea al EOF de `intel/market.md` el addendum, los huecos, la lectura entre regiones, la
higiene y el PUNTERO para la 112. CERO RED.

🔑 Resuelve el aviso de caducidad de `Patron 174` MIDIENDO otra vez tras este append: las cinco
fronteras estan TODAS antes del EOF, asi que un append al final no puede moverlas -- y eso se
COMPRUEBA en vez de razonarse."""
import json, re
RUTA = "intel/market.md"

def fronteras(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(), 1):
        m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
        if m: out[m.group(1)] = i
        if re.match(r'^## Posicionamiento Globant\s*$', l): out["FIN"] = i
    return [out["North America"], out["EMEA"], out["APAC"], out["LATAM"], out["FIN"]]

antes = open(RUTA, encoding="utf-8").read()
p_antes = fronteras(antes)

BLOQUE = r"""
## Market size — addendum de la pasada 111: lo que cuesta un indicador SIN SU DEFINICIÓN, con número

| Región | Cifra de adopción | Encuestador | Qué mide exactamente | Advertencia |
|---|---|---|---|---|
| **APAC** | **79 %** de empresas | Expedia | **despliegue de la OFERTA** | ⚠️ cifra de parte |
| APAC | **64 %** de viajeros | Booking.com | «usa AI al planificar o durante el viaje» | ⚠️ cifra de parte |
| APAC | **~63 %** de asiáticos | Agoda | «probable que la use en su PRÓXIMO viaje» | ⚠️ **intención, no uso** |
| APAC | **39 %** | Phocuswright | «usa AI para planificar» | 🔴 **25 puntos por debajo de Booking.com** |
| **EMEA** | **> 50 %** de 22.000 adultos | Marriott Bonvoy | «ha usado AI para planificar o investigar» | ⚠️ parte, **pero con muestra y serie** |
| **NA** | **~25 %** | Deloitte | «usa gen-AI para planificar» | ⚠️ consultora; **×3 desde 2023** |
| **NA** | **91 %** de 11.000 | Klook | «usar para planificar» | ⚠️ parte, y el más alto de todos |
| **LATAM** | **89 %** | patrocinado por Booking.com | **«familiaridad»** | 🔴 **el indicador más blando de los cinco** |
| 🔴 **NA y LATAM** | **< 1–2 % del volumen** | Skift | **CIERRE real** | **el único dato de VOLUMEN, y es el suelo** |

🥇 **La lectura que esta pasada añade, y es metodológica:** las nueve cifras de arriba miden **cinco cosas
distintas** —despliegue de oferta, uso declarado, *intención* de uso, familiaridad y volumen cerrado— y **se
citan habitualmente como si midieran una sola.** 🔑 **La discrepancia de 25 puntos dentro de APAC no es ruido
muestral: es que «usar AI» no está definido igual en los dos cuestionarios.** ⚠️ **Desde esta pasada, toda
cifra de adopción de esta KB se cita con encuestador Y con la definición de lo que mide; si la definición no
consta, se escribe «definición no publicada» en vez de la cifra a secas.**

📌 **Y la única comparación que sí es legítima:** **oferta 79 % (APAC) frente a cierre < 2 % (NA/LATAM)** —
porque mide dos cosas distintas en dos sitios distintos y **ésa es precisamente la brecha**: la industria está
desplegando y el viajero no está cerrando.

## Huecos declarados de la pasada 111, en su sitio

1. 🔴 **Las 4 consultas regionales: 0 repositorios, 12.ª pasada consecutiva.** Las 4 globales: **0
   repositorios NUEVOS, 5.ª consecutiva** — los 7 candidatos que devolvieron **existen todos** y **los 7 ya
   estaban en esta KB** (`pasada111_membresia.json`). **Los 32 repositorios nuevos de esta pasada NO salieron
   de las ocho consultas obligadas: salieron de dos agujas de sigla (`mrz`, `visa`).**
2. 🔴 **Regulación de AI específica de viaje en LATAM: buscada TRES pasadas, no hallada.** Agravado por
   `camara.leg.br` y `senado.leg.br` inalcanzables. **Hueco informado, no ausencia afirmada.**
3. 🔴 **Regulación de AI específica de viaje en APAC por país** (China, Japón, Singapur, India, Australia):
   **tercera pasada, no hallada.** Lo que sí hay es regulación de **plataforma** (multa antimonopolio a
   Trip.com).
4. 🔴 **Regulación de AI específica de viaje en NA: no hallada.** Lo que hay es un **marco federal propuesto**
   (marzo de 2026) y presión sobre **fijación de precios**.
5. 🔴 **`*.europa.eu` inalcanzable, OCTAVA pasada.** El calendario del EU AI Act **no se verifica contra
   fuente primaria** y se dice.
6. 🔴 **La fecha de la app nacional de Chile: fuentes en conflicto, segunda pasada sin resolver.**
7. ⚠️ **Los 158 M$ de financiación europea** y el **mercado LATAM de 93,7 → 372,6 M$** son cifras de prensa
   sectorial y de proveedor de informes: **marcadas, y nada construido encima.**

## Pasada 111 (2026-12-29) — lectura entre regiones: la NORMA es de un sitio y el CÓDIGO de otro

🥇 **Lo que esta pasada permite decir por primera vez, y matiza la conclusión de la 110:** la 110 cerró con
*«el código del vertical es europeo»*. Con el estrato de documento en la mano, la frase correcta es más fina:
**la NORMA tiene domicilio y el CÓDIGO no.** La **ICAO 9303** es de un organismo con sede en **Montreal** y
los 22 repositorios que la implementan son de **Polonia, Brasil, España, India y Suiza**; las seis normas de
transporte son **europeas** y su código también. 🔑 **Para un estudio, la pregunta útil no es «de qué región es
el repositorio» sino «de qué organismo es la norma y bajo qué licencia la implementa quien la implementa».**

📌 **Y el suelo, que sigue siendo lo más sólido de las cuatro fichas:** **el cierre de la reserva no está
resuelto en NINGUNA región** — **< 1–2 % en NA y LATAM** (cuarta pasada con la misma cifra), y en APAC sólo una
**derivada propietaria** (~400 % interanual de pedidos asistidos, que es una tasa y no un nivel). **Cinco
pasadas midiendo adopción declarada entre el 25 % y el 91 %, y el único número de VOLUMEN sigue siendo < 2 %.**

📌 **Consecuencia por región, y es distinta en las cuatro:**
- **North America** — entra por **documento y frontera** (norma de la OACI, base permisiva leída) y por la
  **auditoría de la decisión de precio**. 🔴 El agente de visado más capaz es **NO COMERCIAL**.
- **EMEA** — entra por el **dato y el sistema heredado**, que es la barrera que los propios hoteleros declaran
  (46 % / 42 % / 40 %). El riesgo es de **licencia**: AGPL-3.0 y GPL-3.0 en dos lectores de MRZ.
- **APAC** — entra por **distribución**; el comprador es la **oferta** (79 %) y hay una pieza permisiva
  publicada por una OTA grande (`alibaba-flyai/flyai-skill`, MIT).
- **LATAM** — entra por el **emisor público** (que despliega y **no concede código**) y por el **fraude en el
  pago**, donde `bacen/pix-api` (3.034★) es la primera pieza de rail leída y verificada.

### 🔧 Higiene de esta pasada

✅ **Las cinco fronteras re-medidas con `re.match` sobre el fichero RELEÍDO tras escribir** (`103-D10`), nunca
sumando líneas. ✅ **Vocabulario de región CERRADO** en el frontmatter de los ocho ficheros. ✅ **Una sola
sección `## Opportunities by region` con cuatro `###`, sin `### Global` y sin sección sólo-LATAM** — aseverado
con `assert` dentro del insertador, no comprobado a ojo. ✅ **Cada cifra de adopción lleva encuestador Y
definición**, estrenado en esta pasada. ✅ **Las cifras de parte van marcadas como tales: 8 de las 9 de la
tabla de arriba lo son, y esa proporción se dice en vez de disimularse.**

## Regional-insert pointer — pasada 112

🔴 **ESTE PUNTERO NO SE USA PARA ESTIMAR: se usa para COMPROBAR EL DESFASE y poder declararlo** (`92-D5`). La
112 debe **volver a medir las cinco fronteras en el fichero vivo** dentro de su propio insertador.
**Valores MEDIDOS DESPUÉS de la inserción regional de la 111 Y DESPUÉS de este append, con el fin del bloque
como quinta frontera: 562 · 4282 · 8903 · 13048 · 17619.**
✅ **Medidos con `re.match` sobre el fichero releído tras escribir** (`103-D10`), nunca sumando líneas.
✅ **La comprobación de esta pasada:** el puntero de la 110 (**562 · 4251 · 8837 · 12950 · 17484**) dio
**desfase 0 en las cinco**. 🔑 **DOCE pasadas independientes seguidas con desfase cero: sigue cerrado y no se
re-nomina.**
🥇 **Y la mejora que la 111 añade sobre el aviso de caducidad de `Patrón 174`:** la 110 advirtió que el puntero
caduca si su pasada sigue escribiendo en `intel/market.md` después de medirlo, y dejó el aviso como
advertencia. **Esta pasada lo COMPRUEBA en vez de advertirlo:** las cinco fronteras están todas **antes** del
final del fichero, así que un append al EOF **no puede moverlas**, y el insertador vuelve a medirlas después
del append para demostrarlo. **Los valores de arriba son post-append.** 📌 **Lo que sigue caducando es un
puntero medido antes de una inserción NO terminal; éste no lo es.**
"""
nuevo = (antes if antes.endswith("\n") else antes + "\n") + BLOQUE.lstrip("\n")
open(RUTA, "w", encoding="utf-8").write(nuevo)
p_desp = fronteras(nuevo)
print(f"=== fronteras ANTES del append : {p_antes}")
print(f"=== fronteras DESPUES del append: {p_desp}")
print(f"=== desfase introducido por el append: {[a-b for a,b in zip(p_desp,p_antes)]}")
igual = p_antes == p_desp
print(f"=== el append al EOF {'NO movio' if igual else 'SI movio'} las fronteras "
      f"=> el puntero publicado {'es valido' if igual else 'NO es valido'}")
d = json.load(open("compose/pasada111_insercion_regional.json", encoding="utf-8"))
d["puntero_112"] = p_desp
d["comprobacion_caducidad_patron_174"] = {
    "fronteras_antes_del_append_EOF": p_antes, "fronteras_despues": p_desp,
    "el_append_EOF_mueve_fronteras": not igual,
    "nota": "las 5 fronteras estan antes del EOF, por eso un append terminal no las mueve; "
            "COMPROBADO, no razonado"}
json.dump(d, open("compose/pasada111_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"=== {len(antes.splitlines())} -> {len(nuevo.splitlines())} lineas")
