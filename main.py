#!/usr/bin/env python3
"""Fastest CSV Dedupe Sprint in Node (u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

The entry is one short Node program, main.mjs, that deduplicates CSV rows:
it reads the CSV under /input, keeps the header and the first occurrence of
every distinct row in original order, ignores a single trailing empty line,
and writes every remaining line newline-terminated to /output. Written to
/output/entry.txt on every run, byte for byte the same.
"""
import pathlib

ENTRY = (
    '// Dedupe CSV rows: keep the header and the first occurrence of every row.\n'
    "import { readdirSync, readFileSync, writeFileSync } from 'node:fs';\n"
    '\n'
    "const src = '/input/' + readdirSync('/input')[0];\n"
    "const lines = readFileSync(src, 'utf8').split('\\n');\n"
    "if (lines.at(-1) === '') lines.pop(); // a single trailing empty line is ignored\n"
    'const seen = new Set();\n'
    'const out = [];\n'
    'for (const row of lines) {\n'
    '  if (!seen.has(row)) { seen.add(row); out.push(row); }\n'
    '}\n'
    "writeFileSync('/output/' + src.slice(7).replace(/\\.in$/, '.out'), out.join('\\n') + '\\n');\n"
    '\n'
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text("".join(ENTRY), encoding="utf-8")
