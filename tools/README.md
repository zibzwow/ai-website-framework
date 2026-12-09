# AWDF-007 — Portable static QA

Status: implementation for review. Python 3.10+ standard library only. No installation, network requests, browser, server, AI API or website modification. Use actual trusted framework revision and authorized isolated public directories. The utility is optional: equivalent actual checks are acceptable.

## Run

Create a project-local JSON file outside public output from the approved route inventory, e.g.:

    ["/", "/topic/"]

The first version supports the AWDF default ASCII directory-index route convention. Other URL policies, non-ASCII paths, explicit standalone HTML pages and complex host routing need a suitable alternative or scoped manual checks. Do not edit the approved route inventory to make a report pass.

From the framework root (replace paths and fictional origin with actual values):

    python tools/site_qa.py --root /project/release --origin https://example.test --routes /project/qa/routes.json --preview /project/preview --report /project/qa/static.json

The report destination must be a new file outside both audited roots; create its parent directory beforehand. Without --report output is JSON on stdout. To audit preview alone use --profile preview and omit --preview. Use --exclude /path/ for each approved nonindexable release route. A deliberately nonindexable entire release requires excluding all routes; it does not establish access control. --allow-file permits a specifically reviewed exceptional relative public filename outside the default suffix list; it does not waive private-path or credential-pattern checks.

Exit codes: 0 = static checks report no errors (review warnings and unverified checks); 1 = at least one static error; 2 = invalid inputs or audit could not complete. Never interpret 0 as full QA, release approval or permission. Read actual findings and report limitations. Unexpected errors must not be reported as success.

## Scope and evidence

- Actual directory-index route inventory against supplied approved list; extra/missing routes; error document existence.
- Exactly one nonempty title, description and H1 on content routes; duplicates; basic HTML lang shape; expected absolute self-canonical; meta robots profile and exclusions. These are AWDF defaults, not universal Google requirements.
- Same-origin local HTML references and fragments (selected href/src/poster/srcset attributes), basic alt presence, incoming anchors/orphans, noncanonical path links. External URLs are counted, not fetched.
- JSON-LD parseability of detected blocks; simple sitemap XML URL-set equality for intended indexable routes; basic robots presence and blanket-root disallow detection. No complete crawler-rule engine. A blanket rule with valid exceptions needs separate review, not a blind waiver.
- Public inventory with sizes and SHA-256 per regular scanned file, deterministic digest of the sorted JSON manifest; basic private-path, unexpected-file, symlink and credential-pattern checks. The manifest excludes rejected/unread unsafe paths; never use a failed audit as proof of complete release identity. Explicit allowlists, rights and actual secure review remain necessary.
- Separate preview/release audits; file and byte differences outside robots/sitemap/.htaccess are warnings for review, not proof of semantic equivalence. HTML differences can be intended meta policy changes. Verify actual differences and affected evidence.
- Machine-readable JSON with actual findings, manifest, scope, profile, and unverified areas. Do not write reports into public output.

Limitations: Python HTMLParser is not a browser or standards validator; no CSS url/import parsing, runtime-generated resources, full srcset grammar, external link checking, comprehensive secret detection, semantic content validation, full schema/hreflang or robots rules, visual/browser/accessibility/performance checks, server redirects/headers/status, actual indexing or publication. Missing mandatory checks remain NOT_RUN/BLOCKED until performed with other tools. This utility reads local files; avoid untrusted oversized builds and concurrent writes. No universal server config or automated deployment.

Link the report from QA.md, SEO-QA.md and RELEASE.md with exact candidate identity and actual tool version. Map findings to applicable DOD criteria; do not mark whole criteria PASS merely because one static subcheck passes. Fix source, rebuild and rerun affected checks. Use editorial, design and host procedures separately.

## Toolkit regression tests

From framework root:

    python -m unittest discover -s tools -p "test_site_qa.py" -v

Eleven synthetic tests build temporary fictional sites, cover a clean build and key negative cases, and require no network. These test the utility, not AI-agent adherence or real site quality. Baseline execution evidence: [GitHub Actions run 48124091919](https://github.com/zibzwow/ai-website-framework/actions/runs/48124091919), exact head 2125731e58c9aa69e0e8db4b18a1a4a68564ac35, Python 3.14.4 on Linux, 11/11 passed. This is evidence for that revision only; validate later changes separately. Windows and real-site use remain untested. An optional framework CI smoke workflow runs these same tests on pull requests; no CI workflow is required for website projects. No dependency installation or persistent monitoring is required.
