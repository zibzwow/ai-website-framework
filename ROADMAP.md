# AWDF roadmap

Status: v0.1 Alpha integration. AWDF-001 through AWDF-007 were accepted for continuation by the Product Owner in conversation; the original stacked PRs #1–#13 form the implementation history. Their exact head chain is included in the Alpha integration branch. AWDF-008 pilot protocol is prepared; actual runs and v1.0 acceptance are pending.

| ID | Deliverable | Acceptance target |
|---|---|---|
| AWDF-001 | Repository architecture | Entry point, map, boundaries, stage skeleton and roadmap reviewed |
| AWDF-002 | Agent orchestration | New/continue/maintenance/contribution modes, deterministic routing, missing module handling, approval transitions; no runtime required |
| AWDF-003 | Adaptive discovery | Minimum required inputs, optional research, missing evidence behavior, no repeated questions; tested with synthetic dialogues |
| AWDF-004 | Project state and decisions | Resume from files, track framework revision and scoped approvals, protect approved assets, handle inconsistencies |
| AWDF-005.1 | Product standard | Reader tasks, route and page architecture, flexible Blueprint, planning workflow and two playbooks |
| AWDF-005.2 | Knowledge standard | Global/GEO source inventory, evidence selection and scope |
| AWDF-005.3 | Editorial standard | HCGF-based writing and editing, evidence and content depth |
| AWDF-005.4 | SEO standard | Semantic research, metadata, links and structured data |
| AWDF-005.5 | Design standard | Art direction, UX/UI, media and visual verification |
| AWDF-006.1 | Development standard | Simple static architecture, reusable source, deterministic build, preview, security and technical handoff |
| AWDF-006.2 | Release standard | Isolated production output, redirect/host configuration, deployment prerequisites and authorization |
| AWDF-006.3 | Integrated production workflow | Integrated QA, maintenance, release candidate gates and end-to-end handoff |
| AWDF-007 | Reusable QA toolkit | Portable checks with observable output and explicit limitations; synthetic fixtures |
| AWDF-008 | Team pilot | Timed independent specialist runs, quality and manual effort comparison, revision based on actual results |

v1.0 readiness: validated workflow, no blocking defects in pilot release candidates, no mandatory manual coding, documented limitations and a measured attempt at the 120-minute target. Test at least one junior-led pilot and test portability across available agents before claiming team-wide readiness.

Next: execute the [controlled pilot protocol](pilots/PROTOCOL.md), record actual results and prioritize observed defects. Do not add speculative features or claim pilot success before evidence.
