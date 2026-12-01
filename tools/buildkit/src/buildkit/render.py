"""Jinja rendering of authored sources."""

from __future__ import annotations

from pathlib import Path

from jinja2 import Environment, StrictUndefined
from jinja2.sandbox import SandboxedEnvironment

from .config import HarnessConfig, SourceConfig
from .toolmap import translate_tools


def make_environment() -> Environment:
    return SandboxedEnvironment(
        undefined=StrictUndefined,
        keep_trailing_newline=True,
        autoescape=False,
    )


def _ref_parts(ref: str) -> dict:
    """Split a qualified component ref into format fields.

    'engineering-workflow:review:code-reviewer' -> plugin/category/name
    'git-tools:git-commits'                     -> plugin/name
    'code-reviewer'                             -> name only
    """
    parts = ref.split(":")
    return {"full": ref, "name": parts[-1], "plugin": parts[0] if len(parts) > 1 else ""}


def _prose_helpers(harness: HarnessConfig) -> dict:
    """Build the harness-specific prose helpers exposed to templates."""
    prose = harness.prose

    def spawn(ref: str) -> str:
        return prose["spawn"].format(**_ref_parts(ref))

    def skill_ref(ref: str) -> str:
        return prose["skill"].format(**_ref_parts(ref))

    def launch(ref: str, tag: str) -> str:
        """A subagent launch carrying `tag` where the harness's spawn call puts its label."""
        return prose["launch"].format(**_ref_parts(ref), tag=tag)

    helpers: dict = {"spawn": spawn, "skill_ref": skill_ref, "launch": launch}
    for key, value in prose.items():
        if key not in ("spawn", "skill", "launch"):
            helpers[key] = value  # plain snippets, e.g. todo, ask_user
    return helpers


def render_text(
    env: Environment,
    text: str,
    harness: HarnessConfig,
    cfg: SourceConfig,
    *,
    skill_name: str | None = None,
) -> str:
    def skill_tools(entries: list[str]) -> list[str]:
        translated, warnings = translate_tools(entries, harness, cfg, kind="skill")
        if not harness.frontmatter_schema("skill").get("key_for_tools"):
            return []
        if warnings:
            raise ValueError(f"{harness.id} skill tool example: {'; '.join(warnings)}")
        return translated

    context = {
        "harness": harness.id,
        "marketplace": cfg.marketplace,
        **_prose_helpers(harness),
        "model_map": harness.model_map,
        "skill_tools": skill_tools,
    }
    if skill_name is not None:
        context["skill_name"] = skill_name
        context["skill_root"] = harness.skill_root_template.format(skill_name=skill_name)
    return env.from_string(text).render(**context)


def render_file(
    env: Environment,
    path: Path,
    harness: HarnessConfig,
    cfg: SourceConfig,
    *,
    skill_name: str | None = None,
) -> str:
    return render_text(
        env, path.read_text(), harness, cfg, skill_name=skill_name
    )
