# Standard Artifact Templates (Playbook Edition)

These eight templates correspond directly to Anthropic's *The AI-native SDLC playbook*. Copy them to the repository root or change directory as indicated (when a repo has no fixed convention, place `intent.md`, `spec.md`, and `plan.md` under `intent/` or a change directory under version control alongside the code).

---

## 1. `intent.md`

*Stage 1 · Plan*

```markdown
# Intent: <one-sentence name of the problem to solve>
Author: <sponsor name and role>. Status: draft.

## Problem
<Current pain point and scale of impact in the sponsor's own words, free of jargon.>

## Proposed outcome
<Observable better state for users or systems once delivered.>

## Affected users and systems
<Impacted user roles, teams, and upstream/downstream systems or interfaces.>

## Constraints
<Non-negotiable hard constraints: privacy, auth, compatibility, regulatory, or performance limits.>

## Open questions
<Unresolved decisions to settle before or during Design.>
```

---

## 2. `spec.md` Generation Prompt

*Stage 2 · Design*

In a session with organizational brand, security, compliance, and UX policy Skills loaded, attach the approved `intent.md`:

```text
Read the attached intent.md and produce a requirements and design spec for integrating it into our existing codebase. Apply the skills available to you so the plan conforms to our brand guidelines, security policies and UX standards. Document the spec fully as spec.md, ready to hand to the engineering team. Describe clearly any areas of concern, especially where you cannot satisfy contradicting policies.
```

---

## 3. `plan.md`

*Stage 3 · Build / Plan Mode*

```markdown
# Plan: <change name> (from intent.md <YYYY-MM-DD>)

## Files that change
<Explicit list of files and test paths to add, modify, or delete>

## Order of work
1. <Step 1>
2. <Step 2>
3. <Step 3>

## Risks
<Most likely failure modes: edge cases, rate limits, compatibility, or rollback risks and mitigations>

## Proof
<Quantifiable verification: test scenarios covered, screenshot/API assertions, etc.>
```

---

## 4. `CLAUDE.md` and Verification Block

*Stages 3 & 4 · Build / Test*

Keep under one page at the repository root (or place in the equivalent auto-loaded entry file for your coding agent host):

```markdown
# <Project / Service Name>

## Commands
- Build: <single-command build, e.g., make build>
- Test: <single-command unit & integration tests, noting prerequisites and healthy output>
- Lint: <single-command static check, zero warnings before commit>

## Conventions
- <Stack versions and forbidden patterns>
- <Hard conventions for data types, security, or test coverage>

## Architecture
- <Top-level directory responsibilities and generated paths that must not be hand-edited>

## Things the agent gets wrong
- <Real mistakes the agent made twice, paired with the required behavior>

## Verifying your work
- Build: <command and expected success marker>
- Test: <command; all green; never skip or delete a failing test>
- Lint: <command; zero warnings>
Run all three before reporting any task complete, and paste the output.
If a test fails, fix the code, not the test.
```

---

## 5. `REVIEW.md`

*Stage 5 · Deploy / PR Review*

```markdown
# Review instructions

## Passes
Run three passes and tag each finding with its pass:
- Bugs: logic errors, broken edge cases, subtle regressions
- Security: injection risks, authentication gaps, PII in logs
- Compliance: the change matches spec.md, plan.md and our design principles

## What Important means here
Reserve Important for findings that would break behavior, leak data
or breach a policy. Style and naming are nits.

## Cap the nits
Report at most five nits per review; summarize the rest as a count.

## Do not report
Generated files (e.g. src/gen/) and anything CI already enforces.
```

---

## 6. `verifier` Subagent

*Stages 3 & 4 · Independent-Context Verification*

Example path `.claude/agents/verifier.md` (adapt to your host's subagent directory):

```markdown
---
name: verifier
description: Runs the app and checks the change works before the session reports done
tools: Bash, Read
---
Start the app with <start command>. Exercise the changed behavior and the two
nearest neighboring flows. Report what you ran, what you saw, and any
behavior that does not match plan.md. Do not fix anything; report only.
```

---

## 7. Production Release-Approval Hook

*Stage 5 · Deploy*

Example script (exit code `2` blocks the tool call and explains the reason and approval path to the agent):

```bash
#!/bin/bash
# Production deploys require a named release authorization
cmd=$(jq -r '.tool_input.command' < /dev/stdin)
if [[ "$cmd" == *"deploy"* && "$cmd" == *"production"* ]]; then
  if [ -z "$RELEASE_APPROVAL" ]; then
    echo "Production deploys need a release authorization." >&2
    exit 2
  fi
fi
exit 0
```

---

## 8. Control-Band Configuration (`bands.yaml`)

*Stage 6 · Maintain*

```yaml
metric: ci_test_failure_rate
baseline: rolling_30d
rules: western_electric
tiers:
  1sigma: { action: log }
  2sigma: { action: diagnose, tools: "Read,Grep,Bash(gh run view *)" }
  3sigma: { action: propose, routes: [pull_request, runbook:rollback-deploy] }
```
