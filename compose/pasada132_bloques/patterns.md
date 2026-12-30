
## Pasada 132 (2026-12-30) — patrones 265-268 y recetas P132-1..3

## Patrón 265 — Un corpus de textos CANÓNICOS no puede revelar un fallo que depende de cómo el copista parte las líneas

`concede()` buscaba `Redistribution and use in source and binary forms.{0,200}?are permitted`.
`BSD-2-Clause.txt` y `BSD-3-Clause.txt` de SPDX **casan con y sin `re.S`**. El `LICENSE` real de
`phpvms/phpvms` **sólo casa con `re.S`**, porque parte la línea en
*«forms, with or without⏎modification, are permitted»* — **81 caracteres, dentro de la ventana.**

🔑 **El fallo no está en la licencia ni en la ventana: está en que `.` no cruza el salto de línea, y
el ancho de línea es una decisión del que copia el texto, no del que lo escribe.** Un conjunto de
validación hecho de distribuciones canónicas es **estructuralmente ciego** a esta clase.

🔴 **Y el daño fue el veredicto INVERSO, no un hueco:** sin verbo, el patrón `NIEGA` de
*«All rights reserved»* —frase que **todo** BSD lleva en su cabecera— sí disparaba. **Un BSD
permisivo quedaba archivado como si no tuviera licencia.**

*Regla: todo patrón con `.{0,N}` entre dos palabras se prueba contra al menos un fichero REAL de esa
familia, no sólo contra su texto canónico. Y si la familia lleva «All rights reserved» en la
cabecera, la negación se prueba SIEMPRE junto al verbo, nunca sola.*

## Patrón 266 — El vocabulario de un vertical puede ser homónimo de otro dominio entero, y entonces las estrellas ordenan el ruido

| término de viaje | dominio homónimo | el repo más estrellado que devuelve |
|---|---|---|
| **airport** | proxys/VPN en chino («机场») | `everett7623/airport-recommendations-2026`, **2.131★** |
| **travel** | depuración *time-travel* | `NVlabs/TimeTravelContainer` |
| **hotel** | videojuegos | `Zexyen/Hotel-Luigi`, 264★ |
| **transit** | audio y astronomía | `transit-audio/transit`, 95★ |

🔑 **El repositorio más estrellado de todo el canal de esta pasada no tiene nada que ver con
aviación**, y encabeza la consulta obligada de «airline OR airport». **Ordenar por estrellas sin
filtro de dominio no produce un hallazgo débil: produce el ruido EN PRIMER LUGAR.**

*Regla: el filtro de dominio se aplica ANTES del orden por estrellas, y se aplica leyendo qué hace
el repositorio, no su nombre. Un repositorio con licencia verificada y dominio equivocado es
relleno.*

## Patrón 267 — Un corpus que contiene su propio conjunto de validación mide el instrumento contra sí mismo

Las 9 celdas `familia: None` incluían `text_BSD-3-Clause.txt` y `text_Unlicense.txt`: **dos de los
tres textos canónicos sobre los que la pasada anterior validó `familia_v5()`**. Medir *«el delta de
`v5` sobre el corpus»* con esas dos dentro habría dado **2 de 9 recuperadas** —una cifra con toda la
forma de un hallazgo— cuando lo único que dice es que el instrumento reconoce aquello contra lo que
se ajustó.

🔑 **El corpus había ingerido a `spdx/license-list-data` como si fuera un repositorio cualquiera, y
por eso sus textos de referencia son a la vez datos de prueba y datos de producción.**

*Regla: antes de medir un delta, se separa la población EN MUESTRA de la FUERA DE MUESTRA y se
publican las dos cifras. La de dentro es el control positivo —y debe pasar, o la medición es nula
(`131-D2`)—; la de fuera es el hallazgo.*

## Patrón 268 — Un límite de fuente atribuido al DOMINIO cuando es del CANAL desvía la medición en vez de bloquearla

Nueve pasadas de esta KB declararon *«los dominios oficiales de la UE no son alcanzables desde este
entorno»*. Medido: `WebFetch` a `bcn.cl`, `leychile.cl` → `ENOTFOUND`; **`WebSearch` con
`allowed_domains` sobre esos mismos dominios → devuelve su contenido.** Igual con
`digital-strategy.ec.europa.eu` y `eur-lex.europa.eu`.

🔑 **Un bloqueo real deja un hueco visible; un bloqueo mal atribuido deja una medición COMPLETA
hecha con la fuente equivocada.** La capa regulatoria europea de esta KB venía de prensa sectorial
durante nueve pasadas, con la fuente primaria disponible por otro canal todo el tiempo.

