# Marcador — pasada 148 (`travel`) — 2026-12-31

**Sobre sellado:** `cd44573`, commiteado **antes** de la primera búsqueda y de la primera sonda de datos.
**Comprobación de no-anotación:** `git diff cd44573 -- compose/predictions_pasada148.md` → **vacío**,
verificado antes y después del commit de contenido (`c6745c1`).

## Resultado: **3 ACIERTO — 3 REFUTADA**

🔑 **Y es un pase mejor que el 6-de-6 de la 143.** Las dos refutaciones enseñaron más que los tres
aciertos, y lo más caro de la pasada —**cuatro modos de fallo de un mismo lector de licencias**— no salió
de ningún veredicto: salió de **leer las filas que los veredictos dejaban pasar**.

| cota | bar sellado | medido | veredicto |
|---|---|---|---|
| **`148-P1`** | tasa de concesión en ≥ 150 de los 326, ACIERTO en **[10 %, 20 %]** | **25 de 200 = 12,5 %** (26 sirven fichero = 13,0 %) | ✅ **ACIERTO** |
| **`148-P2`** | `updated` ≥ **24/30** en dominio **Y** diferencia contra `stars` ≥ **10** puntos | **30/30 y 30/30 — diferencia 0** | ❌ **REFUTADA** |
| **`148-P3`** | ≥ **4 de 8** países con asistente nacional **reportado** | **6 de 8** (+1 parcial, +1 no encontrado) | ✅ **ACIERTO** |
| **`148-P4`** | fracción de bloques con palabra de conformidad **sin régimen** ≥ **40 %** | **15 de 72 = 20,8 %** | ❌ **REFUTADA** |
| **`148-P5`** | las 4 consultas regionales devuelven **0** slugs nuevos de `github.com` | **0** | ✅ **ACIERTO** |
| **`148-P6`** | las 4 consultas globales devuelven **≥ 1** repositorio **nuevo** con concesión | **0 nuevos** (todos ya publicados, tres desde la pasada 87) | ❌ **REFUTADA** |

## Controles, los tres de `148-P1` y los dos añadidos

| control | exigido en el sobre | resultado |
|---|---|---|
| positivo `caiofelipe04/Roteiro-de-Viagem` | debe dar concesión | ✅ **GRANT**, `LICENSE`, 1.082 B, MIT |
| negativo `inventado/no-existe-9999` | 404 en las 10 grafías | ✅ **404 en 10 de 10** |
| negativo-con-positivo-al-lado `ticiacruzcosta/planejador-viagem` | debe seguir sin concesión | ✅ **sin concesión** al 2026-12-31 |
| control de novedad `zzz-no-existe-jamas-9999/xyz` | `grep -rlF` debe dar 0 ficheros | ✅ **0** — y es el que **me corrigió a mí** (`148-D6`) |
| control de `148-P4` | el bloque que nombra los cuatro regímenes debe salir **CON** régimen | ✅ `Patrón 16`–`Patrón 21` salieron **CON** |

🔑 **`89-D2` de `retail` respetado:** ninguna aserción negativa se leyó sin un positivo al lado.

## Lo que cada refutación dejó, que es donde está el valor

- **`148-P2`** → el sesgo de `stars` **no es de dominio, es de RECENCIA**: techo de **4★** sobre 265
  repositorios, y el lote por `stars` trae 2015–2025 mientras el de `updated` trae **todo diciembre de
  2026**. **El hallazgo de la 147 no se exporta como «`stars` borra LATAM» sino como «`stars` no
  significa nada donde nadie tiene estrellas»** — más general y verificable en las otras once industrias
  con 2 consultas (nominación 2 de la 149).
- **`148-P4`** → la deuda de conformidad era **menos de la mitad** de lo que la nominación suponía
  (**57 de 72** bloques **sí** nombran régimen). Y al leer los 15 restantes, **al menos 3 son lo
  CONTRARIO del defecto buscado**: `Patrón 43` dice *«se vende el expediente, **no** la conformidad»* y
  `Patrón 60` *«**no** se vende cumplimiento con el estándar de la OMS»*. **El bar contó la PALABRA; la
  pregunta era por la PROMESA.**
- **`148-P6`** → **cuarta pasada de doble cero y la primera por REDUNDANCIA**: el canal obligado no está
  vacío, está **agotado**. ⇒ `Patrón 328` y el pedido (b) de la nominación 9.

## 🔴 Y el acierto que vale menos de lo que parece

**`148-P1` acertó, pero `148-D1` dice que su hermano `148-P2` no podía fallar en el eje que nombraba**: el
léxico de dominio contenía `viaj` y la consulta era `itinerario de viaje`. **Se declara en vez de
cobrarse el 30/30 como señal.** Disciplina de `Patrón 301`, aplicada contra mi propio sello.

## Defectos declarados: **ocho**, y el sexto fui yo

`148-D1` léxico de dominio con la palabra de su consulta · `148-D2` `grep` sin frontera: `PERMITTED`
contiene `MIT` ⇒ CC-BY-3.0 filada **MIT**, **dirección permisiva** · `148-D3` vocabulario de abreviaturas
contra la GPL-2.0, que contiene `GPL` **0 veces** y `proprietary` **2** hablando de su enemigo ⇒ filada
**«Proprietary»**, **dirección restrictiva** · `148-D4` `PolyForm` ausente del vocabulario sellado ⇒ la
licencia que más prohíbe salió «sin familia» · `148-D5` la primera concesión **no inglesa** de esta KB
salió `NO_FAMILY` y **refuta la regla de la 140** · **`148-D6` leí un recuento correcto y lo di por
implausible; el control negativo demostró que el instrumento tenía razón y yo no** · `148-D7` 8 de 10
grafías pagaron cero (~1.600 sondas) y **aun así no se podan** · `148-D8` un script se escribió y **nunca
se encadenó su ejecución**; lo delató la ausencia del artefacto, no un error.

## Presupuesto de esta pasada

**≈ 2.360 sondas** (1.770 de `148-P1` exactas · 505 del lote castellano con `main`+`master` · ~85 de
controles, re-lecturas del lector v2 y candidatos globales), **8 consultas obligadas** (4 globales en modo
estándar, **4 regionales en modo extendido a propósito**) + **8 consultas de `148-P3`**,
**0 sondas de rama** (`default_branch` viene en la respuesta de la API, `Patrón 320`),
**0 red** en `148-P4` y en el cruce API-contra-bytes.

## Fe de erratas de esta pasada, por si la 149 la hereda

**Ninguna cifra publicada se derivó dividiendo objetos distintos** (`Patrón 315`). **Las dos cifras
contradictorias del mismo medio sobre República Dominicana (43 % y 27 %) se publican las dos y no se usa
ninguna.** **Ninguna referencia nueva va en forma `fichero:línea`** (`Patrón 319`): todas van como
**slug + contenido**. **Todas las celdas de ausencia llevan fecha de lectura 2026-12-31**
(`Receta P142-2`).
