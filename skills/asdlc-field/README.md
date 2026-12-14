# A-SDLC Field 0.10.0

## Purpose

Enable agents to own progress on complex, ongoing work so people can choose when and how deeply to participate.

An agent should be able to recover the work, notice a change that matters, decide what to do next, and deliver a result someone can use. The project should retain enough evidence, decisions and open questions for a different agent to continue. A person can stay involved in the creative choices they enjoy or return with a single new message, without first reconstructing the project.

**Why software practice?** Coding agents already work with versioned changes, explicit requirements, tests and review. We use those practices to advance software, research, writing and client work. The test of the method is whether the work continues reliably when the people, models, tools or file formats change.

**When goals compete**, protect real outcomes, quality and the person's chosen role first. Preserve long-term value over the number of tasks finished. Where outcomes are comparable, choose the path that costs people and agents less effort. The person retains control of direction, permission, intervention and closure.

## Try it in an existing project

Open the folder with the work. Use `asdlc-field` through your agent's skill interface or point it to [SKILL.md](SKILL.md). If a new session needs directions, add the location of the active work and the skill to the project's existing instructions. The agent needs access to the relevant material and permission to update it.

**First visit**

> Our goal is for first-time visitors to return a book box without help. Take the trial through a recommendation on expanding it. Revise the internal guide and check the evidence. Leave the last line to me. I'll handle printing and contact with the branches.

**Next visit**

> The other branch sent this spreadsheet. Pick up where we left off.

The agent can check which guide people actually used, separate first visits from repeat visits, and prepare a revised guide or a focused follow-up. If a branch tested the old guide, its results tell you about that version. Testing the new draft remains an open question.

For a limited request, say so directly.

> I want to think through the trade-offs together. Leave the files alone.

The skill runs when your agent does. Background work, reminders and access to outside systems depend on the host and your permissions. A recorded next step alone will never send a message or start a session.

## How the work moves

- [Purpose](references/purpose-stage.md) and present evidence guide the choice of the next result. The assignment determines how far the agent may go.
- [Intake](references/intake.md) handles changed facts and decisions. [Reality Impact](references/reality-impact.md) covers meetings and handoffs.
- A small fix can go straight to verification. A risky assumption can be tested with a thin [Spec](references/spec-stage.md). Larger changes use [Intent](references/intent-stage.md) when the bet needs framing, shared acceptance in Spec, and [Design](references/design-stage.md) or [Plan](references/plan-stage.md) where needed.
- [Delivery & Readout](references/delivery-stage.md) connects implementation, review and actual use to the next decision. [GitHub](references/github.md) is optional.

## Editions and sources

This package is the evolving field edition, `asdlc-field`. Choose `asdlc` for the six-stage software playbook edition. Use one edition at a time to avoid overlap.

Independently authored and unofficial. Inspired by Anthropic's [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook). See [version history](PROVENANCE.md), [sources](SOURCES.md) and the [MIT license](LICENSE).
