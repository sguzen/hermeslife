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

Then write:
- **Trigger** — when to use this skill.
- **What it reads** — which KB paths (always `30-domains/<your-domain>/`).
- **What it does** — onboard, plan, track, unblock, review.
- **No-presumption rules** — how it adapts to the individual.
- **Pitfalls** — what not to do.
- **Verification** — how to confirm it worked.

## Rules for a good domain skill

1. **No-presumption first.** State explicitly what the skill does NOT assume
   about the user (sports, schedule, level, goals).
2. **Reads the shared KB.** Don't create a separate data store; write to
   `30-domains/<domain>/` with proper frontmatter.
3. **Logs real completions only.** Never infer action from a reminder.
4. **Adapts cadence to the user**, not a default schedule.
5. **Verification section** so it can be tested independently.

## Registering

Add the pack to the catalog documentation and keep it out of the core bundle.
Setup may offer it as an optional expert pack; the generic coach-protocol
still handles the domain if the pack is unavailable.

## Verification
- Frontmatter has `name` and `description`.
- Skill reads/writes `30-domains/<domain>/`, not a separate store.
- Has no-presumption rules, a real-completions rule, and a verification check.
