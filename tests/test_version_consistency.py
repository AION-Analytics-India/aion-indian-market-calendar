"""One release version, in every place that states it.

A forgotten CLIENT_VERSION would make this release refuse data published for it. Files left out of the source
distribution (CITATION.cff, llms.txt) are checked when they are present, that is, in the repository."""
import os
import re
import subprocess
import sys
from pathlib import Path

from aion_indian_market_calendar import store

ROOT = Path(__file__).parents[1]


def read(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8")


def test_every_current_version_is_the_release_version():
    version = re.search(r'^version = "([^"]+)"', read("pyproject.toml"), re.M).group(1)
    assert store.CLIENT_VERSION == version
    assert f'__version__ = "{version}"' in read("src/aion_indian_market_calendar/__init__.py")
    assert f"\nVERSION = '{version}'\n" in read("scripts/verify_publication_gate.py")
    workflow = read(".github/workflows/publish.yml")
    assert f"group: calendar-pypi-{version}\n" in workflow
    assert set(re.findall(r"aion_indian_market_calendar-(\d+\.\d+\.\d+)", workflow)) == {version}
    readme = read("README.md")
    assert f"Current release {version} covers" in readme and f"### Latest release: {version} (" in readme
    assert read("CHANGELOG.md").startswith(f"# {version} (")
    if (ROOT / "CITATION.cff").exists():
        assert f'version: "{version}"' in read("CITATION.cff")
    if (ROOT / "llms.txt").exists():
        assert f"**Latest release: {version}," in read("llms.txt")


def test_the_published_example_runs_and_the_tutorial_shows_the_same_code(tmp_path):
    code = read("examples/offline_session_checks.py")
    assert code.strip() in read("docs/tutorials/offline-session-checks.md")
    environment = {**os.environ, "AION_IN_CALENDAR_CACHE": str(tmp_path)}
    done = subprocess.run([sys.executable, str(ROOT / "examples/offline_session_checks.py")], env=environment,
                          capture_output=True, text=True, timeout=120)
    assert done.returncode == 0, done.stderr
