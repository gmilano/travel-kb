
## Pasada 147 (2026-12-31) — La aguja lusófona aguanta al doble de N (**28 de 30** en dominio), y la misma medición dice que **17 de 20 no se pueden usar**: la población existe, está en dominio y está SIN CONCESIÓN

> **Censo de ruido #87.** Cabeza nueva: **`#87`**, por **continuidad con la 146 (`#86`)**. **No** desde el
> máximo del fichero (`#245`, numeración ABANDONADA de las pasadas 76–77) **ni** desde el campo de flota
> de `rotation.json` (que sigue diciendo `23`, **63 ids por debajo**). Convención de `travel`
> re-confirmada (`139-D1`): **ids por PASADA, repetidos en cada fichero que la pasada toca.**

**`147-P1` ACIERTO en las DOS lecturas.** `146-G1` midió la aguja `roteiro de viagem` con **15
observaciones** y concluyó *«el filtro de `stars`, no la aguja, es lo que llevaba cuatro pasadas borrando
LATAM»*. Esta pasada la sometió a **30**, enumerando **por `updated`, no por `stars`**:

| lectura | en dominio | bar sellado |
|---|---|---|
| **ESTRICTA** (el repositorio ES de travel) | **28 de 30** (93,3 %) | ≥ 25 ✅ |
| **INCLUSIVA** (+ capacidad de travel dentro de un repo que no lo es) | **29 de 30** (96,7 %) | ≥ 25 ✅ |

🔑 **Las dos lecturas se fijaron antes de contar y se publican juntas**, precisamente para que el acierto
no dependa de una criba elegida después de ver el dato (`146-D5`, `retail 89-D5`). **Aguanta por las dos.**

**La única colisión real de la aguja en 30 items** es `PedroZef/agente-financeiro-com-MCP` — un chat de
inteligencia financiera, sin ninguna capacidad de viaje. **Una colisión de 30 es una tasa de ruido del
3,3 %**, contra las dos colisiones *sistemáticas* que la 145 midió para `viagem` a secas
(**`viagem no tempo`** y **`A Viagem de Chihiro`**). **La aguja larga no sólo acierta más: falla distinto.**

### 🔴 Y el dato que cambia el valor de todo lo anterior: `147-P2` REFUTADA en **3 de 20**

El bar pedía **≥ 10 de 20** con concesión **leída en bytes**. Salieron **3**, con **14 grafías barridas
por repo** sobre la **rama resuelta**:

| agente / repo | concesión | grafía y bytes | ★ | qué es |
|---|---|---|---|---|
| [`caiofelipe04/Roteiro-de-Viagem`](https://github.com/caiofelipe04/Roteiro-de-Viagem) | **MIT** (frase canónica) | `LICENSE`, **1.082 B** | 0 | Planificador de viajes por Brasil: itinerario día a día, foto de ciudad y seguimiento de progreso |
| [`C12V/roteiro-viagem`](https://github.com/C12V/roteiro-viagem) | **MIT** (frase canónica) | `LICENSE`, **1.063 B** | 0 | Planificador **offline** PT-BR: itinerario diario, checklist de maleta por clima, presupuesto y guía |
| [`davigaborim/claude-skills-ptbr`](https://github.com/davigaborim/claude-skills-ptbr) | **MIT** (frase canónica) | `LICENSE`, **1.069 B** | 0 | **Skills de Claude Code en portugués**; una de las tres es `roteiro de viagem` |

**Los otros 17 no sirven NINGUNA de las 14 grafías.** No es un fallo de barrido: la **rama se resolvió
primero** (`Receta P146-1`) y el instrumento lleva **control positivo y negativo** (abajo).

🔑 **Familia resuelta por FRASE CANÓNICA, no por sigla** — nominación 6 de la 147, `Patrón 317`: las tres
traen *«Permission is hereby granted, free of charge»*. (Aquí la sigla **también** aparece, 2 veces por
fichero; el punto de `Patrón 317` es que **no se puede depender de ella**, y BSD lo demuestra.)

🔑 **En esta población el campo `license` de la API acertó 3 de 3.** Se dice porque `retail 89` lo midió
**equivocado en 2 de 11, las dos en dirección permisiva**: el campo no es de fiar **por construcción**,
y que aquí coincida es un dato, no una absolución.

### Dos repos más, verificados y publicados sin concesión que los cubra

Se publican porque son **reales y están en dominio**, con su ausencia de licencia **medida**, no supuesta:

| repo verificado y NUEVO en esta KB | resultado del sondeo de concesión | ★ | qué es |
|---|---|---|---|
| [`ticiacruzcosta/planejador-viagem`](https://github.com/ticiacruzcosta/planejador-viagem) | **ninguna en 14 grafías** (`main`) | 0 | Generador de itinerarios día a día con panel de presupuesto usando **Google Gemini** (salida estructurada) |
| [`ProjetoIntegrador-4Semestre/ViaJa`](https://github.com/ProjetoIntegrador-4Semestre/ViaJa) | **ninguna en 14 grafías** (`main`) | 0 | App móvil de turismo para planificación de viajes (proyecto integrador académico) |

🔴 **`ticiacruzcosta/planejador-viagem` es el caso caro: es el ÚNICO de los 30 que nombra un modelo
(Gemini, con salida estructurada) y no tiene concesión de ningún tipo.** Para un estudio es exactamente
el repositorio que daría ganas de partir de él y **exactamente el que no se puede tocar**.

### Verificación de existencia: `raw` + API, nunca el HTML

🔴 **`curl` contra `https://github.com/<slug>` devuelve `403` detrás de este proxy para los cinco repos
probados.** La existencia se verificó por `raw.githubusercontent.com` (README en 3 grafías → **200** en
los 4 probados) y por la propia respuesta de `search/repositories`. **Control negativo:
`inventado/no-existe-9999` → `404`.** ⇒ `Patrón 321`.

**Los 6 repos de esta sección son NUEVOS en esta KB** (`grep -rilF` sobre los ocho entregables → **0**
para los 6). **Ninguno cuenta para `147-P4`**: no vinieron del canal obligado, y mezclar las dos fuentes
sería exactamente el relleno que la obligación sellada prohíbe.
