# AWDF-005.2 — Knowledge standard

Status: draft for review. Normative source selection, scope, claim traceability and reusable knowledge management. This is not a factual database itself or proof of source truth. Follow [governance](../decision-rules/governance.md), [discovery](../workflows/01-discovery.md) and [product planning](../workflows/02-planning.md).

## 1. Purpose

Reuse maintained brand and market knowledge across website projects without requiring the specialist to attach the same file every time. Retrieve only relevant material, preserve original provenance and limitations, and keep project-specific decisions separate from factual evidence. Do not confuse a registered KB, a research observation, a verified source and an approved public claim.

## 2. Scope model

| Layer | Content | Boundary |
|---|---|---|
| BRAND_GLOBAL | Brand identity, documented product taxonomy, terminology, evidence of general properties | Global means general background, not worldwide availability or eligibility |
| BRAND_GEO | Brand facts specific to one market, such as observed language, documented regional product conditions or supported platforms | Exact brand + GEO + applicable conditions/date; no transfer to another GEO |
| GEO_CONTEXT | Independently sourced local context, language conventions, regulatory or market constraints | Not evidence that a specific brand operates or offers a feature in that market |
| PROJECT | Supplied evidence, research exports, project-specific source observations and approved scope | Applies to that project unless reviewed and deliberately promoted |

Language, GEO, currency, device, authentication state and operator/domain identity are independent dimensions. A Russian-language observation in BYN does not prove availability for all Russian-speaking readers, or any other market. WW is an explicitly global editorial scope, not a country and not a universal availability claim. For multi-GEO projects evaluate each market separately; do not combine conditions into an artificial global offer. Project priorities never override evidence.

## 3. Library discovery

Use [library navigation](../knowledge/README.md) and [catalog](../knowledge/CATALOG.md). When the brand/subject and market are known:

1. Match the exact subject or unambiguous registered alias. Distinguish similarly named entities and operators. If ambiguity matters, ask one focused question.
2. Select relevant BRAND_GLOBAL, exact BRAND_GEO and GEO_CONTEXT entries; include inspected project materials. For WW select relevant Global entries and only explicitly scoped market examples when the brief warrants them.
3. Inspect the catalog status and exact snapshot at its immutable reference. Check access, relevance, version and provenance. Do not treat a catalog row or a URL as if its content had been read. Do not fetch a mutable latest branch in place of a pinned snapshot.
4. Register selected snapshots and relevant source IDs in BRIEF.md. Preserve exact references in BLUEPRINT.md and relevant project decisions. Mark missing or inaccessible material, then research within authorized access or ask for the smallest necessary supplement. Absence of a KB alone is not a blocker for every site.
5. Extract only material claims needed for planned pages. Avoid loading entire unrelated brands or GEOs, and never send restricted source material to an unauthorized external service.

A snapshot may be registered for use but still contain outdated, conditional or disputed facts. Registration is permission to consult within the recorded scope, not approval of every assertion or permission to publish its contents.

## 4. Source and claim records

Use the [knowledge template](../templates/KNOWLEDGE.md) for reusable snapshots. Each source record has a stable ID, actual locator (URL or authorized file/section), source type, publisher if known, exact applicable identity/market, observed or published date when known, access status and limitations. Record retrieval/check date separately from source date. Never invent dates, source links or publication identity.

For each material fact or statement that may appear on a page, retain a stable claim ID within its snapshot, exact proposition, supporting source IDs and precise locators, scope, conditions, as-of date, verification status, public-use constraints and known limitations. Several sources may support one claim; a single source can support multiple claims. Source IDs must resolve; use snapshot ID plus immutable revision to disambiguate local IDs across KBs. Do not reproduce entire documents or create a synthetic citation for private evidence. Public links must actually support the associated claim and be suitable to publish.

Use these evidence states:
- SUPPORTED: inspected evidence supports the bounded proposition; not a claim that the fact remains current forever.
- OBSERVED: firsthand or supplied observation scoped to the specific conditions; do not generalize to all accounts or markets.
- UNVERIFIED: plausible or supplied assertion without adequate inspected support.
- CONFLICTING: relevant evidence materially disagrees; no unqualified assertion until resolved.
- STALE: source is superseded or freshness cannot support the intended present-tense claim.
- RESTRICTED: not suitable for public reproduction or citation under the applicable access, rights or privacy constraints. This restriction can coexist with any evidence state.

