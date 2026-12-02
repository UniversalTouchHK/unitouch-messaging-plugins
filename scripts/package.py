#!/usr/bin/env python3
"""Build preview archives for the CPaaS agent integrations."""

import argparse
import json
import re
from ipaddress import IPv6Address
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {
    "claude": {
        ".claude-plugin/plugin.json": ".claude-plugin/plugin.json",
        ".mcp.json": ".mcp.json",
        "README.md": "README.md",
    },
    "openai": {
        "plugin.json": "adapters/openai/plugin.json",
        "mcp.json": "adapters/openai/mcp.json",
        "assets/icon.png": "assets/icon.png",
    },
    "workbuddy": {
        "connector-meta.json": "adapters/workbuddy/connector-meta.json",
        "mcp.json": "adapters/workbuddy/mcp.json",
        "icon.png": "assets/icon.png",
    },
}


def skill_files():
    source_dir = ROOT / "skills"
    codex_dir = ROOT / "plugins/unitouch-messaging/skills"
    sources = sorted(source_dir.glob("*/SKILL.md"))
    relative_paths = {path.relative_to(source_dir) for path in sources}
    if not sources or relative_paths != {path.relative_to(codex_dir) for path in codex_dir.glob("*/SKILL.md")}:
        raise ValueError("The source and Codex plugin must contain the same skills")
    for path in sources:
        if path.read_bytes() != (codex_dir / path.relative_to(source_dir)).read_bytes():
            raise ValueError(f"Codex skill differs from source: {path.parent.name}")
    return sources


def write_archive(output, name, files, overrides=None):
    archive = output / f"unitouch-messaging-{name}.zip"
    overrides = overrides or {}
    with ZipFile(archive, "w") as bundle:
        for name, source in files.items():
            data = overrides[name] if name in overrides else (ROOT / source).read_bytes()
            bundle.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    print(archive)


def valid_host(host):
    if not host:
        return False
    if ":" in host:
        try:
            IPv6Address(host)
            return "%" not in host
        except ValueError:
            return False
    label = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    return re.fullmatch(rf"{label}(?:\.{label})*\.?", host) is not None


def openai_submission(parser, args):
    values = (args.openai_mcp_url, args.openai_client_id, args.openai_token_auth_method)
    if all(value is None for value in values):
        return None
    if not all(values):
        parser.error("the three --openai-* options must be supplied together")
    url, client_id, auth_method = values
    try:
        address = urlsplit(url)
        port = address.port
    except ValueError:
        parser.error("--openai-mcp-url must be an HTTPS origin followed by /mcp")
    host = address.hostname or ""
    authority = address.netloc.rsplit(":", 1)[0] if port is not None else address.netloc
    expected_host = f"[{host}]" if ":" in host else host
    if (not url.startswith("https://") or not valid_host(host) or authority.lower() != expected_host
            or address.path != "/mcp" or port == 0 or "?" in url or "#" in url
            or any(char.isspace() or ord(char) < 32 or ord(char) == 127 for char in url)):
        parser.error("--openai-mcp-url must be an HTTPS origin followed by /mcp")
    if (client_id != client_id.strip() or len(client_id) > 96
            or any(ord(char) < 32 or ord(char) == 127 for char in client_id)):
        parser.error("--openai-client-id must match the registered OAuth client ID")

    config = json.loads((ROOT / PACKAGES["openai"]["mcp.json"]).read_text(encoding="utf-8"))
    server = config["mcpServers"]["unitouch-messaging"]
    server["url"] = url
    server["extensions"] = {
        "com.openai": {
            "auth": {
                "type": "oauth",
                "client": {
                    "mode": "provided",
                    "clientId": client_id,
                    "tokenEndpointAuthMethod": auth_method,
                },
                "baseScopes": ["cpass.read"],
                "defaultScopes": [],
            }
        }
    }
    return {"mcp.json": (json.dumps(config, indent=2) + "\n").encode("utf-8")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist", help="output directory")
    parser.add_argument("--openai-mcp-url", help="approved OpenAI submission MCP URL")
    parser.add_argument("--openai-client-id", help="registered OpenAI OAuth client ID")
    parser.add_argument("--openai-token-auth-method", choices=("client_secret_basic", "client_secret_post", "none"))
    args = parser.parse_args()
    submission = openai_submission(parser, args)
    try:
        skills = skill_files()
    except ValueError as error:
        parser.error(str(error))
    packaged_skills = {path.relative_to(ROOT).as_posix(): path for path in skills}
    standalone_skills = {path.relative_to(ROOT / "skills").as_posix(): path for path in skills}
    args.out.mkdir(parents=True, exist_ok=True)
    write_archive(args.out, "skill-preview", standalone_skills)
    for platform, files in PACKAGES.items():
        write_archive(args.out, f"{platform}-preview", {**files, **packaged_skills})
    if submission is not None:
        write_archive(args.out, "openai-submission", {**PACKAGES["openai"], **packaged_skills}, submission)


if __name__ == "__main__":
    main()
