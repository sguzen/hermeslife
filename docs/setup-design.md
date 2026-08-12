# OSiS Setup — Design

The setup stage is the heart of OSiS. It converts a fresh Hermes install into
a *personal* life OS by asking what to manage and writing the answer as
configuration + a KB skeleton.

## Principles

1. **Nothing presumed.** No domain is assumed (not even running/nutrition).
   The user names what they want managed.
2. **Interview, don't form-fill.** Natural conversation; the agent asks one
   question at a time and adapts.
3. **Generic core, pluggable domains.** The user picks domains; only matching
   domain skills get enabled.
4. **Config is a file.** Written to `config/osls.yaml` + `agent_rules.md`.
5. **Privacy first.** Exclusion list captured up front; never stored in clear.
6. **Re-runnable.** Setup can be re-run anytime to add/remove domains.

## Interview flow

1. **Who / where** — preferred name, timezone (dates & reminders).
2. **Domains** — "What do you want me to manage?" (free-form, multi-select):
   running, nutrition, writing, reading, trading/finance, career, learning,
   relationships, health, custom...
3. **For each domain** — what specifically matters now (a race? a novel? a
   saving goal?). This seeds the first goal and its coach.
4. **Privacy / exclusions** — never-store list, generalization rules.
5. **Cadence** — daily check-in preference, review rhythm.
6. **Existing data** — any documents/exports to ingest first.

## Config format (`config/osls.yaml`)

```yaml
user:
  name: "<preferred name>"
  timezone: "Area/City"
life_areas:            # or "domains"
  - id: running
    label: "Running"
    enabled: true
    coaches: ["running-coach"]
    goals: []
  - id: writing
    label: "Creative writing"
    enabled: true
    coaches: ["writing-coach"]
    goals: []
privacy:
  never_store: []
  generalize: []
review:
  daily_checkin: true
  cadence: "weekly"
kb_path: "~/life-knowledge-base"
```

## What setup writes

- `config/osls.yaml` — the config above
- `agent_rules.md` — user name, timezone, privacy, retrieval rules
- KB skeleton — `00-index/`, `01-inbox/`, `10-profile/`, per-domain summaries
- Enables the selected domain skills via Hermes skill system

## Extending with new domains

Domains are open-ended — they are **not** a closed, predefined list. Two paths:

**1. Catalog (prewritten).** A domain is a folder under `domains/` containing
a coach skill + a schema note. Anyone can contribute one (e.g.
`gardening-coach`, `music-practice-coach`) without touching the core. Setup
offers the catalog and installs matching coaches as-is.

**2. Generator (on demand).** If the user names a domain *not* in the
catalog (chess, pottery, real-estate), setup **generates a coach skill from
`domains/_template/`** on the spot, filled with the user's specifics, and
creates the matching `30-domains/<id>/` KB folder. No predefined list needed.

So the system adapts to any life — including domains nobody anticipated.

## Data folders are always dynamic

`30-domains/<x>/` is created on demand for whatever the user manages. The
core never hardcodes a domain folder.
