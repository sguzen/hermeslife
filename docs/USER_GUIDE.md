# HermesLife (OSiS) — User Guide

How to install, set up, and use HermesLife. Written for the person who wants
a personal life OS, not a developer.

## What you get

HermesLife turns your existing Hermes agent into a private life OS. It keeps
a knowledge base about you (file-first, private), and starts every domain with
a generic coach protocol. After a few useful conversations, it builds a
profile from what you told it and becomes increasingly specific. Optional
catalog coaches add deeper expertise for domains such as writing, chess,
running, nutrition, or finance. Nothing is presumed.

## 1. Install

HermesLife is a skill bundle. Copy the `core/` skills and the `bundle/` file
into your Hermes install:

```bash
# from this repo
cp -r core/setup core/memory core/review core/coach-protocol ~/.hermes/skills/
cp bundle/hermeslife.yaml ~/.hermes/skill-bundles/
```

Or, if published to a skill registry / skills.sh, install it in one command
(`hermes skills install hermeslife`).

## 2. Set up (the interview)

Run setup:

```
/hermeslife
```

Or just say: **"set up my life OS."**

The agent interviews you, one question at a time:

1. **Name & timezone** — used for dates and reminders.
2. **What to manage** — "What do you want me to manage?" Anything:
   running, writing, nutrition, reading, chess, finance, career...
3. **Per domain** — what specifically matters now (a race? a novel? a savings
   goal?).
4. **Privacy** — what should never be stored or should be generalized.
5. **Interaction style** — how it talks to you: short or detailed answers,
   friendly / direct / formal tone, and how hard it pushes when you slip.
   Changeable anytime ("be more direct").
6. **Reminders** — WhatsApp, Telegram, or chat-only. With a channel connected,
   it can nudge you about plan items (e.g. "did you do your free-write?").
7. **Cadence** — how often to check in and review.
8. **Existing data** — documents or exports to import first.

You can re-run setup anytime to add or remove domains.

### How a domain becomes specialized

Setup creates the domain folder, not an expert program. If the domain is new,
the generic coach asks a few useful questions over the first interactions:
current state, desired outcome, constraints, preferences, and measurement.
It then writes `30-domains/<id>/profile.yaml` and uses that profile to adapt
its plans and reviews. A catalog coach may add deeper expertise later. The
profile is declarative data; setup does not generate executable code.

## 3. Use it day to day

After setup, just **talk normally**. Coaches activate when you mention a domain.

| You say | What happens |
|---|---|
| "I'm thinking of signing up for an ultra marathon" | The running coach engages, reads your health state, plans with you |
| "I need to lose 2kg for a dress" | Nutrition coach checks your weight/health and makes a realistic plan |
| "I'm stuck on chapter 4 of my novel" | Writing coach helps unblock and tracks progress |
| "Run my weekly review" | Reviews all your active goals, what advanced, what stalled |

## 4. Commands you can use

- `/hermeslife` — load the core (setup + memory + review)
- "**set up my life OS**" — run/rerun the interview
- "**run my review**" — the follow-up loop (daily/weekly/monthly)
- "**remember that I prefer...**" — capture a durable fact
- "**what do we know about this project?**" — retrieve from the KB

## 5. Where your data lives

- Knowledge base: `~/life-knowledge-base` (plain markdown — yours, portable)
- Config: `~/hermeslife/config/osls.yaml` (name, timezone, domains, privacy)

Your data stays on your machine. Nothing is sent to third parties.

## 6. Add or change a domain

Say it in conversation — e.g. **"I also want to start tracking my garden."**
The generic coach asks a few questions, then creates a declarative
`30-domains/garden/profile.yaml` and specializes its support. It does not
generate executable code. To remove a domain, re-run setup and drop it.

## Troubleshooting

- **Coaches not activating?** Make sure the domain skill is installed and
  enabled (`hermes skills list`).
- **Lost where something is?** Ask "where do I track X?" — it will point to
  the note.
- **Want to start over?** Re-run `/setup`; it's safe (won't duplicate the KB).
