# A-SDLC Field Provenance

Origin: own

A-SDLC Field is an independently authored and maintained method package. Upstream inspirations inform the lifecycle structure without altering authorship of the written method.

- Inspired by: Anthropic / Louis Claxton, [*The AI-native SDLC playbook*](https://claude.com/resources/articles/the-ai-native-sdlc-playbook); see [source notes](third-party/anthropic-sdlc.md).
- Inspired by: Matt Pocock's `grilling`, `to-spec`, and `to-tickets` (dependency-ordered questioning, scenario-driven specs, deliverable increment slicing).
- Inspired by: DietrichGebert's `Ponytail review` (behavior- and consumer-grounded complexity pruning).

Full attribution, pinned upstream commits, and licenses live in [SOURCES.md](SOURCES.md) and [LICENSE](LICENSE).

## Release History

- **0.10.1 (2026-12-14)**. Field distinguishes ongoing responsibility for one part of a project from responsibility for the wider outcome. When the endpoint is open, the agent chooses the next verifiable result within scope. If two interpretations lead to different actions, it first does useful work authorized under both. The examples show how to hand over a guide or an entire trial.

- **0.10.0 (2026-12-14)**. [Purpose](README.md#purpose) gives people control over their participation while the agent owns progress within the assignment. The entry now chooses rounds from the gap between purpose and available evidence. It distinguishes decisions from reports, limits investigation to consequential uncertainty, and keeps a short current handoff. The nine phase and integration guides remain available on demand.

- **0.7.0 (2026-11-17)**: Generalized triggers and artifact terminology from pure software to long-running formal work (keeping software as the default), introduced gap-based sizing, and refined the skill description for clean cold-read triggering without private cross-skill coupling.
- **0.8.0 (2026-12-02)**: Separated slow-changing project intent from per-round bets and stop-loss triggers, introduced thin `Wedge` exploration alongside in-place `Hotfix` and `changes/<round>/` rounds, closed the loop with `Readout` and vehicle-drift warnings, and folded `Reality Impact` into `references/reality-impact.md` as a symmetric counterpart to `references/github.md`.
- **0.9.0 (2026-12-06)**: Rewrote as a native English single-source skill under `writing-for-agents` principles and MIT licensing; split the strategy layer cleanly into repo-unique `Purpose` (`PURPOSE.md`) and optional per-round `Intent` (`changes/<round>/intent.md`) before `Spec` (`Purpose -> [Intent] -> Spec -> [Design] -> [Plan] -> Delivery & Readout`); deduplicated sizing and authority rules into `SKILL.md` as a single source of truth; synced upstream Anthropic playbook notes to the 2026-12-05 verification and added symmetric edition routing with `asdlc`.
