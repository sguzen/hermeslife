#!/usr/bin/env python3
"""Validate the HermesLife (OSiS) repo structure.

Checks:
- every core/ and domains/ skill has a SKILL.md with required frontmatter
- every SKILL.md has a Verification section
- domain packs link the shared coach baseline instead of duplicating it
- no secrets (looks like credentials) in any committed file
- config template parses as YAML and only references existing domains
"""
import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIRS = ["core", "domains"]
SHARED_DOCS = [
    os.path.join("core", "shared", "coach-baseline.md"),
    os.path.join("core", "shared", "kb-conventions.md"),
]
TEXT_EXTENSIONS = (".md", ".yaml", ".yml", ".py")
SECRET_PATTERNS = [
    r"(?i)API_KEY|APISECRET|password\s*[=:]\s*['\"][^'\"]{8,}|BEGIN (RSA|OPENSSH|EC) PRIVATE KEY",
    r"-----BEGIN PRIVATE KEY-----",
]

errors = []
skills_found = 0


def repo_path(*parts):
    return os.path.join(ROOT, *parts)


def read_text(path):
    """Read a repo text file, or None if it cannot be decoded."""
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError):
        return None


def iter_text_files():
    """Yield every committed-ish text file in the repo."""
    for path in glob.glob(repo_path("**", "*"), recursive=True):
        if os.path.isdir(path) or ".git" in path:
            continue
        if os.path.splitext(path)[1] in TEXT_EXTENSIONS:
            yield path


def iter_skills():
    """Yield every SKILL.md under the skill directories."""
    for d in SKILL_DIRS:
        base = repo_path(d)
        if not os.path.isdir(base):
            continue
        for path in glob.glob(os.path.join(base, "**", "SKILL.md"), recursive=True):
            yield path


def check_skill(path):
    global skills_found
    skills_found += 1
    text = read_text(path)
    if text is None:
        errors.append(f"{path}: unreadable")
        return
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        errors.append(f"{path}: missing YAML frontmatter")
    else:
        fm = m.group(1)
        for field in ("name:", "description:"):
            if field not in fm:
                errors.append(f"{path}: frontmatter missing {field.rstrip(':')}")
    if "## Verification" not in text:
        errors.append(f"{path}: missing Verification section")
    if os.path.relpath(path, ROOT).startswith("domains" + os.sep):
        if "coach-baseline.md" not in text:
            errors.append(f"{path}: does not reference core/shared/coach-baseline.md")


def check_shared_docs():
    for rel in SHARED_DOCS:
        if not os.path.isfile(repo_path(rel)):
            errors.append(f"missing shared doc '{rel}'")


def check_secrets():
    for path in iter_text_files():
        if path.endswith(os.path.join("scripts", "validate.py")):
            continue  # scanner must not flag its own regexes
        text = read_text(path)
        if text is None:
            continue
        for pat in SECRET_PATTERNS:
            if re.search(pat, text):
                errors.append(f"{path}: possible secret")


def check_config_template():
    cfg = repo_path("templates", "config", "osls.yaml")
    try:
        import yaml
    except ImportError:
        return  # yaml optional
    text = read_text(cfg)
    if text is None:
        errors.append(f"{cfg}: unreadable")
        return
    try:
        data = yaml.safe_load(text) or {}
    except Exception as e:
        errors.append(f"config template invalid: {e}")
        return
    for area in data.get("life_areas", []) or []:
        if not isinstance(area, dict):
            continue
        for c in area.get("coaches", []) or []:
            if not os.path.isdir(repo_path("domains", c)):
                errors.append(f"config references domain skill '{c}' not found")


def main():
    for skill in iter_skills():
        check_skill(skill)
    check_shared_docs()
    check_secrets()
    check_config_template()

    print(f"Scanned {skills_found} skills.")
    if errors:
        print("FAIL:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print("OK: HermesLife repo valid.")
    sys.exit(0)


if __name__ == "__main__":
    main()
