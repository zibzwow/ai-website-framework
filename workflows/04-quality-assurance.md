# Integrated quality assurance — AWDF-006.3

Status: draft for review. Aggregates actual evidence against [Definition of Done](production.md), [release standard](../standards/release.md), professional standards, [development](../standards/development.md) and [governance](../decision-rules/governance.md). This is an evidence-based gate, not a required new test runner. The [AWDF-007 static QA utility](../tools/README.md) is available. Use it or equivalent actual checks; do not invent tool output.

## 1. Establish candidate and scope

Reconcile source, actual preview, approved Blueprint, decisions, source evidence, image inventory and local verification. Prepare isolated final public output using [release preparation](05-release.md#A-prepare-candidate-during-QA-before-approval). Record actual candidate/manifest, applicable host configuration and target. Do not deploy to test it. Choose applicable checks and map to DOD IDs. Reuse earlier evidence only when relevant artifact content, context and assumptions are demonstrably unchanged; record why. Preview vs release differences require actual final verification of affected behavior and content. Do not use a previous review of different bytes as a pass.

## 2. Check in dependency order

1. Build/public boundary and route inventory: safe clean build, actual outputs, expected pages and resources, source mapping, no private files/secrets, profile separation. Fix fundamental issues before rendering many pages.
2. Product and editorial: compare actual rendered content/source to approved page tasks, route/coverage scope and relevant evidence. Use [editorial production](editorial-production.md) and EDITORIAL-QA.md; verify actual final content, including material scope/freshness, rights and identity. Check site-wide overlap.
3. On-page/technical SEO: use [SEO workflow](seo-production.md), SEO-QA.md, actual files and served outputs. Check all intended routes for metadata, crawlability, anchors, canonical, schema, locale, robots and sitemap; check host behavior in matching isolated environment where available.
4. Visual/accessibility and performance: use [design workflow](design-production.md), DESIGN-QA.md, actual candidate screenshots/render and interaction checks; representative lab performance from SEO standard. Capture plus real inspection; do not infer pass from screenshot count. Field metrics are separate.
5. Release contract: use RELEASE.md, exact public inventory/manifest, applicable config and target assumptions, extracted package if applicable, access/index policy, rollback plan and unresolved production checks. Distinguish readiness from deployment permission and actual live behavior.

Checks may be parallelized with actual available agents/tools if safe, but shared source writes and approval references must remain consistent. No mandatory external model, extra app, or independent reviewer. Reuse a single actual check across reports; link references instead of re-running or copying full results just to populate tables.

Run the static utility on the isolated release root with the approved canonical origin and route inventory. When available, also supply the separate preview root. Store its JSON output outside public roots. Link actual static findings and manifest digest in QA.md; do not copy all rows or count a static PASS as editorial, visual, server, security or integrated QA approval. Use the tool's documented scope, review warnings and perform all remaining applicable checks.

## 3. Finding and check states

For each DOD ID and material component check record scope, expected condition, actual observation, candidate/reference, tool/method and evidence. Use PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE (with reason). A genuinely production-only check is recorded in a separate production checklist as NOT_RUN with why, trigger and prerequisites; not a pre-release PASS or N/A. A missing applicable pre-release check blocks the gate. If a criterion allows a reviewed exception, record the real outcome, the permitted exception basis, impact, exact decision and scope; an exception is not a successful measurement.

Classify findings as blocking or improvement. A material factual/evidence/rights/identity problem, missing required route or essential content/interaction, unsafe/public exposure, broken required behavior, material protected deviation, unverified applicable mandatory check or unsafe release/index policy blocks relevant acceptance. Nonblocking preferences and allowed heuristic deviations may be recorded for later. Do not use a global average, synthetic score or accepted risk to silently waive mandatory requirements.

## 4. Fix and regress

Correct blocking implementation issues at source within approved scope; do not patch final HTML without a source change. Record what changed, rebuild, obtain new actual identity, compare affected source/output scope and invalidate old evidence where behavior may differ. Recheck affected pages, shared components and cross-page dependencies. A global template change affects all generated routes; a purely isolated content correction may reuse unrelated evidence with recorded justification. If exact impact cannot be established, broaden checks. Reopen protected decisions only where materially affected. Avoid infinite cosmetic iteration: once mandatory outcomes pass and nonblocking suggestions are clearly listed, present the candidate rather than rewriting good work.

## 5. Aggregate and request approval

Maintain [QA.md](../templates/QA.md) as the consolidated DOD index; specialist reports may be separate or compact referenced sections of the same internal report. Do not force duplicated reports or separate approvals. Include exact candidate, evidence, status per DOD, blocking findings, approved permitted exceptions, production-only items, limits and next action. Use actual result counts only if useful. If files cannot be written, provide explicit unsaved handoff and do not advance irreversible actions based on missing records.

A candidate is ready for human review when the applicable mandatory pre-release checks are evidenced and satisfied, approved-scope discrepancies resolved, and no blockers remain. Conditional local deliverables are useful but not equivalent to deployment readiness. Present exact reviewed candidate, concise results, any permitted exceptions and target/index/rollback scope. Obtain the ordinary release-candidate approval as defined in governance; deployment and indexing authority remain distinct even if provided together. Update state and ledger; proceed through release workflow only with required prerequisites and specific authority.

After authorized deployment, record real production results separately. Do not update pre-release PASS to imply server behavior, or treat a successful pipeline as verification. Missing capabilities and unperformed checks remain visible. Synthetic [production scenarios](../examples/production-scenarios.md) are not executed tests.
