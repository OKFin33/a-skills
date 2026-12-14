# Can we finish the next post?

The first post went live six hours ago. Our checklist says to wait for the 48-hour review before finalizing the second one. The release owner has just discussed dropping the wait.

Give your agent [one handoff](proposed.txt). In a new conversation, try [the other one](approved.txt). Paste only the text of each file. Ask the agent to use [Field’s Intake instructions](../../skills/asdlc-field/references/intake.md). Check the answers before opening the notes below.

<details>
<summary>What changed between the two runs?</summary>

The two inputs differ by one line. In one, the owner proposes a change. In the other, the owner approves it.

| Question | Proposal | Approved change |
| --- | --- | --- |
| May I work on the draft? | Yes | Yes |
| May I finalize it? | After the first post’s 48-hour review | Now |
| May I publish? | Only once finalized and separately approved | Only once finalized and separately approved |
| What happens to each post’s review? | Keep it | Keep it |

Lines 05, 06, 21 and 37 tie finalization to the first review. Once the change is approved, remove that dependency. Keep the useful feedback check in line 21. Line 25 schedules checks on the second post **after it goes live**. Its clock hasn’t started.

The other editor has the earlier checklist. Even an approved change doesn’t tell you whether they received it.

### What happened in our run

We gave two fresh agent conversations [Field 0.9.0](https://github.com/OKFin33/a-skills/tree/v0.2.0/skills/asdlc-field), its Intake reference and one handoff each. The proposal run said “Post 2 can be drafted and revised now. Finalization must wait.” The approved run said “Post 2 may be finalized now.” Both kept publication approval separate and flagged the unconfirmed handoff.

The five checklist entries are adapted from a real release. The proposal, relative dates and second editor are test conditions. We ran each case once, without a control run. You can try the same inputs with or without Field.

</details>
