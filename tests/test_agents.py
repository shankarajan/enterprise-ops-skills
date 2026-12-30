"""Check that agents stay read-only and match across platforms."""

import re
from pathlib import Path

import pytest

CLAUDE = sorted(Path("agents").glob("*.md"))
COPILOT = Path(".github/agents")
README = Path("README.md").read_text(encoding="utf-8")
SKILLS = {path.parent.name for path in Path("skills").glob("*/SKILL.md")}


def parse(path):
    text = path.read_text(encoding="utf-8")
    head, body = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
    return dict(line.split(": ", 1) for line in head.splitlines()), body


@pytest.mark.parametrize("path", CLAUDE, ids=lambda p: p.stem)
def test_agent(path):
    claude, body = parse(path)
    copilot, copilot_body = parse(COPILOT / f"{path.stem}.agent.md")
    assert claude["name"] == copilot["name"] == path.stem
    assert claude["description"] == copilot["description"]
    assert claude["tools"] == "Read, Grep, Glob, Skill"
    assert copilot["tools"] == '["read", "search"]'
    assert copilot_body.startswith(body.rstrip())
    assert f"agents/{path.name}" in README
    named = set(re.findall(r"the ([a-z-]+) skill", body))
    assert named and named <= SKILLS


def test_every_agent_has_both_versions():
    copilot = {path.name.removesuffix(".agent.md") for path in COPILOT.glob("*.agent.md")}
    assert copilot == {path.stem for path in CLAUDE} and CLAUDE
