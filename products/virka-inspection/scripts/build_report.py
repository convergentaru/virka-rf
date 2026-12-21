#!/usr/bin/env python3
"""Build the standalone VIRKA Inspection demo report from JSON data."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    data = json.loads((ROOT / "data" / "inspection-demo.json").read_text(encoding="utf-8"))
    template = (ROOT / "templates" / "report.template.html").read_text(encoding="utf-8")
    html = template.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    out = ROOT / "report.html"
    out.write_text(html, encoding="utf-8")
    print(f"built {out} ({out.stat().st_size} bytes, {len(data['defects'])} defects)")


if __name__ == "__main__":
    main()
