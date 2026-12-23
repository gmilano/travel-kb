#!/usr/bin/env python3
r"""Invariante de licencia por SECCIÓN OPERATIVA — pasada 81 (travel).

🔴 NACE DE UNA REFUTACIÓN MEDIDA, NO DE UNA MEJORA ESPECULATIVA.

La obligación `80-L3` («la magnitud de una desviación adelanta su especie: pocas
palabras = variante de título; más de cien = texto añadido») queda **REFUTADA** por
el censo de esta pasada, y de forma ORDENADA, que es lo que la hace publicable:

  | fichero                 | desviación | especie real                               | ¿toca la concesión? |
  |-------------------------|-----------:|--------------------------------------------|---------------------|
  | `amadeus-travel-toolkit`|   1 palabra| hueco del APÉNDICE relleno (`[yyyy]`→`2026`)| **NO**              |
  | `tessio-verifier`       |  9 palabras| **TRES CLÁUSULAS OPERATIVAS ALTERADAS**     | **SÍ**              |
  | `eudi-srv-verifier-endp`|169 palabras| **APÉNDICE ENTERO SUPRIMIDO**               | **NO**              |

⇒ Las dos desviaciones que NO tocan la concesión son la MÁS PEQUEÑA y la MÁS
  GRANDE; la única que SÍ la toca está en medio. **En esta muestra la magnitud no
  es un predictor débil de la especie: está ANTICORRELACIONADA con la gravedad.**

El discriminador correcto no es CUÁNTO sino DÓNDE: en Apache-2.0 todo lo que va
del `APPENDIX:` hacia abajo son INSTRUCCIONES DE USO («How to apply the Apache
License to your work»), no términos. Los §§1–9 son los términos.

👉 Este instrumento parte el fichero en esa frontera y **digiere sólo la parte
   operativa**. Predicción falsable que el propio instrumento comprueba: los tres
   ficheros que sólo difieren en el apéndice deben COLAPSAR a un único digest, y
   `tessio-verifier` debe QUEDARSE SOLO. Si no colapsan, el instrumento no sirve.

Obligaciones que cumple y nombra:
  * `80-L4` (una constante es propiedad del par licencia×normalizador): se publica
    el normalizador JUNTO al número, siempre.
  * obligación 10 (léela igualmente): el instrumento NO sustituye la lectura; sólo
    dice DÓNDE mirar.
  * obligación 6 (insignia frente a bytes): aquí la insignia dice `Apache-2.0` de
    un fichero cuyos §§6, 8 y 9 están reescritos. **Primer contraejemplo en nueve
    pasadas**, y por eso el instrumento existe.
"""
from __future__ import annotations

import hashlib
import re
import sys

# 🔴 SEGUNDO DEFECTO DE LA MISMA ESPECIE, cazado por el control C7 que se añadió
# para el primero: estas fronteras estaban ancladas a PRINCIPIO DE LÍNEA
# (`^\s*...` con re.MULTILINE), de modo que un fichero reajustado a una sola línea
# no tenía frontera y el apéndice volvía a contar. **El mismo instrumento llevaba
# el fallo dos veces y en dos sitios distintos.** Se desanclan: las dos frases son
# distintivas y no aparecen en el articulado.
# Fórmulas de concesión con las que empieza el CUERPO de cada familia. Anclar
# aquí hace el digest independiente del encabezado y del nombre del titular.
ANCLAS_CUERPO = (
    "permission is hereby granted",                       # MIT / ISC
    "redistribution and use in source and binary forms",   # BSD-2 / BSD-3
    "terms and conditions for use reproduction and distribution",  # Apache-2.0
    "this european union public licence",                  # EUPL-1.2
)

FRONTERAS = (
    re.compile(r"APPENDIX:"),
    re.compile(r"END OF TERMS AND CONDITIONS"),
)


def parte_operativa(texto: str) -> str:
    """Devuelve sólo los términos: corta en la primera frontera que aparezca."""
    corte = len(texto)
    for fr in FRONTERAS:
        m = fr.search(texto)
        if m:
            corte = min(corte, m.start())
    return texto[:corte]


