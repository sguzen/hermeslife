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

try:
    import yaml
except ImportError:
    yaml = None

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
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        errors.append(f"{path}: unable to read SKILL.md: {e}")
        return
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
            errors.append(f"expected skill directory missing: {base}")
            continue
        skill_paths = glob.glob(os.path.join(base, "**", "SKILL.md"), recursive=True)
        if not skill_paths:
            errors.append(f"no skills found in expected skill directory: {base}")
        for sk in skill_paths:
            check_skill(sk)
    if skills_found == 0:
        errors.append("no skills found")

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
            with open(path, encoding="utf-8") as f:
                text = f.read()
        except (OSError, UnicodeDecodeError) as e:
            errors.append(f"{path}: unable to read file: {e}")
            continue
        for pat in SECRET_PATTERNS:
            if re.search(pat, text):
                errors.append(f"{path}: possible secret")

    # config template YAML + domains referenced exist
    cfg = os.path.join(ROOT, "templates", "config", "osls.yaml")
    if yaml is None:
        errors.append(
            "PyYAML is required for config validation; install it with `pip install pyyaml`"
        )
    elif not os.path.isfile(cfg):
        errors.append(f"config template missing at {cfg}")
    else:
        try:
            with open(cfg, encoding="utf-8") as f:
                data = yaml.safe_load(f)
        except (yaml.YAMLError, OSError, UnicodeDecodeError) as e:
            errors.append(f"config template invalid: {e}")
        else:
            if not isinstance(data, dict):
                errors.append(f"config template must be a YAML mapping: {cfg}")
            else:
                life_areas = data.get("life_areas", [])
                if not isinstance(life_areas, list):
                    errors.append("config life_areas must be a list")
                else:
                    for index, area in enumerate(life_areas):
                        if not isinstance(area, dict):
                            errors.append(
                                f"config life_areas entry {index} must be a mapping"
                            )
                            continue
                        coaches = area.get("coaches", [])
                        if not isinstance(coaches, list):
                            errors.append(
                                f"config life_areas entry {index} coaches must be a list"
                            )
                            continue
                        for coach in coaches:
                            if not isinstance(coach, str):
                                errors.append(
                                    f"config life_areas entry {index} coach must be a string"
                                )
                                continue
                            dpath = os.path.join(ROOT, "domains", coach)
                            if not os.path.isdir(dpath):
                                errors.append(
                                    f"config references domain skill '{coach}' not found"
                                )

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
