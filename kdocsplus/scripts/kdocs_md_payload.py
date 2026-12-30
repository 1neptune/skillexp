#!/usr/bin/env python3
"""Generate kdocs-cli create-file-with-content payload JSON from Markdown files."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_SCRIPT_DIR = str(Path(__file__).resolve().parent)
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

import kdocs_template_support


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a kdocs-cli create-file-with-content payload JSON file."
    )
    parser.add_argument("--title", required=True, help="Cloud document title")
    parser.add_argument("--file", dest="source", required=True, help="Local Markdown file")
    parser.add_argument("--out", required=True, help="Output payload JSON path")
    parser.add_argument("--extension", default="md", help="File extension (default: md)")
    args = parser.parse_args(argv)
    source = Path(args.source)
    content = source.read_text(encoding="utf-8")
    payload = kdocs_template_support.build_payload(args.title, content, args.extension)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
