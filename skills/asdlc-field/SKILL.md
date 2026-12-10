---
name: asdlc-field
description: Drive a round of long-running formal work (software engineering by default; also research, papers, client delivery, and open-source projects) using versioned artifacts. Trigger when anchoring repo Purpose, framing round Intent or Spec (including thin Wedge probes), running Design or Plan, delivering and reviewing changes with Readout, routing bounded Hotfixes or new inputs via Intake, or processing meetings, client reviews, Outbound Packs, and meeting prep via Reality Impact. Skip for one-off Q&A, fact lookups, standalone edits outside an ongoing work, single articles/messages, or raw transcription.
license: MIT
metadata:
  version: "0.9.0"
---

# A-SDLC Field

When handing a medium- or long-term formal work (software by default; also research, papers, client delivery, or open-source projects) to an agent, run it through the workflow agents handle most reliably: **versioned software iteration**—one slow-changing `Purpose`, one current truth, bounded changes, disambiguated specs, independent review, verifiable delivery, and symmetric interfaces to both the human world (`Reality Impact`) and code platforms (`GitHub`). Here, "the user" is the current decision-maker; actual end-users or readers are named by context.

Existing project locations and valid conventions take precedence; adopting this method leaves them intact. **Read only the reference matching the current gap.**

## Start From the Current Gap

First recover the delegation endpoint, repo `Purpose`, current truth, active change, and open questions. In a follow-up session, reuse existing records and fill only genuine source gaps. Preserve pinned versions for depended-on requirements, and keep prior evidence separate from new inputs.

Load only the reference needed right now:

| Current Gap | Reference | Hands Off |
|---|---|---|
| New idea, feedback, research, or finding enters; determine which layer it hits | [Intake](references/intake.md) | Source, authority, impact layer, routing, and confirmed delivery |
| Group meeting, client sync, or external review; third-party handoff or meeting prep | [Reality Impact](references/reality-impact.md) | 4-way triage, `Noticing pass`, `Outbound Pack`, 4-state delivery, and prep pack |
| Establish or re-examine why this line of work exists | [Purpose](references/purpose-stage.md) | Repo-unique `PURPOSE.md`: Real Bet, Re-shelling Test, Conflict Tie-breakers, Hard Red Lines |
| Frame this round's problem, current bet, scope, and pivot triggers (optional by gap) | [Intent](references/intent-stage.md) | Per-round `intent.md` in Problem Space bridged to `Purpose` |
| Define disambiguated behavior, shared design contract, and acceptance (or thin `Wedge`) | [Spec](references/spec-stage.md) | Behavioral/structural contract, conflict flags, and observable acceptance criteria |
| Text `Spec` cannot settle interaction, visual hierarchy, or operator effort | [Optional Design](references/design-stage.md) | Selected experience, key states, and `Spec` updates |
| Need executable task split, real dependencies, or cross-item integration | [Optional Plan](references/plan-stage.md) | End-to-end demo, deliverable increments, integration ownership, `pin / point / delegate` |
| Implement, review, ship, update current truth, and test outcomes against `Intent` & `Purpose` | [Delivery & Readout](references/delivery-stage.md) | Verifiable candidate, raw evidence, landed truth, and 4-way `Readout` exit |
| Organize iteration and integration directly on GitHub (Issues / PRs / Milestones) | [Optional GitHub](references/github.md) | Platform mapping and incremental vs. staged integration cadence |

`Intake` runs across every stage, routing each change to the layer it actually hits. Stages separate responsibilities and interpretation boundaries rather than enforcing a fixed sequence or mandatory approvals.

## Sizing by Gap

Choose the lightest path that matches the real gap:

- **`Hotfix` (routine fixes and bounded feedback)**: Clear fixes, copy edits, or routine maintenance inside settled `Spec` commitments. Check current truth -> edit in place -> verify against real behavior. Skip `changes/`, `Intent`, `Spec`, and `Plan`.
- **`Wedge` (high-uncertainty exploratory probe)**: Anchor repo [Purpose](references/purpose-stage.md), then write a thin [Spec](references/spec-stage.md) (or short [Intent](references/intent-stage.md) + thin `Spec`) pinning only the minimal falsifiable bet, a frozen hard judge, minimal scope, and a pivot/stop-loss trigger. Execute and go straight to [Readout](references/delivery-stage.md#readout) without `Design`, `Plan`, or whole-review. When delegated only to explore, deliver findings and stop.
- **Full round**: Substantive new capability, structural rewrite, major chapter refactor, or client milestone. Gather the round's optional `intent.md`, `spec.md`, optional `design`/`plan`, raw evidence, and `Readout` under `changes/<round>/` (or the project's existing change location); fold durable commitments into current truth and archive the round once accepted.

## Authority and Human-Agent Division

The user may discuss, try candidates, take over, or redirect at any point. The agent actively investigates checkable facts, builds comparable candidates with recommendations and concrete trade-offs, and handles ordinary implementation, verification, integration, and continuity. Escalate to the user only for:
- context unique to the user;
- trade-offs that materially alter `Purpose`, user-facing vehicle/experience, key architecture, or significant investment;
- ungranted permissions or agreed acceptance gates.

**Authorization rules (`fail-closed`)**:
- Execute accepted decisions and in-scope authorized actions directly.
- Keep recommendations, meeting opinions, agent consensus, and user silence strictly separate from actual user acceptance. Pause only work that depends on a pending user decision; continue independent work.
- Scope, external writes, publishing, spend, and merge/acceptance stay strictly within existing authorization—tool capability and this skill never grant new permissions. Respect explicit project and host boundaries.
- When scope or goals shift, record the relationship between old and new requirements while still judging prior commitments against what was originally promised.
- After receiving results, answers, or corrections, continue the next executable step toward the delegation endpoint; a real blocker pauses only dependent work.
- When required access or authority is missing, fail closed: report the gap, impact, and recovery path, and never claim unshared local work as delivered.

## Three Artifact Roles

1. **Repo-unique `Purpose` (e.g., root `PURPOSE.md`)**: Slowest-changing anchor for why this line of work exists—Real Bet, Re-shelling Test, Conflict Tie-breakers, Hard Red Lines. Keeps round-specific scope out; substantive edits require user decision.
2. **Current truth**: What the product, system, or document is today—active behavior, arguments, and key structure. Rewritten or replaced across rounds while honoring active commitments unless revised by the decision-maker.
3. **Round workspace (e.g., `changes/<round>/` or existing ticket)**: Holds this round's optional `intent.md`, `spec.md`, optional `design`/`plan`, progress, raw evidence, and `Readout` verdict. Archived once durable outcomes merge into current truth.

These are three roles, not mandatory directories. Reuse existing locations; maintain each fact in one authoritative place and reference it elsewhere. Keep provenance, dates, and conditions on sources and evidence; keep private transcripts out of public workspaces. Distinguish facts, assumptions, candidates, and active decisions. Every key decision needed for handoff must live in a retrievable artifact rather than chat memory alone.

[Sources and License](SOURCES.md)
