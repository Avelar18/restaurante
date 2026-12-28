#!/usr/bin/env python3
"""Restaura os previews PNG a partir dos arquivos .b64 em previews/."""
import base64
from pathlib import Path

base = Path(__file__).resolve().parent.parent / "previews"
for b64_file in sorted(base.glob("*.png.b64")):
    target = base / b64_file.name[: -len(".b64")]
    target.write_bytes(base64.b64decode(b64_file.read_text()))
    print(f"{b64_file.name} -> {target.name} ({target.stat().st_size} bytes)")
