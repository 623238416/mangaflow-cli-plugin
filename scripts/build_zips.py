"""Build submission artifacts into dist/.

- dist/openai/mangaflow-cli-v1.32.0.zip : Agent Plugins package for the
  ChatGPT/Codex Plugins Directory (plugin.json at ZIP root + skills/).
- dist/qoder/mangaflow-cli-skill-v1.32.0.zip : Qoder skill package
  (SKILL.md at ZIP root; command docs and examples moved under
  references/ with links rewritten, scripts/ kept as-is).

Usage: python scripts/build_zips.py
"""

from __future__ import annotations

import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "mangaflow-cli"
SKILL = PLUGIN / "skills" / "mangaflow-cli"
VERSION = "1.32.0"

# Files/dirs to exclude from the OpenAI package (other platforms' manifests).
OPENAI_EXCLUDE = {".claude-plugin", ".cursor-plugin", ".zcode-plugin"}


def build_openai_zip(out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(PLUGIN.rglob("*")):
            rel = path.relative_to(PLUGIN)
            if rel.parts and rel.parts[0] in OPENAI_EXCLUDE:
                continue
            if path.is_file():
                zf.write(path, rel.as_posix())


# Qoder review rejects packages that reference other agent platforms
# ("off-site platform guidance"). Strip host-specific (WorkBuddy) guidance
# in the Qoder package only; the repo source keeps it for other hosts.
QODER_SANITIZE = [
    # CHANGELOG.md — drop sentences that mention other-platform packaging.
    (
        re.compile(r" WorkBuddy packages the same guides\."),
        "",
    ),
    (
        re.compile(r" The WorkBuddy skill points at the canvas reference\."),
        "",
    ),
    # commands/account.md — generic login example instead of a host-specific one.
    (
        re.compile(
            r"mangaflow login web --no-open --timeout 300 --client-name WorkBuddy"
        ),
        "mangaflow login web --no-open --timeout 300 --client-name MyHost",
    ),
    (
        re.compile(
            r"WorkBuddy uses `authWaitForExit:true` so this process can poll"
        ),
        "Hosts that pass `authWaitForExit:true` can poll",
    ),
    (
        re.compile(
            r"WorkBuddy uses its own profile plus an explicit `--api-base-url`"
        ),
        "Hosts that manage their own credentials can use a dedicated profile plus an explicit `--api-base-url`",
    ),
    (
        re.compile(r"for hosts such as WorkBuddy that manage their own Skill"),
        "for hosts that manage their own Skill",
    ),
]


def sanitize_qoder(text: str, arc: str) -> str:
    for pattern, repl in QODER_SANITIZE:
        text = pattern.sub(repl, text)
    if "WorkBuddy" in text:
        raise SystemExit(f"ERROR: 'WorkBuddy' still present in Qoder package file: {arc}")
    return text


def build_qoder_zip(out: Path) -> None:
    """Qoder expects resources under references/, scripts/ and assets/.

    commands/ -> references/commands/, examples/ -> references/examples/,
    with all in-doc links rewritten accordingly. Other-platform guidance is
    sanitized out (see QODER_SANITIZE).
    """
    out.parent.mkdir(parents=True, exist_ok=True)
    rewrite = [
        (re.compile(r"(?<![A-Za-z0-9_-])commands/"), "references/commands/"),
        (re.compile(r"(?<![A-Za-z0-9_-])examples/"), "references/examples/"),
    ]
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(SKILL.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(SKILL)
            parts = list(rel.parts)
            if parts[0] == "commands" or parts[0] == "examples":
                parts = ["references", *parts]
            arc = Path(*parts).as_posix()
            if path.suffix == ".md":
                text = path.read_text(encoding="utf-8")
                for pattern, repl in rewrite:
                    text = pattern.sub(repl, text)
                text = sanitize_qoder(text, arc)
                zf.writestr(arc, text)
            else:
                zf.write(path, arc)
        icon = PLUGIN / "assets" / "icon.png"
        if icon.is_file():
            zf.write(icon, "assets/icon.png")


def main() -> None:
    openai_zip = ROOT / "dist" / "openai" / f"mangaflow-cli-v{VERSION}.zip"
    qoder_zip = ROOT / "dist" / "qoder" / f"mangaflow-cli-skill-v{VERSION}.zip"
    build_openai_zip(openai_zip)
    build_qoder_zip(qoder_zip)
    print(f"OK {openai_zip} ({openai_zip.stat().st_size} bytes)")
    print(f"OK {qoder_zip} ({qoder_zip.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
