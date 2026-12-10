# Source Notes: The AI-native SDLC playbook

Source: Anthropic, Louis Claxton, [*The AI-native SDLC playbook*](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) (2026-08-21). Summary verified directly against the published web article on 2026-12-05.

## Upstream Core Structure

- **Core thesis**: Coding is no longer the bottleneck in the software development lifecycle; the human-speed stages flanking coding—planning, design, review, testing, deployment, and operations—are. Linear handoffs are restructured into a **6-stage, versioned-artifact loop** (`Plan -> Design -> Build -> Test -> Deploy -> Maintain`) with humans positioned at explicit decision gates.
- **Core artifacts and controls**: `intent.md` (Plan) -> `spec.md` (Design) -> `plan.md` / `CLAUDE.md` / Skills / build-time Hooks / parallel worktrees and `verifier` subagent (Build) -> self-verification feedback loop and continuous CI Evals (Test) -> `REVIEW.md` bidirectional PR review, release-approval Hook, and tiered sandboxed CI/CD (Deploy) -> deterministic `bands.yaml` control-band monitoring, periodic repository scans, and channel triage feeding back into `intent.md` (Maintain).

## Independent Adaptation in `asdlc-field`

`asdlc-field` retains the artifact-driven, human-gated core while adapting it for broader, multi-round human-agent collaboration:

- **`Purpose` vs. per-round `Intent`**: Adds a repo-unique, slowest-changing `PURPOSE.md` above per-round `intent.md` so multi-round work can distinguish enduring purpose from replaceable vehicles.
- **Cross-cutting `Intake` and gap-based sizing**: Supports in-place `Hotfix`, thin falsifiable `Wedge`, and full `changes/<round>/` rounds rather than forcing every input through all six stages.
- **Symmetric external interfaces**: Pairs optional [GitHub](../references/github.md) workflows with [Reality Impact](../references/reality-impact.md) for meetings, client reviews, and third-party handoffs, and generalizes beyond pure software to research, papers, and client delivery.
- **Host-agnostic boundary**: Treats this skill as advisory method guidance; deterministic governance, Hooks, and standing automation live in the host and repository.

Consult the original article for enterprise security governance details, full managed-settings keys, and diagrams. See [SKILL.md](../SKILL.md) for the active execution entry and [SOURCES.md](../SOURCES.md) for all attributions and licenses.
