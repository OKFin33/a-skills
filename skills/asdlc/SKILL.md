---
name: asdlc
description: Run Anthropic's faithful 6-stage AI-native software SDLC loop (Plan, Design, Build, Test, Deploy, Maintain), committing versioned artifacts (intent.md, spec.md, plan.md, CLAUDE.md, REVIEW.md, bands.yaml) to trigger each next stage with humans at high-risk gates. Use for pure-software delivery following the original playbook verbatim or benchmarking against evolved asdlc-field; skip for one-off Q&A or non-software work.
license: MIT
metadata:
  version: "0.1.0"
  edition: "playbook-frozen"
---

# A-SDLC (v0.1.0 · Frozen Playbook Edition)

Faithful executable adaptation of Anthropic's [*The AI-native SDLC playbook*](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) (Louis Claxton, 2026-08-21).

Core premise: code generation is no longer the bottleneck; the human-speed stages flanking coding (planning, design, review/testing, deployment, and operations feedback) are. Replace linear, handoff-heavy workflows with a 6-stage, artifact-driven loop: each stage ends by committing a readable, auditable artifact (Markdown, code, or check output) that triggers the next stage. Agents handle drafting, implementation, self-verification, and first-pass review; humans hold the high-risk decision gates (*The loop keeps running. Human judgement stays above it.*).

> **Frozen baseline**: strictly faithful to Anthropic's original playbook and scoped to pure software engineering. Revised only when the upstream article materially changes. Install either `asdlc` or `asdlc-field` in a given agent—keep only one active.

## 6-Stage Artifact Loop (Enter by Current Artifact)

Resume from whichever upstream artifact already exists. Align the artifact before editing code, and keep every human gate intact:

| Stage | Core Action | Committed Artifact | Human Gate / Exit Criterion |
|---|---|---|---|
| **1. Plan** | Capture idea, ticket, or alert with the agent in the shared `intent/` home to pin down problem, scope, and constraints | `intent.md` | Product Owner reviews, corrects, and approves `intent.md` into Design |
| **2. Design** | Single session reads `intent.md` + org policy Skills; produces unified requirements & design with flagged risks/conflicts | `spec.md` | Product Owner resolves flagged concerns with policy owners and approves entry to Build (consulting a tech lead for higher risk) |
| **3. Build** | Read-only Plan Mode drafts and stress-tests `plan.md`; maintain `<1`-page `CLAUDE.md`, advisory Skills, build-time Hooks, parallel worktrees, and isolated `verifier` subagents | `plan.md`, code & tests (the diff) | Engineer approves `plan.md` before code edits; any plan deviation updates `plan.md` in the same commit |
| **4. Test** | Single-command self-verification loop (for bug fixes, commit a failing repro test first, then fix code while a test-edit Hook blocks weakening tests, and attach literal check output); run continuous CI Evals on config changes | Repro test, verified diff & CI Evals (`.github/workflows/agent-evals.yml`) | Code Owner reviews PR (focusing on intent & risk with mechanical evidence attached); CI Eval pass-rate threshold gates merge |
| **5. Deploy** | Multi-pass `REVIEW.md` automated review (Bugs / Security / Compliance) + release-approval Hook + sandboxed tiered CI/CD with rehearsed rollback | PR with review findings | **Separation of duties**: the writing agent cannot approve its own PR; Code Owner approves merge and a named release manager authorizes the production gate |
| **6. Maintain** | Deterministic `bands.yaml` control bands (`1σ` log / `2σ` read-only diagnosis / `3σ` open PR or trigger pre-approved rollback) + recurring scans + channel triage | Incident record / lessons, bounded PR, or new `intent.md` | Service owner / on-call triages queue (fix now, schedule, or dismiss); systemic issues enter Stage 1 as `intent.md`, and shipped fixes add a regression Eval |

Read only the reference you need:
- **[6-Stage Playbook & Metrics](references/stages.md)**: traditional vs. AI-native shifts, step-by-step procedures, governance controls, and leading/lagging metrics for every stage.
- **[Standard Artifact Templates](references/artifacts.md)**: faithful templates for `intent.md`, the `spec.md` prompt, `plan.md`, `CLAUDE.md` (with `Verifying your work`), `REVIEW.md`, the `verifier` subagent, the release-approval Hook, and `bands.yaml`.

## Five Principles from the Playbook

1. **Artifacts replace chat memory**: commit intent, specs, plans, diffs, and review findings to version control so Git history is the complete audit trail. Where legacy tools (Jira, Figma, change boards) exist, declare one explicit source-of-truth mode: repo-primary, legacy-primary, or bidirectional ID↔SHA links.
2. **Align the plan before touching code**: produce `plan.md` in read-only Plan Mode and interrogate it ("what could break, what is the riskiest step, what alternatives were rejected"). Implement only after approval, and update `plan.md` in the same commit whenever execution diverges.
3. **Pair advisory guidance with deterministic guardrails; apply the two-strikes rule**:
   - Keep `CLAUDE.md` (or the host's equivalent repo entry) under one page. When an agent makes the same mistake twice, codify the correction in the repo entry and commit it via PR (same when PR review flags the same error twice).
   - Skills carry advisory organizational knowledge; non-negotiable rules (protected paths, immutable tests, secret blocking, production approval) are enforced by deterministic Hooks and CI gates, because prose alone does not stop an agent.
4. **Honest self-verification with separated verification**: run the single-command build/test/lint suite before reporting done and paste the literal output. For bug fixes, write and commit the failing reproduction test first, then fix the code while leaving the test untouched. Use a fresh-context, read-only `verifier` subagent to cross-check before handoff.
5. **Agents stop at the production gate**: the author cannot self-approve merges (enforced by branch protection and human Code Owners). Tier CI/CD authority across dev / staging / prod, gate production deploys behind an explicit approval Hook, and rehearse rollback regularly in staging.

[Sources and License](SOURCES.md)
