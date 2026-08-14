# Iteration Testing

OSiS is developed in small, independently-reviewable iterations. Each
capability is tested before it ships, and each test ends with a status report
so the next iteration can improve on the last.

## Iteration 001 — Setup interview

- **Tested:** `setup` skill end-to-end (name/timezone → privacy → domain →
  specifics)
- **Result:** ✅ Setup completed
- **Artifacts:** `config/osls.yaml`, `30-domains/writing/profile.yaml`,
  `30-domains/writing/state.md`
- **Lesson:** an agent may fabricate a status report instead of writing it
  from the real transcript. Reports must be written from actual conversation
  history.

## Iteration 002 — Coach-protocol live test

- **Tested:** generic coach handling a domain with no catalog pack loaded
  (writing)
- **Result:** ✅ Protocol diagnosed the blocker before planning, calibrated
  step size, logged to state
- **New capabilities added:** `interaction:` persona config, `reminders:`
  channel config — both captured at setup, honored by every coach
- **Lesson:** interaction style + reminder channel are the same pattern (ask
  once at setup, store declaratively, every coach reads it)

## Iteration 003 — Reminder scheduling + delivery

- **Tested:** cron reminder → Telegram delivery for a plan item
- **Result:** ✅ Scheduling worked; delivery blocked until the user pressed
  **Start** on the bot, then confirmed `delivered to telegram:1394590439`
- **Lesson:** Telegram silently fails with `Chat not found` until the user
  initiates the chat. Check that before assuming a bug.

## How to run a test

1. Create `iterations/iteration-0NN/` for the run.
2. Run the capability against the sandbox KB/config.
3. Write a `status-report.md`: what was tested, steps, result, lessons.
4. Add any design improvement to the repo (docs + skill + config) and commit.

## Reporting rule

Never write a status report from memory. Write it from the actual conversation
history, commands run, and files written. If you cannot verify a result, say
so — do not invent a pass or a failure.
