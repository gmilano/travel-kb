# Sobre sellado — pasada 199 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> HEAD -- compose/predictions_pasada199.md` = vacío.
> **Serie de ruido #519.**

Regla de sellado heredada (acumulada hasta la 198): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **auditar todo extremo antes del titular** (`184-D3`),
**comprobar con `ls` toda ruta declarada** (`184-D1`), **leer toda cifra de control corriendo el
instrumento viejo** (`185-D2`), **re-correr todo instrumento que cite `fichero:línea`** (`186-D3`),
**una cota nombra UN SOLO número medible que puede salir del lado malo** (`187-D7`, `192-D3`), **toda
sonda de red que alimente un recuento se REPITE** (`187-D3`), **la PRIMERA PIERNA es el DENOMINADOR**
(`Patrón 482`), **todo control negativo va con un POSITIVO en la MISMA corrida** (`189-D1`), **se puntúa
sobre disparos ADJUDICADOS A MANO** (`190-P1`), **todo patrón lleva frontera derecha** (`190-D1`),
**`pgrep -f` antes de cada barrido** (`191-D3`), **`</dev/null` en todo comando de red dentro de un
bucle** (`191-D4`), **`cd "$(git rev-parse --show-toplevel)"` en todo instrumento** (`191-D5`), **un
no-dato NO entra en un vocabulario de valores** (`191-P1`, `192-D2`), **el clasificador de la medida
final es el MISMO que el de la línea base, comparado LÍNEA A LÍNEA** (`192-D6`, `193-D5`), **el
intervalo no se mueve por costumbre** (`192-P1`), **`grep` la KB antes de escribir un defecto o un
hallazgo** (`193-D3`, `Patrón 508`), **toda cota de recuento declara la distribución por miembro**
(`193-D6`), **jamás re-correr un instrumento heredado sobre el `OUT` de su dueño** (`193-D7`), **no
consumir una salida sin `FIN` en su log** (`193-D8`), **todo des-duplicador lleva control positivo Y
negativo escritos a mano** (`194-D1`, `194-D4`), **auditar los dos extremos y todo `SIN ENTRADA`/`0`/
`ninguno` ANTES de leer el veredicto, también —sobre todo— cuando sale A FAVOR** (`Patrón 516`), **todo
filtro anti-ruido se ancla por los DOS lados** (`Patrón 517`), **una regla de pertenencia sellada se
prueba contra un POSITIVO antes de aplicarla al corpus** (`195-D1`), **toda cita `fichero:línea` se
verifica por CONTENIDO y, si el fichero PREPENDE, se ancla por TEXTO** (`Patrón 518`), **un control
positivo se ESCRIBE A MANO y jamás se toma del dato** (`196-D1`), **una sonda de presencia se redacta
con las palabras DEL FICHERO en ≥ 3 redacciones** (`Patrón 520`), **antes de usar una cifra heredada
como línea base, comprobar qué fracción de su POBLACIÓN representa** (`Patrón 522`), **un detector que
busca una PALABRA no mide un USO** (`Patrón 523`), **un control de monotonía sólo vale a DENOMINADOR
FIJO** (`197-D1`), **y las cuatro cláusulas que compró la 198:**
- **`Patrón 526`:** 🔴 **toda cota derivada de un porcentaje calcula el COMPLEMENTO antes de escribir
  las piernas y comprueba que cae dentro.** **Aplicado abajo, explícito, a `199-P2` y `199-P6`.**
- **`Patrón 527`:** 🔴 **todo rótulo de clasificación se prueba con *«¿puede salir FALSO para algún
  miembro?»*.** **Aplicado abajo a los tres rótulos de `199-P1`.**
- **`Patrón 528`:** 🔴 **el código de error de un canal entra en PROCEDENCIA, jamás en un vocabulario
  de VEREDICTOS.**
- **`Patrón 529`:** 🔴 **todo detector con compuerta publica LAS DOS precisiones.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

Commit medido: **`d4be769`** (`git ls-remote origin refs/heads/main` == `HEAD` local, verificado antes
de escribir esta línea).

- **Convenciones de `travel`, medidas EN CÓDIGO esta pasada y no heredadas de `retail`:** idioma
  **español**; unidad **`pasada NNN`** (198 cerrada y puntuada ⇒ ésta es la **199**); **los dos
  `trending.md` PREPENDEN** — ancla medida con `git show 14a374a --unified=0`: `agents/trending.md`
  línea **17**, `repos/trending.md` línea **16**, `README.md` línea **13**; **los otros seis APENDAN
  al EOF** (`agents/top.md` `@@ -13591,0 +13592,85 @@`); `compose/patterns.md` numera **`## Patrón
  NNN` en secuencia GLOBAL** (última medida: **529** ⇒ ésta abre en **530**); ids **`199-Pn` /
  `199-Dn` / `199-Gn`** (**no hay `-Fn` ni `-Rn` en `travel`**); `intel/market.md` lleva **cuatro
  `###` de región y NINGÚN `### Global`**; instrumentos en `compose/code/p199-*/`.
