"""Export the installed skill index from the catalog's single-line scalar fields."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "catalog.json"


def entry(path):
    start, header, _ = path.read_text(encoding="utf-8").split("---\n", 2)
    if start:
        raise ValueError(f"Missing front matter in {path}")
    fields = dict(line.split(": ", 1) for line in header.splitlines() if ": " in line)
    if fields["type"] != "Agent Skill" or fields["category"] != path.parent.name:
        raise ValueError(f"Unexpected type or category in {path}")
    clients = re.split(r",? and |, ", fields["available_in"])
    return {
        "name": fields["title"],
        "category": fields["category"],
        "description": json.loads(fields["description"]),
        "available_in": clients,
        "path": path.relative_to(ROOT).as_posix(),
        "resource": json.loads(fields["resource"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the export is stale")
    args = parser.parse_args()
    rows = [entry(p) for p in sorted(ROOT.glob("skills/*/*.md")) if p.name != "index.md"]
    if not rows or len({r["name"] for r in rows}) != len(rows):
        raise SystemExit("Empty catalog or duplicate skill name")
    data = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != data:
            raise SystemExit("Stale catalog.json. Run python3 scripts/export_catalog.py")
    else:
        OUTPUT.write_text(data, encoding="utf-8")
    print(f"{len(rows)} skills in {OUTPUT.name}")


if __name__ == "__main__":
    main()
