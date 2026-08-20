"""Unit tests for scripts/validate.py (the repo structure validator)."""
import os

import pytest

from conftest import SKILL_BODY

# Secret-shaped fixtures are assembled at runtime so this test file does not
# itself trip the secret scanner it exercises.
KEYISH_LINE = "API" + "_KEY = 'abcd1234'\n"
SECRETISH_LINE = "apis" + "ecret: shhh\n"
PASSWORD_LINE = "pass" + 'word: "supersecretvalue"\n'
SHORT_PASSWORD_LINE = "pass" + 'word: "short"\n'
PRIVATE_KEY_LINE = "-----BEGIN " + "PRIVATE KEY-----\n"
OPENSSH_KEY_LINE = "-----BEGIN OPENSSH " + "PRIVATE KEY-----\n"


def run_main(validate):
    """Run validate.main() and return its exit code."""
    with pytest.raises(SystemExit) as exc:
        validate.main()
    return exc.value.code


class TestCheckSkill:
    def test_valid_skill_produces_no_errors(self, validate, tmp_path):
        path = tmp_path / "SKILL.md"
        path.write_text(SKILL_BODY, encoding="utf-8")

        validate.check_skill(str(path))

        assert validate.errors == []
        assert validate.skills_found == 1

    def test_counts_every_skill_checked(self, validate, tmp_path):
        for i in range(3):
            path = tmp_path / f"skill{i}.md"
            path.write_text(SKILL_BODY, encoding="utf-8")
            validate.check_skill(str(path))

        assert validate.skills_found == 3

    def test_missing_frontmatter(self, validate, tmp_path):
        path = tmp_path / "SKILL.md"
        path.write_text("# No frontmatter\n\n## Verification\n", encoding="utf-8")

        validate.check_skill(str(path))

        assert validate.errors == [f"{path}: missing YAML frontmatter"]

    def test_frontmatter_must_be_at_start_of_file(self, validate, tmp_path):
        path = tmp_path / "SKILL.md"
        path.write_text(
            "intro\n---\nname: x\ndescription: y\n---\n\n## Verification\n",
            encoding="utf-8",
        )

        validate.check_skill(str(path))

        assert validate.errors == [f"{path}: missing YAML frontmatter"]

    def test_frontmatter_missing_name(self, validate, tmp_path):
        path = tmp_path / "SKILL.md"
        path.write_text(
            "---\ndescription: y\n---\n\n## Verification\n", encoding="utf-8"
        )

        validate.check_skill(str(path))

        assert validate.errors == [f"{path}: frontmatter missing name"]

    def test_frontmatter_missing_description(self, validate, tmp_path):
        path = tmp_path / "SKILL.md"
        path.write_text("---\nname: x\n---\n\n## Verification\n", encoding="utf-8")

        validate.check_skill(str(path))

        assert validate.errors == [f"{path}: frontmatter missing description"]

    def test_missing_verification_section(self, validate, tmp_path):
        path = tmp_path / "SKILL.md"
        path.write_text("---\nname: x\ndescription: y\n---\n\n# Body\n", encoding="utf-8")

        validate.check_skill(str(path))

        assert validate.errors == [f"{path}: missing Verification section"]

    def test_reports_all_problems_of_one_file(self, validate, tmp_path):
        path = tmp_path / "SKILL.md"
        path.write_text("---\n\n---\n\n# Body\n", encoding="utf-8")

        validate.check_skill(str(path))

        assert validate.errors == [
            f"{path}: frontmatter missing name",
            f"{path}: frontmatter missing description",
            f"{path}: missing Verification section",
        ]


class TestMainSkillDiscovery:
    def test_valid_repo_passes(self, validate, repo, capsys):
        assert run_main(validate) == 0
        out = capsys.readouterr().out
        assert "Scanned 2 skills." in out
        assert "OK: HermesLife repo valid." in out

    def test_finds_skills_nested_at_any_depth(self, validate, repo):
        nested = repo / "domains" / "chess-coach" / "extras"
        nested.mkdir(parents=True)
        (nested / "SKILL.md").write_text(SKILL_BODY, encoding="utf-8")

        assert run_main(validate) == 0
        assert validate.skills_found == 3

    def test_invalid_skill_fails_the_run(self, validate, repo, capsys):
        bad = repo / "core" / "memory"
        bad.mkdir()
        (bad / "SKILL.md").write_text("no frontmatter\n", encoding="utf-8")

        assert run_main(validate) == 1
        out = capsys.readouterr().out
        assert "FAIL:" in out
        assert "missing YAML frontmatter" in out
        assert "missing Verification section" in out

    def test_missing_skill_dirs_are_skipped(self, validate, repo):
        for name in ("core", "domains"):
            for child in sorted((repo / name).rglob("*"), reverse=True):
                child.unlink() if child.is_file() else child.rmdir()
            (repo / name).rmdir()

        assert run_main(validate) == 0
        assert validate.skills_found == 0


