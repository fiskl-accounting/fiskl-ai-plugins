#!/usr/bin/env python3
"""Validate and package the Fiskl plugin without copying local account state."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import urllib.error
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "fiskl"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text())


def inside(relative):
    require(relative.startswith("./"), f"Expected plugin-relative path: {relative}")
    path = (PLUGIN / relative).resolve()
    require(path.is_relative_to(PLUGIN.resolve()), f"Path escapes plugin: {relative}")
    require(path.exists(), f"Missing referenced file: {relative}")
    return path


def validate(check_remote=False):
    manifest = load(PLUGIN / ".codex-plugin/plugin.json")
    require(manifest["name"] == "fiskl", "Unexpected plugin identity")
    require(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]), "Expected semver version")
    require(len(manifest.get("keywords", [])) <= 25, "Too many listing keywords")
    require(0 < len(manifest["interface"]["shortDescription"]) <= 30,
            "Listing subtitle must contain 1-30 characters")
    require(not manifest.get("apps") and not manifest.get("hooks"),
            "Public package cannot contain app references or lifecycle hooks")
    extension = manifest["extensions"]["com.openai"]
    require(not extension.get("apps") and not extension.get("hooks"),
            "Public package cannot contain app references or lifecycle hooks")
    inside(extension["onboardingSkill"])
    for key in ("composerIcon", "logo"):
        require(inside(manifest["interface"][key]).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"),
                f"Invalid PNG for {key}")
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        require(manifest["interface"][key].startswith("https://"), f"Missing HTTPS {key}")
    require(inside(manifest["skills"]).is_dir(), "Missing skills directory")
    mcp = load(inside(manifest["mcpServers"]))["mcpServers"]
    require(set(mcp) == {"fiskl"}, "Expected exactly one remote MCP")
    server = mcp["fiskl"]
    require(server["url"] == "https://my.fiskl.com/mcp", "Unexpected production endpoint")
    require(not any(k in server for k in ("headers", "env", "command")),
            "Do not package local credentials or executable transports")
    auth = server["extensions"]["com.openai"]["auth"]
    require(auth["type"] == "oauth" and auth["client"] == {"mode": "dcr"},
            "Expected OAuth with automatic client registration")
    for key in ("authorizationUrl", "tokenUrl", "registrationUrl", "resource"):
        require(auth[key].startswith("https://my.fiskl.com/"), f"Invalid {key}")
    require(not set(auth) & {"clientSecret", "accessToken", "refreshToken", "apiKey"},
            "Credentials do not belong in the package")

    skills = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    require(len(skills) == 3, "Expected three packaged skills")
    for skill in skills:
        text = skill.read_text()
        require(text.startswith("---\n"), f"Missing frontmatter: {skill}")
        front = text.split("---", 2)[1]
        require(f"name: {skill.parent.name}\n" in front,
                f"Skill name differs from directory: {skill}")
        require("description:" in front, f"Missing description: {skill}")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" not in target and not target.startswith("#"):
                linked = (skill.parent / target).resolve()
                require(linked.is_relative_to(PLUGIN.resolve()) and linked.is_file(),
                        f"Broken skill reference: {target}")
        require((skill.parent / "agents/openai.yaml").is_file(), "Missing MCP dependency")

    cases = extension["review"]["test_cases"]
    require(len(cases["positive"]) >= 5 and len(cases["negative"]) >= 3,
            "Review requires at least five positive and three negative cases")
    catalog = load(ROOT / ".agents/plugins/marketplace.json")
    for entry in catalog["plugins"]:
        require((ROOT / entry["source"]["path"]).resolve() == PLUGIN.resolve(),
                "Marketplace path must resolve from the repository root")

    files = []
    for file in sorted(PLUGIN.rglob("*")):
        require(not file.is_symlink(), f"Do not package symlinks: {file}")
        if not file.is_file():
            continue
        relative = file.relative_to(PLUGIN)
        require(relative.parts[0] in {".codex-plugin", ".mcp.json", "skills", "assets", "LICENSE.txt", "README.md"},
                f"Unexpected package file: {relative}")
        require(file.suffix in {".json", ".md", ".yaml", ".txt", ".png"},
                f"Unexpected file type: {relative}")
        if file.suffix != ".png":
            text = file.read_text()
            require(not re.search(r"-----BEGIN .*PRIVATE KEY-----|Bearer\s+[A-Za-z0-9._~-]{20,}|sk-[A-Za-z0-9]{20,}", text),
                    f"Possible credential material in {relative}")
            require("/Users/" not in text and "127.0.0.1:" not in text,
                    f"Local session configuration in {relative}")
        files.append(file)

    if check_remote:
        def get(url):
            with urllib.request.urlopen(url, timeout=20) as response:
                return json.load(response)
        metadata = get("https://my.fiskl.com/.well-known/oauth-authorization-server")
        for key, remote in (("authorizationUrl", "authorization_endpoint"),
                            ("tokenUrl", "token_endpoint"),
                            ("registrationUrl", "registration_endpoint")):
            require(auth[key] == metadata[remote], f"OAuth discovery differs: {key}")
        resource = get("https://my.fiskl.com/.well-known/oauth-protected-resource/mcp")
        require(resource["resource"] == server["url"], "OAuth resource differs")
        for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
            with urllib.request.urlopen(manifest["interface"][key], timeout=20) as response:
                require(response.status == 200, f"Listing URL unavailable: {key}")
        print("Public OAuth metadata and listing URLs checked; no registration or login performed.")
    return manifest, files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-remote", action="store_true", help="Read public OAuth metadata and listing URLs")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    manifest, files = validate(args.check_remote)
    print(f"Validated {len(files)} package files and three skills (local structural checks).")
    if args.validate_only:
        return
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    output = dist / f"fiskl-{manifest['version']}.zip"
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for file in files:
            info = zipfile.ZipInfo(file.relative_to(PLUGIN).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, file.read_bytes())
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(".zip.sha256").write_text(f"{digest}  {output.name}\n")
    with zipfile.ZipFile(output) as archive:
        require(archive.testzip() is None, "Corrupt ZIP")
        require(".codex-plugin/plugin.json" in archive.namelist(), "Manifest is not at ZIP root")
    print(f"Built {output}")
    print("This build is not an OpenAI review approval. Complete docs/SUBMISSION.md before submitting.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError) as error:
        raise SystemExit(f"Validation failed: {error}")
    except urllib.error.URLError as error:
        raise SystemExit(f"Remote check failed: {error}. Check connectivity and the Python TLS trust store; do not disable certificate verification.")
