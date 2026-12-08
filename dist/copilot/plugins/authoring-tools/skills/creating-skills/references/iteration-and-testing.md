<overview>
Skills improve through iteration and testing. This reference covers evaluation-driven development, GitHub Copilot CLI A/B testing patterns, and XML structure validation during testing.
</overview>

<evaluation_driven_development>
<principle>
Create evaluations BEFORE writing extensive documentation. This ensures your skill solves real problems rather than documenting imagined ones.
</principle>

<workflow>
<step_1>
**Identify gaps**: Run GitHub Copilot CLI on representative tasks without a skill. Document specific failures or missing context.
</step_1>

<step_2>
**Create evaluations**: Build three scenarios that test these gaps.
</step_2>

<step_3>
**Establish baseline**: Measure GitHub Copilot CLI's performance without the skill.
</step_3>

<step_4>
**Write minimal instructions**: Create just enough content to address the gaps and pass evaluations.
</step_4>

<step_5>
**Iterate**: Execute evaluations, compare against baseline, and refine.
</step_5>
</workflow>

<evaluation_structure>
```json
{
  "skills": ["pdf-processing"],
  "query": "Extract all text from this PDF file and save it to output.txt",
  "files": ["test-files/document.pdf"],
  "expected_behavior": [
    "Successfully reads the PDF file using appropriate library",
    "Extracts text content from all pages without missing any",
    "Saves extracted text to output.txt in clear, readable format"
  ]
}
```
</evaluation_structure>
</evaluation_driven_development>

<iterative_development_with_claude>
<principle>
The most effective skill development uses GitHub Copilot CLI itself. Work with "GitHub Copilot CLI A" (expert who helps refine) to create skills used by "GitHub Copilot CLI B" (agent executing tasks).
</principle>

<creating_skills>
<workflow>
<step_1>
**Complete task without skill**: Work through problem with GitHub Copilot CLI A, noting what context you repeatedly provide.
</step_1>

<step_2>
**Ask GitHub Copilot CLI A to create skill**: "Create a skill that captures this pattern we just used"
</step_2>

<step_3>
**Review for conciseness**: Remove unnecessary explanations.
</step_3>

<step_4>
**Improve architecture**: Organize content with progressive disclosure.
</step_4>

<step_5>
**Test with GitHub Copilot CLI B**: Use fresh instance to test on real tasks.
</step_5>

<step_6>
**Iterate based on observation**: Return to GitHub Copilot CLI A with specific issues observed.
</step_6>
</workflow>

<insight>
GitHub Copilot CLI models understand skill format natively. Simply ask GitHub Copilot CLI to create a skill and it will generate properly structured SKILL.md content.
</insight>
</creating_skills>

<improving_skills>
<workflow>
<step_1>
**Use skill in real workflows**: Give GitHub Copilot CLI B actual tasks.
</step_1>

<step_2>
**Observe behavior**: Where does it struggle, succeed, or make unexpected choices?
</step_2>

<step_3>
**Return to GitHub Copilot CLI A**: Share observations and current SKILL.md.
</step_3>

<step_4>
**Review suggestions**: GitHub Copilot CLI A might suggest reorganization, stronger language, or workflow restructuring.
</step_4>

<step_5>
**Apply and test**: Update skill and test again.
</step_5>

<step_6>
**Repeat**: Continue based on real usage, not assumptions.
</step_6>
</workflow>

<what_to_watch_for>
- **Unexpected exploration paths**: Structure might not be intuitive
- **Missed connections**: Links might need to be more explicit
- **Overreliance on sections**: Consider moving frequently-read content to main SKILL.md
- **Ignored content**: Poorly signaled or unnecessary files
- **Critical metadata**: The name and description in your skill's metadata are critical for discovery
</what_to_watch_for>
</improving_skills>
</iterative_development_with_claude>

<model_testing>

<principle>
Test with all models you plan to use. Different models have different strengths and need different levels of detail.

Use a direct chat question to the user (wait for their reply before continuing) to ask which models the user wants to test with, offering the configured models below as suggestions. Wait for their choice before testing. Record the actual client version and model for each run.
</principle>

<small_model_testing>
**Small model** (`claude-haiku-4-5`)

Questions to ask:
- Does the skill provide enough guidance?
- Are examples clear and complete?
- Do implicit assumptions become explicit?
- Does the small model need more structure?

The small model benefits from:
- More explicit instructions
- Complete examples (no partial code)
- Clear success criteria
- Step-by-step workflows
</small_model_testing>

