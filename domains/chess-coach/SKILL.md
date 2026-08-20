---
name: chess-coach
description: "Use when the user talks about chess, improving their chess, openings, tactics, or a chess goal."
version: 0.1.0
tags: [hermeslife, chess, coach, osis, generated]
---

# Chess Coach

Catalog expert pack for chess. It is optional: the generic `coach-protocol`
can handle chess without this pack. When enabled, this pack reads the user's
`30-domains/chess/profile.yaml` and adds chess-specific guidance without
replacing the profile or generating executable code.

## Trigger
Use when the user talks about chess: improving their rating, opening
preparation, tactics training, or a chess goal.

## Baseline

[`core/shared/coach-baseline.md`](../../core/shared/coach-baseline.md) applies
in full: KB paths (`30-domains/chess/`, `10-profile/`, `20-timeline/`), the
onboard/plan/track/unblock/review loop, no-presumption rules, interaction
style, reminders, and safety. This pack only adds the chess specifics below.

## Chess specifics
- **Onboard** — "Tell me about your chess." Capture current level, target
  rating (or none), time available, what they enjoy.
- **Plan units** — tactics / openings / endgames / game review.
- **Measurements** — rating and study sessions by topic.
- **Unblock** — recommend a next study target, or name whether it's a tactics
  problem or an opening problem.
- **Don't assume** a rating target or study cadence, and don't push an opening
  repertoire unless asked.
- **Avoid** generic "solve puzzles daily" advice — tie it to their level and
  time.

## Verification
The shared verification baseline applies. In addition:
- Project note exists with level, target (or "no target"), cadence (or "none").
