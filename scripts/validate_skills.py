#!/usr/bin/env python3
"""Check repo health: manifests, skill frontmatter, eval coverage, changelog.

Run from the repo root:  python scripts/validate_skills.py
Exits non-zero on any error, so CI can block the merge.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
MIN_DESC, MAX_DESC = 80, 1024

errors: list[str] = []
warnings: list[str] = []


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return {}
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip()
    return data


def check_manifests() -> str:
    plugin_path = ROOT / ".claude-plugin" / "plugin.json"
    market_path = ROOT / ".claude-plugin" / "marketplace.json"
    version = ""
    try:
        plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        version = plugin.get("version", "")
        if not SEMVER_RE.match(version):
            errors.append(f"plugin.json: version '{version}' is not semver (x.y.z)")
        for key in ("name", "description"):
            if not plugin.get(key):
                errors.append(f"plugin.json: missing '{key}'")
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"plugin.json: {e}")
    try:
        market = json.loads(market_path.read_text(encoding="utf-8"))
        if not market.get("plugins"):
            errors.append("marketplace.json: no plugins listed")
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"marketplace.json: {e}")
    return version


def check_skills() -> None:
    skills_dir = ROOT / "skills"
    evals_dir = ROOT / "evals"
    eval_names = [p.name for p in evals_dir.iterdir() if p.is_dir()] if evals_dir.exists() else []
    descriptions: dict[str, str] = {}

    for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
        folder = skill_md.parent.name
        rel = skill_md.relative_to(ROOT)
        fm = frontmatter(skill_md)
        name, desc = fm.get("name", ""), fm.get("description", "")

        if name != folder:
            errors.append(f"{rel}: name '{name}' must match folder '{folder}'")
        if not NAME_RE.match(folder):
            errors.append(f"{rel}: folder name must be kebab-case")
        if not (MIN_DESC <= len(desc) <= MAX_DESC):
            errors.append(f"{rel}: description is {len(desc)} chars (want {MIN_DESC}-{MAX_DESC})")
        if "use when" not in desc.lower():
            warnings.append(f"{rel}: description should say 'Use when …' so it triggers reliably")
        if not any(e.startswith(folder) for e in eval_names):
            errors.append(f"{rel}: no eval found (expected evals/{folder}-*/)")
        descriptions[folder] = desc

    # Crude overlap check: shared trigger words between skill descriptions.
    stop = set("the a an to of and or for when use it is in on with by as this that be not do".split())
    words = {k: {w for w in re.findall(r"[a-z]+", v.lower()) if len(w) > 3 and w not in stop}
             for k, v in descriptions.items()}
    keys = list(words)
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            shared = words[a] & words[b]
            if len(shared) >= 8:
                warnings.append(f"skills '{a}' and '{b}' share {len(shared)} trigger words; check they don't overlap")


def check_evals() -> None:
    for case in sorted((ROOT / "evals").glob("*/")):
        if case.name == "results":
            continue
        rel = case.relative_to(ROOT)
        if not ((case / "prompt.md").exists() or (case / "case.yaml").exists()):
            errors.append(f"{rel}: missing prompt.md or case.yaml")
        if not list((case / "graders").glob("*.md")):
            errors.append(f"{rel}: no graders/*.md")


def check_changelog(version: str) -> None:
    log = ROOT / "CHANGELOG.md"
    if not log.exists():
        errors.append("CHANGELOG.md missing")
    elif version and f"[{version}]" not in log.read_text(encoding="utf-8"):
        errors.append(f"CHANGELOG.md has no entry for version {version}")


def main() -> int:
    version = check_manifests()
    check_skills()
    check_evals()
    check_changelog(version)
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
