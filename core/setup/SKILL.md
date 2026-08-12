---
name: setup
description: "Use when setting up or reconfiguring HermesLife: interview the user, write config, and enable domain coaches."
version: 0.1.0
tags: [hermeslife, setup, osis]
---

# Setup Skill

Converts a fresh Hermes install into a personal life OS by interviewing the
user and writing their config + KB skeleton.

## Trigger
Run on first install (`/setup`) or any time the user wants to reconfigure.

## Steps

1. **Open with context.** Explain: "I'll ask a few questions to set up your
   life OS. Nothing is assumed — you tell me what to manage. This can be
   re-run anytime."

2. **Interview** (one question at a time, natural conversation):
   - **Name & timezone** — preferred name, `Area/City` timezone.
   - **Domains** — "What do you want me to manage?" Offer the catalog of
     prewritten coaches but explicitly invite anything: running, writing,
     nutrition, reading, trading/finance, career, learning, relationships,
     health, custom.
   - **Per domain** — what specifically matters now (a race? a novel? a
     savings goal?). Seeds the first goal.
   - **Privacy / exclusions** — never-store list, what to generalize.
   - **Cadence** — daily check-in preference, review rhythm.
   - **Existing data** — documents/exports to ingest first.

3. **Validate** each answer before writing:
   - timezone is a valid `Area/City`
   - domain ids are safe lowercase slugs
   - privacy list contains no credentials by construction

4. **Write config** to `config/osls.yaml` (see `docs/setup-design.md`).

5. **Create KB skeleton** from `templates/knowledge-base/`, with user's
   name/timezone filled into `10-profile/profile.md` and `agent_rules.md`.

6. **Resolve each chosen domain** (catalog + generator):
   - **Catalog:** if the domain has a prewritten coach under `domains/<id>-coach/`,
     install it as-is.
   - **Generator:** if it does not, generate a coach skill on the spot from
     `domains/_template/`, filled with the user's domain specifics (what it is,
     their goal, how they work). Write it to `domains/<id>-coach/SKILL.md`.
   - Create the KB data folder `30-domains/<id>/`.
   - Register the domain in config. Core (setup/memory/review) is always on.

7. **Confirm + offer first goal.** "You said [domain] matters. Want me to
   set up [specific goal] now?"

## Pitfalls

- **Never presume a domain.** A user may want only writing and reading.
  Default to nothing enabled except core.
- **Don't overwhelm.** One question at a time; don't dump all fields.
- **Re-run is safe.** This skill must be idempotent — re-running updates
  config without duplicating the KB.
- **Secrets** — the privacy exclusions are rules, not places to store values.
  Never write credentials to config.
- **Generated coaches still follow the template rules** — every generated
  SKILL.md must have frontmatter, no-presumption rules, a real-completions
  rule, and a Verification section. Don't emit a bare stub.

## Verification
- `config/osls.yaml` exists, parses, and only references existing domains.
- KB skeleton exists; profile has name + timezone.
- Enabled domain skills are resolvable (catalog) or valid (generated).
- Every generated coach passes the same checks as a hand-written one.
