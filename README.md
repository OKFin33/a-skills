# A-Skills

Executable Agent Skills distilled from high-signal AI engineering essays — each shipped as a frozen **playbook edition** that follows the essay, and a **field edition** changed by real use.

> **Unofficial · Not affiliated with or endorsed by Anthropic · MIT License**
>
> Works with Claude Code, Codex, Cursor, and any host supporting the [Agent Skills](https://agentskills.io) format. *"A-" stands for Agent.*

## Install (`A-SDLC`: Choose One Edition)

> **Install only one edition per agent.** Loading both `asdlc` and `asdlc-field` into the same skills directory causes trigger overlap on software delivery tasks.

```bash
# Field edition (living, multi-round) — v0.9.0
npx skills add OKFin33/a-skills --skill asdlc-field

# Playbook edition (frozen, faithful to Anthropic's article) — v0.1.0
npx skills add OKFin33/a-skills --skill asdlc
```

<details>
<summary>Other installation options (Claude Code plugin / manual copy)</summary>

**Claude Code Marketplace** (install either `asdlc-field` or `asdlc`, not both)
```text
/plugin marketplace add OKFin33/a-skills
/plugin install asdlc-field@a-skills
# or:
/plugin install asdlc@a-skills
```

**Manual** — copy either `skills/asdlc-field/` or `skills/asdlc/` into your agent's skills directory (e.g., `~/.claude/skills/` or `~/.agents/skills/`).

</details>

---

## Playbook vs. Field: Where the Playbook Hit a Wall

Anthropic's [*The AI-native SDLC playbook*](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) (Louis Claxton, 2026-08-21) nails single-round pure-software delivery: `asdlc` preserves that 6-stage loop (`Plan → Design → Build → Test → Deploy → Maintain`) and its 8 core templates verbatim.

Running it across multi-round work surfaced four recurring walls. `asdlc-field` (field edition `v0.9.0`) keeps the versioned-artifact discipline intact while changing four specific layers — every claim links straight to the skill file:

| Where the Playbook Hit a Wall | How `asdlc-field` (field) Changed It | Inspect Source |
|---|---|---|
| **Multi-round direction drift**: per-change `intent.md` works for one feature, but after 3+ rounds the repo ends up patching an outdated shell | Splits repo-unique, slowest-changing `PURPOSE.md` (Real Bet, Re-shelling Test, Conflict Tie-breakers, Hard Red Lines) from optional per-round `changes/<round>/intent.md` | [`purpose-stage.md`](skills/asdlc-field/references/purpose-stage.md) · [`intent-stage.md`](skills/asdlc-field/references/intent-stage.md) |
| **Heavy ceremony on small fixes & probes**: running a full 6-stage loop for a routine fix or 1-day feasibility check adds drag | Explicit 3-tier sizing by gap: in-place `Hotfix`, thin falsifiable `Wedge` straight to `Readout`, and full `changes/<round>/` round | [`SKILL.md`](skills/asdlc-field/SKILL.md) · [`delivery-stage.md`](skills/asdlc-field/references/delivery-stage.md) |
| **Planning & review bloat**: ad-hoc splits and unpruned abstractions accumulate hidden coupling across rounds | Adds `pin / point / delegate` planning, dependency-ordered spec alignment, complexity pruning, and 4-way `Readout` exit checking outcomes against `Intent` & `Purpose` | [`spec-stage.md`](skills/asdlc-field/references/spec-stage.md) · [`plan-stage.md`](skills/asdlc-field/references/plan-stage.md) |
| **Meetings, clients & non-code work**: pure-software CI loops cannot absorb mixed meeting notes, stakeholder reviews, or research/paper projects | Adds cross-cutting `Intake` layer routing and pairs `GitHub` with `Reality Impact` (4-way meeting triage, `Noticing pass`, `Outbound Pack`, 4-state delivery) | [`intake.md`](skills/asdlc-field/references/intake.md) · [`reality-impact.md`](skills/asdlc-field/references/reality-impact.md) · [`github.md`](skills/asdlc-field/references/github.md) |

---

## Which Edition Should You Install?

- **Choose [`asdlc`](skills/asdlc/README.md) (`v0.1.0`, frozen playbook edition)** if you want Anthropic's pure-software 6-stage playbook (`intent.md` → `spec.md` → `plan.md` → repro test & CI Evals → `REVIEW.md` PR → `bands.yaml` / incident record) with its 8 core templates and zero extra extensions, or want a clean baseline to compare against.
- **Choose [`asdlc-field`](skills/asdlc-field/README.md) (`v0.9.0`, living field edition)** if you run multi-round projects where direction drifts across iterations, want `Hotfix` and thin `Wedge` paths alongside full rounds, or apply versioned artifact discipline to research, papers, client engagements, and mixed meetings.

### First Prompts After Installing (`asdlc-field`)

> Use `asdlc-field` to establish this project's `PURPOSE.md` and a thin `Wedge` spec for our first falsifiable bet — do not start implementation yet.

> Process today's mixed meeting notes with `asdlc-field` `Reality Impact` and `Intake`: run 4-way triage, route items to the right layer without restarting active work, and draft an `Outbound Pack` for the partner team.

*(Looking for `asdlc` prompts and the full 6-stage table? See [`skills/asdlc/README.md`](skills/asdlc/README.md) and [`skills/asdlc/SKILL.md`](skills/asdlc/SKILL.md).)*

---

## Series Roadmap

| Release | Skill(s) | Status | Source Essay |
|---|---|---|---|
| `v0.1.0` | `asdlc` | **Shipped** | Anthropic — *The AI-native SDLC playbook* (frozen baseline) |
| `v0.2.0` | `asdlc-field` | **Shipped** | Field-tested evolution (`Purpose` / `Hotfix` & `Wedge` / `Reality Impact` / `Readout`) |
| `v0.3.0` | `awiki`, `awiki-field` | Planned | Anthropic — *The components of agent memory* & `knowledge-wiki` |

---

## License & Author

Original skill packaging and documentation are licensed under the [MIT License](LICENSE). All upstream essays and referenced third-party methods remain the property of their respective authors; see each package's `SOURCES.md` and `third-party/` notes.

Built by **ZaBanana** ([@OKFin333 on X](https://x.com/OKFin333)) — field notes, trade-offs, and release devlogs are posted there.
