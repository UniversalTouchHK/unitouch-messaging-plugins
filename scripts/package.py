#!/usr/bin/env python3
"""Build preview archives for the CPaaS agent integrations."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = "skills/cpass/SKILL.md"
PACKAGES = {
    "skill": {"cpass/SKILL.md": SKILL},
    "claude": {
        ".claude-plugin/plugin.json": ".claude-plugin/plugin.json",
        ".mcp.json": ".mcp.json",
        "README.md": "README.md",
        SKILL: SKILL,
    },
    "openai": {
        "plugin.json": "adapters/openai/plugin.json",
        "mcp.json": "adapters/openai/mcp.json",
        "assets/icon.png": "assets/icon.png",
        SKILL: SKILL,
    },
    "workbuddy": {
        "connector-meta.json": "adapters/workbuddy/connector-meta.json",
        "mcp.json": "adapters/workbuddy/mcp.json",
        "icon.png": "assets/icon.png",
        SKILL: SKILL,
    },
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist", help="output directory")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for platform, files in PACKAGES.items():
        archive = args.out / f"cpass-{platform}-preview.zip"
        with ZipFile(archive, "w") as bundle:
            for name, source in files.items():
                entry = ZipInfo(name)
                bundle.writestr(entry, (ROOT / source).read_bytes(), compress_type=ZIP_DEFLATED)
        print(archive)


if __name__ == "__main__":
    main()
