#!/usr/bin/env python3
"""Decode base64 payloads into binary models/posters. Used by GitHub Actions."""
from __future__ import annotations

import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAYLOADS = ROOT / "payloads"
MANIFEST = PAYLOADS / "manifest.json"


def main() -> None:
    if not MANIFEST.exists():
        print("No payloads/manifest.json; nothing to decode.")
        return
    items = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for item in items:
        src = PAYLOADS / item["payload"]
        dest = ROOT / item["dest"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = base64.b64decode(src.read_text(encoding="ascii"))
        expected = int(item["bytes"])
        if len(data) != expected:
            raise SystemExit(
                f"Size mismatch for {dest}: got {len(data)}, expected {expected}"
            )
        dest.write_bytes(data)
        print(f"wrote {dest} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