- **Serie de ruido:** el campo `travel` de `rotation.json` dice **23**; el **máximo local POR ETIQUETA**
  (`grep -rhoE 'Serie de ruido #[0-9]+'`) es **#518**, y se verificó **fichero a fichero** que la 198
  consumió **#511–#518 en orden de fichero**. **El campo está 495 ids POR DEBAJO del máximo real: leerlo
  a secas habría re-emitido 495 ids ya en uso.** Se publica **#519–#526**. 🔴 **Decimocuarta pasada que
  la trampa se evita por no leer el campo a secas** (`144-D6`); y se mantiene el aviso de la 198 de que
  **el recuento por token desnudo está CONTAMINADO** (`#526 (1/10)` en `agents/trending.md` es una fecha
  del BSI, no un id) — por eso se cuenta **por etiqueta**, no por `#\d+`.
- 🔴 **LA NOMINACIÓN 2 DE LA 198 DICE `110` Y EL INSTRUMENTO DICE `112`.** Re-corrido `soporte198.py`
  **sobre salida propia** (`193-D7`: jamás sobre el `OUT` de su dueño) a
  `compose/code/p199-citas/soporte199_linea_base.log`: **APENDA = 439 SOPORTADA / 112 NO_SOPORTADA /
  309 NO_EVALUABLE / 551 evaluables / 20,3 %**, reproducido **exacto**. **La cota se juega sobre 112,
  que es lo que mide el instrumento, no sobre el 110 de la prosa.**
- **Población de `199-P1`, medida y congelada** en `compose/code/p199-redirige/poblacion199.py`
  (cero red): de **103** slugs con negación de NOMBRE tras la guarda anti-`89-D7`, **5 son controles
  INVENTADOS por pasadas anteriores** (`zzz-noexiste/control-inventado-88`, `qqzzyx/no-existe-161`,
  `thisrepo/doesnotexist-control-xyz`, `szabadkaiadam/zzz-no-such-repo-8812`, `acme/repo`) y quedan
  **18 con ≥ 2 loci, que cubren 83 loci**. **`422` (R4) queda FUERA de la población a propósito: es la
  firma del ÍNDICE de búsqueda, no una negación del nombre** (firma de renombre, `89-P3` de `retail`).
- **`travel` NO tiene `Makefile` ni `.github/workflows/` ni `.kb-hooks/`** (`ls` de los tres → no
  existe, corrido antes de sellar). **Es la premisa de `199-P4` y está comprobada, no supuesta.**
- **Presupuesto de red declarado:** `199-P1` ≤ 40 sondas, `199-P3` ≤ 50 sondas, `199-P5` las 12
  consultas mandadas. **`199-P2`, `199-P4` y `199-P6`: CERO RED.**

## Las seis cotas

### `199-P1` — nominación 1 de la 198: ¿la clase «no existe» de esta KB está mal poblada?

**Instrumento:** `compose/code/p199-redirige/redirige199.sh`, `git ls-remote --symref` sobre los **18**
de la población congelada, **con control positivo y negativo ESCRITOS A MANO en la MISMA corrida**
(`189-D1`, `196-D1`), **`</dev/null`** (`191-D4`) y **`pgrep -f` antes** (`191-D3`).

**Rótulos, y la prueba de `Patrón 527` («¿puede salir FALSO para algún miembro?») al lado de cada uno:**
`REDIRIGE` (`--symref` devuelve un `ref:` bajo otro nombre) — **puede salir falso**: los que no
resuelven no lo dan. `NO_RESUELVE` (`rc != 0`) — **puede salir falso**: el control positivo no lo da.
`EXISTE` (`rc == 0` y el nombre pedido es el que vuelve) — **puede salir falso**: el control negativo no
lo da. 🔴 **Ninguno de los tres es cierto por construcción.**

> **COTA: ACIERTO si entre 1 y 5 de los 18 resultan `REDIRIGE`.**
> 🔴 **Perdible por abajo: `0`** ⇒ `flyai` es un caso único, la glosa se corrige en una línea y la clase
> no está mal poblada. 🔴 **Perdible por arriba: `> 5`** ⇒ la clase «no existe» está sistemáticamente
> mal poblada y hay que re-auditar los 83 loci.
> **Distribución por miembro declarada** (`193-D6`): se publica la tabla de los 18 con su rótulo.

### `199-P2` — nominación 2 de la 198: ¿qué SON las 112 citas que no se pudieron reparar?

**Instrumento:** `compose/code/p199-citas/causa199.py`. Clasifica las **112** `NO_SOPORTADA` de APENDA
por causa, **derivando el vocabulario del CÓDIGO de `repara198.py`** (no de los cuerpos), y **adjudica a
mano** (`190-P1`) una muestra antes de publicar el número (`Patrón 523`).

