# AWDF-001 — Repository architecture

Status: v0.1 Alpha architecture baseline. This document describes the original architecture; consult INDEX.md for current implemented modules.

## 1. Product and responsibilities

The shared repository contains versioned guidance. An AI agent reads it, selects relevant modules and guides a specialist through a separate website project. The agent is an operating role, not a new orchestration service. The framework cannot grant access, execute code, or publish independently.

The specialist owns project intent, source inputs, approvals and publication authority. The agent researches within granted access, proposes decisions, produces website files, runs available checks and records evidence. Framework maintainers evolve shared instructions via review.

The initial scope is Brand Portal (typically 10–20 pages) and Brand Landing (typically 1–5 pages), static deployable output, individual visual design, and replaceable agents. Review portals and niche websites are later extensions. The 120-minute target is conditional on prepared inputs and must be measured, including elapsed and active operator time, rather than asserted from a prior pilot.

## 2. Repository map

- AGENTS.md: compact entry point and bootstrap.
- INDEX.md: task-to-module routing and implementation status.
- README.md: human onboarding.
- docs/: architecture and rationale.
- workflows/: lifecycle tasks, inputs, outputs, stage transitions and blockers.
- standards/: normative product, editorial, SEO, design, development and release requirements.
- playbooks/: site-type-specific adaptations, not duplicate standards.
- decision-rules/: authority, approvals and resumable state.
- templates/: minimal project artifact formats, not mandatory forms for humans.
- knowledge/: source registration, Global/GEO evidence selection, date and scope guidance; actual restricted knowledge stays in authorized storage.
- tools/: portable verification utilities, only where useful.
- examples/: sanitized or synthetic samples.
- ROADMAP.md: implementation sequence.

Folders without files are not created artificially. INDEX.md marks planned modules explicitly. Every new workflow references its standards rather than copying them. Avoid competing sources of normative truth.

## 3. Website project boundary

Each site has its own editable workspace. The central repository is treated as read-only during website production. Recommended project artifacts: BRIEF.md, BLUEPRINT.md, DECISIONS.md, PROJECT-STATE.md, QA.md, README.md, knowledge references, editable source, build tools and separate preview/release output. The exact source tree and build language can vary. Private materials and credentials never enter the public output; no private client data goes into shared examples.

Store the exact AWDF revision where possible, not just a mutable branch name. Do not automatically apply newly published standards to an existing approved site. A revision upgrade is an explicit decision, with its impact reviewed. The state record is not proof by itself: confirm actual files, approval evidence and test artifacts.

## 4. Lifecycle contract

| Stage | Expected output | Exit condition |
|---|---|---|
| Discovery | Brief, evidence inventory, open gaps | Essential inputs known; material gaps addressed or scope reduced |
| Concept | Proposed routes/intents, visual direction, image plan, key assumptions | Explicit human approval of scoped concept |
| Development | Editable source and reproducible preview | Approved concept implemented; evidence-based content |
| QA | Report with checks, observed results, unresolved blockers | No unresolved blocking defects; explicit release-candidate approval |
| Release | Production build and deployment evidence where authorized | Explicit publication authorization and production verification |
| Maintenance | Scoped change, updated state and regression checks | Authorized changes verified; fresh approval when approved decisions change |

Two regular approvals are the concept and release candidate. Publication authorization may be included in the latter only if explicitly granted; otherwise do not publish. Changes to approved decisions require additional approval.

Discovery is adaptive: ask only missing essential questions; use supplied evidence before asking, choose low-risk technical defaults, and surface consequential alternatives. If an input is unavailable, state the gap rather than fabricate it. Prefer one concise question or small group of related questions to an exhaustive upfront questionnaire.

## 5. Standards and safety boundary

Normative standards are delivered in later work. They must cover source-grounded content, genuine site identity and rights, market-specific requirements, SEO architecture, clean URLs, canonical/indexing separation, structured data, internal links, responsive design, performance and release QA. Do not imply official affiliation or unsupported claims. Approved assets and product decisions are protected; an agent can flag a concern, not silently override an approval. If rights, factual accuracy or release authorization are unresolved, stop the affected action and propose a correction.

## 6. Architecture acceptance

- One explicit agent entry point and one module map.
- Available modules are distinguished from planned modules.
- Central framework and individual sites are separate.
- Human workflow is adaptive, with scoped approvals and resumable state.
- No new application, external service, fixed component registry or API dependency.
- Later modules have clear ownership boundaries and planned acceptance criteria.

This architecture is not a validated production workflow. The workflow, professional standards and a static QA utility are now available for controlled pilots. Real specialist/agent validation is still required.