Use supported claims only within their verified scope. Observations require explicit contextual qualification and public-use clearance. Unverified, conflicting or stale claims may guide further research, not be presented as current fact. Restricted evidence may inform an internal question or research direction only as permitted; it does not automatically authorize public factual claims, source excerpts or screenshots.

## 5. Scope, conflicts and freshness

Evaluate applicability before choosing the strongest evidence. A narrower relevant source can supersede a general statement only for its actual scope; neither a newer date nor the GEO layer automatically wins. Compare actual proposition, authority, operator/domain, date, market and observation conditions. For regulatory status, consult appropriate official current records; for documented product functionality, use applicable first-party documentation or clearly scoped genuine observations. Independent sources may corroborate; competitor pages and search snippets are leads, not automatic evidence.

If records disagree, preserve both and their exact scope, distinguish apparent differences caused by conditions or dates from real conflict, and seek better evidence. Record the resolution and its basis or omit/qualify the affected statement. Do not silently overwrite Global with GEO or pick the commercially convenient claim. An approved site concept does not make an unsupported claim true.

Freshness is claim-specific. Before public release recheck time-sensitive material when applicable and accessible (e.g. licence status, terms, restrictions, pricing, offers, availability, download destinations, security-related claims). Record last check and source dates; use historical facts in historical tense. If current evidence is unavailable, state the limitation, remove unsupported present-tense content or block the affected publication. No universal expiry interval guarantees truth. A maintainer can set a documented review deadline per snapshot/claim; reaching it triggers review, not automatic replacement.

## 6. Project integration

Discovery records selected snapshots, their scope, unresolved gaps and what was actually inspected. Concept maps material reader requirements to evidence IDs, identifies missing sources and decides whether to research, narrow, omit, defer or block. Editorial production uses the same references and qualifiers; see the [editorial standard](editorial.md) and [production workflow](../workflows/editorial-production.md) for prose and review. Before QA/release, compare actual claims against the selected evidence, review freshness, public-use eligibility and any changed source inputs. Document the results, not just a generic "verified" checkbox.

If evidence for a required topic is unavailable, do not fill the gap with generic prose presented as fact. Propose a narrower truthful page or a change to the approved plan according to governance. For nonessential material, omission may be appropriate within approved variance. A known factual or rights issue blocks the affected action even when a prior decision approved the design/content.

Search research remains a separate evidence class. Record provider, query, GEO, date and measured scope; no invented metrics or claims that a semantic hypothesis is verified demand.

## 7. Updating the library

The shared library is read-only during website production. A site agent may suggest a correction or new snapshot, with source references, precise changed claims and limitations; it may not silently promote project evidence or modify the central library. An authorized framework/library maintainer reviews scope, evidence, rights and privacy, creates a new immutable snapshot, updates catalog and supersession status, and submits for review. Old references remain resolvable as far as authorized storage and retention permit. Never retain credentials or private data just to preserve history; if removal is necessary, record an access/retention limitation without reproducing restricted content.

Do not automatically migrate existing sites to new snapshots. Propose a scoped update, identify changed facts/pages and required QA, and obtain authorization where approved scope is affected. A discovered material error or rights issue must be flagged and affected publication stopped; version pinning is not permission to publish known falsehoods. See governance and project state for exact reviewed references.

## 8. Acceptance

A knowledge selection is ready when relevant catalog entries were actually inspected or explicitly recorded inaccessible/absent, claims are traceable to real applicable sources, unresolved gaps have a treatment, and restricted material is segregated. A catalog, a snapshot or a list of claims is never proof of current factual verification by itself. See [knowledge scenarios](../examples/knowledge-scenarios.md); these are unexecuted synthetic fixtures.

The scope and revision concepts adapt the inspected Site Generator [Site Blueprint evidence contract](https://github.com/zibzwow/site-generator/blob/ec674c7f0a1d8c4636ef93f5350851b0d4898b50/docs/site-blueprint-v1.md) without a required JSON schema, database or importer.
