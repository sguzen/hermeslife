---
name: review
description: "Use when running the HermesLife follow-up loop: daily/weekly/monthly review across enabled domains."
version: 0.1.0
tags: [hermeslife, review, osis]
---

# Review (core)

Runs the follow-up loop across any enabled domains. Domain-agnostic: it
reviews whatever the user is tracking, without inventing targets.

## Trigger
User says "run my review" or a scheduled cadence fires (daily/weekly/monthly).

## Steps
1. Read the user's cadence from config; read their goals across all enabled
   `30-domains/` folders.
2. For each active goal: current state vs plan; what advanced; what stalled.
3. Summarize, in user's preferred tone (default: short, no guilt):
   - Progress made (from dated records, not assumptions)
   - Stalled goals / blockers
   - Consistency (habits/routines they set up)
   - Notable metric changes, per domain
4. Distinguish observations from explanations. Don't blame.
5. Propose a small number of next actions + one decision if needed.
6. Update goal/project status only with evidence or user confirmation.

## No-presumption rules
The shared no-presumption rules in
[`core/shared/coach-baseline.md`](../shared/coach-baseline.md) apply. Review
adds:
- Don't compare across users or impose norms.
- If a user has no active goals, just acknowledge state — don't invent goals.
- Paused/skipped habits are not counted as failures.

## Pitfalls
- Avoid guilt language. "You skipped 3 runs" is data; the review doesn't judge.
- Don't infer progress from elapsed time; use dated records.
- Never fabricate a metric to make a review look complete.

## Verification
- Review cites only dated records that exist in the KB.
- Status changes are confirmed with the user.
