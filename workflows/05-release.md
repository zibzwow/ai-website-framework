# Release — prepare isolated candidate, approve, deploy and verify

Status: draft for review (AWDF-006.2). Follow [release standard](../standards/release.md), [hosting playbook](../playbooks/static-hosting.md), [governance](../decision-rules/governance.md), [project state](../decision-rules/project-state.md) and [orchestration](orchestration.md). Integrated QA remains planned (AWDF-006.3). This revision allows scoped isolated candidate preparation and manual handoff planning; it does not establish a complete AWDF production gate.

## A. Prepare candidate during QA, before approval

1. Reconcile Development source/preview, approved Blueprint, selected evidence, asset rights and current limitations. Confirm intended host and index/sitemap policy, and actual hosting/target constraints as available. Inspect applicable team instructions; ask only for missing consequential inputs.
2. Build clean isolated release output from editable source using explicit profile. Keep preview separate. Check exact public file boundary, route set, actual assets, metadata and effective profile differences. Never expose the candidate for verification without authorized access controls.
3. Select applicable hosting profile and prepare target-specific configuration or operator instructions. Record route normalization and expected HTTP status matrix; test on an authorized matching isolated server where available. If target unknown, label conditional and record blocker; do not invent deploy config.
4. Create public document-root package and separate internal handoff. Inspect extracted layout if archived; compute real manifest/checksum references where available, including applicable configuration. Document actual build and candidate identity in [RELEASE.md](../templates/RELEASE.md).
5. Run required editorial, SEO, design and development checks against actual candidate; integrate with the QA workflow once implemented. Distinguish production-only checks from missing pre-release checks. Fix issues in source, regenerate candidate and recheck. With this revision, disclose missing integrated QA; do not mark complete QA or request/record full release-candidate acceptance as if the missing gate were satisfied.

## B. Release gate (once integrated QA exists)

6. Present the exact verified candidate reference, observed pre-release results, target/configuration, planned index policy, material limitations and rollback plan. Obtain ordinary explicit release-candidate approval. Keep deployment and indexing authorizations separately understood and recorded; they may be included in the same human decision if exact target, identity and actions are clear. No extra routine approval is required merely for preparing an isolated build.
7. Check actual target prerequisites and access, candidate identity, applicable permission and rollback scope. If only deployment is authorized, verify protected/nonindexable configuration before exposure; do not deploy an indexable candidate to a public host without indexing authorization. If no permission, incompatible target or missing material prerequisite, stop affected action and provide precise handoff.

## C. Authorized deployment and verification (future complete workflow)

8. Use the actual authorized deployment process, including manual transfer/CI/operator action where appropriate. Preserve previous recoverable baseline, verify correct artifact/path, and avoid unrelated changes. Record actual commit, pipeline, upload or operator evidence, or explicitly mark not deployed. Do not automatically switch DNS, change SSL, enable indexing or run rollback beyond scope.
9. Verify actual HTTPS/host, canonical routes, redirect first hops/final results, query preservation, errors, assets, index directives/meta/headers, sitemap/robots, actual site version and representative visual/interaction behavior. Record evidence and unperformed checks. Verify expected protected state if applicable. Correct authorized issues with fresh candidate identity and applicable QA/permissions, or stop and request a scoped decision. Do not treat successful upload or pipeline as verified production.
10. If separately authorized and possible, inspect Search Console and take approved indexing-related actions. Record actual observations; do not infer indexed state or rankings from eligibility. Update RELEASE.md, decisions and project state with final observed result and remaining limitations.

See [release scenarios](../examples/release-scenarios.md). These are synthetic acceptance fixtures, not tested deployments.
