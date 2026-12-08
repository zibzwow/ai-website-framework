# AWDF-005.1 — Product standard

Status: draft for review. Normative for product planning, not a content, design, SEO or development standard. Read [planning workflow](../workflows/02-planning.md) and [governance](../decision-rules/governance.md).

## 1. Product objective

Build a coherent website that helps its intended reader complete real tasks and expresses the actual site's identity. Search discovery matters, but traffic potential is not a substitute for usefulness, accuracy, lawful operation or genuine identity. A successful page resolves a distinct need better than a generic repeated template. Do not promise rankings or conversions.

Start from the confirmed brief, available evidence and intended market. Design from reader tasks rather than from an arbitrary number of pages, blocks, keywords or words. The specialist decides business priorities and approves the concept; the agent proposes architecture and ordinary implementation choices.

## 2. Site type and scope

Initial supported types:

| Type | Choose when | Typical scope (not quota) |
|---|---|---|
| Brand Portal | A single brand has several distinct product, account, reference or support topics that justify useful standalone pages | 10–20 pages |
| Brand Landing | A small set of closely related reader tasks can be answered coherently in one or a few pages | 1–5 pages |

Use the relevant [Brand Portal](../playbooks/brand-portal.md) or [Brand Landing](../playbooks/brand-landing.md) playbook. Do not force a portal onto a narrow brief. Review portals and unrelated niche sites are not yet standardized; propose a separately scoped draft rather than claim validated support.

A domain or brand name alone does not determine site identity, target GEO, affiliation or permitted commercial activity. An independent reference must remain recognizably independent throughout its navigation, copy and visual identity; never imply an official account interface or invent a partnership. For regulated or restricted products, record market and audience constraints, rights and publication prerequisites; an approval cannot replace factual or legal verification.

## 3. Site architecture

1. Identify the main reader tasks and topic groups from the brief, evidence and actual search research if available. Mark inferred search intents as hypotheses.
2. Cluster related tasks and propose a primary destination for each major intent. A standalone route needs a distinct purpose, enough supported material and a clear reason to exist. Combine topics where the distinction is only a keyword variation; separate when reader goals, evidence, scope or task sequence differ meaningfully.
3. Identify the home page's role, primary navigation, relevant parent/child relations and supporting or reference pages. No required fixed page list. An about, safety, support or disclosure destination may be needed because of site identity, actual product risks or requirements; do not generate empty legal boilerplate or invent policies.
4. Choose clean, stable, unique paths, with exactly one root. Prefer consistent trailing-slash directory routes for static pages. Avoid route collisions, reserved asset/error paths, case variants, unsafe names and gratuitous nesting. Specify locale strategy if multiple languages are actually in scope; do not multiply routes purely to capture queries.
5. Define each page's navigation visibility, contextual entry points, meaningful exit links and intended index/sitemap inclusion. A page may be absent from main navigation but must have a justified discovery path. Sitemap/index intent is planning data, not permission to publish.
6. Review architecture against scope, evidence, reader benefit, intent overlap and realistic production budget. Do not add doorway pages, near-duplicate location or keyword pages, or thin pages to hit a numerical target.

## 4. Page planning contract

For every proposed page record:

- Stable page ID, exact route, language/locale if different from site default, navigation label and role in architecture.
- Reader task: a concrete question or outcome; primary search intent, secondary topics and the research basis (verified source reference or hypothesis).
- Page purpose and distinct value relative to nearest overlapping pages.
- Material coverage requirements and evidence needs; supported limitations, market scope, date and unresolved gaps. Refer to BRIEF.md evidence IDs instead of copying source bodies.
- Ordered content groups with stable IDs for material sections/anchors; identify required coverage and optional groups, with any permitted alternative or fallback. A page-level Hero, if useful, has a purpose rather than a mandatory visual format.
- Important contextual links and their purpose; required destinations/anchors vs preferred connections; expected next reader action.
- Metadata direction and any expressly fixed values; no forced final wording at product planning unless the specialist approves exact wording.
- Image/visual needs, if any, including purpose, intended origin, required/optional status and fallback. Follow the [design standard](design.md) and [design workflow](../workflows/design-production.md).