> **COTA: ACIERTO si entre 60 y 95 de las 112 caen en ≤ 3 causas, Y ninguna de esas 3 es un cajón
> residual.**
> 🔴 **Explícito por `89-P1` de `retail` y por `197-P1`: una taxonomía con clase residual garantiza la
> concentración y el falsador no puede disparar. Si hace falta un «otros», se puntúa EXCLUYÉNDOLO, y si
> al excluirlo la cifra cae por debajo de 60, la cota sale REFUTADA.**
> **`Patrón 526` aplicado:** el complemento de la pierna baja es **112 − 60 = 52 fuera de las 3 causas**
> y el de la alta **112 − 95 = 17**; los dos caen dentro de `[0,112]`. **La aritmética cierra.**
> **Cero red.**

### `199-P3` — nominación 3 de la 198: el arreglo latente de las 17 sondas sin recortar

**Instrumento:** `compose/code/p199-redirige/head199.sh` = `head198.sh` **con `| head -1` en las 17**,
re-sondeando **los mismos 22 pares** de `compose/code/p198-renombrados/head198.tsv`.

> **COTA: ACIERTO si los 22 pares devuelven veredicto IDÉNTICO al de `head198.tsv` (los 22
> `RENOMBRADO`), comparado LÍNEA A LÍNEA** (`192-D6`).
> 🔴 **Perdible: cualquier diferencia en cualquiera de los 22** ⇒ el arreglo cambió algo que no debía y
> hay que re-auditar el mapa de renombres. **Red: ≤ 50 sondas, una por slug, `</dev/null`.**

### `199-P4` — nominación 4 de la 198: un guardia que corra SIN QUE NADIE SE ACUERDE

**Premisa comprobada arriba con `ls`: no hay `Makefile`, ni `workflows`, ni hooks.** La 190, la 197 y la
198 dejaron guardias en el árbol **que nadie ejecuta**; repetir eso es repetir el fallo.

> **COTA: ACIERTO si (a) el guardia queda enganchado a un disparador que se ejecuta SIN que nadie lo
> invoque a mano, (b) una corrida EN LIMPIO del guardia reproduce desfase `0`, y (c) el guardia FALLA
> —no avisa: falla— cuando se le da un fichero con una cita rota escrita a mano.**
> 🔴 **Perdible, y es la pierna que importa: si acaba siendo otro fichero `.py` que hay que recordar, la
> cota sale REFUTADA aunque el fichero exista y aunque pase.** 🔴 **Límite que se declara ANTES de medir,
> no después: desde este entorno NO se puede observar una corrida de CI, así que (a) se puntúa sobre el
> enganche y (b)+(c) sobre la corrida local, y lo no observado se escribe como no observado.**
> **Cero red.**

### `199-P5` — el canal mandado, DÉCIMA pasada, y la comparativa global vs regional

**Las 12 consultas mandadas** (4 globales + 4 regionales × 4 regiones, año **calculado**, no escrito a
mano), contra el índice de repositorios de esta KB.

> **COTA (comparativa, `Patrón 443`): ACIERTO si las consultas GLOBALES y las REGIONALES rinden
> DISTINTO en repositorios nuevos verificados — es decir, si `|nuevos_global − nuevos_regional| ≥ 2`.**
> 🔴 **Perdible, y por los dos lados: si los dos canales rinden lo mismo (diferencia ≤ 1), la
> comparativa sale REFUTADA y `retail`-`89-P5` («regional saturado, global NO gastado») NO se replica
> en `travel`.** **Denominador primero** (`Patrón 482`): se publica **cuántos slugs devolvió cada canal**
> antes de cuántos eran nuevos. 🔴 **Padding con licencia verificada sigue siendo padding: un repo que
> no es `travel` NO entra en `agents/top.md` aunque la licencia se haya leído** (`retail`-`89-P5`).

### `199-P6` — ¿vale la pena ensanchar la ventana de reparación de ±5 a ±40?

`repara198.py` reparó **196** citas con ventana **±5** y dejó **112**. La pregunta que la 198 no hizo:
**¿están las 112 fuera por estar LEJOS, o por no estar?**

**Instrumento:** `compose/code/p199-citas/ventana199.py`, **en seco (`--ensayo`), sin reescribir nada**.

> **COTA: ACIERTO si ensanchar a ±40 encuentra el token para entre 10 y 45 de las 112.**
> 🔴 **Perdible por abajo: `< 10`** ⇒ las 112 **no** están lejos, están ausentes, y ensanchar es trabajo
> perdido — **lo cual es un resultado útil y descarta la vía.** 🔴 **Por arriba: `> 45`** ⇒ la ventana de
> la 198 estaba mal dimensionada y la cifra de 196 reparaciones se quedó corta por elección, no por dato.
> **`Patrón 526` aplicado:** complemento de la baja = **102**, de la alta = **67**, los dos en `[0,112]`.
> **Cero red.**

## Recuento de perdibles

**Seis cotas, seis perdibles por al menos un lado; `199-P1`, `199-P2`, `199-P5` y `199-P6` son
perdibles por LOS DOS.** Una comparativa explícita (`199-P5`) y una segunda de hecho (`199-P6`, ±5 vs
±40, mismo denominador 112). **Ninguna cota se juega sobre una métrica saturada** (`Patrón 522`): el
grupo PREPENDE, al 100 %, queda fuera de las seis.
