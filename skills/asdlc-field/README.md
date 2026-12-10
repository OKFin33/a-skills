# A-SDLC Field 0.9.0

Upstream inspiration: [Anthropic · The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook).

When you hand a medium- or long-term formal work (software by default; also research, papers, client delivery, or open-source projects) to an agent, A-SDLC Field lets the agent run it through **versioned software iteration**: a slow-changing `Purpose`, optional per-round `Intent`, disambiguated `Spec`, independent review, verifiable delivery, and symmetric interfaces to both the human world (`Reality Impact`) and code platforms (`GitHub`).

You own `Purpose`, key trade-offs, experience judgment, and takeover at any time; the agent owns investigation, drafting, verification, continuity, and external interface packs. **Read only the reference matching the current gap.**

## Edition Routing: `asdlc-field` vs. `asdlc`

> **Install only one edition per agent.** Loading both into the same skills directory causes trigger overlap on software delivery tasks.

- **Choose `asdlc-field` (this package, living edition `v0.9.0`)** when you want the full `Purpose -> [Intent] -> Spec -> [Design] -> [Plan] -> Delivery & Readout` ladder to prevent multi-round vehicle drift, need lightweight `Hotfix` and `Wedge` paths alongside full rounds, or apply versioned engineering discipline to research, papers, client engagements, and mixed-stakeholder meetings (`Reality Impact`).
- **Choose `asdlc` (frozen baseline `v0.1.0`)** when you want Anthropic's original pure-software 6-stage playbook (`Plan -> Design -> Build -> Test -> Deploy -> Maintain`) with its 8 verbatim templates and zero extra extensions, or want a frozen reference to compare against `asdlc-field`.

## Faithful Core vs. Field-Tested Evolution

`asdlc-field` keeps Anthropic's core discipline intact while evolving four layers from real multi-round use:

| Dimension | Faithful Core (from Anthropic's Playbook) | Field-Tested Evolution (in `asdlc-field` 0.9.0) |
|---|---|---|
| **Intent & Strategy** | Per-change `intent.md` in Problem Space before `spec.md` | Splits repo-unique `PURPOSE.md` (slowest-changing anchor + Re-shelling Test + Conflict Tie-breakers) from optional per-round `changes/<round>/intent.md` |
| **Weight & Exploration** | Single 6-stage loop for software features | Explicit 3-tier sizing by gap: in-place `Hotfix`, thin falsifiable `Wedge`, and full `changes/<round>/` round |
| **Review & Planning** | Multi-pass PR review, independent `verifier`, plan-before-code | Adds `pin / point / delegate` planning, Ponytail-inspired complexity pruning, Matt Pocock dependency-ordered grilling, and independent whole-review |
| **External World & Scope** | Pure software delivery + GitHub/CI + control-band ops | Generalizes to research, papers, and client work; pairs [GitHub](references/github.md) with [Reality Impact](references/reality-impact.md) (4-way meeting triage, `Noticing pass`, `Outbound Pack`, 4-state delivery) and closes every round with 4-way `Readout` |

## Getting Started

Point your agent at [SKILL.md](SKILL.md) with your current material and endpoint. Examples:

> Use A-SDLC Field to establish this project's `PURPOSE.md` and a thin `Wedge` spec for our first falsifiable bet—do not start implementation yet.

> `PURPOSE.md` and `changes/search/spec.md` are ready. Run A-SDLC Field to deliver a locally testable candidate and prepare a pre-merge review; I will decide on merge and release.

> Process today's mixed meeting transcript with A-SDLC Field `Reality Impact` and `Intake`: run 4-way triage and a `Noticing pass`, route items to the right layer, and prepare an `Outbound Pack` for the partner team.

## Package Layout

- **[SKILL.md](SKILL.md)**: core entry—gap routing table, sizing rules (`Hotfix` / `Wedge` / full round), authority & `fail-closed` contract, and the three artifact roles.
- **Cross-cutting**: [Intake](references/intake.md) (source, authority, layer routing, vehicle-drift warning).
- **Vertical ladder**: [Purpose](references/purpose-stage.md) -> [Intent](references/intent-stage.md) (optional by gap) -> [Spec](references/spec-stage.md) -> [Design](references/design-stage.md) (optional) -> [Plan](references/plan-stage.md) (optional) -> [Delivery & Readout](references/delivery-stage.md).
- **Symmetric external interfaces**: [Reality Impact](references/reality-impact.md) (meetings, clients, third-party handoffs) and [GitHub](references/github.md) (Issues / PRs / Milestones).
- **[PROVENANCE.md](PROVENANCE.md)**, **[SOURCES.md](SOURCES.md)**, **[third-party/anthropic-sdlc.md](third-party/anthropic-sdlc.md)**, **[LICENSE](LICENSE)**: version history, third-party attributions, and licensing.

## Adoption & Licensing

Plain project files and task-appropriate agent capabilities are enough to start; GitHub and external orchestrators are optional. This method defines advisory agent behavior; hard enforcement relies on your repository's permissions, Hooks, and CI checks.

When adopting, pick one version and source, check local project rules and in-flight work references, and trial on a bounded scope. This package's own content is licensed under the [MIT License](LICENSE). Third-party attributions and licenses are documented in [SOURCES.md](SOURCES.md).
