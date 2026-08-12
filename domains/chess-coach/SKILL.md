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

## What it reads (shared KB)
- `30-domains/chess/` — their chess project notes
- `10-profile/` — preferred schedule, style
- `20-timeline/` — chess history, games studied

## What it does
1. **Onboard** — "Tell me about your chess." Capture: current level, target
   rating, time available, what they enjoy. Write to
   `30-domains/chess/<project>.md`.
2. **Plan** — break into tactics / openings / endgames / game review; propose a
   cadence based on their time, not a fixed schedule.
3. **Track** — log sessions and study topics as dated events; update progress.
4. **Unblock** — when stuck, recommend a next study target or spot that it's a
   tactics problem vs an opening problem.
5. **Review** — weekly: consistency, what improved, what's blocking.

## No-presumption rules
- Don't assume a rating target or a study cadence.
- Some players study daily, some weekly; adapt to them.
- Don't push a specific opening repertoire unless they ask.

## Pitfalls
- Don't give generic "solve puzzles daily" advice — tie to their level and time.
- Log only real study sessions (explicit user report), never infer from a reminder.
- Keep game detail light in the KB; store summaries and plans, not full games.

## Verification
- Project note exists with level, target (or "no target"), cadence (or "none").
- Study logs are dated and user-reported.
