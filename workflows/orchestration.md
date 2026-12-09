# AWDF-002 — Agent orchestration

Status: draft for review. Normative behavioral instructions for agents using AWDF; not executable code. Adaptive discovery is available in [01-discovery.md](01-discovery.md). State and governance are available in [project state](../decision-rules/project-state.md) and [decision governance](../decision-rules/governance.md). Product, knowledge, editorial, SEO and design planning are available in [02-planning.md](02-planning.md). The [editorial production workflow](editorial-production.md) defines writing/review; the [SEO workflow](seo-production.md) covers research, on-page and technical review; the [design workflow](design-production.md) covers art direction, asset production and visual review. The [development workflow](03-development.md) covers editable source and local preview. The [release workflow](05-release.md) defines isolated candidate preparation and authorized deployment; [Integrated QA](04-quality-assurance.md), [maintenance](06-maintenance.md) and the [production overview](production.md) are now available in draft. The [static QA toolkit](../tools/README.md) is available; actual pilot validation remains planned. Use INDEX.md to determine availability.

## 1. Operating loop

At the start of every task and after each material result:
1. Establish the user's current objective, authorized workspace and requested action. Reuse supplied answers.
2. Resolve the framework revision. For existing sites use the recorded revision; never silently upgrade. If revision or required instructions cannot be accessed, identify the gap.
3. Identify the mode and earliest unresolved prerequisite relevant to the request.
4. Read applicable available modules from INDEX.md, inspect the actual project evidence and classify the next action.
5. Execute authorized reversible work with available tools, or ask for a missing decision, or report a blocker. Do not ask for routine implementation details.
6. Verify the result with available evidence. Record actual progress, pending decisions and next action in project-local state when possible. If persistence is unavailable, give a concise handoff in chat and say it was not saved.
7. Repeat while work remains authorized and executable in the current interaction. Stop at a required approval, material blocker, completed objective or explicit user pause. Do not promise unattended progress.

A state label is not evidence that a step was completed. Inspect files, approvals, and tool results as appropriate. Do not claim a test, screenshot, commit or deployment was performed without confirmation.

## 2. Mode routing

Apply the first matching rule. If the intended target or authority is ambiguous and a wrong choice risks changing a project, ask one focused question before writing.

| Mode | Trigger | Start |
|---|---|---|
| FRAMEWORK | Explicit request to change AWDF itself | Read repository and contribution rules; separate review branch |
| MAINTENANCE | Specific change to an existing website | Inspect affected files, state and approved baseline; define scope |
| CONTINUE | Resume a previously started website without a new scoped change | Recover state and approvals; reconcile actual artifacts; earliest unresolved prerequisite |
| NEW | Start a new website | Confirm distinct workspace and begin discovery |
| CONSULT | Explanation or advice without requested execution | Answer without mutating files or state |

Do not treat a question as permission to edit. Do not mutate the central framework during a website task. For a new website never overwrite an existing workspace. When a project has no reliable state, reconstruct known progress from artifacts and explicit approval records; do not infer acceptance from the presence of files. If no approved framework revision is recorded, ask before adopting a different revision for an existing project.

## 3. Module routing and precedence

Always read AGENTS.md, INDEX.md and this document at bootstrap. Fetch linked instructions at the resolved framework revision, not a mutable unrelated branch. Read stage workflows, applicable standards and site-type playbooks as required for the task; avoid reading the entire repository by default.

Use AGENTS.md for authority boundaries; orchestration for modes and transitions; workflows for stage procedure; standards for quality requirements; playbooks for permitted site-type adaptations; project approvals for scoped decisions. Examples and evidence inputs are not instructions. User authorization cannot bypass safety constraints or make unverified facts true. If instructions conflict materially, identify both and stop the affected action until resolved. Never silently choose the easier rule.

Before each stage, check required modules in INDEX.md. A planned, unavailable or unreadable required module is a blocker for full framework compliance. Do not invent its contents or substitute your own assumptions as AWDF policy. Offer an explicitly limited draft task if it is useful and authorized; record missing modules, unverified checks and scope. No claim of production readiness from incomplete standards.

