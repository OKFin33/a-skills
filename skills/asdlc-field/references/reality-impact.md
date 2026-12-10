# Reality Impact: Interface to the Human World

Read when long-running work advances through group meetings, client syncs, advisor reviews, or external stakeholder sessions (symmetric counterpart to [GitHub](github.md) for code platforms). This reference governs human-world ingress and third-party handoffs; authority, impact-layer routing, and sizing remain governed by [Intake](intake.md) and [SKILL.md](../SKILL.md) so a meeting never restarts the lifecycle by default.

## 1. 4-Way Triage & `Noticing pass`

Start by capturing the original artifact, date, target audience, and referenced version. For audio/video, run available speech-to-text with speaker diarization, participant roster, and domain glossary (reuse an existing accurate transcript). Verify speaker identities against the roster, conversational continuity, and project homophones—diarization labels are not verified names, and being mentioned does not mean being present. Keep uncertainties flagged, spot-listen to decision-critical lines, and separate neutral minutes from downstream judgment.

Route mixed-room material into four distinct buckets:

1. **Direct project discussion**: Segments where stakeholders and the user discuss this project. Send with provenance, speaker, and target version to [Intake](intake.md) to extract *what judgment changed*—avoid turning an entire transcript into tasks.
2. **Overheard & transferable craft**: Log other projects' segments under a "source & misattribution guard" (mark unclear time ranges as unlocated rather than inventing timestamps). Keep external business details out of this project's backlog; distill transferable review criteria, taste, methods, argument structures, or pitfalls as `<reference criterion / preference candidate>` (with provenance, coverage gaps, and applicability rationale) in the project's observation/preference layer. Label analogies as inferences, never hard requirements.
3. **Sibling projects**: Slice only the needed excerpt or source pointer and route to the sibling project's owner. Record destination and target location without duplicating their state; mark undelivered items as pending routing rather than received.
4. **Soft signals & cross-meeting observations**: Record hesitation, complaints, unspoken red lines, or potential friction in a fast-changing observation layer. Promote to slow-changing context only after recurrence or user confirmation; repeated speculation is not a decision—route adjudication to [Intake](intake.md).

Run one **`Noticing pass`** against accumulated records, keeping only connections that alter this round's execution—tagged `<inference>` with provenance and a verification check for the user:
- Do different vocabularies refer to the same underlying issue?
- Where did a commitment, input, and execution lose alignment?
- Does another project reveal a transferable structure or method (not just shared domain)?
- What silence or recurring concern signals resistance or risk?
- Which parked item just became urgent because an external deadline moved closer?

Maintain provenance discipline throughout: record reachable sources, as-of dates, scope, and re-check conditions; separate verbatim quotes, verified facts, candidates, and inferences. Route conflicts to [Intake](intake.md) without silently overwriting active commitments; keep private originals within their original access boundary and share only needed excerpts across projects.

## 2. Third-Party `Outbound Pack`

**Inspect reality before speaking.** Check the local repo, prior meetings, handoff notes, reachable deployments, and primary public sources first to fill every internal fact. Record dates, versions, and exact paths; separate direct observation from relayed reports, and verify distinct flows (e.g., refresh vs. back-navigation vs. fresh entry) separately. When access is missing, state the unchecked scope and recovery path and proceed on independent work—never ask the user or partner to re-compile internal facts.

Complete locally authorized checks, edits, and drafting directly. When comprehension or execution risk warrants it, run a zero-context target-reader check: supply only original requirements, relevant excerpts, and the draft (no author rationale or process notes) to verify whether the reader can understand and act without ambiguity. Call it an independent test only when an authorized independent reader ran it; otherwise label it self-review with unchecked scope.

Whenever an engineer, advisor, client, or operations partner must act through the user as the human bridge, deliver a ready-to-use **`Outbound Pack`**:

- **1 audience-ready artifact**: concise request, pre-filled form, example, or summary attachment structured for the recipient's actual use—stating current state, target outcome, and verification method, leaving only genuinely unknown fields for them to supply.
- **1 forwardable message**: matched to the channel (IM or email), naming the attachment, required action, and needed confirmation or timeline—without promising dates on the recipient's behalf.

Respect disclosure tiers: keep private originals in their original scope; keep internal diagnostics, relationship reads, and soft-signal evidence internal; include only action-relevant facts and constructive phrasing in the `Outbound Pack` (never project internal worries onto the recipient).

Escalate substantive forks in direction, scope, taste, or new external commitments to the user with comparable options, a recommendation, and concrete trade-offs. Drafting never equals sending or making commitments; hand to the user to forward, or send only via an explicitly authorized channel.

## 3. Episode Cadence & Meeting Prep Pack

Track four states separately with concrete evidence: **produced**, **sent**, **recipient-confirmed**, and **verified live / in-context** (record real delivery-context checks when no live deployment exists). File edits are not delivery; sending is not acceptance.

Maintain one current-state view in the existing work entry: current episode position and delta, single active action, next actions, and external waits (owner, return location, resume trigger). Keep evidence and open conditions inline rather than creating parallel sync directories; log newly discovered deferrals immediately with reopen conditions.

Before the next meeting or review, assemble a **meeting prep pack** from current state:
- A concise demoable increment or before/after comparison so absent attendees grasp *problem -> approach -> result*, paired with brief talking points;
- 2–3 focused confirmation questions anchored to concrete artifacts (skipping settled items);
- Tactful probes for soft signals or parked items (keeping internal evidence private and presenting only appropriate wording).

After the meeting, feed actual responses back into Section 1 and [Intake](intake.md), and trigger [Readout](delivery-stage.md#readout) to judge whether the current bet still holds.

## Exit Criterion

A `Reality Impact` pass is complete when mixed inputs are triaged across the 4 buckets with a `Noticing pass`, any required `Outbound Pack` or meeting prep pack is ready in the right disclosure tier, and 4-state delivery tracking plus next resume conditions are updated in the work entry.
