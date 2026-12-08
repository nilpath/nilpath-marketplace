# Common Patterns

Common patterns for skill authoring: templates, examples, terminology, and new features.

## Template Pattern

Provide output templates for consistent results. Match strictness to the task.

**Strict** — when output format must be exact:

````markdown
## Report Template

Use this exact structure:

```markdown
# [Analysis Title]

## Executive Summary
[One-paragraph overview of key findings]

## Key Findings
- Finding 1 with supporting data
- Finding 2 with supporting data

## Recommendations
1. Specific actionable recommendation
2. Specific actionable recommendation
```
````

**Flexible** — when Codex should adapt based on context:

````markdown
## Report Template

Here is a sensible default, but use your judgment:

```markdown
# [Analysis Title]

## Executive Summary
[Overview]

## Key Findings
[Adapt sections based on what you discover]

## Recommendations
[Tailor to the specific context]
```

Adjust sections as needed for the specific analysis type.
````

Use strict when: compliance reports, standardized formats, automated processing.
Use flexible when: exploratory analysis, context-dependent formatting, creative tasks.

## Examples Pattern

For skills where output quality depends on seeing examples, provide input/output pairs.

````markdown
## Commit Message Format

**Example 1:**
Input: Added user authentication with JWT tokens
Output:
```
feat(auth): implement JWT-based authentication

Add login endpoint and token validation middleware
```

**Example 2:**
Input: Fixed bug where dates displayed incorrectly in reports
Output:
```
fix(reports): correct date formatting in timezone conversion

Use UTC timestamps consistently across report generation
```

Follow this style: `type(scope): brief description`, then a detailed explanation.
````

Use examples when:
- Output format has nuances that text explanations can't capture
- Pattern recognition is easier than rule following
- Examples demonstrate edge cases
- Multi-shot learning improves quality


## Live Context Pattern

Read current state during execution rather than relying on load-time shell substitution:

```markdown
---
name: pr-summary
description: Summarize the current pull request
---

## Pull Request Context

Run these read-only commands using normal permissions:

1. Read the branch: `git branch --show-current`
2. Read the diff: `gh pr diff`
3. Read the changed files: `gh pr diff --name-only`

## Task

Summarize this pull request for a reviewer who hasn't seen it yet.
```


## Invocation Control Pattern


For side-effect workflows you want to trigger manually, create the skill and its manual-only policy sidecar:


```markdown
---
name: deploy
description: Deploy the application to production

---


Deploy the target specified in the user's request to production. Ask for the target if it is missing.


1. Run the test suite
2. Build the application
3. Push to the deployment target
4. Verify the deployment succeeded
```


Add `agents/openai.yaml` inside the `deploy` skill directory:

```yaml
policy:
  allow_implicit_invocation: false
```


