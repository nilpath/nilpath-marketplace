# Rationale template

The prose alongside the scratch type sketch. Keep it proportionate to the change. Sentence-case headings, no boilerplate. Replace the italic notes with actual content. This package informs approval. It does not authorize implementation.

## Problem

*One paragraph. What we're trying to do, and what about the existing system or constraints makes the shape non-obvious. If [Phase A](../SKILL.md#phase-a-ground-the-problem) surfaced constraints the design must honor (existing types to interop with, callers we can't break, invariants that crossed our boundary), name them here so the reader sees the same constraints you saw.*

## Usage (caller's view)

*Write this first, before the type sketch. Show the README or quickstart the consumer reads, plus two or three realistic call sites in their own code. What they import, what they call, what comes back. The type sketch in [Shape](#shape) is derived from this. The two must agree. When they diverge, reconcile the sketch to the usage, not the reverse. The caller's experience is the spec. The types serve it.*

*Show current and desired behavior in a concrete example.*

*Then show the boundary view per [change views](../../nstack-flow/references/change-views.md).*

## Change map

*Name the actual files and functions to change, why each changes, and the scope excluded from this proposal. Do not describe illustrative edits as already applied.*

*Add the structure view per change views.*

## Shape

*The recommended architecture. Data structures first. Then how data flows through the signatures. Name the load-bearing decisions. State which invariants are encoded in types, where validation lives, and what the system deliberately does not do. Judge interface depth explicitly. State what complexity the public surface hides, what remains exposed to callers, and why the interface is no larger than needed. Cite the principle behind each decision (e.g., `per boundary-discipline`). Don't restate it.*

*Put the data view per change views before the type sketch.*

*Include the central illustrative diff. Keep it in scratch, not product files.*

## Synthesis decision

*Filled in by [candidate-graft](../../candidate-graft/SKILL.md). Records which candidate became the base and why, what was adapted from each of the others, and what was rejected and why.*

## New constructs

*Filled in by the necessity pass in [Phase B](../SKILL.md#phase-b-sketch). One row for every new class, type alias, function, method, option, and file in the sketch. A row with no requirement means the construct is deleted, not defended, unless it is a type that passes the two tests in Phase B. List each cut below the table with its reason.*

| Construct | Requirement that needs it, or the existing shape it names | What fails without it |
| --- | --- | --- |

## Tradeoffs accepted

*One bullet per tradeoff the chosen shape makes. Form: "we accept X in exchange for Y." Name anything a future reader might mistake for an oversight, including things that look like premature optimization or premature simplification.*

## Alternatives considered

*Required. Name at least one concrete alternative shape, with one line on why it lost. Judge each alternative on interface depth, not implementation simplicity alone. Name the complexity it exposes to callers and the complexity it hides. Two or three alternatives belong here when the design space had real contenders. One is fine when the constraints forced the answer, with the conclusion phrased as "this was the only viable shape because..." Avoid listing flavors of the same shape. This section covers design alternatives the chosen shape considered and rejected, not other runner candidates.*

## Open questions and risks

*Things you noticed during the sketch that the human needs to weigh in on, and risks worth flagging before implementation starts. Phrase as questions, not assertions, so the human's answer is the resolution rather than a comment.*

## Next implementation step

*The first thing to build after Phase C or caller approval, or within an explicit covering implementation grant. A nested architect returns this package to its caller without implementing.*

## Verification

*Name observable behavior checks, the smallest covering tests, and known limits. Distinguish existing evidence from checks planned after approval.*
