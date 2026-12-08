# Native Skill Format

## What Is a Skill

A skill is a directory with a `SKILL.md` file. The `name` field identifies the skill. Invoke it as `$skill-name` or select it from the skill picker. Every SKILL.md has two parts: YAML frontmatter between `---` markers, and markdown content with instructions.

Use **standard markdown headings** for structure. No XML tags.

```markdown
---
name: my-skill
description: What it does and when to use it
---

# My Skill Name

## Quick Start
Immediate actionable guidance...

## Instructions
Step-by-step procedures...

## Examples
Concrete usage examples...
```

## Skill Locations

| Level | Path | Applies to |
|-------|------|-----------|

| Personal | `~/.agents/skills/<skill-name>/SKILL.md` | You, across all projects |
| Project | `.agents/skills/<skill-name>/SKILL.md` | This project only |

| Plugin | Configured skill component directory | Where plugin is enabled |



Codex discovers project skills along the repository path.


## Frontmatter


| Field | Required | Description |
|-------|----------|-------------|
| `name` | Our convention: required | Lowercase letters, numbers, hyphens only (max 64 chars). Matches the directory name. Invoke with `$skill-name` or the skill picker. |
| `description` | Our convention: required | What it does and when to use it (third person, at most 1,024 characters). |

Invocation policy belongs in skill-local `agents/openai.yaml`, not in `SKILL.md` frontmatter:

| Field | Required | Description |
|-------|----------|-------------|
| `policy.allow_implicit_invocation` | No | Set to `false` for manual-only invocation. Use for side-effect workflows. |


## Invocation control


The `policy.allow_implicit_invocation` field in skill-local `agents/openai.yaml` controls whether Codex can invoke a skill automatically:

| Skill-local policy | You can invoke | Codex can invoke automatically |
|--------------------|:--------------:|:-----------------:|
| (default) | Yes | Yes |
| `policy.allow_implicit_invocation: false` | Yes | No |

Use `allow_implicit_invocation: false` under `policy` in skill-local `agents/openai.yaml` for workflows with side effects you want to control manually (commit, deploy, send-slack).


## Arguments


Read inputs from the user's request. If a required input is missing, ask for it before acting. Do not promise substitution of `$ARGUMENTS`, named `$variables`, or Claude session variables. Resolve bundled resources relative to the installed skill location provided by the client.



### Multiple Inputs Example


```markdown
---
name: migrate-component
description: Migrate a component between frameworks

---


Read the component name, source framework, and target framework from the user's request. Ask for any missing inputs, then migrate that component between the specified frameworks.

Preserve all existing behavior and tests.
```


Invoke `$migrate-component` with a request to migrate `SearchBar` from `React` to `Vue`.



### Issue Input Example


```markdown
---
name: fix-issue
description: Fix a GitHub issue


---


Fix the GitHub issue identified in the user's request following our coding standards. Ask for the issue number if it is missing.


1. Read the issue description
2. Understand the requirements
3. Implement the fix
4. Write tests
5. Create a commit
```


Add `agents/openai.yaml` inside the `fix-issue` skill directory:

```yaml
policy:
  allow_implicit_invocation: false
```




## Progressive Disclosure

Keep `SKILL.md` under 500 lines. Reference supporting files from `SKILL.md`:

```
my-skill/
├── SKILL.md           # Main instructions (required)
├── reference.md       # Detailed docs — loaded when needed
├── examples.md        # Usage examples — loaded when needed
└── scripts/
    └── helper.sh      # Executed, not loaded into context
```

Reference files from `SKILL.md` so Codex knows what they contain and when to load them:

```markdown
## Additional Resources

For complete API details, see [reference.md](reference.md).
For usage examples, see [examples.md](examples.md).
```




## Tool approvals

Emit no tool approval list or invented permission metadata. Codex sandbox and approval settings govern execution. A skill and its sidecar do not bypass them.


## Invoking


Invoke an ordinary skill as `$skill-name`, or use the skill picker. Explicitly invoke this authoring workflow as `$creating-skills`.


Test explicit invocation, an appropriate implicit request for automatic skills, and a negative implicit request for manual-only skills in fresh sessions. Inspect actual tool calls, loaded references, and output files. Do not report a rendered flag as proven enforcement.

## Sources


- [Codex skills](https://developers.openai.com/codex/skills)

- [Agent Skills specification](https://agentskills.io/specification)