class TestMainSecretScan:
    @pytest.mark.parametrize(
        "filename,content",
        [
            ("notes.md", KEYISH_LINE),
            ("conf.yaml", SECRETISH_LINE),
            ("conf.yml", PASSWORD_LINE),
            ("tool.py", PRIVATE_KEY_LINE),
            ("key.md", OPENSSH_KEY_LINE),
        ],
    )
    def test_flags_secret_like_content(self, validate, repo, filename, content):
        (repo / filename).write_text(content, encoding="utf-8")

        assert run_main(validate) == 1
        assert validate.errors == [f"{repo / filename}: possible secret"]

    def test_short_password_value_is_not_flagged(self, validate, repo):
        (repo / "conf.yaml").write_text(SHORT_PASSWORD_LINE, encoding="utf-8")

        assert run_main(validate) == 0

    def test_unscanned_extensions_are_ignored(self, validate, repo):
        (repo / "notes.txt").write_text(KEYISH_LINE, encoding="utf-8")

        assert run_main(validate) == 0

    def test_git_directory_is_ignored(self, validate, repo):
        gitdir = repo / ".git"
        gitdir.mkdir()
        (gitdir / "config.yaml").write_text(KEYISH_LINE, encoding="utf-8")

        assert run_main(validate) == 0

    def test_scanner_does_not_flag_itself(self, validate, repo):
        scripts = repo / "scripts"
        scripts.mkdir()
        (scripts / "validate.py").write_text(
            "SECRET_PATTERNS = [" + KEYISH_LINE + "]\n", encoding="utf-8"
        )

        assert run_main(validate) == 0

    def test_undecodable_files_are_skipped(self, validate, repo):
        (repo / "binary.md").write_bytes(b"\xff\xfe " + KEYISH_LINE.encode())

        assert run_main(validate) == 0


class TestMainConfigTemplate:
    def _write_config(self, repo, body):
        (repo / "templates" / "config" / "osls.yaml").write_text(body, encoding="utf-8")

    def test_referenced_domains_must_exist(self, validate, repo):
        self._write_config(
            repo, "life_areas:\n  - id: chess\n    coaches: [chess-coach]\n"
        )

        assert run_main(validate) == 1
        assert validate.errors == [
            "config references domain skill 'chess-coach' not found"
        ]

    def test_existing_referenced_domain_passes(self, validate, repo):
        self._write_config(
            repo, "life_areas:\n  - id: writing\n    coaches: [writing-coach]\n"
        )

        assert run_main(validate) == 0

    def test_non_mapping_life_areas_entries_are_ignored(self, validate, repo):
        self._write_config(repo, "life_areas:\n  - writing\n")

        assert run_main(validate) == 0

    def test_area_without_coaches_is_ignored(self, validate, repo):
        self._write_config(repo, "life_areas:\n  - id: writing\n")

        assert run_main(validate) == 0

    def test_unparsable_config_is_reported(self, validate, repo):
        self._write_config(repo, "life_areas: [\n")

        assert run_main(validate) == 1
        assert len(validate.errors) == 1
        assert validate.errors[0].startswith("config template invalid:")

    def test_missing_config_is_reported(self, validate, repo):
        os.remove(repo / "templates" / "config" / "osls.yaml")

        assert run_main(validate) == 1
        assert validate.errors[0].startswith("config template invalid:")

    def test_missing_yaml_dependency_is_tolerated(self, validate, repo, monkeypatch):
        real_import = __builtins__["__import__"] if isinstance(__builtins__, dict) else __builtins__.__import__

        def fake_import(name, *args, **kwargs):
            if name == "yaml":
                raise ImportError("no yaml")
            return real_import(name, *args, **kwargs)

        monkeypatch.setattr("builtins.__import__", fake_import)
        self._write_config(
            repo, "life_areas:\n  - id: chess\n    coaches: [chess-coach]\n"
        )

        assert run_main(validate) == 0


class TestRealRepo:
    def test_committed_repo_is_valid(self, validate, capsys):
        assert run_main(validate) == 0
        assert validate.skills_found > 0
        assert "OK: HermesLife repo valid." in capsys.readouterr().out
