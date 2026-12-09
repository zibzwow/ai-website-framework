# Editorial production — Writer → Editor → verification

Status: draft for review. This workflow is a content subtask within authorized site development or maintenance. Follow the stage gates in [orchestration](orchestration.md); the main [development](03-development.md), [integrated QA](04-quality-assurance.md) and [release](05-release.md) workflows govern lifecycle gates. Do not start full Development from a partial Concept draft.

## Inputs

- Approved Blueprint and relevant decisions (or explicit limited draft scope).
- Project Brief, selected knowledge snapshots and scoped claim/source references.
- [Editorial standard](../standards/editorial.md), selected [profile](../standards/editorial-profiles.md), [knowledge standard](../standards/knowledge.md), [SEO standard](../standards/seo.md) and applicable [SEO map/workflow](seo-production.md).
- Current page source for maintenance, and any approved fixed text, metadata or assets.

Read actual inputs; identify gaps and current revisions before drafting. Do not require the specialist to produce individual writing prompts.

## Pass 1 — Writer

For each page identify the reader task, essential information, supported specific details, relationships, material conditions and what belongs on another page. Map relevant evidence needs before drafting. Produce a complete useful draft within the Blueprint; answer early, prioritize subject-specific depth and choose structures that serve comprehension. Record material claims and supporting references in a compact project-local trace. Do not output hidden reasoning; record only the evidence/coverage map and concrete decisions.

Review the draft for unsupported claims, repetitive or empty paragraphs and intent gaps. Save the draft or immutable revision before editing when write access exists, preserving ability to compare and recover. Avoid unnecessary duplicate copies of source documents; a version-controlled source revision or retained local draft suffices. If persistence fails, disclose it.

## Pass 2 — Editor

Read the actual completed draft as a subject-matter editor. Compare it to the approved intent, profile, source evidence and material constraints. Remove redundant explanations and forced transitions, consolidate overlapping content, give important facts appropriate attention, improve clarity and natural expression. Change only passages with a clear editorial benefit; do not rewrite good text for novelty. Preserve precise terminology, source links, dates, facts, uncertainty, geographic conditions, reader task, approved wording and tone.

If a factual concern is found, check the evidence or flag it for correction; never preserve a known false statement merely because it was in the draft. New claims require applicable evidence. Changes to approved scope or protected decisions follow governance. A stylistic request is not permission to remove material limitations or disclosures. Record significant edits and unresolved issues; do not require approval for every ordinary revision.

One agent can perform these two distinct passes, including by page or coherent batch. An additional agent/model is optional where available and authorized, not a hard dependency. Do not fabricate an external reviewer, blind test, or independent verification.

## Pass 3 — Verification and site-wide review

Inspect the final actual rendered text or source content that will be built; verify it is the reviewed revision. Check every material page against the Blueprint and scoped knowledge. Compare material claim and source references, conditions, dates, and actual citation links. Review intent and topic coverage, local language, utility, coherent style, cross-page duplication and consistency. Read representative shared elements in page context; don't confuse common navigation with redundant body copy.

Record concrete findings, their severity, exact location, evidence and correction. For each page distinguish PASS, FAIL, BLOCKED or NOT_RUN; a style-only optional improvement need not block an otherwise verified pass. Unsupported material claims, missing required coverage, misleading identity, absent applicable checks and unresolved material source/rights issues block the affected acceptance. Fix authorized issues and recheck actual changed pages; check cross-page impacts. A material approved-scope change returns to the relevant gate.

## Output

Final editable page content, retained draft/revision references where possible, and a concise [EDITORIAL-QA.md](../templates/EDITORIAL-QA.md) report, with material claim trace included or linked. These artifacts are internal to the workspace, never automatically published. Integrate review evidence into QA.md and PROJECT-STATE.md, preserving actual findings and limitations. No fixed output schema or separate HCGF Studio installation. Editorial acceptance is a component of QA, not release authorization.

## Validation

See [synthetic scenarios](../examples/editorial-scenarios.md). They are not actual agent tests. Future pilots should compare drafts and final text on matched inputs, actual evidence, manual correction burden, and reader utility; do not claim improvement based solely on a second pass.