def normaliza(texto: str) -> str:
    """Minúsculas, sin línea de copyright, sin markdown, espacios colapsados.

    La línea de copyright se quita porque su longitud depende del NOMBRE del
    titular (medido: MIT crudo = 168/168/169 palabras en tres ficheros que sólo
    difieren en el titular). Quitarla es lo que convierte 'casi constante' en
    constante — y por `80-L4` la regla viaja junto al número.
    """
    t = texto.replace("\ufeff", "")
    t = re.sub(r"(?m)^\s{0,3}#{1,6}\s*", " ", t)      # cabeceras markdown
    t = re.sub(r"(?m)^\s{0,3}>\s?", " ", t)            # citas markdown
    t = re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()
    # 🔴 DEFECTO PROPIO CORREGIDO EN ESTA MISMA PASADA, no disimulado: la primera
    # versión quitaba la línea de copyright POR LÍNEAS (`^\s*copyright.*$`), de
    # modo que el digest dependía del AJUSTE DE LÍNEA del fichero. Medido: en
    # Apache §1 la frase «copyright notice that is included in or attached to the
    # work» sobrevivía o no según dónde cayera el salto de línea, y eso solo ya
    # separaba a `eudi-srv-verifier-endpoint` del grupo. Ahora se aplana PRIMERO y
    # se exige AÑO o hueco `yyyy` detrás de «copyright», que es lo que distingue
    # un AVISO de titularidad de una MENCIÓN de la palabra en el articulado.
    # 🔴 TERCER DEFECTO DE LA MISMA FAMILIA, y el más sutil: sobre el flujo ya
    # aplanado NO QUEDAN PUNTOS, así que un `[^.]{0,80}` detrás del año se comía
    # 80 CARACTERES DEL ARTICULADO, y cuántos se comía dependía de la LONGITUD DEL
    # NOMBRE DEL TITULAR. Medido: `mit_ru` y `mit_map` daban 153 palabras LAS DOS
    # y digests DISTINTOS — misma cifra, texto distinto, que es justo el modo de
    # fallo que un recuento solo no detecta.
    # Arreglo: no se persigue el nombre del titular. Se ANCLA EL CUERPO — todo lo
    # anterior a la primera fórmula de concesión conocida se descarta — y el
    # borrado de avisos interiores se acota a 6 TOKENS, no a 80 caracteres.
    for ancla in ANCLAS_CUERPO:
        i = t.find(ancla)
        if i != -1:
            t = t[i:]
            break
    t = re.sub(r"\bcopyright\s+(?:c\s+)?(?:\d{4}|yyyy)(?:\s+\S+){0,6}", " ", t)
    return re.sub(r"\s+", " ", t).strip()


# 🔴 CUARTO DEFECTO, Y DE LA FAMILIA `T256` DE `financial`: un cuerpo de ERROR
# entró en el corpus como si fuera una licencia. Medido: dos ficheros `mit_azure*`
# de 14 B que contenían «404: Not Found» **COLAPSARON AL MISMO DIGEST**, y el
# instrumento los presentó como dos licencias de acuerdo. Un digest que no
# distingue una licencia de una página de error no sirve para nada.
CUERPOS_DE_ERROR = ("404: not found", "not found", "400: invalid request",
                    "401: unauthorized", "403: forbidden", "<!doctype html")
MINIMO_PALABRAS = 50          # MIT, la más corta del censo, tiene 163 operativas


class NoEsUnaLicencia(ValueError):
    """El fichero existe y NO es una concesión: error HTTP, HTML o demasiado corto."""


def _rechaza_si_no_es_licencia(texto: str) -> None:
    plano = " ".join(texto.lower().split())
    for marca in CUERPOS_DE_ERROR:
        if plano.startswith(marca) or plano == marca.strip():
            raise NoEsUnaLicencia(f"cuerpo de error HTTP: {plano[:40]!r}")
    if len(texto.split()) < MINIMO_PALABRAS:
        raise NoEsUnaLicencia(f"demasiado corto: {len(texto.split())} palabras "
                              f"(< {MINIMO_PALABRAS})")


def huella(texto: str) -> tuple[str, int]:
    n = normaliza(parte_operativa(texto))
    return hashlib.sha256(n.encode()).hexdigest()[:12], len(n.split())


# --- controles: el instrumento debe FALLAR donde debe fallar -----------------
_APACHE_MIN = """
   1. Definitions. "License" shall mean the terms and conditions for use.
   2. Grant of Copyright License. Subject to the terms of this License, each
      Contributor hereby grants to You a perpetual, worldwide license.
   END OF TERMS AND CONDITIONS
   APPENDIX: How to apply the Apache License to your work.
      Copyright [yyyy] [name of copyright owner]
"""
_APACHE_APEND_DISTINTO = _APACHE_MIN.replace("[yyyy] [name of copyright owner]",
                                             "2026 Amadeus IT Group")
_APACHE_SIN_APEND = _APACHE_MIN.split("END OF TERMS")[0]
_APACHE_GRANT_ALTERADO = _APACHE_MIN.replace("perpetual, worldwide", "revocable, local")
_VACIO = "\n\n   \n"


