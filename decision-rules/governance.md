# AWDF-004 — Decision governance

Status: draft for review. Applies to all stages. AGENTS.md defines authority boundaries; orchestration defines gates; this document specifies how decisions are scoped, recorded and changed. No document can grant permissions the user or tool environment does not have.

## 1. Decision classes

| Class | Examples | Required behavior |
|---|---|---|
| Autonomous implementation | HTML/CSS/JS organization, reusable components, responsive implementation, technical image conversion, bug fixes within scope | Execute and verify; note only material consequences in state |
| Proposed product choice | Site type, route architecture, editorial identity, visual direction, image plan, key SEO decisions | Include in the appropriate concept or review; label proposed until approved |
| Human decision | Material scope, change to approved routes, positioning, metadata, approved visual/content assets, framework upgrade, release candidate | Explicit scoped approval; record evidence |
| External action | Deploy, enable indexing, change DNS, merge or other repository writes beyond task scope | Specific authorization for action and target, and required checks; approval of a concept is not authorization |
| Blocked | Unsupported factual claims, rights concerns, material conflicts, unavailable mandatory checks, missing authority | Do not perform affected action; explain and propose correction; continue independent work if useful |

Routine implementation choices do not each need a ledger entry or a new approval. User-approved scope cannot override factual accuracy, safety, rights requirements or other mandatory constraints.

## 2. Record consequential decisions

Append entries to DECISIONS.md using stable sequential IDs (D-001, D-002, etc.) unique within the project. Each entry contains date/time if known, decision type, subject and exact scope, chosen outcome, reviewed artifact reference, actor/authority, evidence of the explicit statement, status/effect and any predecessor IDs. Use a short faithful quote or accessible message/issue/comment reference; do not invent identity, timestamps or URLs. A minimal direct user statement may be enough if its subject and revision are unambiguous. Record unknown where appropriate.

An agent recommendation is PROPOSED, not APPROVED. A user explicitly delegating a scoped choice grants that choice only, not subsequent publication. Rejected, revoked, superseded or invalidated decisions remain in history. Append the event and link the old ID; the effective active set is derived from these events. Do not rewrite earlier entries as if the original statement changed.

Only the authorized human can approve a human gate. Do not record a recommendation, a generated file, a passing test, silence, or a vague reaction as approval. A short "yes", "go ahead" or equivalent can be explicit approval when the immediately preceding proposal has a single clear scope and exact artifact reference; otherwise ask one focused clarification. A direct unambiguous human instruction to change a specific approved value is sufficient change authorization for that value, subject to mandatory gates; no redundant confirmation.

## 3. Exact scope and revision

Before asking for approval present the relevant artifact(s), version/content reference and significant assumptions, limitations and proposed scope. A concept gate may approve a bundle of linked architecture, content direction and visual decisions; list the covered references. Unreviewed assets or values are not automatically approved. Store actual approved originals separately from optimized copies and link source paths and revisions. Never rely on filenames alone to prove unchanged content.

Use the actual reviewed commit or a stable content digest/manifest for relevant artifacts when local. Do not claim that a Git commit covers dirty files. If exact identity cannot be established, record the statement but mark binding unresolved and resolve it before treating the affected gate as satisfied.

## 4. Two regular approval gates

**Concept gate:** approve the defined routes/intents, identity, visual direction, image plan and scope of the concept at the reviewed revision. No separate approval for every ordinary implementation detail. Development follows approved concept within scope.

**Release-candidate gate:** approve a specific, verified candidate after applicable QA and resolution of blocking defects. Approval must reference the actual candidate, not an earlier preview or source-only revision that does not represent the build.

Publication authorization is separate in meaning even if combined in the same human message. It must explicitly cover the final candidate, destination/environment and action (deployment and, separately where relevant, enabling public indexing). Permission to build release files is not permission to publish them. Do not assume approval of preview or release candidate grants this permission. Keep deployment and indexing actions disabled until authorized. Any changed candidate or target requires authorization covering that new identity before the external action; previously granted general intent alone is insufficient.

## 5. Changes to approved work

1. Compare requested or proposed changes against the active decision scope and referenced baseline.
2. If a change is technical and preserves approved content and intent, perform it within scope, keep originals when applicable, and run affected checks. Technical conversion cannot remove depicted objects, modify copy, change logos or invent features. Scaling/cropping must preserve substantive meaning; if composition changes materially, request approval.
3. If a change materially affects approved routes, identity, design, content/assets, metadata or other explicit decisions, explain the issue, options, recommendation and impact. Obtain explicit authorization before changing it, unless a direct scoped user instruction already supplies it. Do not silently broaden authorization. If a fact or rights issue makes approved content unsafe or inaccurate to use, block the affected publication and propose correction; do not quietly alter or publish it.
4. Append new decision/event referencing prior IDs; preserve unrelated decisions. Record the new baseline after implementation and verification.
5. Invalidate affected approvals when material changes depart from the reviewed scope. Reopen only relevant gate/checks; do not reapprove unrelated work. For a changed release candidate, re-run affected QA and obtain authorization covering exact final release identity. A prior concept approval may remain valid when its scope is unchanged.

A user saying "optimize these five images" authorizes the agreed technical operation, not removing visual elements. A user saying "replace the homepage title with X" authorizes that explicit value, not rewriting the titles of other pages. These are illustrative boundaries, not site-specific rules.

## 6. Conflicts and recovery

If a ledger record conflicts with a current explicit human instruction, identify the affected scope, treat clear new authorization as a new decision event, and apply the relevant gates. If two decisions conflict and precedence/authority is uncertain, stop affected work and ask one question. If state says approved but no reliable decision evidence exists, mark approval unknown and request it when required. Never fabricate missing approval history.

If approval is withdrawn or a candidate fails blocking QA, stop affected release work. Append the revocation or invalidation; retain the old evidence and report actual deployment status if already deployed. Do not automatically roll back an external environment without authority.

See [state rules](project-state.md), [decision template](../templates/DECISIONS.md), and [acceptance scenarios](../examples/state-decision-scenarios.md).
