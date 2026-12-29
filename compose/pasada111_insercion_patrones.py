#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Appendea los patrones de la pasada 111 al final de `compose/patterns.md`. CERO RED.
Convencion MEDIDA: en travel los patrones son una SERIE GLOBAL (`## Patron N`), no por pasada.
El ultimo publicado es el 174 (pasada 110) => esta pasada abre en 175."""
import re
RUTA = "compose/patterns.md"
texto = open(RUTA, encoding="utf-8").read()
ultimo = max(int(m.group(1)) for m in re.finditer(r'^## Patrón (\d+)', texto, re.M))
print(f"=== ultimo patron publicado: {ultimo}")
assert ultimo == 174, f"la serie no esta donde se creia: {ultimo}"

BLOQUE = r"""
## Patrón 175 — La frontera de la licencia puede vivir en una RUTA, y la insignia no la ve

**Caso medido (pasada 111):** `Significant-Gravitas/AutoGPT` publica un único `LICENSE` que dice *«todo lo de
dentro de `autogpt_platform` es Polyform Shield; todo lo de fuera es MIT»*. **Tres canales, tres respuestas:**
la insignia de GitHub dice `MIT`; el campo `license` de la API dice `NOASSERTION`; y un lector que busque
familias en el CUERPO devuelve `MIT` a secas. **Sólo la API acierta, y acierta diciendo «no sé».**

**La receta:**
1. Leer el fichero de concesión **entero**, no sólo buscar en él.
2. Si el texto contiene `folder`, `directory`, `portions of this repository`, `code only`, `packages` o
   `subdirectory` junto a un segundo nombre de licencia ⇒ **marcar `DOBLE/ALCANCE` y NO devolver una familia**.
3. Publicar la fila con **la ruta** a la que aplica cada concesión, no con una sola etiqueta.
4. Cuando la API diga `NOASSERTION` y tu lector diga una familia permisiva, **sospechar de tu lector primero**:
   en las tres industrias en que ha aparecido (`retail` con `open-mercato` y `nexscope-ai`, `travel` con
   `AutoGPT`) el error del lector siempre fue en dirección PERMISIVA.

🔑 **Un `MIT` sin ruta sobre un repositorio de licencia doble es peor que un `UNKNOWN`: llega con aspecto de
medida.**

## Patrón 176 — Un filtro de admisión con mala precisión es una FÁBRICA DE PADDING, no un colador

**Caso medido (pasada 111):** sobre **420 fichas** de 14 agujas de sigla, `capa_de()` —la rama `OR` de la
receta de admisión publicada por esta KB— **admite 243 (57,9 %)** cuando los positivos reales son **40
(9,5 %)**. Su precisión es **≈ 20 %**. La otra rama, `pertenece_v2(11)`, **admite 1 de 420**.

**La consecuencia que no es obvia:** un filtro así no sólo deja pasar basura — **invita a publicarla**. Si el
filtro del propio repositorio dice que `erlang/otp`, `uber/h3-java` y `MiniMax-AI/MiniMax-H3` son dominio de
viaje, la fila sale **con aval interno**. El padding deja de parecer padding.

**La receta:**
1. **Nunca usar el filtro de admisión como criterio de PUBLICACIÓN.** Admitir es barato; publicar es la fila.
2. Medir la precisión del filtro sobre un corpus que **no** se construyó con su vocabulario.
3. Si la precisión baja del 50 %, **declararlo en el fichero que el filtro gobierna**, no sólo en el marcador.
4. **Decir cuántas fichas se descartaron**: «40 de 420 son dominio, 380 no entran» es una cifra publicable;
   el silencio parece cobertura.

## Patrón 177 — Una sigla de 2–4 letras en un vocabulario de dominio pertenece a OTRA industria

**Caso medido (pasada 111):** de los 14 términos-sigla del vocabulario de `capa_de()`, **8 tienen precisión
< 10 %** sobre 420 fichas y **6 de esos 8 tienen precisión 0,0 %**:

