# Development — approved concept to editable static implementation

Status: draft for review (AWDF-006.1). Local implementation and initial verification only. Release preparation is defined in [release workflow](05-release.md); follow [integrated QA](04-quality-assurance.md) after local development. No full release readiness claim. Follow [development standard](../standards/development.md), [orchestration](orchestration.md), [project state](../decision-rules/project-state.md) and [governance](../decision-rules/governance.md).

## Inputs and start condition

Read the approved Blueprint and exact decision evidence, brief, selected source snapshots, SEO map, art direction, image plan and relevant existing project files. Confirm authorized separate workspace, framework revision and actual tooling. Verify the approved concept scope and that required instructions are accessible. If only a partial planning draft is authorized, do not advance to full Development; do only the explicitly scoped local task. Do not re-ask known inputs.

## A. Technical foundation

1. Choose the simplest adequate static source/build approach. Reuse an existing appropriate stack; document reasons for material complexity. Identify editable source, shared shell, route and metadata mapping, public asset inputs, private material, separate generated output and actual tool versions.
2. Establish the shared layout/header/footer, navigation, site tokens and reusable styles, and a small route-specific page representation. Keep essential HTML and navigation build-rendered. Implement the actual clean path mapping and a useful 404 document; note server-side behavior still pending. Provide build and local preview commands and explicit safe output boundaries.
3. Build and inspect a representative route with the common shell and approved design direction. Correct foundation problems before replicating patterns. This is an internal check, not an extra approval gate unless protected decisions need to change.

## B. Implement the site

4. Produce the required page content using [Writer → Editor → verification](editorial-production.md), the approved reader tasks and applicable evidence. Use actual page-specific content; avoid unfinished placeholders in the candidate. Keep material traceability and report unsupported gaps. Work in coherent batches if useful.
5. Produce/retrieve planned media through [design workflow](design-production.md); verify required asset presence, rights, origin and protected masters. Implement page-specific composition and responsive behavior. Use approved optional fallback or seek scoped resolution for unavailable required media.
6. Implement [SEO workflow](seo-production.md): metadata, semantic headings, contextual links, locale, canonical policy, valid structured data and intended route/index/sitemap configuration. Distinguish preview policy from planned release. No external actions or unapproved tracking/destinations.
7. Generate all required routes from editable source. Check shared navigation/controls, actual asset paths and content against Blueprint. Do not change protected choices without authorization; resolve material mismatches through governance.

## C. Local build and verification

8. Run the documented clean preview build and inspect actual generated file inventory. Confirm no private documents, originals or tooling are copied into public output. Record actual commands, exit results, build identity and limitations. If the build is reproducible, test rebuilding from the same recorded inputs where feasible; report what was compared, not an assumed byte-for-byte result.
9. Serve the actual preview locally or in an authorized access-controlled environment; check expected routes, assets, internal links/anchors, canonical/index metadata, structured data syntax and representative interactive behavior. Inspect actual rendered pages and browser errors if available. Use applicable editorial, design and SEO review procedures with actual evidence; missing capabilities stay NOT_RUN/BLOCKED. Do not confuse static file checks with server-level or field results.
10. Fix defects in the source, rebuild and recheck affected output. Avoid repeated whole-site rewrites or asking the specialist about routine technical choices. If a material source/approval issue emerges, stop affected work and present a focused decision.
11. Update README.md (see [technical handoff](../templates/SITE-README.md)), PROJECT-STATE.md and relevant decision/evidence records. Record source and preview identity, actual build commands/results, known defects/limitations and next authorized action.

## Exit

Provide editable source, actual reproducible local preview, build/preview instructions, actual initial verification results, reviewed asset references and state. No unresolved blocking implementation defect may be represented as complete. After development, an isolated release candidate may be prepared using the release workflow, before the final candidate approval. Full integrated QA and release approval remain separate gates. Continue to integrated QA against the actual isolated candidate; do not claim readiness merely from development checks. Do not deploy or enable indexing. Synthetic [acceptance scenarios](../examples/development-scenarios.md) have not yet been executed.
