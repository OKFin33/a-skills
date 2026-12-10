# Plan: Bounded Coordination into Executable Work

Read when a valid [Spec](spec-stage.md) lacks an executable breakdown or when a set of work items fails to connect. `Plan` is a single bounded coordination pass: once work agreements are executable, proceed directly to delivery rather than re-planning on every new session or finished task.

## Define the Whole Deliverable First

Recover scope from active [Spec](spec-stage.md), any [Design](design-stage.md), current artifacts, and the delegation endpoint. Define one inspectable end-to-end result and demo first: how the user can verify core commitments in minutes, and who owns wiring it together. Technical or research work can demonstrate observable impact on real scenarios or key arguments without requiring a UI.

Slice into independently deliverable or judgeable increments, each including the glue required to make its outcome real. Research, design, or migration can stand as its own item when its question, artifact, and consumer are explicit. Keep one item if one is enough—internal build steps stay inside an item rather than becoming separate tasks. Size by outcome, real dependency, and handoff cost rather than context-window size or fixed role counts.

## Dependencies, Concurrency, and Integration

Mark a predecessor as blocking only when its output is genuinely missing, naming where it lives and what observation unlocks downstream work; "looks nice in sequence" is not a dependency. When an investigation can reshape downstream work, deliver the investigation first and leave downstream items as candidates. For wide changes, choose phased compatible migration or centralized integration based on real consumers rather than inventing permanent compatibility layers just to slice smaller.

Name who receives each increment, who owns cross-item integration, and who owns whole-round coverage; an existing work item can carry integration without creating a separate "integration task". Point shared semantics and interfaces to the single authoritative `Spec`. Partition ownership, ordering, or isolation for shared writes based on real resources—separate branches or worktrees do not automatically isolate databases, test fixtures, configs, or credentials.

Choose delegation and parallelism by payoff, existing authorization, and available capabilities; a dependency graph is not permission to dispatch. Every delegation specifies recipient, scope, inputs, edit boundaries, output location, return channel, and integration owner. Without automated callbacks, schedule concrete checkpoints; a final answer left inside a child session is not integrated until retrieved.

## Work Agreement Rule: `pin / point / delegate`

- **`pin`**: Lock down everything an implementer cannot know or safely decide—required outcome, user-specific context, settled boundaries, permissions, required proof, claim limits, and stop/resume conditions. Keep any detail affecting data, permissions, compatibility, or cross-item integration.
- **`point`**: Link to retrievable `Spec` revisions, current truth, artifacts, checks, and predecessors with their role. Use locators for checkable facts rather than copying stale snapshots.
- **`delegate`**: Leave internal *how* (ordinary functions, coding order, internal helpers) to the implementer while keeping repo conventions intact.

**Litmus test**: *If this detail is omitted, could two reasonable implementers produce different protected outcomes?* If yes, `pin` the meaning or `point` to the authoritative spec; if no, `delegate` it. Write each agreement so a zero-context implementer knows what to deliver, what to read, where to edit, what unblocks it, how to prove it, when to stop, and whom to hand back to—without forcing a rigid field form.

## Acceptance Cadence & Exit Criterion

Select incremental acceptance or staged integration within existing authorization. Staged integration names the stage scope, what the integrator may accept and where, authorization boundaries, and the final deliverable; the authorized integrator merges internal increments while the user reviews the integrated candidate and genuine open decisions. Stage authority never expands automatically to the default branch, release, or next stage. Specific acceptance checks live in [Delivery & Readout](delivery-stage.md).

**Exit criterion**: Every round requirement is covered with no extra scope or mergeable fragments; dependencies can advance; shared contracts point to one `Spec`; integration and demo have named owners; and every ready item passes `pin / point / delegate`. Keep coverage in the existing scope entry or `Spec` delivery section referencing each plan—no separate planning database. When user review is backlogged, prioritize integrating into a judgeable candidate and throttle new parallel batches. Leave items missing irreplaceable inputs as unready with their unlock path while ready items proceed. When delegated only to plan, hand back here; route mid-flight changes through [Intake](intake.md).
