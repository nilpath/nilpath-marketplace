---
name: creating-skills
description: Expert guidance for creating, writing, and refining GitHub Copilot CLI Skills. Invoke explicitly to author new skills, improve existing skills, or understand skill structure and best practices.
disable-model-invocation: true
---

# Creating Agent Skills


This skill teaches how to create effective GitHub Copilot CLI Skills following GitHub's official skill documentation.

Invoke explicitly with the registered creating-skills slash command. Inspect `/skills` and confirm the command name, including any plugin namespace. Do not load this skill automatically.


## Core Principles

### 1. Skills Are Prompts

All prompting best practices apply. Be clear, be direct. Assume GitHub Copilot CLI is smart - only add context GitHub Copilot CLI doesn't have.

### 2. Standard Markdown Format

Use YAML frontmatter + markdown body. **No XML tags** - use standard markdown headings.

```markdown
---
name: my-skill-name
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

### 3. Progressive Disclosure

Keep SKILL.md under 500 lines. Split detailed content into reference files. Load only what's needed.

```
my-skill/
├── SKILL.md              # Entry point (required)
├── reference.md          # Detailed docs (loaded when needed)
├── examples.md           # Usage examples
└── scripts/              # Utility scripts (executed, not loaded)
```

### 4. Effective Descriptions

The description field enables skill discovery. Include both what the skill does AND when to use it. Write in third person.

**Good:**
```yaml
description: Extracts text and tables from PDF files, fills forms, merges documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

**Bad:**
```yaml
description: Helps with documents
```

## Skill Structure

### Frontmatter Fields


Our convention treats `name` and `description` as **required** for discoverability.

| Field | Convention | Description |
|-------|------------|-------------|
| `name` | Required | Lowercase letters, numbers, hyphens only (max 64 chars). Matches the directory name. Inspect `/skills` to confirm the registered slash command, including any plugin namespace. |
| `description` | Required | What it does AND when to use it (third person, at most 1,024 characters). |
| `disable-model-invocation` | No | `true` prevents GitHub Copilot CLI from auto-loading. Use for side-effect workflows (commit, deploy). |


### Naming Conventions

Use **gerund form** (verb + -ing) for skill names:

- `processing-pdfs`
- `analyzing-spreadsheets`
- `generating-commit-messages`
- `reviewing-code`


Avoid: `helper`, `utils`, `tools`, and any names reserved by GitHub Copilot CLI.


### Body Structure

Use standard markdown headings:

```markdown
# Skill Name

## Quick Start
Fastest path to value...

## Instructions
Core guidance GitHub Copilot CLI follows...

## Examples
Input/output pairs showing expected behavior...

## Advanced Features
Additional capabilities (link to reference files)...

## Guidelines
Rules and constraints...
```

## What Would You Like To Do?

1. **Create new skill** - Build from scratch
2. **Audit existing skill** - Check against best practices
3. **Add component** - Add workflow/reference/example
4. **Get guidance** - Understand skill design

## Routing

| Intent | Workflow |
| --- | --- |
| Create a new skill | [Create new skill](workflows/create-new-skill.md) |
| Create full-lifecycle domain expertise | [Create domain expertise](workflows/create-domain-expertise-skill.md) |
| Understand structure or choose an approach | [Get guidance](workflows/get-guidance.md) |
| Audit structure and quality | [Audit skill](workflows/audit-skill.md) |
| Verify external claims and freshness | [Verify skill](workflows/verify-skill.md) |
| Split an existing skill into a router | [Upgrade to router](workflows/upgrade-to-router.md) |
| Add a procedure | [Add workflow](workflows/add-workflow.md) |
| Add shared knowledge | [Add reference](workflows/add-reference.md) |
| Add reusable executable code | [Add script](workflows/add-script.md) |
| Add an output template | [Add template](workflows/add-template.md) |

Read the selected workflow and its required reading, then follow its process.

## Creating a New Skill

### Step 1: Choose Type

**Simple skill (single file):**
- Under 500 lines
- Self-contained guidance
- No complex workflows

