# AWDF-006.3 — Integrated production and Definition of Done

Status: complete lifecycle instruction set in draft, not validated team methodology. Follow [AGENTS.md](../AGENTS.md), [orchestration](orchestration.md), [INDEX.md](../INDEX.md) and [governance](../decision-rules/governance.md). This overview connects existing normative modules; it does not duplicate their detailed requirements or create a new runtime. The [static QA toolkit](../tools/README.md) is available; actual agent pilots are planned.

## 1. One specialist journey

The agent leads work across stages in the same or a new conversation. Reuse actual inputs, project state and existing evidence. The specialist does not learn each module, fill every template or manually implement code. Keep project-local records concise, link rather than duplicate information, and use only the applicable artifacts.

| Stage | Agent's responsibility and evidence | Human interaction / exit |
|---|---|---|
| Discovery | [Adaptive discovery](01-discovery.md), BRIEF.md, actual source selection and gaps | Answer only missing essential business questions; no extra approval |
| Concept | [Planning](02-planning.md), SEO map, Blueprint, editorial direction, actual representative desktop/mobile visuals and image plan | Gate 1: explicitly approve the exact concept and its scope |
| Development | [Development](03-development.md), editable source, shared shell, content/assets, technical README and verified local preview | Autonomous within approved scope; ask only for material deviation, missing prerequisite or authorization |
| QA | [Integrated QA](04-quality-assurance.md), isolated actual release candidate, consolidated QA.md with references to real evidence and RELEASE.md | Gate 2: explicitly approve exact candidate after mandatory pre-release checks |
| Release | [Release](05-release.md), applicable hosting and target, public package plus internal handoff, actual production evidence | Specific deployment and indexing authority may be given with Gate 2. Manual authorized deployment is supported. Never imply success from approval alone |
| Maintenance | [Maintenance](06-maintenance.md), scoped source changes, regression checks, new candidate/permissions when needed | No unrelated reapproval; review affected protected decisions and final release identity |

Record state and material decisions at each transition. The two ordinary gates do not prohibit additional decisions required by actual changes, permissions or material gaps. Preparing an isolated candidate is a QA activity, not publication and not an additional approval gate. If any mandatory module or capability is missing, provide only the genuinely achievable scoped work. The AWDF-007 toolkit is not itself a mandatory dependency: equivalent actual checks are acceptable.

## 2. Definition of Done — candidate

The following IDs form the consolidated pre-release checklist. Use the linked normative modules to resolve actual applicability and details. A check must refer to the final candidate or verified unchanged relevant artifact, not merely an old preview or intended plan. No weighted score can hide a blocking item.

| ID | Required outcome | Governing module / evidence |
|---|---|---|
| DOD-01 | Project identity, GEO, locale, purpose, scope and approved concept recorded | Discovery, planning, decisions |
| DOD-02 | Actual route set, required groups, reader tasks and navigation match approved Blueprint; allowed variance justified | Product, route comparison |
| DOD-03 | Meaningful intent coverage, distinct value, relevant depth; no thin or redundant filler | Editorial QA, product |
| DOD-04 | Material claims traceable to applicable evidence; freshness, conditions, uncertainty and conflicting facts reviewed | Knowledge, editorial claim trace |
| DOD-05 | Truthful identity, applicable rights/privacy and material market/regulatory prerequisites; no unsupported affiliation or deceptive functionality | Knowledge, product, editorial, design |
| DOD-06 | Writer, Editor and final content review actually performed; coherent terminology and target-language quality | Editorial QA |
| DOD-07 | Actual SEO map with observed research distinguished from hypotheses; relevant page-specific titles/descriptions/main headings and intent alignment | SEO map, SEO QA |
| DOD-08 | Crawlable navigation and required contextual destinations; internal links, fragments and resource paths resolve; no unintended orphan | SEO QA, route checks |
| DOD-09 | Correct clean canonical route policy, intended indexability, sitemap and robots; preview/release separation | SEO QA, release files and actual preview |
| DOD-10 | Applicable locale/alternate relationships and accurate parseable structured data; no invented schema facts | SEO QA |
| DOD-11 | Actual rendered desktop/mobile layouts correspond to approved visual direction; required viewport checks and relevant stress cases inspected | Design QA |
| DOD-12 | Required assets exist, cleared for use, originals preserved where applicable, actual responsive delivery/crop/alt checked | Image plan, design QA |
| DOD-13 | Essential interactions, keyboard, focus, contrast and applicable reflow/locale checks pass | Design QA; not a full WCAG certification |
| DOD-14 | Representative actual performance measured under recorded conditions; AWDF mobile Lighthouse target 90+ or reviewed exception allowed by SEO standard | SEO/design QA; field data separately marked |
| DOD-15 | Editable source and shared elements, documented clean build/preview/release and tested relevant reproducibility | Development, site README and build results |
| DOD-16 | Actual isolated public file inventory is complete and safe; no private artifacts, secrets or unintended external integrations | Development/release checks |
| DOD-17 | Applicable target/hosting contract, known equivalent redirect map, error behavior, permissions/prerequisites and rollback plan assessed; locally testable config behavior verified | Release and hosting playbook |
| DOD-18 | Exact public candidate identity, applicable configuration and source references recorded; archive extraction/layout verified when used; internal handoff separate | RELEASE.md, actual manifest |
| DOD-19 | All applicable mandatory pre-release checks evidenced, no unresolved blocking defects; genuine N/A and permitted exceptions reasoned; production-only checks identified | QA.md |
| DOD-20 | State, decisions, technical instructions and actual QA evidence saved and recoverable; next step and limitations clear | Project state and handoff |

