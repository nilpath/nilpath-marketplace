# authoring-tools

Guidance for authoring native skills on Claude Code, GitHub Copilot CLI, and Codex. Custom-agent authoring remains Claude-only.

Version: **0.9.0**

## Skills

`creating-skills` targets Claude Code, GitHub Copilot CLI, and Codex (`targets: [claude, copilot, codex]`); `creating-agents` targets Claude Code only (`targets: [claude]`). Both skills are manual-only. Invoke them explicitly with the commands below.

| Skill | Claude Code | Copilot CLI | Codex |
| --- | --- | --- | --- |
| creating-skills | `/authoring-tools:creating-skills` | Use the registered command shown in `/skills` | `$creating-skills` |
| creating-agents | `/authoring-tools:creating-agents` | Not distributed | Not distributed |

Both authoring skills are manual-only. Claude and Copilot use `disable-model-invocation: true`; Codex creating-skills uses `policy.allow_implicit_invocation: false` in skill-local `agents/openai.yaml`. Copilot explicit-loading behavior varies by CLI version; retain the flag and report failures rather than bypassing it. Rendered metadata is not proof of runtime enforcement.

The authored skill follows the user's chosen policy. Personal scope is the default unless project scope or an existing supported location is requested. Repository source ownership takes precedence; ordinary consumers need no buildkit dependency. No tool approvals are added by default.

These are source capabilities. Changes reach committed installation trees only through release preparation.

> Generated from this repo's `src/plugins/authoring-tools/` sources — edit there, not in `dist/`.