| Término | En viaje significa | En GitHub devuelve | Precisión |
|---|---|---|---|
| `ota` | Online Travel Agency | Over-The-Air (firmware) | **0,0 %** |
| `otp` | OpenTripPlanner | One-Time Password / Erlang OTP | **0,0 %** |
| `gds` | Global Distribution System | GDSII / GDScript | **0,0 %** |
| `rms` | Revenue Management System | Root Mean Square | **0,0 %** |
| `bsp` | Billing & Settlement Plan | Board Support Package | **0,0 %** |
| `sca` | Strong Customer Authentication | Scala / scanners | **0,0 %** |
| `crs` | Central Reservation System | OWASP Core Rule Set | 6,7 % |
| `dtc` | Direct-To-Consumer / Digital Travel Credential | Device Tree Compiler | **0,0 %** |

**Y los que SÍ pagan:** `mrz` **96,3 %** y `visa` **57,1 %** — ambos son **palabras del dominio**, no siglas
genéricas prestadas.

**La receta:**
1. Antes de meter una sigla en un vocabulario, **sondearla desnuda** (una petición) y mirar la primera página.
2. **Poda medida, no intuida:** quitar los 8 términos de arriba baja las admisiones de **242 → 114** sobre las
   420 (**128 falsas admisiones menos**) **con coste 0 en recuperación** (38 → 38 positivos recuperados).
3. Conservar la sigla sólo si la capa la **ancla** con contexto (`otp graph` sí, `otp` no — y nótese que
   `otp graph` ya existe en la misma capa, así que el `otp` desnudo no aportaba nada).
4. 🔴 **La trampa de medición:** si eliges las agujas de prueba entre los términos del vocabulario, estás
   midiendo el vocabulario y no el dominio. En esta pasada **13 de las 14 agujas eran términos del
   vocabulario**, y eso no se supo hasta leer `CAPAS`. **Léase el vocabulario ANTES de elegir las agujas.**

## Patrón 178 — Para saber si una predicción se selló antes, pregunta por el COMMIT que introdujo el fichero, no por el MENSAJE

**Caso medido (pasada 111):** la pasada 110 buscó commits de sello con un patrón sobre el **mensaje** y halló
*«7 de 9»*, concluyendo que la 103 y la 106 quizá no se habían sellado. Medido aquí:

- un patrón **ensanchado** halla **31** sellos donde el patrón estrecho de la 110, re-ejecutado, halla **1**;
- **la 103 y la 106 SÍ se sellaron** — en **inglés** (`seal:` en vez de `sello:`), igual que la 95;
- y el patrón ensanchado **seguía fallando** en la 96, cuyo mensaje es `pasada 96: SELLO -- ...`, con el
  sustantivo en medio;
- **la pregunta sin patrón** —*¿qué commit introdujo `compose/predictions_pasadaN.md`?*— responde **60 de 60**.

**Y lo que aparece sólo al hacer la pregunta correcta:** de los 60 sobres, **28 viajaron EN EL MISMO COMMIT
que los ocho ficheros de contenido que predicen** (pasadas 52–80). **Un sello que no precede no es un sello.**
La disciplina del commit propio empieza en la **pasada 77** y es continua desde la 81.

**La receta:**
1. Auditar la procedencia por **`git log --diff-filter=A -- <ruta>`**, nunca por el texto del mensaje.
2. Comprobar además que ese commit **no toca ningún fichero de contenido**: es la propiedad que hace auditable
   el sello, y es binaria.
3. Cuando un patrón sobre texto libre devuelva «pocos», sospechar del patrón antes que del mundo
   (`110-D6` dicho dos veces ya: **la segunda vez fue con el patrón ya ensanchado**).
"""
texto2 = (texto if texto.endswith("\n") else texto + "\n") + BLOQUE.lstrip("\n")
open(RUTA, "w", encoding="utf-8").write(texto2)
nuevos = [int(m.group(1)) for m in re.finditer(r'^## Patrón (\d+)', texto2, re.M)]
print(f"=== patrones tras la insercion: {min(nuevos)}..{max(nuevos)}  (+{max(nuevos)-ultimo})")
print(f"=== {len(texto.splitlines())} -> {len(texto2.splitlines())} lineas")
