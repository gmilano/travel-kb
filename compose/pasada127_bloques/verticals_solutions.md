
---

## Pasada 127 (2026-12-30) — la plataforma insignia de este vertical sí concede, y la pasada anterior casi publica lo contrario

### ✅ `Qloapps/QloApps` — OSL-3.0, y la celda publicada estaba BIEN

[`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) (PMS y motor de reserva hotelera sobre
PrestaShop) publica `LICENSE.md` de **10.365 B: la Open Software License v3.0 íntegra**, cuyo
artículo 1 otorga expresamente — *«Licensor **grants** You a worldwide, royalty-free,
non-exclusive, sublicensable license»*.

🔴 **Y la regla del verbo que esta KB mandó implementar la declaró NO CONCEDE** (`127-D1`),
porque el patrón exigía *«Licensor **hereby** grants»* y **la OSL no escribe «hereby»**. La celda
de `verticals/solutions.md` **no se cambia**: estaba bien antes y sigue bien. **Lo que falló fue
el instrumento nuevo, sobre la primera plataforma vertical que tocó.** ⇒ `Patrón 246`.

🔑 **Dos pasadas, dos errores de signo contrario sobre plataformas insignia de este vertical:** la
126 estuvo a una minúscula de publicar `Apache-2.0` sobre la `LGPL-3.0` de `openrouteservice`
(**permisivo**); la 127 negó la `OSL-3.0` de `QloApps` (**restrictivo**). **Ninguno de los dos lo
habría detectado un test de que «el instrumento corre sin error»: los dos corrieron limpios.**

### ⚠️ `opentripplanner/OpenTripPlanner` — LGPL de verdad, y un fichero que no lo demuestra

OTP publica en `dev-2.x` un `LICENSE` de **2.195 B** que es la **cabecera de aviso que la FSF
prescribe** (*«This program is free software: you can redistribute it and/or modify it under the
terms of the GNU Lesser General Public License»*) y **no incluye el texto de la licencia**.

Para un estudio: **OTP es LGPL-3.0-or-later y eso no está en duda.** Lo que esta pasada mide es
que **la fila no se puede verificar leyendo un único fichero**, porque el proyecto declara por
referencia. **Se mantiene la celda y se anota el canal** — exactamente al revés que con un
`NOTICE` de Apache, que también remite pero **sobre un repositorio cuyo `LICENSE` sí trae el
texto**. 🔑 **Remitir no es lo mismo cuando no hay nada más a lo que remitir.**

### Atribución de DATOS en las plataformas: el entregable que falta

Ninguna de las plataformas verticales de este fichero (`QloApps`, `hoteldruid`, `Kamra PMS`,
`open-hotel-pms`, `OpenKos`, `condo`) trae fichero de atribución de datos — **no empaquetan
cartografía**. Las que sí la traen son las de **plano terrestre** (`TREK`, `openflights`), y esas
están en `repos/foundations.md`.

⇒ **Para un engagement hotelero puro, el inventario de licencias de código basta. En cuanto entra
un mapa, un itinerario o un cálculo de ruta, hacen falta DOS inventarios.** Ver
`Receta P127-1`.

> **Serie de ruido #67** — ver `agents/trending.md`.
