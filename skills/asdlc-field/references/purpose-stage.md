# Purpose: Anchor Why This Line of Work Exists

Read when starting a new line of work, when core premises shake, or when `Intake` / `Readout` signals vehicle drift. Maintain **one** slowest-changing `PURPOSE.md` (e.g., at the repository root) for the entire line of work; routine rounds inherit it rather than creating a second purpose document.

## Operational Anchor, Not a Slogan or KPI

`PURPOSE.md` is **not** a vision slogan, marketing mission statement, or KPI target. It is an operational decision anchor used to **judge direction, catch proxy drift, break ties when valid goals collide, and decide when to scrap a failing vehicle**.

Keep round-specific deliverables, current product shape, feature lists, and stage scope out of `PURPOSE.md`—those belong in per-round [Intent](intent-stage.md) and [Spec](spec-stage.md). Embedding a temporary vehicle inside `PURPOSE.md` causes downstream stages to faithfully defend a shell that has already drifted off course.

- For straightforward work (e.g., adding search to a bookmark tool), `PURPOSE.md` can be 4–6 crisp lines.
- For exploratory, experimental, or re-shellable work (e.g., testing whether tacit craft can become executable assets via a 14-day probe), keep a hard wall between `PURPOSE.md` and the current vehicle.

## Four Required Operational Clauses

Every `PURPOSE.md` must specify all four clauses explicitly:

1. **Real Bet (vehicle-agnostic outcome)**: State the concrete capability, knowledge, or real-world shift that exists if this line succeeds—defined by the gap closed or hypothesis validated, never circularly by the product form ("build an X tool").
2. **Re-shelling Test**: Ask: *if we scrapped today's entire vehicle tomorrow and achieved the Real Bet through a completely different form, would that still count as success?* Anything that fails this test is a replaceable vehicle belonging in [Intent](intent-stage.md) or [Spec](spec-stage.md); only what survives re-shelling belongs here.
3. **Conflict Tie-breakers**: State the explicit priority order when two reasonable goals collide (e.g., `falsify core hypothesis fast > engineering polish`, `ship verifiable real outcomes > generalize framework`). Without tie-breakers, a purpose cannot stop drift.
4. **Hard Red Lines & Protections**: Non-negotiable boundaries—privacy, compliance, quality floors, protected existing commitments, and authorization limits.

## Formation and Calibration

Ground `PURPOSE.md` in the user's real situation: who is stuck where, how they cope today, and what real shift matters. Investigate existing artifacts, prior decisions, and domain precedents yourself; grill the user along decision dependencies only for trade-offs unique to them, presenting concrete consequences and a recommendation.

Mark unresolved tensions or open hypotheses honestly rather than fabricating certainty. If the repository is public or sanitized, keep private personal motives in external context and write public-safe project purpose plus hard cadence, cost, or resource constraints into `PURPOSE.md`.

For an existing project, extract checkable facts from current artifacts and history rather than staging a synthetic "round one"; list gaps or contradictions as open items. "Slowest-changing" describes expected stability, not an edit lock—the agent maintains wording confirmed by the user.

## Exit Criterion & Revision

`Purpose` is complete when all four clauses (Real Bet, Re-shelling Test, Conflict Tie-breakers, Hard Red Lines) are written in `PURPOSE.md` and key directional trade-offs have explicit user decisions.
- If delegated only to explore, deliver `PURPOSE.md`, key tensions, and viable next options—then stop.
- Otherwise proceed to [Intent](intent-stage.md) (for ambiguous or exploratory rounds) or directly to [Spec](spec-stage.md) (when the round's intent is already obvious).

When new evidence or [Readout](delivery-stage.md#readout) shows `PURPOSE.md` itself is outdated, revise it in place upon user decision with an explicit supersession note, then run [Intake](intake.md) to assess impact on current truth and active work.