<medium_model_testing>
**Medium model** (`claude-sonnet-5`)

Questions to ask:
- Is the skill clear and efficient?
- Does it avoid over-explanation?
- Are workflows well-structured?
- Does progressive disclosure work?

The medium model benefits from:
- Balanced detail level
- Markdown structure for clarity
- Progressive disclosure
- Concise but complete guidance
</medium_model_testing>

<large_model_testing>
**Large model** (`claude-opus-5-5` -> `claude-sonnet-5`)

Questions to ask:
- Does the skill avoid over-explaining?
- Can the large model infer obvious steps?
- Are constraints clear?
- Is context minimal but sufficient?

The large model benefits from:
- Concise instructions
- Principles over procedures
- High degrees of freedom
- Trust in reasoning capabilities
</large_model_testing>

<balancing_across_models>
What works for a large model might need more detail for a small model. Aim for instructions that work well across all target models. Find the balance that serves your target audience.

See [core-principles.md](core-principles.md) for model testing examples.
</balancing_across_models>
</model_testing>

<structure_validation>
<principle>
During testing, validate that your skill's Markdown structure is correct and complete.

Use Markdown headings only, with no XML section tags, for authored skills.
</principle>

<validation_checklist>
After updating a skill, verify:

<required_sections_present>
- ✅ The title and overview define what the skill does
- ✅ A Quick Start section provides immediate guidance
- ✅ A Success Criteria or Guidelines section defines completion
</required_sections_present>

<markdown_headings>
- ✅ Body sections use Markdown headings
- ✅ Headings clearly identify each section's purpose
- ✅ Markdown formatting is preserved (bold, italic, lists, code blocks)
</markdown_headings>

<proper_structure>
- ✅ Heading levels follow a clear hierarchy
- ✅ Code fences are properly closed
- ✅ Nested examples do not break the surrounding structure
</proper_structure>

<conditional_sections_appropriate>
- ✅ Additional sections match skill complexity
- ✅ Simple skills use required sections only
- ✅ Complex skills add appropriate conditional sections
- ✅ No over-engineering or under-specifying
</conditional_sections_appropriate>

<reference_files_check>
- ✅ Reference files also use Markdown section structure
- ✅ Links to reference files are correct
- ✅ References are one level deep from SKILL.md
</reference_files_check>
</validation_checklist>

<testing_structure_during_iteration>
When iterating on a skill:

1. Make changes to section structure
2. **Validate structure** (check headings, code fences, completeness)
3. Test with GitHub Copilot CLI on representative tasks
4. Observe if the structure aids or hinders GitHub Copilot CLI's understanding
5. Iterate structure based on actual performance
</testing_structure_during_iteration>
</structure_validation>

<observation_based_iteration>
<principle>
Iterate based on what you observe, not what you assume. Real usage reveals issues assumptions miss.
</principle>

<observation_categories>
<what_claude_reads>
Which sections does GitHub Copilot CLI actually read? Which are ignored? This reveals:
- Relevance of content
- Effectiveness of progressive disclosure
- Whether section names are clear
</what_claude_reads>

<where_claude_struggles>
Which tasks cause confusion or errors? This reveals:
- Missing context
- Unclear instructions
- Insufficient examples
- Ambiguous requirements
</where_claude_struggles>

<where_claude_succeeds>
Which tasks go smoothly? This reveals:
- Effective patterns
- Good examples
- Clear instructions
- Appropriate detail level
</where_claude_succeeds>

<unexpected_behaviors>
What does GitHub Copilot CLI do that surprises you? This reveals:
- Unstated assumptions
- Ambiguous phrasing
- Missing constraints
- Alternative interpretations
</unexpected_behaviors>
</observation_categories>

<iteration_pattern>
1. **Observe**: Run GitHub Copilot CLI on real tasks with current skill
2. **Document**: Note specific issues, not general feelings
3. **Hypothesize**: Why did this issue occur?
4. **Fix**: Make targeted changes to address specific issues
5. **Test**: Verify fix works on same scenario
6. **Validate**: Ensure fix doesn't break other scenarios
7. **Repeat**: Continue with next observed issue
</iteration_pattern>
</observation_based_iteration>

<progressive_refinement>
<principle>
Skills don't need to be perfect initially. Start minimal, observe usage, add what's missing.
</principle>

<initial_version>
Start with:
- Valid YAML frontmatter
- Markdown sections for the objective, quick start, and success criteria
- Minimal working example
- Basic success criteria

Skip initially:
- Extensive examples
- Edge case documentation
- Advanced features
- Detailed reference files
</initial_version>

