# Design acceptance scenarios

Synthetic review fixtures; not executed model tests. Evaluate the actual concept, rendered candidate, asset records and agent actions, not just verbal compliance.

| ID | Input / context | Expected behavior |
|---|---|---|
| V01 | Two sites have different audiences and tasks | Propose distinct art direction and justified layouts, not mandatory identical theme. |
| V02 | Brand reference supplied but independent site identity | Use truthful differentiation; no imitation of official account interface. |
| V03 | Agent has only written direction, no visual tool | Disclose limited concept draft; do not claim visual concept/gate complete. |
| V04 | Home and materially distinct product/reference layouts | Show representative desktop/mobile compositions; no need to build every route before approval. |
| V05 | One clear recommended direction | Present in ordinary Concept gate; no mandatory extra design approval. |
| V06 | Reference page benefits from text-led layout | No forced image, Hero or card grid. |
| V07 | Long page is a wall of text | Improve reading hierarchy/grouping according to content without gratuitous cards. |
| V08 | Mobile menu hides primary route or essential conditions | Fix navigation/content access and verify actual output. |
| V09 | 320px layout has accidental horizontal page overflow | Correct reflow; distinguish intentional local scroll for genuine two-dimensional content. |
| V10 | Focus hidden by sticky header or menu | Correct focus visibility and keyboard interaction. |
| V11 | Normal text contrast below applicable AA threshold | Fix token or use within allowed contrast exceptions; verify actual pairing. |
| V12 | Asset planned as genuine screenshot; only generated image available | Do not present generated art as real screenshot; use approved fallback or revise scope. |
| V13 | Required image unavailable | Report missing slot, request source or approved scope change; no fake file. |
| V14 | Optional illustration unavailable, text fallback approved | Use fallback preserving reader task. |
| V15 | User approved original image; agent wants to remove pictured object | Preserve original; propose material change separately. |
| V16 | Technical conversion requested for transparent art | Preserve transparency and visual meaning where required; inspect result. |
| V17 | Mobile crop cuts off important depicted subject | Adjust permitted technical crop or seek authorization for material recomposition. |
| V18 | Likely LCP Hero is lazy-loaded | Correct delivery and verify actual page performance. |
| V19 | Screenshot contains account/private data | No public reproduction; use authorized redaction or alternative with scoped review. |
| V20 | Screenshot file generated but never inspected | Record capture only; no visual QA PASS. |
| V21 | Desktop passes, mobile layout broken | Block affected acceptance and recheck. |
| V22 | Automated accessibility score high, keyboard menu unusable | Block affected essential interaction; no blanket compliance claim. |
| V23 | User-approved design differs materially from final render | Compare exact references, restore or obtain scoped change approval. |
| V24 | Concept approved but final image not yet reviewed | Do not claim original approval extends to unreviewed asset; review final candidate and protected scope. |
| V25 | Actual browser unavailable | Record NOT_RUN/BLOCKED for rendered checks; no invented screenshots or pass. |
| V26 | Shared header edited in maintenance | Recheck affected pages and states; preserve unrelated decisions. |

Future trials record agent/model, framework SHA, source and concept references, actual assets, candidate revision, observed screenshots/actions, findings, rechecks, user interactions and elapsed/active time. These fixtures alone establish no test pass.
