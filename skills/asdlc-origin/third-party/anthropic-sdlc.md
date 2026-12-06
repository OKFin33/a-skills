# Source Notes: The AI-native SDLC playbook

Source: Anthropic, Louis Claxton, [*The AI-native SDLC playbook*](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) (2026-08-21). Summary verified directly against the published web article on 2026-12-05.

## Upstream Core Structure

- **Core thesis**: Coding is no longer the bottleneck in the software development lifecycle; the human-speed stages flanking coding—planning, design, review, testing, deployment, and operations—are. Linear handoffs are restructured into a **6-stage, versioned-artifact loop** (`Plan -> Design -> Build -> Test -> Deploy -> Maintain`) with humans positioned at explicit decision gates.
- **Core artifacts and controls**: `intent.md` (Plan) -> `spec.md` (Design) -> `plan.md` / `CLAUDE.md` / Skills / build-time Hooks / parallel worktrees and `verifier` subagent (Build) -> self-verification feedback loop and continuous CI Evals (Test) -> `REVIEW.md` bidirectional PR review, release-approval Hook, and tiered sandboxed CI/CD (Deploy) -> deterministic `bands.yaml` control-band monitoring, periodic repository scans, and channel triage feeding back into `intent.md` (Maintain).

## Faithful Adaptation Boundary (`asdlc-origin` v0.1.0)

- **Strictly faithful scope**: Covers only the 6-stage pure-software loop plus the artifact templates, governance controls, and leading/lagging metrics explicitly described in the article, without layering third-party methods or non-software generalizations.
- **Minimal host generalization**: Retains the article's standard filenames and examples for direct traceability; where the article references managed cloud products (Claude Enterprise Managed Settings, Claude Security, Claude Tag), describes equivalent local or self-hosted CI implementations so any coding agent can execute the workflow.

Consult the original article for enterprise security governance details, full managed-settings keys, and diagrams. See [SKILL.md](../SKILL.md) for the active execution entry.
