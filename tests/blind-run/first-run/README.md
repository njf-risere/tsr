# First run: the October fifteen again

This run needs no new rulings. It takes the fifteen relations from the October extension test ([`extension-test-prompt.md`](../../extension-test-prompt.md)) and asks one thing: do five AIs make the same calls when the rule reaches them in the book's printed words, and again when the author's October ruling is added?

It is a pilot. The fifteen relations and their October answers are public, so nothing here is a blind test of new relations. It is here to choose the wording that gets frozen for the blind run, and to see how far five AIs wander on one prompt.

Everything above "What happened" was committed and pushed before any session ran.

## Three prompts

| Arm | Prompt | What differs from October |
| --- | --- | --- |
| A | [`first-run-A.md`](../prompts/first-run-A.md) | Nothing. It is the October prompt, byte for byte. |
| B | [`first-run-B.md`](../prompts/first-run-B.md) | The rule section is the book's printed words ([`parts/rule.md`](../parts/rule.md)) instead of the test builder's summary of them. The `rule_reason` key no longer summarises the rule. |
| C | [`first-run-C.md`](../prompts/first-run-C.md) | B, plus the author's October ruling ([`parts/ruling.md`](../parts/ruling.md)). The call is reported at the ruling's two levels: `shape` for the formula, `reading` for what it reads. |

The fifteen relations, the table, the book's rulings and the rest of the report format are the same in all three. `python3 tests/blind-run/blind_run.py build` rebuilds the prompts, and `sha256sum -c SHA256SUMS` in `prompts/` checks them.

The printed words are from the paperback interior, version 58: Chapter 2, page 20, and Chapter 16, pages 116 to 117. The ruling is from [tsr.wtf/answers](https://tsr.wtf/answers), read on 30 November 2026.

## Runners

Five AI models, one fresh session each per arm, fifteen sessions: GPT-6.2 Astra, Kimi K3, Claude Fable 5.2, Gemini 4 Carbon and Grok 4.7. October's five were Astra, Kimi K3, Fable 5.1, Argon and Grok 4.7. Fable 5.1 and Argon aren't available to the test builder today, and the other three may have been updated since. Arm A is there to measure that.

Each session is given [`session-wrapper.md`](../prompts/session-wrapper.md) followed by its arm's prompt, and nothing else from the test builder.

What limits these sessions, known before the run:

- They are agent sessions, not plain chats. The platform adds its own standing instructions, and each session can see the name of the test builder's project, which contains "TSR".
- Web search and file tools exist in them. The wrapper forbids using them and asks each runner to list any tool it used. Nothing enforces that, and the test builder can't see inside a session.
- Each session starts in a sandbox that holds a few short project notes naming TSR, this repository and tsr.wtf. They hold none of the author's rulings. One says escape velocity is still an open question.
- The test builder is itself Claude Fable 5.2. Its runner sessions start fresh and see only the wrapper and the prompt.
- One session per model per arm, no repeats.

## What gets counted

A call is valid if it is exactly `keeps`, `turns around` or `no partner`. Anything else is counted as unreadable. In arms A and B the call is `shape`. In arm C there are two, `shape` and `reading`, counted separately.

1. **Unanimous calls out of fifteen**, per arm. October: 8. The ruling's own text decides kinetic energy, so arm C's counts are also given without it and compared with B over the same fourteen.
2. **October's seven splits**: work, power, kinetic energy, centripetal force, gravitational potential energy, Boyle's law and interference. The five calls on each, per arm.
3. **Rulings published before this run and not given in the prompts.** How many of five reach each one. Where a ruling has one level, arm C's `reading` is the call compared.
   - Friction turns around (the book, Chapter 16).
   - Boyle's law keeps its shape (the book, Chapter 16; [`extension-test-key.md`](../../extension-test-key.md)).
   - Escape velocity has no reflection, so `no partner` ([tsr.wtf/test](https://tsr.wtf/test), "Settled since").
   - Arm C only: work, power and Hooke's law keep their form and their reading turns, so `shape` is `keeps` and `reading` is `turns around` ([tsr.wtf/test](https://tsr.wtf/test), "Settled since"). Kinetic energy is shown but not counted, because the ruling's own text gives it.
4. **Interference** is printed, not scored. The book's answer is a sentence, not one of the three calls, so each runner's sentence is set beside it.
5. **Each runner's closing line** on what it knew of TSR, and its `TOOLS_USED` line, as written.

## How it will be read

Fixed before the run:

- Arm A against October is the yardstick. The prompt is the same, so any difference is model updates and chance. Call that difference, in unanimous calls out of fifteen, the drift.
- A difference between two arms counts as a result only if it is more than two relations and more than the drift.
- If B is no more unanimous than A, October's splits are in the printed rule and not in the test builder's summary of it.
- If C's readings are no more unanimous than B's calls, the ruling as worded doesn't settle the definition-and-cost relations for a reader who has only the page.
- A unanimous call that differs from a published ruling is a result, and is reported as it lands.
- Nothing is dropped. A reply with no readable list of fifteen answers gets one retry in a fresh session. After that its calls count as unreadable.
- A runner that reports using anything beyond saving and sending its reply stays in the tables, marked, and the counts are given with and without it.