**Progressive disclosure skill (multiple files):**
- SKILL.md as overview
- Reference files for detailed docs
- Scripts for utilities

### Step 2: Create SKILL.md

````markdown
---
name: your-skill-name
description: [What it does]. Use when [trigger conditions].
---

# Your Skill Name

## Quick Start

[Immediate actionable example]

```[language]
[Code example]
```

## Instructions

[Core guidance]

## Examples

**Example 1:**
Input: [description]
Output:
```
[result]
```

## Guidelines

- [Constraint 1]
- [Constraint 2]
````

### Step 3: Add Reference Files (If Needed)

Link from SKILL.md to detailed content:

```markdown
For API reference, see [REFERENCE.md](REFERENCE.md).
For form filling guide, see [FORMS.md](FORMS.md).
```

Keep references **one level deep** from SKILL.md.

### Step 4: Add Scripts (If Needed)

Scripts execute without loading into context:

````markdown
## Utility Scripts

Extract fields:
```bash
python scripts/analyze.py input.pdf > fields.json
```
````

### Step 5: Test With Real Usage

1. Test with actual tasks, not test scenarios
2. Observe where GitHub Copilot CLI struggles
3. Refine based on real behavior
4. Use a direct chat question to the user (wait for their reply before continuing) to ask which models the user wants to test with. Suggest **Small model** (`claude-haiku-4-5`), **Medium model** (`claude-sonnet-5`), and **Large model** (`claude-opus-5-5` -> `claude-sonnet-5`), including any fallback alternatives. Wait for the user's choice before testing; do not select a fallback automatically.

## Auditing Existing Skills

Check against this rubric:

- [ ] Valid YAML frontmatter (`name` + `description` present — our required convention)
- [ ] Description includes trigger keywords (third person, specific)
- [ ] Uses standard markdown headings (not XML tags)

- [ ] `disable-model-invocation: true` set for side-effect workflows (deploy, commit, send)

- [ ] SKILL.md under 500 lines
- [ ] References one level deep
- [ ] Examples are concrete, not abstract
- [ ] Consistent terminology
- [ ] No time-sensitive information
- [ ] Scripts handle errors explicitly

- [ ] No separate command file created to invoke the skill (use its registered slash command)


## Common Patterns

### Template Pattern

Provide output templates for consistent results:

````markdown
## Report Template

```markdown
# [Analysis Title]

## Executive Summary
[One paragraph overview]

## Key Findings
- Finding 1
- Finding 2

## Recommendations
1. [Action item]
2. [Action item]
```
````

### Workflow Pattern

For complex multi-step tasks:

````markdown
## Migration Workflow

Copy this checklist:

```
- [ ] Step 1: Backup database
- [ ] Step 2: Run migration script
- [ ] Step 3: Validate output
- [ ] Step 4: Update configuration
```

**Step 1: Backup database**
Run: `./scripts/backup.sh`
...
````

### Conditional Pattern

Guide through decision points:

```markdown
## Choose Your Approach

**Creating new content?** Follow "Creation workflow" below.
**Editing existing?** Follow "Editing workflow" below.
```

## Anti-Patterns to Avoid

- **XML tags in body** - Use markdown headings instead
- **Vague descriptions** - Be specific with trigger keywords
- **Deep nesting** - Keep references one level from SKILL.md
- **Too many options** - Provide a default with escape hatch
- **Windows paths** - Always use forward slashes
- **Punting to GitHub Copilot CLI** - Scripts should handle errors
- **Time-sensitive info** - Use "old patterns" section instead

## Reference Files

For detailed guidance, see:

- [native-format.md](references/native-format.md) - Native destinations, frontmatter, invocation, arguments, and approvals

- [best-practices.md](references/best-practices.md) - Skill authoring best practices

## Success Criteria

A well-structured skill:
- Has valid YAML frontmatter with descriptive name and description
- Uses standard markdown headings (not XML tags)
- Keeps SKILL.md under 500 lines
- Links to reference files for detailed content
- Includes concrete examples with input/output pairs
- Has been tested with real usage

Sources:

- [Copilot CLI skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- [Agent Skills specification](https://agentskills.io/specification)

