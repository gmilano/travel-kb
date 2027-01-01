#!/usr/bin/env python3
"""179-P3 -- re-lectura CORRECTA de los manifiestos (el sed de barre179.sh dejaba artefactos
JSON/TOML: 'Apache-2.0"}', 'MIT" }', 'LICENSE"}'). Se vuelve a pedir el fichero y se parsea."""
import json,subprocess,sys
try: import tomllib
except ImportError: tomllib=None
CAS=[("CMSgov/hpt-validator","main","package.json"),
     ("CMSgov/hpt-validator-cli","main","package.json"),
     ("DoubleH10/zatca-mcp","main","pyproject.toml"),
     ("Hsuant/LifeLens","main","pyproject.toml"),
     ("MagcDEV/indec-mcp","main","pyproject.toml"),
     ("Matdata-eu/slides-telematics-xsd-source-issues","main","package.json"),
     ("Quittio/quittio","master","composer.json"),
     ("ZhenyuanPAN822/medbill-remedy-workbench","main","pyproject.toml"),
     ("abenassi/argentina-data-mcp","master","package.json")]
print(f"{'slug':48s} {'fich':15s} {'bytes':>7s}  declaracion")
print('-'*115)
for slug,br,f in CAS:
    url=f"https://raw.githubusercontent.com/{slug}/{br}/{f}"
    r=subprocess.run(['curl','-s','--max-time','20',url],capture_output=True)
    body=r.stdout; n=len(body)
    txt=body.decode('utf-8',errors='replace')
    val=None; tipo='?'
    if f.endswith('.json'):
        try:
            d=json.loads(txt); v=d.get('license') or d.get('licenses')
            val=v if isinstance(v,str) else json.dumps(v); tipo='cadena SPDX' if isinstance(v,str) else 'objeto'
        except Exception as e: val=f'[JSON ilegible: {e}]'
    else:
        if tomllib:
            try:
                d=tomllib.loads(txt); v=(d.get('project') or {}).get('license') or (d.get('tool',{}).get('poetry') or {}).get('license')
                if isinstance(v,dict):
                    val=json.dumps(v); tipo='PUNTERO a fichero' if 'file' in v else 'objeto texto'
                elif isinstance(v,str): val=v; tipo='cadena SPDX'
                else: val='[sin campo license]'
            except Exception as e: val=f'[TOML ilegible: {e}]'
    print(f"{slug:48s} {f:15s} {n:7d}  {tipo:18s} {val}")
