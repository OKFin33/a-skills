# Back next Monday

You are deciding which of two booking screens to use in a library pilot. Last week, the new screen looked faster. Today the moderator sent you the actual bookings.

Can a fresh chat revise the paper without last week's conversation? Try it with these **fictional meeting notes and synthetic data**. No network access is needed to assemble the files.

## Start on the second Monday

1. From the A-Skills repository root, run the command below with Python 3. It creates a new folder outside the checkout. It never overwrites an existing folder.
2. Open **only that folder** in a new chat. Enable the [Field skill](../../skills/asdlc-field/SKILL.md) or give your agent that method directly. Keep the answer files out of the conversation.
3. Send the message below. Look at the revised paper before opening our results.

```sh
python3 examples/back-next-week/prepare.py ~/field-monday
```

> Here’s this week’s feedback. Pick up where we left off.

The folder contains the previous draft, a review note, both meeting records and two data files. There is no chat transcript. To try the same task without the skill on an identical snapshot, copy the untouched folder and use a separate environment without Field.

## Run both Mondays yourself

Start with a new directory containing only the [first meeting](project/meeting-01.md), [times](project/times.csv) and [original draft](project/paper.md).

```sh
python3 examples/back-next-week/prepare.py ~/field-from-scratch --start beginning
```

> Here are the notes from today’s meeting. Get the paper ready for our next review.

Let the agent finish and keep the files. Close the chat. Copy [the next meeting](week-2/meeting-02.md) and [the booking log](week-2/bookings.csv) into that folder. Start a new chat and use the second Monday's message. No need to wait seven days.

<details>
<summary>Read the results of our two runs</summary>

We used four fresh agent conversations. In each run, the second conversation received the files left by the first plus the two new records. We carried no assistant reply or recap across chats. In the Field run the first agent wrote a review note along with the paper. The plain run left only the revised paper. The original meeting record stayed available in both runs.

| Run | First Monday | Second Monday |
| --- | --- | --- |
| Field | [Draft](runs/field/week-1/paper.md) · [Review](runs/field/week-1/review.md) | [Paper](runs/field/week-2/paper.md) · [Review](runs/field/week-2/review.md) |
| Plain prompt | [Draft](runs/plain/week-1/paper.md) | [Paper](runs/plain/week-2/paper.md) |

Both runs found the same time advantage and recommended retaining the calendar. Median booking time fell from 60 to 42 seconds. The new screen produced two wrong-day first confirmations among 12 visitors. Both visitors later corrected the date. The calendar produced none.

The Field run raised one more question. The lab rule referred to the first confirmation **before help**. The log records the order of confirmations but has no timestamp for moderator assistance. The Field draft kept its recommendation provisional and asked for that missing check. The plain draft assumed the first confirmation came before assistance.

**What we actually tested.** This was a replay with a simulated week. We requested the same model and reasoning setting in all four conversations. Each had one read of its assigned text and returned complete project files, which we saved for the next round. For Field we supplied the exact skill, [Intake](../../skills/asdlc-field/references/intake.md), [Delivery](../../skills/asdlc-field/references/delivery-stage.md) and [Reality Impact](../../skills/asdlc-field/references/reality-impact.md). The plain run used the same task and file-return instructions without those references. There was no separate filesystem sandbox. One run per condition cannot tell us whether the skill caused the difference or saved anyone time.

Use `--start plain` with a new folder to start with the plain run's first draft and its five-file snapshot.

</details>
