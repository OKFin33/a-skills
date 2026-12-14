# Spec: Disambiguate Behavior and Shared Design

Read once repo [Purpose](purpose-stage.md) is anchored and—when the round needs Problem Space framing—round [Intent](intent-stage.md) is settled. `Spec` (e.g., `changes/<round>/spec.md`) is the single source of truth for this round's shared behavior, design contract, and observable acceptance criteria; downstream plans reference it rather than duplicating it.

For a full round, if a separate `Intent` was skipped because the problem was obvious, open `spec.md` with a **3–5 line Intent block** stating the Current Bet, bridge to `PURPOSE.md`, scope/exclusions, and pivot/stop-loss trigger. If `changes/<round>/intent.md` exists, link to it instead of restating it.

## Thin `Wedge` Mode (High-Uncertainty Probes)

When the round is a small, high-uncertainty experiment meant to test one or two load-bearing hypotheses rather than build a durable product, keep `spec.md` thin—pin only four items:
1. **Minimal falsifiable bet**: what single claim is being tested.
2. **Frozen hard judge**: the pre-committed pass/fail metric or check that prevents self-deception or reward hacking.
3. **Minimal scope**: the smallest implementation boundary that yields a valid signal.
4. **Pivot / stop-loss trigger**: what result triggers re-shelling or stopping.

When authorized to run the probe, execute the `Wedge` directly and run [Readout](delivery-stage.md#readout) on real results; skip `Design`, `Plan`, and whole-review.

## Investigate and Shape the Approach

Start from [PURPOSE.md](purpose-stage.md), round [Intent](intent-stage.md) (if present), current truth, real artifacts (code, interfaces, data, arguments), and prior decisions. Fill only gaps that can change this round's design. Verify volatile external capabilities against primary sources, and separate verified facts, assumptions, and open candidates.

Compare viable paths—including reusing existing capabilities, simplifying flows, or taking a smaller cut. Present concrete trade-offs (experience, cost, data, integration, evolution) with a recommendation for structural choices; make ordinary internal choices yourself.

Treat `Spec` as a replaceable contract: as long as `PURPOSE.md` and active commitments (behavior, compatibility, interfaces, permissions, versions) hold, a path may be rewritten or replaced wholesale. Dropping an active commitment requires decision-maker revision via [Intake](intake.md). When patches and exceptions pile up, rebuild against `PURPOSE.md` rather than layering more special cases.

Validate high-impact, low-confidence premises with a scoped probe first. State observation conditions and limits clearly; keep downstream commitments unready until evidence arrives while independent work proceeds.

## Write the Shared Contract

Organize by real usage scenarios, writing to eliminate ambiguity:
- How users or readers obtain the outcome: key inputs, outputs, states, normal paths, and failure experiences;
- Permissions, data handling, compatibility, policy, and compliance constraints—**explicitly flagging any contradicting policies or unresolved risks** before engineering begins;
- Shared domain models, architectural boundaries, interfaces, argument structure, and ownership;
- Key design choices, rationale, and rejected alternatives likely to resurface;
- Observable acceptance criteria proving each important requirement is met, required environment, and remaining evidence gaps;
- Pinned upstream references, dependencies, and unlock conditions.

Explain *how* critical capabilities produce their result rather than writing untestable wishes ("automatically generate valuable output"). Pin exact schemas, algorithms, or call order whenever they affect protected outcomes; leave ordinary functions, classes, paragraphs, and internal folders to implementation.

Reuse the project's existing design location and choose sections by problem rather than forcing boilerplate user stories.

## Exit Criterion & Next Step

Before leaving `Spec`, verify four checks:
1. Two reasonable implementers reading `spec.md` literally will produce compatible behavior and structure.
2. Every core scenario and critical failure boundary has an observable acceptance criterion.
3. No implementation action is masquerading as a user outcome, and no critical unknown is written as a settled promise.
4. Every significant choice traces to `PURPOSE.md`, round `Intent`, or a real constraint (cut anything that cannot).

Route by actual gap:
- Interaction, visual hierarchy, or operator effort must be seen or tried to choose -> [Design](design-stage.md);
- Multiple deliverables, real blocking dependencies, or cross-item integration needed -> [Plan](plan-stage.md);
- Single clear executable slice needing no extra coordination -> implement directly under [Delivery & Readout](delivery-stage.md).

When execution uncovers drift: internal implementation choices stay in the working plan; shared behavior, design, or acceptance returns to `Spec`; changed round problem framing, current bet, or scope returns to round [Intent](intent-stage.md) (or `Spec`'s opening Intent block); shaken purpose or tripped pivot triggers escalate to [Purpose](purpose-stage.md). Route all changes through [Intake](intake.md) rather than quietly approving product changes inside a `Plan`.
