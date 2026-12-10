from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
from buildkit.config import load_config
from buildkit.render import make_environment, render_file


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src/plugins/nstack/skills/nstack-flow/scripts/check_plan.py.j2"
FIXTURES = ROOT / "tests/fixtures/nstack-python/checker"


def valid_plan(cadence: str = "/loop 1h") -> str:
    return (FIXTURES / "valid.input").read_text().replace("/loop 1h", cadence)


def render_checker(tmp_path: Path, harness: str, config=None) -> Path:
    if config is None:
        config = load_config(ROOT)
    rendered = render_file(
        make_environment(), SOURCE, config.harnesses[harness], config,
        skill_name="nstack-flow",
    )
    path = tmp_path / f"check_plan_{harness}.py"
    path.write_text(rendered, encoding="utf-8")
    return path


@pytest.fixture
def checker(tmp_path: Path) -> Path:
    return render_checker(tmp_path, "claude")


def run(checker: Path, plan: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(checker), str(plan), *extra],
        capture_output=True, text=True, check=False,
    )


@pytest.mark.parametrize("harness", ("claude", "copilot", "codex"))
def test_harness_requires_its_rendered_cadence(tmp_path: Path, harness: str) -> None:
    checker = render_checker(tmp_path, harness)
    cadence = "/loop 1h" if harness == "claude" else "native recurring automation every 1h"
    other = "native recurring automation every 1h" if harness == "claude" else "/loop 1h"
    plan = tmp_path / "plan.md"
    plan.write_text(valid_plan(cadence))
    assert run(checker, plan).returncode == 0
    plan.write_text(valid_plan(other))
    result = run(checker, plan)
    assert result.returncode == 1
    assert f'Program checklist lacks "{cadence}"' in result.stderr


@pytest.mark.parametrize("harness", ("claude", "copilot", "codex"))
def test_scheduling_prose_reaches_callers_and_checker(tmp_path: Path, harness: str) -> None:
    config = load_config(ROOT)
    config.harnesses[harness].raw["prose"].update(
        schedule="the fixture scheduler",
        schedule_hourly='native audit every "60 minutes"',
    )
    env = make_environment()
    playbooks = SOURCE.parent.parent / "playbooks"
    babysit = render_file(env, playbooks / "babysit.md.j2", config.harnesses[harness], config, skill_name="nstack-flow")
    template = render_file(env, playbooks / "multi-phase-plan.md.j2", config.harnesses[harness], config, skill_name="nstack-flow")
    assert "under the fixture scheduler when available" in babysit
    assert '`native audit every "60 minutes"`' in template
    assert "On the operator's go, arm the audit tick" in template

    checker = render_checker(tmp_path, harness, config)
    plan = tmp_path / "plan.md"
    plan.write_text(valid_plan('native audit every "60 minutes"'))
    accepted = run(checker, plan)
    assert accepted.returncode == 0
    assert accepted.stderr == ""
    plan.write_text(valid_plan())
    rejected = run(checker, plan)
    assert rejected.returncode == 1
    assert 'Program checklist lacks "native audit every "60 minutes""' in rejected.stderr


@pytest.mark.parametrize("harness", ("claude", "copilot", "codex"))
def test_rendered_tick_requires_verification_checkpoint(tmp_path: Path, harness: str) -> None:
    config = load_config(ROOT)
    template = render_file(
        make_environment(), SOURCE.parent.parent / "playbooks/multi-phase-plan.md.j2",
        config.harnesses[harness], config, skill_name="nstack-flow",
    ).split("````markdown\n", 1)[1].split("\n````", 1)[0]
    (tick,) = (line for line in template.splitlines() if line.startswith("- [ ] Use this tick prompt, verbatim."))
    old_tick = (
        '- [ ] Use this tick prompt, verbatim. "Probe every active lane and judge progress by side effects only. '
        'Stand down a stuck lane and dispatch its replacement now. Post a short status message only for a tracked change."'
    )
    checker = render_checker(tmp_path, harness, config)
    plan = tmp_path / "plan.md"
    plan.write_text(template.replace(tick, old_tick))
    obsolete = run(checker, plan)
    diagnostic = 'Program checklist lacks "verification checkpoint to every verification lane"'
    assert obsolete.returncode == 1
    assert diagnostic in obsolete.stderr

    plan.write_text(template)
    updated = run(checker, plan)
    assert diagnostic not in updated.stderr
    assert updated.stderr == "".join(
        line for line in obsolete.stderr.splitlines(keepends=True) if diagnostic not in line
    )
    assert "1 PR sections," in updated.stdout


