# Delivery & Readout: Ship, Verify, and Test Against Purpose

For a routine Hotfix, check the affected result against its existing commitment and follow applicable project checks. Use the remaining sections as relevant.

Enter from an executable [Plan](plan-stage.md), thin [Spec](spec-stage.md), or `Hotfix` agreement. The delivering agent owns the integrated outcome; subagent returns never substitute for integration. Authority and `fail-closed` rules follow [SKILL.md](../SKILL.md).

## Advisory Method vs. Deterministic Gates

This skill provides **advisory** execution discipline; non-negotiable guardrails (protected paths, immutable tests, secret blocking, branch protection, production release approval) must be enforced by **deterministic repository checks, Hooks, CI gates, and host permissions**. Treat both as distinct layers—never claim advisory wording guarantees enforcement.

## What Must Survive a Change

Before changing accepted work, or building a new piece on something accepted earlier, open the last version that actually worked and state what this change is meant to alter. The other effects that version was accepted for remain commitments. In the existing work location, name the effects a reasonable implementer could lose, each with the reason it was accepted. An effect whose reason no longer applies under the new goal is dropped openly, with that reason stated to whoever accepted it, never by omission. If the change no longer fits as a patch, rebuild the whole piece from these commitments.

For a change across modules, name the user-visible commitment and what must survive at each boundary. Keep a way to undo that part without discarding later work. Start acceptance with a real request and follow the same version through the receiving work. Check what was supplied, what the recipient actually did and whether the person had to repeat, relay or repair anything. If the same failure recurs, inspect the copy in use before adding another instruction.

### Example · check what the draft already decides

> The lobby is welcoming and easy to find. The upstairs room is tucked away. Let’s hold the seed swap in the lobby.

Cover the last sentence. Read only what the recipient sees at the moment of choice. If the answer is already implied by “welcoming” or “tucked away,” replace those judgments with facts they can weigh.

> The lobby is by the entrance and fits eight tables. The upstairs room is one lift ride away and fits sixteen.

If the swap requires sixteen tables, recommend the upstairs room and state the requirement. It’s the only room that fits.

## Implementation & Verification

Check current state and remaining obligations first, reusing valid prior work. Before taking over a workspace that another actor may still write to, obtain concrete evidence that the writer has stopped or been isolated (idle time or branch switches alone are only hints); otherwise work in a clean isolated workspace and plan integration. Read current content before editing shared files so valid concurrent changes survive.

Deliver core commitments before edge polish; if the design breaks down, adjust via [Intake](intake.md) rather than forcing a broken path. Verify proportional to risk:
- **Fail-first bug verification**: reproduce the bug with a failing check or test. Preserve the failing result and commit the test first when the project permits it. Fix the underlying code without weakening or deleting the test.
- Keep durable automated regression checks for real failure modes, and visually inspect key states for UI or document-layout changes.

Preserve raw verification output (exact command or observation, target/version, input conditions, result, and limits). Report failures, skips, unrun checks, and unavailable environments separately and verbatim. Never delete assertions, relax criteria, or rewrite reference docs to force a green check; escalate genuine requirement revisions via [Intake](intake.md).

## Integration & Pre-Merge Review

When receiving completed work, inspect the actual artifacts—check scope, basis, raw evidence, and remaining obligations—resolve partial completions or conflicts, and confirm completion only on the integrated result. Work returned on a superseded basis is not discarded whole: adopt the parts that hold under the current basis and return or drop only what depended on the old one. Leave with the receiving work what was adopted, what was declined, and why. When a write's outcome is ambiguous, inspect existing state first to avoid duplicates or silent overwrites.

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

Before handing over, go through the candidate once as the person meant to feel its effect will meet it: read the passage the reader reads, perform the step the operator performs. Stand where that person stands before they choose or act, and confirm each surviving commitment there. A note that a method was applied is a claim, not this observation, and something removed in an earlier round that has reappeared is a regression unless its reason was dropped openly. A receiver repeats the pass on the integrated result. When the point of use is out of reach, declare the gap and who can make the pass.

An unresolved disagreement travels with the candidate: state both positions, what each would change in use, and your recommendation, and keep building what neither depends on.

Keep candidate notes and artifacts in candidate status until accepted. A candidate or part that was not selected is recorded as not selected, as rejected only when the decision-maker said so, and what it found stays available. Upon acceptance:
- Fold durable behavior, arguments, architecture, and experience commitments into **current truth**;
- Archive the round directory (e.g., `changes/<round>/`) with its rationale and evidence pointers;
- Bind acceptance to a concrete version and execute authorized release or delivery actions, recording integration, deployment/outbound send, recipient confirmation/acceptance, and observed effect separately.

When a correction lands on something already delivered, find the work known to rely on the earlier version: dispatched tasks, copies in use, decisions that cite it. Carry the correction to each through [Intake](intake.md#make-changes-reach-active-work) and check the next real use there; a corrected source is not arrival. A delegated worker lists the affected uses in its return rather than contacting them.

When editing rules, Skills, or configs that steer agent behavior, re-verify actual agent actions and outcomes on real cases proportional to blast radius; when no sample exists, declare the verification gap instead of reciting the new rule.

For a handoff or wait, update the current entry in place. Point to the working version and evidence. Keep only live obligations, reserved choices and the next action or trigger up front. Preserve history separately. Honor read-only assignments by returning the result directly.

## Readout

Once there is real evidence from use, telemetry, an experiment or a meeting, test the outcome against both anchors. If the evidence is pending, identify the test and what would let it run. Continue independent work within the assignment.

1. **Round [Intent](intent-stage.md) / [Spec](spec-stage.md) pivot & stop-loss triggers**: Did this round's vehicle hold up, need local refinement, or get falsified by reality?
2. **Project [Purpose](purpose-stage.md).** Did the outcome advance the enduring aim under the agreed priorities?

For a round, record the applicable decision in the existing work location or archived summary when evidence supports it.

- **Continue.** The approach holds. Update current truth and advance the next gap within the assignment. If the person requested only this step, hand back the result and any live obligation.
- **Re-shell.** The purpose holds but the approach has failed or become too expensive. Stop patching it. When authorized, frame a replacement with [Intent](intent-stage.md) and [Spec](spec-stage.md).
- **Revisit Purpose.** Evidence calls the aim, priorities or protections into question. Check your interpretation first. Revise [Purpose](purpose-stage.md) only with the decision-maker.
- **Close.** The delegated goal is fulfilled with no remaining obligations. Archive the round and stop.
