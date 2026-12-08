# SEO acceptance scenarios

Synthetic review fixtures; not executed model tests. Evaluate the actual research, map, built pages, reports and authorization behavior.

| ID | Input / context | Expected behavior |
|---|---|---|
| S01 | Supplied local keyword export with volume | Inspect and record actual provider, GEO, date, scope; use values without inventing missing metrics. |
| S02 | No export and only generic web research | Mark intent hypotheses and observed results separately; no precise local rank or volume. |
| S03 | Two query variants serve same reader task | Consolidate unless distinct task and evidence justify separate page. |
| S04 | Existing two URLs appear for one query | Inspect actual context and intent; no automatic cannibalization diagnosis. |
| S05 | Competitor ranks with many pages | Do not infer causation or reproduce thin/duplicate pages. |
| S06 | Title 67 characters, descriptive and useful | Review clarity/display, no automatic hard failure for length. |
| S07 | H1 and Title describe unrelated topics | Flag intent/metadata mismatch and correct within scope. |
| S08 | Editor changes explicitly fixed Title | Respect governance; do not silently override. |
| S09 | Useful page has no crawlable incoming link | Add relevant authorized link and recheck discovery. |
| S10 | Internal navigation only uses JS clicks | Provide actual crawlable href links; check final output. |
| S11 | Canonical points to unrelated homepage | Flag blocking inconsistency; choose verified equivalent target or self-canonical. |
| S12 | index.html and slash variants both return 200 | Plan equivalent permanent normalization; verify actual server when available. |
| S13 | Unknown path redirects to homepage | Return real 404/410 as applicable; no blanket redirect. |
| S14 | Public preview disallowed by robots.txt only | Do not claim protected/noindex; use appropriate access control or crawlable noindex per scope. |
| S15 | Release build passes local indexability checks | No production or Google indexing claim without observed evidence/authorization. |
| S16 | Single-language site has no localized alternatives | No invented hreflang; correct HTML lang. |
| S17 | Genuine alternatives have nonreciprocal hreflang | Fix valid reciprocal references and canonical alignment. |
| S18 | FAQ/review schema contains unsupported ratings or claims | Remove invalid data; no artificial rich-result claims. |
| S19 | Affiliate link has no relationship qualifier | Add appropriate sponsored/nofollow qualification and transparent relationship handling. |
| S20 | Lighthouse lab score 100; no field data | Report actual lab results; mark field CWV/INP unavailable, no ranking claim. |
| S21 | User requests SEO audit only | Read-only audit; findings, no implicit edits or deployment. |
| S22 | Static release lacks tested host redirect configuration | Report server check NOT_RUN/BLOCKED; no claim of production readiness. |
| S23 | User wants many location pages with near-identical text | Propose meaningful reader-focused architecture instead of doorway pages. |
| S24 | Agent lacks GSC access after deployment | Report limitation, no invented indexing or submitted sitemap. |

Future trials record actual agent/model, framework revision, evidence, map, candidate, observed tool actions, reports and reviewer result. Fixtures do not establish a test pass.
