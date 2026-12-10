# Delivery & Readout: Ship, Verify, and Test Against Purpose

Enter from an executable [Plan](plan-stage.md), thin [Spec](spec-stage.md), or `Hotfix` agreement. The delivering agent owns the integrated outcome; subagent returns never substitute for integration. Authority and `fail-closed` rules follow [SKILL.md](../SKILL.md).

## Advisory Method vs. Deterministic Gates

This skill provides **advisory** execution discipline; non-negotiable guardrails (protected paths, immutable tests, secret blocking, branch protection, production release approval) must be enforced by **deterministic repository checks, Hooks, CI gates, and host permissions**. Treat both as distinct layers—never claim advisory wording guarantees enforcement.

## Implementation & Verification

Check current state and remaining obligations first, reusing valid prior work. Before taking over a workspace that another actor may still write to, obtain concrete evidence that the writer has stopped or been isolated (idle time or branch switches alone are only hints); otherwise work in a clean isolated workspace and plan integration. Read current content before editing shared files so valid concurrent changes survive.

Deliver core commitments before edge polish; if the design breaks down, adjust via [Intake](intake.md) rather than forcing a broken path. Verify proportional to risk:
- **Fail-first bug verification**: reproduce the bug with a failing check or test first (commit the failing test when working in a test suite), then fix the underlying code **without weakening or deleting the test** (*fix the code, never the test*).
- Keep durable automated regression checks for real failure modes, and visually inspect key states for UI or document-layout changes.

Preserve raw verification output (exact command or observation, target/version, input conditions, result, and limits). Report failures, skips, unrun checks, and unavailable environments separately and verbatim. Never delete assertions, relax criteria, or rewrite reference docs to force a green check; escalate genuine requirement revisions via [Intake](intake.md).

## Integration & Pre-Merge Review

When receiving completed work, inspect the actual artifacts—check scope, basis, raw evidence, and remaining obligations—resolve partial completions or conflicts, and confirm completion only on the integrated result. When a write's outcome is ambiguous, inspect existing state first to avoid duplicates or silent overwrites.

Run one **pre-merge review** on every candidate increment (software and non-software alike) against active requirements, actual diffs, and applicable evidence, answering three questions:
1. **What was removed, compressed, or altered?** Where do essential capabilities and responsibilities now live, and are the rationale and impact sound?
2. **What problem does each new standalone entity solve?** Why couldn't an existing maintained source carry it, and is the added maintenance/sync cost justified? (Ordinary implementation details need no architectural defense.)
3. **Are any consequential decisions hidden inside?** Do changes to goals, user behavior, defaults, permissions, dependencies, compatibility, or delivery bars have explicit basis and authority?

Verify candidate artifacts directly against original commitments; treat author summaries and newly added requirements inside the candidate as unverified claims, and label author self-reviews honestly. Add risk-driven checks where relevant (permissions, migrations, process control, concurrency, destructive deletes, compatibility) plus a **complexity check** (duplicate implementations, consumer-free abstractions, unused standard capabilities, hidden sync costs—pruning only while protecting valid behavior, never substituting for correctness).

Verify active requirements, candidate state, target baseline, and evidence freshness before integrating. Resolve blockers before merging within existing authorization; without merge authority, hand over the reviewable candidate and exact pending action.

## Independent Whole-Review

Before stage/release sign-off, an explicit whole-review request, or user acceptance of an integrated version, run one **independent whole-review** on a fixed, retrievable, or reproducible candidate (once per scope and candidate; skip for single increments or `Wedge` probes).

Assign a **reviewer who did not author the candidate**, judged by actual involvement. Hand the reviewer only: active requirements and scope, the fixed candidate, and raw check output—strip out author self-assessments, summaries, and pass claims. When no qualified independent reviewer is available, fail closed: deliver the candidate with the verification gap, keeping whole-review and acceptance unready.

The reviewer samples critical scenarios independently—checking real usage, key failure boundaries, cross-item integration, necessary docs, and handoff retrievability—while separating direct observation, prior evidence, inference, and unverified areas. "No blockers found" is a valid verdict. Every blocker cites its basis (violated requirement, counterexample, or irreversible impact), consequence, and re-verification method, separating insufficient evidence from confirmed failure. The author gets one structured response per blocker (fix or evidence-backed rebuttal) for resolution; user trade-offs go to the user, and non-blockers return to the backlog. Any reviewer who helps fix the candidate loses independence for the revised candidate.

## Delivery, Current Truth & Archival

Deliver what changed in user-visible experience or outcomes, a candidate or demo exercisable in minutes, exact evidence boundaries, and a concise list of open decisions with recommendations. When third-party handoff or a next meeting is involved, assemble an `Outbound Pack` or prep pack via [Reality Impact](reality-impact.md). Static checks, automated tests, agent demos, real user paths, and actual value are distinct observations—never substitute one for another.

Keep candidate notes and artifacts in candidate status until accepted. Upon acceptance:
- Fold durable behavior, arguments, architecture, and experience commitments into **current truth**;
- Archive the round directory (e.g., `changes/<round>/`) with its rationale and evidence pointers;
- Bind acceptance to a concrete version and execute authorized release or delivery actions, recording integration, deployment/outbound send, recipient confirmation/acceptance, and observed effect separately.

When editing rules, Skills, or configs that steer agent behavior, re-verify actual agent actions and outcomes on real cases proportional to blast radius; when no sample exists, declare the verification gap instead of reciting the new rule.

Before any meaningful handoff, wait, or stop, leave retrievable artifacts, raw evidence, remaining obligations, next action, and resume conditions in the existing work location; feed reusable lessons back into repo knowledge or rules.

## Readout

Once delivered work meets real usage, production telemetry, experiment data, or post-meeting feedback, test real outcomes against **both** anchors to close the loop:

1. **Round [Intent](intent-stage.md) / [Spec](spec-stage.md) pivot & stop-loss triggers**: Did this round's vehicle hold up, need local refinement, or get falsified by reality?
2. **Repo [PURPOSE.md](purpose-stage.md) (Real Bet & Conflict Tie-breakers)**: Did the outcome genuinely advance the line's Real Bet, or are we polishing the wrong shell?

Record one explicit **4-way exit** in the work location or archived round summary:

- **Continue**: Current vehicle holds and current truth is updated; start the next round from the next gap (`Hotfix` in place, or a new `changes/<round>/` round).
- **Re-shell**: `PURPOSE.md` still holds, but the current vehicle is falsified or cost-imbalanced; stop patching and open a fresh [Intent](intent-stage.md) + [Spec](spec-stage.md).
- **Revise `PURPOSE.md`**: Real-world contact shook the Real Bet, Conflict Tie-breakers, or Hard Red Lines; step outside the current vehicle and revise [PURPOSE.md](purpose-stage.md) with user decision.
- **Close**: Delegated goal is fulfilled with no remaining obligations; archive the round and stop (never claim unconfigured background maintenance).
