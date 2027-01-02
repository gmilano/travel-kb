#!/usr/bin/env python3
"""Extrae el campo de licencia de un manifiesto, y distingue GRANT de PUNTERO (Patron 425)."""
import sys, re
f = sys.argv[1]; t = sys.stdin.read()
v = ''
if f.startswith('pom.xml'):
    m = re.search(r'<licenses>(.*?)</licenses>', t, re.S | re.I)
    if m:
        nm = re.search(r'<name>\s*([^<]+?)\s*</name>', m.group(1), re.I)
        if nm: v = nm.group(1)
elif f.startswith('build.gradle'):
    m = re.search(r'(?:licence|license)\s*[=:]\s*[\'"]([^\'"]+)[\'"]', t, re.I)
    if m: v = m.group(1)
elif f.startswith('pubspec'):
    m = re.search(r'^\s*license\s*:\s*(.+)$', t, re.I | re.M)
    if m: v = m.group(1).strip().strip('"\'')
elif f == 'go.mod':
    m = re.search(r'^//\s*(?:SPDX-License-Identifier|[Ll]icense)\s*:?\s*(.+)$', t, re.M)
    if m: v = m.group(1).strip()
v = re.sub(r'\s+', ' ', v).strip()
if v and re.fullmatch(r'(?i)(see )?(the )?[A-Z.\-/]*LICEN[CS]E(\.\w+)?( file)?', v):
    v = 'PUNTERO:' + v
print(v[:120])
