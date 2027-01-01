"""Drift guards: shared files stay byte-identical to the sibling playground, and the fixtures stay clean."""

import json
import re

import pytest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIB = ROOT.parent / "django-first-app-safely"
SHARED = [
    "checks/__init__.py",
    "checks/__main__.py",
    "checks/run.py",
    "checks/lib.py",
    "pytest.ini",
    "requirements.txt",
    "templates/evidence.md",
]


@pytest.mark.skipif(
    not SIB.is_dir(),
    reason="the sibling playground is not next to this one (standalone copy)",
)
@pytest.mark.parametrize("rel", SHARED)
def test_shared_file_is_identical_to_the_sibling(rel):
    assert (ROOT / rel).read_bytes() == (SIB / rel).read_bytes(), (
        f"{rel} drifted: copy it again, do not edit it here"
    )


def test_no_real_addresses_or_long_hashes_or_pyc():
    ip = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
    ok = re.compile(r"^(?:192\.0\.2\.\d+|127\.0\.0\.1|0\.0\.0\.0)$")
    longhex = re.compile(r"\b[0-9a-f]{40,}\b")
    for p in ROOT.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts or ".pytest_cache" in p.parts:
            continue
        assert p.suffix != ".pyc", p
        assert p.suffix != ".log", p
        if (
            p.suffix in {".json", ".md", ".py", ".txt", ".yml", ".yaml", ""}
            and p.name != "README.es.md"
        ):
            t = p.read_text(encoding="utf-8", errors="replace")
            for m in ip.finditer(t):
                # version numbers such as 2.1.0 are not used here; only addresses would match
                assert ok.match(m.group(0)), (p, m.group(0))
            assert not longhex.search(t), p


def test_every_lab_has_both_readmes_and_a_solution_folder():
    labs = sorted(p.name for p in (ROOT / "labs").iterdir() if p.is_dir())
    sols = sorted(p.name for p in (ROOT / "solutions").iterdir() if p.is_dir())
    assert labs == sols and len(labs) == 13
    for name in labs:
        assert (ROOT / "labs" / name / "README.md").is_file(), name
        assert (ROOT / "labs" / name / "README.es.md").is_file(), name


def test_fixtures_are_valid_json_and_have_expected_answers():
    dirs = sorted((ROOT / "data/fixtures/fleet").iterdir())
    assert len(dirs) == 13
    for d in dirs:
        if d.name == "lab-13":
            sim = json.loads((d / "sim.json").read_text(encoding="utf-8"))
            assert len(sim["checkpoint1"]["inventory"]) == 12
            assert len(sim["checkpoint2"]["apply_log"]) == 2
            continue
        sc = json.loads((d / "scenarios.json").read_text(encoding="utf-8"))
        exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))
        ids = [s["id"] for s in sc["scenarios"]]
        assert len(ids) >= 5 and all(i in exp for i in ids), d.name
        assert len(ids) == len(set(ids)), d.name


def test_fixtures_hold_no_real_looking_secret():
    """Only obviously invented secret shapes (tok_example...) or plain words appear in fixtures."""
    t = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "data").rglob("*.json"))
    for m in re.finditer(r"tok_[a-z0-9]+", t):
        assert "example" in m.group(0) or len(m.group(0)) < 16, m.group(0)
