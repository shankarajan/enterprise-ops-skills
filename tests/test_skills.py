"""Check that every skill loads and is documented. Does not judge model output."""

import json
import re
from pathlib import Path

import pytest

SKILLS = sorted(Path("skills").glob("*/SKILL.md"))
README = Path("README.md").read_text(encoding="utf-8")


def front_matter(path):
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    assert match, "missing front matter"
    return dict(line.split(": ", 1) for line in match.group(1).splitlines())


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
def test_skill(path):
    meta = front_matter(path)
    assert meta["name"] == path.parent.name
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", meta["name"]) and len(meta["name"]) <= 64
    assert "Use when" in meta["description"] and len(meta["description"]) <= 1024
    assert "## Report" in path.read_text(encoding="utf-8")
    assert f"skills/{meta['name']}/SKILL.md" in README


def test_skills_were_found():
    assert SKILLS


def test_plugin_files_agree():
    plugin = json.loads(Path(".claude-plugin/plugin.json").read_text())
    market = json.loads(Path(".claude-plugin/marketplace.json").read_text())
    assert market["plugins"][0]["name"] == plugin["name"]
