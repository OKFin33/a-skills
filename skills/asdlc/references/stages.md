# 6-Stage Execution Playbook & Metrics (Playbook Edition)

Read only the section matching your current stage. Stages connect through **versioned artifacts**: enter directly at the stage whose upstream artifact is already committed and approved.

---

## Stage 1 — Plan (Crystallize Ideas into `intent.md`)

**Shift**: Replace multi-handoff backlogs, story points, and serial review meetings with one structured interview between sponsor and agent, committed as an `intent.md` readable by both humans and machines.

**Steps**:
1. Capture the sponsor's pain point, affected people/systems, desired outcome, and explicit exclusions in plain language.
2. Probe like a senior analyst on scope boundaries, affected users and systems, hard constraints, and observable success criteria until concrete enough to act on.
3. Draft `intent.md` using [the standard template](artifacts.md#1-intentmd) (`Problem`, `Proposed outcome`, `Affected users and systems`, `Constraints`, `Open questions`).
4. Walk through the draft with the sponsor and correct every misunderstanding.
5. Commit `intent.md` to shared version control (e.g., `intent/` in a single-product repo).

**Exit criterion**: `intent.md` is committed and a Product Owner explicitly approves it for Stage 2 (or closes it).

**Governance & metrics**:
- Audit evidence: Git commit history (author, timestamp, revisions) plus the Product Owner's merge/review decision.
- **Leading metric**: elapsed time from first conversation to committed `intent.md` (compressed from weeks to hours).
- **Lagging metric**: share of `intent.md` documents surviving into Design, and count of `intent.md` revisions triggered after the first `spec.md` commit.

---

## Stage 2 — Design (Unify Requirements & Design in `spec.md`)

**Shift**: Replace sequential analyst-to-designer translation with a single session that reads the approved `intent.md`, loads organizational policy Skills (brand, security, compliance, UX), pulls policy constraints forward to spec time, and flags risks and policy conflicts explicitly.

**Steps**:
1. Attach the approved `intent.md` and load all applicable organizational policy Skills.
2. Prompt the agent against the existing codebase to produce an engineering-ready `spec.md`, **explicitly listing every area of concern and every policy conflict** (see [the `spec.md` prompt template](artifacts.md#2-specmd-generation-prompt)).
3. Verify that `spec.md` directly resolves the `intent.md` problem and that every open question is either answered or explicitly carried forward.
4. Resolve every flagged concern with the relevant policy owner before handing off to engineering; for frontend interactions, iterate on a prototype first when helpful.
5. Commit `spec.md` alongside `intent.md`.

**Exit criterion**: All flagged risks and policy conflicts are resolved, `spec.md` is committed, and a human owner (with Tech Lead for high-risk work) approves entry to Stage 3.

**Governance & metrics**:
- Audit evidence: `spec.md`, the generating prompt, and the active policy Skill versions are all recorded in version control.
- **Leading metric**: elapsed time from `intent.md` commit to `spec.md` commit for the same change.
- **Lagging metric**: post-coding requirements rework count (commits modifying `spec.md` after the first `plan.md` commit).

---

## Stage 3 — Build (Plan First, Codify Repo Knowledge, Enforce Hooks, Parallelize)

**Shift**: Align on an approved `plan.md` before editing code; distill tribal knowledge into a `<1`-page repo entry and reusable Skills; enforce hard rules with build-time Hooks; run non-overlapping workstreams in parallel git worktrees under one engineer's review budget.

### 3.1 Plan Mode First (`plan.md`)
1. Inspect the codebase, `intent.md`, and `spec.md` in read-only Plan Mode (zero file edits).
2. Draft `plan.md` (see [the `plan.md` template](artifacts.md#3-planmd)) specifying changed files, order of work, risks, and verifiable proof.
3. Stress-test the plan: **What could break? Which step carries the highest risk? What alternatives were rejected?** Iterate until an engineer who never saw the chat can implement from `plan.md` alone.
4. Commit the approved `plan.md` as the audit baseline before writing code. Whenever implementation diverges from the plan, **update `plan.md` in the same commit**.
5. Enable auto-accept / auto mode for routine changes only after repo rules, Skills, Hooks, and local tests are mature and blast radius is bounded—shifting human attention to post-run artifact review.

### 3.2 Legacy Source of Truth
When a team uses Jira, requirements tools, Figma, or change-approval boards, declare one alignment mode per artifact class:
- **Repo-primary**: Markdown in Git is the single source of truth; external tools link to the commit path.
- **Legacy-primary**: the external tool is authoritative; Markdown is a working copy loaded at session start and synced back on close.
- **Minimum baseline (bidirectional links)**: each Markdown artifact records the external ticket ID, and each external ticket records the corresponding commit SHA.

### 3.3 `CLAUDE.md` (Repo Context), Skills, and Build-Time Hooks
- **Repo entry (`CLAUDE.md` or host equivalent)**: keep under **one page**—only Day-1 build/test/lint commands, core conventions, directory layout, and frequent pitfalls (see [the `CLAUDE.md` template](artifacts.md#4-claudemd-and-verification-block)). Enforce the **two-strikes rule**: when an agent makes the same mistake twice, codify the correction in the repo entry and commit it via PR.
- **Skills (advisory organizational knowledge)**: package cross-repo policies (such as API security standards) as `SKILL.md` files with clear trigger descriptions, owned and signed off by policy owners. Keep single-repo basics in the repo entry rather than spawning extra Skills.
- **Build-time Hooks (deterministic guardrails)**: Skills reduce violations; **Hooks enforce non-negotiable rules**—blocking edits to frozen/generated paths, auto-formatting/linting on edit, and preventing secrets from entering diffs. Keep build-time Hooks fast and scoped to modified files; reserve human-approval gates for Stage 5 so parallel coding stays unblocked.

### 3.4 Parallel Sessions and Subagents
- Split non-overlapping tasks from `plan.md` into isolated git worktrees (start with 2–3 streams; cap at **what one engineer can review thoroughly**). Keep tasks that touch the same files sequential in a single session.
- Package recurring tasks as version-controlled subagents with isolated context and minimal tool allowlists (e.g., read-only `verifier`, code simplifier, codebase researcher; see [the `verifier` template](artifacts.md#6-verifier-subagent)).

**Exit criterion**: `plan.md` is approved before code edits, final code matches `plan.md` (updated in-commit if changed), and local checks pass.

**Metrics**: share of plans approved and merged on first pass, time from plan approval to merge, rework rounds per change, diff-to-`plan.md` fidelity, and effective parallel throughput vs. rework rate.

---

## Stage 4 — Test (Self-Verification Loop & Continuous CI Evals)

**Shift**: Catch failures inside the authoring session rather than waiting for CI, QA, or production; treat agent configuration (`CLAUDE.md`, Skills, Hooks) like production code guarded by continuous regression Evals.

### 4.1 Agent Self-Verification Loop
1. Wrap complex build, test, and lint pipelines into single commands returning non-zero exit codes on failure (`make build`, `make test`, `make lint`), and document expected healthy output in the repo entry.
2. Specify quantifiable acceptance targets (all tests green, HTTP 200 with expected payload fields, UI screenshots matching design). For UI changes, run 2–3 visual screenshot comparison rounds to converge.
3. **Fail-first bug-fix rule**: write a failing test that reproduces the bug, verify it fails for the expected reason, **commit that failing test first**, and then fix the production code **without modifying the test file** (backstop with a Hook or review check—*fix the code, never the test*).
4. Require literal command output as a prerequisite for reporting any task complete. Before handoff, run a fresh-context, read-only `verifier` subagent for unbiased cross-checking.

### 4.2 Continuous CI Evals
1. Curate 20–50 real historical tasks with expected verification outcomes as an Eval suite (prompt + automated check script).
2. Run the Eval suite non-interactively in CI on every PR touching `CLAUDE.md`, Skills, or Hooks, and on a recurring schedule.
3. Gate configuration merges on a pass-rate threshold. **Convert every production incident into a permanent regression Eval** owned by the responsible team.

**Exit criterion**: Single-command build/test/lint output is green with literal evidence attached; bug fixes leave their committed repro test unmodified; Code Owner reviews the PR on intent and risk; configuration PRs pass the CI Eval merge threshold.

**Metrics**: first-pass CI success rate on agent changes, review time per PR, change failure rate, Eval pass-rate trend, and time from production incident to permanent Eval.

---

## Stage 5 — Deploy (Bidirectional AI PR Review, Approval Hooks & Tiered CI/CD)

**Shift**: Replace line-by-line manual reading of entire diffs with consistent multi-pass agent review so human reviewers focus on intent alignment and risk tolerance; enforce through Hooks and tiered credentials that **agents prepare up to the production gate and stop there**.

### 5.1 PR Review Loop (`REVIEW.md`)
1. Tech Lead maintains `REVIEW.md` at the repo root (see [the `REVIEW.md` template](artifacts.md#5-reviewmd)) defining required passes (`Bugs`, `Security`, `Compliance` against `spec.md` and `plan.md`), the `Important` vs. `Nit` boundary, a nit cap (e.g., max 5), and skip lists (generated directories, CI-enforced checks).
2. **Separation of duties**: agent review findings never approve a merge; branch protection requires human Code Owner approval, and the writing agent cannot self-approve.
3. The agent responds to review comments directly in the PR thread, pushing fixes until all checks are green and only human approval remains.
4. Apply the two-strikes rule to review findings: the second time review flags the same error class, codify the fix in `CLAUDE.md`. Audit review findings monthly to tune noise and nit caps.

### 5.2 Approval Gate Hooks & Managed Environments
- Enumerate mandatory human checkpoints (change tickets, production release authorization, high-risk path edits) and enforce them with `PreToolUse` Hooks (see [the release-approval Hook template](artifacts.md#7-production-release-approval-hook)) supporting allow / ask / block. **Every block must output the reason and the approval path.**
- In production-grade managed environments, layer non-overridable permission deny lists (blocking `.env` and secret paths), OS-level network allowlists, and managed Hooks.

### 5.3 Sandboxed CI/CD & Rehearsed Rollback
1. Start CI agents with read-only judgment tasks (diagnosing failed builds, classifying flaky tests, drafting changelogs) before enabling write tasks behind branch protection (fixing lint, updating generated docs, addressing review comments). Always target branches and PRs—never push directly to the default branch.
2. Run CI agents in sandboxed containers with short-lived, least-privilege credentials and no standing production secrets; expose deploy, query, and rollback as environment-scoped allowlisted tools.
3. Tier autonomy by environment: dev deploys freely -> staging is semi-controlled -> **prod is prepared by the agent, authorized by a human release owner, and strictly verified by Hook**.
4. **Make rollback the most thoroughly rehearsed single-command path in the pipeline**, exercised regularly in staging so Stage 6 automation can invoke it reliably.

**Exit criterion**: `REVIEW.md` passes are addressed, human Code Owner approves the PR, and production deployment proceeds only with verified human release authorization.

**Metrics**: time to first review, share of review comments resolved without human branch edits, pre-merge defects caught vs. escaped production defects, approval wait time, and DORA metrics.

---

## Stage 6 — Maintain (Control-Band Monitoring, Periodic Scans & Triage)

**Shift**: Replace reactive human alert watching with deterministic scripts that detect baseline drift and invoke agents automatically within tiered authority—routing bounded fixes to PR review and systemic issues back to Stage 1 `intent.md`.

### 6.1 Deterministic Control-Band Loop (`bands.yaml`)
1. Choose metrics with stable rolling baselines (CI test failure rate, post-deploy 5xx rate, PR cycle time) and implement **purely deterministic, unit-tested detection scripts with zero model calls** (e.g., 30-day rolling mean/standard deviation + Western Electric rules to catch both spikes and slow drift).
2. Configure tiered actions in versioned `bands.yaml` (see [the `bands.yaml` template](artifacts.md#8-control-band-configuration-bandsyaml)):
   - **`1σ`**: log only;
   - **`2σ`**: invoke a stateless, read-only agent to diagnose root cause;
   - **`3σ`**: authorize the agent to open a PR into the review gate or trigger a pre-approved rollback runbook.
3. Write diagnostic conclusions as a Stage 1 `intent.md` into the on-call/product triage queue (fix now, schedule, or dismiss and tune thresholds). Once shipped, codify the fix as a permanent Stage 4 regression Eval.

### 6.2 Periodic Codebase Scans & Channel Triage
- **Periodic scans**: because code changes weekly and models improve across generations, run scheduled, confidence-scored security and code-quality scans. Route single-PR fixes through the standard PR review gate (the scanning agent cannot self-approve); route systemic weaknesses back to Stage 1 as `intent.md`. Record rationale for dismissed findings to suppress repeat noise.
- **Channel / ticket triage**: respond to frontline investigations in ticket or incident channels where the thread itself serves as the audit log. Route bounded fixes to PR review, larger changes to Stage 1 `intent.md`, and capture post-incident lessons in versioned docs.

**Exit criterion**: Control-band breaches, scan findings, and channel incidents are triaged to a merged PR, a Stage 1 `intent.md`, or a documented dismissal, with shipped incident fixes added to CI Evals.

**Metrics**: time from band breach to triage-ready `intent.md`, share of triaged findings converted to merged fixes, repeat-incident rate, and trend in periodic scan findings.
