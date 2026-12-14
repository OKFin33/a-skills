# A-Skills

You’ve got a project you can’t drop. You’re willing to give it half a day a week. You’d like it out of your head for the other six and a half.

**A-SDLC Field** is a skill for Codex and Claude Code. Bring it a client reply, a test result or a rough idea. Your agent can work out what needs to change, do the work you’ve entrusted to it and leave the files ready for next time.

## Try it on your own project

Pick something you’ll have to come back to next week. Open the folder where you already keep the work. A draft, a few notes or an existing codebase will do.

Install Field in that folder. If you already use the playbook edition (`asdlc`), try Field in a separate environment. The two skills overlap.

```sh
npx skills add OKFin33/a-skills --skill asdlc-field
```

**Today.** Start a session in that folder. Tell your agent what you want to get done and how far it can go. You can use your own words.

> Use asdlc-field. My goal is [outcome]. Take this as far as [stopping point]. I’ll handle [decisions or work you want to keep].

**Next time.** Bring whatever changed. That might be a client’s reply, a new set of results or a bug report. Drop it into the same project.

> Here’s what changed. Pick up where we left off.

Check the result against last week’s decisions. What did your agent carry forward? What did you still have to explain?

Field uses the files your agent can read and update. It runs when you start a task. You choose when to come back.

## Which edition?

**[A-SDLC Field](skills/asdlc-field/README.md)** (`asdlc-field` 0.10.0) uses software development practices for ongoing work, including research and client projects. **A-SDLC** implements the six stages of Anthropic’s [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook). We built Field first and published the playbook edition first.

> A stands for Agent. Unofficial, independent work. No affiliation with or endorsement by Anthropic.

### A-SDLC · `asdlc` · skill 0.1.0

Choose the playbook edition to take a software change through Plan, Design, Build, Test, Deploy and Maintain. It includes [eight templates](skills/asdlc/references/artifacts.md) and [the steps for each handoff](skills/asdlc/references/stages.md).

```sh
npx skills add OKFin33/a-skills --skill asdlc
```

> Use asdlc Stage 1. Interview me about a feature and draft intent.md. Stop before design.

<details>
<summary>Other install options</summary>

The commands above use the default branch. For a specific release, download its source archive from [Releases](https://github.com/OKFin33/a-skills/releases).

**Manual install.** Copy just one of `skills/asdlc/` or `skills/asdlc-field/` into the skills directory your agent reads.

**Claude Code.** Add the marketplace, then install one plugin listed in its [manifest](.claude-plugin/marketplace.json).

```text
/plugin marketplace add OKFin33/a-skills
```

Choose `/plugin install asdlc@a-skills` or `/plugin install asdlc-field@a-skills`.

</details>

## Optional examples

- [Pick up a draft after a week away](examples/back-next-week/README.md). Compare two rounds with Field and with a plain prompt.
- [Change one line in a release checklist](examples/handoff/README.md). See how an approved decision differs from a suggestion.

## How Field works

| What changed? | Where to start |
| --- | --- |
| I have new evidence and no task list. | [Choose the next result](skills/asdlc-field/SKILL.md#choose-the-next-result) by comparing the goal with what people can actually do today. |
| Someone suggested a new rule. Is it binding yet? | [Intake](skills/asdlc-field/references/intake.md) separates a proposal from an approved change and follows it through affected work. |
| The project goal stayed the same but this round changed. | Give the project a durable [Purpose](skills/asdlc-field/references/purpose-stage.md) and the round its own [Intent](skills/asdlc-field/references/intent-stage.md). |
| A small fix turned into a large plan. | [Choose the scope](skills/asdlc-field/SKILL.md). Fix a bounded issue in place, run a small experiment, or plan a full round. [Check the outcome](skills/asdlc-field/references/delivery-stage.md). |
| A client call left you with feedback, decisions and follow-ups. | [Reality Impact](skills/asdlc-field/references/reality-impact.md) helps separate them and prepare the handoff. |

## Versions and sources

[Repository releases](https://github.com/OKFin33/a-skills/releases) and individual skills have separate versions. The v0.1.0 repository release introduced [A-SDLC](skills/asdlc/README.md). The v0.2.0 release introduced Field 0.9.0. The default branch now includes [Field 0.10.0](skills/asdlc-field/PROVENANCE.md#release-history). A-Wiki and A-Wiki Field are planned.

Our original work is licensed under [MIT](LICENSE). See the [playbook](skills/asdlc/SOURCES.md) and [Field](skills/asdlc-field/SOURCES.md) sources for attribution and third-party terms.

Built by [ZaBanana](https://x.com/OKFin333).
