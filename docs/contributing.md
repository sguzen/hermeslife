# Contributing to HermesLife (OSiS)

OSiS is designed so the **core never changes** and domains are cheap to add.
That's how it stays generic and how others can contribute without breaking
your setup.

## Add a catalog expert pack

1. Copy `domains/_template/` → `domains/<domain>-coach/`.
2. Write the SKILL.md following the template's rules:
   - name: `<domain>-coach`
   - "Use when..." trigger
   - links `core/shared/coach-baseline.md` instead of restating the coaching
     loop, KB paths, interaction style, reminders, or safety rules
   - domain-specific no-presumption rules (what it doesn't assume)
   - reads the user's `30-domains/<domain>/profile.yaml`
   - reads/writes `30-domains/<domain>/` in the shared KB
   - verification section for checks beyond the shared baseline
3. Add examples and tests for profile-aware behavior.
4. Do **not** add the pack to the core bundle; it remains optional and loads by trigger.

## Unknown domains

Unknown domains do not need a contributor or predefined folder. The core
`coach-protocol` asks a few useful questions and creates a declarative
`30-domains/<domain>/profile.yaml`. It must not generate executable skill code.
A contributor can later add an expert pack for that domain without changing the
user's profile or history.

## Profile-aware pack rules

- Never silently overwrite profile facts.
- Respect `constraints`, `preferences`, and `privacy`.
- Treat missing fields as unknown, not permission to invent.
- Ask the user before making consequential assumptions.
- Keep expert guidance separate from user state.

## Add a core capability

Core (setup / memory / review) is intentionally small. Before extending it,
ask: "could this be a domain instead?" Domain features belong in domains.
Only cross-cutting concerns (retrieval, provenance, privacy) belong in core.

## Validation

- Every skill has a **Verification** section.
- Domain packs reference `core/shared/coach-baseline.md` (enforced by
  `scripts/validate.py`) rather than copying shared rules.
- Config (`osls.yaml`) parses and only references existing domains.
- KB notes follow the frontmatter/provenance rules.
- No secrets in any committed file.

## PR checklist

- [ ] Domain skill follows `_template/`
- [ ] Shared rules referenced, not duplicated
- [ ] No-presumption rules stated
- [ ] Uses shared KB, no separate store
- [ ] Verification section present
- [ ] No secrets committed
