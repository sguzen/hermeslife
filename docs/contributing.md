# Contributing to HermesLife (OSiS)

OSiS is designed so the **core never changes** and domains are cheap to add.
That's how it stays generic and how others can contribute without breaking
your setup.

## Add a domain

1. Copy `domains/_template/` → `domains/<domain>-coach/`.
2. Write the SKILL.md following the template's rules:
   - name: `<domain>-coach`
   - "Use when..." trigger
   - no-presumption rules (explicitly what it doesn't assume)
   - reads/writes `30-domains/<domain>/` in the shared KB
   - logs real completions only; adapts cadence; verification section
3. Add the domain id to the setup skill's known-domains list.
4. (optional) Add it to the `hermeslife` bundle.

## Add a core capability

Core (setup / memory / review) is intentionally small. Before extending it,
ask: "could this be a domain instead?" Domain features belong in domains.
Only cross-cutting concerns (retrieval, provenance, privacy) belong in core.

## Validation

- Every skill has a **Verification** section.
- Config (`osls.yaml`) parses and only references existing domains.
- KB notes follow the frontmatter/provenance rules.
- No secrets in any committed file.

## PR checklist

- [ ] Domain skill follows `_template/`
- [ ] No-presumption rules stated
- [ ] Uses shared KB, no separate store
- [ ] Verification section present
- [ ] No secrets committed