def test_missing_path_has_usage_and_exit_two(checker: Path) -> None:
    result = subprocess.run([sys.executable, str(checker)], capture_output=True, text=True, check=False)
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr == "Usage: python3 check_plan.py <plan.md>\n"


def test_accepts_valid_plan_and_ignores_extra_arguments(checker: Path, tmp_path: Path) -> None:
    plan = tmp_path / "plan.md"
    plan.write_text(valid_plan())
    result = run(checker, plan, "ignored", "also-ignored")
    expected = json.loads((FIXTURES / "valid.expected.json").read_text())
    assert result.returncode == expected["exit"]
    assert result.stdout == expected["stdout"]
    assert result.stderr == expected["stderr"]


@pytest.mark.parametrize(
    "suffix",
    [
        "```markdown\n## Example only\n```\n",
        "   ```markdown\n## Example only\n   ```\n",
        "```markdown\n## Example only\n````\n",
        "````markdown\n```markdown\n## Example only\n```\n````\n",
        "~~~markdown `info`\n## Example only\n ~~~\n",
        "````markdown\n~~~\n## Example only\n````\n",
    ],
)
def test_fences_ignore_example_headings(checker: Path, tmp_path: Path, suffix: str) -> None:
    plan = tmp_path / "plan.md"
    plan.write_text(valid_plan() + suffix)
    assert run(checker, plan).returncode == 0


@pytest.mark.parametrize("suffix", ["  ", "\t"])
def test_ports_upstream_rejected_suffixed_closers(checker: Path, tmp_path: Path, suffix: str) -> None:
    plan = tmp_path / "plan.md"
    plan.write_text(valid_plan() + f"```markdown\n## Example only\n```{suffix}\n## Example only\n")
    result = run(checker, plan)
    assert result.returncode == 1
    assert '"## Example only" after Close the program is not an appendix' in result.stderr


@pytest.mark.parametrize(
    ("suffix", "diagnostic"),
    [
        ("```markdown\nThis prose has a mid-sentence colon: inside code\n```\nThis prose has a mid-sentence colon: bad.\n", "mid-sentence colon"),
        ("```markdown `invalid`\n## Example only\n```\n", '"## Example only" after Close the program is not an appendix'),
    ],
)
def test_ports_upstream_rejection_cases(checker: Path, tmp_path: Path, suffix: str, diagnostic: str) -> None:
    plan = tmp_path / "plan.md"
    plan.write_text(valid_plan() + suffix)
    result = run(checker, plan)
    assert result.returncode == 1
    assert diagnostic in result.stderr


def test_frontmatter_crlf_bom_and_unicode_digits_preserve_lexical_rules(checker: Path, tmp_path: Path) -> None:
    plan = tmp_path / "plan.md"
    text = "---\r\nkey: value\r\n---\r\n" + valid_plan().replace("Lane 10.", "Lane ١٠.")
    plan.write_bytes(b"\xef\xbb\xbf" + text.encode())
    result = run(checker, plan)
    assert result.returncode == 1
    assert "lanes are [1,2,3,4,5,6,7,8,9], expected 1 to 10" in result.stderr
    assert "live box is not a lane" in result.stderr


def test_large_lane_numbers_use_javascript_number_display(checker: Path, tmp_path: Path) -> None:
    plan = tmp_path / "plan.md"
    plan.write_text(valid_plan().replace("Lane 10.", "Lane 1000000000000000000000."))
    result = run(checker, plan)
    assert result.returncode == 1
    assert "lanes are [1,2,3,4,5,6,7,8,9,1e+21], expected 1 to 10" in result.stderr


@pytest.mark.parametrize(
    "name",
    ("minimal", "trim-and-colon", "line-terminators", "crlf-final-cr"),
)
def test_pinned_node_oracle_fixtures(checker: Path, tmp_path: Path, name: str) -> None:
    plan = tmp_path / "plan.md"
    contents = (FIXTURES / f"{name}.input").read_bytes()
    plan.write_bytes(contents)
    result = run(checker, plan)
    expected = json.loads((FIXTURES / f"{name}.expected.json").read_text())
    assert result.returncode == expected["exit"]
    assert result.stdout == expected["stdout"].replace("<PLAN>", str(plan))
    assert result.stderr == expected["stderr"].replace("<PLAN>", str(plan))
