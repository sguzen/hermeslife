# Knowledge Base — Skeleton

This is the generic, domain-agnostic knowledge base that setup creates for
each user. Domain folders under `30-domains/` are added when the user enables
those domains.

```
knowledge-base/
├── readme.md            # overview for this user
├── agent_rules.md       # name, timezone, privacy, retrieval rules
├── 00-index/            # master index, people, sources
├── 01-inbox/            # unprocessed capture
├── 10-profile/          # who the user is, preferences
├── 20-timeline/         # dated events (the "what happened when" record)
│   └── events/
├── 30-domains/          # one folder per enabled domain (generic!)
│   ├── <domain-id>/summary.md
│   └── <domain-id>/     # logs, goals, plans
├── 80-interests/        # broad interests
├── 90-sources/          # original docs + provenance records
│   ├── records/
│   └── files/
└── 95-system/           # schema, changelog, backups, scripts
```

## Domain-agnostic rule

The core never hardcodes a domain. `30-domains/running/`, 
`30-domains/writing/`, `30-domains/finance/` are created by setup or the
domain's own skill — the core doesn't care which exist.

## Provenance (every note)

See `core/shared/kb-conventions.md` for the frontmatter fields, privacy rules,
and record hygiene that apply to every note in this KB.
