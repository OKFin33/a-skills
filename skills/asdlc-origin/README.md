# A-SDLC Origin 0.1.0 (Frozen Playbook Edition)

Source playbook: [Anthropic · The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) (Louis Claxton, 2026-08-21).

This skill is a **pure-software, faithful executable adaptation** of Anthropic's *The AI-native SDLC playbook*. It distills the article's 6-stage artifact loop (`Plan -> Design -> Build -> Test -> Deploy -> Maintain`) and all 8 standard templates into a compact package that any Markdown-capable coding agent can run directly.

## Edition Routing: `asdlc-origin` vs. `asdlc`

> **Install only one edition per agent.** Loading both into the same skills directory causes trigger overlap on software delivery tasks.

- **Choose `asdlc-origin` (this package, frozen baseline `v0.1.0`)** when you want Anthropic's original pure-software 6-stage playbook verbatim, want the lightest possible entry point, or want a frozen reference to compare against the evolved edition. This package stays **frozen** unless Anthropic materially revises the source article.
- **Choose `asdlc` (field-tested living edition, `v0.9.0`)** when you need the full `Purpose -> [Intent] -> Spec -> [Design] -> [Plan] -> Delivery & Readout` ladder to prevent multi-round vehicle drift, want lightweight Hotfix and Wedge paths alongside full rounds, or apply the same versioned workflow to research, papers, client engagements, and mixed-stakeholder meetings (`Reality Impact`).

## Getting Started

Point your agent at [SKILL.md](SKILL.md) and state which stage you are entering. Examples:

> Use `asdlc-origin` Stage 1 (Plan) to interview me on this feature and produce a committable `intent.md` before any code is written.

> An approved `intent.md` is in the repo. Run `asdlc-origin` Stage 2 (Design) against the codebase and our policy skills to produce `spec.md`, flagging all risks and policy conflicts.

> Run `asdlc-origin` Stages 3 & 4 (Build + Test): analyze read-only and commit `plan.md` for my approval first; for bug fixes, commit a failing reproduction test before touching production code, and paste verbatim verification output.

> Use `asdlc-origin` Stage 5 (Deploy) to draft `REVIEW.md` (Bugs / Security / Compliance passes with a nit cap) and a production release-approval Hook template for this repo.

## Package Layout

- **[SKILL.md](SKILL.md)**: core entry—6-stage artifact loop table, on-demand routing, and the five original principles.
- **[references/stages.md](references/stages.md)**: step-by-step execution guide, governance controls, and leading/lagging metrics for all six stages (`Plan`, `Design`, `Build`, `Test`, `Deploy`, `Maintain`).
- **[references/artifacts.md](references/artifacts.md)**: all 8 faithful artifact templates (`intent.md`, `spec.md` prompt, `plan.md`, `CLAUDE.md`, `REVIEW.md`, `verifier` subagent, release-approval Hook, `bands.yaml`).
- **[PROVENANCE.md](PROVENANCE.md)**, **[SOURCES.md](SOURCES.md)**, **[third-party/anthropic-sdlc.md](third-party/anthropic-sdlc.md)**, **[LICENSE](LICENSE)**: provenance, frozen-baseline boundary, third-party attribution, and MIT license.

## Scope & Licensing

This package is an unofficial, independent executable adaptation and is not published or endorsed by Anthropic. Cloud-managed capabilities referenced in the playbook (such as Claude Enterprise, Claude Security, or Claude Tag) map to equivalent local or self-hosted CI responsibilities (scheduled scans, PR review pipelines, read-only diagnosis jobs).

This package's own content is licensed under the [MIT License](LICENSE). Anthropic's upstream article remains the property of Anthropic and its author; see [SOURCES.md](SOURCES.md) for details.
