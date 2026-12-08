# Native Skill Format

## What Is a Skill

A skill is a directory with a `SKILL.md` file. Invoke a skill with its registered slash command. Use `/skills` to inspect installed skills and confirm the command name, including any plugin namespace. Every SKILL.md has two parts: YAML frontmatter between `---` markers, and markdown content with instructions.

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

| Personal | `~/.copilot/skills/<skill-name>/SKILL.md` | You, across all projects |
| Project | `.github/skills/<skill-name>/SKILL.md` | This project only |

| Plugin | `<plugin>/skills/<skill-name>/SKILL.md` | Where plugin is enabled |



Copilot CLI also discovers supported `.agents/skills` and `.claude/skills` locations.


## Frontmatter


| Field | Required | Description |
|-------|----------|-------------|
| `name` | Our convention: required | Lowercase letters, numbers, hyphens only (max 64 chars). Matches the directory name. Inspect `/skills` to confirm the registered slash command, including any plugin namespace. |
| `description` | Our convention: required | What it does and when to use it (third person, at most 1,024 characters). |
| `disable-model-invocation` | No | `true` prevents GitHub Copilot CLI from auto-loading this skill. Use for side-effect workflows. |


## Invocation control


The `disable-model-invocation` field controls whether GitHub Copilot CLI can invoke a skill automatically:

| Frontmatter | You can invoke | GitHub Copilot CLI can invoke automatically |
|-------------|:--------------:|:-----------------:|
| (default) | Yes | Yes |
| `disable-model-invocation: true` | Yes | No |

Use `disable-model-invocation: true` for workflows with side effects you want to control manually (commit, deploy, send-slack).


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


Invoke the registered `migrate-component` slash command with a request to migrate `SearchBar` from `React` to `Vue`. Confirm the command name in `/skills`, including any plugin namespace.



### Issue Input Example


```markdown
---
name: fix-issue
description: Fix a GitHub issue

disable-model-invocation: true


---


Fix the GitHub issue identified in the user's request following our coding standards. Ask for the issue number if it is missing.


1. Read the issue description
2. Understand the requirements
3. Implement the fix
4. Write tests
5. Create a commit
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

Reference files from `SKILL.md` so GitHub Copilot CLI knows what they contain and when to load them:

```markdown
## Additional Resources

For complete API details, see [reference.md](reference.md).
For usage examples, see [examples.md](examples.md).
```




## Tool approvals

Emit no `allowed-tools`, tool lists, or blanket shell approvals. This marketplace's Copilot skill-approval emission remains gated. Test harmless script execution under ordinary CLI permissions, and stop on denial rather than broadening permissions.


## Invoking


Use `/skills` to inspect installed skills, then use the registered creating-skills slash command. Plugin registration may use `authoring-tools:creating-skills`; confirm the name in the installed CLI rather than assuming an unqualified alias. A slash string in a noninteractive prompt is not proof of command expansion.


Test explicit invocation, an appropriate implicit request for automatic skills, and a negative implicit request for manual-only skills in fresh sessions. Inspect actual tool calls, loaded references, and output files. Do not report a rendered flag as proven enforcement.

## Sources


- [Copilot CLI skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)

- [Agent Skills specification](https://agentskills.io/specification)