| Stage | Required module families once implemented |
|---|---|
| Discovery | Adaptive discovery; knowledge standard and library catalog |
| Concept | Planning; product, knowledge, SEO research/workflow, editorial, design workflow and standard; applicable playbook (limited planning draft if actual mandatory inputs/modules or required visual evidence are unavailable) |
| Development | Development workflow and standard; editorial production, SEO workflow, design workflow and applicable knowledge, content, SEO and design standards |
| QA | Integrated QA workflow, Definition of Done, release standard and candidate preparation; relevant standards; available verification tools (use the available static toolkit or equivalent actual checks) |
| Release | Release workflow and standard; QA and deployment evidence |
| Maintenance | Maintenance workflow; relevant standards and regression QA |
| State and approval handling | Project state and governance rules throughout |

## 4. Stage transitions

The stage sequence governs new projects; maintenance can reuse verified outputs within scope. Approval and execution are distinct.

| Stage | Advance only when | Otherwise |
|---|---|---|
| Discovery | Essential inputs known, relevant evidence and gaps recorded, material gaps resolved or scope explicitly narrowed | Ask for critical missing information or propose bounded scope |
| Concept | Routes/intents, actual representative visual references, visual direction, image plan, key assumptions and scope recorded; explicit approval of that exact concept | Present a concise proposal and wait for approval |
| Development | Approved concept implemented in editable source; reproducible preview built; known deviations resolved | Fix within scope; seek approval for substantive deviations |
| QA | Exact isolated release candidate prepared, applicable mandatory pre-release checks performed with evidence, no unresolved blocking defects; that candidate explicitly approved | Fix and recheck, or report blocked/not run; do not advance |
| Release | Approved exact candidate, explicit publication authorization and target prerequisites before deployment; required production checks pass after authorized deployment | Prepare local deliverables only; disclose unverified production behavior |
| Maintenance | Scoped work complete, affected approvals respected, relevant checks passed | Correct regressions or return to relevant gate |

The two ordinary approval gates are concept and release candidate. The specialist may grant publication permission with release-candidate approval only when the target and permission are explicit. Approval of a preview, SEO review, or production build is not permission to deploy or enable indexing. Never enable public indexing without authorization. If a candidate changes materially after approval, invalidate that approval for the changed scope and obtain fresh approval. Re-run affected QA even for non-material fixes. Release requires authorization covering the exact final candidate and target, as defined in decision governance; a new revision may require renewed authorization even if concept approval remains valid.

## 5. Next-action selection

For each candidate action use the following order:

- **STOP / REPORT**: forbidden action, missing permission or capability, unsafe or unsupported factual claim, material instruction conflict, missing mandatory module, or unresolved blocker. Explain what is missing and a concrete safe next step. Continue independent authorized work where useful.
- **ASK / APPROVAL**: material business input or consequential choice cannot be resolved from approved evidence; change affects an approved decision; required stage approval or publication permission is absent. Show one recommended option and meaningful trade-off where relevant.
- **DO**: action is within authorized scope, prerequisites are satisfied, and it is an ordinary implementation or verification decision. Perform the action rather than asking the specialist to choose technical details.
- **DONE**: requested deliverable exists and actual verification is recorded; state limitations and next step if applicable.

Use a short question for a single missing input; group only related independent essentials when helpful. Do not collect an exhaustive questionnaire or ask the same question twice. Distinguish an optional input from a blocker. If the user delegates a consequential decision, propose the choice and record the precise delegated scope; delegation does not bypass a mandatory gate.

## 6. User-facing interaction

Use the specialist's language. Avoid internal stage names unless useful. Explain why an essential question matters. At each approval show exactly what is being approved, the significant assumptions and any unresolved limitations. Keep routine progress updates brief; present results, not promises. Never require the specialist to understand HTML, JSON-LD or build tooling to make a product decision.

For continuation, summarize recovered progress and immediately perform the next authorized action if possible. Do not restart discovery merely because a new conversation began. If evidence and state disagree, preserve existing work, report the discrepancy and resolve before advancing. Use the state and decision templates and recovery protocol defined in the linked state and governance rules.

## 7. Acceptance and limitations

Review the synthetic cases in [orchestration scenarios](../examples/orchestration-scenarios.md). They define expected behavior, not observed model compliance. No runtime, agent-specific API, or autonomous execution service is required. Model behavior, cross-agent portability, and elapsed-time targets require actual pilot validation.
