import importlib.util
import pathlib
import sys

import pytest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load_validate():
    spec = importlib.util.spec_from_file_location(
        "hermeslife_validate", REPO_ROOT / "scripts" / "validate.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def validate():
    """The validate script with its module-level state reset per test."""
    module = _load_validate()
    module.errors = []
    module.skills_found = 0
    yield module


SKILL_BODY = """---
name: example-coach
description: An example skill.
---

# Example

## Verification

- it works
"""


@pytest.fixture
def repo(tmp_path, validate, monkeypatch):
    """A minimal, valid repo tree that validate.main() is pointed at."""
    (tmp_path / "core" / "setup").mkdir(parents=True)
    (tmp_path / "core" / "setup" / "SKILL.md").write_text(SKILL_BODY, encoding="utf-8")
    (tmp_path / "domains" / "writing-coach").mkdir(parents=True)
    (tmp_path / "domains" / "writing-coach" / "SKILL.md").write_text(
        SKILL_BODY, encoding="utf-8"
    )
    cfg = tmp_path / "templates" / "config"
    cfg.mkdir(parents=True)
    (cfg / "osls.yaml").write_text("life_areas: []\n", encoding="utf-8")
    monkeypatch.setattr(validate, "ROOT", str(tmp_path))
    return tmp_path
