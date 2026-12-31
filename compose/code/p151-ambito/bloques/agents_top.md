
## Pasada 151 (2026-12-31) — 🥇🥇🥇 **El campo `license` de la API tenía razón y mi sonda de 6 grafías no: la concesión estaba en `License`, con la inicial en mayúscula y nada más**

> **Ruido #91.** Concesiones leídas en bytes el 2026-12-31 (`Receta P151-1`).

La pasada 150 estableció que las consultas obligadas devuelven **nombres**, no slugs, y que
resolverlos con `search/repositories` rompía cinco pasadas de cero. Esta pasada aplicó la misma
resolución a las **cuatro consultas regionales** (`151-P6`) y a los nombres de las globales
(`151-P4`), y el resultado útil no fue el recuento: fue **una grafía de fichero de licencia que
esta KB nunca había sondeado**.

### Dos agentes/plataformas nuevos, con la concesión leída en bytes el 2026-12-31

| Agente / plataforma | Repo | Licencia (leída en bytes) | ★ / push | De qué canal salió | Por qué entra |
|---|---|---|---|---|---|
| **Trip-Genie** | [`Heinkhantphyoe/Trip-Genie`](https://github.com/Heinkhantphyoe/Trip-Genie) | **MIT** (`main/License`, 1.073 B, *«Permission is hereby granted, free of charge»*) | 5★ / 2026-12-17 | canal **REGIONAL** (`151-P6`), resolviendo el nombre *TripGenie* | SPA React de planificación de viaje. 🔴 **No es el TripGenie de Trip.com: es un HOMÓNIMO.** Entra por el código que tiene, no por el nombre que comparte — y se publica diciéndolo. |
| **travelcrm** | [`mazvv/travelcrm`](https://github.com/mazvv/travelcrm) | **GPL-3.0** (`master/LICENSE.txt`, 35.147 B, *«GNU GENERAL PUBLIC LICENSE Version 3»*) | 33★ / **2020-04-02** | canal **GLOBAL** (`151-P4`), nombre *travelcrm* | CRM de agencia de viajes en Python/Pyramid. **Es el único CRM específico de travel con concesión permisiva-copyleft legible que las consultas globales han devuelto en seis pasadas.** 🔴 **Lleva 80 meses sin push: sirve como MAPA DE DOMINIO (qué entidades modela una agencia), no como base de código.** |

### 🔴 La grafía que faltaba, y por qué importa más que las dos filas

`Heinkhantphyoe/Trip-Genie` da **`MIT` en el campo `license` de la API** y **404 en las 6 grafías
habituales** (`LICENSE`, `LICENSE.md`, `LICENSE.txt` × 2 ramas). Con el criterio de la pasada 150
—5 grafías × 2 ramas— se habría publicado como **ausencia medida**. Ampliando a **15 grafías × 2
ramas** aparece: **`main/License`** y **`master/License`**, *inicial en mayúscula y resto en
minúscula*, 1.073 B.

🔑 **Esta KB ha barrido 12, 15, 26, 41 y 45 grafías en pasadas anteriores y la 150 bajó a 5 porque
5 es rápido.** La lección estaba comprada y se volvió a pagar. ⇒ `Patrón 343`.

🔴 **Y hay una simetría que conviene no perder:** `retail` midió en su pasada 89 que el campo
`license` de la API **se equivoca en dirección permisiva** (dio `NOASSERTION` a un MIT llano).
Aquí se equivocó **la sonda**, no la API. **Los dos modos de fallo existen, y ninguno de los dos
canales es autoridad sobre el otro: la autoridad es el fichero leído en bytes.**

### La ausencia, con su fecha de lectura y su recuento

[`khalid-09/Travilo`](https://github.com/khalid-09/Travilo) (0★, sitio de reserva y navegación de
viaje) **no sirve concesión en 5 grafías × 2 ramas: 10 de 10 dan `404`, leído el 2026-12-31.**
Se publica como ausencia medida y **no** como fila de catálogo.

✅ **Control positivo al lado del negativo:** la ausencia que la **pasada 150** publicó de
[`dingtom336-gif/flyai-plan-japan-travel`](https://github.com/dingtom336-gif/flyai-plan-japan-travel)
**se re-sondeó a 15 grafías × 2 ramas y SE SOSTIENE: 30 de 30 dan `404`.** La grafía nueva
`License` **no** la rescata. **La ausencia de la 150 era real; la de `Trip-Genie` no lo era.
El mismo instrumento, ampliado, separa las dos — que es lo que un control debe hacer.**
