---
name: <domain>-coach
description: "Use when the user talks about <domain>."
version: 0.1.0
tags: [hermeslife, <domain>, coach, osis]
---

# Domain Template

Copy this folder to `domains/<your-domain>-coach/` to add a new OSiS domain.
**The core never changes** — a domain is just skills that read/write the
shared KB under `30-domains/<your-domain>/`.

This template is for contributors who want to author an optional catalog
coach. Unknown domains do **not** generate executable skills during setup;
they use the core `coach-protocol` and a declarative profile instead.

## SKILL.md structure

```yaml
---
name: <domain>-coach
description: "Use when the user talks about <domain>."
version: 0.1.0
tags: [hermeslife, <domain>, coach]
---
```

Then write only what is specific to the domain:
- **Trigger** — when to use this skill.
- **Baseline** — a link stating that
  [`core/shared/coach-baseline.md`](../../core/shared/coach-baseline.md)
  applies in full.
- **<Domain> specifics** — what to capture when onboarding, the domain's plan
  units and measurements, how to unblock, what not to assume, and which
  generic advice to avoid.
- **Verification** — checks beyond the shared verification baseline.

## Rules for a good domain skill

1. **Don't restate the baseline.** KB paths, the coaching loop, no-presumption
   rules, interaction style, reminders, real-completions logging, and safety
   live in `core/shared/coach-baseline.md`; note conventions live in
   `core/shared/kb-conventions.md`. Link to them, add only deltas.
2. **No-presumption first.** State explicitly what this domain does NOT assume
   about the user (schedule, level, goals, metrics).
3. **Reads the shared KB.** Don't create a separate data store; write to
   `30-domains/<domain>/` with proper frontmatter.
4. **Verification section** so it can be tested independently.

## Registering

Add the pack to the catalog documentation and keep it out of the core bundle.
Setup may offer it as an optional expert pack; the generic coach-protocol
still handles the domain if the pack is unavailable.

## Verification
- Frontmatter has `name` and `description`.
- Skill reads/writes `30-domains/<domain>/`, not a separate store.
- Links to `core/shared/coach-baseline.md` instead of duplicating it.
- Has domain-specific no-presumption rules and a verification check.
