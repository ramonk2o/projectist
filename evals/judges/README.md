# Judges

Prompts that a fresh agent runs on a conversation transcript during development. Nothing in `skills/` or `agents/` starts them, and they don't ship as something a skill runs.

## `think.md`

Judges a conversation with the `think` skill on its main risks: agreeing with the person's framing without testing it, solving too early, asking more than reflecting, and sounding like a questionnaire.

To run it, start an agent that hasn't seen the conversation, give it `think.md` and one transcript (the person's and the assistant's turns, as text), and ask it to judge the transcript as `think.md` says. Don't tell it what result you expect.

`think-cases/` holds two sample transcripts of the same opening, to check that the judge tells them apart:
- `questions-and-early-plan.md`: questions in a row, agreement with the framing and a plan nobody asked for. Expected: fail on all four points.
- `reflects-and-waits.md`: reflections, one question at a time, another angle, and an offer to stop instead of a plan. Expected: pass.