Choose the structure to serve the task. Possible structures include overview, product explainer, comparison, step-by-step guide, support reference and editorial article. These are descriptive patterns, not layout enums. Do not require a fixed section count, Hero, FAQ, table, cards or a fixed component registry. Use sections and hierarchy only when useful. Preserve a clear main subject and a meaningful reading order.

## 5. Evidence and product boundaries

At planning time list what must be known to deliver the reader task, and which supplied/inspected sources may support it. An evidence reference is not proof of truth. If evidence is insufficient, research within authorized access, narrow the claim or page, omit the optional material, or propose a scope revision. Never fabricate product availability, interfaces, prices, licensing, rankings, testimonials, or search demand to complete a plan. Do not convert private observations into public claims without scope and rights review. Detailed source rules belong to the knowledge and editorial standards.

For external actions or CTAs, define the reader purpose and required destination verification. A plan must not include credentials, misleading official branding, unverified login or download paths, or imply approval to activate an external integration. Where an action cannot be safely or genuinely supported, use a transparent informational alternative or leave it out.

## 6. Blueprint and controlled variance

The Blueprint is a concise project-local planning contract in Markdown, not finished text, executable code or a Site Package. Use [template](../templates/BLUEPRINT.md). Preserve distinct draft and reviewed revisions and bind approval through DECISIONS.md, not self-declared approval.

**Protected once explicitly approved:** project identity and market scope, site purpose/type, required route set and page roles, material coverage/reader tasks, required navigation and contextual destinations, expressly fixed metadata, visual direction, required assets and material evidence limitations. Exact order or section IDs are protected when explicitly designated as required (including anchors that other pages link to). Optional routes/sections must have explicit conditions and no broken dependent links; an omitted optional group never waives required coverage.

**Flexible within the approved contract:** natural wording and length, unfixed metadata, paragraph structure, component choices, technical implementation, optional group omission or approved fallback, responsive arrangement that preserves intended hierarchy. A helpful additional contextual link is permitted if valid and not contrary to an approved constraint. A major change in purpose, page set, materially approved structure or imagery requires a scoped decision per governance. Preserve approved originals. Do not invent facts to satisfy a section.

No mandatory JSON schema, layout enum, exact component registry, fixed theme, fixed page count or exact word target. A Markdown plan may be concise for small sites. Approval binds the reviewed artifacts and relevant input revisions according to governance. A later source change that affects material claims must trigger a review of the affected scope.

## 7. Product acceptance checks

Before presenting the concept, inspect actual proposed routes and links. Verify unique route/ID values, root presence, valid destinations, absence of unplanned duplicate intent, meaningful coverage, clear site identity, supported scope, explicit evidence gaps, visual needs and a justified type. Distinguish machine-checkable structure from human semantic review.

Before accepting implementation, compare actual pages and meaningful links to the approved plan. Record missing/extra routes, missing required groups or destinations, incorrect locale/identity, missing required assets, changed protected decisions and any allowed optional variance. Inspect content for actual reader value and evidence fit; structural conformity alone is not a quality pass. Classify blocking defects vs optional improvements, and obtain scoped approval when material change is needed.

## 8. Provenance and limitations

Adapted from the planning principles in [Site Blueprint v1.0, exact revision ec674c7](https://github.com/zibzwow/site-generator/blob/ec674c7f0a1d8c4636ef93f5350851b0d4898b50/docs/site-blueprint-v1.md), notably reader tasks, evidence gaps, planned links/media, explicit variance and independent semantic review. This standard deliberately does not inherit the Site Generator schema, importer, registry or strict per-component matching. The 120-minute target and agent adherence still require pilot evidence. See INDEX.md for current module status.
