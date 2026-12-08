# Design production — direction → visual concept → assets → implementation review

Status: draft for review. Subworkflow of Concept, Development, QA and Maintenance. Follow [design standard](../standards/design.md), [product](../standards/product.md), [knowledge](../standards/knowledge.md), [SEO](../standards/seo.md), [orchestration](orchestration.md) and [governance](../decision-rules/governance.md). This module does not authorize full development or external publication. Follow the [development workflow](03-development.md) for source implementation. Use [integrated QA](04-quality-assurance.md) for final review and [release](05-release.md) for candidate/deployment handling.

## A. Concept (before full development)

1. Read the brief, candidate route map, SEO map, audience/locale, editorial direction, actual available brand materials, competitor/reference observations and asset restrictions. Do not ask the specialist to choose fonts, colors or UI components by default. Inspect actual references where accessible; distinguish observed design from suggested inspiration.
2. Recommend a site-specific visual thesis and design system. Define hierarchy, typography, tokens, shared header/footer and navigation, page compositions, responsive behavior, content treatment and accessibility. Explain how choices serve real tasks and distinguish genuine site identity from the subject brand.
3. Produce an inspectable visual concept for home and materially distinct representative layouts at mobile and desktop. Prefer a lightweight local prototype or genuine visual artifact, scoped to communicating direction; label mock data, provisional images and limitations. Do not build every page before approval, publish a prototype, or substitute a written description for actual visual evidence. If tooling cannot provide a visual artifact, report limited draft status and offer the smallest supported next action.
4. Identify useful images by slot, including what can be created with available tools, what needs authorized genuine source material, what is required, and permitted optional fallbacks. Avoid asking for assets before checking supplied/accessible materials. Prepare the [art direction](../templates/ART-DIRECTION.md) and [image plan](../templates/IMAGE-PLAN.md), or explicitly record no planned media.
5. Link actual reviewed artifacts and references from Blueprint. Present one recommended direction, representative visual concept, page and navigation rationale, image plan and limitations as part of the ordinary Concept gate. Record exact scope: approved direction and any actually reviewed assets, not automatic approval of all future media. Additional concepts or asset-specific approval are needed only for consequential unresolved decisions or deviations per governance.

## B. Asset production and responsive implementation

After authorized Development or scoped maintenance, create/retrieve required assets with available authorized capabilities. Preserve actual origins and rights, distinguish artwork from evidence, keep approved originals and derive optimized variants without substantive edits. If the agent cannot generate/retrieve a required image, identify exact missing slot and request a suitable source or revised approved scope; use preapproved optional fallback when applicable. Do not use invented file paths or publish placeholders.

Implement shared tokens and UI patterns, then route-specific layouts based on reader task. Use actual editable HTML/CSS/JS or chosen build approach; do not make a static picture the website. Ensure real navigation, semantic markup, accessible interactions and mobile-first composition. Verify assets in context; compare rendered candidate to approved references and scope. Adjust ordinary spacing, responsive behavior and technical optimization autonomously within approval; obtain scoped authorization for material design/asset changes.

## C. Visual and interaction QA

Use actual candidate reference and [DESIGN-QA.md](../templates/DESIGN-QA.md).
- Record browser, viewport, build identity and actual screenshot/report paths. Inspect all material routes at a representative mobile (390px) and desktop (1440px) width, and representative distinct/stress layouts at 320/768/1024px; adapt to actual locale/content and justify exceptions. If no capture or rendering capability is available, mark affected checks NOT_RUN or BLOCKED. Automated route checks and screenshot capture are not substitutes for reviewing visual output.
- Verify first screen, full-page hierarchy, text scaling/reflow, menus/TOC/keyboard focus, relevant interactive states, contrast and controls. Check actual responsive image selection, decoding, crop and original preservation. Record accessibility checks actually performed, not a blanket WCAG claim.
- Correct blocking defects within scope, retain approved decisions and rerun affected checks. Inspect shared components across affected routes. Link actual evidence and material limitations to project state and overall QA. Review performance with SEO standard, separating lab and field data.

## D. Output and boundaries

Concept outputs: site-specific design direction, representative visuals and image plan bound to the reviewed Blueprint. Development/QA outputs: actual editable site layouts, asset manifest with original/delivery references, design QA and evidence. Keep internal materials outside public release output. A concept, image plan, visual score or passing screenshot check is not release approval. No mandatory Figma project, extra app, fixed component kit or separate model.

See [synthetic design scenarios](../examples/design-scenarios.md). The workflow and fixtures have not been tested with actual agents or rendered sites in this task.