DOD-19 is aggregation of prior rows and their component checks, not a second run of all checks. DOD-20 includes readiness to request approval, not approval of the candidate. A human approval after this checklist is a separate state transition. Reuse component evidence for more than one row and link exact locations. Missing optional metrics (for example no Ahrefs export) do not alone block a site if the standard permits a hypothesis; missing applicable mandatory evidence does.

A candidate with unknown actual host requirements may be delivered as a conditional local package, not described as an unconditional deployment-ready release. Production-only observations are naturally unavailable before deployment; that does not excuse missing pre-release prerequisites. For release-ready status the target, applicable config and required preconditions must be established. Do not waive material rights, factual, security, access, identity, core accessibility or release blockers. Exceptions are limited to those expressly allowed by the governing standard (e.g. reviewed performance exception); record the actual check result, impact, authority and decision without changing an observed FAIL into PASS.

## 3. Definition of Done — deployed

After exact candidate approval and specific deployment/indexing authority, use the actual authorized method and [release workflow](05-release.md). Production is verified only when required actual host checks pass: target and artifact identity, final HTTPS routes, equivalent URL normalization, queries, error and asset behavior, effective index policy, cache/version consistency and representative rendering/interactions. A deployment-only protected site must be verified as protected, not as publicly indexable. Missing mandatory production observations leave status deployed unverified or blocked. Search Console submission and actual search indexing, rankings and traffic are distinct; report only observed evidence within permission.

## 4. Time and operator effort

Target for a 10–20-page Brand Portal with prepared inputs: a verified, reviewable release candidate within 120 elapsed minutes, not guaranteed publication within that time. An indicative planning budget is Discovery 10, Concept including representative visual proposal 20, Development 50, QA/corrections and isolated packaging 40 minutes. These allocations are hypotheses, not hard stage limits or measured speed. Actual external deployment, propagation and indexing are separate from candidate time; report them separately if performed. Record start, candidate-ready time, approval waits, elapsed and active specialist time, number of specialist questions/decisions, correction cycles, tool/model and material blockers when observed. Do not exclude waits silently or fabricate times. If quality or capabilities require more time, report the actual result and do not skip checks to meet the target. Timing protocol will be validated in AWDF-008.

## 5. Handoff

For a candidate deliver actual preview or inspectable output, public package, concise QA outcome, exact revision and next decision. Keep source, internal reports, source evidence and original assets in the authorized workspace. Do not demand separate approvals of every report. If agent can only give a manual handoff, explicitly state what is saved, what is not, what the specialist/operator must do, and what is not verified. Do not treat a checklist, mockup or repository as a finished website.
