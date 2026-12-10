# Intent: Frame This Round in Problem Space (Optional by Gap)

Read when starting a round whose problem framing, bet, or boundaries need disambiguation before designing a solution. Per-round `Intent` (e.g., `changes/<round>/intent.md`) aligns with Anthropic's **Problem Space**: it clarifies *what problem this round tackles and what bet it makes*, keeping implementation design and architecture for [Spec](spec-stage.md).

## When to Write, Fold, or Skip

- **Write `changes/<round>/intent.md`**: ambiguous new features, exploratory `Wedge` rounds, messy external inputs, or multi-stakeholder rounds where framing itself is contested.
- **Fold into `Spec` (3–5 line opening block)**: straightforward rounds where the problem, vehicle, and bridge to `PURPOSE.md` are already obvious.
- **Skip entirely**: `Hotfix` changes inside settled `Spec` commitments (edit current truth directly).

## What `intent.md` Captures

1. **This round's problem / gap**: The concrete pain point, failure mode, or opportunity in plain language—grounded in observed facts rather than solution jargon.
2. **Current Bet & bridge to `Purpose`**: What replaceable vehicle or cut this round bets on, and *why* it advances or tests [PURPOSE.md](purpose-stage.md)'s Real Bet under its Conflict Tie-breakers.
3. **Affected users, audience, and systems**: Who experiences the change and which upstream/downstream systems, docs, or stakeholders are touched.
4. **Scope, hard constraints, and exclusions**: Explicit boundaries for this round, non-negotiable constraints, and tempting adjacent items intentionally excluded.
5. **Pivot / stop-loss triggers**: Concrete observable evidence (e.g., failed probe criteria, repeated tie-breaker violations, disproved core assumption) that stops patching this vehicle and sends the work back to `PURPOSE.md` to re-shell or stop.
6. **Open questions**: Unsettled decisions that must be resolved before or during [Spec](spec-stage.md).

## Interview and Convergence

Start from [PURPOSE.md](purpose-stage.md), current truth, and reachable evidence so the user is never asked to repeat checkable facts. Probe along decision dependencies until scope, audience, constraints, and pivot triggers are concrete enough that [Spec](spec-stage.md) can be written without guessing the problem. Correct misunderstandings with the user before moving on.

## Exit Criterion

`Intent` is complete when `changes/<round>/intent.md` states the problem, Current Bet bridged to `PURPOSE.md`, affected audience/systems, scope/exclusions, and pivot/stop-loss triggers, with zero implementation design mixed in and explicit user alignment on contested scope. Hand off to [Spec](spec-stage.md).
