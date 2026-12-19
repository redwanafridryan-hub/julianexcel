#!/usr/bin/env python3
import base64
from pathlib import Path

root = Path(__file__).resolve().parent
repo = root.parent
manifest = (root / 'manifest.txt').read_text().strip().splitlines()
for line in manifest:
    if not line.strip():
        continue
    dest, src = line.split('|')
    base = src.replace('.b64', '')
    parts_meta = root / f'{base}.parts'
    if parts_meta.exists():
        n = int(parts_meta.read_text().strip())
        chunks = []
        for i in range(n):
            chunks.append((root / f'{base}.part{i:02d}').read_text().strip())
        b64 = ''.join(chunks)
    else:
        b64 = (root / src).read_text().strip()
    data = base64.b64decode(b64)
    out = repo / dest
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    print('wrote', dest, len(data))
print('decode complete')
