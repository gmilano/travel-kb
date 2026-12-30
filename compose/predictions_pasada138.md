# Sobre sellado — pasada 138 (`travel`)

**Sellado ANTES de la primera búsqueda de esta pasada.**
Este fichero **no se anota nunca**: el marcador va en
`compose/predictions_pasada138_scored.md`, en su propio commit, y la comprobación es
`git diff <este commit> -- compose/predictions_pasada138.md` = vacío.

Ids de esta pasada: **`138-Pn`** (cotas) · **`138-Dn`** (defectos) · **`138-Mn`** (medidas/higiene).
Obligaciones nuevas, si las hay, desde **`obligación 147`** (la máxima publicada es la **146**).

**Serie de ruido de esta pasada: `#78`**, publicada desde
`max(campo de flota 23, máximo local LEÍDO 77) + 1`. 🔴 **El campo `travel` de `rotation.json`
sigue diciendo 23 y el máximo local realmente publicado es 77: el campo va 54 ids por debajo,
VIGÉSIMA CUARTA pasada consecutiva.** Comprobado otra vez **antes** de publicar nada
(`obligación 124`, quinta medición): la forma que identifica la serie viva es
`Serie de ruido #NN`, no `ruido #NN`.

## Poblaciones enumeradas ANTES de sellar (denominadores, no resultados)

Contado con `compose/pasada138_censo.py`, **5 controles pasando (3 positivos, 2 negativos, y
ninguna negativa cuenta sola) antes de leer un dato del corpus**. Resultado en
`compose/pasada138_censo.json`. **Cero red.**

- **6 directorios**, **419 ficheros en disco**, **405 nombres distintos**.
- **221 prefijos** con forma `owner_repo__rama__fichero`; **9 nombres** con la convención ANTIGUA
  `owner_repo_FICHERO`; **216 slugs** en el mapa de ramas de la 137.
- 🔴 **`slug.lower()` colapsa 216 → 215, no 221 → 220.** La nominación 2 de la 137 escribió
  *«221 prefijos son 220 repositorios»*. **Los 221 prefijos y los 216 slugs resueltos son
  poblaciones distintas**, y el único par que colapsa (`OpenTripPlanner/OpenTripPlanner` contra
  `opentripplanner/OpenTripPlanner`) está en el mapa de 216. **Se corrige antes de usarlo.**
- **Los 65 mal archivados se reparten 34 / 31** exactamente como declaró la 137 (fantasma con
  hermano / única copia), y **los 34 fantasmas son byte-idénticos a su hermano: 0 divergentes**.
  🔑 **Las dos cosas quedan MEDIDAS AQUÍ, antes de sellar, y por eso NO son la cota** —
  `Patrón 276`: un bar que una respuesta ya conocida satisface se cumple sin medir nada.
- **25 de 216 repositorios (11,6 %) tienen por defecto algo que no es `main` ni `master`.**
  🔴 **`138-M1`: la nominación 3 de la 137 nombró 16, el mapa tiene 25.** La discrepancia se
  publica como hallazgo y se atribuye en la medición, no se da por explicada aquí
  (`obligación 126` corta en la respuesta, no en la pregunta).
- **Población de `138-P1`: los 11 cuerpos por DECLARACIÓN DE README son 8 REPOSITORIOS
  DISTINTOS** (`Y-66/Traveler`, `ZeroPass/dmrtd`, `andya901/generic-ota-hotel-api-service`,
  `drazen-citrus/tourist-guides-registry`, `komoot/photon`, `moizkamran/ExcursioX`,
  `noi-techpark/transmodel-api`, `yealexchen/flyai`). **Tres de ellos aportan dos cuerpos
  (`main`+`master`), que es la misma duplicación que mide `138-P2`.** Las «11 celdas» de la 137
  son **8 preguntas**, no 11.

## 🔴 `138-D1` — UN DEFECTO QUE IMPRIMIÓ UN CONTROL ANTES DE TOCAR NINGÚN DATO

Esta KB lleva varias pasadas escribiendo *«`curl -sI` da 403, usar
`curl -s -o /dev/null -w '%{http_code}'`»*. **Hoy `curl -sI` NO da 403: da `200`.**

```
$ curl -sI https://raw.githubusercontent.com/valhalla/valhalla/master/NO_SUCH_FILE_XYZ | head -1
HTTP/1.1 200 Connection Established      <- el CONNECT del proxy, no el recurso
$ curl -s -o /dev/null -w '%{http_code}' .../NO_SUCH_FILE_XYZ
404
```

🔑 **La primera línea de `curl -sI` a través de este proxy es la respuesta del CONNECT, y vale
`200` para un recurso que es `404`.** Un `curl -sI | head -1` **no falla: miente, y miente en la
dirección permisiva.** Se sella como defecto ya impreso, no como cota.

## Las seis cotas

