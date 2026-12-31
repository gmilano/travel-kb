
## Pasada 147 (2026-12-31) — El quinto canal de declaración **no aparece ni una vez** en 30 repositorios que esta KB publica como «sin concesión», y el instrumento que lo dice trae control positivo

> **Censo de ruido #87** (publicación canónica en `agents/trending.md`).

**`147-P3` REFUTADA en `0 de 30`.** La nominación 3 mandaba barrer `LICENSES/` + `REUSE.toml`
(`Patrón 316`, descubierto en la 146 sobre `KDE/itinerary`) **empezando por los repositorios que esta KB
publica como SIN CONCESIÓN**, que es donde un falso negativo cambia un veredicto.

### La población, contada con el comando que la produce (nominación 1 de la 147)

```
python3 -I compose/code/p147-lusofona/censo147.py > compose/code/p147-lusofona/censo147.json
```

| magnitud | valor |
|---|---|
| entregables leídos | **8 de 8** |
| líneas que afirman ausencia **y** traen slug | **428** |
| de ellas, fila de tabla | **411** |
| **slugs distintos en afirmación de ausencia** | **262** |
| muestra sellada, regla `sorted(slugs_ausencia)[::8][:30]` | **30** |

🔑 **Tres pasadas seguidas (144, 145, 146) perdieron su nominación estrella en el paso de población.**
Ésta publicó el recuento **antes** de proponer el bar y **la población sobrevivió a la criba**: las 262
y las 30 son las mismas antes y después. **Es la primera vez en cuatro pasadas que eso pasa.**

### El barrido, y por qué su cero es un cero

9 grafías selladas por repo (`REUSE.toml` · `.reuse/dep5` · `LICENSES/{MIT,Apache-2.0,BSD-3-Clause,
GPL-3.0-or-later,AGPL-3.0-or-later,CC0-1.0,CC-BY-4.0}.txt`), **270 sondas**, rama resuelta antes:

- **CONTROL POSITIVO** — el mismo instrumento, mismo código, sobre `KDE/itinerary@master`:
  **`HIT` con 4 grafías** (`REUSE.toml`, `LICENSES/Apache-2.0.txt`, `LICENSES/BSD-3-Clause.txt`,
  `LICENSES/CC0-1.0.txt`).
- **CONTROL NEGATIVO** — `LICENSES/NO-EXISTE-9999.txt` sobre ese mismo repo → **`404`**.

🔴 **Sin el control positivo este `0 de 30` habría sido indistinguible de `retail 89-D2`**, donde *tres
aserciones negativas pasaron mientras el instrumento no leía NINGÚN fichero*. ⇒ `Receta P147-2`.

### Lo que la refutación deja dicho, y se dijo en el sobre antes de medir

**`Patrón 316` es real pero IRRELEVANTE para la población de ausencia de `travel`.** El barrido de raíz
**no estaba perdiendo nada** en estos 30. El quinto canal es una práctica de **proyectos grandes y
gobernados** (KDE adopta REUSE porque audita licencias de miles de ficheros); la población de ausencia de
esta KB es lo contrario: repositorios pequeños que **no declaran nada en ninguna ruta**.

🔑 **`AUSENTE` y `NO-BUSCADO` vuelven a ser diagnósticos distintos, y esta vez el resultado es `AUSENTE`
de verdad** — es el mismo filo de `146-P2`, donde la clase «sin medir» no necesitaba auditoría sino
lectura, resuelto ahora en la dirección contraria: **aquí se leyó y no había nada.**

### La rama por defecto pagó otra vez: **10 de 30 viven en `master`**

`Receta P146-1` aplicada antes de barrer (`git ls-remote --symref`, **30 de 30 resueltas**):

| rama | repos |
|---|---|
| `main` | **20** |
| `master` | **10** |

🔴 **Un barrido que hubiera supuesto `main` habría devuelto 10 ceros falsos de 30 — un tercio de la
muestra — y cada uno habría parecido una ausencia.** Es la segunda pasada consecutiva en que esta receta
paga: la 146 encontró 4 ramas distintas en 6 de 26 repos.

### `Patrón 320`: en `search/repositories` la rama sale GRATIS

La 146 gastó **una sonda de rama por repositorio**. Medido esta pasada: **`gh api search/repositories`
devuelve `default_branch` en cada item**, así que para toda población enumerada por la API la resolución
de rama cuesta **cero sondas adicionales**. Sólo hace falta `ls-remote` cuando la población viene de los
ficheros de la KB (como los 30 de `147-P3`) y no de una consulta.
