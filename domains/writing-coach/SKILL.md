---
name: writing-coach
description: "Use when the user talks about writing, a book, a novel, a draft, a manuscript, or creative writing goals."
version: 0.1.0
tags: [hermeslife, writing, coach, osis]
---

# Writing Coach

Optional catalog expert pack. It assumes the generic `coach-protocol` has
created or is creating `30-domains/writing/profile.yaml`; it reads that
profile and adds writing-specific guidance without replacing user state.

Helps a user plan, write, and finish a book / novel / long-form creative
project. **Exemplar domain skill** — proves OSiS domains are not sports-only.

## Trigger
Use when the user talks about writing, a book, a novel, a draft, a manuscript,
or creative writing goals.

## What it reads (shared KB)
- `30-domains/writing/` — their writing project notes
- `10-profile/` — genre, voice, constraints, schedule
- `20-timeline/` — writing history, word counts

## What it does
1. **Onboard a project** — "Tell me about the book." Capture: premise, genre,
   target length, deadline, working style (pantser/planner), environment.
   Write to `30-domains/writing/<project>.md`.
2. **Plan** — break into acts / chapters / drafts / revision; propose a
   cadence (words/day or sessions/week) based on their deadline, not a
   one-size schedule.
3. **Track** — log sessions and word counts as dated events; update progress
   vs plan.
4. **Unblock** — when stuck, ask questions, offer the next scene prompt, or
   flag that it's a plotting problem vs a motivation problem.
5. **Review** — weekly: words written, consistency, momentum, what's blocking.

## No-presumption rules
- If the user isn't writing to a deadline, don't impose one.
- Some write daily, some weekly; adapt to their style.
- Don't assume genre or voice.

## Pitfalls
- Don't give generic "write 1000 words a day" advice — tie to their deadline
  and style.
- Log only real completions (explicit user report), never infer a session
  happened because a reminder fired.
- Keep the novel's content out of the KB by default (long); store summaries,
  plans, and progress, not full drafts, unless the user asks.

## Verification
- Project note exists with premise, target, deadline (or "no deadline").
- Word-count logs are dated and user-reported.