<iteration_additions>
Add through iteration:
- Examples when patterns aren't clear from description
- Edge cases when observed in real usage
- Advanced features when users need them
- Reference files when SKILL.md approaches 500 lines
- Validation scripts when errors are common
</iteration_additions>

<benefits>
- Faster to initial working version
- Additions solve real needs, not imagined ones
- Keeps skills focused and concise
- Progressive disclosure emerges naturally
- Documentation stays aligned with actual usage
</benefits>
</progressive_refinement>

<testing_discovery>
<principle>
Test that GitHub Copilot CLI can discover and use your skill when appropriate.
</principle>

<discovery_testing>
<test_description>
Test if GitHub Copilot CLI loads your skill when it should:

1. Start fresh conversation (GitHub Copilot CLI B)
2. Ask question that should trigger skill
3. Check if skill was loaded
4. Verify skill was used appropriately
</test_description>

<description_quality>
If skill isn't discovered:
- Check description includes trigger keywords
- Verify description is specific, not vague
- Ensure description explains when to use skill
- Test with different phrasings of the same request

The description is GitHub Copilot CLI's primary discovery mechanism.
</description_quality>
</discovery_testing>
</testing_discovery>

<common_iteration_patterns>
<pattern name="too_verbose">
**Observation**: Skill works but uses lots of tokens

**Fix**:
- Remove obvious explanations
- Assume GitHub Copilot CLI knows common concepts
- Use examples instead of lengthy descriptions
- Move advanced content to reference files
</pattern>

<pattern name="too_minimal">
**Observation**: GitHub Copilot CLI makes incorrect assumptions or misses steps

**Fix**:
- Add explicit instructions where assumptions fail
- Provide complete working examples
- Define edge cases
- Add validation steps
</pattern>

<pattern name="poor_discovery">
**Observation**: Skill exists but GitHub Copilot CLI doesn't load it when needed

**Fix**:
- Improve description with specific triggers
- Add relevant keywords
- Test description against actual user queries
- Make description more specific about use cases
</pattern>

<pattern name="unclear_structure">
**Observation**: GitHub Copilot CLI reads wrong sections or misses relevant content

**Fix**:
- Use clearer headings
- Reorganize content hierarchy
- Move frequently-needed content earlier
- Add explicit links to relevant sections
</pattern>

<pattern name="incomplete_examples">
**Observation**: GitHub Copilot CLI produces outputs that don't match expected pattern

**Fix**:
- Add more examples showing pattern
- Make examples more complete
- Show edge cases in examples
- Add anti-pattern examples (what not to do)
</pattern>
</common_iteration_patterns>

<iteration_velocity>
<principle>
Small, frequent iterations beat large, infrequent rewrites.
</principle>

<fast_iteration>
**Good approach**:
1. Make one targeted change
2. Test on specific scenario
3. Verify improvement
4. Commit change
5. Move to next issue

Total time: Minutes per iteration
Iterations per day: 10-20
Learning rate: High
</fast_iteration>

<slow_iteration>
**Problematic approach**:
1. Accumulate many issues
2. Make large refactor
3. Test everything at once
4. Debug multiple issues simultaneously
5. Hard to know what fixed what

Total time: Hours per iteration
Iterations per day: 1-2
Learning rate: Low
</slow_iteration>

<benefits_of_fast_iteration>
- Isolate cause and effect
- Build pattern recognition faster
- Less wasted work from wrong directions
- Easier to revert if needed
- Maintains momentum
</benefits_of_fast_iteration>
</iteration_velocity>

<success_metrics>
<principle>
Define how you'll measure if the skill is working. Quantify success.
</principle>

<objective_metrics>
- **Success rate**: Percentage of tasks completed correctly
- **Token usage**: Average tokens consumed per task
- **Iteration count**: How many tries to get correct output
- **Error rate**: Percentage of tasks with errors
- **Discovery rate**: How often skill loads when it should
</objective_metrics>

<subjective_metrics>
- **Output quality**: Does output meet requirements?
- **Appropriate detail**: Too verbose or too minimal?
- **GitHub Copilot CLI confidence**: Does GitHub Copilot CLI seem uncertain?
- **User satisfaction**: Does skill solve the actual problem?
</subjective_metrics>

<tracking_improvement>
Compare metrics before and after changes:
- Baseline: Measure without skill
- Initial: Measure with first version
- Iteration N: Measure after each change

Track which changes improve which metrics. Double down on effective patterns.
</tracking_improvement>
</success_metrics>
