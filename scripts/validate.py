#!/usr/bin/env python3
"""Validate the HermesLife (OSiS) repo structure.

Checks:
- every core/ and domains/ skill has a SKILL.md with required frontmatter
- every SKILL.md has a Verification section
- no secrets (looks like credentials) in any committed file
- config template parses as YAML and only references existing domains
"""
import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIRS = ["core", "domains"]
SECRET_PATTERNS = [
    r"(?i)API_KEY|APISECRET|password\s*[=:]\s*['\"][^'\"]{8,}|BEGIN (RSA|OPENSSH|EC) PRIVATE KEY",
    r"-----BEGIN PRIVATE KEY-----",
]

errors = []
skills_found = 0


def check_skill(path):
    global skills_found
    skills_found += 1
    text = open(path, encoding="utf-8").read()
    # frontmatter
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        errors.append(f"{path}: missing YAML frontmatter")
    else:
        fm = m.group(1)
        if "name:" not in fm:
            errors.append(f"{path}: frontmatter missing name")
        if "description:" not in fm:
            errors.append(f"{path}: frontmatter missing description")
    if "## Verification" not in text:
        errors.append(f"{path}: missing Verification section")


def main():
    for d in SKILL_DIRS:
        base = os.path.join(ROOT, d)
        if not os.path.isdir(base):
            continue
        for sk in glob.glob(os.path.join(base, "**", "SKILL.md"), recursive=True):
            check_skill(sk)

    # secrets scan over all tracked-ish text files
    for path in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True):
        if os.path.isdir(path) or ".git" in path:
            continue
        if path.endswith("scripts/validate.py"):  # scanner must not flag its own regexes
            continue
        ext = os.path.splitext(path)[1]
        if ext not in (".md", ".yaml", ".yml", ".py"):
            continue
        try:
            text = open(path, encoding="utf-8").read()
        except Exception:
            continue
        for pat in SECRET_PATTERNS:
            if re.search(pat, text):
                errors.append(f"{path}: possible secret")

    # config template YAML + domains referenced exist
    cfg = os.path.join(ROOT, "templates", "config", "osls.yaml")
    try:
        import yaml
        data = yaml.safe_load(open(cfg, encoding="utf-8"))
        for area in data.get("life_areas", []):
            if isinstance(area, dict):
                coach = area.get("coaches", [])
                for c in coach:
                    dpath = os.path.join(ROOT, "domains", c)
                    if not os.path.isdir(dpath):
                        errors.append(f"config references domain skill '{c}' not found")
    except ImportError:
        pass  # yaml optional
    except Exception as e:
        errors.append(f"config template invalid: {e}")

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
