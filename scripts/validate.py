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
VALIDATOR_PATH = os.path.realpath(__file__)
SKILL_DIRS = ["core", "domains"]
SECRET_PATTERNS = [
    re.compile(
        r"""(?ix)
        ["']?\b(?:api[_-]?key|api[_-]?secret|secret|token|password|passwd|credential)\b["']?
        \s*[:=]\s*
        (?:
            ["'](?P<quoted>[^"']{8,})["']
            |(?P<bare>[^\s,;#]+)
        )
        """
    ),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\b(?:gh[pso]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    re.compile(r"\bAIza[A-Za-z0-9_-]{30,}\b"),
    re.compile(r"\beyJ[A-Za-z0-9_-]{10,}(?:\.[A-Za-z0-9_-]+){2}\b"),
    re.compile(
        r"(?i)\bAuthorization:\s*Bearer\s+[A-Za-z0-9._~+/\-=]{12,}\b"
    ),
    re.compile(r"-----BEGIN(?: [A-Z0-9]+)* PRIVATE KEY-----"),
]
DOMAIN_ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PLACEHOLDER_VALUES = {
    "changeme",
    "example",
    "placeholder",
    "redacted",
    "xxx",
    "your-api-key",
    "your_api_key",
    "your-password",
    "your_password",
}
NON_SECRET_VALUES = {"", "null", "none", "nil", "true", "false", "{}", "[]"}

errors = []
skills_found = 0


def check_skill(path):
    global skills_found
    skills_found += 1
    with open(path, encoding="utf-8") as f:
        text = f.read()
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


def is_non_secret_value(value):
    normalized = value.strip().strip("\"'").lower()
    return (
        len(normalized) < 8
        or normalized in NON_SECRET_VALUES
        or normalized in PLACEHOLDER_VALUES
        or (normalized.startswith("your-") and normalized.endswith(("-key", "-password")))
        or (normalized.startswith("your_") and normalized.endswith(("_key", "_password")))
        or ("<" in normalized and ">" in normalized)
    )


def has_secret(text):
    assignment_pattern = SECRET_PATTERNS[0]
    for match in assignment_pattern.finditer(text):
        value = match.group("quoted") or match.group("bare") or ""
        if not is_non_secret_value(value):
            return True
    for pattern in SECRET_PATTERNS[1:]:
        if pattern.search(text):
            return True
    return False


def is_sensitive_filename(filename):
    name = filename.lower()
    if name.endswith(".pub"):
        return False
    return (
        name == ".env"
        or name.startswith(".env.")
        or name.startswith("id_rsa")
        or name.endswith((".pem", ".p12", ".pfx", ".keystore", ".key"))
    )


def scan_secrets():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"]
        for filename in files:
            path = os.path.join(base, filename)
            if os.path.realpath(path) == VALIDATOR_PATH:
                continue
            if is_sensitive_filename(filename):
                errors.append(f"{path}: sensitive filename")
            try:
                with open(path, "rb") as f:
                    raw = f.read()
                if b"\0" in raw:
                    continue
                text = raw.decode("utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            if has_secret(text):
                errors.append(f"{path}: possible secret")


def main():
    for d in SKILL_DIRS:
        base = os.path.join(ROOT, d)
        if not os.path.isdir(base):
            continue
        for sk in glob.glob(os.path.join(base, "**", "SKILL.md"), recursive=True):
            check_skill(sk)

    scan_secrets()

    # config template YAML + domains referenced exist
    cfg = os.path.join(ROOT, "templates", "config", "osls.yaml")
    try:
        import yaml
        with open(cfg, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        for area in data.get("life_areas", []):
            if isinstance(area, dict):
                coach = area.get("coaches", [])
                for c in coach:
                    if not isinstance(c, str) or not DOMAIN_ID_PATTERN.fullmatch(c):
                        errors.append(
                            f"config references invalid domain id '{c}': "
                            "expected a safe lowercase slug"
                        )
                        continue
                    dpath = os.path.join(ROOT, "domains", c)
                    if not os.path.isdir(dpath):
                        errors.append(f"config references domain skill '{c}' not found")
    except ImportError:
        print("SKIPPED: PyYAML not installed")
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
