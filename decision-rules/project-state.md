# AWDF-004 — Project state and recovery

Status: draft for review. This module is normative for agent behavior within AWDF; it is not a database or executable state machine. See [orchestration](../workflows/orchestration.md) for mode routing and stage gates and [governance](governance.md) for the approval contract.

## 1. Single project, separate records

Maintain two lightweight Markdown records in the authorized website workspace, not in the shared AWDF repository.

- PROJECT-STATE.md is a mutable checkpoint: what is currently known, what actually happened, blockers, and the next action.
- DECISIONS.md is an append-only logical ledger: consequential decisions, scope, revision, approval evidence, supersession, and revocation. Never overwrite an earlier decision to make history appear different. Corrections are new entries.
- BRIEF.md is the input and evidence inventory; BLUEPRINT.md is the concept once defined; QA.md aggregates actual checks for the exact candidate (see [integrated QA](../workflows/04-quality-assurance.md)). Link to these rather than duplicating their contents into state.
- Source code, assets, build output, version history and test evidence are primary evidence of implementation. State summarizes them; it does not prove them.

Use [state template](../templates/PROJECT-STATE.md) and [decision template](../templates/DECISIONS.md). These are agent-maintained records. A specialist is not required to fill them out. Keep them outside public site output and never include credentials, personal account data, private keys or unnecessary private chat contents.

## 2. Minimal checkpoint contract

Record a stable project identifier, intended hostname (or unknown for a bounded local draft), workspace identity, framework repository and exact resolved commit, mode, stage and status, current authorized scope, artifact references and observed revisions, active decision IDs, blockers, pending questions, last verified result and one concrete next action.

Use stages DISCOVERY, CONCEPT, DEVELOPMENT, QA, RELEASE, MAINTENANCE. For the current stage use NOT_STARTED, IN_PROGRESS, WAITING_FOR_USER, BLOCKED, COMPLETE. For individual checks use NOT_RUN, PASS, FAIL, BLOCKED or NOT_APPLICABLE with reason and evidence. Do not equate COMPLETE with approval or published. Record publication as a separate observed state (not authorized, authorized but not deployed, deployed but unverified, or verified) with target and evidence as applicable. Revocation or uncertainty must be visible.

Use an immutable reference for material artifacts: full commit SHA when the relevant content is committed and matches it, or a digest of the actual relevant files/manifest for local work. For a dirty workspace record that fact and a content reference for affected files, not only HEAD. Never invent a revision or a digest. If unavailable, record unknown, and do not claim exact approval binding. Do not use a self-referential hash of a state file that includes its own digest.

The website content revision and the framework revision are different things. Do not silently replace either reference with a current branch name.

## 3. Checkpoint when it matters

- On initialization, after receiving essential user input, after recording a decision, at a completed material work unit, before an approval request, after QA, and before ending or handing off: update the relevant project records and next action.
- Persist actual results, not intended work. A partially completed operation is recorded as incomplete.
- When a user gives an explicit decision, append the ledger entry with evidence before marking the gate satisfied in state. Verify writes by reading them back when tools allow.
- Keep ordinary intermediate updates concise; do not generate long logs for each command.
- If writes are not possible or fail, disclose which record was not saved and provide the minimal handoff in chat. Do not mark the checkpoint as persisted. If approval cannot be recorded reliably, do not advance an irreversible action.
- If concurrent edits or a changed working tree are detected, stop affected writes, inspect differences and reconcile without discarding another person's work. Do not force-push, reset or overwrite unrecognized changes.

No Git integration is required: a normal local folder and stable content references suffice. If using version control, use authorized branches and commits only. No implicit push, merge, or deployment.

## 4. Resume protocol

1. Confirm the requested project and workspace. Do not resume a different site with a similar name.
2. Read project instructions, PROJECT-STATE.md, DECISIONS.md, BRIEF.md and relevant referenced artifacts. Resolve the pinned AWDF revision and load its relevant modules. If unavailable, disclose the limitation and do not silently substitute the latest revision.
3. Check actual files, version/digest references, active decisions, QA evidence and, if relevant and authorized, observed deployment status. A copied checkpoint, a successful build, a file timestamp or a prior assistant summary cannot establish human approval.
4. Reconcile differences: actual verified artifacts establish what exists; explicit recorded user decisions establish authorization. Neither substitutes for the other. If evidence is missing, mark the corresponding claim unverified. If a mismatch changes approved scope or release identity, stop that affected action and apply governance.
5. If records are missing, reconstruct only what the inspected artifacts and accessible user decisions support. Preserve existing files. Ask for the minimum missing approval or input, not a repeat of all discovery. Unknown past approval remains unknown.
6. Select the earliest unresolved prerequisite relevant to the request. Summarize recovered status in a few lines and continue the next authorized action if feasible. Do not restart completed stages merely because the model or conversation changed.

When a user asks to change an existing site, retain the previous baseline and open a scoped MAINTENANCE task. Revisit only affected gates and checks. Preserve unrelated approved decisions.

## 5. Framework version changes

New projects may start at the explicitly selected accessible framework revision; record the exact commit. For existing projects use the recorded revision. An upgrade requires a proposal identifying the old and new revisions, relevant rule changes, impacts on previously approved work, and needed regression checks. Record explicit approval before adopting it. If an old standard is inaccessible, ask for access or an authorized migration; do not falsely claim compliance.

## 6. Handoff

A useful handoff is a small checkpoint containing: project/workspace, framework revision, site artifact revision, current stage/status, scope, active decision IDs and evidence paths, blockers or unverified checks, and next authorized action. If files are unavailable to the receiving agent, provide accessible references or request access. A chat handoff alone is not a backup or proof of saved state.

See [synthetic acceptance scenarios](../examples/state-decision-scenarios.md). They have not been executed against actual agents.