| cota | qué se predice | bar FALSABLE |
|------|----------------|--------------|
| `138-P1` | de los **8 repositorios** cuya familia publicada descansa SÓLO en una mención de README, cuántos tienen **un fichero de concesión de verdad** en su rama por defecto REAL | **predicción numérica obligatoria, escrita aquí: 2 de 8.** ACIERTO si el medido cae en **[0, 4]**; **REFUTADA si ≥ 5**. Condiciones: **≥ 18 grafías** de nombre de concesión probadas por repositorio, la rama tomada de `pasada137_ramas.json` (`--symref`), y **toda celda publicada que cambie, nombrada con fichero y línea** |
| `138-P2` | de los **31 cuerpos «única copia mal nombrada»**, cuántos son **byte-idénticos** al mismo fichero traído de la rama por defecto REAL | **predicción numérica obligatoria: 28 de 31.** ACIERTO si el medido cae en **[24, 31]**; REFUTADA por debajo. 🔑 **Es la cota que decide si renombrar es seguro:** renombrar `__master__` a `__main__` **afirma** que el cuerpo es el de `main`, y eso **nunca se comprobó** — `Patrón 281` dice que el alias de `raw` devuelve 200 para una rama que no existe, así que el fetch original no prueba nada |
| `138-P3` | de los **25 repositorios** cuya rama por defecto no es `main` ni `master`, cuántos **cambian de familia** al leer la concesión de SU rama | **predicción numérica obligatoria: 2 de 25.** ACIERTO si el medido cae en **[1, 6]**; **REFUTADA en 0 y REFUTADA en ≥ 7**. 🔑 **El 0 refuta a propósito:** si ninguna cambia, la alarma de tres pasadas era ruido y hay que escribirlo así |
| `138-P4` | el **barrido de alcance partido**, con los articulados íntegros como fixtures NEGATIVAS (`Patrón 277`, nominación 4) | **las cuatro fixtures (MIT, Apache-2.0, LGPL-3.0, OSL-3.0 íntegras) dan 0 marcas** Y el recuento limpio se mantiene en **11 ± 2**. ACIERTO si ambas; REFUTADA si cualquiera falla. **Cero red** |
| `138-P5` | rendimiento del **canal de dominio oficial**, tercera medición | **≥ 5 normas citables NUEVAS** (no publicadas ya en `intel/market.md`) por el canal de dominio oficial restringido |
| `138-P6` | 🥇🥇🥇 **`obligación 128` / la ROTACIÓN, por primera vez FALSABLE** | **predicción: un `git push --dry-run` de un commit de rotación a `origin/main` de `gmilano/globant-kb` es ACEPTADO.** ACIERTO si el servidor lo acepta; **REFUTADA si lo rechaza**. Fundamento sellado: **todos los commits `rotation:` de `main` son commits de UN SOLO PADRE (no merges)** autorados por la misma identidad de curador, y la secuencia cubre gaming→legal→financial→healthcare→media→retail→travel. **🔴 Y el hecho que lo hace urgente, medido antes de sellar: NO EXISTE NI UN SOLO COMMIT `rotation:` DE `travel` EN TODA LA HISTORIA.** Siete pasadas, cero rotaciones. `--dry-run` **no escribe nada**: mide el permiso sin ejercerlo |

## Lo que esta pasada decide NO sellar, y por qué

1. 🔴 **LA SATURACIÓN REGIONAL.** `136-P6` y `137-M2` ya dieron 0 repos nuevos; es el octavo.
   `Patrón 276`: un bar que una respuesta ya conocida satisface no mide nada. **Las 8 consultas
   mandadas se corren igual —son obligatorias— y su cosecha se publica como `138-M2`.**
2. **EL REPARTO 34/31 Y LA BYTE-IDENTIDAD DE LOS 34**, por lo dicho arriba: medidos antes de
   sellar. La reparación se ejecuta y se publica como **`138-M3`**, sin puntuar.
3. **«Ampliar el vocabulario de familias»**: cerrado por `136-P1`. No se re-nomina sin fichero y
   línea nuevos.

## Controles comprometidos antes de medir

- **Ningún veredicto se lee** si los controles del instrumento no pasan enteros.
- **`138-P1`, `138-P2` y `138-P4` llevan control positivo Y negativo**, y el negativo **no cuenta
  solo** (`136-D1`, `135-D2`, y `89-D2` de `retail`: una negación sola puede pasar sin leer
  fichero alguno).
- **`138-P1`, `138-P2` y `138-P3` NO usan `curl -sI`** por `138-D1`: usan
  `curl -s -o /dev/null -w '%{http_code}'` y comparan bytes, no cabeceras.
- **Cero red** en `138-P4` y en la reparación `138-M3`: los cuerpos ya están en el corpus.
- **`138-P6` se mide con `--dry-run`**, que no escribe. **Esta sesión NO empuja a `main`**: su
  rama autorizada es `claude/ecstatic-mccarthy-og88ou`. El veredicto se publica para el dueño.
