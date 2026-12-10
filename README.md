# A-Skills

Executable Agent Skills distilled from high-signal AI engineering essays — each shipped as a frozen **playbook edition** that follows the essay, and a **field edition** changed by real use.

> **Unofficial · Not affiliated with or endorsed by Anthropic · MIT License**
>
> Works with Claude Code, Codex, Cursor, and any host supporting the [Agent Skills](https://agentskills.io) format. *"A-" stands for Agent.*

## Install (`v0.1.0` — A-SDLC)

```bash
npx skills add OKFin33/a-skills --skill asdlc
```

<details>
<summary>Other installation options (Claude Code plugin / manual copy)</summary>

**Claude Code Marketplace**
```text
/plugin marketplace add OKFin33/a-skills
/plugin install asdlc@a-skills
```

**Manual** — copy `skills/asdlc/` into your agent's skills directory (e.g., `~/.claude/skills/asdlc/` or `~/.agents/skills/asdlc/`).

</details>

---

## What's Inside: `A-SDLC` (`asdlc` v0.1.0, playbook edition)

A faithful, pure-software executable adaptation of Anthropic's [*The AI-native SDLC playbook*](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) (Louis Claxton, 2026-08-21).

It turns the article's core premise — *code generation is no longer the bottleneck; the human-speed stages flanking coding are* — into a **6-stage, versioned-artifact loop** that any coding agent can execute directly, with humans holding high-risk gates:

| Stage | Core Action | Committed Artifact | Human Gate |
|---|---|---|---|
| **1. Plan** | Capture idea / ticket / alert with agent (`intent/` home) | `intent.md` | Product Owner reviews & approves entry to Design |
| **2. Design** | Read `intent.md` + org policy skills; flag risks & conflicts | `spec.md` | PO resolves flagged concerns with policy owners & approves Build |
| **3. Build** | Read-only Plan Mode first; maintain `<1`-page `CLAUDE.md`, skills, build Hooks & `verifier` subagent | `plan.md`, code & tests (the diff) | Engineer approves `plan.md` before edits; sync `plan.md` on divergence |
| **4. Test** | Commit failing repro test first, fix code (test-edit Hook blocks weakening), attach check output; run CI Evals on config changes | Repro test, verified diff & CI Evals | Code Owner reviews PR (intent & risk) with evidence + CI Eval pass-rate gate |
| **5. Deploy** | Multi-pass `REVIEW.md` (Bugs / Security / Compliance) + approval-gate Hooks + tiered CI/CD | PR with review findings | Separation of duties (Code Owner approves merge; release manager approves prod gate) |
| **6. Maintain** | Deterministic `bands.yaml` (`1σ`/`2σ`/`3σ`), scheduled scans & on-call triage | Incident record / lessons, bounded PR, or new `intent.md` | Service owner / on-call triages queue; systemic issues restart at Stage 1 |

### Inspect the Package Directly
- [`skills/asdlc/SKILL.md`](skills/asdlc/SKILL.md) — Core entry, stage routing, and the five inviolable principles
- [`skills/asdlc/references/stages.md`](skills/asdlc/references/stages.md) — Step-by-step execution guide, governance controls, and leading/lagging metrics
- [`skills/asdlc/references/artifacts.md`](skills/asdlc/references/artifacts.md) — 8 core templates (`intent.md`, `spec.md` prompt, `plan.md`, `CLAUDE.md`, `REVIEW.md`, `verifier` subagent, release-approval Hook, `bands.yaml`)
- [`skills/asdlc/PROVENANCE.md`](skills/asdlc/PROVENANCE.md) & [`SOURCES.md`](skills/asdlc/SOURCES.md) — Frozen baseline boundary and attribution

### First Prompts After Installing

> Use `asdlc` Stage 1 (Plan) to interview me on this feature and produce a committable `intent.md` before writing any code.

> Run `asdlc` Stages 3 & 4 (Build + Test): analyze read-only and draft `plan.md` for my approval first; for this bug fix, commit a failing reproduction test before touching production code, and paste the literal verification output.

---

## Why Two Editions? (Series Roadmap)

Every essay in this repository ships as **two mutually exclusive packages** (install one at a time):
- **Playbook edition** (plain name, e.g. `asdlc`) — Frozen and faithful to the original essay, with zero personal extensions; updated only if the upstream article changes materially.
- **Field edition** (`-field` suffix, e.g. `asdlc-field`) — The version we actually run, changed through real multi-round agent work, with explicit notes on where the original hit a wall and what changed.

| Release | Skill(s) | Status | Source Essay |
|---|---|---|---|
| `v0.1.0` | `asdlc` | **Available now** | Anthropic — *The AI-native SDLC playbook* |
| `v0.2.0` | `asdlc-field` | Next | Evolved multi-round `Purpose → Intent → Spec → Readout` + `Hotfix`/`Wedge` + `Reality Impact` |
| `v0.3.0` | `awiki`, `awiki-field` | Planned | Anthropic — *The components of agent memory* & `knowledge-wiki` |

---

## License & Author

Original skill packaging and documentation are licensed under the [MIT License](LICENSE). All upstream essays remain the property of their respective authors and publishers; see each package's `SOURCES.md`.

Built by **ZaBanana** ([@OKFin333 on X](https://x.com/OKFin333)) — field notes, trade-offs, and release devlogs are posted there.
