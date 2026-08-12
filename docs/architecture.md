# HermesLife (OSiS) — Repository Layout

```
HermesLife/
├── README.md            # pitch & quick start
├── LICENSE              # MIT
├── docs/
│   ├── setup-design.md  # the interview & config (differentiator)
│   ├── architecture.md  # core vs domains, how OSiS rides on Hermes
│   └── contributing.md  # how to add a domain
├── core/
│   ├── setup/           # the setup skill (interview → config)
│   ├── memory/          # KB creation, retrieval, validation scripts
│   └── review/          # daily/weekly/monthly review skill
├── domains/
│   ├── running-coach/
│   ├── writing-coach/   # exemplar non-sports domain
│   ├── nutrition-coach/
│   ├── finance-coach/
│   └── _template/       # copy to make a new domain
├── templates/
│   ├── knowledge-base/  # portable KB skeleton copied at setup
│   └── config/          # osls.yaml
└── bundle/              # Hermes skill bundle for one-command install
```

## Core vs domains

- **core/**: always installed, domain-agnostic. Handles memory, setup, review.
- **domains/**: opt-in coaches. Each is self-contained and reads/writes the
  shared KB. Adding one never touches the core.

## How OSiS rides on Hermes

OSiS is a *skill bundle + templates*, not a separate app. It uses Hermes's
native memory, gateway (Telegram/etc.), cron (follow-ups), and skill system.
Install = copy skills into `~/.hermes/skills/` and run `/setup`.
