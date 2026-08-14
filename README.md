# HermesLife (codename OSiS)

**A generic, configurable life operating system for Hermes.**

OSiS turns any Hermes install into a personal life OS. You tell it what to
manage during setup — running, nutrition, writing a novel, trading, reading,
finance, gardening, whatever — and it builds a private, file-first knowledge
base plus the domain coaches to help you follow through.

Unlike opinionated life-OS projects that impose one philosophy, OSiS is
**generic by design**: the core manages *memory + state + review*, and you
enable only the domain skills that match your life.

## The core idea

```
HermesLife (OSiS)
├── CORE  (generic, always on)
│   ├── setup     "what do you want me to manage?"  → config
│   ├── memory    file-first KB + retrieval
│   ├── review    follow-up loop (daily/weekly/monthly)
│   └── coach-protocol  generic intake → profile → specialization
├── DOMAINS (optional catalog expert packs)
│   ├── running-coach
│   ├── writing-coach
│   ├── nutrition-coach
│   ├── finance-coach
│   └── ...any domain
└── bundle → one-command install
```

## Why it's different

- **Configurable, not opinionated.** No forced life philosophy. Setup asks
  what matters to *you*.
- **Domain-agnostic core.** The engine doesn't presume sports. A novelist and
  a marathoner get the same core with different coaches.
- **File-first & private.** Markdown is the source of truth; no cloud lock-in.
- **Rides on Hermes.** Memory, gateway, cron, and multi-provider are already
  there — OSiS adds the life layer.

## Status

Working scaffold. Core (`setup`, `memory`, `review`, `coach-protocol`) is
implemented, installed via the bundle, and tested end-to-end:

- ✅ Setup interview → config + domain profile
- ✅ Generic coach protocol specializes progressively
- ✅ Interaction style (persona/tone/pushiness) is honored
- ✅ Reminders scheduled and delivered over Telegram

Domains `writing-coach` and `chess-coach` are reference examples. See
[iteration test reports](docs/iteration-testing.md) for how each capability was
verified.

## Start here

- **Users:** read [docs/USER_GUIDE.md](docs/USER_GUIDE.md) — install, setup, and daily use.
- **Contributors:** see [docs/contributing.md](docs/contributing.md).
- **Design:** [docs/setup-design.md](docs/setup-design.md) and [docs/architecture.md](docs/architecture.md).

## License

MIT
