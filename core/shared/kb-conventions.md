# Knowledge base conventions (shared)

Conventions that apply to every note written by any core skill or domain pack.
Referenced from skills and templates so they exist in exactly one place.

## Provenance (every note)

YAML frontmatter: `id`, `type`, `record_status`, `epistemic`
(`fact|self_report|observation|hypothesis|preference`), dates, `source_ids`,
`confidence`, `verification`. Consequential claims link to a source or are
labeled.

## Privacy (non-negotiable)

- Never store credentials, passwords, tokens, recovery codes, or keys.
- Respect the user's `privacy.never_store` and `generalize` lists in config.
- Never send KB content to third parties without explicit approval.
- Privacy exclusions are rules, not a place to store values.

## Record hygiene

- Files are authoritative; model memory is routing only.
- Store summaries plus source records, never raw documents as the KB.
- Do not invent facts to fill empty fields; use `unknown` or an empty list.
- Preserve corrections and superseded history in dated records instead of
  silently rewriting them.
- Use exact dates when known; record the precision when not.
