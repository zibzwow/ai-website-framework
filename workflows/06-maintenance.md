# Maintenance — scoped changes and regression QA

Status: draft for review. Follow [orchestration](orchestration.md), [state](../decision-rules/project-state.md), [governance](../decision-rules/governance.md), [development](03-development.md), [integrated QA](04-quality-assurance.md) and [release](05-release.md). Maintenance does not restart a project or silently migrate its framework revision.

1. Identify existing project, authorized workspace and specific requested outcome. If the user asks for an audit/advice only, inspect and report without edits. Read actual source, state/decisions, pinned framework, relevant approved plan and last verified candidate or deployed baseline. Reconcile discrepancies; missing approval remains unknown. Preserve current work.
2. Classify scope: routine technical fix, content/fact refresh, scoped metadata/visual change, new route or architecture revision, deployment/config change. Identify impacted approved decisions, routes, claims, assets, shared components, output profile, host assumptions and relevant checks. Reuse existing inputs; ask only for consequential missing authority or fact. Direct exact user instruction can authorize its scoped value; material broader changes require approval. No unrelated redesign, rewrite, framework upgrade or data migration.
3. For actual changed facts recheck sources and freshness, record new evidence and scope. Flag discovered material errors/rights concerns and stop affected publication; propose corrections. Do not silently overwrite the shared KB. For design assets preserve original references; do not remove substantive elements under technical optimization.
4. Edit canonical source in authorized workspace, build locally and preserve recoverable baseline. Record actual changed files and artifact revision; ensure unrelated decisions remain intact. Compare generated outputs and inspect affected route/asset/metadata/interaction changes. If a shared component or config changes, include every affected route and relevant responsive/SEO/host checks; if impact uncertain, widen regression scope.
5. Reuse unchanged valid evidence only with documented equivalence; run actual affected QA under relevant DOD items. For a new release candidate ensure all applicable pre-release checks are still covered (new or valid reused evidence). Update QA.md, source references, state and decision ledger. Do not claim a whole-site audit if only a subset was reviewed.
6. If the user requested a local change, deliver actual local result and limitations; no automatic deploy. If publication requested, obtain exact final candidate approval and applicable deployment/indexing authorization and verify target; prior approval of a different version is not permission. Follow release workflow, record actual production verification and rollback boundaries.
7. For periodic maintenance, suggest concrete follow-up where useful (source freshness, observed Search Console anomalies or broken links); do not invent ongoing monitoring or start a scheduled service. Record next action, or stop when requested objective is complete.

## Examples of regression scope

| Change | Typical affected checks (expand when dependencies warrant) |
|---|---|
| One exact Title | Target route, related sharing/schema values where applicable, fixed-value preservation, built output |
| Shared header/footer | All affected routes, actual links, active states, mobile menu, keyboard and representative layout |
| Technical image compression | Actual original preservation, delivery files, references, crop/transparency, responsive selection and representative performance |
| New route | Scoped concept approval, actual content/evidence, route/metadata/links, sitemap/canonical/locale, visual QA and host behavior |
| Changed canonical/redirect/index policy | Approved route intent, relevant variants, effective meta/headers/sitemap, actual hosting checks and explicit publication/indexing scope |
| Source or regulatory update | Actual applicable claims, cross-page consistency, updated evidence/rights constraints, affected metadata and candidate |

These examples do not override normative standards. No runtime, monitoring service or automatic publishing is required.
