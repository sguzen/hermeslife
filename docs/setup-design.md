# OSiS Setup — Design

The setup stage is the heart of OSiS. It converts a fresh Hermes install into
a *personal* life OS by asking what to manage and writing the answer as
configuration + a KB skeleton.

## Principles

1. **Nothing presumed.** No domain is assumed (not even running/nutrition).
   The user names what they want managed.
2. **Interview, don't form-fill.** Natural conversation; the agent asks one
   question at a time and adapts.
3. **Generic core, progressive specialization.** The user names domains; the
   generic coach protocol discovers enough context to specialize. Optional
   catalog packs add expertise but are never required.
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
5. **Interaction style** — answer length (short/detailed), tone
   (friendly/direct/formal), persona (coach/trainer/friend/editor), and how
   hard to push when the user slips. Stored under `interaction:`; every coach
   must read it before responding. Changeable anytime ("be more direct").
6. **Reminder channel** — WhatsApp, Telegram, or chat-only. If a channel is
   chosen, point to `hermes gateway setup`; coaches may schedule cron nudges
   tied to active plan items. Stored under `reminders:`.
7. **Cadence** — daily check-in preference, review rhythm.
8. **Existing data** — any documents/exports to ingest first.

## Config format (`config/osls.yaml`)

```yaml
user:
  name: "<preferred name>"
  timezone: "Area/City"
life_areas:            # open-ended; setup creates the folders
  - id: running
    label: "Running"
    enabled: true
    profile: "30-domains/running/profile.yaml"
    expert_pack: null
    goals: []
  - id: writing
    label: "Creative writing"
    enabled: true
    profile: "30-domains/writing/profile.yaml"
    expert_pack: "writing-coach"
    goals: []
  - id: pottery
    label: "Pottery"
    enabled: true
    profile: "30-domains/pottery/profile.yaml"
    expert_pack: null
    goals: []

# `pottery` works without a prewritten coach: coach-protocol handles it.
# `writing` optionally adds a catalog expert pack after profile discovery.
privacy:
  never_store: []
  generalize: []
interaction:           # how coaches talk to the user; read before responding
  length: "short"      # short | detailed
  tone: "direct"       # friendly | direct | formal
  persona: "coach"     # coach | trainer | friend | editor
  pushiness: "low"     # low | medium | high
reminders:             # nudge delivery; coach may schedule cron per plan item
  channel: null        # whatsapp | telegram | null (chat only)
  enabled: false
  nudge_style: "gentle"
review:
  daily_checkin: true
  cadence: "weekly"
kb_path: "~/life-knowledge-base"
```

## Progressive specialization

Setup should not attempt to create a complete expert coach in one pass. For
each domain it creates the folder, then the generic protocol asks a few useful
questions over the first interactions. Once enough is known, it writes a
profile such as:

```yaml
schema_version: 1
id: writing
label: Creative writing
focus: finish_my_novel
experience: intermediate
current_state: "First draft, chapter 4"
outcome: "Complete a first draft"
constraints: [limited_evenings]
preferences:
  cadence: three_sessions_weekly
  support: unblock_me_then_plan
measurement:
  type: word_count
  unit: words
  missing_semantics: unknown
unknowns: []
updated: 2026-08-12
verification: user_reported
```

The profile is declarative user state. It is not executable code. The generic
coach uses it to adapt its next questions, plans, measurements, and reviews.
A catalog expert pack can add deeper domain knowledge afterward.

## What setup writes

- `config/osls.yaml` — selected domains, profile paths, cadence, privacy
- `agent_rules.md` — user name, timezone, privacy, retrieval rules
- KB skeleton — `00-index/`, `01-inbox/`, `10-profile/`, dynamic domain folders
- `30-domains/<id>/profile.yaml` — after enough discovery context exists
- Optional catalog coach packs remain separate from user state
- No executable skill is generated for an unknown domain during normal setup

## Profile lifecycle

- **discovered**: domain named, profile mostly unknown
- **active**: enough context for useful domain-specific support
- **paused**: user temporarily stops managing it
- **reassess**: user reports changed goals, baseline, constraints, or preferences

Profile changes update the current profile and append a dated event when the
change is consequential. Unknown fields remain unknown.

## Extending with new domains

Domains are open-ended — they are **not** a closed, predefined list. Two paths:

**1. Catalog (prewritten).** A domain is a folder under `domains/` containing
a coach skill + a schema note. Anyone can contribute one (e.g.
`gardening-coach`, `music-practice-coach`) without touching the core. Setup
offers the catalog and installs matching coaches as-is.

**2. Generic protocol (on demand).** If the user names a domain *not* in the
catalog (pottery, real-estate, or anything else), setup creates the matching
`30-domains/<id>/` folder and the core `coach-protocol` discovers the domain
through a few useful interactions. It writes a declarative profile; it does
not generate executable coach code. No predefined list is needed.

A contributor can later add a catalog expert pack for that domain without
changing the user's profile or history. The system adapts to any life,
including domains nobody anticipated.

## Data folders are always dynamic

`30-domains/<x>/` is created on demand for whatever the user manages. The
core never hardcodes a domain folder.
