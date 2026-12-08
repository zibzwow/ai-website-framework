# SEO production — research → map → implementation → audit

Status: draft for review. This is a subworkflow of Concept, Development, QA and Maintenance. Follow [SEO standard](../standards/seo.md), [product](../standards/product.md), [knowledge](../standards/knowledge.md), [editorial](../standards/editorial.md) and governance. Design, development, release and integrated QA instructions are available in draft; the [static QA utility](../tools/README.md) is available. Do not bypass Concept approval or publication authorization.

## A. Research (before architecture approval)

1. Read the actual brief, target market/language, supplied research files and relevant evidence. Inventory tools and access. Reuse existing inputs; ask for keyword/competitor exports only if material and inaccessible. Never request credentials.
2. Collect relevant seed queries from the brief, actual evidence and authorized research. Distinguish measured queries and metrics, observed results and unvalidated hypotheses. Record dates, market, provider, device and limitations where available. For small sites, prioritize relevant query groups rather than exhaustively collecting lists.
3. Inspect relevant actual result URLs and competitor pages if tools permit. Record which queries/results were actually seen, page types, reader task, useful specific coverage, limitations and opportunities. Do not claim a localized SERP or precise ranking from generic web search. Do not copy page content or presume the reason for its performance.
4. Cluster by intent and content suitability; check meaningful overlaps and distinct reader tasks. Recommend one primary route per major cluster, consolidate duplicates, consider evidence and realistic production scope. If no comparable SERP data exists, use explicit provisional hypotheses rather than invented overlap scores.
5. Produce [SEO-MAP.md](../templates/SEO-MAP.md): research scope, inputs, cluster/route mapping, priority rationale, competitor observations, gaps and next actions. Make priority relative to confirmed business scope, reader utility, evidence and measured demand where available. Do not invent a numeric opportunity score.
6. Integrate the map into Blueprint: final candidate routes, primary/secondary intents, required content, metadata direction, contextual links, canonical/locale/index intent. Review SEO implications before the single full Concept approval; do not require a separate approval for every keyword.

## B. Implementation and review

After authorized development, implement page-specific metadata, headings, semantic content and internal links with editorial production. Add actual structured data and ensure crawlability and URL policy as specified. Preserve fixed approved values. Check actual files/rendered content, not only the plan. Use reasonable automation for exhaustive structural checks; inspect semantic alignment and evidence manually or through an actual review pass.

## C. Pre-release SEO audit

Run applicable checks against the exact candidate and preview/release artifacts. Verify all intended routes and unique metadata, canonical targets, required links/anchors, sitemap URLs, expected robots/index directives, structured data and locale logic. Inspect actual rendered pages for purpose/metadata consistency, meaningful headings and content coverage. Measure representative performance when tools exist. Verify redirect/error behavior on an actual test server when possible; mark infrastructure-dependent checks separately if untestable. An intentional preview noindex is not a production SEO failure. Record [SEO-QA.md](../templates/SEO-QA.md) with evidence and PASS/FAIL/BLOCKED/NOT_RUN results; distinguish static validation from server behavior. Fix issues within scope and recheck. Do not report ranking/indexing from local QA.

## D. Production verification and maintenance

Only after specific authorization, check deployed final URLs, HTTPS, host variants, redirect mapping, real 404, effective headers/meta/robots/sitemap and asset responses. If authorized and available, inspect Search Console property, sitemap and representative URL evidence. Do not submit or change external settings without scope. Document baseline and unresolved checks. For existing site changes, compare actual current/approved architecture and observed metrics where available; preserve unaffected routes and avoid blanket canonical/redirect changes. SEO audits may be read-only; implementation requires authorized scope. Do not start a recurring monitoring or off-page campaign as an implicit part of website generation.