Use the [native invocation procedure](native-format.md#invoking) to trigger the skill manually. Invocation control does not authorize deployment or grant tool permissions.


For automatically discoverable background knowledge, use a skill with no manual-only policy. This does not hide the skill from users; this workflow does not prescribe a model-only recipe for Codex.


```yaml
---
name: api-conventions
description: API design patterns for this codebase. Apply when writing or reviewing API endpoints.

---
```

See [native invocation control](native-format.md#invocation-control) for supported policies.

## Arguments Pattern


For skills that operate on a target, read inputs from the user's request and ask for missing values before acting:


**Simple:**

```markdown
---
name: fix-issue
description: Fix a GitHub issue


---


Fix the GitHub issue identified in the user's request following our coding standards. Ask for the issue number if it is missing.

```


Add `agents/openai.yaml` inside the `fix-issue` skill directory:

```yaml
policy:
  allow_implicit_invocation: false
```



**Multiple inputs:**


```markdown
---
name: migrate-component
description: Migrate a component between frameworks

---


Read the component name, source framework, and target framework from the user's request. Ask for any missing inputs, then migrate that component between the specified frameworks.

Preserve all existing behavior and tests.
```

## Consistent Terminology

Choose one term and use it throughout. Inconsistent terminology confuses Codex and reduces quality.

**Good** — consistent usage:
- Always "API endpoint" (not mixing with "URL", "API route", "path")
- Always "field" (not mixing with "box", "element", "control")
- Always "extract" (not mixing with "pull", "get", "retrieve")

**Bad** — inconsistent usage creates confusion:
- Mix "API routes", "URLs", "paths", "endpoints" — are these the same?
- Mix "fields", "boxes", "elements", "controls" — Codex must guess

Implementation:
1. Choose terminology early in skill development
2. Document key terms in a `## Glossary` section if domain is specialized
3. Use find/replace to enforce consistency across all files

## Default with Escape Hatch

Provide one default approach with a single escape hatch for edge cases. Avoid offering many alternatives upfront — it creates decision paralysis.

**Good:**

````markdown
## Quick Start

Use pdfplumber for text extraction:

```python
import pdfplumber
with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```

For scanned PDFs requiring OCR, use pdf2image with pytesseract instead.
````

**Bad** — too many options:

```markdown
## Quick Start

You can use any of these libraries:
- **pypdf**: Good for basic extraction
- **pdfplumber**: Better for tables
- **PyMuPDF**: Faster but more complex
- **pdf2image**: For scanned documents
```

Codex must now research and compare all options before starting.

## Progressive Disclosure Pattern

Keep `SKILL.md` concise by linking to reference files. Codex reads them only when needed.

```markdown
## Advanced Features

**Custom audiences**: See [audiences.md](audiences.md)
**Conversion tracking**: See [conversions.md](conversions.md)
**Budget optimization**: See [budgets.md](budgets.md)
**API reference**: See [api-reference.md](api-reference.md)
```

Benefits: `SKILL.md` stays under 500 lines, Codex only reads relevant references, token usage scales with task complexity.

## Validation Pattern

For skills with validation steps, make validation scripts verbose and specific.

````markdown
## Validation

After making changes, validate immediately:

```bash
python scripts/validate.py output_dir/
```

If validation fails, fix errors before continuing. Validation errors include:

- **Field not found**: "Field 'signature_date' not found. Available: customer_name, order_total"
- **Type mismatch**: "Field 'order_total' expects number, got string"
- **Missing required field**: "Required field 'customer_name' is missing"

Only proceed when validation passes with zero errors.
````

## Checklist Pattern

For complex multi-step workflows, provide a checklist Codex can copy and track.

````markdown
## Workflow

Copy this checklist and check off items as you complete them:

```
- [ ] Step 1: Analyze the form (run analyze_form.py)
- [ ] Step 2: Create field mapping (edit fields.json)
- [ ] Step 3: Validate mapping (run validate_fields.py)
- [ ] Step 4: Fill the form (run fill_form.py)
- [ ] Step 5: Verify output (run verify_output.py)
```

**Step 1: Analyze the form**

Run: `python scripts/analyze_form.py input.pdf`

This extracts form fields and saves to `fields.json`.
````

Benefits: clear progress tracking, prevents skipping steps, easy to resume after interruption.

## Anti-Patterns

**Vague descriptions:**
- `description: Helps with documents` ✗
- `description: Extract text and tables from PDF files. Use when working with PDF files or when the user mentions PDFs.` ✓

**First/second person in description:**
- `description: I can help you process Excel files` ✗
- `description: Processes Excel files and generates reports` ✓

**Directory name doesn't match skill name:**
- Directory `facebook-ads`, name `facebook-ads-manager` ✗
- Directory `manage-facebook-ads`, name `manage-facebook-ads` ✓

**XML tags in skill body:**
- Using `<objective>`, `<quick_start>`, `<workflow>` tags ✗
- Using `## Quick Start`, `## Instructions`, `## Workflow` headings ✓

**Too many options (decision paralysis):**
- Listing 6 library alternatives without a recommendation ✗
- Recommending one default with a single escape hatch ✓

**Deeply nested references:**
- `SKILL.md → advanced.md → details.md` ✗
- `SKILL.md → advanced.md`, `SKILL.md → details.md` ✓

**Windows paths:**
- `scripts\helper.py` ✗
- `scripts/helper.py` ✓

**Side-effect skill without `allow_implicit_invocation: false`:**
- Deploy, commit, or send skills that Codex can trigger automatically ✗
- Same skills with `allow_implicit_invocation: false` so only you trigger them ✓


**Assuming load-time shell substitution:**
- Using <code>!&#96;git status&#96;</code> to inject command output during skill loading ✗
- Instructing Codex to run `git status` during execution with normal permissions ✓

