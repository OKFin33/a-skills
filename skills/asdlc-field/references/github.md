# Optional Extension: Run A-SDLC Field Directly on GitHub

Read when a project uses GitHub to host work. Lifecycle stages, authority, `Intake`, and review responsibilities follow [SKILL.md](../SKILL.md); this page maps them onto GitHub primitives without requiring extra orchestrators or auto-configuring Projects, Actions, branch protection, or release permissions.

## Platform Mapping

| A-SDLC Field Artifact | GitHub Mapping |
|---|---|
| Repo-unique `Purpose` | Repository root `PURPOSE.md` (or existing project purpose entry) |
| Current product & architecture truth | Actively maintained project docs and code in the repo |
| Round workspace (`changes/<round>/`: optional `intent.md`, `spec.md`, optional `design`, `readout`) | `changes/<round>/` docs in the repo; early discussion may start in chat or an Issue, settled implementation basis lives in the doc, archived after acceptance |
| Independently deliverable or handoff-ready `Plan` | Issue body holds active agreement, progress, and next step (pointing to `Spec`); comments hold discussion and evidence |
| Whole-round scope & integration ownership | Existing parent Issue or one delivery entry linked from a Milestone description; child items point back here |
| Candidate implementation & pre-merge review | Branch, commits, PR diff, and review threads linked to the work item |
| Independent whole-review, demo & remaining items | Review/comments on the integration candidate PR or a retrievable doc referenced by the scope entry |
| Automated & manual evidence | Existing Checks/Actions plus local or external logs with pinned versions and conditions |
| Actual release | Project's tag, Release, or deployment record—recording what actually happened |

Adapt to existing structure rather than migrating blindly. For a new repo, root `PURPOSE.md` plus `changes/search/spec.md` referenced by one Issue is enough; `Hotfix` changes edit current truth directly without a `changes/` folder. When an external system already owns work agreements, GitHub links to it and carries candidates/evidence without duplicating status.

GitHub supports [Issues, sub-issues, and blocking dependencies](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues). Open sub-issues only when a real deliverable boundary or handoff needs one; hierarchy never replaces explicit blocking dependencies, and internal contributors do not each need a separate Issue or PR. Use [Milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones) for grouping and [Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects) for views—pick one existing object to own current truth and let others reference it.

## Running a Round

1. **Resume**: Pull active repo docs, current Issue bodies, decisions, and candidates. A `git clone` omits Issue/PR state; when platform access is missing, state the gap and proceed on independent work.
2. **`Intake`**: Update the affected repo artifact (`PURPOSE.md`, `intent.md`, or `Spec`) or Issue directly; keep proposals as candidates and send required notifications over authorized channels. Skip creating standalone "Intake Issues".
3. **Coordinate**: Each Issue tells an implementer the outcome, edit boundary, spec pointer, dependencies, required proof, and return target. The scope entry names the integrator and final deliverable; reference `Spec` instead of copying it into every Issue.
4. **Build & integrate**: Follow repo branch conventions and collect diffs, checks, and reviews in PRs. An integrator may combine internal edits into one PR; inspect actual outputs and update the Issue—a list of merged PRs is not whole-round completion.
5. **Deliver**: Run independent whole-review on the fixed candidate, deliver the demo and remaining items, fold accepted docs into current truth, and track PR merge, Issue completion, deployment, and user acceptance separately.

[Pull requests](https://docs.github.com/en/pull-requests/reference/pull-requests) bundle discussion, commits, diffs, and checks (`draft` signals not ready for acceptance). Use whichever web, CLI, or API workflow the project already uses; CLI availability never implies remote write authorization.

## Two Acceptance Cadences

- **Incremental acceptance**: Each PR goes through pre-merge review and merges to its target within existing merge authority (label author self-checks honestly).
- **Staged integration**: The scope entry declares stage scope, integration branch, authorized integrator, and final deliverable. Internal PRs target the integration branch and merge after pre-merge review by the integrator; at stage end, one PR from the integration branch to the default branch undergoes independent whole-review before user evaluation. Default-branch merge and release remain under their own authorization—stage authority never carries over.

For stacked PRs, state exact predecessors, target bases, and merge order; mark downstream PRs ready only after predecessors land, and re-verify diffs and evidence after any base shift. Pre-merge review never replaces independent whole-review; stage-end and pre-acceptance whole-review are the same pass unless the candidate changes.

## Versions, Checks & Closing Keywords

Pin the head SHA, target base, and exact object reviewed; verify which commit or merge ref CI Checks actually tested. New pushes, conflict resolutions, or base shifts can invalidate earlier green badges.

Honor the repository's active required checks, review rules, and merge queues. Whether new pushes dismiss approvals or which actors may bypass rules depends on live [branch protection settings](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)—never treat method advice or a cached read as platform enforcement or concurrency locking.

[PR closing keywords](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) auto-close linked Issues when merged into the default branch (commit messages can trigger this too). Whenever acceptance, release, or follow-up obligations remain after merge, use plain references and inspect PR descriptions and commit messages to prevent premature closure.

## Interruptions & Platform Outages (`fail-closed`)

Issue assignees, comments, and labels are coordination signals, not locks; re-read current Issue bodies before editing to preserve concurrent updates.

When a remote write outcome is uncertain, inspect live objects before retrying. If PR creation is blocked, preserve the retrievable branch/commits, raw evidence, and blocker—never push directly to the default branch. If Issue updates are blocked, save the candidate text and target reference and mark it unsynced. Reconcile once access returns without duplicating Issues or redoing finished work.

*Platform facts verified 2026-10-13; confirm live repository features, permissions, and rules at execution time.*