def _controles() -> None:
    fallos: list[str] = []

    def chk(nombre: str, cond: bool) -> None:
        if not cond:
            fallos.append(nombre)

    base, nb = huella(_APACHE_MIN)
    # C1–C2 POSITIVOS: cambiar SÓLO el apéndice no debe mover el digest.
    chk("C1 apendice relleno colapsa", huella(_APACHE_APEND_DISTINTO)[0] == base)
    chk("C2 apendice suprimido colapsa", huella(_APACHE_SIN_APEND)[0] == base)
    # C3 NEGATIVO: alterar la CONCESIÓN debe mover el digest. Sin esto el
    # instrumento sería una máquina de pintarlo todo de verde.
    chk("C3 concesion alterada SE DETECTA", huella(_APACHE_GRANT_ALTERADO)[0] != base)
    # C4 NEGATIVO: un fichero vacío no puede compartir digest con una licencia.
    chk("C4 vacio NO colapsa", huella(_VACIO)[0] != base)
    # C5: la línea de copyright no debe contar como término.
    chk("C5 copyright ignorado",
        huella(_APACHE_MIN + "\nCopyright (c) 2026 Pangolin\n")[0] == base)
    # C6: el recuento no puede ser 0 (normalizador roto).
    chk("C6 recuento no nulo", nb > 10)
    # C7 🔴 EL CONTROL QUE LA PRIMERA VERSIÓN NO TENÍA Y QUE HABRÍA CAZADO SU
    # DEFECTO: reajustar las líneas no puede mover el digest.
    reajustado = " ".join(_APACHE_MIN.split())
    chk("C7 ajuste de linea NO mueve el digest", huella(reajustado)[0] == base)
    # C8: una MENCIÓN de la palabra copyright en el articulado debe SOBREVIVIR;
    # sólo el AVISO con año se quita. Sin esto, C5 volvería a ser line-wrap.
    chk("C8 mencion en articulado sobrevive",
        "copyright" in normaliza("a copyright notice that is attached to the work"))
    chk("C9 aviso con anio se quita",
        "pangolin" not in normaliza("Copyright (c) 2026 Pangolin Ltd."))
    # C10 🔴 EL CONTROL QUE CAZA EL TERCER DEFECTO: dos avisos con titulares de
    # LONGITUD DISTINTA sobre el MISMO cuerpo deben dar el MISMO digest.
    cuerpo = "Permission is hereby granted, free of charge, to any person obtaining a copy"
    chk("C10 longitud del titular NO mueve el digest",
        huella("MIT License\n\nCopyright (c) 2026 Ab\n\n" + cuerpo)[0]
        == huella("MIT License\n\nCopyright (c) 2026 A Very Long Foundation Name\n\n" + cuerpo)[0])
    # C11 NEGATIVO del anterior: cuerpos DISTINTOS no pueden colapsar.
    # C12 🔴 EL CONTROL QUE CAZA EL CUARTO DEFECTO: un 404 no es una licencia.
    for malo in ("404: Not Found", "Not Found", "<!DOCTYPE html><html></html>"):
        try:
            _rechaza_si_no_es_licencia(malo)
            fallos.append(f"C12 acepto un cuerpo de error: {malo!r}")
        except NoEsUnaLicencia:
            pass
    # C13 POSITIVO del anterior: una licencia de verdad NO puede ser rechazada.
    try:
        _rechaza_si_no_es_licencia(_APACHE_MIN * 3)
    except NoEsUnaLicencia as e:
        fallos.append(f"C13 rechazo una licencia real: {e}")
    chk("C11 cuerpos distintos NO colapsan",
        huella("MIT License\n\n" + cuerpo)[0]
        != huella("MIT License\n\n" + cuerpo.replace("free of charge", "for a fee"))[0])
    if fallos:
        for f in fallos:
            print("🔴 CONTROL FALLADO:", f)
        raise SystemExit(2)
    print(f"controles del instrumento: 13/13 OK (5 negativos) · base={base} ({nb} palabras)")


def main(rutas: list[str]) -> int:
    _controles()
    if not rutas:
        print("uso: pasada81_invariante_licencia.py <LICENSE>...")
        return 0
    print(f"\n{'fichero':<22} {'bytes':>7} {'pal.crudas':>10} {'pal.OPERATIVAS':>14}  digest")
    print("-" * 76)
    grupos: dict[str, list[str]] = {}
    for r in rutas:
        try:
            with open(r, encoding="utf-8", errors="replace") as fh:
                t = fh.read()
        except OSError as e:
            print(f"{r}: ILEGIBLE ({e})")
            continue
        nombre = r.rsplit("/", 1)[-1]
        try:
            _rechaza_si_no_es_licencia(t)
        except NoEsUnaLicencia as e:
            print(f"{nombre:<22} {len(t.encode()):>7} {len(t.split()):>10} "
                  f"{'—':>14}  🔴 NO ES UNA LICENCIA: {e}")
            continue
        h, n = huella(t)
        print(f"{nombre:<22} {len(t.encode()):>7} {len(t.split()):>10} {n:>14}  {h}")
        grupos.setdefault(h, []).append(nombre)
    print()
    for h, fs in sorted(grupos.items(), key=lambda kv: -len(kv[1])):
        marca = "✅ COLAPSAN" if len(fs) > 1 else "⚠️  SOLO"
        print(f"  {h}  {marca}  ({len(fs)})  {', '.join(sorted(fs))}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