🔴 **Y la misma lógica aplica al tiempo, no sólo al canal:** la Ley 21.719 chilena estaba fechada
el 2026-12-01 y la Ley 21.855 la movió al 2027-10-15. **Las fuentes que «se contradecían» decían
cada una la verdad de su momento.**

*Regla: un límite de fuente se escribe nombrando el CANAL y la FECHA con que se midió, nunca el
dominio a secas. Y antes de heredar un bloqueo, se re-prueba con otro canal.*

---

### 🧪 Receta P132-1 — Divulgación de agencia para un agente de reserva (cumple HOY en EMEA)

**El requisito, literal de la guía del art. 50 de la Comisión:** un agente que reserva debe revelar
**(a)** que es IA y **(b)** **por cuenta de quién actúa**. Vigente desde **2026-08-02**; el
transitorio del marcado legible por máquina venció el **2026-12-02**.

```
[Agente de reserva]
   ├─ al abrir la conversación, en el PRIMER turno:
   │     «Soy un asistente automático. Reservo en nombre de <PRINCIPAL>.»
   │     └─ PRINCIPAL es un campo OBLIGATORIO, no una plantilla:
   │        {OTA | cadena hotelera | el propio viajero}
   ├─ capa MCP de inventario
   │     └─ huizhi2026new/huitravel-mcp  (MIT ✅ leída) — hotel y atracciones B2B
   │        🔴 repo de UN DÍA: léase como referencia de protocolo, no como dependencia
   ├─ motor de reserva propio
   │     └─ zainalshanan/thebookingkit   (MIT ✅ leída) — esquema + disponibilidad
   └─ registro de decisión  →  decidido_solo_por_maquina: bool
         └─ ESE booleano es lo que exigen Brasil (LGPD art. 20) y México
            (LFPDPPP art. 26 fr. II), y lo que India pedirá el 2027-05-13
```

🔑 **Una sola pieza cubre cuatro regímenes**: divulgación (UE, ya), consentimiento (India, 2027),
revisión y oposición (Brasil y México, ya). **En Norteamérica no es obligación legal y se vende
como confianza** frente al **55 %** de usuarios con malas recomendaciones.

### 🧪 Receta P132-2 — Verificar la licencia de un repo de viaje sin creerle a nadie

**Las cuatro fuentes que esta KB ha medido fallando, y el orden que sí funciona:**

```
1. ❌ NO: campo `license` de la API      → aserción de tercero; falló sobre MIT íntegro
                                           (NOASSERTION) y sobre un repo REUSE (null)
2. ❌ NO: badge del README               → `retail` 89: dice «Proprietary» sin fichero
3. ❌ NO: curl a github.com/<slug>       → `131-D2`: 403 para TODOS los slugs
4. ✅ SÍ: raw.githubusercontent.com, 15 grafías × 2 ramas
         LICENSE · LICENSE.md · LICENSE.txt · LICENCE(británico) · LICENCE.md
         LICENCE.txt · COPYING · COPYING.txt · LICENSE-MIT · license · license.md
         License · License.md · NOTICE · README.md
         └─ y LEER el cuerpo con compose/lector_concesion_v5.py
            ├─ ¿verbo de otorgamiento?   → CONCEDE   (con re.S: Patrón 265)
            ├─ ¿sólo puntero?            → NO concede (caso HL7: nombra CC0, no lo otorga)
            └─ ¿«All rights reserved» SIN verbo? → mirar el verbo ANTES de negar
5. ✅ existencia: git ls-remote --exit-code   (NO curl)
```

**Medido esta pasada: 11 candidatos, 7 conceden, 2 sin concesión tras 30 sondas, 1 BSD que el
lector leía al revés, 1 no-viaje descartado por dominio.**

### 🧪 Receta P132-3 — Capa geoespacial con `ODbL-1.0` leída de verdad

```
[Dato OSM — ODbL-1.0 ✅ ahora legible por el lector]
   │   🔴 share-alike DE BASE DE DATOS: la base derivada arrastra la obligación.
   │      Reconocerla NO la vuelve permisiva — dígase en el encargo.
   ├─ ruteo        → opentripplanner/OpenTripPlanner · motis-project/motis
   │                 🔴 NO planarnetwork/raptor (122★, SIN CONCESIÓN en 30 sondas)
   │                 🔴 NO planarnetwork/gb-transit (40★, SIN CONCESIÓN en 30 sondas)
   ├─ geocoding    → komoot/photon · valhalla/valhalla
   └─ visor        → asdfghj1237890/mini-macau (MIT ✅ leída, 647★)
```

🔑 **El punto de la receta es el aviso, no la lista:** las dos piezas que un equipo apurado tomaría
para la capa de ruteo —porque tienen 122★ y 40★ y resuelven justo eso— **no tienen licencia que
compatibilizar porque no tienen licencia.**
